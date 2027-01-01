# Senscloud

Files, photos, videos, music and calendar from your own [Nextcloud](https://nextcloud.com), on the car's screen. An unofficial client, not affiliated with Nextcloud GmbH or Volvo.

**Tried in one car, a Volvo XC40 with an IHU 3.2**, not in depth. On a 3.0 or 3.1 not tried in a car yet; for the 3.0 it was tested in an emulator. **Testers are wanted**, see below.

![Home](images/home.png)

## What you need

- A Nextcloud 20 or later that the car can reach over the internet, best with HTTPS on port 443
- An IHU 3.2 for videos. The rest is made for 3.0, 3.1 and 3.2

## Signing in

Type your server's address, press **Connect** and scan the QR code with your phone. That also works with two-factor sign-in. A name and an app password work too.

## What it does

- Files: browse, search, favourites, rename, delete, share by QR code, save files or whole folders to a USB stick
- Music that plays on while you drive, with the driver display and the car's buttons
- Photos, texts, PDFs and videos while parked. PDFs that need a password cannot be opened
- Goes on where you stopped in a video, a PDF or a long recording
- A passenger can go on watching a video on the road, asked for every video. The driver must not watch: in many countries that is against the law
- Calendar and notifications
- PIN lock, and up to four people signed in

![Files](images/files.png)
![A PDF](images/pdf.png)
![Player](images/player.png)
![Calendar](images/calendar.png)

## Tried in a car

Version 0.1.2, in a Volvo XC40 with an IHU 3.2. These worked:

- Installing with Homebrew
- Opening and closing, the tile on the home screen, and the full screen
- Taking over the car's sound, and the volume
- Signing in with an account and password, over HTTPS on a domain
- Setting a PIN, entering it, and the lock that comes by itself after a time
- Opening different files: pictures, Markdown texts (`.md`), PDFs with zooming in, and a video with sound
- The reversing camera: it comes up while the app is in use, and afterwards the app is back and goes on working
- Finding one's way around the app in general

**Known bug in 0.1.2:** in the tile, the space at the top stays empty. Changed in 0.1.3.

**New in 0.1.3 and not tried in a car yet:** going on where you stopped, saving folders, photos by date, the passenger's video, and the changed tile.

Not reported from a car yet: signing in by QR code, the car's play, next and previous buttons, the driver display, phone calls, the calendar, saving to a USB stick, and long use.

## Testers wanted

Please try it in your car and say how it went, above all with an IHU 3.0 or 3.1. At [github.com/aflorea4/senscloud/issues](https://github.com/aflorea4/senscloud/issues/new/choose) there are forms for bugs, for ideas and nice to haves, and for what worked in your car.

## Good to know

The login is stored on the unit, where other apps can read it. Sign out before you give the car away.

Source and details: [github.com/aflorea4/senscloud](https://github.com/aflorea4/senscloud), GPL 3.0. PDFs are drawn by [MuPDF](https://mupdf.com), GNU AGPL 3.0.
