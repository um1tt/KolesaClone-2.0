from typing import Any

from channels.generic.websocket import AsyncJsonWebsocketConsumer


class ListingNotificationConsumer(AsyncJsonWebsocketConsumer):
    """WebSocket consumer for listing notifications."""

    group_name = "listing_notifications"

    async def connect(self) -> None:
        """Connect user to listing notifications group."""
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name,
        )
        await self.accept()
        await self.send_json(
            {
                "message": "Connected to listing notifications.",
            }
        )

    async def disconnect(self, close_code: int) -> None:
        """Disconnect user from listing notifications group."""
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name,
        )

    async def listing_created(self, event: dict[str, Any]) -> None:
        """Send listing created notification."""
        await self.send_json(
            {
                "type": "listing_created",
                "message": event["message"],
                "listing_id": event["listing_id"],
            }
        )