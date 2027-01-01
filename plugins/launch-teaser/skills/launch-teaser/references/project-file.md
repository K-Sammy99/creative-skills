# Project file

A small JSON file. Paths are relative to it.

```json
{ "look": "call", "name": "Study Hall", "title": "Join us", "date": "14 February",
  "place": "The Old Library, Accra", "link": "studyhall.example",
  "media": ["door.jpg", {"src": "crowd.mp4", "start": 2, "seconds": 3}, "face.jpg"] }
```

| Field | Meaning |
|---|---|
| `look` | `typed`, `search`, `glimmer`, `call`, `event`, `three`, `leader`, `run` |
| `media` | 2 to 10 files (`leader` and `run` 1 or more, `search` and `event` 3 or more). The last one sits behind the facts |
| `hook` | First words. Needed by `typed` and `glimmer` |
| `question` | Default "Are you ready?" |
| `title` | Closing words. Always needed, except in `run` with a poster |
| `name`, `by` | What it is, and who is behind it |
| `date`, `place`, `link` | Shown on the closing card. Leave out what is not known |
| `accent` | One bright colour as `#rrggbb` |
| `face` | Lettering: `heavy`, `bold`, `serif`, `tall`, `wide`, `chunky`, `hand` |
| `pace` | Length of the shots: 1 is normal, 1.3 calmer, 0.8 faster |
| `dark`, `sat` | Darkening of the shots (0 to 0.6) and colour strength (0 to 1.3) |
| `calling`, `slide`, `reply` | Words in `call`, for other languages |
| `from`, `beat` | `leader` and `run`: first number, seconds per number |
| `poster` | `run`: `true` when the first file is a finished poster. It is never cropped and becomes the ending |
| `city`, `numbers` | `run`: colour of the buildings, colour of the figures, as `#rrggbb` |
| `ways` | `run`: `false` shows the poster once instead of four ways |
| `lean` | `event`: `false` keeps shots level |
| `size` | `1080x1920` (default), `1920x1080`, `1080x1080`, or any even numbers |
| `sound` | `true` (default), `false`, or an audio file. With a file the made music stops and the effects stay |
| `sound_start` | Second to start that file from |
| `music` | `heroic`, `groove`, `bright`, `ambient`, `tension`, `elegant` or `none` |
| `music_level` | 0 to 1.5 |
| `font` | A TTF, OTF or WOFF2 file of the brand's own typeface |
| `hold` | Seconds the final picture stays |

**Photos and clips.** `"media"` is a list in the order they appear. Each item is a file name, or an object: `{"src": "clip.mp4", "start": 3.5, "seconds": 4, "focus": [0.5, 0.3]}`. `focus` is the point to keep in the picture, from 0,0 (top left) to 1,1. Faces are found and kept by themselves; set `focus` if a crop is wrong. JPG, PNG, WEBP, MP4, MOV and WEBM work.

**Needs.** FFmpeg, Chrome or Chromium, Python with `playwright numpy scipy pillow`, plus `opencv-python` for finding faces. In Claude's workspace: `pip install playwright numpy scipy pillow opencv-python`, and `playwright install chromium` if there is no Chrome.

**Speed.** On a computer with no graphics card, one second of film takes a few seconds to make. Use `--stills` first and film once.
