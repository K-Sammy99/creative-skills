---
name: launch-teaser
description: Makes short "something is coming" and event promo videos with sound from the person's own photos and clips, in eight looks (typed message, search bar, passing light, incoming phone call, action event, 3-2-1, film countdown, and a runner made of light who smashes a 10 to 0 countdown until a ring of fire opens the poster). Always ends with what, when and where. Use for a teaser, coming soon, stay tuned, countdown, save the date, event trailer, opening soon, product or app launch, new arrival, programme, concert, conference, crusade, match day, open day, or music or film release video, for any business, school, church, club, brand or person. Also use to turn a finished poster or flyer, or a folder of photos, into a hype video.
---

# Launch Teaser

A teaser opens a gap ("what is it?") and does not fill it. The eight looks are eight ways to open the gap. All of them then show real pictures and close with the facts. **Curiosity gets the first two seconds; the real photos earn trust; the date gets people to come.** Leave out any one and it fails.

## 1. Get the material

These looks are frames. They need the person's own pictures to fill them.

| Need | Notes |
|---|---|
| 3 to 8 photos or short clips | Last year's event, the place, the product, the team, real customers. Upright, 1080 px wide or more. Clips beat photos, faces beat buildings |
| What it is called | Exact spelling |
| Date, place, link or number | If the date is not fixed, use "Coming soon" without one. Never invent a date |
| What they may say yet | Secret name? Then the hook must not leak it |
| Logo and colour | Optional; the colour goes in `accent` |

Check that people shown have agreed, with a parent's permission for children. Ask once for what is missing. If they have no pictures at all, offer a list of five shots to take on a phone (in `references/looks.md`), or footage from a video tool they already use; label AI-made people as AI-made.

## 2. Choose the look

| Look | Opens with | It makes people feel | Best for |
|---|---|---|---|
| `typed` | A line types itself, then breaks apart | "What is it?" | Announcements, music, films, brand news |
| `search` | A search bar types your name and gets clicked | "I should look this up" | New shops, websites, services, local business |
| `glimmer` | Light passes over a few words on black | Expectation, class | Hotels, fashion, property, premium products |
| `call` | Your event phones the viewer; slide to answer | "This is for me" | Youth, church and school events, reunions, tickets |
| `event` | Big words, then long thrown shots | Adrenaline | Cars, sport, concerts, festivals, dance |
| `three` | A question, then 3, 2, 1 | "Now" | Launch day, ticket release, premieres |
| `leader` | An old film countdown | Showtime | Screenings, theatre, shows, streams, class films |
| `run` | A runner made of light breaks the numbers from 10 to 0; a ring of fire opens the picture | "We have been working towards this" | Outreaches, movements, charities, youth groups, conferences, sports days, a finished poster that needs a film |

More matches, and the campaign order, are in `references/who-needs-what.md`.

**Poster or flyer already made?** Use `run` with `"poster": true` and give the poster as the only file. It stays whole, is shown four ways (in the ring of fire, rising out of a phone, in strips, as a stack of prints), and then holds still long enough to read. Everything on it must be right first: name, date, place, number. Ask the person to check it.

## 3. Write the words

- Hook: 3 to 6 words, a hint and not a claim. "Something big is coming" is the default; a specific hint is better: "The old library is waking up".
- Question: the viewer answers yes without thinking. "Are you ready?" or "Hungry yet?"
- Title: what to do or expect: "Coming soon", "Doors open", "Book your place".
- Check the spelling twice. A misspelt "coming soon" is the most seen mistake in this kind of video.
- Date the way local people write it, with the month as a word: "14 February", because 02/03 means two different days.

## 4. Make it

1. Write the project file: `examples/` has one per look, every field is in `references/project-file.md`.
2. `python scripts/render.py project.json --check`
3. `python scripts/render.py project.json look.jpg --stills 1,3,6,9,12` and open the picture.
4. `python scripts/render.py project.json teaser.mp4`

Order the media like a story: a mystery first (detail, dark, from behind), the place, the people, and the best face **last**, because the last one stays behind the facts. Words are kept clear of faces when a face is found.

## 5. Check

- With the sound off, does a stranger know what, when and where?
- Is anything important under the buttons at the bottom or right edge of Reels and TikTok?
- Date, place, price and spelling match what the person sent.
- No more than three full-screen flashes in one second. The looks obey this; do not raise `pace` below 0.75.
- 10 to 18 seconds. Over 20, take pictures out. `run` from 10 with a poster takes about 25; start `"from": 5` for a shorter one.

Hand over the film, a one-line reason for the look, and a caption that repeats the date and link in text.
