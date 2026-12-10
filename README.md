<p align="center">
  <img src="icon.png" alt="Luxeva Heater" width="120">
</p>

<h1 align="center">Luxeva Heater for Home Assistant</h1>

<p align="center">
  <b>Turn a Luxeva Wi-Fi infrared heater into a real room thermostat,<br>
  with a safety countdown that always runs on the device.</b>
</p>

<p align="center">
  <a href="https://github.com/gszigethy/HA-LuxevaHeater/releases"><img alt="Release" src="https://img.shields.io/github/v/release/gszigethy/HA-LuxevaHeater"></a>
  <a href="https://github.com/gszigethy/HA-LuxevaHeater/actions/workflows/quality.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/gszigethy/HA-LuxevaHeater/quality.yml?branch=main"></a>
  <a href="https://hacs.xyz"><img alt="HACS Default" src="https://img.shields.io/badge/HACS-Default-41BDF5.svg"></a>
  <a href="https://www.home-assistant.io"><img alt="Home Assistant 2026.11.0+" src="https://img.shields.io/badge/Home%20Assistant-2026.11.0%2B-blue"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-green.svg"></a>
</p>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=gszigethy&repository=HA-LuxevaHeater&category=integration"><img alt="Open in HACS" src="https://my.home-assistant.io/badges/hacs_repository.svg"></a>
  <a href="https://my.home-assistant.io/redirect/config_flow_start/?domain=luxeva_heater"><img alt="Add integration" src="https://my.home-assistant.io/badges/config_flow_start.svg"></a>
</p>

<p align="center">
  <a href="#features">Features</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#configuration">Configuration</a> ·
  <a href="#entities">Entities</a> ·
  <a href="#documentation">Documentation</a> ·
  <a href="#troubleshooting">Troubleshooting</a>
</p>

---

Control and monitor **Luxeva Wi-Fi infrared heaters** (such as the SMART-FR
series) from Home Assistant, through the Luxeva cloud or your own local MQTT
broker.

The official app only sets a heating level, timer and the heater's built-in
thermostat, and that thermostat measures the heater's own temperature rather than
the room's. This integration turns the heater into a proper room thermostat
using any HA temperature sensor, and always keeps a safety countdown running on
the device: if Home Assistant or the network fails, the heater switches itself
off within an hour.

> [!WARNING]
> **Remotely operating a heater can cause fire, injury or property damage.**
> Use it only with heaters suitable for unattended operation, keep combustible
> materials away, and follow the manufacturer's instructions. You accept these
> risks during setup. Some 2.0 features are not yet verified on hardware; see the
> [release notes](CHANGELOG.md).

> [!NOTE]
> This is an independent community project. It is **not affiliated with, endorsed
> by or supported by Luxeva** or its manufacturer. "Luxeva" is used only to identify
> compatible devices. Use of the Luxeva cloud remains subject to Luxeva's terms.

## Features

- 🌡️ **Room thermostat**: heat/off, target temperature and heating level P1–P6 in
  one climate entity, regulated by an external sensor of your choice.
- 🛡️ **Safety countdown**: a one-hour device timer renewed while heating, so a lost
  connection always ends in shutdown.
- ⏱️ **Timer sessions** of up to nine hours that survive HA restarts.
- 🔌 **Generic Thermostat support** through an actuator switch, for existing setups.
- 🏠 **Cloudless operation** with a local MQTT broker shared by several heaters.
- ⚡ **Safety shutdown** that cuts power through a separate smart plug or relay.
- 🔄 Live device state, also reflecting changes made with the remote or the app.

## Requirements

- Home Assistant 2026.11.0 or newer.
- A heater already connected to Wi-Fi with the official Luxeva app.
- The heater's MAC address, printed on its label.

## Installation

**HACS (recommended)**

1. Click **Open in HACS** above, or search for **Luxeva Heater** in HACS.
2. Download it. Beta versions appear when **Show beta versions** is enabled for the
   repository.
3. Restart Home Assistant.

**Manual**: copy `custom_components/luxeva_heater` into your configuration's
`custom_components` folder and restart Home Assistant.

## Configuration

Click **Add integration** above, or go to **Settings → Devices & services → Add
integration → Luxeva Heater**. Choose **Heater**, and enter:

1. **MAC address**, with or without separators, and an optional **name** such as
   Terrace or Patio. The name becomes the device name, so entity IDs read
   `climate.patio`.
2. Accept the safety disclaimer.
3. Heater settings:

| Setting | Description |
| --- | --- |
| Heating controller | **Luxeva climate** (recommended) regulates by itself. **Actuator** is for an existing Generic Thermostat helper. |
| Connection | Luxeva cloud, or a Local MQTT service you added first. |
| External room temperature sensor | Enables temperature regulation. Leave empty for manual level control. |
| Upstream power switch | Optional plug or relay that powers the heater; enables safety shutdown. |
| Temperature tolerance | Hysteresis around the target, default ±0.3 °C. |
| Minimum time between heating changes | Default 300 seconds. |
| Maximum sensor reading age | Stop heating if the sensor sends nothing for this long, default 60 minutes. Repeated identical readings count as fresh. Set it longer than your sensor's longest quiet period; 0 disables the check (not recommended). |
| Safety timer for remote/app starts | Give heating started outside HA a one-hour countdown. |

Add each heater separately. Change these settings later with **Configure**; saving
ends the current heating session and leaves the heater off.

Use only one controller per heater: before switching to Luxeva climate, turn off
any Generic Thermostat helper that controls it.

### Local MQTT (cloudless)

Add **Luxeva Heater → Local MQTT service** once, optionally letting it install and
prepare the Mosquitto app, then select it in each heater's settings. You must
redirect `iot.luxeva.com.tr` to your broker in your own DNS. If the heater and
Home Assistant are on separate VLANs, also allow the heater through your firewall to
the broker on TCP 1883. See [Local MQTT setup](docs/local-mqtt.md).

## Entities

| Entity | Description |
| --- | --- |
| Climate | Heat/off, level P1–P6 (preset) and, with a sensor, target temperature |
| Timer | User session of 0–9 hours; 0 cancels the limit |
| Timer Remaining | Device countdown, in minutes |
| User session remaining | Time left until the session deadline, in minutes |
| Thermostat | Device thermostat setpoint, or Disabled |
| Internal device temperature | The heater's own sensor (diagnostic, reads hotter than the room) |
| Actuator | On/off switch for a Generic Thermostat helper |
| Not responding | On while the heater sends status but ignores commands (Luxeva climate and Actuator modes) |
| Safety shutdown, Reset safety shutdown, Safety shutdown active | Only with an upstream power switch |

How these behave in detail (regulation, renewals, sessions, restarts, power cut)
is described in the [design document](docs/design.md).

## Upgrading from 1.x

Existing heaters keep working unchanged in **Compatibility** mode, with the same
entity IDs. New features are opt-in through **Configure**. Do not remove and re-add
your heaters. See the [migration guide](docs/migration.md).

## Documentation

| Document | Contents |
| --- | --- |
| [Release notes](CHANGELOG.md) | What changed in each version |
| [Migration guide](docs/migration.md) | Moving from 1.x, behavior changes, rollback |
| [Local MQTT setup](docs/local-mqtt.md) | Shared broker, Mosquitto preparation, DNS, troubleshooting |
| [Design](docs/design.md) | Functional and technical design: control modes, safety timer, sessions, power cut |
| [MQTT protocol](docs/mqtt-protocol.md) | Topics, status format, commands, connection details |
| [Infrared protocol](docs/ir-protocol.md) | Complete remote control specification, timings, checksum, encoder and decoder |
| [IR code map](docs/ir-codes.json) | Machine-readable button codes |
| [MQTT capture](docs/mqtt-capture.md) | How the MQTT commands were captured and correlated |
| [PCAP findings](docs/pcap-findings.md) | Device network behavior and connection details |
| [IR research](docs/ir-research.md) | How the remote was captured and identified |
| [IR captures](captures/smart-fr/2026-10-15/README.md) | Raw captured frames and decoding results |
| [Manufacturer manual](docs/manuals/luxeva-pro-smart-smarty-instruction.pdf) | Original heater manual; the remote is on printed page 14 |

## Troubleshooting

Enable debug logging and check **Settings → System → Logs**:

```yaml
logger:
  logs:
    custom_components.luxeva_heater: debug
```

A heater becomes unavailable after 30 seconds without status messages. Check that it
is powered and online, and for local MQTT, that DNS points it at your broker.

**Not responding** turns on when the heater stays online but ignores commands.
Often a later try works: Luxeva climate sends a missed start or stop again after
the minimum cycle interval (default 5 minutes). If the heater still ignores it, a
power cycle clears it. With the heater on a smart plug, an automation can do this.
The `for` delay is a bit longer than the minimum cycle, so the retry runs first:

```yaml
triggers:
  - trigger: state
    entity_id: binary_sensor.luxeva_heater_not_responding
    to: "on"
    for: "00:06:00"
actions:
  - action: switch.turn_off
    target:
      entity_id: switch.heater_plug
  - delay: "00:00:10"
  - action: switch.turn_on
    target:
      entity_id: switch.heater_plug
```

If this plug is also the upstream power switch, the power cut turns Luxeva climate
off; add a step that turns it on again once the heater reports.

## Development

```bash
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements_test.txt
.venv/bin/python -m pytest tests --cov=custom_components/luxeva_heater --cov-branch
.venv/bin/ruff check --select E4,E7,E9,F,B custom_components tests
.venv/bin/mypy custom_components/luxeva_heater --ignore-missing-imports --follow-imports skip
```

## Credits

- [IrpTransmogrifier](https://github.com/bengtmartensson/IrpTransmogrifier) by
  Bengt Mårtensson, whose protocol database identified the remote's encoding.
- [IRremoteESP8266](https://github.com/crankyoldgit/IRremoteESP8266), used for
  comparison during IR analysis.
- [Eclipse Paho](https://eclipse.dev/paho/) MQTT client,
  [ESPHome](https://esphome.io) for the IR capture firmware,
  [Home Assistant](https://www.home-assistant.io) and [HACS](https://hacs.xyz).
- The heater manual is the manufacturer's document, retrieved from a public source
  and included unmodified for reference.

## License

[MIT](LICENSE). The manufacturer's manual and third-party references remain the
property of their respective owners.
