# Senscale

**Your car in your own Tailscale network.** Homebrew apps reach your Home Assistant, your Nextcloud or anything else at home, without opening it to the internet. Sign in by scanning a code with your phone.

An unofficial, free and open source client, not affiliated with Tailscale Inc. or Volvo.

![Connected](images/home.png)
![Sign in with your phone](images/sign-in.png)
![Your devices](images/devices.png)
![The tile on the home screen](images/tile.png)

> [!WARNING]
> **This app has not run in any car yet**, only in an emulator of the unit's processors, against a real Headscale server. With Tailscale's own servers only the way to the sign-in page and its relays were tried. Installing unofficial software can permanently damage your car's head unit. You use it at your own risk.

## New in 0.1.2

- The screen can no longer stand still for some seconds right after switching on
- It says so if it is signed in but no relay can be reached
- It connects again sooner after a while without internet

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

Open Senscale once after the car has started.

## While you drive

The connection stays. Only the switch and the state can be seen; lists, settings and the keyboard wait until the car is parked.

![While driving](images/driving.png)

## Good to know

- Any homebrew app on the unit can use the tunnel while it is on. In Tailscale's access controls give the car only what it needs
- The car's keys are stored on the unit, where other apps can read them. **Sign out before you give the car away**
- Nobody can connect to the car through the tunnel
- It installs no driver and changes nothing in the car's system
- No telemetry, and nothing goes online before you press the button

## Help make it better

**Testers are wanted.** Say how it went, also when all is well, at github.com/aflorea4/sensus-tailscale/issues

Source: github.com/aflorea4/sensus-tailscale, GPL 3.0.
