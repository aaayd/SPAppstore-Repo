# SPAppstore apps

The repository that [Homebrew](https://github.com/aaayd/SPAppstore), the app installer for Volvo Sensus head units, starts with.
If it is not in your list: open **Homebrew**, then **Repositories**, **Add repository**, and type `aaayd/SPAppstore-Repo`.

**This is the `beta` branch.** For beta builds add `aaayd/SPAppstore-Repo@beta` instead. Betas may not have been tried in a car yet.

A tap on an app in Homebrew opens its page, with pictures and what is new in each version. The same pages are linked here. They need a
Homebrew from its own `beta/test` branch for now; older ones show the apps as before.

| App | Version | IHU | By | Source |
|---|---|---|---|---|
| [Android Auto+](pages/0x000000DA/README.md) ([changes](pages/0x000000DA/CHANGELOG.md)) | 4.0.1 | 3.0, 3.1, 3.2 | aaayd | [Source](sources/AndroidAutoPlus-4.0.1.zip), also on [GitHub](https://github.com/aaayd/SensusAndroidAutoPlus) ([GPL 3.0](licenses/androidautoplus.txt)). Android Auto on the full screen, by cable or Wi-Fi, with the voice button on the steering wheel (hold it) and [music, turns and a map on the driver display](https://github.com/aaayd/SensusAndroidAutoPlus/blob/main/docs/DETAILS.md#the-driver-display), made after [OpenAuto Prodigy](https://github.com/mrmees/openauto-prodigy). New in 4.0.1: a new first page, a switch between the car's sound and the phone's, telephone calls through the car, the next turn on the head-up display, CarLife for phones without Android Auto, and [much more](pages/0x000000DA/CHANGELOG.md). **You need:** an IHU 3.0, 3.1 or 3.2 that has the car's own Android Auto, with its auto-launch turned off; an Android phone with Android Auto set up; a USB data cable in the socket the car's own Android Auto uses. No certificate needed: the public one of aasdk is in it. Unofficial, not affiliated with Google |
| [Doom](pages/0x000000D0/README.md) ([changes](pages/0x000000D0/CHANGELOG.md)) | 0.1.3 | 3.0, 3.1, 3.2 | id Software / doomgeneric | [SensusDoom](https://github.com/aaayd/SensusDoom) ([GPL 2.0](licenses/doom.txt)), with the shareware WAD |
| [Fuel](pages/0x000000D6/README.md) ([changes](pages/0x000000D6/CHANGELOG.md)) | 0.1.4 | 3.0, 3.1, 3.2 | nis057489 | [Source](sources/Fuel-0.1.4.zip) ([PolyForm Noncommercial](licenses/fuel.txt), made from Weather). [Premium petrol or diesel around the car](docs/fuel/README.md): the cheapest, the nearest, and whether the drive is worth it. Prices in France, Austria and Western Australia, with a free key in Germany, Queensland and South Australia; stations only elsewhere. 0.1.2 runs in a car with a 3.2, where sending a station to the navigation works; diesel is new and not tried in a car yet, and nothing on a 3.0 |
| [Lichess](pages/0x000000D9/README.md) ([changes](pages/0x000000D9/CHANGELOG.md)) | 1.0.0 | 3.0, 3.1, 3.2 | aaayd | [PolyForm Noncommercial](licenses/lichess.txt). Unofficial client for [Lichess](https://lichess.org): people, its computer, puzzles and TV, a computer that needs no internet, and 1v1 for two people at one screen. Log in with a phone through [this page](https://github.com/aaayd/SensusLichess-login). Name and logo belong to Lichess |
| [RemoteLogger](pages/0x000000D5/README.md) ([changes](pages/0x000000D5/CHANGELOG.md)) | 0.1.2 | 3.0, 3.1, 3.2 | aaayd | [SensusRemoteLogger](https://github.com/aaayd/SensusRemoteLogger) ([PolyForm Noncommercial](licenses/remotelogger.txt)). Uploads the logs of all homebrew apps, and those on a USB stick, to **your own** log server (tusd), on the internet or in your home network; there is none in it. A server in the home network has not been tried from a car yet |
| [SensPlay](pages/0x0000009C/README.md) ([changes](pages/0x0000009C/CHANGELOG.md)) | 0.8.4 (beta) | 3.2 | AdisDevCZ | [sensplay](https://github.com/AdisDevCZ/sensplay) ([GPL 2.0, parts by others](licenses/sensplay.txt)), made from [CarPlay Full](https://github.com/nis057489/Sensus_Fullscreen_Carplay) on [CarPlay Core](https://github.com/nis057489/Sensus-CarPlay-Core). Large CarPlay with a start page of its own, and the iPhone's map, a clock or the current song on the 12.3" driver display. In English, Czech, German, Italian, Polish and Slovak. **How it differs from CarPlay Full:** CarPlay Full keeps to CarPlay and its map, and runs on an IHU 3.0, 3.1 and 3.2. SensPlay is for a 3.2 only. It adds a start page with a clock, shortcuts and four themes, and a clock or the current song between the dials. **You need:** an IHU 3.2 with the car's own CarPlay working, and a cable. Uninstall CarPlay Full or Lysview first: only one of them can run. **Test version with [known faults](https://github.com/AdisDevCZ/sensplay#known-faults).** 0.8.4 has not run in a car yet. 0.8.2 is tried in one car, a V60 with a 3.2 and a cable: about 35 minutes, partly on a drive, without a crash, but touch was unreliable in three of its four themes. After the car starts the app may not open on the centre screen. With a wireless adapter keep the window between the dials and Pinch to zoom off: an XC90 with a 3.2 restarted its whole unit with an earlier version. With the CarPlay program `0F5D5C05` nothing is shown between the dials; the 8" driver display is not tried. Unofficial, not affiliated with Volvo or Apple |
| [Sensus Capture](pages/0x00000081/README.md) ([changes](pages/0x00000081/CHANGELOG.md)) | SF | 3.0 only | sls13n | [sensus-capture](https://github.com/sls13n/sensus-capture) ([MIT](licenses/sensus-capture.txt)) |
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
