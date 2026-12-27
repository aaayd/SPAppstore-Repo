# How another app uses the tunnel

While the VPN app is connected, it is an HTTP proxy on `127.0.0.1:47150`, for TCP. Any app on the unit can use it. No permission or firewall rule is needed, because the connection does not leave the unit.

1. Connect to `127.0.0.1:47150`. If that fails, the VPN app is not running: ask the user to open it.
2. Send `CONNECT 192.168.1.10:8123 HTTP/1.1`, a `Host:` line and an empty line. **Wait for the answer** before you send more.
3. After `HTTP/1.1 200` and an empty line the connection leads to that address. HTTP, TLS or anything else goes over it as usual.

| Answer | Meaning |
|---|---|
| 200 | connected |
| 400, 405, 431 | the question was wrong; only `CONNECT` is known |
| 403 | not an address in the tunnel |
| 502 | the name was not found, or no name server is set in the VPN app |
| 503 | the VPN is off, not connected, or has too many connections |
| 504 | nothing answers there, or it refused |

Up to 16 connections at a time, for all apps together. Names are looked up inside the tunnel, never outside.

Please:

- make it a setting of your app that is off at first, and try the direct way first where there is one
- do not take "reached through the tunnel" for "the car is at home"
- use TLS, or trust the network at the other end: the tunnel protects the way to the server, not beyond it
- do not start the VPN app's programs, and do not read its folder

`GET http://127.0.0.1:47149/api/state` says in `state` whether it is `off`, `looking`, `knocking` or `up`.

A small example in C: `through()` in Smart Home's [`core/net/http.c`](https://github.com/nis057489/sensushome/blob/main/core/net/http.c).
