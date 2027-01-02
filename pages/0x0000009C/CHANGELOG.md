# Changelog

The versions before 0.7.0 were private and are listed only to show what has been tried.

## 0.8.4 (2 January 2027): test version

Four languages, and repairs after the log of the drive with 0.8.2. **It has run on a computer only, not in a car yet.** Settings from 0.7.2 or newer should stay when you install it over them.

New:
- **German, Italian, Polish and Slovak.** The button at the top of the settings now opens a page with all six languages. Automatic follows the language of the car's system, and is English if that is none of the six. No native speaker has read the new texts yet, so please tell me about mistakes.
- A trial, off after installing: **Smoother map while driving**, on the first page of the trials. It works only together with Lighter map on the driver display. CarPlay in the middle could stutter because of it. Nobody has tried it in a car.

Changed:
- **The song's name stays while the music is paused**, for up to two minutes. Before, it went after about 8 seconds, for example while you dictated a message.
- **The map between the dials:** only the small parts of a picture that have changed are written. In an emulator that is 36 to 51 % less on a drive, and the picture is the same.
- **Touch in Tiles and Calm:** there is now a full area in the colour of the page under the settings icon of both, the icons of Calm and the Back button in the settings of Tiles. In the log the display never cancelled a press on a button that has such an area. You do not see it. Landscape stays as it was, and so does the safety net of 0.8.3.
- **Put back a missing icon in the car's menu** (a trial, off after installing) also works about a minute after the car starts, not only when you open the app. I do not know whether the menu then shows the icon.
- **Open the app when the car starts** kept turning itself off if a USB stick with the folder `CarPlayV60-off` stayed in the car. That folder is the emergency switch. The page now says so.
- The app no longer needs the system function that could keep 0.8.3 from opening on an IHU 3.0. That is checked in an emulator only, and the app is still for IHU 3.2.

Known faults:
- **After the car starts the app may not open on the centre screen**, though the map and the song come up between the dials. I know this from one car with 0.8.3. **0.8.4 does not repair it.** Tap the tile.
- After a stick with `CarPlayV60-off` the switch for the missing icon looks on, but the icon is put back only when you open the app, until you turn the switch off and on again.
- The others of 0.8.3 below, apart from the song's name and the one about IHU 3.0.

## 0.8.3 (2 January 2027): test version

Small repairs after 0.8.2 ran in a car. **Published after tests on a computer only.** Since then I have one short message about it, from a V90 with IHU 3.2: it runs smoothly, but after the car starts the app does not open on the centre screen. Settings from 0.7.2 or newer should stay when you install it over them.

Changed:
- **Touch in Tiles, Calm and Landscape.** With 0.8.2 the display in one V60 cancelled about half of the presses in these themes within 5 milliseconds, 75 of 148, and none of 56 in Classic. I do not know why. Two things are different now. The areas for the finger are built the way Classic has them, and a press that the display cancels within 60 milliseconds counts as a tap. **This is a safety net, not a repair of a known cause.** If something gets pressed by itself, turn off **Count a touch the car takes back at once** on the third page of the trials. It is on after installing.
- **Open CarPlay when an iPhone connects** now also counts for an iPhone that is connected already when you open the app. Before, you got the start page.
- When you leave CarPlay for the start page yourself, it stays until the iPhone is unplugged or you open CarPlay again. The reversing camera does not bring CarPlay back over it.
- The fuel range next to the date has a small fuel pump in front of it instead of a word.
- If the app does not find the song's place in the car's CarPlay program, it offers to save a copy of that program. The stick does not work while the iPhone is connected, so the copy is now kept in the display first, and the button **To the stick** moves it over once the iPhone is unplugged. It is a file of Volvo's, so do not publish it.
- The log says why the car icon in CarPlay is at the top and not in the dock.

Known faults:
- **IHU 3.0 is not checked with this version.** It uses a system function that older versions did not. If a 3.0 lacks it, the app will not open. The app is listed for 3.2 only. If you have a 3.0 and 0.8.2 runs there, keep the file of 0.8.2. I have not verified going back to an older version.
- **The car's own CarPlay can stay black** after you have used the app, until you close the app and connect the iPhone again.
- **The app's icon can be missing in the car's menu.** In the V60 it was there right after installing 0.8.2 and gone after the display's next start. The app itself opens all the same.
- The map between the dials can stutter on a drive, with Near view too.
- The song's name goes about 8 seconds after you pause the music.
- What the app does with a wireless adapter and when the car starts is still checked only in an emulator. **The restart of the whole display unit with an adapter** is not explained. Keep the window between the dials and Pinch to zoom off with one.
- The others of 0.8.1 and 0.8.2 below.

## 0.8.2 (2 January 2027): test version

Wireless adapters, the start with the car, and repairs in the part that runs inside the car's CarPlay program. **Published after tests on a computer only.** Since then it has run in one V60 with a cable for about 35 minutes, partly on a drive, without a crash. What it does with a wireless adapter and when the car starts is checked only in an emulator. The pages are the same as in 0.8.1. Settings from 0.7.2 or newer should stay when you install it over them.

Changed:
- **Wireless adapters on IHU 3.2.** An adapter takes the screen without being asked, so the car opened its own CarPlay page and closed the app. Now the app remembers an adapter once one has taken the screen in two connections while SensPlay was open and waiting for CarPlay. **Those first two times the app still closes.** From the third connection on CarPlay should stay in SensPlay. After three connections in a row by cable the app forgets the adapter again. With some adapters this may not help at all.
- More room for the pictures that an adapter sends all at once.

Fixed, for every car, with a cable too:
- **Open the app when the car starts** (a trial, off after installing). If the display had already brought the app back by itself as a tile that you cannot see, the switch did nothing. Now the app counts as open only once it can be seen. I do not know yet whether the display then really shows it.
- A command for the iPhone goes only to the connection that is still there. Before, it could go to one that had ended.
- Each connection of the map between the dials is closed once, not twice.
- If the app ended in the middle of a call to the car's CarPlay program, that program could wait forever, and CarPlay did not come back until the display's next start. The app now ends such a call when it starts again.
- After the iPhone was connected again with the app closed, the next start took another 1.5 MB of memory in the car's CarPlay program. Now it uses the same place again.
- If the reversing camera came on in the very moment when the app gave the screen back, the car's CarPlay program did not learn of it.
- The log has a correct line about the switch for the start with the car, and Save also copies the small log of the program that opens the app.

Known faults:
- All of those of 0.8.1 below, apart from the start with the car.
- **Touch in Tiles, Calm and Landscape is still unreliable.** In the V60 the display cancelled about half of the presses. 0.8.3 is made to deal with it.
- **The restart of the whole display unit with a wireless adapter**, which a tester reported with an earlier version, **is not explained, and I do not claim that it is repaired.** Keep the window between the dials and Pinch to zoom off with an adapter.

## 0.8.1 (1 January 2027): test version

Repairs after the first drive with 0.8.0, and clearer texts. **Published after tests on a computer only.** Settings from 0.7.2 or 0.8.0 stay when you install it over them.

Changed:
- **Touch on all pages of the app is new.** A tap counts when the finger comes off up to 40 points beside the button. For 0.3 seconds after a page opens, and for a quarter of a second at the place you have just tapped, a tap is left out, so that one tap does not do two things.
- The language button no longer lies where the settings icon of the start page is. It has changed places with Trials.
- In Tiles and Landscape the settings icon begins lower, away from the car's top bar, its area is larger, and you see when you press it. The rows of Landscape are higher while no tyre warning is shown.
- About a hundred texts are rewritten, in Czech and in English. In Czech the trials are now called Pokusy.
- When the car's CarPlay program empties the place of the song's name, the old name stays for no longer than 8 seconds, then the line is empty. The log says why no name is shown.
- The log notes where and when the app's own pages were tapped. Where you tap in CarPlay it does not note.
- Wider view asks the iPhone for 30 pictures a second if Lighter map on the driver display is on. That is a trial, off after installing. Without it the rate stays at 14 to 15.

Known faults:
- **Open the app when the car starts (a trial, off after installing) does not work** in a car whose display brings the app back by itself after a start, as a tile that you cannot see. I learned this from one car after 0.8.1 was published. It is the same in all older versions. 0.8.2 is made to repair it.
- In that car the car's own CarPlay also opened when the iPhone was connected, and closed the app.
- **Why taps were lost in 0.8.0 is known only in part.** Every shortcut whose tap reached the program in the first drive was carried out. So I cannot promise that touch in Tiles, Calm and Landscape is right before it has been tried in a car.
- **The song's name between the dials can still be missing**, sometimes until the iPhone is unplugged and connected again. In the first drive it came in two of five connections. The car itself did not show it either. The cause is not known.
- **Wider view makes the map between the dials less smooth:** 14 to 15 pictures a second. With Near view it is 30. If the video chip fails in the middle of a connection with Wider view, the processor has to decode 30 pictures a second until you unplug the iPhone, and the map may stutter.
- **Once in the first drive with 0.8.0** the car closed the app when the iPhone was connected again after four minutes, and showed its own CarPlay. The app started again by itself 11 seconds later. I do not know why.
- **The app's icon can be missing in the car's menu.** The app itself opens all the same. The cause is not known. A trial can put the icon back, it is off after installing.
- **With a wireless CarPlay adapter keep the window between the dials and Pinch to zoom off.** A tester with an XC90 and IHU 3.2 reported that the whole display unit restarted after starting an earlier version with one. The cause is not known.
- After the app has been used, the car's own CarPlay can stay black until you close the app and connect the iPhone again. I know this from the code.
- With the CarPlay program `0F5D5C05` the map between the dials does not work, and CarPlay may be small after the iPhone is connected a second time. Nobody has tried the app in such a car.
- If the app or the car stops within 20 seconds after the iPhone connects, the app turns the window between the dials and Pinch to zoom off. That does not prevent a crash, only its repetition.
- In the Classic theme the largest Tall clock touches the roof of the XC90 and XC40.
- Buttons on the steering wheel do not work. The car does not pass them on.

## 0.8.0 (1 January 2027): test version

The first public version. **Published after tests on a computer only.** Since then tried in one car, a V60 with IHU 3.2 and a cable: 35 minutes on a drive without a crash, and after the camera CarPlay came back both times. What does not work well is under Known faults. Other cars, other CarPlay programs and wireless adapters are not tried with it. There is one edition for everybody now.

New:
- Four themes: Classic (the look so far, set after installing), Tiles, Calm and Landscape, each with four or five colours. They are on the page Theme and car in the settings.
- The range on fuel next to the date, off after installing.
- In the trials, off after installing: the app can put back its icon in the car's menu if the file is missing. At each start the log notes whether it is there.
- A hidden part for developers. It only reads.

Changed:
- Large CarPlay is drawn as soon as a picture is whole. Only the changed parts of the map between the dials are written. Both helped in an emulator. In the V60 CarPlay has the same delay as with 0.7.2, 18 to 19 ms, so do not expect it to be faster.
- Only the page that is seen is loaded at the start, the other one a little later.
- The advice in the app's texts: a display with Sensus cannot be restarted by hand, so lock the car and leave it for about half an hour.
- If the app, the car's CarPlay program or the display unit stops within 20 seconds after the iPhone connects, the app turns the window between the dials and Pinch to zoom off, and the page says why. This does not prevent a crash, only its repetition, and it has only run on a computer. If the car cuts the power in that time, the window can be off without a crash.
- While the window between the dials is off, the dial icon opens its page with a warning instead of turning it on.
- The trial of a lower map is over. It left an empty strip under the map and hid the arrival time.

Fixed:
- The dial icon brings the map back with the song, if you chose it so.
- CarPlay took a slower way for a whole run when the car gave the app a piece of graphics memory in an unusual place.
- One reason why the name of the song before stayed between the dials, as one tester saw. In a car the old name can still stay, see the known faults.
- If the video chip (a trial) cannot decode the map, the processor takes over.
- Two possible crashes in the core, found in CarPlay Full 0.8.9. No test brings them about, so only the normal way is checked.

Known faults (some are repaired in 0.8.1):
- **Touch in the new themes:** in Tiles, Calm and Landscape the start page responds badly, sometimes only to the third tap, probably worst in Landscape. Classic, set after installing, works well. Please stay with it for now.
- **The language can change by itself, in every theme:** one tap on the settings icon can also switch the app's language. The language button at the top right of the settings brings it back.
- **The car's own menu can open instead of the settings** in Tiles and Landscape, because the settings icon is right under the car's top bar.
- **The song's name between the dials is sometimes missing, and sometimes the old one stays**, until the iPhone is unplugged and connected again. The cause is not known. When the name was missing, the car itself did not show it either.
- **Wider view makes the map between the dials less smooth:** 14 to 15 pictures a second. With Near view it is 30.
- **The app's icon can be missing in the car's menu.** The app itself opens all the same.
- About the missing icon: 0.7.2 lost it after the display's next start, and with 0.8.0 its files were missing in the V60 too. I do not know the cause.
- **With a wireless CarPlay adapter keep the window between the dials and Pinch to zoom off.** A tester with an XC90 and IHU 3.2 reported that the whole display unit restarted after starting an earlier version with one. The cause is not known.
- After the app has been used, the car's own CarPlay can stay black until you close the app and connect the iPhone again. I know this from the code.
- With the CarPlay program `0F5D5C05` the map between the dials does not work, and CarPlay may be small after the iPhone is connected a second time. Nobody has tried the app in such a car.
- In the Classic theme the largest Tall clock touches the roof of the XC90 and XC40.
- Buttons on the steering wheel do not work. The car does not pass them on.

## 0.7.2 (1 January 2027): test version

Worked in one car, a V60 with IHU 3.2, only while parked. There is no separate 0.7.1, its changes are here.

New:
- The app is now called **SensPlay** (before: CarPlay TEST), with a new icon and a new sign for CarPlay on the start page.
- Clock style: tap the clock to choose one of six typefaces, five weights, three sizes and eight colours, for the start page and the driver display together or each on its own. After installing the clock looks as before.
- Car look: a line drawing of the XC40.
- In the trials, off after installing: a lower map from the iPhone when a song is shown under it.

Changed:
- With a song under it, the map keeps its full width and is cut a little at the top and bottom. In 0.7.0 it was made smaller, which gave it sharp edges and a black gap at its sides.
- Once the window between the dials is on, the dial icon changes between the map and the clock. Turning it off is on the page Driver display.
- Date and clock in the tile are higher, away from the car.

Fixed:
- If a saved own picture cannot be shown, the page says so after a restart too.
- Long dates fit in the tile, and two texts that were cut short or too close to an edge are right.

Known faults:
- Two taps on the dial icon change Map and now playing to Map. Choose it again on the page Driver display.
- Updating from 0.7.0 loses the settings, because the app has a new name.
- The icon in the car's menu was the old one at first and missing after the display's next start.
- Buttons on the steering wheel do not work. The car does not pass them on.

## 0.7.0 (31 December 2026): test version

The first version for testers. Tried in one car, a V60 with IHU 3.2, only while parked.

New:
- Five icons at the bottom of the start page: CarPlay, navigation, music, phone and the window between the dials.
- A choice of the navigation app: Waze, Google Maps or Apple Maps.
- A page for the window between the dials: what is shown with and without a route, colours, background and the area of the map.
- Car look: line drawings of the V60, S60, V90, S90, XC60 and XC90, four backgrounds, or your own picture from a USB stick.
- Czech and English.
- Clock on the tile.
- In the trials, off after installing: back to the whole screen after the camera, large CarPlay with the app closed, the video chip decoding the map, and the map over a wireless adapter.

Fixed:
- The current song has a strip of its own under the map and no longer covers it.
- After an iPhone connects, the start page stays instead of CarPlay.
- The map between the dials should no longer flicker or disappear while driving. **Not tried on a drive yet.**
- The car's own notes about restarts go into the saved log only if you turn that on.

Known faults:
- With a song under it, the map has sharp edges and a black gap at its sides.
- Buttons on the steering wheel do not work. The car does not pass them on.
- If your own picture is damaged, the original drawing is shown, but after a restart the page still says that yours is.

## 0.6.0 (31 December 2026): private

Tried in one car.
- The current song between the dials was shown, but covered part of the arrival line in Waze.
- The map with a wider area was readable when parked. During a drive it flickered and disappeared.
- Buttons on the steering wheel did not work.

## 0.5.0 (31 December 2026): private

Tried in one car.
- The start page, large CarPlay with Waze, the shortcuts and the clock between the dials worked.
- The screen came back to the app after the reversing camera. After reversing twice in quick succession the app stayed a tile.
- CarPlay once came up small after the iPhone was connected. Connecting it again helped.
