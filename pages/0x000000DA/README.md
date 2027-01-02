# Android Auto+

Android Auto on the **full screen** of your Sensus, by cable or Wi-Fi, with touch, music and spoken directions. It is an app of its own and changes no file of the car's system.

![Waiting for the phone](images/home.png)
![A phone is connected: the next turn and the song](images/phone.png)
![Settings for the center screen](images/settings.png)
![Settings for the driver display](images/driver-display.png)

## What it does

- **Full screen**, or in the half screen with the next turn and the song
- **A live map on the driver display**, with the next turn on it and a zoom of its own
- **Your song and its cover** below that map
- **The voice button** on the steering wheel: hold it for about a second
- **Telephone calls** through the car, once the phone is paired with the car's Bluetooth
- **The radio and the phone side by side**: a switch for whose sound plays. On an IHU 3.0, first choose *Stays on* or *Car's own* under *Settings*, *Advanced*, *Car audio*
- **Head-up display**: the next turn on the windscreen, in a car that has one. Tried in one car with an IHU 3.2, and off until you switch it on

> [!IMPORTANT]
> Turn off auto-launch of the car's own Android Auto first. On an IHU 3.1 or 3.2 the unit closes this app when the car's own one comes up.

## Connect your phone

### By cable

1. Plug the phone into the socket that the car's own Android Auto uses
2. Unlock it, and open Android Auto+
3. Accept what the phone asks the first time

Nothing happens? Try the car's other USB socket. The app names it too, if the unit does not react to your phone.

### By Wi-Fi

1. In the phone's Android Auto settings, tap *Version* ten times. This is needed only once
2. Let the car join the phone's hotspot
3. Choose *Start head unit server* in the menu there, and open Android Auto+

### Without Android Auto

On a phone that has CarLife instead (Xiaomi CarWith, OPPO Car+, vivo Jovi InCar, Baidu CarLife+), choose *CarLife* under *How to connect*. It works over Wi-Fi only, and ran with one Xiaomi phone so far.

## The driver display

Set its application to **Map** in the car. It needs the 12.3-inch display.

| IHU | Live map |
|---|---|
| 3.1, 3.2 | On from the start |
| 3.0 | Off, as the unit is slower: switch it on in *Settings* |

**Map zoom** is under *Settings*, *Driver display*: lower shows more road, with smaller letters. The app offers to connect the phone again, as the zoom changes only then.

The **head-up display** has a switch under *Settings*, *Driver display*. It loads a small library into the car's own display program, and only if that is exactly one of the two versions it knows, of an IHU 3.2 and of an IHU 3.0. With any other it does nothing.

## Languages

English, Lithuanian, Polish and Traditional Chinese. The app takes the one chosen in Homebrew, else the one the unit reports. A line `language = en` in `settings.txt` sets it by hand.

---

By aaayd, under the GPL 3.0. The pictures were made on a PC. Not affiliated with Volvo or Google. "Android Auto" is a trademark of Google.
