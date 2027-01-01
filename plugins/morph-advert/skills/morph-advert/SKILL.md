---
name: morph-advert
description: Makes short, bold advert films with sound from real product photos, in three looks - a drink story, where a battery runs flat, sags into a glass and becomes your real 3D can, led by one red ball that lands as the full stop, a morph, where one simple shape changes from the customer's problem into the actual product (a noisy line calms, bends and becomes headphones), and a collage, where words on torn paper and cut-out photos are pinned to a table and the camera flies between them. Use for an advert, commercial, product ad, campaign, new drink, food, gadget, shoe, jersey or cosmetic promo, awareness or health message, kinetic text or collage video, brand message, or when someone has product photos and wants something clever rather than a slideshow. For coming-soon and event films use launch-teaser.
---

# Morph Advert

A good advert has one idea. Here the idea is a **change**: the problem turns into the answer without a cut, so the viewer feels the link before a word explains it. The collage does the same with words: each scrap adds one piece of the argument.

## 1. Find the change

Write one sentence: "It turns ___ into ___." Noise into calm. An empty battery into a full day. A drop into a bottle. If the sentence needs "and", it is two adverts.

| Look | Idea behind it | It makes people feel | Best for |
|---|---|---|---|
| `morph` | One shape, no cuts, ends as the real product | "Oh, clever" | One product with one clear benefit: drinks, headsets, shoes, soap, lamps, apps |
| `drink` | Low energy becomes a full can. One ball carries the eye from the first second to the last full stop | "I want one" | Energy, soft and fruit drinks, malt, water, juice, coffee in cans; the can is real 3D and turns |
| `collage` | Scraps pinned to squared paper, with thread, clips and tape, until they make sense, like a planner's desk | "Something is being said" | Campaigns, fashion, team kits, culture, charity and awareness messages |

Shapes for common problems and trades are in `references/who-needs-what.md`.

## 2. Get the material

- Product photos with a clear background, 1000 px or more, front view. In `morph` the last shape is traced from the first photo, so it fits exactly. More colours: same angle and size.
- `drink` needs only a name, a flavour and colours. For the real can, give the flat label artwork (about 2048 by 1180, the front at one quarter and three quarters across) as the one picture. Only for a brand the person owns or works for.
- `collage` also takes ordinary photos (they get a white border and tape) and cut-out people who have agreed.
- The exact name, one slogan and one action. Only claims the maker can prove; no "best", "number one", cure or comparison with a named rival.

## 3. Write the words

One to four words per picture. Morph: problem, turn, answer ("Too much noise?" "Breathe." "Put this on."). Drink: a time or moment ("Half past three"), the question ("Running low?"), the answer ("Drink up"), where to get it. Collage: five to seven scraps, each one step in a sentence, with a photo at least every second scrap. The slogan says the feeling, the last line says what to do.

## 4. Make it

1. Write the project file: `examples/` has one per look, every field is in `references/project-file.md`.
2. `python scripts/render.py project.json --check`
3. `python scripts/render.py project.json look.jpg --stills 0.8,2,3.5,5,6.5,9` and open the picture.
4. `python scripts/render.py project.json film.mp4`

Read every NOTE it prints.

Shapes: `noise`, `line`, `arch`, `battery`, `ball`, `drop`, `glass`, `can`, `bottle`, `shirt`, `heart`, `house`, `book`, `phone`, `box`, `star`. Two to four are enough. Neighbours should share something: a line bends into an arch, a drop fills a glass.

## 5. Check

- Sound off, words covered: does a stranger still get "problem, then product"?
- Is the product shown honestly: true colour, true shape, nothing it does not do?
- One background colour through the change, so the eye follows the shape. New colours only when the product arrives.
- 9 to 14 seconds.

Hand over the film, a one-line reason for the look, and a caption that repeats the action.
