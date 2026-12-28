---
name: hero-intro
description: Makes an energetic TV-style hero title sequence that introduces a product range, accessories, app features, a team, a band, a sports side or an event line-up as if they were superheroes, with a colour, emblem, power and background for each, a logo burst and role credits. Use for any "intro video", opener, team reveal, product line-up ad, launch teaser, channel intro, "introduce our team/products" or "like the Power Rangers intro" request, for adverts or anything else.
---

# Hero Intro

The format works because every member gets the **same** card. When only the colour, face and name change, the viewer learns the pattern on the first card and enjoys it on the rest. Energy comes from rhythm, not from effects.

## 1. Collect

Take what the person gave and invent the rest, saying what was invented:
- Cast: 3 to 6 members, each with a picture. For products, transparent PNGs; for people, a clear head-and-shoulders photo from someone who agreed to be in it.
- For each: a **name** (real product name, or a short hero name), **what it is**, and a **power** (one true benefit in six words or fewer). Powers must be true claims: "Lasts two days" only if it does.
- The threat (the problem in the buyer's day, in two short lines), the logo, the tagline, the end line, and credits.

If there are no pictures, draw simple SVG versions or ask for photos.

## 2. Sequence

| Beat | Length | Job |
|---|---|---|
| Threat | 3 s | dark, slow, two lines naming the problem |
| Logo burst | 2 s | first big hit of the music |
| Member cards | 2 s each | picture right, round emblem upper left, name lower left, frame in their colour |
| Swap or action montage | 1 s each | fast proof: uses, details, places |
| All together | 4 s | every member in one frame, credits over it |
| Logo and end line | 4 to 5 s | name, one line, where to get it |

Length: 25 to 30 s for a full intro; for 15 s, use one threat line, 1.2 s cards and no montage. Cut on the beat: at 120 beats a minute, one bar is 2 s.

## 3. Choose each member's world

Colours should be far apart (red, pink, yellow, green, blue) and come from the product where possible. Backgrounds carry meaning; pick by benefit:

| `bg` | Feels like | Good for |
|---|---|---|
| `rays` | power, heat | sport, food, performance |
| `rings` | sound, signal | audio, apps, wireless |
| `city` | style, night | fashion, travel, cars |
| `waves` | cool, fresh | drinks, skincare, cleaning |
| `leaves` | natural, tough | outdoors, organic, home |
| `storm` | the problem | the threat scene only |

## 4. Build

`assets/hero-intro.html` is a working sequence. Put the new cast in a JSON file with the same keys as `CONFIG` in that file (`threat`, `logo`, `logoColor`, `heroes`, `swap` or null, `credits`, `end`) and film it:

```
python scripts/soundtrack.py heroic music.wav --seconds 27.5 --hits 3,15,18,22 --whoosh 2.4,4.8,6.8
python scripts/film.py assets/hero-intro.html intro.mp4 --config cast.json --audio music.wav
python scripts/film.py assets/hero-intro.html check.mp4 --config cast.json --stills 1,4,6,20,23
```

Look at the stills before the full film. Needs Chrome, FFmpeg, and Python with playwright, numpy and scipy. Timing: threat 3, logo 2, cards 2 each, swap 1 plus 1 each, together 4, end 5.5; set `--seconds` and `--hits` to match the cast size.

With the person's own footage, keep the same beats: use clips as card backgrounds or as the montage, and overlay the same name, emblem and colour. In an editor such as CapCut, give them the beat table with exact times.

**Restyle it for the brand.** The template's look suits action. For luxury, slow the cards to 3 s, use one metal colour and a thin serif. For children, use bouncy moves and rounded type. The order of beats stays.

## 5. Credits by role

Credit people for what they did: the person who had the idea and approved it is creator or director; the assistant that wrote and built it is credited for writing, design, animation, music or edit; then voices, footage owners, and tools last and small. Follow any wording the person gives.

## 6. Check

- Each name can be read in under a second, and each card uses the same positions.
- No more than three full-screen flashes in any second, because flashing can trigger seizures.
- Hits land on the logo and the group shot.
- Names, characters, logos and music are original or owned by the person. Do not copy an existing show's marks, theme tune or cast.
- The product's real name and where to get it are in the last frame.
