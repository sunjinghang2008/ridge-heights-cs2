# Ridge Heights

[中文首页](../README.md) · [Build guide in Chinese](BUILD.md) · [Issues](https://github.com/sunjinghang2008/ridge-heights-cs2/issues)

Ridge Heights is a fictional campus for local, single-player exploration in CS2. Walk around the athletics grounds, ride three passenger lifts or switch to free flight to review the architecture, vegetation and lighting.

![Art preview of the fictional campus](../content/csgo_addons/ridge_heights_n/panorama/images/map_icons/screenshots/1080p/ridge_heights_f.png)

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
python tests/source_test.py
node tests/play_test.cjs
node tests/lift_test.cjs
```

Reports and pull requests in Chinese or English are welcome. Include steps to reproduce changes and explain what you tested. Keep references fictional and omit private photos, real-world floor plans, personal details and compiled game assets. The repository contains original project inputs. The installed game supplies engine resources.
