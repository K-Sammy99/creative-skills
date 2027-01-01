---
name: portrait-reveal
description: Turns one real portrait photo into a video where a pencil draws the person on paper and the drawing becomes the real photo, with sparks, their name and music, in three looks (straight to colour, through a wall of their photos, or colour following the pencil). Use for birthdays, tributes, graduations, awards, staff, speaker, artist, player or candidate introductions, "guess who" posts, artist showreels, or whenever someone wants a photo drawn, sketched or brought to life as a video.
---

# Portrait Reveal

Being drawn takes time and attention, so watching it feels like being honoured. The viewer also plays a game: who is it? The moment the eyes appear, they know. The hand matters: it says a person took the time. Then the real photo pays it off. **It is a gift format.** Use it to celebrate one person, not to sell a product.

## 1. Get the photo

- One clear photo of one person: face to the camera, light from one side or a window, 1000 px or more. Plain background is best. Glasses, braids and hats draw beautifully.
- Permission from the person, or a parent for a child. Do not use it on a stranger, or to mock someone.
- The exact name, and one line: "Best Graduating Student, 2027".
- For `gallery`: up to 5 more photos of the same person or their work.
- The hand that draws: three skin tones are included (`"hand_tone": "deep"`, `"brown"`, `"light"`). Match the artist if there is one. Your own photo of a hand holding a pen, cut out, goes in `"hand"`; `"hand_tone": "none"` leaves only the pencil.

The photo is used as it is. Do not reshape the face, lighten skin or add things that were not there.

## 2. Choose the look

| Look | What happens | Best for |
|---|---|---|
| `sketch` | Drawing, flash, the real person | Birthdays, awards, speaker and staff introductions |
| `gallery` | Drawing, a wall of their photos, then the person | Tributes, retirements, anniversaries, artist or player profiles, alumni |
| `cutaway` | The colour photo appears behind the pencil as it draws | Artists, barbers, make-up, fashion, school art clubs: skill is the subject |

Who asks for it: schools (prize-giving, head pupil), churches (ordination, choir), companies (employee of the month, new joiner), unions and parties (introducing an officer or candidate), clubs (player of the match), event teams (speaker a day), families, photographers and artists.

For someone who has died: use `gallery` with `"music": "ambient"`, white or grey `accent`, `"draw": 7`, and no "guess who". Ask the family for the line and the photo. Sparks are fine for a birthday and wrong for a funeral, so choose the calm colour.

## 3. Make it

1. Project file, for example:
   ```json
   { "look": "sketch", "media": ["ama.jpg"], "title": "Ama Darko", "line": "Head girl, 2027", "size": "1080x1920" }
   ```
   More in `examples/`; every field is in `references/project-file.md`.
2. `python scripts/render.py project.json look.jpg --stills 2,4,5.6,7,9` and open it.
3. Look hard at the drawing. **Is it them?** If the face is faint, use a better-lit photo. If the background is scribbled in, set `"background": "keep"` or crop with `"zoom": 1.2`. If the crop is wrong, set `focus`.
4. `python scripts/render.py project.json portrait.mp4`

Drawing time is 5 seconds (`"draw"`). For a real "guess who", use 7 and leave the name off until the photo.

## 4. Check

- A friend would recognise the drawing before the photo appears.
- Name and title are spelled as the person spells them.
- The final photo stays 3 seconds or more, so people can take a screenshot.
- Words do not cover the face.

By hand in CapCut: make a line drawing of the photo with a sketch effect, reveal it with a rough moving mask, put a drawing-hand clip on top, flash to white, then the photo with a slow zoom out and a sparkle overlay.
