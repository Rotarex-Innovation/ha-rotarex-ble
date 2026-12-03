"""Diagnostics support for the Rotarex DIMES SRG Bluetooth integration."""

from typing import TYPE_CHECKING, Any

from homeassistant.components.bluetooth import async_last_service_info
from homeassistant.core import HomeAssistant
from rotarex_dimes_ble import MANUFACTURER_ID

from . import RotarexBleConfigEntry


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: RotarexBleConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    address = entry.unique_id
    if TYPE_CHECKING:
        assert address is not None
    advertisement: dict[str, Any] | None = None
    if service_info := async_last_service_info(hass, address, connectable=False):
        payload = service_info.manufacturer_data.get(MANUFACTURER_ID)
        advertisement = {
            # The format is documented in the rotarex-dimes-ble README
            "payload": payload.hex() if payload is not None else None,
            "rssi": service_info.rssi,
            "source": service_info.source,
            "name": service_info.name,
            "service_uuids": service_info.service_uuids,
            "time": service_info.time,
        }
    return {
        "address": address,
        "options": dict(entry.options),
        "available": entry.runtime_data.available,
        "last_advertisement": advertisement,
    }
