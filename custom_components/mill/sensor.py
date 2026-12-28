"""Sensor platform for mill."""
from __future__ import annotations

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.util import dt as dt_util

from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import MillConfigEntry, MillDataUpdateCoordinator
from .entity import MillEntity

ENTITY_DESCRIPTIONS = (
    SensorEntityDescription(
        key="massInBucket",
        name="Mass In Bucket",
        icon="mdi:list-status",
        device_class=SensorDeviceClass.WEIGHT,
        native_unit_of_measurement="kg",
    ),
    SensorEntityDescription(
        key="massAddedSinceBucketEmpty",
        name="Mass Added Since Bucket Empty",
        icon="mdi:pail-plus",
        device_class=SensorDeviceClass.WEIGHT,
        native_unit_of_measurement="kg",
    ),
    SensorEntityDescription(
        key="bucketFullness",
        name="Bucket Fullness",
        icon="mdi:delete-variant",
    ),
    SensorEntityDescription(
        key="grinderState",
        name="Grinder State",
        icon="mdi:hydro-power",
    ),
    SensorEntityDescription(
        key="currentCycleEndTime",
        name="Cycle End Time",
        icon="mdi:clock",
        device_class=SensorDeviceClass.TIMESTAMP,
    ),
    SensorEntityDescription(
        key="carbonFilterStatus",
        translation_key="carbon_filter_status",
        icon="mdi:air-filter",
        device_class=SensorDeviceClass.ENUM,
        options=["good", "running_low", "expired"],
    ),
    SensorEntityDescription(
        key="carbonFilterHours",
        name="Carbon Filter Hours",
        icon="mdi:air-filter",
        device_class=SensorDeviceClass.DURATION,
        state_class=SensorStateClass.TOTAL_INCREASING,
        native_unit_of_measurement="h",
    ),
    SensorEntityDescription(
        key="impactEnergyTotalKwh",
        name="Total Energy Use",
        icon="mdi:lightning-bolt",
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        native_unit_of_measurement="kWh",
    ),
    SensorEntityDescription(
        key="impactEnergyCurrentMonthKwh",
        name="Current Month Energy Use",
        icon="mdi:calendar-month",
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        native_unit_of_measurement="kWh",
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: MillConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the sensor platform."""
    coordinator = entry.runtime_data
    async_add_entities(
        MillSensor(
            coordinator=coordinator,
            entity_description=entity_description,
            device=device
        )
        for entity_description in ENTITY_DESCRIPTIONS
        for device, data in coordinator.data.items()
        # Only offer the filter sensors to devices Mill has filter data for.
        if not entity_description.key.startswith("carbonFilter")
        or entity_description.key in data
    )


class MillSensor(MillEntity, SensorEntity):
    """mill Sensor class."""

    def __init__(
        self,
        coordinator: MillDataUpdateCoordinator,
        entity_description: SensorEntityDescription,
        device,
    ) -> None:
        """Initialize the sensor class."""
        super().__init__(coordinator,entity_description,device)

    @property
    def native_value(self):
        """Return the native value of the sensor."""
        desc = self.entity_description
        if self.entity_description.device_class == SensorDeviceClass.TIMESTAMP:
          str_val = self.coordinator.data.get(self.device, {}).get(desc.key)
          if str_val:
            value = dt_util.parse_datetime(str_val)
          else:
            value = None
        else:
          value = self.coordinator.data.get(self.device, {}).get(desc.key)
        if isinstance(value, dict):
            value = value.get('reported')
        return value
