# Project file

```json
{ "look": "morph", "media": ["headset-blue.png", "headset-sand.png"], "paper": "#ffd21f", "product_colour": "#1f2f4d",
  "shapes": [ {"shape": "noise", "text": "Too much noise?", "colour": "#e4002b"}, {"shape": "line", "text": "Breathe."}, {"shape": "arch", "text": "Put this on."} ],
  "papers": ["#9db8e8", "#ecd9ba"], "slogan": "Hear only what matters", "name": "Studio Headset", "line": "Two colours" }
```

## `morph`
| Field | Meaning |
|---|---|
| `media` | 1 to 3 product pictures. The first is the one the shape becomes |
| `shapes` | In order: a name, or `{"shape", "text", "colour", "sound": false}` |
| `papers` | A background for each product picture |
| `product_colour` | Colour of the last shape; close to the product |
| `seconds_each` | Time per shape, default 1.7 |

## `drink`
| Field | Meaning |
|---|---|
| `name`, `flavour` | On the can, when no label picture is given |
| `media` | None, or one flat label picture |
| `hook`, `problem`, `slogan`, `line` | Under the battery; the question; the answer (the ball becomes its full stop); the action |
| `green`, `accent`, `paper` | Colour of the can and battery; the ball; the background after the splash |

A drink cannot honestly promise energy, health or sleep unless the maker can prove it; "Running low?" with "Drink up" stays a mood.

## `collage`
| Field | Meaning |
|---|---|
| `pieces` | In order: `{"text": "Same old kit?", "paper": "#ffffff", "face": "heavy"}` or `{"photo": 0}` (number in `media`), with `"sticker": false` for no white edge |
| `papers` | Colours the scraps use in turn |
| `table` | Colour of the surface |
| `desk`, `thread` | `false` for a plain table without squared paper, clips, thread and tape; colour of the thread |
| `seconds_each` | Time per piece, default 1.45 |

## All looks
| Field | Meaning |
|---|---|
| `slogan`, `name`, `line` | The end. `line` is the action or address |
| `paper`, `ink`, `accent` | Main colours |
| `size` | `1080x1920` (default), `1920x1080`, `1080x1080`, or any even numbers |
| `sound` | `true` (default), `false`, or an audio file. With a file the made music stops and the effects stay |
| `sound_start` | Second to start that file from |
| `music` | `heroic`, `groove`, `bright`, `ambient`, `tension`, `elegant` or `none` |
| `music_level` | 0 to 1.5 |
| `voice`, `voice_at` | A voice recording laid over the film, and the second it starts. The music drops by itself |
| `font` | A TTF, OTF or WOFF2 file of the brand's own typeface |
| `hold` | Seconds the final picture stays |

**Photos and clips.** `"media"` is a list in the order they are used. Each item is a file name, or an object: `{"src": "clip.mp4", "start": 3.5, "seconds": 4, "focus": [0.5, 0.3]}`. `focus` is the point to keep in the picture, from 0,0 (top left) to 1,1. A PNG with a clear background keeps it.

**Needs.** FFmpeg, Chrome or Chromium, Python with `playwright numpy scipy pillow`, and `opencv-python` for finding faces. In Claude's workspace: `pip install playwright numpy scipy pillow`, and `playwright install chromium` if there is no Chrome.

**Speed.** Without a graphics card, one second of film takes a few seconds to make. Use `--stills` first and film once. If you cannot hear audio, say the sound was measured, not listened to.
