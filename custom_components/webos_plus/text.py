"""Message box for LG webOS TV Plus: type a message, press Enter, it shows on the TV."""

from typing import override

from homeassistant.components.text import TextEntity, TextMode
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .const import TOAST_MAX
from .coordinator import WebOsPlusConfigEntry, toast_text
from .entity import WebOsPlusEntity, cmd

PARALLEL_UPDATES = 1


async def async_setup_entry(
    hass: HomeAssistant,
    entry: WebOsPlusConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the message box."""
    async_add_entities([WebOsPlusMessageText(entry)])


class WebOsPlusMessageText(WebOsPlusEntity, TextEntity):
    """A text box in the UI. Setting its value sends it as an on-screen message.

    The state is the last message sent (as shown on the TV). Automations should use
    notify.send_message on the On-screen message entity instead.
    """

    _attr_translation_key = "message"
    _attr_icon = "mdi:message-text-outline"
    _attr_mode = TextMode.TEXT
    _attr_native_min = 0
    _attr_native_max = TOAST_MAX
    _attr_native_value = None

    def __init__(self, entry: WebOsPlusConfigEntry) -> None:
        """Initialize."""
        super().__init__(entry, "message")

    @override
    @cmd
    async def async_set_value(self, value: str) -> None:
        await self.coordinator.async_show_toast(value)
        self._attr_native_value = toast_text(value)
        self.async_write_ha_state()
