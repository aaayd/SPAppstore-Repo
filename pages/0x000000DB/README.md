# CarPlay Full

Apple CarPlay on the whole screen: 748 × 856 pixels instead of the car's own 748 × 480. The home button puts it in a tile on the home screen, where it stays live.

![The settings: the map on the driver display, and two fingers](images/settings.png)
![What the map on the driver display shows](images/map-settings.png)

![The tile on the home screen, before an iPhone is connected](images/tile.png)

## What you need

- CarPlay enabled in the car, and an IHU 3.0, 3.1 or 3.2
- **Lysview uninstalled.** Only one of the two can run

## The first start

1. Restart the head unit with the iPhone unplugged
2. Open **CarPlay Full**. It may ask whether you want the map on the driver display
3. Connect the iPhone

After that, just open the app.

## Settings

Unplug the iPhone and open the app. In the tile, tap **Map and two fingers**. Changes count from the next time the iPhone connects.

| Setting | What it does |
|---|---|
| **Map on the driver display** | Shows the iPhone's map between the gauges of the 12.3" driver display. An experiment, off as it comes |
| **What the map shows** | The map, the next turn or both, where the turn stands, the border around it, the time of arrival, and the zoom. Made for Apple Maps. Google Maps may ignore all but the zoom, and Waze has no zoom |
| **Two fingers on CarPlay** | Pinch to zoom, in apps that can do it. Apple Maps needs iOS 26 for it. Off as it comes |

The app is available in several languages and follows the one chosen in Homebrew.

## The map on the driver display

> [!CAUTION]
> This is an experiment. It may stutter, freeze or stop CarPlay, and the screen may restart. Try it while parked. If CarPlay gives trouble, turn the map off first.

1. Turn on **Map on the driver display** in the app
2. In the car, open **Settings > My Car > Displays > Driver Display Information** and choose **Show Map**
3. Connect the iPhone

Start no route in the car's own navigation: that ends the iPhone's.

Not every wireless adapter passes the map on. These were tried on an IHU 3.2:

| Adapter | Map |
|---|---|
| Carlinkit Mini Ultra 3 | Works |
| Ottocast Mini Cube 3.0 | Works, as an owner told us |
| XUDA 2025 | Does not work: leave the map off |

## Good to know

- **It runs in cars with an IHU 3.0, 3.1 and 3.2**, as owners told us. What was tried for each version is in the changes
- On an IHU 3.0 CarPlay is in full view only, with no tile. There the map works with a wired iPhone, as an owner told us
- If the app does not know your car's CarPlay program, it changes nothing and shows a line of numbers. [Report that line](https://github.com/nis057489/Sensus_Fullscreen_Carplay/issues) with your IHU version: support can often be added from it
- To go back to the car's own CarPlay, restart the head unit and do not open the app
- If a new version gives trouble, the older ones are still in the list

---

By nis057489, under the GPL 2.0. [Source and full guide](https://github.com/nis057489/Sensus_Fullscreen_Carplay). Cut down from [Lysview](https://github.com/Lystic317/lysviewv2.0) by Zephyre195, with work by alew3, mazzarin and ppftt. Not affiliated with Apple or Volvo.
