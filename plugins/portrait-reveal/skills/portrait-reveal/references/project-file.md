# Project file

| Field | Meaning |
|---|---|
| `look` | `sketch`, `gallery`, `cutaway` |
| `media` | The portrait first. `gallery` takes up to 5 more |
| `title`, `line` | Name, and one line under it |
| `draw` | Seconds of drawing, 5.2 by default |
| `zoom` | 1 uses as much of the photo as fits; 1.3 goes closer |
| `background` | `clear` (default) draws only the person; `keep` draws everything |
| `accent` | Colour of the sparks |
| `pencil`, `paper` | Colours |
| `hand_tone` | The drawn hand: `deep` (default), `brown`, `light`, or `none` for a pencil alone |
| `hand` | Your own PNG of a hand with a pen, clear background. `hand_tip`: where the pen tip is, as `[x, y]` from 0 to 1. `hand_width`: size, 0.86 of the picture by default |
| `face` | Lettering: `serif` (default), `heavy`, `bold`, `hand`, `tall`, `wide`, `chunky` |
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
