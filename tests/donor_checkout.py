"""Where the pinned donor checkout lives, for the read-only parity tests.

The parity tests compare this product against a separate donor repository. They
used to look only for a sibling folder with one fixed name, so on any machine
whose clone is named differently every parity test skipped: a scan that
examined nothing (queue item MB-005).

Set ``MASTERBRAIN_DONOR_REPO`` to the donor checkout's absolute path to run
them. The override is explicit on purpose: nothing here guesses at other
folders, and the tests only ever read the checkout.
"""
from __future__ import annotations

import os
from pathlib import Path

DONOR_ENV = "MASTERBRAIN_DONOR_REPO"
_DEFAULT_SIBLING = "FOS-Master"


def donor_root() -> Path:
    """The donor checkout: the environment override, else the default sibling."""
    override = os.environ.get(DONOR_ENV, "").strip()
    if override:
        root = Path(override).expanduser()
        if not root.is_absolute() or not root.is_dir():
            # A mistyped override must not turn back into a silent skip.
            raise RuntimeError(f"{DONOR_ENV} is set but is not an existing absolute directory")
        return root
    return Path(__file__).resolve().parents[2] / _DEFAULT_SIBLING
