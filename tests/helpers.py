"""Shared test helpers."""

from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr


def get_device(hass: HomeAssistant, identifier: tuple[str, str], config_entry_id: str) -> dr.DeviceEntry | None:
    """Look up a config entry's device by identifier, on any supported HA version.

    HA 2026.10 deprecates ``async_get_device`` (identifiers are no longer unique
    across config entries) in favour of ``async_get_device_by_identifier``, which
    older HA versions in the test matrix don't have.
    """
    dev_reg = dr.async_get(hass)
    if hasattr(dev_reg, "async_get_device_by_identifier"):
        return dev_reg.async_get_device_by_identifier(identifier, config_entry_id)
    return dev_reg.async_get_device(identifiers={identifier})
