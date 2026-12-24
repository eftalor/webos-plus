# Changelog

## 0.7.4 - 2026-12-24

- **Changed: the media player's `sound_mode` attribute now shows the label from its sound
  mode list** (for example "Cinema") instead of the TV's raw value ("movie"). **Automations
  and templates that compare `sound_mode` to "movie" must now use "Cinema"**; the same goes
  for the other modes ("news" is now "Clear voice", "standard" is "Standard"). The Sound
  mode `select` entity keeps the raw values.
- Fixed: the integration now reconnects to TVs that accept connections only on port 3001.
  Before, it checked only port 3000 and kept showing such a TV as off.
- Fixed: when the TV has forgotten the pairing key, Home Assistant now asks you to pair
  again. With `aiowebostv` 1.x this happens after three connection attempts in a row that
  wait for the prompt on the TV; 2.x (Home Assistant 2026.12) waits for the prompt itself.
- Fixed: a failed connection with `aiowebostv` 2.x is handled as "TV not ready" instead of
  logging "Unexpected error fetching ... data".
- Fixed: Free up memory closes nothing when the root agent can't tell which app is on
  screen; before, it could close that app. **Root agent users: copy the new `tv/agent.sh`
  to the TV** (`/var/lib/webos-plus/agent`, agent version 3).
- Manifest: `asyncssh` is listed as a logger.

## 0.7.3 - 2026-12-20

- Picture mode and Sound mode: three options now show the TV's own value in the UI instead
  of a label: **filmMaker** (was "Filmmaker"), **aiSoundPlus** (was "AI Sound Pro") and
  **aiSound** (was "AI Sound"). Home Assistant's checks accept only lowercase translation
  keys. **States and services are unchanged, so automations keep working.**
- The manifest now has a category (`media_entertainment.tv_streaming`, the same as the core
  LG webOS TV integration).
- CI: HACS and hassfest validation run on every push and pull request, and every day. No
  check is ignored. This prepares the integration for the HACS default catalog.

## 0.7.2 - 2026-12-16

- Built-in dashboard: TV health no longer has a Netflix tile (Free memory covers it; the
  Free memory sensor's top processes still name Netflix when it uses a lot). The Netflix
  memory sensor stays.
- The Free memory button is now called **Free up memory**, so it isn't confused with the
  Free memory sensor (only the name changes; the entity ID stays).
- README: highlights, a contents line, a section per feature, and collapsible reference
  and troubleshooting.

## 0.7.1 - 2026-12-16

- Built-in dashboard: the Screen tile has an on/off switch row, so it is the same height as
  the Input tile next to it.
- README: screenshots of the dashboard and the media browser, badges, and Install moved up
  with the Marketplace button.

## 0.7.0 - 2026-12-16

- New `text` entity **Message**: type a message and press Enter to show it on the TV.
  0.6.0 said the On-screen message dialog had a box to type in; it doesn't (Home
  Assistant's notify dialog only shows when it was last used), so this is the way to send
  by hand. The box clears itself after a successful send (the sent text stays in the
  history). The built-in dashboard's "Message on TV" row now uses it.
- On-screen messages: extra spaces and line breaks are collapsed, text over 250
  characters is cut with "…", and an empty message is an error. The notify entity now
  declares title support, so the action form offers a Title field. (Ideas from
  @int21asm's PR #1.)

## 0.6.0 - 2026-12-11

- New `notify` entity **On-screen message**: `notify.send_message` shows a small popup
  (webOS toast) in the corner of the screen without interrupting playback. A title, if
  given, is put in front of the message. No root needed. Sending while the TV is off
  raises an error.
- Built-in dashboard: a "Message on screen" tile in Picture & sound; tap it to type and
  send.

## 0.5.1 - 2026-11-17

- Brand images (`brand/`): the webOS logo with a red "+", in light and dark variants, so
  Settings -> Devices & services shows a logo instead of "icon not available" (needs HA's
  local brand support, 2026.11).
- README: My Home Assistant buttons to open this repository in Marketplace/HACS and to
  start the integration setup.

## 0.5.0 - 2026-11-13

- Agent version 2: `stats` also returns network byte counters and storage (apps `/media`,
  data `/var`, `/tmp`). Copy the new `tv/agent.sh` to the TV.
- New sensors (root agent): Network in, Network out (Mbit/s, average since the previous
  poll), App storage used, Data storage used (%, attributes total/used/free MiB).
- The agent is polled every 5 s while the TV Stats app (webos-plus-stats) is in the
  foreground, every 30 s otherwise.
- New **Input** select (HDMI, AV, ... with the names set on the TV) replaces the "Show
  inputs" button, which failed on webOS 6 ("Not allowed to call method specified in the
  uri": the TV refuses `surfacemanager/showInputPicker` from an alert). The dashboard's
  Inputs tile is now an Input dropdown. While an app is in front, the select shows that
  app (added as an extra option) instead of "unknown". The old button entity can be deleted.
- The dashboard script URL is keyed on the file's content, so browsers load a changed
  dashboard without waiting for a version bump (it is cached for 31 days).

## 0.4.0 - 2026-11-12

- Built-in dashboard: Settings → Dashboards → Add dashboard → **LG webOS TV Plus** builds a
  page per TV (remote, picture and sound settings, TV health with the root agent).
  Options: `entity`, `sources`, `color_buttons`.
- Bundles the [LG WebOS Remote Control card](https://github.com/madmicio/LG-WebOS-Remote-Control)
  2.1.0 by madmicio, unmodified, MIT license (see `THIRD_PARTY_NOTICES.md`). An already
  installed copy (HACS) takes precedence.

## 0.3.1 - 2026-11-12

- `top_processes` adds up processes that share a name (WebAppMgr runs one per web app).

## 0.3.0 - 2026-11-12

- Optional root agent for rooted TVs (`tv/agent.sh` over SSH, forced command of a key
  generated by the integration, host key pinned on first use): free memory, memory used,
  swap used, CPU, Netflix memory, last boot, load sensors; Free memory button; the picture
  mode select reads the TV's real value.

## 0.2.1 - 2026-11-12

- Secondary entities marked as config/diagnostic, so the auto-generated Overview shows only
  the TV.

## 0.2.0 - 2026-11-12

- Media browser with app and input icons, sound mode in the media player, services
  `button`, `command`, `select_sound_output` compatible with the built-in integration.

## 0.1.0 - 2026-11-12

- First version: off instead of unavailable, built-in Wake-on-LAN with fast reconnect,
  60 s pairing window, picture/sound settings as entities (live via subscriptions, written
  without root), screen switch, input picker, power state and current app sensors.
