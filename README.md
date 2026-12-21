# OpenRCT2 for the Miyoo Flip

RollerCoaster Tycoon 2 through OpenRCT2, set up for the Miyoo Flip running JimmyOS or Zlyme. The release zip copies straight onto the SD card. No game data is included: you add your own RCT2 files.

## Install

1. Buy RollerCoaster Tycoon 2: Triple Thrill Pack on [GOG](https://www.gog.com/game/rollercoaster_tycoon_2) or [Steam](https://store.steampowered.com/app/285330/). Both sell the Windows version. On a Mac:
    - GOG: download the offline installer, then `brew install innoextract` and `innoextract <installer>.exe`. The game files are in the `app` folder it makes.
    - Steam: open the Steam console and run `download_depot 285330 285331`. Steam prints the folder.
2. Download `Flip-OpenRCT2.zip` from the latest release and unzip it onto the root of the Flip's main SD card.
3. Copy the RCT2 game files into `Roms/Ports (PORTS)/openrct2/RCT2/`. Check that `RCT2/Data/g1.dat` exists.
4. Optional: copy RollerCoaster Tycoon 1 files into `Roms/Ports (PORTS)/openrct2/RCT1/` for the original parks.
5. On the Flip, open Ports and start **RollerCoaster Tycoon 2**. The first start unpacks the engine.

Unzipping a newer release over the card replaces the launcher, the engine and `save/config.ini`. It leaves your RCT files and saved parks alone.

## Flip settings

- Edge scrolling off. The right stick scrolls the map, so the pointer touching the screen edge no longer scrolls it too.
- Quit asks for confirmation, so an unsaved park isn't lost by accident.
- Autosave every 5 minutes (OpenRCT2's default, kept).

## Controls

| Flip | Game |
| --- | --- |
| Left stick | Move the pointer |
| A / B | Left click / right click |
| Right stick | Scroll the map |
| L1 | Zoom out |
| Click left stick | Zoom in |
| R1 (hold) | Slow, precise pointer |
| L2 / R2 | Rotate the view |
| Y | Rotate the piece you are placing |
| X | Close the top window |
| D-pad | Rides, scenery, paths, water |
| Start | Pause |
| Select | Cancel building |
| Select + R1 | Save |
| Start + Down | Type text (Up/Down picks a letter, Start finishes) |
| Menu + Start | Quit to the Flip menu |

## How this repo works

`port.lock` pins the PortMaster build of OpenRCT2 by URL and SHA-256. `files/` holds the Flip launcher, button map and settings. `build.py` downloads the pin, checks it and writes the SD card zip. `names.txt` sets the game's name on the Flip's Ports list and its box art. Publishing a release on GitHub, such as `v1`, builds the zip in GitHub Actions and attaches it to the release.

[OpenRCT2](https://github.com/OpenRCT2/OpenRCT2) is GPL-3.0. The PortMaster package is by kloptops. This repo only adds the Flip setup.
