"""Message box for LG webOS TV Plus: type a message, press Enter, it shows on the TV."""

from typing import override

from homeassistant.components.text import TextEntity, TextMode
from homeassistant.core import CALLBACK_TYPE, HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.event import async_call_later

from .const import TOAST_MAX
from .coordinator import WebOsPlusConfigEntry, toast_text
from .entity import WebOsPlusEntity, cmd

PARALLEL_UPDATES = 1

# How long the sent text stays in the box before it is cleared. Long enough that the
# frontend renders it, so the box really changes back to empty (an unchanged state
# would not reset what the user typed).
CLEAR_AFTER = 1.0


async def async_setup_entry(
    hass: HomeAssistant,
    entry: WebOsPlusConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the message box."""
    async_add_entities([WebOsPlusMessageText(entry)])


class WebOsPlusMessageText(WebOsPlusEntity, TextEntity):
    """A text box in the UI. Setting its value sends it as an on-screen message.

    After a successful send the state is the sent text for a moment (so it shows in the
    history), then empty, which clears the box. On an error the box keeps what was typed.
    Automations should use notify.send_message on the On-screen message entity instead.
    """

    _attr_translation_key = "message"
    _attr_icon = "mdi:message-text-outline"
    _attr_mode = TextMode.TEXT
    _attr_native_min = 0
    _attr_native_max = TOAST_MAX
    _attr_native_value = ""

    def __init__(self, entry: WebOsPlusConfigEntry) -> None:
        """Initialize."""
        super().__init__(entry, "message")
        self._cancel_clear: CALLBACK_TYPE | None = None

    @override
    async def async_will_remove_from_hass(self) -> None:
        self._stop_clear()
        await super().async_will_remove_from_hass()

    def _stop_clear(self) -> None:
        if self._cancel_clear:
            self._cancel_clear()
            self._cancel_clear = None

    @callback
    def _clear(self, _now: object = None) -> None:
        self._cancel_clear = None
        self._attr_native_value = ""
        self.async_write_ha_state()

    @override
    @cmd
    async def async_set_value(self, value: str) -> None:
        await self.coordinator.async_show_toast(value)
        self._stop_clear()
        self._attr_native_value = toast_text(value)
        self.async_write_ha_state()
        self._cancel_clear = async_call_later(self.hass, CLEAR_AFTER, self._clear)
