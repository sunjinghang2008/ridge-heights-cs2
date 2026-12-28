# 红岭中学 · Hongling Middle School

[中文首页](../README.md) · [Blender scene](../model/scene/红岭中学-v0.15.blend) · [Model guide](../model/README.md) · [CS2 build guide](BUILD.md) · [Issues](https://github.com/sunjinghang2008/hongling-middle-school-cs2/issues)

This unofficial project studies the exterior architecture of Hongling Middle School in a fictional setting. The model uses estimated proportions and spacing. It contains no measured floor plans or school routes.

![Rendered view of the stands and track](images/stands.jpg)

## Architectural model v0.15

Open the [packed scene](../model/scene/红岭中学-v0.15.blend) in Blender 4.5 LTS and press F12. The scene has 24 cameras, four lighting states and a packed crest. Gaps in inscriptions correspond to illegible or cropped characters. Reference photos stay outside the repository. To rebuild from source, set `HONGLING_FONTS` to a directory containing the fonts listed in the [model guide](../model/README.md). On Windows the generator checks the system font directory by default.

```shell
blender -b --factory-startup --python-exit-code 7 -P model/assemble.py -- publish
blender -b --factory-startup --python-exit-code 7 -P model/validate.py
```

The command writes files under `model/build/` and runs offline. It does not publish to any service.

## CS2 local exploration v0.8N

This earlier map lets you walk around the grounds, ride three lifts or switch to free flight. The new Blender exteriors are a separate project stage and have yet to be imported into CS2.

The map disables player damage and keeps firearms empty. Utility items use the game's own visual and audio effects and return to inventory after use. Some effects involve bright flashes and loud sounds. You can explore every area without using them.

## Build from source

On Windows, install CS2 and CS2 Workshop Tools in Steam. Close existing CS2 sessions before launching the new map. Set the path to the folder containing the `game` and `content` directories, then run these commands from the repository root.

```powershell
$CS2 = 'C:\SteamLibrary\steamapps\common\Counter-Strike Global Offensive'
python tools/map_source.py verify
python tools/build.py --cs2-root "$CS2" --play
```

The builder verifies the compressed Hammer source, creates a separate local add-on called `ridge_heights_dev`, compiles the map and opens it. For later builds from this checkout add `--update`. Use `--addon ridge_heights_lab` for a separate copy if a directory already exists. Use `--stage-only` to work in Hammer without baking the map first.

When editing the staged map, save in Hammer and import it back before rebuilding.

```powershell
$Map = Join-Path $CS2 'content\csgo_addons\ridge_heights_dev\maps\ridge_heights_f.vmap'
python tools/map_source.py pack --input "$Map"
python tools/map_source.py verify
python tools/build.py --cs2-root "$CS2" --update
```

Commit the compressed map and checksum together. Coordinate map edits in an issue first. Binary map changes cannot be merged line by line.

## Controls

| Input | Action |
| --- | --- |
| W A S D | Move |
| E | Call a lift or select a floor |
| Shift + R | Toggle free flight with the buy menu closed |
| B | Open the local buy menu |
| 3 / 4 | Select the equipped knife or cycle utilities |
| R | Toggle the medical prop |

## Contribute

Run the following offline tests with Python 3 and Node.js. They use only standard libraries and do not need a Steam account.

```shell
python tests/model_test.py
python tests/source_test.py
node tests/play_test.cjs
node tests/lift_test.cjs
```

Reports and pull requests in Chinese or English are welcome. Include steps to reproduce changes and explain what you tested. Use public sources to verify visible architecture and lettering. Leave unreadable characters blank. Omit private photos, real-world floor plans, personal details and compiled game assets. The school crest belongs to its respective rights holder. The installed game supplies engine resources.
