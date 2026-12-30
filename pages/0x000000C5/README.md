# Senscloud

Files, photos, videos, music and calendar from your own [Nextcloud](https://nextcloud.com), on the car's screen. An unofficial client, not affiliated with Nextcloud GmbH or Volvo.

**Not yet tried in a car.** It was tested in an emulator of the IHU 3.0 and 3.2 only.

![Home](images/home.png)

## What you need

- A Nextcloud 20 or later that the car can reach over the internet, best with HTTPS on port 443
- An IHU 3.2 for videos. The rest is made for 3.0, 3.1 and 3.2

## Signing in

Type your server's address, press **Connect** and scan the QR code with your phone. That also works with two-factor sign-in. A name and an app password work too.

## What it does

- Files: browse, search, favourites, rename, delete, share by QR code, save to a USB stick
- Music that plays on while you drive, with the driver display and the car's buttons
- Photos, texts, PDFs and videos while parked. PDFs that need a password cannot be opened
- Calendar and notifications
- PIN lock, and up to four people signed in

![Files](images/files.png)
![A PDF](images/pdf.png)
![Player](images/player.png)
![Calendar](images/calendar.png)

The login is stored on the unit, where other apps can read it. Sign out before you give the car away.

Source and details: [github.com/aflorea4/senscloud](https://github.com/aflorea4/senscloud), GPL 3.0. PDFs are drawn by [MuPDF](https://mupdf.com), GNU AGPL 3.0.
