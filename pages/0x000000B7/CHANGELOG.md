# Changes

## 0.1.3

- Once connected, the tunnel goes on when Senscale is closed, and other apps still get through, until you switch it off or the car turns off. Before, closing the app ended it
- Opened again, it shows the connection at once instead of connecting anew
- Closed while switched off, nothing of it is left running. Closed without ever having connected, it gives up after two minutes
- **Before you remove Senscale, switch it off**
- Tried briefly in one car (XC40, IHU 3.2): it opens, signs in with the QR code and lists the devices. What is new in this version is not tried in a car yet

## 0.1.2

- Right after switching on, the screen could stand still for up to four seconds, and the unit's permission to go online could fail because of it

## 0.1.1

- Signed in, but without a relay that answers, it says so. It said "Connected", though nothing got through
- After a while without internet, such as in an underground car park, it finds a relay again within a minute. It could take more than five

## 0.1.0

- First version: joins a Tailscale or Headscale network, by QR code or auth key
- Direct connections and relays, MagicDNS, subnet routes and exit nodes, for homebrew apps that use it as their proxy
- Tile and full screen in eight languages
- Not tried in a car yet
