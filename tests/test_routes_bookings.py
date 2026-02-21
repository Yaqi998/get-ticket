async def _setup(client):
    await client.post(
        "/api/auth/register",
        json={"username": "frank", "password": "pw", "email": "f@f.com"},
    )
    await client.post(
        "/api/auth/login",
        json={"username": "frank", "password": "pw"},
    )
    res = await client.post(
        "/api/events/",
        json={
            "event_website": "https://example.com",
            "event_start_time": "2026-06-01T10:00:00",
            "booking_start_time": "2026-05-01T10:00:00",
        },
    )
    return res.json()["event_id"]


async def test_create_and_list_bookings(client):
    event_id = await _setup(client)
    res = await client.post(
        "/api/bookings/",
        json={
            "event_id": event_id,
            "start_date": "2026-05-10",
            "end_date": "2026-05-12",
            "booking_mode": "flexible_single",
        },
    )
    assert res.status_code == 200
    bookings = res.json()
    assert len(bookings) == 3

    res = await client.get("/api/bookings/")
    assert len(res.json()) == 3


async def test_cancel_booking_group(client):
    event_id = await _setup(client)
    res = await client.post(
        "/api/bookings/",
        json={
            "event_id": event_id,
            "start_date": "2026-05-10",
            "end_date": "2026-05-11",
        },
    )
    group_id = res.json()[0]["group_id"]
    res = await client.delete(f"/api/bookings/group/{group_id}")
    assert res.status_code == 200

    res = await client.get("/api/bookings/")
    assert len(res.json()) == 0


async def test_invalid_date_range(client):
    event_id = await _setup(client)
    res = await client.post(
        "/api/bookings/",
        json={
            "event_id": event_id,
            "start_date": "2026-05-12",
            "end_date": "2026-05-10",
        },
    )
    assert res.status_code == 400


async def test_bookings_require_auth(client):
    res = await client.get("/api/bookings/")
    assert res.status_code == 401
