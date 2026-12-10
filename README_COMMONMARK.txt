# APH-On Manager

*Categories, search, status icons, dependency and management tools for the Add-Ons menu.*

## Dependencies

Requires **LibAPH**.

Compatible with:
- **AddonSelector** (Profile & Keybind Management)
- **PerfectPixel** (Bigger UI)

It works alongside both when they are installed; neither is needed.

## What is this?

Extends the Add-Ons menu:

- Categories you can create, rename and delete for add-ons and libraries. Right-click any row to move it to another category.
- A search box that jumps between matching rows.
- Colored warning icons on every row, and a row tooltip that lists required and optional libraries with their versions.
- An ON/OFF toggle on each category header for that category's add-ons (libraries). Turning a category off also switches off libraries nothing else still needs.
- On PC, the dropdown beside the title opens Filter (the status filters, plus By Author, where you can type a name to narrow the list), Default Categories and, once you've made one, User Categories, with a check beside the one in use. In gamepad mode the Options list has the same Filter, with By Author as a picker of its own.

What the icons mean:

- ✓ Red: the add-on failed to load, or threw a Lua error this session
- ✓ Yellow: the add-on's declared APIVersion is older than the live one (a declared version equal to or newer than the live API counts as current), or its version differs from the one on ESOUI when this add-on's data was last refreshed (older or newer, the tooltip shows "Version Mismatch" with the live version beside it), and on PC clicking it opens the add-on's ESOUI page
- ✓ Orange: a required dependency is missing, disabled or too old, and clicking it switches on the disabled ones. Such a row shows in red and keeps its checkbox or toggle, so you can still switch it on or off, also when its dependency lost a dependency of its own
- ✓ Blue: an optional dependency is installed but switched off, and clicking it switches those on, or off again once they are all on
- ✓ Purple: other add-ons depend on this one, and clicking it switches those on, or off again once they are all on
- ✓ Green: a patch add-on, depending on another add-on that is not a library, and clicking it switches on the patched add-ons that are off

Hover an icon for more details, including which add-on or library it refers to and the versions involved. With a controller, move to an icon and press the right stick to do what a click does.

On PC in gamepad mode the Add-Ons menu has everything console has: the Options entries, category headers, status icons with the D-pad hint, the right-hand tooltip and the save size, library and add-on counts above the title.

## Slash Commands

- `/libcategories`: opens the category manager window.
- `/libcheck`: scans every enabled add-on's declared library dependencies, offers to enable optional libraries an add-on can use but currently has switched off, or to disable any enabled library nothing currently references, then reloads and reports the result in chat.
- `/libraryversioncheck`: lists every installed library's version next to the version recorded in this addon's own table: green for a match, cyan for newer, red for older.
- `/aombugreport`: opens the bug report popup. On PC it also opens by itself when APH-On Manager raises a Lua error, and lists the error, the live API and every enabled add-on and library with its Version, AddOnVersion and API.
- `/aomsavealerts`: toggles the Saved Variable Alerts on PC and reports the new state in chat (console uses the Saved Variable Alerts entry in the settings menu).
- `/aombench`: opens the add-on benchmark, which turns your add-ons off one at a time and measures the frame rate each one costs. `/aombench stop` ends a run early. Only there while APH-Profiler is running.

**Console Testing Notes:** This addon was developed and tested on **PC / Steam Deck** (using Force Console Flow for console testing).

## License

Copyright © 2026 @APHONlC. All rights reserved. See LICENSE.md

This add-on is not created by, affiliated with, or sponsored by ZeniMax Media Inc. or its affiliates. The Elder Scrolls® and related logos are registered trademarks or trademarks of ZeniMax Media Inc. in the United States and/or other countries. All rights reserved.

For permissions or inquiries, contact @APHONlC on ESOUI.

## Credits

I would like to thank the following, for providing resources and their awesome projects:

- ESOUI Wiki
- MMOUI (Minion) (versions and IDs for the PC tables)
- Bethesda.net (versions and IDs for the console tables)
- @sirinsidiator
- @Flat-Badger-1971
- @sirinsidiator & @Seerah (LibAddonMenu-2.0)
- @Harven & @votan (LibHarvensAddonSettings)
- @votan (Votan's Addon List) (learned how each row's name label and row itself hooks.)
- @SinusPi, @merlight, @Rhyono, @Dolgubon (Zgoo High Isle)
- @Baertram (Mer Torchbug - Fixed and Improved "Variable inspector/Scripts/Events/and more")

Inspired the idea of APH-On Manager:
- Addon Selector (Save & Load AddOn profiles/packs) (@Circonian, @Baertram)
- AddonCategory (@Floliroy)

Testers & Suggestions:
- @Drakius192
- @phlupp89

Check out my other addons/projects:
- Auto Lua Memory Cleaner
- Permanent Memento
- Tamriel Trade Center, HarvestMap, ESO-Hub, ESOUI Auto-Updater (Linux, macOS, SteamDeck, & Windows)
- APH Search
- APH-On Manager
- APH Profiler
- APH FPS Graph
- APH CodeRunner
- Character Bound Item Hider
- One APH a Time
- ALC Benchmark
- LibAPH

## Bug Reports

If you encounter any issues, please submit a report on ESOUI

For feature requests, please submit them on ESOUI
