# Smart Home for the Sensus

Your own [Home Assistant](https://www.home-assistant.io/) on the Volvo Sensus head unit (IHU, Windows Embedded Compact 7 with Qt 5.1): the garage, lights, locks, switches, scenes and scripts as big buttons. If you want, it **opens the garage when you get home**.

**0.1.0-beta. Not tried in a car yet**, only on a PC and in an emulator of the unit's processor, against a stand-in for Home Assistant. It is built for software 3.0 and 3.2.

> [!CAUTION]
> Unofficial software can damage the head unit, and this app can open your home. You use it at your own risk. Do not use it while driving.

| Full screen | Half screen |
|---|---|
| <img src="things.png" alt="Garage door, hall light, front door, pump and a scene as big buttons" width="360"> | <img src="half.png" alt="The first four of them on the half screen" width="360"> |
| **Doors and locks ask first** | **Choosing what is shown** |
| <img src="confirm.png" alt="Open, Close, Stop or Cancel for the garage door" width="360"> | <img src="choose.png" alt="The list of things in Home Assistant" width="360"> |

## Setting it up

1. In Home Assistant, make a **user for the car that is not an administrator**. Log in as that user, open its profile, *Security*, and create a long-lived access token.
2. On a USB stick, save a text file `home-assistant.txt` with the address and the token:

       http://192.168.1.10:8123
       https://your-address-from-outside
       eyJhbGciOi... (the whole token)

   The first is the address **at home**. It has to be in numbers, because the car cannot look up names like `homeassistant.local`; give Home Assistant a fixed address in your router. The second is only for use away from home, and must be `https`. One of the two is enough.
3. Open the app, allow it to go online, tap **Show me how**, and plug in the stick.
4. Delete the file from the stick. Then choose up to eight things.

## Opening the garage when you get home

*Settings, When I get home.* Choose it **at home**, with the car on your home Wi-Fi: that is how the app learns where home is. It can be a door, a light, a scene or a script, but never a lock. A script lets Home Assistant add conditions of its own, such as the time of day.

The Wi-Fi alone is not enough to go by. Home Assistant also comes back after a restart while the car stands in the garage, and the unit does not tell apps which Wi-Fi it is on. So all of this has to be true:

* the car has been more than 700 m away for at least half a minute,
* it is back within 400 m,
* Home Assistant answers at its address at home within 15 minutes of that.

It is done once for each trip, **without asking**. If the unit restarts on the way, the car has to be 700 m away again after that.

> [!IMPORTANT]
> Not known yet: whether the unit lets the app go on while another app is on the screen. If it does not, the garage only opens while Smart Home is on the screen. The app also has to have been opened once since the unit started. Its log says how long it was stopped (`[alive]`).

## What to know about safety

* **The token opens your home.** It is kept in the app's folder on the unit, where other homebrew apps can read it. That is why it should belong to a user who is not an administrator. Before you sell the car, remove it in Settings **and** delete it in Home Assistant.
* Over plain `http` it goes only to an address in a home network. Once the app knows where home is, it does not even try that address more than 3 km away. Without a position it cannot tell, so another network with a device at the same address could be shown the token.
* Neither the token, the address, the position nor the names of your things are in the log.
* It talks to your Home Assistant and to nothing else.

## Source and licences

The source is [Smart-Home-0.1.0-beta.zip](../../sources/Smart-Home-0.1.0-beta.zip), with the tests and `docs/technical.md`. Made from [Weather for Sensus](https://github.com/aaayd/SensusWeather) by aaayd, and under the same licence: [PolyForm Noncommercial 1.0.0](../../licenses/smart-home.txt).
Required Notice: Copyright (c) 2026 aaayd (https://github.com/aaayd)
