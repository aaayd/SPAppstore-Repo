# ParkTube

YouTube on the car's screen: search, browse and play over the car's own internet connection, without a phone app.

**Parked you watch, while driving you listen.** The picture is there only while the car is parked. It goes as soon as the car tells the app that it moves, and the sound plays on.

![Home](images/home.png)
![Results](images/results.png)
![Parked, with the picture](images/film.png)
![Driving, the sound](images/sound.png)

> [!CAUTION]
> Tried in one car only, with an IHU 3.2. Another car may tell the app less. Try it parked first. On the first drive, let a passenger check that the picture goes.

## What you need

- An IHU 3.2
- Internet in the car, such as a phone's hotspot. An hour takes about 0.2 GB at 360p, 0.3 GB at 480p and 0.5 to 1 GB at 720p

## Showing the picture

1. Start a video. It begins with its sound
2. Press **Show the picture**, and answer **The car is parked** if it is

If the car sends the app no live speed, you are asked again for every video.

![The question](images/question.png)

## If the picture stays away in a parked car

The page of the sound says in one sentence what the car tells the app. Wait half a minute with the car standing. If it stays so, make a folder `ParkTube` on a USB stick and leave the stick in for ten seconds after using the app: the log on it names the signal. Please report it with that log at [github.com/veso-markov/parktube](https://github.com/veso-markov/parktube/issues). The log has no titles, searches or places in it, but it does have speeds and gears with their times, and what you post there is public.

## Tried in a car

Version 0.1.0, in one car with an IHU 3.2. These worked:

- Installing with Homebrew, opening, searching and going through the lists
- A video with its picture while parked
- The picture going by itself when the car moves off
- The sound while driving

Not reported from a car yet: the reversing camera, phone calls and other sources, the driver display, the car's play button, and long use. Version 0.1.1 takes out a page that listed the car's signals and has a smaller icon. It was not tried in a car.

## Good to know

- No account: no subscriptions, no comments, no videos with an age limit, no live streams
- What you watched is kept on the unit, for *Continue watching*. It can be turned off and cleared in the settings
- It can stop working when YouTube changes something

---

By veso-markov, under the GPL 3.0, made from Senscloud by aflorea4. **Unofficial**: not made or endorsed by YouTube, Google or Volvo, and YouTube's terms do not allow other apps to use its videos this way. The pictures were made on a PC, and the videos in them are made up.
