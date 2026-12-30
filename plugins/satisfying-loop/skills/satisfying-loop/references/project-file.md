# Project file

```json
{ "look": "slide", "brand": "#e0a63a", "blocks": "#6b4630", "material": "wood", "text": "Wait for the gap", "seconds": 9 }
```

| Field | Meaning |
|---|---|
| `look` | `slide` or `tiles` |
| `brand` | The cube (`slide`), or the background behind clear pictures (`tiles`) |
| `brand2` | `tiles`: background of the second picture |
| `blocks`, `material` | `slide`: colour, and `wood`, `metal`, `stone` or `soft` |
| `backdrop` | Colour of the space behind |
| `media` | `tiles`: one or two pictures. With one, the other side is plain `brand` |
| `text`, `line` | Words at the top. Leave out for screens |
| `seconds` | Length. `slide` rounds it to a multiple of 3 so the loop closes |
| `size` | `1080x1920` (default), `1920x1080`, `1080x1080`, or any even numbers |
| `sound` | `true` (default), `false`, or an audio file. With a file the made music stops and the effects stay |
| `sound_start` | Second to start that file from |
| `music` | `heroic`, `groove`, `bright`, `ambient`, `tension`, `elegant` or `none` |
| `music_level` | 0 to 1.5 |
| `voice`, `voice_at` | A voice recording laid over the film, and the second it starts. The music drops by itself |
| `font` | A TTF, OTF or WOFF2 file of the brand's own typeface |
| `hold` | Seconds the final picture stays |

**Photos and clips.** `"media"` is a list in the order they are used. Each item is a file name, or an object: `{"src": "clip.mp4", "start": 3.5, "seconds": 4, "focus": [0.5, 0.3]}`. `focus` is the point to keep in the picture, from 0,0 (top left) to 1,1. A PNG with a clear background keeps it.

**Needs.** FFmpeg, Chrome or Chromium, Python with `playwright numpy scipy pillow`. In Claude's workspace: `pip install playwright numpy scipy pillow`, and `playwright install chromium` if there is no Chrome.

**Speed.** Without a graphics card, one second of film takes a few seconds to make. Use `--stills` first and film once. If you cannot hear audio, say the sound was measured, not listened to.
