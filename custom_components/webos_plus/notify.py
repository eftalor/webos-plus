"""On-screen messages (toasts) for LG webOS TV Plus."""

from typing import override

from homeassistant.components.notify import NotifyEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .const import LOGGER
from .coordinator import WebOsPlusConfigEntry
from .entity import WebOsPlusEntity, cmd

PARALLEL_UPDATES = 1


async def async_setup_entry(
    hass: HomeAssistant,
    entry: WebOsPlusConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the on-screen message entity."""
    async_add_entities([WebOsPlusToast(entry)])


def toast_text(message: str, title: str | None = None) -> str:
    """One line of toast text: the title (if any) in front of the message."""
    message = message.strip()
    title = (title or "").strip()
    return f"{title}: {message}" if title else message


class WebOsPlusToast(WebOsPlusEntity, NotifyEntity):
    """Show a short message in the corner of the screen; playback goes on."""

    _attr_translation_key = "on_screen_message"
    _attr_icon = "mdi:message-badge-outline"

    def __init__(self, entry: WebOsPlusConfigEntry) -> None:
        """Initialize."""
        super().__init__(entry, "on_screen_message")

    @override
    @cmd
    async def async_send_message(self, message: str, title: str | None = None) -> None:
        text = toast_text(message, title)
        if not text:
            return
        result = await self._client.send_message(text)
        LOGGER.debug("%s: toast %s", self.coordinator.name, result.get("toastId"))
