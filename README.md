# SPAppstore apps

The repository that [Homebrew](https://github.com/aaayd/SPAppstore), the app installer for Volvo Sensus head units, starts with.
If it is not in your list: open **Homebrew**, then **Repositories**, **Add repository**, and type `aaayd/SPAppstore-Repo`.

With Homebrew 1.7.0 or later, a tap on an app opens its page, with pictures and what is new in each version. The same pages are linked here.

| App | Version | IHU | By | Source |
|---|---|---|---|---|
| [Android Auto+](pages/0x000000DA/README.md) ([changes](pages/0x000000DA/CHANGELOG.md)) | 4.0.0 | 3.0, 3.1, 3.2 | aaayd | [Source](sources/AndroidAutoPlus-4.0.0.zip), also on [GitHub](https://github.com/aaayd/SensusAndroidAutoPlus) ([GPL 3.0](licenses/androidautoplus.txt)). Android Auto on the full screen, by cable or Wi-Fi, with the voice button on the steering wheel (hold it) and [music, turns and a map on the driver display](https://github.com/aaayd/SensusAndroidAutoPlus/blob/main/docs/DETAILS.md#the-driver-display), made after [OpenAuto Prodigy](https://github.com/mrmees/openauto-prodigy). New in 4.0.0: a new first page, a switch between the car's sound and the phone's, telephone calls through the car, the next turn on the head-up display, CarLife for phones without Android Auto, and [much more](pages/0x000000DA/CHANGELOG.md). **You need:** an IHU 3.0, 3.1 or 3.2 that has the car's own Android Auto, with its auto-launch turned off; an Android phone with Android Auto set up; a USB data cable in the socket the car's own Android Auto uses. No certificate needed: the public one of aasdk is in it. Unofficial, not affiliated with Google |
| CarPlay Full | 0.8.9 | 3.0, 3.1, 3.2 | nis057489 | [Sensus_Fullscreen_Carplay](https://github.com/nis057489/Sensus_Fullscreen_Carplay) ([GPL 2.0](licenses/carplay-full.txt), cut down from [Lysview](https://github.com/Lystic317/lysviewv2.0) by Zephyre195, on [CarPlay Core](https://github.com/nis057489/Sensus-CarPlay-Core)). One tap to CarPlay in full view, and live in the tile on the home screen. For units with CarPlay enabled. **Runs in cars with a 3.0, a 3.1 and a 3.2, as owners told us.** On a 3.0 CarPlay is in full view only, with no tile. Uninstall Lysview first: only one of the two can run. Off until you turn it on: [the iPhone's map on the 12.3" driver display](https://github.com/nis057489/Sensus_Fullscreen_Carplay#the-map-on-the-driver-display-experiment), an experiment that may stutter, freeze or stop CarPlay. It needs **Show Map** in the car's own driver display settings. New in 0.8.8, and not tried in a car yet: on a car whose CarPlay program is not known, the app shows one line of numbers to report, from which support can often be added; on a 3.2 a wireless adapter should no longer bring up the car's own CarPlay page in place of the app, apart from the first time, by alew3; and after the app was used, the car's own CarPlay should no longer stay black, also by alew3. New in 0.8.6, and not tried in a car yet: the app goes to full view every time it is opened, with or without an iPhone, and comes back to it after a long call, by alew3; and the settings have switches. New in 0.8.5, which works in an XC40 with a 3.2: the map on the driver display is no longer turned off for good when a wireless adapter loses the iPhone several times in a row. New in 0.8.4, and not seen in a car yet: the border around the turns there can be made thinner, which makes their text smaller too. New in 0.8.3, run in an XC40 with a 3.2: what the iPhone's map on the driver display shows can be chosen on the app's page while no iPhone is connected: the map, the next turn or both, where the turn stands, the time of arrival, and the zoom; made for Apple Maps, as Google Maps may ignore all but the zoom, and Waze has no zoom. New in 0.8.2: a picture reaches the decoder about 6 ms sooner, as measured in an emulator, and a tap right after CarPlay appears is not lost. New in 0.8.1: the part that shows CarPlay is rewritten in a clearer structure, with no new feature; it ran well in an XC40 with a 3.2, and has not been tried on a 3.0 or 3.1 yet. 0.8.1 and 0.6.18 stay in the list to go back to. New in 0.7: a long swipe that begins outside the picture does not move CarPlay. New in 0.6.18: the map also on cars with an IHU 3.2 whose CarPlay program is `0F5D5C05`, not tried in such a car yet. New in 0.6.17, by ppftt: the map on the driver display with more wireless adapters, such as the Carlinkit Mini Ultra 3. Not every adapter shows it. New in 0.6.16: two fingers are only for zooming, the slide is taken out; two likely causes of a crash are fixed; and on a 3.0 the map on the driver display, which works with a wired iPhone, as an owner told us. Not tried in a car yet: wireless adapters on a 3.0, and its CarPlay program `08B3C81F`. New in 0.6.11: pinch to zoom, tried in an XC40 with a 3.2. It is off until you turn it on: unplug the iPhone, choose **On** beside **Two fingers on CarPlay** in full view, and connect it again. Apple Maps needs iOS 26 for it. New since 0.5.1: the first start asks whether you want the map; the radio goes on when the app is opened, by mazzarin; the second iPhone, or the same one connected again, gets the full size too; and CarPlay comes back also if the iPhone came or went while the reversing camera was on, which is tested in an emulator only |
| [Doom](pages/0x000000D0/README.md) ([changes](pages/0x000000D0/CHANGELOG.md)) | 0.1.3 | 3.0, 3.1, 3.2 | id Software / doomgeneric | [SensusDoom](https://github.com/aaayd/SensusDoom) ([GPL 2.0](licenses/doom.txt)), with the shareware WAD |
| [Fuel](pages/0x000000D6/README.md) ([changes](pages/0x000000D6/CHANGELOG.md)) | 0.1.4 | 3.0, 3.1, 3.2 | nis057489 | [Source](sources/Fuel-0.1.4.zip) ([PolyForm Noncommercial](licenses/fuel.txt), made from Weather). [Premium petrol or diesel around the car](docs/fuel/README.md): the cheapest, the nearest, and whether the drive is worth it. Prices in France, Austria and Western Australia, with a free key in Germany, Queensland and South Australia; stations only elsewhere. 0.1.2 runs in a car with a 3.2, where sending a station to the navigation works; diesel is new and not tried in a car yet, and nothing on a 3.0 |
| [Lichess](pages/0x000000D9/README.md) ([changes](pages/0x000000D9/CHANGELOG.md)) | 1.0.0 | 3.0, 3.1, 3.2 | aaayd | [PolyForm Noncommercial](licenses/lichess.txt). Unofficial client for [Lichess](https://lichess.org): people, its computer, puzzles and TV, a computer that needs no internet, and 1v1 for two people at one screen. Log in with a phone through [this page](https://github.com/aaayd/SensusLichess-login). Name and logo belong to Lichess |
| Plex | 1.0.1 | 3.0, 3.1, 3.2 | aaayd | [Source](sources/Plex-1.0.1.zip) ([GPL 3.0](licenses/plex.txt), [parts by others](licenses/plex-parts.md)). Unofficial Plex client: films, series and music from your own Plex server, with login by phone. **You need:** Remote Access switched on in the server, and an internet connection in the car that lets apps out, such as a phone's hotspot; a film uses about 0.8 GB an hour. The picture also shows while driving unless you switch on *Picture only while the car stands* in the settings; the driver must not watch then. Runs in a car with a 3.2; on a 3.0 or 3.1 not tried in a car yet, only on an emulated processor of the 3.0. Not made or endorsed by Plex; name and icon belong to Plex, Inc. |
| [RemoteLogger](pages/0x000000D5/README.md) ([changes](pages/0x000000D5/CHANGELOG.md)) | 0.1.3 | 3.0, 3.1, 3.2 | aaayd | [SensusRemoteLogger](https://github.com/aaayd/SensusRemoteLogger) ([PolyForm Noncommercial](licenses/remotelogger.txt)). Uploads the logs of all homebrew apps, and those on a USB stick, to **your own** log server (tusd), on the internet or in your home network; there is none in it. New in 0.1.3, **not tried in a car yet**: with *Start with the car* on (it is off as it comes) it uploads without being opened, from about a minute after the car starts; if the car has trouble starting, a file named `remotelogger_recovery` on a USB stick turns that off. A server in the home network has not been tried from a car yet |
| [Screen Off](pages/0x000000E1/README.md) ([changes](pages/0x000000E1/CHANGELOG.md)) | 1.0.0 | 3.0, 3.2 | aaayd | [Source](sources/ScreenOff-1.0.0.zip) ([MIT](licenses/screenoff.txt)). Turns the backlight of the centre screen off, not just the picture, with a fade; a tap anywhere or the home button turns it on. Switches: on for the parking camera and sensors, off again when that is over, follow the car's own "screen off" (hold the home button; not on a 3.0), start with the car (off as it comes; Homebrew's recovery stick turns it off). **Off and on work in a car with a 3.2. The fade, the switches and the tap outside the app are new and not tried in a car yet, and nothing on a 3.0** |
| [Senradarr](pages/0x000000A5/README.md) ([changes](pages/0x000000A5/CHANGELOG.md)) | 0.1.0 | 3.0, 3.1, 3.2 | aflorea4 | [sensarr](https://github.com/aflorea4/sensarr) ([GPL 3.0](licenses/sensarr.txt)). Unofficial [Radarr](https://radarr.video) client: browse and add movies, choose releases, queue, upcoming and missing, on your own server. It plays nothing. **You need:** Radarr 5 or newer and its API key, reachable over the internet or through [Senscale](https://github.com/aflorea4/sensus-tailscale). While driving only numbers show. Tried in a car with a 3.2, not in depth: opening, setting up server, API key and Senscale, and the screens. A connection to a real server, the PIN and the driving lock were tested in an emulator only; [testers are wanted](https://github.com/aflorea4/sensarr/issues/new/choose) |
| [Senscloud](pages/0x000000C5/README.md) ([changes](pages/0x000000C5/CHANGELOG.md)) | 0.1.3 | 3.0, 3.1, 3.2 | aflorea4 | [senscloud](https://github.com/aflorea4/senscloud) ([GPL 3.0](licenses/senscloud.txt), with [MuPDF](https://mupdf.com) under the [AGPL 3.0](licenses/senscloud-mupdf.txt)). Unofficial [Nextcloud](https://nextcloud.com) client: files, photos, videos, PDFs, music and calendar from your own server, with login by phone. **You need:** a Nextcloud the car can reach over the internet; videos need a 3.2. 0.1.2 was tried in a car with a 3.2 (Volvo XC40), not in depth. On a 3.0 or 3.1 not tried in a car yet; [testers are wanted](https://github.com/aflorea4/senscloud/issues/new/choose) |
| [Sensonarr](pages/0x000000A6/README.md) ([changes](pages/0x000000A6/CHANGELOG.md)) | 0.1.0 | 3.0, 3.1, 3.2 | aflorea4 | [sensarr](https://github.com/aflorea4/sensarr) ([GPL 3.0](licenses/sensarr.txt)). Unofficial [Sonarr](https://sonarr.tv) client: browse and add series, seasons and episodes, choose releases, queue, upcoming and missing, on your own server. It plays nothing. **You need:** Sonarr 4 or newer and its API key, reachable over the internet or through [Senscale](https://github.com/aflorea4/sensus-tailscale). While driving only numbers show. Tried in a car with a 3.2, not in depth: opening, setting up server, API key and Senscale, and the screens. A connection to a real server, the PIN and the driving lock were tested in an emulator only; [testers are wanted](https://github.com/aflorea4/sensarr/issues/new/choose) |
| [Sensus Capture](pages/0x00000081/README.md) ([changes](pages/0x00000081/CHANGELOG.md)) | SF | 3.0 only | sls13n | [sensus-capture](https://github.com/sls13n/sensus-capture) ([MIT](licenses/sensus-capture.txt)) |
| VPN | 0.1.1 | 3.0, 3.1, 3.2 | nis057489 | [Source](sources/VPN-0.1.1.zip) ([PolyForm Noncommercial](licenses/vpn.txt), made from Weather). [WireGuard for homebrew apps](docs/vpn/README.md): lets apps that offer it reach your own network. Not for CarPlay, Android Auto or the car's own apps. Set up on the screen or with a `.conf` file. Not yet tried in a car |
| [Weather](pages/0x000000D3/README.md) ([changes](pages/0x000000D3/CHANGELOG.md)) | 0.1.4 | 3.0, 3.1, 3.2 | aaayd | [PolyForm Noncommercial](licenses/weather.txt). Forecasts for half and full screen. Weather data by [Open-Meteo](https://open-meteo.com/) and place names by [GeoNames](https://www.geonames.org/) (both CC BY 4.0), pictures by [Meteocons](https://github.com/basmilius/meteocons) (MIT) |

The packages are zips, or `.vbf` files as their authors released them. Installing a `.vbf` needs Homebrew 0.1.16 or later.

Apps run with full access to the head unit. Install only what you trust.

## Add your app

This repository is on by default in Homebrew, so an app in it is listed for everyone. To have yours added, **make a pull request**:

1. Fork this repository and clone your fork.
2. Get [`repo-tool.py`](https://github.com/aaayd/SPAppstore-SampleRepo/blob/main/repo-tool.py) and add your app, a folder, a zip or a `.vbf`:

   ```sh
   python repo-tool.py add . path/to/MyApp --version 1.0.0 --author "you" --summary "What it does" --ihu 3.2
   python repo-tool.py check .
   ```

   `--ihu` names the versions it works on. For 3.0 a native program has to be built for a Cortex-A9: one built for the Cortex-A15 of the 3.2 crashes there. Do not edit `spappstore.json` by hand, and do not commit `repo-tool.py`.
3. Add your app to the table above, with a link to its source and its licence.
4. Open the pull request. Say what the app does, and which IHU versions you have tried it on in a car.

Every pull request is checked by itself: that the index and the packages are sound, and that no two apps, here or on the other
branch, get in each other's way. So give your app its own `PackageID`, name, program names, folders, port on `127.0.0.1`, names of
shared memory and mutexes, and GUID of its firewall sublayer: new ones, not those of the app you started from. To look before you send it:

```sh
git fetch https://github.com/aaayd/SPAppstore-Repo main:refs/remotes/store/main beta:refs/remotes/store/beta
python tools/check-conflicts.py --also store/main --also store/beta
```

The icons that the manifest names for the car's menu have to be square, with at least 8 % of the canvas clear on every side (14 of
84 pixels looks right): the unit scales the whole canvas, so a picture that fills it is too big for its place.

If a coding agent makes the pull request for you: [AGENTS.md](AGENTS.md) tells it to do all this.

The check only sees names and paths that are written out in the package, not those an app puts together while it runs.

Only send apps that you made or may pass on. For an update, raise `ApplicationVersion`
([how](https://github.com/aaayd/SPAppstore-SampleRepo/blob/main/docs/updating-an-app.md)) and make another pull request.

## Logs

Homebrew, Doom and Weather write their logs to one shared place on the unit, each in a folder of its own, so that they can all be
found together:

```
\HDD3\homebrew\logs\<App>\<program>.log
```

Please have your app do the same, and write nothing private there: any app can read it. [The rules, and a C file that does it for you](https://github.com/aaayd/SPAppstore/blob/main/docs/logging.md).

## Your own repository

You do not need a pull request to publish apps: anyone can add your repository by its name. To make one, see the [sample repository](https://github.com/aaayd/SPAppstore-SampleRepo).
This project is not affiliated with Volvo.
