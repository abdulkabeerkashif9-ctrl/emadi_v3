import re
from pathlib import Path

APP_JS = Path(__file__).resolve().parent.parent / "fleetmanager" / "static" / "app.js"


def test_functions_used_by_buttons_exist():
    """A button handler that calls a function that no longer exists does nothing; catch that here."""
    s = APP_JS.read_text(encoding="utf-8")
    for name in ("uploadDbDialog", "emptyAppName", "installAppDialog", "openAsAdmin"):
        assert re.search(rf"function\s+{name}\s*\(", s), f"{name}() is called from the page but not defined"
    assert "const EMPTY_RESERVED" in s
