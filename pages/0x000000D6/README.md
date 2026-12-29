# Fuel

Premium petrol or diesel around the car: **the cheapest**, **the nearest**, and whether the drive is worth it. It finds chargers too.

![The cheapest and the nearest premium fuel, and whether the drive is worth it](../../docs/fuel/full.png)
![Diesel](../../docs/fuel/diesel.png)
![Sending a station to the car's navigation](../../docs/fuel/navigate.png)
![Settings](../../docs/fuel/settings.png)

![On the half screen](../../docs/fuel/half.png)

## What it does

- **Cheapest**: the lowest price within 5, 10 or 25 km. Closed stations and prices older than 14 days do not count
- **Nearest**: the nearest station that is not known to be closed, in a straight line
- **Best value**: where a fill costs least once the fuel for the drive there and back is counted
- **Tap a station** to send it to the car's built-in navigation. It asks first
- It follows the car, or looks around a town you choose

Petrol is premium only: 95 octane or more, or 98 only. In North America, 91 (AKI) or more.

## Where it has prices

| Where | Key |
|---|---|
| France | None |
| Austria | None |
| Western Australia | None |
| Germany | Free |
| Queensland | Free |
| South Australia | Free |
| Everywhere else | Stations only, no prices |

Germany, Queensland and South Australia have not been tried with the real source yet.

### Adding a key

- **On the screen**: tap *Prices here need a free key*, and type it
- **With a USB stick**: save the key as `fuel-key.txt` on the stick, and plug it in while the app says that it needs one

![The page for a key](../../docs/fuel/key.png)

## Good to know

> [!NOTE]
> 0.1.2-beta ran in a car with an IHU 3.2, where sending a station to the navigation works. Diesel has not been tried in a car yet, and nobody has tried the app on an IHU 3.0.

- It needs an internet connection that lets apps out, such as a phone's hotspot
- It asks before it goes online. The services get the area it looks in, most of them rounded to about 1 km
- Do not use it while driving

---

By nis057489, made from Weather, under the PolyForm Noncommercial licence. The pictures were made on a PC with real prices for Perth from FuelWatch; the consumption in them is made up.
