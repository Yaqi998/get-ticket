from unittest.mock import AsyncMock, patch


async def test_send_notification():
    with patch("get_ticket.services.email.aiosmtplib.send", new_callable=AsyncMock) as mock_send:
        from get_ticket.services.email import send_notification

        await send_notification("user@test.com", "Test Subject", "Test Body")
        mock_send.assert_called_once()
        msg = mock_send.call_args[0][0]
        assert msg["To"] == "user@test.com"
        assert msg["Subject"] == "Test Subject"


async def test_send_notification_handles_failure():
    with patch(
        "get_ticket.services.email.aiosmtplib.send",
        new_callable=AsyncMock,
        side_effect=Exception("SMTP error"),
    ):
        from get_ticket.services.email import send_notification

        # Should not raise — logs instead
        await send_notification("user@test.com", "Fail Test", "Body")
