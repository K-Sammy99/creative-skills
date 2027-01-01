# Project file

A small JSON file. Paths are relative to it.

```json
{ "look": "unveil", "logo": "badge.svg", "name": "Adom Hill School",
  "line": "A new badge for our fiftieth year", "brand": "#8f1024", "size": "1080x1920" }
```

| Field | Meaning |
|---|---|
| `look` | `unveil`, `glint`, `beam`, `device`, `neon`, `craft`, `gear`, `world` |
| `logo` | SVG, or PNG/JPG. Flat backgrounds are removed |
| `name`, `line` | Name under the logo, and one short line or address. Both optional |
| `brand`, `accent` | Colours as `#rrggbb`. Measured from the logo when left out |
| `plate` | Colour behind the logo in the disc or tile |
| `ink` | Colour of the name on light backgrounds |
| `face` | Lettering: `heavy`, `bold`, `serif`, `tall`, `wide`, `chunky`, `hand` |
| `cloth`, `backdrop`, `rim` | `unveil` and `gear` only (`backdrop` also for `craft`) |
| `colour` | `craft`: `true` keeps the photos in full colour |
| `exit` | `true` ends by breaking the picture into dust, or into smoke in `neon` |
| `encore` | `gear`: `false` leaves out the wall of copies |
| `wordmark` | The brand's own name artwork as a PNG, used in place of typed letters (`unveil`, `world`) |
| `date` | A small date label under the name (`unveil`) |
| `order`, `logo_size`, `seconds_each` | `world` only; see `looks.md` |
| `size` | `1080x1920` (default), `1920x1080`, `1080x1080`, or any even numbers |
| `sound` | `true` (default), `false`, or an audio file. With a file the made music stops and the effects stay |
| `voice`, `voice_at` | A voice recording over the film, and the second it starts |
| `sound_start` | Second to start that file from |
| `music` | `heroic`, `groove`, `bright`, `ambient`, `tension`, `elegant` or `none` |
| `music_level` | 0 to 1.5 |
| `font` | A TTF, OTF or WOFF2 file of the brand's own typeface |
| `hold` | Seconds the final picture stays |

**Photos and clips.** `"media"` is a list in the order they appear. Each item is a file name, or an object: `{"src": "clip.mp4", "start": 3.5, "seconds": 4, "focus": [0.5, 0.3]}`. `focus` is the point to keep in the picture, from 0,0 (top left) to 1,1. Faces are found and kept by themselves; set `focus` if a crop is wrong. JPG, PNG, WEBP, MP4, MOV and WEBM work.

**Needs.** FFmpeg, Chrome or Chromium, Python with `playwright numpy scipy pillow`, plus `opencv-python` for finding faces. In Claude's workspace: `pip install playwright numpy scipy pillow opencv-python`, and `playwright install chromium` if there is no Chrome.

**Speed.** On a computer with no graphics card, one second of film takes a few seconds to make. Use `--stills` first and film once.
