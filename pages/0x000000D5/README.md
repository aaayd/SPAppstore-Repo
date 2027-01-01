# RemoteLogger

Sends the logs of all homebrew apps to **your own server**, while they are being written. After a lost connection or a power cut it goes on where it was. For people who make apps, or help to find out why one does not work.

![All logs are uploaded](images/home.png)
![The address of your server](images/server.png)

![On the half screen](images/half.png)

## What it does

- Uploads the logs of every app that writes to the folder they share. A switch for each app leaves it out
- Uploads the logs on a USB stick too
- Shows what still waits, and when the last upload was

> [!IMPORTANT]
> **There is no server in the app.** You need one of your own, with *tusd*. Logs can contain private things: they go to the server you enter, and nowhere else.

## Your server

| | At home | From anywhere |
|---|---|---|
| Uploads | Only while the car is on your home Wi-Fi | Wherever the car has internet |
| You need | A computer at home with tusd | Also a domain name, nginx and open ports |
| Protection | **None**: not encrypted, open to your network | HTTPS and a token |

Whether the car lets an app connect to a computer at home has not been tried yet.

How to set it up, step by step: `github.com/aaayd/SensusRemoteLogger`

## In the car

1. Open RemoteLogger, then *Settings*
2. Enter the address of your server
3. Enter its token: 16 small letters. A server at home needs none

> [!CAUTION]
> Leave **Start with the car** off until the app has worked well in your car for a while. If the car then has trouble starting, a file named `remotelogger_recovery` on a USB stick turns it off.

---

By aaayd, under the PolyForm Noncommercial licence. The pictures were made on a PC, with made-up logs.
