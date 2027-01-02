# Senscale

**Your car in your own Tailscale network.** Homebrew apps reach your Home Assistant, your Nextcloud or anything else at home, without opening it to the internet. Sign in by scanning a code with your phone.

An unofficial, free and open source client, not affiliated with Tailscale Inc. or Volvo.

![Connected](images/home.png)
![Sign in with your phone](images/sign-in.png)
![Your devices](images/devices.png)
![The tile on the home screen](images/tile.png)

> [!WARNING]
> **Tried only briefly, in one XC40 (2019, IHU 3.2).** It opens, signing in with the QR code works, and the devices are listed. Not tried yet in a car: whether other apps get through the tunnel, staying connected when closed, connecting again after a loss of signal, and removing it. Installing unofficial software can permanently damage your car's head unit. You use it at your own risk.

## New in 0.1.3

- **It stays connected when you close it.** Other apps still get through, until you switch it off or the car turns off
- Opened again, it shows the connection at once

## What goes through the tunnel

**Only homebrew apps that use Senscale as their proxy.** CarPlay, Android Auto, the browser, the maps and Volvo's own services do not go through it: the unit gives no app a safe way to take over their traffic.

![What goes through](images/what.png)

## What it does

- Joins your **Tailscale** network, or the one of your own **Headscale** server
- **MagicDNS** names, **subnet routes** and **exit nodes**
- **Direct connections** where possible, otherwise over Tailscale's relays
- Shows your devices, and asks one how fast it answers
- English, Romanian, German, French, Spanish, Italian, Dutch and Swedish

![Choose an exit node](images/exits.png)
![A device](images/device.png)

## What you need

- An IHU 3.0, 3.1 or 3.2
- A Tailscale account, or a Headscale server with HTTPS
- A homebrew app that can use a proxy. Developers find how at github.com/aflorea4/sensus-tailscale

## How to start

1. Press **Install** on this page.
2. Open Senscale while parked, go to full screen and press the big button.
3. Scan the code with your phone, sign in there and confirm the car. Done.
4. In the other app, set the proxy `127.0.0.1:47160`, if it has such a setting.

Open Senscale once after the car has started. Then you can close it: it stays connected until you switch it off.

## While you drive

The connection stays. Only the switch and the state can be seen; lists, settings and the keyboard wait until the car is parked.

![While driving](images/driving.png)

## Good to know

- Any homebrew app on the unit can use the tunnel while it is on. In Tailscale's access controls give the car only what it needs
- The car's keys are stored on the unit, where other apps can read them. **Sign out before you give the car away**
- Nobody can connect to the car through the tunnel
- It installs no driver and changes nothing in the car's system
- Before you remove it, switch it off and close it
- No telemetry, and nothing goes online before you press the button

## Help make it better

**Testers are wanted.** Say how it went, also when all is well, at github.com/aflorea4/sensus-tailscale/issues

Source: github.com/aflorea4/sensus-tailscale, GPL 3.0.
