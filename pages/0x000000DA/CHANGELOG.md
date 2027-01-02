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

## 3.8.34

Not tried in a car yet.

**Map off is the car's own driver display again** (*Settings, Driver display*)

- Switching *Map* off gives the driver display back to the car, at once: it shows what it would without this app, which is the song with its cover while this app has the sound
- Before, with *Music* on, the song stayed there alone, drawn by the app over the map's place. That is still to be had: switch *Music* on while *Map* is off

## 3.8.33

This package has not been tried in a car.

**CarLife, for phones without Android Auto** (by don2ccc, pull request 65)

- *How to connect* on the first page now has a choice, *Android Auto* or *CarLife*. *CarLife* connects to a phone's CarLife instead of Android Auto: Xiaomi CarWith, OPPO Car+, vivo Jovi InCar or Baidu CarLife+. It is off unless you choose it, and Android Auto is unchanged
- Over Wi-Fi only: put the car and the phone in the same network (the phone's hotspot is the usual way), then start the wireless connection to the car in CarWith or CarLife+ on the phone
- Picture, touch, the car's keys, music and directions; the song's title and artist on the driver display. No map or turns there, no voice button, and the phone is not told that the car is driving
- Its author ran it with a Xiaomi phone (CarWith) in a Volvo V60 of 2020. Other phones and cars, and an IHU 3.0, have not been tried

**Less work without a phone** (by samazak, pull request 79)

- With no phone connected the app looks for the steering wheel's voice button 20 times a second instead of 1000. With a phone, and on an IHU 3.0, nothing changes

## 3.8.32

Not tried in a car yet. IHU 3.1 and 3.2, with *Car audio: Car's own* or *Stays on*.

**The radio no longer comes on by itself when the car starts**

- A car that is shut off while Android Auto plays starts with this app as its media source. The app took that for the radio having been cut off by its being opened, and gave the sound to the source it remembered, so a radio station from an earlier drive played until the phone was connected. Seen in a car's log at every start, from 3.8.21 on
- Now the car goes on with the phone's sound: nothing plays until the phone is there, and then the phone does
- Nothing else changes: a car that is shut off with the radio starts with the radio, and opening the app while the radio plays leaves the radio on

## 3.8.31

Not tried in a car yet.

**Turn by turn on the driver display's live map** (*Settings, Driver display*)

- Three choices now: **Off**, **App** and **Ours**. *App* is how it comes: the navigation app draws its own card into the map. *Ours* is this app's card over the map's upper edge. *Off* is new: no card at all, the map alone
- **With *App*, the navigation app's card is meant to be back.** Since 3.8.23 the phone was told that the car shows the turns itself, whatever was chosen, and a phone that is told so leaves its card out. This is read from the phone's Android Auto, not seen in a car: if the card was there for you all along, nothing changes
- The change shows with the next connection of the phone

The pictures of the first page's ring are 40 kB smaller.

## 3.8.30

A fix from the log of 3.8.29 in a car with an IHU 3.2. This build itself has not been in a car yet.

- **A phone that connects has its picture at once.** If the app's pages had been opened before (with the arrow on Android Auto's bar, or the gear), they stayed there when the phone was plugged in again: the ring turned green and Android Auto came only after a tap. Now Android Auto's picture comes by itself each time a phone connects

## 3.8.29

The new page was in a car with an IHU 3.2 in this version.

**A new first page**

- The app's logo in a ring of seven parts, one for each step of the connection. They fill in purple as the phone connects, the one under way pulses, and a step that failed is red
- When all are done the ring turns green and Android Auto's picture comes
- Below it one line that says what is going on. *How to connect* opens the instructions for who wants them
- **Sound: Car audio or AA**, right on the page, when *Car audio* in the settings is *Stays on* or *Car's own* and the car has said what it plays
- Back from Android Auto's picture: a tap on the green ring, or the button below it
- **The small view** has the ring and the switch for the sound as well
- The pages are in the logo's purple now, not blue

## 3.8.26

Fixes from the log of a drive with 3.8.25, in a car with an IHU 3.2. This build itself has not been in a car yet. All of it is about *Car audio: Car's own* (IHU 3.1 and 3.2).

In that drive the change between the radio and the phone worked each time, within about a second.

- **The button on the small view shows whose sound plays now**: the radio's sign while the radio plays, the phone's while the phone plays. Before, it showed what a tap would bring, which read the wrong way round
- **The radio stays once you have chosen it.** A phone asked for its music again by itself a few seconds later, and got it. Now it gets the sound back when somebody asks for it: the button, a tap on the picture, a key, the voice button, or play on the phone
- **The assistant and the navigation's alerts are heard while the radio plays.** The phone sends them without asking for the sound first, so there was nowhere to play them. The car now changes to the app for them, and back to the radio when they are said
- The change to the phone begins half a second sooner

## 3.8.25

The fix for the car's sound follows from what was seen in a car with an IHU 3.2, but has not been in a car itself. The part for an IHU 3.0 was driven in one car with a 3.0, by its author.

**Car audio: Car's own** (IHU 3.1 and 3.2)

- **The phone's music, the assistant and the navigation's alerts come at once**, also while the radio plays. Before, the car changed to the app and the app did not notice: the radio fell silent, nothing was heard, and it took a second tap. The car does not always say that the sound is the app's now, so the app asks until it is
- **After an alert or the assistant, the radio goes on** by itself, if it played before
- If this is still not right in your car, *Car audio: Stops* is how it was before 3.8.21, and please send the log

**IHU 3.0** (by Salru13, driven in a car with an IHU 3.0)

- **An evener live map** with *Map motion: Smooth*: fewer small jerks
- **The song alone** on the driver display (*Map: Off*, *Music: On*) shows how far the song is, and can stand on its own cover (*Background*)

## 3.8.24

A fix after a drive with 3.8.2x in a car with an IHU 3.2. This build itself has not been in a car yet.

- **The assistant and the navigation's alerts are heard again.** 3.8.21 to 3.8.23 set *Voice channel* to *Car's own* with the update. In the car they were then silent: the car took the sound for its own voice channel and played nothing that could be heard. The update sets *Voice channel* back to *With music*, once. Who wants the car's own channel can still choose it under *Settings, Advanced*
- While the radio plays (*Car audio: Car's own*), a direction or the assistant now changes the car to the app, so that it is heard
- In that car, telephone calls went through the car

## 3.8.23

Not tried in a car yet, and not with a phone: it follows from reading the phone's Android Auto (18.2).

- **The arrow on Android Auto's bar**, which leads out of Android Auto to the app's pages and settings, is meant to be back. The phone shows it only to a head unit that speaks version 4.3 or newer of the protocol. The app did so up to 3.4, with its own turn card on the driver display; from 3.5.0 on it said 1.6, and the arrow was gone. Now it says 4.3 to every phone
- With 4.3 the phone's bars also follow the app's *Theme*, as they were meant to
- A phone that refuses 4.3 is asked with 1.6 at the next try, by itself. A line `protocol_plain = 1` in `settings.txt` goes back to how it was
- **The round button on the full picture** of 3.8.22 is gone again

If the phone connects worse than before, or the arrow is still not there, please send the log.

## 3.8.22

Not tried in a car yet. It ran only on a PC, in an emulator of an IHU 3.0 and a 3.2.

**The car's sound as with the car's own Android Auto** (IHU 3.1 and 3.2)

- *Settings, Advanced, Car audio* has a third choice, **Car's own**, and the update sets it once. **This changes how the app behaves**: *Car audio: Stops* is how it was before
- The radio plays on when the app is opened or a phone is plugged in. When the phone plays, the car changes to the app
- Choose the radio in the car, and the phone's music stops. Choose the app again, and the phone goes on playing by itself
- Directions and the assistant were sent to the car's own voice channel by this version: that was silent in a car, and 3.8.24 took it back
- The app cannot be the car's source "Android Auto" itself: the car's own program holds that. It behaves as that program does, as read in it

**A warning about calls**

- When a phone has been on the cable for twenty seconds and is not in the car's Bluetooth, a strip above its picture says that calls will not go through the car. In full screen and in the small view. Not on an IHU 3.0 yet, whose picture is drawn another way
- *OK* sends it away until the next time a phone is plugged in, *Don't show again* for good. *Settings, Advanced, Call warning* brings it back
- Pair the phone with the car once, in the car's Bluetooth menu, and it goes by itself

A button for the settings on the full picture was in this version only: 3.8.23 took it out again.

If the app has no sound, or the radio stops by itself, or the warning is wrong, please send the log.

## 3.8.20

Not tried in a car yet. It ran only on a PC, in an emulator of an IHU 3.0 and a 3.2.

- **Telephone calls on an IHU 3.0** are meant to go through the car as well: the app asks the car for its Bluetooth address and tells it to the phone, as 3.8.19 does on an IHU 3.1 and 3.2. The car's own Android Auto does it the same way on all three, as its programs show
- Nothing changes on an IHU 3.1 or 3.2

**How calls work**, in the car's own Android Auto and here: the sound of a call never goes over the cable. The car tells the phone its Bluetooth address over the cable, and the phone then uses the car's hands-free for calls. So the phone has to be paired with the car, once, in the car's Bluetooth menu, and Bluetooth has to be on. The car's own Android Auto can also pair a new phone by itself; this app cannot, as the car gives the pairing code only to its own one.

A line `bluetooth_address = off` in `settings.txt` switches this off. If calls are worse than before, please send the log.

## 3.8.19

Not tried in a car in this form, on any IHU version. It ran only on a PC, in an emulator of an IHU 3.0 and a 3.2. Where a part of it was in a car, the line says so.

**Calls and sound**

- **Telephone calls** are meant to go through the car (IHU 3.1 and 3.2): the app asks the car for its Bluetooth address and tells it to the phone. The phone has to be connected to the car's Bluetooth
- **Car audio or Phone**: with *Settings, Advanced, Car audio: Stays on*, a phone that connects does not silence the radio, and a button chooses whose sound plays (IHU 3.1 and 3.2; off as it comes)
- **The voice button** is heard at the first hold
- **Voice channel: Car's own** goes back to the music if the car plays nothing there (by samazak)
- **Mic channel: Car's own**, a trial with the car's own noise canceler (IHU 3.1 and 3.2; off as it comes)

**Connecting**

- **Wireless adapters** left in the socket are looked for again (IHU 3.1 and 3.2; by Deneden, an earlier build of it ran in a car with a 3.2) and asked again while their phone is away (by duoyi88)
- **A box that refused with status -3** connects (by timofey97, an earlier build of it ran in a car with a 3.2)

**Displays**

- **Head-up display**: the helper starts at once (by elliotnash, tried in a car with a 3.2; not on a 3.0). Still off until you switch it on. Try it parked first
- **A map that turns black** with a change of the view is drawn anew by itself (by samazak)
- **The live map** follows day and night together with the center screen (by rtaylorgraham)
- **Made small while the car drives**, the app stays small (by samazak)
- **Closed to its tile**, the app says what plays (by duoyi88)
- **IHU 3.0**: 1080p on the center screen, and *Map motion: Smooth* for the live map (by Salru13, an earlier build of it ran in one car with a 3.0)
- **exact = 1** in `settings.txt`: with 1080p, the picture point for point (IHU 3.1 and 3.2; by lewaluigi, an earlier build of it ran in a car with a 3.2)

**Languages**

- **Lithuanian and Polish** (by samazak) and **Traditional Chinese** (by duoyi88). The newest few texts were added without a native speaker: corrections are welcome

Android Auto without a cable, by the car's own hotspot, is not in this version. If you have a wireless test from the DevRepo (3.8.5 to 3.8.18), remove it and restart the unit first.

If something is worse than before, please send the log.

## 3.8.12

Not tried in a car yet.

- **The phone connects sooner** by cable (IHU 3.1 and 3.2): the app looks for it while the page is still loading, and no longer gives the car four seconds first
- **A phone that the car's own Android Auto has** is taken over without a wait of ten seconds
- **The wrong USB socket** is named after about four seconds, not nine
- **Full screen** is asked for during two minutes after the car's start, as some cars need that long
- **The live map** no longer blinks black between day and night, and a bridge or short tunnel does not switch it (by Salru13)
- **Spoken directions** are heard without music before them, also after a call (by Salru13)
- **IHU 3.0**: less delay on the center screen and a smoother map on the driver display (by Salru13)

If the phone now connects worse than before, please send the log.

## 3.8.3

Map zoom has not been tried in a car yet. The microphone fix ran in one for half an hour, but no call was made with it that we know of.

- **Map zoom** for the live map on the driver display: lower shows more road, higher is nearer. It changes when the phone connects again
- **Phone calls**: the app no longer claims the microphone, which could leave a call without sound on both sides
- **The Assistant** hears you again if the microphone stops while you speak
- The car's noise canceler is left alone

Restart the unit once after installing.

## 3.8.0

Not tried in a car yet.

- **Head-up display**: the next turn on the windscreen and in the driver display's own guidance, in a car that has one. Off until you switch it on in *Settings*, *Driver display*

## 3.7.1

- **Music** on the driver display comes and goes at once, without connecting the phone again
- *Transparency* is shown only where it does something: with *Turn by turn* on *Ours*

## 3.7.0

- The driver display has **a settings page of its own**
- **Position**: from the phone, or from the car (*Advanced*)

## 3.6.3

- The log tells how long each step of a picture takes, to find delays

## 3.6.2

- **A smoother picture with less delay**: it is on the screen within 5 ms of its arrival, not 20
- Only the rows that have changed are drawn, and a picture is passed over if a newer one is there

## 3.6.1

- Safety fixes from an audit of the code: what a phone sends can no longer write past the end of a name, or claim too much memory
- A live map that cannot be drawn no longer stays on the driver display
- Smaller fixes in the sound, the display and the log

## 3.6.0

- **The song with its cover** below the live map
- Street names and songs in Japanese, Arabic, Hebrew, Thai, Korean, Chinese and other writing on the driver display

## 3.5.0

- Turn by turn and roundabouts are the navigation app's own as it comes
- The live map is standard

## 3.4.10

- A trial, taken back in 3.5.0: the car is named to the phone as its own Android Auto names it

## 3.4.9

- The phone's bars follow day and night by themselves

## 3.4.8

- Dusk or a change of *Theme* no longer ends the connection with some phones

## 3.4.7

- The same fix on a unit that had 3.4.5

## 3.4.6

- Another theme is asked of the phone only once its picture has run for a while

## 3.4.5

- The phone's own bars and menus are light by day and dark by night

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
