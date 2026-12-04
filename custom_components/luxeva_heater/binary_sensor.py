"""Problem indicators: safety shutdown and a heater that ignores commands."""

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.const import EntityCategory
from homeassistant.helpers.entity import DeviceInfo

from .const import DOMAIN


async def async_setup_entry(hass, entry, async_add_entities):
    control = entry.runtime_data.control
    entities = []
    if control.managed:
        entities.append(LuxevaNotRespondingSensor(entry.runtime_data))
    if control.power_switch:
        entities.append(LuxevaSafetySensor(entry.runtime_data))
    if entities:
        async_add_entities(entities)


class _LuxevaProblemSensor(BinarySensorEntity):
    _attr_has_entity_name = True
    _attr_should_poll = False
    _attr_device_class = BinarySensorDeviceClass.PROBLEM
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _unique_suffix: str

    def __init__(self, coordinator):
        self.coordinator = coordinator
        self._attr_unique_id = f"{coordinator.client_id}_{self._unique_suffix}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, coordinator.client_id)}
        )

    async def async_added_to_hass(self):
        self.async_on_remove(self.coordinator.add_listener(self.async_write_ha_state))


class LuxevaSafetySensor(_LuxevaProblemSensor):
    """Persistent safety shutdown state, available even when the heater is offline."""

    _attr_translation_key = "safety_shutdown"
    _unique_suffix = "safety_shutdown_active"

    @property
    def is_on(self):
        return self.coordinator.control.latched

    @property
    def extra_state_attributes(self):
        return {
            "power_cut_status": self.coordinator.control.power_cut_status,
            "upstream_switch": self.coordinator.control.power_switch,
        }


class LuxevaNotRespondingSensor(_LuxevaProblemSensor):
    """On while the heater sends status but does not apply HA's commands.

    A power cycle clears this state. The integration does not cut power
    itself; an automation can, triggered by this sensor.
    """

    _attr_translation_key = "not_responding"
    _unique_suffix = "not_responding"

    @property
    def is_on(self):
        return self.coordinator.control.not_responding

    @property
    def extra_state_attributes(self):
        control = self.coordinator.control
        return {
            "command": control.not_responding_command,
            "since": control.not_responding_since.isoformat()
            if control.not_responding_since
            else None,
        }
