# SkySpotter User Guide

SkySpotter shows the aircraft flying near you on a standalone Wi-Fi touchscreen. When the sky is quiet, it shows the time and weather. This guide covers firmware 0.5.2 on the 4.3-inch and 10.1-inch displays. The pictures show the 4.3-inch display; [10.1-inch display](#101-inch-display) lists what is different on the larger screen.

## Quick start

You need a USB-C supply (5 V), a password-protected 2.4 GHz Wi-Fi network and its password, and a phone to look up your location.

1. **Plug in the USB-C cable.** In normal landscape position the port is on the left. The start-up screen stays for 10 seconds and ignores taps. It shows the firmware version and the address of this guide.
2. **Follow set-up.** On a new display, or after Reset all settings, set-up opens by itself. Tap **Start**, then work through five steps. **Back** returns to the previous step.
    - **Wi-Fi:** tap **Choose network**, pick yours, enter its password, then tap **Done** and **Connect and save**. Set-up returns once the display has joined; tap **Next**.
    - **Updates:** SkySpotter checks for a newer version. If one is available, tap **Install now**; the display restarts and set-up begins again with Wi-Fi already joined. Otherwise tap **Next**.
    - **Location:** scan the QR code with your phone, or open [plus.codes/map](https://plus.codes/map). Find where the display sits and note its full code. Tap **Enter the code**, enter it, tap **Review**, then **Use this location**. Tap **Next**.
    - **Units:** distance, altitude and speed start as kilometres, feet and knots. Tap a row to change it, then tap **Next**.
    - **All set:** tap **Finish** to open Overhead.
3. **Set the radar range.** Tap **SETTINGS** > **Aircraft shown** > **Radar range**, enter 1 to 100 km, then tap **Apply**. The default is 20 km.
4. **Watch the status.** Once the top right reads **LIVE / ADSB.FI**, aircraft appear as they come into range. Until then you see the clock and weather.

![Start-up screen with the firmware version and the address of this guide](img/startup.png)

![Set-up Welcome page with Set up later and Start](img/setup-welcome.png)
![Set-up Wi-Fi step, before a network is joined](img/setup-wifi.png)
![Set-up Updates step, showing SkySpotter is up to date](img/setup-updates.png)
![Set-up Location step with a QR code that opens plus.codes/map](img/setup-location.png)
![Set-up Units step with kilometres, feet and knots](img/setup-units.png)
![Set-up All set page with the user guide QR code](img/setup-done.png)

**Set up later** skips set-up until the next restart. Set-up returns at each start until a location is saved. To set up by hand instead, join Wi-Fi under **SETTINGS** > **Wi-Fi and network** and set your location under **SETTINGS** > **Location**.

Until you set a location, SkySpotter uses downtown Toronto with a 20 km range. Your settings survive a power cut.

## Main pages

Five buttons along the bottom open **OVERHEAD**, **RADAR**, **HISTORY** and **SETTINGS**, and pause or resume live data.

### Overhead

Overhead shows one aircraft at a time and moves to the next every 15 seconds. It covers the eight nearest airborne aircraft that are in range and match your Aircraft shown settings.

![Overhead page with eight numbered areas, showing a sample Montréal to Los Angeles flight](img/overhead.png)

Sample flight; the numbers match the table below.

| No. | What you see | Tap it to |
| --- | --- | --- |
| 1 | Saved location in use, or "SkySpotter" | Open Wi-Fi and network |
| 2 | Position in the list, such as "1 of 5" | Step with **<** and **>**, or tap the count to pick from a list |
| 3 | Wi-Fi signal and live data status | Open Wi-Fi and network |
| 4 | Route map: green is flown, grey is still to go; a line traces the path the aircraft has actually flown | Open aircraft details |
| 5 | Photo, or the airline logo if there is no photo | Open the photo page (photo) or aircraft details (logo) |
| 6 | Operator, model, registration, altitude and speed | Open aircraft details |
| 7 | Route, callsign, distance flown and to go, arrival time | Open aircraft details |
| 8 | Page buttons | Change page, or pause |

- **Arrows** hold your choice for 60 seconds, then cycling resumes.
- **Picking from the list** holds that aircraft until it leaves range. To release it sooner, tap the count, then **Resume cycling**.
- **Altitude mark:** ▲ after ALTITUDE means the aircraft is climbing, ▼ descending, and a short bar level. No mark means the rate is unknown.
- **ETA** is the arrival time on the display's clock, such as 18:42, or 6:42 PM with the 12-hour clock. **+1** means arrival is tomorrow. It uses the display's time zone, not the destination's, and is estimated from distance and current speed. Until SkySpotter knows the local time, it shows the time remaining instead, such as 2 h 05 min.
- **No known route?** The map shows your local area, and the bar shows the aircraft's distance from you. The same happens with **Route not confirmed**, which means the listed route does not fit where the aircraft is.

### Clock and weather

With no matching aircraft in range, Overhead shows the local time, current weather, a three-day outlook and the last aircraft seen. It switches back when an aircraft appears. Local time follows the location you set, including daylight saving, so there is no time zone to choose.

![Overhead with no aircraft in range, showing the clock, weather and three-day outlook](img/idle.png)

This is the default for **SETTINGS** > **Screen** > **No aircraft in range**. That setting also offers flights elsewhere, airport weather, or a plain waiting message.

### Flights elsewhere

After a minute with nothing in range, Overhead shows aircraft near a busy airport instead, titled "Near Heathrow" or similar, with the usual route, photo and details. SkySpotter checks your own area every 20 seconds, and the first aircraft in range there brings the display straight back.

- **Airports:** Los Angeles, Dallas, Chicago, Atlanta, New York, Heathrow, Amsterdam, Paris, Frankfurt, Istanbul, Dubai and Sydney. SkySpotter prefers those where it is daytime.
- **Moving on:** it changes airport every 10 minutes, or sooner if one goes quiet.
- **Not recorded:** these aircraft never appear in History, the Logbook or watchlist alerts.

To turn it on, tap **SETTINGS** > **Screen**, then tap **No aircraft in range** until it reads **Flights elsewhere**. It is off by default.

### Airport weather

Airport weather shows the latest METAR, the standard aviation weather report, for an airport you choose. It appears whenever nothing is in range.

![Airport weather for Toronto Pearson in good conditions, with a green VFR badge](img/metar-vfr.png)
![Airport weather for Heathrow in poor conditions, with a red IFR badge](img/metar-ifr.png)

- **Top:** the airport code and the display's local time.
- **Badge:** the flight category: VFR green, MVFR blue, IFR red, LIFR magenta.
- **Report time:** in UTC with its age, such as "2200Z, 23 min ago". It turns gold once the report is more than 3 hours old.
- **Wind:** direction in degrees true and speed in knots, with gusts; VRB means variable, and Calm means no wind.
- **Visibility** in statute miles (SM), and **ceiling**, the lowest broken (BKN) or overcast (OVC) cloud layer.
- **Temperature and dew point** in °C or °F, as set in Screen; **altimeter** pressure in hPa and inHg.
- **Raw report** in up to three lines, with the credit "aviationweather.gov".

To choose the airport:

1. Tap **SETTINGS** > **Screen**, then tap **No aircraft in range** until it reads **Flights elsewhere**.
2. Tap the row again. The **Airport weather** page opens.
3. Enter the airport's 4-character ICAO code, such as CYYZ, KJFK or EGLL, then tap **Save**. **Next option** skips to the waiting message instead.

The row then reads "Airport weather CYYZ". Tap it to change the airport. The report is refreshed at most every 15 minutes, and only while this screen is chosen. If a refresh fails, the last report stays on screen.

| Message | Meaning |
| --- | --- |
| Fetching the latest report... | Waiting for the first report |
| No recent report from this station. Check the code in Settings > Screen. | The code is wrong, or the station has not reported recently |
| The weather service did not answer. Retrying. | A refresh failed; SkySpotter tries again by itself |
| The weather service refused the request. | The service turned the request away; try again later |

### Aircraft details and photo

Details lists the registration, type, operator and route, and whether the aircraft is climbing, descending or level. Tap **PHOTO** for a larger picture, the photographer's credit and a QR code linking to the original. Photos come from an archive, so the livery may have changed.

![Aircraft details page with Photo and Back buttons](img/details.png)

### Radar

Radar plots aircraft around your location with north at the top. Each ring is a quarter of your radar range, and the gold aircraft is the one selected on Overhead. Watchlist aircraft have an orange ring, or red for an emergency. A line behind each aircraft traces where it has flown; the selected aircraft's line is gold. Tap a callsign in the list for its details; the symbols on the plot do not respond to taps.

![Radar page with range rings and a list of nearby aircraft; one watchlist aircraft is ringed in orange](img/radar.png)
![Radar with the gold flown trail behind the selected aircraft](img/radar-trail.png)

Trails show best when following a flight for a while: SkySpotter keeps the whole flight, simplified as it grows.

### History

History lists the last six aircraft selected on Overhead, newest first, with the local time each was selected. The list clears when SkySpotter restarts. Aircraft from Flights elsewhere are never listed. This page also opens **Follow a flight** and the **Logbook**.

![History page with times and callsigns](img/history.png)
![Logbook with counts, top airlines and records](img/logbook.png)

### Follow a flight

Follow one flight anywhere in the world that the data source’s receivers cover, instead of the area around you.

1. Tap **HISTORY** > **Follow a flight**.
2. Enter a callsign or registration, then tap **Callsign** or **Registration** to match. Use the callsign, such as ACA787, not the ticket number AC787.
3. Overhead shows the flight once it is airborne. Until then, Overhead keeps the clock and weather (or airport weather) with a banner such as "Waiting for ACA105", the flight's status and a **Stop** button. With **Waiting message** chosen in Screen, the follow panel below shows instead.

SkySpotter returns to your area 10 minutes after the flight lands. To stop sooner, tap **HISTORY**, then the button that reads **Stop** and the flight’s name. A follow carries on after a restart or power cut.

![Keyboard for entering a flight to follow](img/follow-entry.png)
![Follow panel, shown with Waiting message, with a Stop following button](img/follow-waiting.png)

### Logbook

The Logbook counts the aircraft SkySpotter has shown today, in the last 7 days and overall. It also lists the top airlines and types, and the closest, highest and fastest aircraft.

- Each aircraft counts once a day. A restart can count one again.
- Flights you follow are not counted.
- Counts save every 30 minutes, so a power cut can lose the most recent ones.
- To erase everything, tap **Reset logbook** twice.

### Pause

**PAUSE** stops live data and clears the aircraft; the clock and weather keep running. Tap **RESUME** to start again.

## Settings

The Settings menu shows the current value beside each item.

![Settings menu with seven items](img/settings.png)

### Location

SkySpotter has no GPS, so you tell it where it is. Joining a different Wi-Fi network never changes the location.

![How to find a code, with a QR code that opens plus.codes/map](img/find-code.png)

- **Enter a location code:** use a full plus code, with 8 characters before the **+** and 2 to 7 after. SkySpotter adds the + for you. Short codes with a town name do not work.
- **Save a location:** tap **Saved locations** > **Save current location as...** and enter a name of up to 20 characters. Reusing a name overwrites that entry.
- **Switch location:** tap a saved location. Overhead opens with the new position in use.
- **Delete a location:** tap **Delete**, then **Confirm**.

SkySpotter keeps six locations. A seventh replaces the one used least recently.

![Entering a location code](img/location-code.png)
![Checking the location before use](img/location-check.png)

### Aircraft shown

These settings decide which aircraft appear on Overhead and Radar.

| Setting | Options | Default |
| --- | --- | --- |
| Radar range | 1 to 100 km, always entered in kilometres | 20 km |
| Lowest altitude | Any, 1,000, 2,000, 5,000 or 10,000 ft | Any |
| Highest altitude | No limit, 10,000, 20,000 or 30,000 ft | No limit |
| Aircraft types | All, airliners and jets, no helicopters | All |
| Viewing direction | Eight compass directions, ±45°, ±60° or ±90° wide, or all | All directions |

Use **Viewing direction** to match a window: choose the way it faces and how wide the view is. Aircraft with an unknown altitude or type are never hidden by those filters. Watchlist aircraft always show, whatever these filters say, as long as they are within the radar range. **Show all aircraft** clears every filter but keeps the radar range.

![Aircraft shown settings](img/aircraft-shown.png)
![Compass for choosing a viewing direction](img/direction.png)

### Watchlist

The Watchlist alerts you when an aircraft of interest appears. Tap **Aircraft shown** > **Watchlist** to change it.

- **Emergencies:** aircraft sending code 7500 (hijack), 7600 (radio failure) or 7700 (emergency). On by default.
- **Rare heavies:** the A380, 747, An-124, An-225, C-5 and Beluga families. On by default.
- **Your own entries:** up to five registrations, aircraft types or callsigns.

A match shows a banner for 30 seconds, orange for most and red for emergencies. Tap it to see the aircraft. Each aircraft alerts once every 30 minutes at most. Watched aircraft show and alert even when Aircraft shown would hide them, as long as they are within the radar range.

![Watchlist settings](img/watchlist.png)
![Orange watchlist banner above the page buttons](img/banner.png)

### Display

Each tap on a row moves to the next option and saves it.

| Setting | Options | Default |
| --- | --- | --- |
| Distance | Kilometres, nautical miles, miles | Kilometres |
| Altitude | Feet, metres | Feet |
| Speed | km/h, knots, miles/hour | Knots |
| Cycle flights | Off, every 15, 30 or 60 seconds | Every 15 seconds |

With cycling off, Overhead follows the nearest aircraft. **Restore defaults** resets these four settings only.

### Screen

| Setting | Options | Default |
| --- | --- | --- |
| Brightness | 25, 50, 75 or 100% | 100% |
| Night mode | Off, dim, screen off | Off |
| Night hours | Start at 21:00, 22:00, 23:00 or 00:00; end at 06:00 or 07:00 | 22:00 to 07:00 |
| No aircraft in range | Clock and weather, flights elsewhere, airport weather, waiting message | Clock and weather |
| Clock | 24-hour, 12-hour | 24-hour |
| Temperature | °C, °F | °C |

During night hours, the first tap only lights the screen. It stays lit for a minute after your last tap. Night mode starts working once SkySpotter knows the local time.

![Screen settings with their default values](img/screen.png)

### Wi-Fi and network

The Wi-Fi icon on the main pages shows signal strength. All three segments lit is strong, one is weak, and none means not connected.

- **Add a network:** tap **Wi-Fi settings** > **Nearby**, choose it, enter the password and tap **Connect and save**. It is saved only after it connects.
- **Hidden network:** tap the **Network** field and type the name exactly.
- **Moving between places:** SkySpotter remembers four networks and joins the strongest one it can find. A fifth replaces the one used least recently.
- **Remove a network:** tap **Saved networks** > **Forget** > **Confirm**.
- **Turn Wi-Fi off:** tap the **Wi-Fi** row. Saved networks are kept.

![Nearby networks list](img/nearby.png)
![Password keyboard](img/keyboard.png)

Open networks, and those that need a web sign-in page, are not supported. Passwords must be 8 to 63 characters. For an iPhone hotspot, turn on **Maximize Compatibility** on the phone.

On the keyboard, tap **shift** once for one capital or twice for caps lock. Tap **#+=** for symbols. **Show** reveals the password as you type.

### Reset all settings

This returns SkySpotter to its out-of-the-box settings. It cannot be undone. After the restart, set-up opens so you can join Wi-Fi and set your location again.

1. Tap **SETTINGS** > **About** > **Reset all settings...**
2. Read what will be erased, then tap **Continue**.
3. Wait for **Erase and restart** to turn red, then tap it. To back out, tap **Keep my settings**.

- **Erased:** location, radar range, saved locations, Wi-Fi networks, display and screen settings, filters, watchlist, logbook, the flight being followed, the airport weather code and the record of which What's new screen you have seen.
- **Kept:** the software version, update access and the **Install automatically** setting.

![What the reset erases and keeps](img/reset-1.png)
![Final reset confirmation](img/reset-2.png)

## Software updates

SkySpotter checks for a new version shortly after it starts and then every hour. Nothing is installed until you approve it, unless you turn on **Install automatically**.

1. Tap **SETTINGS** > **Updates** > **Check now**.
2. If a version is available, tap **Install**. This works once SkySpotter has been running for 30 seconds.
3. **Keep the power connected.** The updater screen shows progress as a percentage, then SkySpotter restarts.
4. Return to **Updates** and confirm the new version number.

Your networks, locations, settings, watchlist and logbook are kept.

### What's new

After each update, a What's new screen follows the start-up screen. It lists the changes, newest first, including any versions the display missed. Tap **OK** to close it; it shows once per version. A new or reset display opens set-up instead.

![What's new after an update, listing 0.5.2 and 0.5.1](img/whats-new.png)

### If an update fails

Wait first; the updater recovers from most failures by itself.

- **Nothing was written:** SkySpotter returns after 60 seconds on its existing version.
- **The install was cut short:** the updater retries after 1 minute, then at increasing intervals of up to 30 minutes. Keep it powered and within Wi-Fi range.
- **To act sooner:** tap **RETRY UPDATE** or **RETURN TO SKYSPOTTER**. Return works only if the installed version is intact.
- **The message mentions USB recovery:** the display needs to be repaired from a computer by whoever maintains it.

If set-up says "Updates are not set up on this display", or **Updates** says a USB tool is required, the display has no update access key. Whoever maintains the display can store one over USB. Live tracking works without it.

**Install automatically** is off by default. With it on, SkySpotter installs each new version when it finds one, then restarts. After a failed update it waits an hour before trying again.

## 10.1-inch display

SkySpotter on the 10.1-inch display has the same features as the 4.3-inch display, laid out for a larger screen. Stand it in landscape with the USB-C ports on the right. Both displays use the same version numbers. The build code under **SETTINGS** > **About** is different for each.

![Overhead on the 10.1-inch display, with nearby aircraft along the bottom](img/large-overhead.png)

### What is different

| Page | On the 10.1-inch display |
| --- | --- |
| Aircraft picker | Shows every aircraft in range on one page, up to eight, with airline logo, route, distance and altitude. Tap one to keep it on Overhead. Tap **Resume cycling** or **Return to automatic** to let SkySpotter choose again |
| History | Lists the last 16 aircraft. Those still in range show their distance in blue; tap one for its details. The list starts empty after a restart |
| Logbook | Adds a chart of aircraft seen on each of the last seven days, and shows the top five airlines and types |
| Settings | Every choice is on show; tap the one you want. Changes are saved at once |
| Aircraft shown | Viewing direction is on this page. Altitude limits that conflict are greyed out |
| Radar range | Quick choices are round numbers in your distance unit. **Other** opens a keypad in the same unit: 1 to 100 km, 1 to 54 nautical miles or 1 to 62 miles |
| Display | An example shows your chosen units |
| Screen | Night hours are set as a start time and an end time |

![The aircraft picker with eight aircraft on one page](img/large-picker.png)
![History with 16 recent aircraft](img/large-history.png)
![Logbook with the seven-day chart and the top airlines and types](img/large-logbook.png)
![Aircraft shown, with every choice on show](img/large-aircraft-shown.png)

### Updates on the 10.1-inch display

Tap **SETTINGS** > **Updates**, then **Check now**. If an update is offered, tap **Install**.

- SkySpotter keeps working while the update downloads.
- The screen then goes dark for about a minute while the update is saved. Do not unplug it. SkySpotter restarts by itself.
- If a new version does not start properly, SkySpotter goes back to the previous version by itself. The Updates page then says that the version did not start last time.
- Your settings, Wi-Fi networks, locations and logbook are kept.

Like the 4.3-inch display, it needs update access stored once by USB.

![Updates page on the 10.1-inch display](img/large-updates.png)

### More than one display at home

Several SkySpotters can share one internet connection. The aircraft data service limits how often one address may ask, so a display may now and then miss an update and catch up about 10 seconds later.

## Troubleshooting

Start with the status at the top right of the main pages. Tap it to see the connection and the reason for any failure.

SkySpotter gets positions from adsb.fi and switches to the backup, adsb.lol, by itself if adsb.fi fails twice in a row. It checks adsb.fi every 5 minutes and goes back when the check succeeds, or at once if adsb.lol also fails twice in a row. You don't need to do anything when the source changes.

### Live data status

| Status | Meaning | What to do |
| --- | --- | --- |
| LIVE / ADSB.FI | Working normally | Nothing |
| LIVE / ADSB.LOL | Working on the backup source | Nothing; it tries the main source again every 5 minutes, or at once if the backup fails twice in a row |
| LIVE / WAITING or FETCHING | Requesting data | Wait a few seconds |
| LIVE / RETRYING | The last request failed | Nothing; short spells are normal. If it lasts more than a few minutes, check the Wi-Fi signal |
| LIVE / WIFI OFFLINE | Not connected to Wi-Fi | Check **Wi-Fi and network** |
| LIVE / CLOCK WAIT | Waiting for the time from the internet | Wait; if it persists, check that the network has internet access |
| LIVE / BLOCKED | The data source refused access or failed a security check | Tap **PAUSE**, then **RESUME**; if it returns, try again later |
| LIVE / PAUSED | You paused it | Tap **RESUME** |

### Common problems

| Problem | Likely cause | What to do |
| --- | --- | --- |
| Clock and weather, or "NO FRESH AIRCRAFT", instead of a flight | Nothing airborne in range matches your settings | Check the location and Aircraft shown, then increase the radar range |
| Aircraft seen overhead but not on screen | A filter hides it, it is not in the source's data, or eight others are nearer | Tap Show all aircraft in Aircraft shown; if the area is busy, reduce the radar range |
| Route or operator unavailable | No record for that flight, common for private aircraft | Nothing; SkySpotter does not guess missing details |
| Route looks wrong | Routes are stored by callsign, and airlines reuse callsigns | Treat the route as a guide; SkySpotter marks one that does not fit as “Route not confirmed” |
| Wi-Fi network missing from Nearby | It is 5 GHz only, out of range, or not among the six strongest | Enable 2.4 GHz on the router, move closer, or tap **Type a name** |
| "New network failed twice" | Wrong password or weak signal | Re-enter the password using **Show** |
| A "?" in a network name | The name has a character the screen cannot show | Select it as normal; it still connects |
| Weak signal close to the router | The internal antenna may be disconnected | Compare the reading in **Nearby**: about −35 dBm is strong, −77 dBm or lower is unreliable |
| "Update access denied (HTTP 401)" | The device's update access key has expired or been replaced | Ask the maintainer to store a new key over USB; live tracking is unaffected |
| A low aircraft appears despite a high Lowest altitude | It is on your watchlist, which overrides the filters | Nothing; edit the Watchlist if you don't want it |
| Overhead shows "Near Heathrow" or another airport | **Flights elsewhere** is on and nothing is in range at home | Nothing; set **No aircraft in range** to another option to stop it |
| "No recent report from this station" | The airport code is wrong, or the station is not reporting | Check the code in **Screen** > **No aircraft in range** |
| Taps ignored after power-on | The start-up screen is showing | Wait 10 seconds |
| Screen is dim or dark at night | Night mode is on | Tap once to light it, then tap again to use it |
| Clock shows “--:--” or weather is missing | The weather service has not replied for this location yet | Wait a few minutes; if it persists, check Wi-Fi and network |
| Followed flight stays “Not in coverage yet” | It has not departed, is out of receiver range, or was entered differently | Check the callsign, or try the registration |

For a connection fault that persists, run **Wi-Fi and network** > **Connection test**. All four checks should read **Pass**. If the screen stops responding, unplug the power and reconnect it, but never during an update.

## Reference

SkySpotter is for interest only. Do not use it for navigation or safety decisions.

| Item | Value |
| --- | --- |
| Position updates | Every 10 seconds at most |
| Aircraft removed from view | When its last position is more than 15 seconds old |
| Aircraft tracked at once | 8 nearest that match your settings, airborne only |
| Radar range | 1 to 100 km |
| Saved Wi-Fi networks | 4 |
| Saved locations | 6 |
| Your own watchlist entries | 5 |
| Weather updates | Every 30 minutes at most |
| Airport weather updates | Every 15 minutes at most, only while chosen |
| Wi-Fi | 2.4 GHz, password-protected |
| Power | USB-C, 5 V |

### Data sources

| Information | Source |
| --- | --- |
| Aircraft positions | adsb.fi (personal use); adsb.lol as backup |
| Aircraft and operator | adsbdb.com |
| Routes | VRS standing data through adsb.lol; adsbdb.com as a second check |
| Photographs | planespotters.net, credited on screen |
| Weather and local time | Open-Meteo.com (CC BY 4.0) |
| Airport weather | aviationweather.gov (US Aviation Weather Center, public domain) |
| Maps | Natural Earth (public domain) |
| Typeface | Roboto (SIL Open Font License 1.1) |
| Airline logos | Wikimedia Commons; see [Credits](credits.html) |

### Privacy

SkySpotter sends its set location to the position sources so they can return nearby aircraft. The weather service receives it rounded to about 1 km. Following a flight sends its callsign or registration, and the flight is stored on the device until the follow ends. Airport weather sends only the airport code. Wi-Fi passwords are stored on the device without encryption. Before passing it on, use Reset all settings to erase your networks, locations, watchlist, logbook and stored follow. The update access key stays on the device.

## About

**Designed and Built by Robert W. Ayres**

SkySpotter is a standalone aircraft tracking display. To see its version, build and device ID, tap **SETTINGS** > **About**. The device ID tells one display from another.

To open this guide on your phone, tap **SETTINGS** > **About** > **User guide** and scan the QR code, or go to [edpork.github.io/skyspotter-guide](https://edpork.github.io/skyspotter-guide/).

![About page with version, data sources and the User guide button](img/about.png)
![User guide page with a QR code that opens this guide](img/user-guide.png)

### Credits

SkySpotter relies on these services and assets:

- **Aircraft positions:** [adsb.fi](https://adsb.fi/), used under its personal-use terms, with [adsb.lol](https://adsb.lol/) (ODbL) as backup.
- **Aircraft and operators:** [ADSBdb](https://www.adsbdb.com/), whose aircraft data credits PlaneBase.
- **Routes:** [Virtual Radar Server standing data](https://github.com/vradarserver/standing-data) (CC0), served by adsb.lol; ADSBdb as a second check.
- **Photographs:** [Planespotters.net](https://www.planespotters.net/). Each photo remains its photographer's work and is credited on screen.
- **Weather and local time:** [Open-Meteo.com](https://open-meteo.com/), CC BY 4.0.
- **Airport weather:** METAR reports from the [US Aviation Weather Center](https://aviationweather.gov/) (aviationweather.gov), US government data in the public domain, credited on screen.
- **Maps:** Made with [Natural Earth](https://www.naturalearthdata.com/), public domain.
- **Typeface:** [Roboto](https://github.com/googlefonts/roboto-classic), Copyright 2011 The Roboto Project Authors, SIL Open Font License 1.1.
- **Airline logos:** 591 logos from Wikimedia Commons, most in the public domain. Sources, artists and licences are on the [Credits page](credits.html).

SkySpotter is independent and not endorsed by any airline or data provider. Trademarks remain with their owners.
