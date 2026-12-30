---
name: satisfying-loop
description: Makes smooth, endless 3D loop videos with soft sound that hold people's eyes, in two looks - a shining cube that slides across wooden, stone, metal or soft blocks as each missing block drops in just in time, and a wall of tiles that turns over in a wave to swap one picture for another. The end meets the start, so it can play for hours. Use for a satisfying or oddly satisfying video, seamless loop, screen or stage background, waiting-room, shop-window or event screen, video hook, livestream holding screen, music or quote background, or a calm brand clip for builders, carpenters, tilers, furniture and interior firms.
---

# Satisfying Loop

The pleasure comes from a small worry and its answer: *will the block get there in time?* It always does. Repeat that every half second and people keep watching. **Order, rhythm, no surprise.**

## 1. Choose the look

| Look | Idea behind it | Best for |
|---|---|---|
| `slide` | A gap opens, a block lands, the cube moves on | Wood, building, furniture, logistics, planning, "we are ready when you are" messages, hooks |
| `tiles` | A wave turns the wall and shows the other side | Two products or colours, before and after, logo and photo, tilers, interiors, event screens |

Matches are in `references/who-needs-what.md`.

## 2. Settle the details

- Where will it play? Upright for phones, `1920x1080` for screens, any even numbers for a banner or LED wall.
- Whose colours and materials? Match the trade: `wood` carpenters, `stone` builders, `metal` engineers, `soft` toys and beauty. `brand` is the cube.
- Words or none? A screen that runs all day needs none, or only a name. A post needs one line that promises something: "Wait for the gap".
- For `tiles`: one or two pictures. Clear-background products look best.

## 3. Make it

1. Write the project file: `examples/` has one per look, every field is in `references/project-file.md`.
2. `python scripts/render.py project.json --check`
3. `python scripts/render.py project.json look.jpg --stills 0,2,4,6,8.9` and open the picture.
4. `python scripts/render.py project.json film.mp4`

Read every NOTE it prints.

To play for an hour, repeat the file instead of rendering: `ffmpeg -stream_loop 399 -i film.mp4 -c copy long.mp4`. Use `"sound": false` for screens in quiet rooms and for `ffmpeg` repeats, because the music fades at the end of each round.

## 4. Check

- Compare the first and last still. They should be one small step apart.
- Is the movement slow enough to relax? If in doubt, slower.
- Under someone's words, is there a calm area for the text? Lower the contrast before adding a box.

**Avoid** behind long text, in anything about grief or danger, and as the whole of an advert: it holds the eye but says nothing by itself. Put the message in the caption or straight after.
