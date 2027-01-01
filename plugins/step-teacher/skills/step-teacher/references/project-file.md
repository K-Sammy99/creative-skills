# Project file

```json
{ "look": "split", "media": ["talk.mp4"], "words": "words.json", "accent": "#4da3ff", "hook": "Wash hands in 3 steps",
  "keys": ["soap", "twenty"],
  "steps": [ {"chip": "Wet", "title": "Clean running water", "card": {"type": "list", "items": ["Wet both hands", {"text": "Add soap", "at": "soap"}]}},
             {"chip": "Rub", "title": "Twenty seconds", "card": {"type": "compare", "no": {"title": "Quick rinse", "lines": ["Palms only"]}, "yes": {"title": "Every part", "lines": ["Backs", "Between fingers", "Thumbs"]}}} ],
  "end": {"title": "Teach one more person", "line": "Share this"} }
```

In the script for `voice.py`, a `---` after the opening line starts step 1.

## `split`
| Field | Meaning |
|---|---|
| `media` | One clip or photo of the speaker. For a clip used without its sound: `"loop": [0.1, 6]` plays that part forward and back, `"speed": 0.8`, `"zoom": 1.1` |
| `words` | The file from `voice.py`, or a list `[[0.2, "Hello"], …]` |
| `voice` | The made voice, `voice.wav`. Leave out to keep the clip's own sound |
| `steps` | In order. `title`, `sub`, `chip` (short name for the progress line), `card`, `time` (start second, when there is no `words` file with steps) |
| `keys` | Words to colour in the captions |
| `split` | How much height the board gets, 0.45 to 0.65 |
| `hook`, `end` | First words; last card with `title` and `line` |
| `accent`, `good`, `bad`, `paper`, `caption` | Colours. `paper` is the board |

**Cards.** `tables`: `items` of `{"title", "tone": "bad" / "good" / "info", "head": [], "rows": [[]], "hot": [[row, column]], "at"}`; row -1 colours the whole column. `list`: `items` of text or `{"text", "at", "mark"}`. `compare`: `no` and `yes`, each `{"title", "lines": [], "at"}`. `tree`: `items` of `{"text", "level": 0, "file": true, "at"}`. `prompt`: `{"text", "seconds"}`.

## `levels`
| Field | Meaning |
|---|---|
| `media` | 2 to 12 pictures of the same thing from rough to finished, same angle. With one picture, rough versions are made from it |
| `levels` | A short name for each |
| `hook`, `pause`, `before`, `title`, `line` | Opening question; words at the second-last level (default "Most people stop here", `false` for none); words on the look back; final title and line |
| `unit`, `seconds_each` | "Level", "Step", "Week"; time per picture |

## `drive`
| Field | Meaning |
|---|---|
| `levels` | Ten steps, each `["Name", "short line"]`. Leave out to keep the film-making steps |
| `hook`, `start`, `quote`, `quote_note`, `promise` | The opening: over the finished film; over the blocks; a lazy request that gets struck out; what is wrong with it; the promise |
| `stop`, `same1`, `same2`, `later`, `title`, `line` | "Most people stop here"; the look back; the end and the action |
| `accent` | Colour of the car |
| `signs` | Six short words for the shop signs |
| `seconds_each`, `quality` | Time per early step (1.55); sharpness of the 3D, 0.5 to 1 (0.75) |

No media needed. About 31 seconds of film. With a voice use `"seconds_each": 2.3` (about 37 seconds) and `"music_level": 0.8`; `examples/drive-voice.txt` is a script whose lines are timed to it. Without a graphics card it takes about ten minutes to make.

## All looks
| Field | Meaning |
|---|---|
| `size` | `1080x1920` (default), `1920x1080`, `1080x1080`, or any even numbers |
| `sound` | `true` (default), `false`, or an audio file. With a file the made music stops and the effects stay |
| `sound_start` | Second to start that file from |
| `music` | `heroic`, `groove`, `bright`, `ambient`, `tension`, `elegant` or `none` |
| `music_level` | 0 to 1.5 |
| `voice`, `voice_at` | A voice recording laid over the film, and the second it starts. The music drops by itself |
| `font` | A TTF, OTF or WOFF2 file of the brand's own typeface |
| `hold` | Seconds the final picture stays |

**Photos and clips.** `"media"` is a list in the order they are used. Each item is a file name, or an object: `{"src": "clip.mp4", "start": 3.5, "seconds": 4, "focus": [0.5, 0.3]}`. `focus` is the point to keep in the picture, from 0,0 (top left) to 1,1. A PNG with a clear background keeps it.

**Needs.** FFmpeg, Chrome or Chromium, Python with `playwright numpy scipy pillow`, `opencv-python` for finding faces, and `sherpa-onnx` for the free voice. In Claude's workspace: `pip install playwright numpy scipy pillow`, and `playwright install chromium` if there is no Chrome.

**Speed.** Without a graphics card, one second of film takes a few seconds to make. Use `--stills` first and film once. If you cannot hear audio, say the sound was measured, not listened to.
