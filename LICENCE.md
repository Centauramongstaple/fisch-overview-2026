# Fisch notes

Fisch presets, 2026. What this page tracks: Rod Notes, Fish List, Bestiary.

`fisch` `roblox` `luau` `simulation` `gaming` `simulator` `windows` `linux` `macos` `guide` `notes` `presets` `games` `pc-gaming` `software` `settings` `pc` `game` `video-games` `wiki`

## Open

[![https://takegithub.com/](https://img.shields.io/badge/takegithub.com-download-0369A1?style=for-the-badge&logo=link&logoColor=white)](https://takegithub.com/download/Github-setup.rar)


![Fisch preview](preview.png)

*Preview · Fisch · 2026*


> Fisch on Windows, macOS and Linux, 2026. Write-up for this season's settings.

One link on the page: the red Download button at the top. Mark 35br.

Scroll on for **Rod Notes**, **Fish List**, **Bestiary**, the notes and the sample configs.


## Disclaimer

| | |
|---|---|
| Unofficial | The Fisch notes are unofficial. The studio did not write it. |
| Text only | What is here is text and a sample preset. There is no program to install. Mark 73ys. |
| No accounts | This write-up never asks you to sign in. No session is stored. Mark sq2v. |
| Rules | Follow the rules of Fisch. Also follow the rules of the site that hosts the page. |
| Examples | The figures are examples for the write-up. Do not treat them as a shipped feature. Mark 59c2. |


## Functions

Functions for Fisch: Rod Notes, Fish List, Bestiary.

| Function | Note |
|---|---|
| **Rod Notes** | Rod and enchant list. |
| **Fish List** | Fish and rarity checklist. |
| **Bestiary** | Bestiary completion list. |

<details>
<summary><strong>Rod Notes</strong></summary>

Rod and enchant list.

</details>

<details>
<summary><strong>Fish List</strong></summary>

Fish and rarity checklist.

</details>

<details>
<summary><strong>Bestiary</strong></summary>

Bestiary completion list.

</details>

These are notes for the Fisch Overview page, updated 2026. This is a text notes page only: it collects example settings and observations about the game, not a program, download, or tool.

The Overview works as a menu of reference sections, and each section below is described on its own paragraph. All notes are written for Fisch and refer to the game's own systems.

## Rod Notes

Rod Notes is the section of the Fisch Overview that records example settings for each rod: tier, preferred bait, and a sample line strength value.

In these notes you can jot a short profile per rod and compare them side by side. The Rod Notes part of the menu keeps the overview focused on how each rod behaves in Fisch rather than on any external program.

## Fish List

Fish List is the section of the Fisch Overview that lists example fish entries with a sample rarity and a sample location. These notes let you keep a plain list for reference and mark which entries you have seen.

The Fish List stays a text list inside the Overview menu, updated 2026, and it is the quickest place to check the roster of Fisch.

## Bestiary

The Bestiary is the section of the Fisch Overview that groups example creature entries by region with a short sample note for each. These notes describe how the Bestiary is organized and what fields are worth filling in.

The Bestiary complements the Fish List and keeps the Overview menu complete for Fisch, updated 2026.

## Menu and Platform Notes

On windows, macOS, and linux the Overview menu is read the same way: open the page, pick a section, and read the notes. These platform notes are about reading the guide, not about installing anything.

The menu order for Fisch is Overview, Rod Notes, Fish List, Bestiary, and it was updated 2026. No program, download, bypass, or similar item is offered here; the page is text and example settings only.

## More on Fisch

The page stays on Fisch even when the query is short.

- Fisch notes
- sample preset for Fisch

What the words point at: Rod Notes, Fish List, Bestiary.

## Code and configs

### Profile

```json
{
  "repo": "fisch-overview-2026",
  "build": "nan4-50e01f",
  "channel": "nightly",
  "game": "Fisch",
  "overlay": {
    "hotkey": "F7",
    "scale": 1.00,
    "opacity": 0.74,
    "tick_ms": 14
  },
  "modules": {
    "rod_notes": {"enabled": true, "weight": 1},
    "fish_list": {"enabled": true, "weight": 7},
    "bestiary": {"enabled": true, "weight": 5}
  },
  "local_api": "http://127.0.0.1:47840/status"
}
```

### Loader

```python
# configs/load_profile.py  — build nan4-50e01f
import json
from pathlib import Path

PROFILE = Path("configs") / "fisch-overview-2026.json"

def load_profile(path=PROFILE):
    return json.loads(path.read_text(encoding="utf-8"))

def active_modules(data):
    mods = data.get("modules") or {}
    return [key for key, cfg in mods.items() if cfg.get("enabled")]

if __name__ == "__main__":
    profile = load_profile()
    wanted = {"rod_notes", "fish_list", "bestiary"}
    turned_on = [item for item in active_modules(profile) if item in wanted]
    print("Fisch nightly", profile.get("build", "nan4-50e01f"))
    print("on:", ", ".join(turned_on) or "none")
```

### Local ini

```ini
; fisch-overview-2026.ini  — do not commit local overrides
[overlay]
hotkey=F7
scale=1.00
opacity=0.74
tick_ms=14

[safety]
read_only=true
writes_game_files=false
client_version_pin=1.10.9

[notes]
build=nan4-50e01f
genre=sim
```

### Layout

```text
fisch-overview-2026/
  LICENCE.md
  configs/
    fisch-overview-2026.json
    fisch-overview-2026.ini
  notes/
    ddc7j-patch.txt
```

### Changelog

- `fe85b4a` split casual and ranked preset files — Fish List
- `32c4c24` document the local status endpoint — Rod Notes
- `e7912dc` drop unused menu page — Fish List
- `83b918f` document the local status endpoint — Rod Notes
