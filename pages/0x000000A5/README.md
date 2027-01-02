# Senradarr

**Your Radarr library in your car. Browse it, add movies, pick releases and watch the queue.** It talks to your own Radarr server, directly or through your Tailscale network with Senscale.

An unofficial, free and open source client, not affiliated with Radarr, Tailscale or Volvo.

![The library](images/library.png)
![Details](images/title.png)
![Add](images/add.png)
![Choose a release](images/releases.png)
![Upcoming](images/upcoming.png)
![The queue](images/activity.png)
![Missing](images/missing.png)
![The server](images/system.png)
![The tile on the home screen](images/tile.png)
![While driving](images/driving.png)
![Locked with a PIN](images/pin.png)

> [!WARNING]
> **Tried in a car with an IHU 3.2, not in depth:** it opens, the server, API key and Senscale can be set up, and the screens look right and move smoothly. Not confirmed in a car yet: a connection to a real Radarr, directly or through Senscale, the PIN, the lock while driving, and IHU 3.0 and 3.1. Those were tested only in an emulator, against a made-up server. Installing unofficial software can permanently damage your car's head unit. You use it at your own risk.

## New in 0.1.0

- The first version

## What it does

- Your **library** as posters, filtered by missing, on disk or not out yet, and sorted four ways
- A **movie** with its plot, rating, size and quality: search for it, choose its release yourself, change its quality profile, monitor it or not, refresh or delete it
- **Add** a movie: search, choose folder and quality profile, and let Radarr look for it right away
- **Upcoming** releases, the **download queue** and the **history**
- Everything that is **missing**, with one button to search for all of it
- The **server**: version, disk space and what Radarr warns about
- A **PIN**, if you want one, that locks the app by itself
- Tile and full screen in English, Romanian, German, French, Spanish, Italian, Dutch and Swedish

It manages your library. **It does not play anything.**

## What you need

- An IHU 3.0, 3.1 or 3.2
- Your own Radarr server, version 5 or newer, and its API key: in Radarr under Settings, General
- To reach a server at home: Senscale, signed in and connected. Or a server with an https address on the internet

## How to start

1. Press **Install** on this page.
2. Open the app while parked, go to full screen and press **Connect**.
3. Type the address, such as `http://nas:7878`, and the API key. Turn on **Through Senscale** if the server is in your Tailscale network.
4. Press **Connect**.

The key is long. It can come from a USB stick: make a folder `Senradarr` on it, with a file `connect.txt`:

    address=http://nas:7878
    key=your API key
    senscale=1

Then press **Read from a USB stick**, and delete the file afterwards.

## While you drive

Only numbers can be seen, and nothing can be pressed: how much is in the queue and how much is missing. Lists, posters and the keyboard wait until the car is parked.

## Good to know

- The API key gives full control over Radarr. It is stored on the unit, unencrypted, and other homebrew apps could read it. The PIN keeps people out of the app, but encrypts nothing
- With `http://` and without Senscale the key travels unencrypted. The app says so
- If Senscale is off, the app says so. It never goes round it
- **Forget the server** before you give the car away
- No telemetry. It speaks with your server only

## What it does not do

- Play, rename or import files by hand
- Change the settings of Radarr: indexers, download clients, profiles, tags
- Added movies count as available once they are released; another minimum availability is set in Radarr
- Show more than 6000 movies, or more than one server

## Help make it better

**Testers are wanted.** Say how it went, also when all is well, at github.com/aflorea4/sensarr/issues

Source: github.com/aflorea4/sensarr, GPL 3.0.
