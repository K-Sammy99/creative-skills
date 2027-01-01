---
name: scroll-world-site
description: Builds premium websites where scrolling moves the visitor through a 3D place - the brand name standing in a landscape, a camera that travels through a door and rooms, and a screen on a table that becomes the real page. Use for a standout, cinematic, immersive, 3D, award-style or "scroll through" website or landing page for a product, property, restaurant, portfolio, event, design studio or app, or when someone says their site should feel like a place or a journey.
---

# Scroll World

The idea is one continuous journey: arrive, enter, discover, then land on the page without a cut. The world earns attention; the page does the selling. Both must be good.

## 1. Choose the place

Pick a place that explains the offer. Do not default to a house.

| Offer | Place | Things on the way | Final screen |
|---|---|---|---|
| Physical product | the workshop where it is made | materials, the object, shelves of it | tablet on the workbench |
| App | a scaled-up version of the job it does (a parcel's trip, a day in a kitchen) | each feature as a room or stop | the phone running it |
| Design studio | a gallery or model city | three best projects | laptop on the desk |
| Property, hotel | the real building at its best hour | real rooms in walking order | brochure or laptop |
| Restaurant | street to kitchen to table | stove, pass, dish | menu on the table |
| Event | the venue filling up | stage, speakers, map | ticket |

Agree three things before building: the word (short, 3 to 8 letters, works best), three stops with one line each, and what the page must get people to do. Use real facts, prices and photos from the person; label sample content.

## 2. Choose the method

- **Live 3D (the template).** Best for stylised worlds, products and small budgets. Loads fast, reacts to the pointer.
- **Rendered image sequence.** Best for photographic realism. Render or generate a camera move with no cuts, export about 200 to 300 WebP frames, and draw the frame for the scroll position on a canvas. Offer a smaller set for phones.
- **Photos in layers.** Quickest. Cut the foreground out of one strong photo and put the word between the layers. No walkthrough, but the opening still works.

## 3. Build from the template

`assets/scroll-world.html` is complete and works on phones. Copy it, then change, in this order:

1. `C`: the colours and `WORD`. Take them from the product, not from the template.
2. `buildWorld()`: the place. Keep one big recognisable silhouette outside, and one clear object per room. Block it out with simple shapes first and check the route.
3. `SHOTS`: camera stops, where `s` is scroll progress, `p` the position and `l` the point looked at. Put two stops close together to make a pause. Move in straight, readable lines; keep the camera at eye height; leave at least 1 unit to walls.
4. `LABELS`: a name and one line for each stop.
5. The `<main>` page: real text in real HTML. Rebuild its layout for the brand. The slanted columns are one idea, not a requirement.

For a different brand the result should not be recognisable as the lantern template: new place, palette, type, page layout.

How the hand-off works: the page is a normal HTML element, warped with `matrix3d` to sit exactly on the 3D screen, so what the visitor sees on the desk is the real page. When the camera arrives the warp becomes nothing and normal scrolling takes over. Keep the screen the same shape as the window, or the join will show.

## 4. Opening and pacing

- The word goes behind the subject and in front of the sky; at least 70% of it stays readable.
- About eight screens of scrolling for three stops. Slow down at stops, never stop dead.
- Warm light inside and cool light outside pulls people through a door.
- One thing should answer the pointer (light, sway). More becomes noise.

## 5. Non-negotiables

- A visible "Skip to the page" link, keyboard access, and real text for search engines.
- `prefers-reduced-motion`, or no 3D support: show the page straight away. The template does this.
- Phone: test the word and every stop in a tall window. Aim for steady motion on an ordinary phone; lower pixel ratio and shadow size before removing scenery.
- Pin library versions. For real use, host three.js with the site.
- First words appear before the 3D is ready.

## 6. Test

Open it and look at the start, each stop, the approach to the screen, the landing and the end of the page, at 1280 by 720 and 390 by 844. Check for: camera inside a wall, the word hidden, page edges not matching the screen, sideways scrolling, errors in the console. Fix and look again.

Deliver as a published page or a folder ready to host, whichever the person asked for. If they want a clip to promote it, make it feel human: film a real hand scrolling the site on a real screen in a real room, in one take, with a short line of text at each stop. If nobody can film, record the scroll and say it is a screen recording. For a film of a place with people in it, use real footage or a connected AI video generator (state the cost and wait for a yes) rather than simple 3D shapes, unless the person asks for that look.