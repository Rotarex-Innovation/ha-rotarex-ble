# Rotarex DIMES SRG Bluetooth for Home Assistant

Read gas cylinders and tanks fitted with a [Rotarex Dimes Wave](https://rotarexsrg.com/category/digital-measurement-system) level sensor directly over Bluetooth. Home Assistant reads the gas level and the battery level that the sensor broadcasts, without a phone, an account, or an internet connection.

## Which one should I use?

Rotarex sensors can be added to Home Assistant in two ways:

| | Rotarex DIMES SRG Bluetooth | [Rotarex DIMES SRG](https://github.com/Rotarex-Innovation/ha-rotarex) |
| --- | --- | --- |
| How it gets the readings | Directly from the sensor over Bluetooth | From the Rotarex cloud, after the ROTAREX DIMES app syncs your tanks |
| Where the sensor must be | Within Bluetooth range of Home Assistant or of a Bluetooth proxy | Anywhere, as long as a phone with the app comes near it |
| Phone and account | Not needed | Needed |
| Update speed | As soon as the sensor broadcasts a new value | After the app syncs, then up to 15 minutes |

Use this integration when your sensors stay near Home Assistant, for example at home or in a camper with Home Assistant on board. Use the cloud integration to follow sensors that are somewhere else, for example on a camping site while Home Assistant is at home. You can use both at the same time.

## Installation

Home Assistant 2026.11 or later is required. The integration is available in English, French, German, Spanish, Russian and Slovak, like the ROTAREX DIMES app, and follows the language of your Home Assistant user.

For a step-by-step guide with screenshots, covering both this integration and the cloud one, see the [installation guide](https://rotarex-innovation.github.io/ha-rotarex/).

[![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=Rotarex-Innovation&repository=ha-rotarex-ble&category=integration)

1. In Home Assistant, go to **Settings** > **Marketplace** and search for **Rotarex**.
2. Select **Rotarex DIMES SRG Bluetooth** and install it.
3. Restart Home Assistant.

You can also open it directly with the button above.

## Prerequisites

1. A working [Bluetooth](https://www.home-assistant.io/integrations/bluetooth/) setup in Home Assistant, either with a local Bluetooth adapter or with an [ESPHome Bluetooth proxy](https://www.home-assistant.io/integrations/bluetooth/#remote-adapters-bluetooth-proxies) near the sensor. Passive scanning is enough.
2. The sensor installed on the cylinder or tank and powered. It does not need to be paired with the ROTAREX DIMES app.
3. If you use the app: the unit and the tank type of the sensor, as selected in the app. Home Assistant uses them to show the same level as the app.

## Configuration

After installation, Home Assistant discovers the sensors automatically when they are in Bluetooth range. Each sensor appears as **Dimes Wave** followed by the last four characters of its Bluetooth address, for example **Dimes Wave B403**. You can also add one from **Settings** > **Devices & services** > **Add integration** > **Rotarex DIMES SRG Bluetooth**.

| Field | Description |
| --- | --- |
| Unit | The unit selected in the ROTAREX DIMES app: **Europe (L/kg)** or **Other (GAL/Lbs)**. |
| Tank type | The tank type selected for this sensor in the ROTAREX DIMES app: **Camping Cylinder**, **Camping Smart**, or **Camping Tank**. |

To change them later, go to **Settings** > **Devices & services** > **Rotarex DIMES SRG Bluetooth**, and select **Configure** next to the sensor. The integration reloads with the new settings.

## Entities

The integration creates a device for each sensor, with the following sensors:

| Sensor | Description |
| --- | --- |
| Level | The amount of gas left, in %, converted from the raw sensor value with the same rules as the ROTAREX DIMES app. |
| Battery | The battery level of the sensor, in %. Diagnostic entity. |
| Signal strength | The Bluetooth signal strength, in dBm. Diagnostic entity, disabled by default. |

## Example: get notified when a cylinder is running low

```yaml
alias: "Notify when the barbecue cylinder is running low"
triggers:
  - trigger: numeric_state
    entity_id: sensor.barbecue_cylinder_level
    below: 20
actions:
  - action: notify.send_message
    target:
      entity_id: notify.my_device
    data:
      message: "The barbecue gas cylinder is below 20%. Time to replace it."
```

## Data updates

The sensor broadcasts its readings continuously over Bluetooth and measures the gas level again about every 20 minutes. Home Assistant listens to these broadcasts and updates the entities as soon as a new value arrives. The integration does not connect to the sensor, so it does not drain its battery and does not prevent the ROTAREX DIMES app from using it.

## Known limitations

- The sensor must stay within Bluetooth range of Home Assistant or of a Bluetooth proxy. When it is out of range, its entities become unavailable. To follow a sensor that is far away, use [Rotarex DIMES SRG](https://github.com/Rotarex-Innovation/ha-rotarex).
- The tank names from the ROTAREX DIMES app are not broadcast by the sensor. You can rename the devices in Home Assistant.
- The integration does not know the unit and tank type selected in the app. If they differ from the settings in Home Assistant, the level in Home Assistant differs from the level in the app.

## Troubleshooting

### No Dimes Wave sensor appears in Home Assistant

1. Make sure the integration is installed and Home Assistant was restarted.
2. Make sure the [Bluetooth](https://www.home-assistant.io/integrations/bluetooth/) integration is set up and has at least one working adapter or proxy.
3. Move the sensor, or a Bluetooth proxy, closer to Home Assistant.
4. Check that the sensor has working batteries.

### The level is different from the app

The level depends on the unit and the tank type. In the ROTAREX DIMES app, check the unit and the tank type of the sensor, then select the same values in the options of the sensor in Home Assistant.

### The entities are unavailable

Home Assistant has not received a broadcast from the sensor for a while. Make sure the sensor is within range of Home Assistant or of a Bluetooth proxy, and check its batteries.

## Reporting a problem

1. Go to **Settings** > **Devices & services** > **Rotarex DIMES SRG Bluetooth**.
2. Open the three dots menu and select **Download diagnostics**.
3. Open an issue at https://github.com/Rotarex-Innovation/ha-rotarex-ble/issues and attach the file.

The diagnostics file never contains your password or email address.

## Removal

1. Go to **Settings** > **Devices & services**, select **Rotarex DIMES SRG Bluetooth**, and delete each sensor.
2. To remove the files, uninstall **Rotarex DIMES SRG Bluetooth** from **Settings** > **Marketplace**.

## Issues

Report problems at https://github.com/Rotarex-Innovation/ha-rotarex-ble/issues.

## License

MIT, see [LICENSE](LICENSE). This integration is made and supported by Rotarex, not by the Home Assistant project.
