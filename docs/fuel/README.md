# Fuel for the Sensus

Finds premium petrol or diesel around the car on the Volvo Sensus head unit (IHU, Windows Embedded Compact 7 with Qt 5.1), and marks **the cheapest** and **the nearest**. It also finds chargers.

**0.1.4-beta** adds diesel, which has not been tried in a car yet. 0.1.2-beta was tested in a car with software 3.2, where sending a station to the built-in navigation works. Not confirmed yet: whether the average consumption really comes from the car. It is also built for software 3.0, but nobody has tried it there.

> [!CAUTION]
> Unofficial software can damage the head unit; you use this at your own risk. Do not use it while driving.

| Full screen | Half screen |
|---|---|
| ![The cheapest and the nearest premium fuel around Perth, and whether the drive is worth it](full.png) | ![The same on the half screen](half.png) |
| **Diesel** | **Sending a station to the navigation** |
| ![The cheapest and the nearest diesel, and which of them is premium diesel](diesel.png) | ![The app asks before it sends a destination](navigate.png) |
| **Settings** | |
| ![Search radius, consumption, usual fill and keys](settings.png) | |

Taken on a PC, with real prices for Perth from FuelWatch. The consumption of 8.4 L/100 km is made up.

## What it does

* Petrol is premium only: 95 octane (RON) or more, or 98 only. In North America: 91 (AKI) or more. Regular petrol and E10 are never shown as premium.
* **Diesel**: ordinary and premium diesel, whichever is cheaper at a station, and it says which. France, Austria and Germany have one price for diesel. Pumps for lorries on the map do not count.
* **CHEAPEST** is the lowest price within 5, 10 or 25 km. Stations that are closed and prices older than 14 days do not count.
* **NEAREST** is the nearest station that is not known to be closed. Distances are in a straight line, not by road.
* **BEST VALUE** is where a fill costs least once the fuel for the drive there and back is counted. The app says whether the cheapest is worth the drive, and how much it saves against the nearest. You can set your car's consumption and your usual fill (40 L). Until you do, the app asks the trip computer for its average, and assumes 8 L/100 km when it gets none. Reading it from the car is not confirmed to work: Settings shows "From the trip computer" when it does.
* Tap a station to send it to the car's **built-in navigation**. It asks first. CarPlay and Android Auto offer no way in for that.
* Follows the car, or looks around a town you choose

## Where it has prices

| Where | Source | Key | Tried with the real source |
|---|---|---|---|
| France | Prix des carburants | none | yes |
| Austria | E-Control (95 and diesel, the ten nearest stations) | none | yes |
| Western Australia | FuelWatch | none | yes |
| Germany | [Tankerkönig](https://creativecommons.tankerkoenig.de/) (E5 and diesel) | free | no, only against a stand-in |
| Queensland | [Fuel Prices QLD](https://www.fuelpricesqld.com.au/) | free | no, only against a stand-in |
| South Australia | the same system as Queensland's | free | no, only against a stand-in |
| everywhere else | OpenStreetMap | none | yes: stations only, **no prices**, so nothing is called the cheapest |

On the map only some stations say which octanes they sell. The others are shown as "Premium not confirmed" or "Diesel not confirmed".

**Adding a key** takes one of these. The app tries it at once and says whether it works.

* **On the screen:** tap "Prices here need a free key", or open Settings, and type it.
* **With a USB stick:** save the key, or the whole email it came in, as `fuel-key.txt` on the stick, and plug it in while the app says that it needs one. Any `.txt` with "key" or "token" in its name will do. For several at once, name them:

      qld = your-token
      de = your-key
      sa = your-token

![The page for typing a key, with its keyboard](key.png)

The app keeps the keys in its own folder on the unit, where other homebrew apps can read them too. They are never in its log.

## Privacy

The app asks before it goes online. The services get the area looked in, rounded to about 1 km (FuelWatch, Queensland and South Australia not even that).

## Building

The source is in [`sources/Fuel-0.1.4-beta.zip`](../../sources/Fuel-0.1.4-beta.zip).

    pip install ziglang
    python build.py all            the service for the PC, and build/pkg for the unit
    python build.py car <XX>       build/car/*.vbf; XX = two capital letters, higher every time (FUEL_PART=<number> for another Gracenote part)
    python tools/preview.py        try it on the PC with real prices (needs PySide6)

Tests: `tests/test_service.py`, `tests/test_screens.py` (PySide6), and with the internet `tests/test_live.py` and `tests/emulate.py`, which runs the unit's own ARM program (unicorn, pefile; `CPU=A9` as on a 3.0, `CPU=A15` as on a 3.2). Another source of prices goes into `core/sources.c`. `docs/technical.md` in it has the rest.

## Licences

Made from [Weather for Sensus](https://github.com/aaayd/SensusWeather) by aaayd, and under the same licence: PolyForm Noncommercial 1.0.0, [licence](../../licenses/fuel.txt). All of it: [THIRD-PARTY.md](../../sources/Fuel-0.1.4-beta.zip).
Required Notice: Copyright (c) 2026 aaayd (https://github.com/aaayd)
