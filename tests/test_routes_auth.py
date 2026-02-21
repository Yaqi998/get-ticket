async def test_register_and_login(client):
    # Register
    res = await client.post(
        "/api/auth/register",
        json={"username": "alice", "password": "secret", "email": "a@b.com"},
    )
    assert res.status_code == 200
    data = res.json()
    assert data["username"] == "alice"

    # Login
    res = await client.post(
        "/api/auth/login",
        json={"username": "alice", "password": "secret"},
    )
    assert res.status_code == 200
    assert "user_id" in res.json()


async def test_register_duplicate(client):
    await client.post(
        "/api/auth/register",
        json={"username": "bob", "password": "pw", "email": "b@b.com"},
    )
    res = await client.post(
        "/api/auth/register",
        json={"username": "bob", "password": "pw2", "email": "b2@b.com"},
    )
    assert res.status_code == 400


async def test_login_wrong_password(client):
    await client.post(
        "/api/auth/register",
        json={"username": "carol", "password": "right", "email": "c@c.com"},
    )
    res = await client.post(
        "/api/auth/login",
        json={"username": "carol", "password": "wrong"},
    )
    assert res.status_code == 401


async def test_logout(client):
    await client.post(
        "/api/auth/register",
        json={"username": "dave", "password": "pw", "email": "d@d.com"},
    )
    await client.post(
        "/api/auth/login",
        json={"username": "dave", "password": "pw"},
    )
    res = await client.post("/api/auth/logout")
    assert res.status_code == 200
