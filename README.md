# Cave SH-3 (CV1000) games on the Taito Egret II mini

By **Kris38Isere** (testing and measurements on the console) with **Claude**,
Anthropic's AI (code). [Version française](README_FR.md)

Deathsmiles, Espgaluda II, Ibara and the other Cave games of this family were
too heavy for the Egret II mini. This modified emulator core makes them
playable with the acm-cfw Batocera v36 build.

| Deathsmiles, on one Egret II mini | Before | Now |
|---|---|---|
| first level and its boss, average | 13-15 fps | **about 60 fps** |
| lava level (the heaviest tried), average | not measured | **54 fps** |
| lava level, screen full of bullets and enemies (2 s average) | not measured | 46 fps |
| title screen | not measured | **60 fps** |

Full speed is 60. When the screen is full of bullets, enemies and
explosions, the game slows down and the sound may crackle: the console has no power left there. This version was played from start
to credits without a crash.

**Other games.** These 12 were also tried on the console, and all of them run
well: Akai Katana, DoDonPachi Dai-Fukkatsu 1.5, Deathsmiles MegaBlack Label,
Espgaluda II, Ibara, Ibara Kuro Black Label, Muchi Muchi Pork!, Mushihime-Sama,
Mushihime-Sama Futari 1.5, Futari Black Label, Puzzle! Mushihime-Tama and Pink
Sweets. There are slight slowdowns when the screen fills up with bullets, enemies
and explosions, mostly on bosses. This is how they felt in play, not a
measurement: your numbers are welcome.

> **No ROMs are included. Please do not ask for them or post links.**

## What you need

- an Egret II mini already running Batocera (acm-cfw build) from an SD card
- a PC with an SD card reader
- your own game ROMs
- about 10 minutes

## Step by step

**1. Back up your SD card.** At least copy the `system` folder of the SHARE
drive to your PC.

**2. Open the card on the PC.** Turn the console off, move the card to the PC.
Windows shows two drives: BATOCERA and SHARE. Everything happens on SHARE. If
Windows offers to format a drive, say no.

**3. Copy the core.** Unzip the download. Copy the `system` folder found in
`sdcard` to the root of SHARE and accept the merge. You now have
`system/coeur-mame/` with 3 files.

**4. Turn it on.** Look for `custom.sh` in the `system` folder of SHARE.

- *There is none:* copy `custom_example.sh` there and rename it `custom.sh`.
- *There is one:* do not replace it, it may be used by something else. Open it
  with Notepad and add this line just below the first one (`#!/bin/bash`):

      bash /userdata/system/coeur-mame/activer.sh "$1"

  Save. Notepad must still show "Unix (LF)" at the bottom right, and the file
  must not become `custom.sh.txt`.

**5. Copy your games** to `roms/mame` on SHARE. Keep them zipped.

**6. Play.** Put the card back, start the console and wait a minute. Update the
game list. In the advanced options of each game, choose
**libretro: mame078plus**, then launch it.

## Names of the games

| Game | File |
|---|---|
| Deathsmiles | `deathsml.zip` |
| Deathsmiles MegaBlack Label | `dsmbl.zip` |
| Mushihime-Sama | `mushisam.zip` |
| Mushihime-Sama Futari 1.5 | `futari15.zip` |
| Mushihime-Sama Futari Black Label | `futaribl.zip` |
| Puzzle! Mushihime-Tama | `mushitam.zip` |
| Espgaluda II | `espgal2.zip` / `espgal2a.zip` / `espgal2b.zip` |
| Ibara | `ibara.zip` / `ibarao.zip` |
| Ibara Kuro Black Label | `ibarablk.zip` |
| Pink Sweets | `pinkswts.zip` |
| Muchi Muchi Pork! | `mmpork.zip` |
| DoDonPachi Dai-Fukkatsu 1.5 | `ddpdfk.zip` |
| DoDonPachi Dai-Fukkatsu Black Label | `dfkbl.zip` |
| Akai Katana | `akatana.zip` |
| DoDonPachi SaiDaiOuJou | `ddpsdoj.zip` |

Several names: they are different versions of the same game. The core refuses a
version that does not match its name. See the next section to find yours.

## If it does not work

Open `resultat_coeur.txt` at the root of SHARE. It is written at each start.

| It says | Meaning |
|---|---|
| the file is missing | `custom.sh` did not run: check step 4 |
| `OK : le nouveau coeur est actif` | the core is on |
| `ECHEC` | the core could not be loaded; the original one is still used |
| `deathsml : OK` | right version of the game |
| `ibara : A RENOMMER / RENAME TO ibarao.zip` | rename the zip (not the files inside) |
| `PROBLEME / WRONG SET` | this version of the game is not known |

- *Black screen, then back to the menu:* nearly always a wrong name or version.
- *Very slow:* the game is probably using another core: check step 6.
- *An old save state does not load:* states of the previous core are not
  compatible. Start the game normally.

To see the speed: RetroArch menu (Hotkey + bottom button) > Settings >
On-Screen Display > On-Screen Notifications > Notification Visibility >
Display Framerate.

## Remove it

Delete the added line from `custom.sh` and restart. Nothing was changed in the
system partition.

## How it works, in plain words

The arcade board has its own processor and its own graphics chip. The console
has to imitate both, with a small 4-core processor.

1. **A simpler memory.** The core imitated the arcade processor's memory in
   great detail, which took most of the time. This version uses a rough
   estimate instead. That is the price: slowdown may differ from the real
   arcade machine.
2. **Four cores instead of one.** The screen is cut into strips, drawn by the
   3 cores that were idle while the first one runs the game.
3. **No useless waiting.** The game asked thousands of times per frame whether
   the drawing was finished. That wait is now skipped.
4. **Smaller translated code.** The game's code is translated for the
   console's processor. Once compact, it fits its small cache memories.
5. **Lighter sound.** The music is decoded four numbers at a time, with a
   difference too small to be heard.

At each start the script checks that the core loads, puts it over the original
one until the next restart, and asks the processor to stay at its normal
maximum speed (no overclock).

# For developers

## Changes

Options of `source/cave-sh3-turbo.patch`, all off unless defined at build time:

- `SH3_TURBO`: a flat cost per data access instead of the SH7709S cache and
  bus model; inline work RAM accesses, register mapping, block linking and
  compact code in the SH-3 recompiler.
- `CV1K_THREADED`: the blitter draws in horizontal bands on 3 worker threads.
- `CV1K_SKIP_POLL`: skips the busy loop on the blitter status.
- `MPEG_AUDIO_FLOAT`: single precision, vectorized AMM/MPEG audio decoder
  (at most 1 LSB from the double precision one in our test; needs clang or
  GCC 12+; changes the save state format).
- `CV1K_PROFILE`: timing log for tuning (not in this binary).

**Trade-off: it is not cycle accurate.** The original slowdown may differ from
the arcade board. For accuracy, use current MAME or the unpatched core.

Checks: random SH-3 programs give the same results with the interpreter and
the recompiler; random blit lists give the same pixels with and without
threads. A stress test with programs that rewrite their own code shows rare
differences, with the unpatched recompiler too.

## Build

Source: https://github.com/libretro/mame2003-plus-libretro, commit
`a2552c12945dcf45c6a85c0f322441bd3d895df3`, plus `source/cave-sh3-turbo.patch`:

    git clone https://github.com/libretro/mame2003-plus-libretro.git
    cd mame2003-plus-libretro
    git checkout a2552c12945dcf45c6a85c0f322441bd3d895df3
    git apply ../source/cave-sh3-turbo.patch
    make platform=classic_armv7_a7 CC=arm-linux-gnueabihf-gcc CXX=arm-linux-gnueabihf-g++ \
         PLATCFLAGS="-DSH3_TURBO -DCV1K_THREADED -DCV1K_SKIP_POLL -DMPEG_AUDIO_FLOAT"

The binary here was built with clang 18 and an old glibc sysroot; the GCC
command above has not been tried. Rename the result to
`mame078plus_libretro.so`.

## Credits and licence

- The MAME team and the CV1000 driver authors (David Haywood, Luca Elia,
  MetalliC, buffi and others)
- zanac, for the CV1000 games and SH-3 recompiler in MAME 2003-Plus, and the
  MAME 2003-Plus / libretro team
- acm-cfw, for Batocera on the Egret II mini
- Kris38Isere, tests and measurements; Claude (Anthropic), code of this patch

Non-commercial MAME licence, see [LICENSE.md](LICENSE.md): not for sale, alone
or on a card, and not to be bundled with ROMs. No warranty.
