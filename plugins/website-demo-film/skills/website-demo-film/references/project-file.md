# Project file

```json
{ "look": "tour", "name": "Riverside Library", "hook": "Borrow without the queue", "brand": "#0f7b72",
  "tagline": "Search, reserve, collect.", "url": "riverside.example", "question": "What will you read next?",
  "media": [ {"src": "shots/laptop.png", "labels": ["Search", "Reserve", "Collect"]},
             {"src": "shots/tablet.png"}, {"src": "shots/phone.png", "labels": ["In your pocket"], "header": 128} ] }
```

| Field | Meaning |
|---|---|
| `look` | `tour`, `scene` or `app` |
| `name`, `tagline`, `url`, `question` | The end card. Only `name` is required |
| `hook` | Opening words |
| `logo` | SVG or PNG for the end card |
| `brand`, `accent`, `paper` | Colours as `#rrggbb`. `paper` is the background; it follows `brand` when left out |
| `mode` | `light` for a pale background |
| `everywhere` | `tour`: words over all the devices together. Default "One site. Every screen." |
| `setting` | `scene`: `study` (lamp light, books), `cafe` (dark wood, coffee beans), `workshop` or `office` |
| `brief`, `reply` | `scene`: the client's request at the top, your answer at the bottom |
| `notes` | `scene`: up to three short lines written on the pad |
| `table`, `light` | `scene`: colours of the table and the lamp |
| `seconds` | `scene`: time on the table before the end card |
| `numbers` | `app`: up to four, for example `{"to": 15, "before": "Up to ", "after": "", "label": "people in a team"}` |
| `size` | `1080x1920` (default), `1920x1080`, `1080x1080`, or any even numbers |
| `sound` | `true` (default), `false`, or an audio file. With a file the made music stops and the effects stay |
| `sound_start` | Second to start that file from |
| `music` | `heroic`, `groove`, `bright`, `ambient`, `tension`, `elegant` or `none` |
| `music_level` | 0 to 1.5 |
| `voice`, `voice_at` | A voice recording laid over the film, and the second it starts. The music drops by itself |
| `font` | A TTF, OTF or WOFF2 file of the brand's own typeface |
| `hold` | Seconds the final picture stays |

**Each picture in `media`** can also have: `device` (`laptop`, `tablet`, `phone`; guessed from the width), `labels`, `caption` (default "On a phone" and so on), `seconds`, `scroll` (how far down to go, 0 to 1), `header` (height in picture pixels of a menu that stays at the top; see `header.json`).

**Photos and clips.** `"media"` is a list in the order they are used. Each item is a file name, or an object: `{"src": "clip.mp4", "start": 3.5, "seconds": 4, "focus": [0.5, 0.3]}`. `focus` is the point to keep in the picture, from 0,0 (top left) to 1,1. A PNG with a clear background keeps it.

**Needs.** FFmpeg, Chrome or Chromium, Python with `playwright numpy scipy pillow`. In Claude's workspace: `pip install playwright numpy scipy pillow`, and `playwright install chromium` if there is no Chrome.

**Speed.** Without a graphics card, one second of film takes a few seconds to make. Use `--stills` first and film once. If you cannot hear audio, say the sound was measured, not listened to.
