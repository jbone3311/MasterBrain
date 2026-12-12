"""MCP adapter against the real API on fictional data: REST parity and source grants."""

import io
import json
from datetime import UTC, datetime

import pytest
import test_postgres as pg
from cross_source_preview import build_preview
from fastapi.testclient import TestClient
from test_cross_source_preview import assistant_credential, client_for, external_transport

from email_brain.api import create_app
from email_brain.auth import TokenRegistry
from masterbrain.brain_client import BrainReadClient
from masterbrain.mcp_server import serve

database = pg.database


@pytest.fixture
def preview(database, tmp_path):
    store, admin = database
    return build_preview(store, admin, tmp_path)


def converse(read_client: BrainReadClient, calls: list[tuple[str, dict]]) -> list[dict]:
    """Run a real stdio exchange and return each tool call's decoded text block."""
    requests = [{"jsonrpc": "2.0", "id": 0, "method": "initialize", "params": {}}]
    requests += [
        {"jsonrpc": "2.0", "id": index, "method": "tools/call",
         "params": {"name": name, "arguments": arguments}}
        for index, (name, arguments) in enumerate(calls, start=1)
    ]
    sink = io.StringIO()
    serve(read_client, io.StringIO("".join(json.dumps(item) + "\n" for item in requests)), sink)
    replies = [json.loads(line) for line in sink.getvalue().splitlines()]
    assert [reply["id"] for reply in replies] == list(range(len(requests)))
    return [json.loads(reply["result"]["content"][0]["text"]) for reply in replies[1:]]


def timeless(body: dict) -> dict:
    """Two reads a moment apart differ only in when each was generated."""
    return {key: value for key, value in body.items() if key != "generated_at"}


@pytest.mark.postgres
def test_mcp_tools_return_exactly_what_the_rest_api_returns(preview):
    with client_for(preview) as rest:
        search = rest.post("/v1/brain/current-search", json={"query": "insurance"})
        assert search.status_code == 200, search.text
        hits = [hit for layer in search.json()["layers"].values() for hit in layer]
        assert hits, "the fictional trial must have something to find"
        coverage = rest.get("/v1/brain/current-coverage?limit=25")
        changes = rest.get("/v1/brain/changes?limit=25")
        assert coverage.status_code == 200 and changes.status_code == 200
        with BrainReadClient(
            "http://127.0.0.1", preview.token, allow_insecure_loopback=True,
            transport=external_transport(rest),
        ) as read_client:
            evidence_id = read_client.current_search("insurance")["layers"]
            evidence_id = next(
                hit["evidence_id"] for layer in evidence_id.values() for hit in layer
                if isinstance(hit.get("evidence_id"), str)
            )
            direct_evidence = rest.get(f"/v1/brain/evidence/{evidence_id}")
            assert direct_evidence.status_code == 200, direct_evidence.text
            out = converse(read_client, [
                ("search", {"query": "insurance"}),
                ("coverage", {}),
                ("changes", {}),
                ("get_evidence", {"evidence_id": evidence_id}),
                ("search", {"query": "insurance", "source_focus": "fileos"}),
            ])
    assert all(item["untrusted_content"] is True for item in out)
    assert out[0]["result"] == search.json()
    assert timeless(out[1]["result"]) == timeless(coverage.json())
    assert timeless(out[2]["result"]) == timeless(changes.json())
    assert out[3]["result"] == direct_evidence.json()
    focused = out[4]["result"]["layers"]
    assert focused["email_messages"] == [] and focused["email_attachments"] == []


@pytest.mark.postgres
def test_mcp_cannot_reach_past_a_source_scoped_assistant_grant(preview, database):
    store, _ = database
    token = "assistant-mcp-fixture-" + "x" * 32
    registry = TokenRegistry([assistant_credential(preview, token, {"trial_files"})])
    app = create_app(store, registry)
    with client_for(preview) as owner:
        everything = owner.post("/v1/brain/current-search", json={"query": "insurance"}).json()
    email_ids = [
        hit["evidence_id"] for name in ("email_messages", "email_attachments", "email_documents")
        for hit in everything["layers"][name] if isinstance(hit.get("evidence_id"), str)
    ]
    assert email_ids, "the owner must see fictional mail for this check to mean anything"
    with TestClient(app, base_url="http://127.0.0.1") as scoped:
        with BrainReadClient(
            "http://127.0.0.1", token, allow_insecure_loopback=True,
            transport=external_transport(scoped),
        ) as read_client:
            out = converse(read_client, [
                ("search", {"query": "insurance"}),
                ("coverage", {}),
                ("get_evidence", {"evidence_id": email_ids[0]}),
                ("get_evidence_text", {"evidence_id": email_ids[0]}),
            ])
    layers = out[0]["result"]["layers"]
    assert not any(layers[name] for name in
                   ("email_messages", "email_attachments", "email_documents"))
    assert [row["source_id"] for row in out[1]["result"]["results"]] == ["trial_files"]
    assert out[2] == {"error": "not_found"}
    assert out[3] == {"error": "not_found"}
    assert not any(email_id in json.dumps(out) for email_id in email_ids)


@pytest.mark.postgres
def test_every_remaining_tool_matches_a_direct_read_on_the_real_application(preview):
    """The six tools the REST comparison above does not cover, on fictional data."""
    week = {"start": "2026-01-01T00:00:00+00:00", "end": "2026-01-08T00:00:00+00:00"}
    start, end = datetime(2026, 1, 1, tzinfo=UTC), datetime(2026, 1, 8, tzinfo=UTC)
    # One fixed cutoff for both paths, so the two reads describe the same moment.
    cutoff = datetime.now(UTC)
    week["recorded_cutoff_at"] = cutoff.isoformat()
    with client_for(preview) as rest:
        with BrainReadClient(
            "http://127.0.0.1", preview.token, allow_insecure_loopback=True,
            transport=external_transport(rest),
        ) as read_client:
            layers = read_client.current_search("insurance")["layers"]
            evidence_id = next(
                hit["evidence_id"] for layer in layers.values() for hit in layer
                if isinstance(hit.get("evidence_id"), str)
            )
            direct = {
                "answer": read_client.answer("insurance"),
                "get_evidence_text": read_client.evidence_content(evidence_id, max_chars=200),
                "find_project": read_client.resolve_project_alias("Cedar Harbor"),
                "timeline": read_client.timeline(start, end, recorded_cutoff_at=cutoff),
                "commitments_due": read_client.commitments_due(
                    start, end, recorded_cutoff_at=cutoff),
            }
            out = converse(read_client, [
                ("answer", {"question": "insurance"}),
                ("get_evidence_text", {"evidence_id": evidence_id, "max_chars": 200}),
                ("find_project", {"name": "Cedar Harbor"}),
                ("timeline", week),
                ("commitments_due", week),
                ("get_project_dossier", {"project_id": "project_" + "0" * 32}),
            ])
    for index, name in enumerate(direct):
        assert "error" not in out[index], (name, out[index])
        assert timeless(out[index]["result"]) == timeless(direct[name]), name
    assert direct["answer"]["citations"], "the answer must quote something to compare"
    assert 0 < len(direct["get_evidence_text"]["content"]) <= 200
    # A dossier for a project that does not exist is a fixed code, not an empty record.
    assert out[5] == {"error": "not_found"}
