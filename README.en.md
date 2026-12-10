# MOVA Pet for Home Assistant

[Deutsch](README.md) · [MIT License](LICENSE) · [Changelog](CHANGELOG.md)

MOVA Pet is an unofficial Home Assistant integration for MOVA litter boxes and pet feeders. It reads data from your MOVAhome account and displays pet profiles, device readings, and locally archived activity in a dedicated dashboard.

![Live Home Assistant screenshot showing Sarabi's profile and statistics](docs/screenshots/tiere.png)

Captured on a live Home Assistant installation on 10 December 2026 during development. In 1.0.0, device assignment is in the settings dialog and history is under **Tiere** (Pets). The dashboard currently uses German labels.

## Supported devices

| Model | Features and verification |
| --- | --- |
| **LB10 Air** · `mova.litterbox.q2507` | Tested on hardware. Visits, urine/stool categories, weight, cleaning, and available maintenance readings. |
| **LR10 Prime** · `mova.litterbox.q2504w` | Read support based on reference data. Hardware verification is pending. |
| **NutriPal 10 Ultra** · `mova.feeder.q2503` | Tested on hardware. Bowl weight, dispensing events, bowl-based meal detection, and optional live camera. |
| **PF10 Pro and other models** | The PF10 Pro cloud model ID and sensor mappings still need confirmation. Administrators can see detected `mova.feeder.*` and `mova.litterbox.*` models in the device inventory. |

Litter-box visits are associated with the pet ID MOVA returns. Practical testing to date used **one cat**. Bowl-weight changes are reported at the feeder. A local device assignment alone cannot establish which pet ate a measured meal.

## Installation

Requires Home Assistant **2026.12.1** or later and a MOVAhome account with your devices already added. The Europe server was tested on hardware. The United States and China servers are selectable and await hardware verification.

### Marketplace

1. Open [MOVA Pet in Home Assistant Marketplace](https://my.home-assistant.io/redirect/marketplace_repository/?owner=Hallowed86&repository=ha-mova-pet&category=integration), or add `Hallowed86/ha-mova-pet` as an **Integration** under **Settings → Marketplace → Custom repositories**.
2. Install MOVA Pet and restart Home Assistant if prompted.
3. Go to **Settings → Devices & services → Add integration** and choose **Mova Pet**.
4. Select your account server and sign in with your MOVAhome email and password.

### Manual installation

Download `mova-pet-1.0.0.zip` from [GitHub Releases](https://github.com/Hallowed86/ha-mova-pet/releases). Extract it, copy the `custom_components/mova_pet` folder into `/config/custom_components/` and restart Home Assistant. Set up **Mova Pet** under **Devices & services**.

### Upgrade an existing installation

Update through Marketplace or, for a manual installation, replace `/config/custom_components/mova_pet` and restart Home Assistant. Keep the existing integration entry and local archive to preserve profile settings and history.

## Using the dashboard

- **Heute** (Today) shows your pet, recent weight, activity, meals, and device readings.
- **Tiere** (Pets) contains profiles, weight history, and visit statistics. The date filter runs from today to 365 days, depending on local data availability.
- **Geräte** (Devices) shows each model and its available readings. You can open the NutriPal in Home Assistant's native camera view from here.
- **Einstellungen** (Settings) opens the theme, accent, visibility, and device assignment options. Display preferences are saved per browser. The sidebar entry is enabled by default and can be turned off in integration options. Pet profiles and archive views are available to Home Assistant administrators.

More live screenshots show [history](docs/screenshots/verlauf.png), [settings](docs/screenshots/einstellungen.png), and [Sarabi's device assignments](docs/screenshots/geraetezuordnung.png).

## History and camera

The local archive grows as events are collected. Automatic litter-box backfill checks the **last 30 calendar days** in the background, matches visits by device and timestamp, and saves its progress. The 30-day window is the integration's query range. The results depend on the data MOVA still returns.

The **experimental NutriPal live camera** requires a separate, working XP2P runtime from [homeassistant-dreamelawnmower](https://github.com/EvotecIT/homeassistant-dreamelawnmower). It was tested on Home Assistant OS with ARM64. This release contains no native camera libraries. The stream starts on demand through **Live-Kamera öffnen** (Open live camera). **Event photos are work in progress.**

## Getting help

In a [GitHub issue](https://github.com/Hallowed86/ha-mova-pet/issues), include the device model, firmware, Home Assistant version, and steps to reproduce the issue. You can attach a diagnostic export from **Devices & services → Mova Pet → Download diagnostics**. The MOVA Pet section contains technical status information only. Home Assistant may add its own system information. Check the file for personal information before posting it publicly.

## Credits and license

- [knowald/ha-mova-litterbox](https://github.com/knowald/ha-mova-litterbox) and [cookiebytespt/homeassistant-mova-litter-box](https://github.com/cookiebytespt/homeassistant-mova-litter-box) were references for litter-box models and properties.
- [marcschwaiger/ha-mova-lr10](https://github.com/marcschwaiger/ha-mova-lr10) provided reference material for the LR10 Prime and read-only MOVAhome routes.
- [EvotecIT/homeassistant-dreamelawnmower](https://github.com/EvotecIT/homeassistant-dreamelawnmower) and [okolbu/ha-dreame-a2-mower](https://github.com/okolbu/ha-dreame-a2-mower) provided XP2P camera references.
- [HomePanel](https://github.com/timmo001/home-panel) and Home-Next inspired the dashboard and settings layout.

MOVA Pet is released under the [MIT License](LICENSE). See [third-party notices](THIRD_PARTY_NOTICES.md) for applicable notices and attribution.
