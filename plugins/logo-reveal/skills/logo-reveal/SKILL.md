---
name: logo-reveal
description: Turns any existing logo into a short animated logo reveal video with sound, in eight looks (a cloth pulled off a stage, a glint of light, a slim beam, a cube over a phone, neon outlines, product close-ups, rings that lock together, and a fixed logo while the world behind it changes from clothes to places to paper), and picks the look that suits the organisation. Use for a logo animation, logo intro or outro, logo sting, ident, brand or rebrand reveal, unveiling, channel opener or end card, for a school, church, club, charity, shop, firm, app, band, government office or any other group, or when someone sends a logo and says make it move. Not for drawing a new logo.
---

# Logo Reveal

A reveal is a small promise kept: something is hidden, the viewer waits, the logo arrives. **How it arrives says what kind of organisation this is.** A cloth says "this is an occasion". A slim beam says "we do not need to shout". So choose by the organisation first and by taste second.

## 1. Get the real logo

You need the real file. Never redraw a logo from memory or from its name, and never make one move for a brand the person has no right to use.

| Need | Why |
|---|---|
| Logo as SVG, or PNG with a clear background, 1000 px or more | A flat background is removed for you; a photo of a sign is not good enough |
| A white or one-colour version, if they have one | For the looks on black (beam, neon) |
| Exact name, and one short line or web address if wanted | Copy it letter for letter |
| Brand colour code, if known | Otherwise it is measured from the logo |
| For `world`: up to 8 photos of the real places, clothes and things that carry the logo; clear-background photos of a plain shirt or bag work too | They are the worlds behind the logo |
| For `craft` only: 2 to 4 close-up photos or clips of the real product or tool | The look is built from them |

Ask once for whatever is missing. While waiting, show the look with a clearly labelled stand-in so they can judge the movement.

## 2. Choose the look

Read `references/who-needs-what.md` for the full match of organisation, logo type and look. The short version:

| Look | What happens | It makes people feel | Best for |
|---|---|---|---|
| `unveil` | A cloth is pulled off the logo on a stage | "This is an occasion" | Rebrands, anniversaries, schools, churches, councils, openings |
| `glint` | Light slides over a dark tile, then the lights come on | Clean, ready, modern | Shops, apps, profile badges, everyday end cards |
| `beam` | A slim beam finds a simple mark on black | Calm, costly, sure | Law, property, finance, architects, fashion |
| `device` | A cube floats over a phone, the logo lands, glass panels tumble past | Digital, quick | Apps, software, phone shops, online stores |
| `neon` | Electric edges trace the logo, it fills with colour and can break into smoke (`"exit": true`) | Night, energy | Clubs, music, games, drinks, street food |
| `craft` | Close-ups in moving light, one breath of black, the logo | Skill, quality | Makers, studios, coffee, instruments, watches, salons |
| `gear` | Rings and a toothed wheel lock the logo in place, then a wall of them rolls by and one turns over | Precision, reliability | Engineering, factories, garages, builders, technical colleges |
| `world` | The logo never moves while clothes, places, tiles and light change behind it | "They are everywhere", confident | New identities, merchandise, clubs, associations, brands with things to show |

Say which look you chose and why in one sentence. Offer a second only if it is a close call. If the person names a look, use it.

## 3. Make it

1. Write a small project file (`examples/` has one for every look; all fields are in `references/project-file.md`).
2. Check it: `python scripts/render.py project.json --check`
3. Look before filming: `python scripts/render.py project.json look.jpg --stills 1,3,5,7` and open the picture.
4. Film it: `python scripts/render.py project.json logo-reveal.mp4`

Read every NOTE it prints. It warns about small logos, and about dark logos that would vanish on black.

Shapes: `1080x1920` for status, Reels, TikTok; `1920x1080` for YouTube, slides and screens; `1080x1080` for feeds. Make each shape as its own film rather than cropping.

Length: 5 to 9 seconds as a stand-alone film. As the opener of a longer video use `glint` or `beam` with `"hold": 0.6`; people skip slow openers. As a closer, keep the hold at 2 seconds so the address can be read.

If the person would rather build it by hand in CapCut or another editor, give them the steps in `references/looks.md`.

## 4. Check before handing over

- The final logo matches the file they sent: colours, proportions, spelling. Stretching or recolouring is a mistake, unless a white version was needed on black; then say so.
- Logo and name can be read for at least 1.5 seconds, on a phone, at arm's length.
- Nothing flashes more than three times in one second. Do not speed `neon` up, or set `world` below 0.36 s a picture.
- Watch once with the sound off and once with it on. The music and effects are original and free to use. If you cannot hear audio, say it was measured, not listened to.

Hand over the film, one line on why this look fits, and one suggestion for where to use it.
