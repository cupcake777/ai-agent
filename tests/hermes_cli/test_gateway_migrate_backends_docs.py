"""The dashboard guide describes the backend migration this version ships (``--apply`` moves the backend)."""

from __future__ import annotations

from pathlib import Path

import pytest

from hermes_cli.gateway_migrate_backends_timeouts import VERIFY_SECONDS

_DOCSITE = Path(__file__).resolve().parents[2] / "website"
_GUIDE = _DOCSITE / "docs" / "user-guide" / "features" / "web-dashboard.md"


@pytest.mark.skipif(not (_DOCSITE / "package.json").is_file(), reason="this checkout omits the website")
def test_the_dry_run_section_no_longer_says_apply_is_unavailable():
    text = " ".join(_GUIDE.read_text(encoding="utf-8").split())
    assert "not available in this version" not in text
    assert "without `--dry-run` exits 2" not in text
    assert "{#moving-a-dashboard-backend-to-the-gateway}" in text  # the section the dry run points to
    assert f"within {int(VERIFY_SECONDS)} seconds" in text  # the verify budget the apply enforces
