# Project file

| Field | Meaning |
|---|---|
| `look` | `later`, `spoken` |
| `media` | `later`: before, after. With `"layout": "duo"`: before left, before right, after left, after right. `spoken`: talking clip, then reaction (optional) |
| `card` | `later`: words on the time card. `card_seconds`, 1.6 by default |
| `caption_before`, `caption_after` | Captions. Optional |
| `before_seconds`, `after_seconds` | Cut the clips shorter |
| `words` | `spoken`: list of `{"text", "at", "to"}` in seconds from the start of the clip |
| `cut` | `spoken`: second at which it cuts to the reaction |
| `reaction` | A word or sign over the reaction, such as "…" |
| `words_y` | Height of the words, 0 (top) to 1 |
| `end` | `{"name", "line", "link"}` for a closing card. Leave out for none |
| `brand`, `accent` | Card colour and highlight colour |
| `face` | Lettering: `heavy`, `bold`, `hand`, `tall`, `serif`, `wide`, `chunky` |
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
