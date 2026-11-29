"""MANYi Local sensor entities."""

from dataclasses import dataclass, replace

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.const import (
    PERCENTAGE,
    UnitOfElectricCurrent,
    UnitOfElectricPotential,
    UnitOfPower,
    UnitOfTemperature,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity import EntityCategory
from homeassistant.config_entries import ConfigEntry

from .const import CONF_INVERTERS, CONF_IP, CONF_NAME, CONF_PN, DOMAIN
from .hub import CollectorConfig, ManyiHub
from .settings import SETTINGS
from .registers import TELEMETRY_REGISTERS


@dataclass(frozen=True)
class ManyiSensorDescription(SensorEntityDescription):
    value_key: str = ""


INVERTER_SENSORS = (
    ManyiSensorDescription(
        key="output_voltage", value_key="inverter_output_voltage",
        translation_key="output_voltage",
        native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        device_class=SensorDeviceClass.VOLTAGE, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="work_state", value_key="work_state", translation_key="work_state",
    ),
    ManyiSensorDescription(
        key="grid_voltage", value_key="grid_voltage", translation_key="grid_voltage",
        native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        device_class=SensorDeviceClass.VOLTAGE, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="inverter_current", value_key="inverter_current",
        translation_key="inverter_current",
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=SensorDeviceClass.CURRENT, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="grid_current", value_key="grid_current", translation_key="grid_current",
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=SensorDeviceClass.CURRENT, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="load_current", value_key="load_current", translation_key="load_current",
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=SensorDeviceClass.CURRENT, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="inverter_power", value_key="inverter_power", translation_key="inverter_power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="grid_power", value_key="grid_power", translation_key="grid_power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="ac_output_power", value_key="ac_output_power",
        translation_key="ac_output_power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="inverter_apparent_power", value_key="inverter_apparent_power",
        translation_key="inverter_apparent_power",
        native_unit_of_measurement="VA", state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="grid_apparent_power", value_key="grid_apparent_power",
        translation_key="grid_apparent_power",
        native_unit_of_measurement="VA", state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="load_apparent_power", value_key="load_apparent_power",
        translation_key="load_apparent_power",
        native_unit_of_measurement="VA", state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="inverter_reactive_power", value_key="inverter_reactive_power",
        translation_key="inverter_reactive_power",
        native_unit_of_measurement="var", state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="grid_reactive_power", value_key="grid_reactive_power",
        translation_key="grid_reactive_power",
        native_unit_of_measurement="var", state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="load_reactive_power", value_key="load_reactive_power",
        translation_key="load_reactive_power",
        native_unit_of_measurement="var", state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="inverter_frequency", value_key="inverter_frequency",
        translation_key="inverter_frequency",
        native_unit_of_measurement="Hz",
        device_class=SensorDeviceClass.FREQUENCY, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="grid_frequency", value_key="grid_frequency",
        translation_key="grid_frequency",
        native_unit_of_measurement="Hz",
        device_class=SensorDeviceClass.FREQUENCY, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="inverter_temperature", value_key="inverter_temperature",
        translation_key="inverter_temperature",
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        device_class=SensorDeviceClass.TEMPERATURE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="transformer_temperature", value_key="transformer_temperature",
        translation_key="transformer_temperature",
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        device_class=SensorDeviceClass.TEMPERATURE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="dc_radiator_temperature", value_key="dc_radiator_temperature",
        translation_key="dc_radiator_temperature",
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        device_class=SensorDeviceClass.TEMPERATURE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="rated_power", value_key="rated_power", translation_key="rated_power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
    ),
    ManyiSensorDescription(
        key="battery_charged_energy", value_key="battery_charged_energy",
        translation_key="battery_charged_energy",
        native_unit_of_measurement="kWh", device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    ManyiSensorDescription(
        key="battery_discharged_energy", value_key="battery_discharged_energy",
        translation_key="battery_discharged_energy",
        native_unit_of_measurement="kWh", device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    ManyiSensorDescription(
        key="grid_imported_energy", value_key="grid_imported_energy",
        translation_key="grid_imported_energy",
        native_unit_of_measurement="kWh", device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    ManyiSensorDescription(
        key="grid_exported_energy", value_key="grid_exported_energy",
        translation_key="grid_exported_energy",
        native_unit_of_measurement="kWh", device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    ManyiSensorDescription(
        key="load_energy", value_key="load_energy", translation_key="load_energy",
        native_unit_of_measurement="kWh", device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    ManyiSensorDescription(
        key="self_use_energy", value_key="self_use_energy",
        translation_key="self_use_energy",
        native_unit_of_measurement="kWh", device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
)

MPPT_SENSORS = (
    ManyiSensorDescription(
        key="radiator_temperature", translation_key="radiator_temperature",
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        device_class=SensorDeviceClass.TEMPERATURE, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="pv_voltage", translation_key="pv_voltage",
        native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        device_class=SensorDeviceClass.VOLTAGE, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="charger_current", translation_key="charger_current",
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=SensorDeviceClass.CURRENT, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="charger_power", translation_key="charger_power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="accumulated_energy", translation_key="accumulated_energy",
        native_unit_of_measurement="kWh", device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    ManyiSensorDescription(
        key="estimated_output_power", translation_key="estimated_output_power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER, state_class=SensorStateClass.MEASUREMENT,
    ),
)

BATTERY_SENSORS = (
    ManyiSensorDescription(
        key="bms_battery_voltage", value_key="bms_battery_voltage",
        translation_key="bms_battery_voltage",
        native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        device_class=SensorDeviceClass.VOLTAGE, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="bms_battery_current", value_key="bms_battery_current",
        translation_key="bms_battery_current",
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=SensorDeviceClass.CURRENT, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="inverter_battery_power", value_key="inverter_battery_power",
        translation_key="inverter_battery_power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="inverter_battery_voltage", value_key="inverter_battery_voltage",
        translation_key="inverter_battery_voltage",
        native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        device_class=SensorDeviceClass.VOLTAGE, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="inverter_battery_current", value_key="inverter_battery_current",
        translation_key="inverter_battery_current",
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=SensorDeviceClass.CURRENT, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="bms_battery_temperature", value_key="bms_battery_temperature",
        translation_key="bms_battery_temperature",
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        device_class=SensorDeviceClass.TEMPERATURE, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="bms_soc", value_key="bms_soc", translation_key="bms_soc",
        native_unit_of_measurement=PERCENTAGE,
        device_class=SensorDeviceClass.BATTERY, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="bms_soh", value_key="bms_soh", translation_key="bms_soh",
        native_unit_of_measurement=PERCENTAGE, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="bms_calculated_power", value_key="bms_calculated_power",
        translation_key="bms_calculated_power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER, state_class=SensorStateClass.MEASUREMENT,
    ),
)

TOTAL_SENSORS = (
    ManyiSensorDescription(
        key="pv_total_charger_power", value_key="pv_total_charger_power",
        translation_key="pv_total_charger_power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER, state_class=SensorStateClass.MEASUREMENT,
    ),
    ManyiSensorDescription(
        key="pv_cumulative_energy", value_key="pv_cumulative_energy",
        translation_key="pv_cumulative_energy",
        native_unit_of_measurement="kWh", device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
)


SETTING_SENSORS = tuple(
    ManyiSensorDescription(
        key=setting.key,
        translation_key=setting.key,
        entity_category=EntityCategory.DIAGNOSTIC,
        native_unit_of_measurement=setting.unit,
    )
    for setting in SETTINGS
)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    hub: ManyiHub = hass.data[DOMAIN][entry.entry_id]
    configs = {
        item[CONF_IP]: CollectorConfig(
            name=item[CONF_NAME], ip=item[CONF_IP], pn=item[CONF_PN],
            wire_mode=item["wire_mode"], slave_id=item["slave_id"],
        )
        for item in entry.data[CONF_INVERTERS]
    }
    entities = []
    for config in configs.values():
        entities.extend(
            ManyiSensor(hub, config, description)
            for description in INVERTER_SENSORS
        )
        for channel in (1, 2):
            entities.extend(
                ManyiSensor(
                    hub,
                    config,
                    replace(description, translation_key=f"mppt{channel}_{description.key}"),
                    channel,
                )
                for description in MPPT_SENSORS
            )
        entities.extend(
            ManyiSensor(hub, config, description)
            for description in BATTERY_SENSORS + TOTAL_SENSORS + SETTING_SENSORS
        )
    async_add_entities(entities)


class ManyiSensor(SensorEntity):
    entity_description: ManyiSensorDescription
    _attr_has_entity_name = True
    _attr_should_poll = False

    def __init__(
        self,
        hub: ManyiHub,
        config: CollectorConfig,
        description: ManyiSensorDescription,
        channel: int | None = None,
    ) -> None:
        self._hub = hub
        self._config = config
        self.entity_description = description
        self._channel = channel
        suffix = f"mppt{channel}_" if channel is not None else ""
        key = description.value_key or suffix + description.key
        self._value_key = key
        self._setting = next((item for item in SETTINGS if item.key == key), None)
        self._registers = ((self._setting.address,) if self._setting is not None
                           else TELEMETRY_REGISTERS.get(description.translation_key, ()))
        self._attr_unique_id = f"{config.pn}_{key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, config.pn)},
            manufacturer="MANYi",
            name=config.name,
            serial_number=config.pn,
        )

    @property
    def available(self) -> bool:
        # A communication outage freezes the last measurement. Explicit missing
        # data and sensors never read successfully remain unavailable.
        return self.native_value is not None

    @property
    def native_value(self) -> int | float | str | None:
        return self._hub.states[self._config.ip]["values"].get(self._value_key)

    @property
    def extra_state_attributes(self) -> dict:
        ip = self._config.ip
        state = self._hub.states[ip]
        updated = self._hub.value_updated[ip].get(self._value_key)
        error = (self._hub.settings_errors[ip].get(self._setting.address)
                 if self._setting is not None else None)
        # A reconnect does not make cached data fresh until it is read again.
        stale = (self.native_value is None or not state["connected"] or updated is None or bool(error)
                 or updated < state.get("session_started", ""))
        attributes = {
            "dongle_connected": state["connected"],
            "data_stale": stale,
            "last_successful_update": updated,
        }
        if len(self._registers) == 1:
            attributes["register"] = self._registers[0]
        elif self._registers:
            attributes["source_registers"] = list(self._registers)
        if self._setting is not None:
            attributes.update(
                raw_value=self._hub.settings_raw[ip].get(self._setting.address),
                verification="compare_with_inverter_menu",
                last_read_error=error,
            )
            if self._setting.bit is not None:
                attributes["bit"] = self._setting.bit
        return attributes

    async def async_added_to_hass(self) -> None:
        self.async_on_remove(
            self._hub.async_add_listener(self._config.ip, self.async_write_ha_state)
        )
