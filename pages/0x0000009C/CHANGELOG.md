# Changelog

## 0.3.27

Not tried in a car yet — the last version in a car was 0.3.23-beta (IHU 3.2). 13/13 simulator tests.

- The app ends after it has used Bluetooth (`BT_Cleanup`), a reload no longer takes 35 s
- `rfcomm auto`: waits for the phone's knock, accepts, opens the channel, sends the WiFi Projection version
  request — the way to wireless Android Auto
- `listen start`: a TCP test receiver on 5288, with firewall rules for incoming traffic
- `rfcomm addrec`, `acceptwait`, the `rfcomm` chain for the Bluetooth listener

## 0.3.23

- The WiFi Projection handshake (WPP) toward the phone, over the Bluetooth channel

## 0.3.20

- `rfcomm`: a Bluetooth listener for wireless Android Auto (btapi4.dll)

## 0.3.19

- Network storage reads: DSK0 sectors and the DRF1 NOR/DRAM shadow over TCP (8766), read-only

## 0.3.9

- Remote update over the link — no USB stick needed (`put`, `fileren`)

## 0.3.0

- Commands from the computer: a two-way link, `cmd.txt` and `car-replies.ndjson`

## 0.2.0

- Has run in a car (IHU 3.2): the car-signal samples and the firewall permit

## 0.1.0

- First version: reads what the unit tells an app, and sends it line by line
