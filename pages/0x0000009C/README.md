# Sensus Probe

A research shell for the Volvo Sensus head unit (IHU 3.2): over Wi-Fi it streams what the unit's libraries tell an
app, and takes commands from a computer — modules, exports, memory, named mappings, events, probes and UDS.

**Beta, and research software** — made for looking into one's own car, not for driving.

## What it does

- Sends one JSON line per second over Wi-Fi: day or dark, brightness, tyre states, fuel use, speed, range, doors,
  windows, climate (raw bytes, so nobody has to trust a guess)
- Takes commands from a file on the computer (`cmd.txt`): `ping`, `conf`, `dir`, `get`, `exports`, `shm`, `evt`,
  `call`, `phys`, `dsk` … — answers come back as JSON lines
- **Find** (UDP): the app and the computer find each other on the local network — no address to type
- Reads only; the commands that write are behind `arm=1` in `probe.conf`

## You need a computer as well

The app is one half. The other is the server, on a computer on the same Wi-Fi:
[**chrbratt/sensus-probe-server**](https://github.com/chrbratt/sensus-probe-server) — first time, logs, and how an
agent can drive it.

```
python3 tools/capture.py --out run1.ndjson
```

## First time

1. Join the unit and the computer to the same network: the phone's hotspot the car is on, the car's own Wi-Fi,
   or a router. Let TCP and UDP 8765 in on the computer's firewall
2. On a USB stick or in the app's data folder (`\HDD3\Qt\0x0000009C\data\probe.conf`):

       host=<the computer's address>      port=8765      interval=1000      enabled=1

3. Open Sensus Probe, tap **Find** — "server at <address>", and lines start to flow

> [!CAUTION]
> Unofficial software: it can damage the head unit. Use at your own risk, and never while driving.

---

Source and licence (MIT): [github.com/chrbratt/sensus-probe](https://github.com/chrbratt/sensus-probe).
The computer side: [github.com/chrbratt/sensus-probe-server](https://github.com/chrbratt/sensus-probe-server).
