# Raid Dynasty

A fantasy guild and raid manager for phones. Recruit heroes, build a balanced party, and lead them through the gates in real time. Anyone who dies stays dead, and whatever killed them may come back with a name.

## Play

Open `index.html` through any web server:

```
python3 -m http.server
```

Then go to `http://localhost:8000`. To host it free, turn on GitHub Pages: **Settings > Pages > Deploy from a branch > main**.

Saves stay in the browser. Use **Guild > Settings > Backup code** to move a guild to another device.

## What's here

| Path | What it is |
|---|---|
| `index.html` | The built game page |
| `engine.js` | Rules, fights, seasons and saves |
| `story.js` | Story chapters |
| `src/` | Interface source. Run `./build.sh` after changing it |
| `img/` | Art used by the game |
| `art/` | Blender (`bpy`) scripts that drew the art |

The art scripts were written for one machine, so they contain fixed paths such as `/home/claude/art`. Change those before running them.
