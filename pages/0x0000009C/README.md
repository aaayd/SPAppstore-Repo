# SensPlay

Apple CarPlay in a large view on the centre screen, with a start page of its own. On the 12.3" driver display it can also show the iPhone's map, a clock or the current song between the dials. In English and Czech.

![Start page](images/home-en.png)

> [!WARNING]
> This is a test version. 0.8.1 has not run in a car yet. 0.8.0 was tried in one car, a V60 with IHU 3.2 and a cable: 35 minutes on a drive without a crash. Other cars, other CarPlay programs and wireless adapters are not tried with either. Try the reversing camera in a parked car first. There is no warranty and you use it at your own risk.

## SensPlay or CarPlay Full?

SensPlay is made from [CarPlay Full](https://github.com/nis057489/Sensus_Fullscreen_Carplay), and only one of the two can be installed. Both show CarPlay in a large view, can put the iPhone's map between the dials and can pinch to zoom.

- **CarPlay Full** keeps to CarPlay and its map, and runs on an IHU 3.0, 3.1 and 3.2. Its map is also made for cars with the CarPlay program `0F5D5C05`.
- **SensPlay** is for an IHU 3.2 only. It adds a start page with a clock, shortcuts and four themes, and a clock or the current song between the dials.

## Before you install

- You need an IHU 3.2 in which the car's own CarPlay already works.
- Uninstall CarPlay Full, Lysview or any other app for large CarPlay first. Two of them get in each other's way.
- Use a cable. With a wireless adapter keep the window between the dials and Pinch to zoom off: a tester with an XC90 reported that the whole display unit restarted with an earlier version.
- With the CarPlay program `0F5D5C05` nothing is shown between the dials. With the 8" driver display probably nothing either.

## First start

The app starts in Czech. Tap the round button at the top right of the start page, then the button **Čeština** at the top, left of **Pokusy**, once.

The window between the dials is off after installing. The last icon in the row opens the page where you turn it on.

## Known faults

- Touch is new in 0.8.1 on all pages of the app, but not tried in a car yet. In 0.8.0 the start page of Tiles, Calm and Landscape responded badly. If a theme gives you trouble, choose Classic.
- The song's name between the dials can be missing until the iPhone is connected again.
- Wider view makes the map between the dials less smooth, 14 to 15 pictures a second instead of 30.
- The app's icon can be missing in the car's menu.
- The car's own CarPlay can stay black after you have used the app, until you close the app and connect the iPhone again.

More is under what is new. The guide and a place for reports are in the repository on GitHub.

Unofficial, not affiliated with Volvo or Apple.
