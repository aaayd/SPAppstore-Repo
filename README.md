# SPAppstore apps

The repository that [Homebrew](https://github.com/aaayd/SPAppstore), the app installer for Volvo Sensus head units, starts with.
If it is not in your list: open **Homebrew**, then **Repositories**, **Add repository**, and type `aaayd/SPAppstore-Repo`.

| App | Version | IHU | By | Source |
|---|---|---|---|---|
| Android Auto+ | 1.2.0-beta | 3.2; 3.0 and 3.1 as a test | aaayd | [Source](sources/AndroidAutoPlus-1.2.0-beta.zip), also on [GitHub](https://github.com/aaayd/SensusAndroidAutoPlus/tree/beta) ([GPL 3.0](licenses/androidautoplus.txt)). Android Auto on the full screen, by cable or Wi-Fi, with the voice button on the steering wheel (hold it) and [music and turns on the driver display](https://github.com/aaayd/SensusAndroidAutoPlus/blob/beta/docs/DETAILS.md#the-driver-display) (not tried in a car yet), made after [OpenAuto Prodigy](https://github.com/mrmees/openauto-prodigy). **You need:** an IHU that has the car's own Android Auto, with its auto-launch turned off; an Android phone with Android Auto set up; a USB data cable in the socket the car's own Android Auto uses. No certificate needed: the public one of aasdk is in it. Unofficial, not affiliated with Google |
| Doom | 0.1.2 | 3.0, 3.2 | id Software / doomgeneric | [SensusDoom](https://github.com/aaayd/SensusDoom) ([GPL 2.0](licenses/doom.txt)), with the shareware WAD |
| Lichess | 1.0.0 | 3.0, 3.2 | aaayd | [PolyForm Noncommercial](licenses/lichess.txt). Unofficial client for [Lichess](https://lichess.org): people, its computer, puzzles and TV, a computer that needs no internet, and 1v1 for two people at one screen. Log in with a phone through [this page](https://github.com/aaayd/SensusLichess-login). Name and logo belong to Lichess |
| OpenIHU Diagnostics | 0.1.2-beta | 3.0, 3.2 | aaayd | [PolyForm Noncommercial](licenses/openihu-diagnostics.txt). Tested with simulated cars only. Tries to read the car with nothing plugged in; not yet proven on a car |
| RemoteLogger | 0.1.2 | 3.0, 3.2 | aaayd | [SensusRemoteLogger](https://github.com/aaayd/SensusRemoteLogger) ([PolyForm Noncommercial](licenses/remotelogger.txt)). Uploads the logs of all homebrew apps, and those on a USB stick, to **your own** log server (tusd), on the internet or in your home network; there is none in it. A server in the home network has not been tried from a car yet |
| SensusAuto | 0.1.0-beta | 3.2 only | aaayd | [Source](sources/SensusAuto-0.1.0-beta.zip) ([GPL 2.0](licenses/sensusauto.txt)). Android Auto on the full screen, by cable or Wi-Fi. Tested with a simulated phone only, never in a car. It has no certificate from Google, so an ordinary phone will probably refuse it |
| SensusMirror | 0.2.2-beta | 3.2 only | aaayd | [Source](sources/SensusMirror-0.2.2-beta.zip) ([GPL 2.0](licenses/sensusmirror.txt)). Shows the running session of the car's own Android Auto large. View only, for a minute at a time, parked. 0.2.1 made a unit restart, twice, and is no longer offered; 0.2.2 is more careful and leaves out a step that everything stopped in, but is tested on a PC against stand-ins only |
| Sensus Capture | SF | 3.0 only | sls13n | [sensus-capture](https://github.com/sls13n/sensus-capture) ([MIT](licenses/sensus-capture.txt)) |
| Weather | 0.1.4 | 3.0, 3.2 | aaayd | [PolyForm Noncommercial](licenses/weather.txt). Forecasts for half and full screen. Weather data by [Open-Meteo](https://open-meteo.com/) and place names by [GeoNames](https://www.geonames.org/) (both CC BY 4.0), pictures by [Meteocons](https://github.com/basmilius/meteocons) (MIT) |

**IHU 3.0:** Doom, Lichess, OpenIHU Diagnostics and Weather are built for its processor from the versions above on, and run on an emulated one. Nobody has
tried them in a car with a 3.0 yet. Their older versions are for the 3.2 only: they crash on a 3.0. SensusAuto needs a video decoder that the 3.0
does not have.

**Android Auto+ on a 3.0 or 3.1** is a test from 1.1.0-beta on: it has a second video decoder for the 3.0, which is tested on a PC only.
[What is tested, and where to send the log](https://github.com/aaayd/SensusAndroidAutoPlus/blob/beta/docs/DETAILS.md#the-ihu-30-and-31). Its 1.0.1-beta is for the 3.2 only.

**IHU 3.1:** only Android Auto+ is listed for it, as a test. Which processor it has is not known.

The packages are `.vbf` files as their authors released them. Installing them needs Homebrew 0.1.16 or later.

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

Only send apps that you made or may pass on. For an update, raise `ApplicationVersion`
([how](https://github.com/aaayd/SPAppstore-SampleRepo/blob/main/docs/updating-an-app.md)) and make another pull request.

## Your own repository

You do not need a pull request to publish apps: anyone can add your repository by its name. To make one, see the [sample repository](https://github.com/aaayd/SPAppstore-SampleRepo).
This project is not affiliated with Volvo.
