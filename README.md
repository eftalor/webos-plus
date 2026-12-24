# <picture><source media="(prefers-color-scheme: dark)" srcset="docs/dark_logo.png"><img alt="webOS+ logo" src="docs/logo.png" height="32"></picture> LG webOS TV Plus

[![Release](https://img.shields.io/github/v/release/eftalor/webos-plus?style=flat-square)](https://github.com/eftalor/webos-plus/releases/latest)
[![Marketplace / HACS: custom](https://img.shields.io/badge/Marketplace%20%2F%20HACS-custom-41BDF5?style=flat-square)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=eftalor&repository=webos-plus&category=integration)
[![Home Assistant 2026.11+](https://img.shields.io/badge/Home%20Assistant-2026.11%2B-18BCF2?style=flat-square&logo=homeassistant&logoColor=white)](https://www.home-assistant.io/)
[![License: MIT](https://img.shields.io/github/license/eftalor/webos-plus?style=flat-square)](LICENSE)

**The LG webOS TV integration Home Assistant deserves.** Built on the same
[`aiowebostv`](https://github.com/home-assistant-libs/aiowebostv) library as the built-in
**LG webOS TV** integration, plus the things it doesn't do.

<p align="center"><img src="docs/dashboard.png" alt="The built-in dashboard: TV tile with volume, remote control, picture and sound settings, and a message box" width="640"></p>

## Highlights

- 🔌 **Off, not unavailable.** The TV stays usable while it's off, so dashboards and
  automations keep working.
- ⚡ **Turns on by itself.** Wake-on-LAN is built in; the MAC addresses are picked up
  while pairing.
- 🎛️ **Ready-made dashboard.** Remote control, picture and sound settings, TV health.
  Nothing else to install.
- 🖼️ **Picture and sound settings** as entities, in sync with the physical remote.
- 📱 **Browse apps and inputs** with their icons, tap to launch.
- 💬 **Messages on the TV.** Type in a box or send from automations; playback keeps going.
- 🩺 **Optional root agent** for rooted TVs: memory, CPU, network, storage and the real
  picture mode.

**Contents:** [Install](#install) · [Features](#features) ·
[Compared with the built-in integration](#compared-with-the-built-in-integration) ·
[Reference](#reference) · [Troubleshooting](#troubleshooting) · [Roadmap](#roadmap) ·
[Credits](#credits)

> Status: early (0.7.4), tested with Home Assistant 2026.11 and 2026.12.

| TV | webOS | Firmware |
| --- | --- | --- |
| LG UP75 (`55UP7550PVG`), 2021 | 6.0 (core `6.5.3-47`) | `03.53.45` |
| LG OLED B3 (`OLED77B36LA`), 2023 | 23 (core `10.3.1-3001`) | `33.31.61` |

Other LG webOS TVs should work the same way (the library is the one Home Assistant uses
for every webOS model), but haven't been verified. Reports are welcome in the issues.

## Install

[![Open your Home Assistant instance and open this repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=eftalor&repository=webos-plus&category=integration)

1. Click the button above, or in **Settings → Marketplace** (HACS before Home Assistant
   2026.11) add the custom repository `eftalor/webos-plus` (type Integration). You can also
   copy `custom_components/webos_plus` into your Home Assistant `config/custom_components/`
   by hand.
2. Download "LG webOS TV Plus" and restart Home Assistant.
3. Settings → Devices & services → Add integration → **LG webOS TV Plus**, or click:

   [![Open your Home Assistant instance and start setting up LG webOS TV Plus.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=webos_plus)

4. Enter the TV's IP address, press Submit, and accept the prompt on the TV.

On the TV, turn on **Turn on via Wi-Fi** (sometimes "Mobile TV On") so Wake-on-LAN works,
and give the TV a fixed IP address.

It can run next to the built-in integration (the TV accepts several paired apps).

## Features

### Dashboard

The integration ships a ready-made dashboard: a remote control, the TV's picture and sound
settings, and (with the root agent) a TV health section with memory, CPU and a Free up memory
button. Nothing else to install.

**Settings → Dashboards → Add dashboard → LG webOS TV Plus.** It finds every TV of this
integration by itself (one tab per TV) and updates when entities are added.

<details>
<summary>Options: one TV only, app buttons, color buttons</summary>

In the dashboard's raw configuration editor:

```yaml
strategy:
  type: custom:webos-plus
  entity: media_player.my_tv         # only this TV
  color_buttons: true                # show the RED/GREEN/YELLOW/BLUE buttons
  sources:                           # app buttons on the remote (exact app names on the TV)
    - {name: Netflix, icon: mdi:netflix}
    - {name: Prime Video, icon: amazon}
    - {name: Disney+, icon: disney}
    - {name: HBO Max, icon: mdi:movie-open-play}
```

Without `sources`, up to four of Netflix, YouTube, Prime Video, Disney+, HBO Max, Apple TV
and Spotify are shown, if installed on the TV. Built-in logos exist for `amazon`, `disney`,
`dazn` and `nowtv`; anything else uses an `mdi:` icon.

</details>

The remote is the [LG WebOS Remote Control card](https://github.com/madmicio/LG-WebOS-Remote-Control)
by madmicio, bundled unmodified (MIT license, see [Credits](#credits)). If you already
installed that card through HACS, your copy is used instead.

### Browse apps and inputs

The TV's more-info dialog gets **Browse media**: every app and input with its icon, tap to
launch. Sound mode is in the same dialog.

<p align="center"><img src="docs/browse.png" alt="Browse media: the TV's apps with their icons" width="360"><br><sub>Browse media: the TV's apps and inputs, tap to launch</sub></p>

### Picture and sound settings

Backlight, brightness, contrast, color, energy saving, picture mode, sound mode, sound
output, input, and a Screen switch that turns the panel off while sound keeps playing.

Settings are changed without root (the TV runs a `luna://` call on behalf of an
invisible notification) and are kept in sync by subscriptions, so changes made
with the physical remote show up immediately.

**Picture mode** can be set but not read back without root on webOS 6, so its
state is the last value set from Home Assistant, unless the optional root agent
is enabled (see below).

### Messages on the TV

Each TV gets two entities for this:

- **Message** (`text`): a text box. Type a message and press Enter; it shows on the TV.
  It is on the device page and on the built-in dashboard ("Message on TV"). To put it on
  your own dashboard, use an Entities card (the box is right in the card):

  ```yaml
  type: entities
  entities:
    - entity: text.my_tv_message
      name: Message on TV
  ```

- **On-screen message** (`notify`): for automations and scripts. (Home Assistant's own
  dialog for a notify entity has no text box, so use Message to type by hand.)

```yaml
action: notify.send_message
target:
  entity_id: notify.my_tv_on_screen_message
data:
  title: Laundry
  message: The washing machine is done
```

The TV shows it for a few seconds as a small popup in the corner; playback doesn't pause.
Works without the root agent. Sending while the TV is off is an error. Extra spaces and
line breaks are collapsed, and text longer than 250 characters is cut. The Message box
clears itself once the message is shown (if sending fails, what you typed stays).

### Root agent (optional, rooted TVs only)

On a TV rooted with [webOS Homebrew](https://www.webosbrew.org/) the integration can read
what SSAP won't tell it. It runs `tv/agent.sh` over SSH as the *forced command* of a key that
Home Assistant generates, so that key can only run the agent's fixed commands
(`version`, `stats`, `free-memory`) and never gets a shell. `stats` is polled every 30 s
while the TV is on and takes about a second on the TV. Network and storage need agent
version 2 (copy the new `tv/agent.sh` again after updating from 0.4.x).

**TV Stats app (coming soon):** webos-plus-stats is a separate
webOS app that shows these sensors as live graphs on the TV itself. While it is on screen the
integration polls the agent every 5 s instead of 30 s.

<details>
<summary>Set up the root agent</summary>

1. Copy `tv/agent.sh` to `/var/lib/webos-plus/agent` on the TV and `chmod 755` it.
2. In Home Assistant: the integration's **Configure** → tick **Root agent** → Submit.
   The next step shows a line beginning with `command="/var/lib/webos-plus/agent",...`.
3. Append that line to `/home/root/.ssh/authorized_keys` on the TV, then press Submit.
   The TV's SSH host key is pinned on the first successful test.

</details>

**Free up memory** closes apps left running in the background. It never closes the app on
screen, Home, inputs, Live TV, AirPlay or the screensaver.

## Compared with the built-in integration

| | Built-in `webostv` | LG webOS TV Plus |
|---|---|---|
| TV off | entity becomes *unavailable* | entity is **off**, everything stays usable |
| Turn on | needs your own Wake-on-LAN automation | **built in** (MACs are picked up while pairing) |
| Noticing the TV turned on | reconnect attempt every 10 s | cheap port check every 5 s, every 1 s after a turn-on request |
| Picture/sound settings | — | backlight, brightness, contrast, color, energy saving, sound mode, picture mode |
| Sound output | service call only | select entity |
| More-info popup | play/pause, volume, source | adds **Browse** (apps and inputs with their icons, tap to launch) and **sound mode** |
| Power state | on/off | sensor: on, screen off, standby, off |
| Pairing | 10 s to accept on the TV | 60 s |
| Messages on screen | — | type in a box, or `notify.send_message` from automations |
| Dashboard | — | **built in**: remote, settings, TV health |

## Reference

### Entities

- `media_player`: power, volume, apps and inputs (with the names set on the TV), app icon,
  media browser with app icons, sound mode
- `select`: input (HDMI, AV, ... with the names set on the TV), picture mode, sound mode,
  sound output, energy saving
- `number`: backlight, brightness (contrast and color are disabled by default)
- `switch`: screen (turn the panel off while sound keeps playing)
- `sensor`: power state, current app
- `notify`: on-screen message, a small popup in the corner of the screen that doesn't
  interrupt what's playing (`notify.send_message`; a title, if given, is put in front)
- `text`: message box; type a message and press Enter to show it on the TV

With the root agent: `sensor` free memory (attribute: top 5 processes), memory used,
swap used, CPU, Netflix memory, network in/out (Mbit/s), app and data storage used
(attributes: total/used/free), last boot, load (disabled by default); `button` free up
memory; and the picture mode select shows the TV's real value.

### Services

Same names and fields as the built-in integration, so remote cards written for it work
once their actions point at `webos_plus` instead of `webostv`:
`webos_plus.button` (`button: LEFT`), `webos_plus.command` (`command`, optional `payload`),
`webos_plus.select_sound_output` (`sound_output`).

<details>
<summary>Using the LG remote card on your own dashboard</summary>

The built-in dashboard does this for you. To use the
[LG WebOS Remote Control card](https://github.com/madmicio/LG-WebOS-Remote-Control) on a
dashboard of your own (it calls `webostv.*` directly), override each key, for example:

```yaml
keys:
  UP:
    service: webos_plus.button
    data: {entity_id: media_player.my_tv, button: UP}
  PLAY:
    service: webos_plus.command
    data: {entity_id: media_player.my_tv, command: media.controls/play}
```

</details>

## Troubleshooting

<details>
<summary><b>Turn on doesn't work</b></summary>

If everything works while the TV is on but it won't turn on from Home Assistant, check these
in order:

1. **The TV setting.** Wake-on-LAN is off by default. On webOS 23/24 (2023/2024 models) it is
   **Settings → All Settings → General → Devices → External Devices → TV On With Mobile →
   Turn on via Wi-Fi**; older models have it under General or Connection, sometimes called
   "Mobile TV On". Despite the name it is also the setting for wired Ethernet. If your menu
   has **Quick Start+**, turn it on too: it keeps the network awake in standby.
2. **The MAC addresses.** Open the integration's **Configure**. *MAC addresses* is filled in
   from what the TV reports while pairing; it must include the MAC of the connection the TV
   actually uses (wired or Wi-Fi). Add a missing one, comma separated.
3. **The network path.** The magic packet goes to `255.255.255.255` by default, which only
   reaches devices on the **same VLAN/subnet** as Home Assistant. Routers (UniFi included)
   don't pass broadcasts between VLANs, so with the TV on an IoT VLAN the packet never
   arrives. Put both on the same VLAN, or set *Broadcast address* to the TV's IP: a unicast
   packet crosses VLANs, but only while the router still knows the TV's MAC (minutes to
   hours after the TV goes off). If Home Assistant runs in Docker, it needs
   `network_mode: host`, or broadcasts don't leave the container.
4. **Test without this integration.** Developer tools → Actions →
   `wake_on_lan.send_magic_packet` with the TV's MAC (needs the `wake_on_lan` integration).
   If that doesn't wake the TV either, the cause is the TV or the network. If it does, please
   open an issue with a debug log:

   ```yaml
   logger:
     logs:
       custom_components.webos_plus: debug
   ```

   The line `sent Wake-on-LAN to [...] via ...` shows which MACs and address were used.

</details>

## Roadmap

- More picture settings (eye comfort, TruMotion, gamma, sleep timer, ...): in progress in
  [PR #1](https://github.com/eftalor/webos-plus/pull/1). Many webOS versions don't report
  these, so the work is in showing only what the TV can confirm.

## Credits

- **Remote control card:** [LG WebOS Remote Control](https://github.com/madmicio/LG-WebOS-Remote-Control)
  by Maurizio "madmicio" and contributors, MIT license. Version 2.1.0 is included unmodified
  as `custom_components/webos_plus/frontend/lg-remote-control.js`, together with its license
  (`frontend/LICENSE-lg-remote-control.txt`). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
- **Logo:** based on the webOS logo from the Home Assistant brands repository
  (`brands/webostv`), with a "+" added. webOS and LG are trademarks of LG Electronics; this
  project is not affiliated with or endorsed by LG.
- **TV library:** [aiowebostv](https://github.com/home-assistant-libs/aiowebostv), as used by
  Home Assistant's own LG webOS TV integration.

## License

MIT
