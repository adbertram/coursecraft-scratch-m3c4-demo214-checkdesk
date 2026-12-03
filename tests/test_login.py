from src.auth.login import login


def test_login_returns_session():
    result = login("dev@Globomantics.com", "hunter2")
    assert result["ok"] is True
    assert result["session"]["email"] == "dev@globomantics.com"


def test_login_requires_password():
    result = login("dev@globomantics.com", "")
    assert result == {"ok": False, "error": "Password is required"}


def test_login_requires_email():
    result = login("", "hunter2")
    assert result == {"ok": False, "error": "Email is required"}


def test_login_rejects_whitespace_email():
    result = login("   ", "hunter2")
    assert result == {"ok": False, "error": "Email is required"}
