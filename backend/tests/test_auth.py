import pytest

from app.core.config import settings

USER = {"email": "huy@example.com", "password": "correct-horse-battery", "full_name": "Huy Hung"}


def register(client, **overrides):
    return client.post("/auth/register", json={**USER, **overrides})


def login(client, email=USER["email"], password=USER["password"]):
    return client.post("/auth/login", json={"email": email, "password": password})


def test_register_returns_user_without_password(client):
    r = register(client)
    assert r.status_code == 201
    body = r.json()
    assert body["email"] == USER["email"]
    assert body["full_name"] == "Huy Hung"
    assert "password" not in body and "hashed_password" not in body


def test_register_stores_hash_not_plaintext(client, db):
    from sqlalchemy import select

    from app.models import User

    register(client)
    user = db.scalar(select(User).where(User.email == USER["email"]))
    assert user.hashed_password != USER["password"]
    assert user.hashed_password.startswith("$argon2")


def test_register_duplicate_email_is_rejected_case_insensitively(client):
    assert register(client).status_code == 201
    r = register(client, email="HUY@Example.com")
    assert r.status_code == 409


@pytest.mark.parametrize(
    "overrides",
    [{"password": "short"}, {"email": "not-an-email"}, {"password": "x" * 200}],
)
def test_register_validation(client, overrides):
    assert register(client, **overrides).status_code == 422


def test_login_sets_httponly_cookie_and_me_works(client):
    register(client)
    r = login(client)
    assert r.status_code == 200
    assert r.json()["token_type"] == "bearer"
    assert "httponly" in r.headers["set-cookie"].lower()

    me = client.get("/auth/me")  # cookie is kept by the test client
    assert me.status_code == 200
    assert me.json()["email"] == USER["email"]


def test_login_wrong_password_and_unknown_email_give_same_error(client):
    register(client)
    wrong_pw = login(client, password="not-the-password")
    unknown = login(client, email="nobody@example.com")
    assert wrong_pw.status_code == unknown.status_code == 401
    assert wrong_pw.json() == unknown.json()


def test_me_requires_authentication(client):
    assert client.get("/auth/me").status_code == 401


def test_me_with_bearer_token(client):
    register(client)
    token = login(client).json()["access_token"]
    client.cookies.clear()
    r = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200


def test_me_with_garbage_token(client):
    r = client.get("/auth/me", headers={"Authorization": "Bearer not.a.jwt"})
    assert r.status_code == 401


def test_expired_token_is_rejected(client, monkeypatch):
    register(client)
    monkeypatch.setattr(settings, "access_token_expire_minutes", -1)
    token = login(client).json()["access_token"]
    client.cookies.clear()
    r = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 401


def test_logout_clears_cookie(client):
    register(client)
    login(client)
    assert client.post("/auth/logout").status_code == 204
    client.cookies.clear()  # the browser would drop the cookie after the Set-Cookie deletion
    assert client.get("/auth/me").status_code == 401
