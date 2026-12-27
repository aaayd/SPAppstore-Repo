# VPN for the Sensus

A WireGuard client for Volvo Sensus head units (IHU 3.0, 3.1 and 3.2). It lets homebrew apps reach your own network, for example a Home Assistant at home, without opening it to the internet.

**0.1.1-beta. The tunnel has not run in a car yet.** An earlier test app showed that the unit lets such packets through and is fast enough. The app itself has run on a PC and in an emulator of the unit's processor, against Linux's own WireGuard.

| Not connected | The car's key | Your server | Connected |
|---|---|---|---|
| ![](new.png) | ![](key.png) | ![](server.png) | ![](up.png) |

## What goes through it

Only homebrew apps that ask for it, such as [Smart Home](https://github.com/nis057489/sensushome). CarPlay, Android Auto, the browser and the car's own apps do not: the unit has no way for an app to take over all traffic.

## Setting it up

You need a WireGuard server that is always on, such as a router, a NAS, a Raspberry Pi or Home Assistant's WireGuard add-on, and that can be reached from the internet. Everything can be done on the car's screen.

1. **The car's key**: scan the code with your phone and copy the text. On your server, add a peer with it as the public key, and with the car's address as allowed IP, such as `10.0.0.5/32`.
2. **Your server**: type its address, its public key, and the address that you gave the car.
3. The app says *Connected*.

**Or with a file:** if your server makes `.conf` files for its devices, put the one for the car on a USB stick, not in a folder, tap **USB stick** and then the file. It brings the car's key, the server and the address along. Delete it from the stick afterwards: whoever has it can get into your network. The file must have one `[Peer]` with an `Endpoint`, and an IPv4 address for the car. `AllowedIPs` and `MTU` in it are not used.

After the car has started, open the app once. The tunnel then stays up while other apps are on the screen; that this holds in the car is still to be seen.

## Good to know

- The car's secret key is made in the car, unless it comes from a file. It is kept in the app's folder on the unit, unencrypted, and other homebrew apps can read it. On the server, let this peer reach only what it needs. **Forget everything** before you sell the car, and remove the peer from the server.
- Any homebrew app on the unit can use the tunnel while it is up.
- Nobody can connect to the car through the tunnel. It only answers a ping.
- IPv4 only. The car calls the server, never the other way round.
- The log has no addresses and no keys. To get it, put an empty folder `Vpn-logs` on a USB stick and leave the stick in for a minute with the app open.
- The WireGuard protocol part was written for this app and nobody else has reviewed it. Its cryptography comes from BearSSL, except BLAKE2s.

## For other apps

[How an app uses the tunnel](for-apps.md): connect to `127.0.0.1:47150` and send `CONNECT host:port`.

## Source and licences

The source is [VPN-0.1.1-beta.zip](../../sources/VPN-0.1.1-beta.zip), with the tests; also on [GitHub](https://github.com/nis057489/sensusvpn). Made from [Weather for Sensus](https://github.com/aaayd/SensusWeather) by aaayd, and under the same licence: [PolyForm Noncommercial 1.0.0](../../licenses/vpn.txt). It contains [BearSSL](https://www.bearssl.org/) (MIT), [lwIP](https://savannah.nongnu.org/projects/lwip/) (BSD) and [OpenIHU](https://github.com/x119/OpenIHU) (MIT).
Required Notice: Copyright (c) 2026 aaayd (https://github.com/aaayd)
