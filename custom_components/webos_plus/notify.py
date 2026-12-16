"""On-screen messages (toasts) for LG webOS TV Plus."""

from typing import override

from homeassistant.components.notify import NotifyEntity, NotifyEntityFeature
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


class WebOsPlusToast(WebOsPlusEntity, NotifyEntity):
    """Show a short message in the corner of the screen; playback goes on."""

    _attr_translation_key = "on_screen_message"
    _attr_icon = "mdi:message-badge-outline"
    _attr_supported_features = NotifyEntityFeature.TITLE

    def __init__(self, entry: WebOsPlusConfigEntry) -> None:
        """Initialize."""
        super().__init__(entry, "on_screen_message")

    @override
    @cmd
    async def async_send_message(self, message: str, title: str | None = None) -> None:
        toast_id = await self.coordinator.async_show_toast(message, title)
        LOGGER.debug("%s: toast %s", self.coordinator.name, toast_id)
