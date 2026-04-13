"""
Integration tests — require a real database (SQLite locally, PostgreSQL in CI).
Tests cover user creation, uniqueness constraints, and API behaviour.
"""


# ── User creation ────────────────────────────────────────────────────────────

def test_create_user_success(client):
    res = client.post("/users/", json={
        "username": "bob",
        "email": "bob@example.com",
        "password": "pass123",
    })
    assert res.status_code == 201
    data = res.json()
    assert data["username"] == "bob"
    assert data["email"] == "bob@example.com"
    assert "id" in data


def test_response_omits_password(client):
    res = client.post("/users/", json={
        "username": "alice",
        "email": "alice@example.com",
        "password": "supersecret",
    })
    data = res.json()
    assert "password" not in data
    assert "password_hash" not in data


# ── Uniqueness constraints ───────────────────────────────────────────────────

def test_duplicate_username_rejected(client):
    client.post("/users/", json={"username": "charlie", "email": "c1@example.com", "password": "p"})
    res = client.post("/users/", json={"username": "charlie", "email": "c2@example.com", "password": "p"})
    assert res.status_code == 400


def test_duplicate_email_rejected(client):
    client.post("/users/", json={"username": "dave1", "email": "dave@example.com", "password": "p"})
    res = client.post("/users/", json={"username": "dave2", "email": "dave@example.com", "password": "p"})
    assert res.status_code == 400


# ── Email validation ─────────────────────────────────────────────────────────

def test_invalid_email_format_rejected(client):
    res = client.post("/users/", json={
        "username": "eve",
        "email": "not-an-email",
        "password": "pass",
    })
    assert res.status_code == 422


def test_valid_email_formats_accepted(client):
    for i, email in enumerate(["user@domain.com", "user+tag@sub.domain.org"]):
        res = client.post("/users/", json={
            "username": f"user{i}",
            "email": email,
            "password": "pass",
        })
        assert res.status_code == 201


# ── Get / list users ─────────────────────────────────────────────────────────

def test_get_user_by_id(client):
    create_res = client.post("/users/", json={"username": "frank", "email": "frank@example.com", "password": "p"})
    user_id = create_res.json()["id"]
    res = client.get(f"/users/{user_id}")
    assert res.status_code == 200
    assert res.json()["username"] == "frank"


def test_get_nonexistent_user_returns_404(client):
    res = client.get("/users/99999")
    assert res.status_code == 404


def test_list_users_returns_all(client):
    client.post("/users/", json={"username": "u1", "email": "u1@example.com", "password": "p"})
    client.post("/users/", json={"username": "u2", "email": "u2@example.com", "password": "p"})
    res = client.get("/users/")
    assert res.status_code == 200
    assert len(res.json()) >= 2


# ── Delete user ──────────────────────────────────────────────────────────────

def test_delete_user(client):
    create_res = client.post("/users/", json={"username": "todelete", "email": "del@example.com", "password": "p"})
    user_id = create_res.json()["id"]
    assert client.delete(f"/users/{user_id}").status_code == 204
    assert client.get(f"/users/{user_id}").status_code == 404


def test_delete_nonexistent_user_returns_404(client):
    res = client.delete("/users/99999")
    assert res.status_code == 404


# ── Health check ─────────────────────────────────────────────────────────────

def test_health_endpoint(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}
