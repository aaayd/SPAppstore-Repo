# Senscloud

**Your own Nextcloud, on the car's screen.** Play your music on the way, leaf through your photos and PDFs while you wait, watch a video when you are parked, and take whole folders along on a USB stick for where there is no internet. Everything comes straight from your own server.

An unofficial, free and open source client, not affiliated with Nextcloud GmbH or Volvo.

![Home, with Continue for what played last](images/continue.png)
![Your files](images/files.png)
![The music player](images/player.png)
![Photos by date](images/photos.png)

## New in 0.1.5

- A safety fix: a number that did not fit into its line of text made the app hang. No way to get there in normal use is known

## New in 0.1.4

- **Smoother videos**, above all in Full HD, and more reserve for the sound
- Videos load a little more before they begin, so that they stop less often on the way
- Videos with 50 or 60 pictures a second go on at once after a wait for the internet

## New in 0.1.3

- **Go on where you stopped**, in videos, PDFs and recordings of ten minutes or more. **Continue** on the home page brings back what played last, also after the car was off
- **Save a whole folder to the USB stick**, with the folders in it. Stopped on the way, it goes on from there the next time
- **Photos by date**: newest or oldest first, or only one month or year
- **Videos for a passenger** on the road, asked for every single video
- The tile shows the app's icon and name at its top

![Choose a month or a year](images/dates.png)
![A folder on its way to the USB stick](images/saving.png)
![Asked for every video on the road](images/passenger.png)

## What it does

- **Files**: browse, sort, search, add to favorites, rename, delete, and share by QR code
- **Music**: mp3, flac, wav and m4a with cover, shuffle and repeat. It plays on while you drive
- **Photos** on the full screen, with a slideshow
- **PDFs and texts**: swipe from page to page, zoom in
- **Videos** while parked: mp4, m4v and mov. Others, such as mkv and HEVC, if your Nextcloud has the Memories app with transcoding turned on
- **USB stick**: what you saved there opens and plays without internet
- **Calendar** and **notifications** of your Nextcloud
- **PIN lock**, if you want one, and up to four people signed in
- English, Romanian, German, French, Spanish, Italian, Dutch and Swedish

![A PDF](images/pdf.png)
![A video, parked](images/video.png)
![The coming events](images/calendar.png)
![The tile on the home screen](images/tile.png)

## What you need

- An IHU 3.0, 3.1 or 3.2. **Videos need a 3.2**
- Homebrew 0.1.16 or later
- A Nextcloud 20 or later that the car can reach over the internet, best with HTTPS on port 443

## How to install

1. Press **Install** on this page. Your login and settings stay when you update.
2. Open Senscloud while parked, and go to full screen.
3. Type your server's address and press **Connect**.
4. Scan the QR code with your phone and allow the access there. Done.

**Without a phone:** sign in with your name and password instead.

**With two-factor sign-in (2FA):** the QR code works as it is. With a name, type an app password in place of the password. You make one in Nextcloud under **Settings, Security**.

**From a USB stick:** put the `.vbf` from github.com/aflorea4/senscloud/releases on the stick, then in Homebrew open **Repositories**, **Install from USB**.

**To use the USB stick in the app:** open the details of a file or folder, and press **Save to USB stick**. You find it again under **On the USB stick**.

## While you drive

Music, lists and the calendar stay. Keyboard, photos, texts and PDFs are closed until the car stands still, and a video stops.

> [!WARNING]
> **The driver must not watch.** A passenger can go on with a video, and is asked every time. In many countries a video in the driver's view is against the law, whoever it is for. The app cannot tell who presses the button.

## Tried in a car

Version 0.1.2, in one Volvo XC40 with an IHU 3.2, not in depth. These worked: installing, the tile and full screen, sound and volume, signing in with a name and password, the PIN lock, pictures, texts, PDFs, a video with sound, and the reversing camera while the app is in use.

**Not tried in a car yet:** what is new since 0.1.3, and the app as a whole on a 3.0 or 3.1. Nobody has reported on signing in by QR code, the car's play, next and previous buttons, the driver display, phone calls, the calendar or the USB stick either.

> [!CAUTION]
> Installing unofficial software can permanently damage your car's head unit. You use it at your own risk.

## Good to know

- It does not upload or edit files. PDFs that ask for a password, and files of 4 GB or more, cannot be opened
- Photos go by the date of the file, not by when they were taken
- The login is stored on the unit, where other apps can read it. Sign out before you give the car away

## Help make it better

**Testers are wanted**, above all with an IHU 3.0 or 3.1. Say how it went, report a bug or wish for something at github.com/aflorea4/senscloud/issues

Source: github.com/aflorea4/senscloud, GPL 3.0. PDFs are drawn by MuPDF, GNU AGPL 3.0.
