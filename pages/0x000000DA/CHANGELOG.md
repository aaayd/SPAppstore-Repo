# Changelog

## 4.0.1

**IHU 3.0** (by Salru13, driven in a car with a 3.0 for about 3.5 hours)

- **The radio plays on**: *Settings, Advanced, Car audio* is there on a 3.0 too, with the switch between the radio and the phone. It comes as *Stops*, so choose *Stays on* or *Car's own*. Tried with FM in one car, for 38 minutes, not with DAB, AM or USB. It needs the sound program of that car's software (5.1.17): with another one there is no switch
- **The live map** is a little smoother while little of it changes. A busy map is as before
- **Music without the map** takes less work: the map that nobody sees is no longer decoded

**All units**

- Less work for the processor with everything the phone sends
- Music by cable has a little more in hand, so a late packet is not heard

## 4.0.0

**What the update changes by itself** (IHU 3.1 and 3.2)

- **The radio plays on** when you open the app or plug the phone in, until the phone plays. *Settings, Advanced, Car audio: Stops* is how it was
- **The picture is upright**, 720x1280, if you still had the 720p it came with. *Settings, Resolution* changes it back
- **Voice channel** is *With music* again, also if you had chosen the car's own channel, as that was silent in a car

**New**

- **A new first page**: the logo in a ring that fills as the phone connects, and turns green when Android Auto is there
- **Sound: Car audio or AA**, a switch for whose sound plays, on the first page and in the small view (IHU 3.1 and 3.2)
- **Telephone calls through the car**: the app tells the phone the car's Bluetooth address, and warns when the phone on the cable is not paired with the car. Calls worked in a car with a 3.2; on a 3.0 not tried yet, and without the warning
- **Head-up display**: the next turn on the windscreen, in a car that has one. Off until you switch it on, and best tried parked first. Ran in a car with a 3.2, not on a 3.0 (with elliotnash)
- **Driver display** has a settings page of its own, with *Map zoom*, *Turn by turn: Off*, and the song without the map (with Salru13)
- **CarLife** for phones without Android Auto: Xiaomi CarWith, OPPO Car+, vivo Jovi InCar, Baidu CarLife+. Over Wi-Fi, under *How to connect*. Ran with one Xiaomi phone in a V60 (by don2ccc)
- **Lithuanian and Polish** (by samazak) and **Traditional Chinese** (by duoyi88)
- **Position**: the phone can use the car's own GPS, on an IHU 3.2, under *Advanced* (by raphael-sh)
- **exact = 1** in `settings.txt`: with 1080p, the picture point for point, on an IHU 3.1 and 3.2 (by lewaluigi)

**Better**

- **The phone connects sooner** by cable, and the wrong USB socket is named after about four seconds (IHU 3.1 and 3.2)
- **A smoother picture with less delay**
- **Wireless adapters** are looked for and asked again by themselves (by Deneden and duoyi88)
- **The voice button** is heard at the first hold
- **Full screen** by itself also in cars that take up to two minutes to start
- **Made small while the car drives**, the app stays small (by samazak). Closed to its tile, it says what plays (by duoyi88)
- **The arrow on Android Auto's bar**, back to the app's pages, is meant to be there again

**IHU 3.0** (by Salru13, driven in a car with a 3.0)

- 1080p on the center screen, with less delay
- A smoother live map, with *Map motion: Smooth*
- The song alone can stand on its cover, and shows how far it is

**Fixed**

- A phone call could be without sound, as the app claimed the microphone from the car
- Android Auto's voice assistant stopped hearing you if the microphone stopped
- Spoken directions were not heard without music before them, or after a call (by Salru13)
- The map stayed black after a change between the small view and full screen (by samazak)
- The live map blinked black between day and night, and switched under a bridge (by Salru13 and cozalp). It now changes together with the center screen (by rtaylorgraham)
- *Map* switched off gives the driver display back to the car at once
- Some adapters refused the connection with status -3 (by timofey97)
- What a phone sends can no longer write past the end of a name, or claim too much memory (found by kamilpiwko)

## 3.6.0

- **The song with its cover** below the live map
- Street names and songs in Japanese, Arabic, Hebrew, Thai, Korean, Chinese and other writing on the driver display

## 3.5.0

- Turn by turn and roundabouts are the navigation app's own as it comes
- The live map is standard
- The phone's own bars and menus are light by day and dark by night
- Dusk or a change of *Theme* no longer ends the connection with some phones

## 3.4.4

- Two fingers on the map work as they should
- The car counts as standing until it says that it drives
- A size of your own for the live map
- *Turn by turn*: *Ours* or *App's*
- Roundabouts without a made-up arrow
- The voice volume starts at 175%

## 3.3.0

- A roundabout's arrow points to its exit
- A steadier and faster live map, and one that no longer flickers on an IHU 3.0
- An *Advanced* page
- Safety fixes

## 3.1.0

- Wi-Fi finds a phone behind the car's connectivity module
- A faster map on an IHU 3.0

## 3.0.0

- **A fast live map** with a small turn card
- Simpler settings
- Works as a media app of the car

## 2.0.0

- **IHU 3.0**: the picture and the live map

## 1.12.0

- Android Auto itself in the small view, with the next turn and the song
- **A map on the driver display**, with lanes
- The size in dpi, dark pages and a new icon

## 1.2.0

- The song and the next turn on the driver display
- **The voice button** on the steering wheel

## 1.0.0

- The first version: Android Auto on the full screen of an IHU 3.2, by cable or Wi-Fi
