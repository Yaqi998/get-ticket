async def _login(client):
    await client.post(
        "/api/auth/register",
        json={"username": "eve", "password": "pw", "email": "e@e.com"},
    )
    await client.post(
        "/api/auth/login",
        json={"username": "eve", "password": "pw"},
    )


async def test_create_and_list_events(client):
    await _login(client)
    res = await client.post(
        "/api/events/",
        json={
            "event_website": "https://example.com",
            "event_start_time": "2026-06-01T10:00:00",
            "booking_start_time": "2026-05-01T10:00:00",
        },
    )
    assert res.status_code == 200
    event = res.json()
    assert event["event_website"] == "https://example.com"

    res = await client.get("/api/events/")
    assert res.status_code == 200
    assert len(res.json()) == 1


async def test_delete_event(client):
    await _login(client)
    res = await client.post(
        "/api/events/",
        json={
            "event_website": "https://example.com",
            "event_start_time": "2026-06-01T10:00:00",
            "booking_start_time": "2026-05-01T10:00:00",
        },
    )
    event_id = res.json()["event_id"]
    res = await client.delete(f"/api/events/{event_id}")
    assert res.status_code == 200

    res = await client.get("/api/events/")
    assert len(res.json()) == 0


async def test_events_require_auth(client):
    res = await client.get("/api/events/")
    assert res.status_code == 401
