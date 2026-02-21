from unittest.mock import AsyncMock, MagicMock, patch


async def test_execute_booking_stub():
    mock_page = AsyncMock()
    mock_page.title = AsyncMock(return_value="Test Page")

    mock_browser = AsyncMock()
    mock_browser.new_page = AsyncMock(return_value=mock_page)

    mock_playwright = AsyncMock()
    mock_playwright.chromium.launch = AsyncMock(return_value=mock_browser)

    mock_cm = AsyncMock()
    mock_cm.__aenter__ = AsyncMock(return_value=mock_playwright)
    mock_cm.__aexit__ = AsyncMock(return_value=False)

    with patch("get_ticket.services.booking_engine.async_playwright", return_value=mock_cm):
        from get_ticket.services.booking_engine import execute_booking

        result = await execute_booking("https://example.com", "2026-05-10")
        assert result is False  # Stub always returns False
