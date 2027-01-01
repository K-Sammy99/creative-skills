# The seven looks

Times are from the start of the film. "By hand" is for CapCut, Premiere, After Effects or similar.

## unveil
**Idea.** Hidden, then given. The cloth makes people wait and turns a file into an event, so use it only when something is new.
**Beats.** 0 to 2.5 s slow move in on the covered shape; 2.5 s a tug at one side; 4.2 s the cloth is gone and light crosses the face; 5 s the name; hold.
**Settings.** `cloth` colour (default: brand colour), `backdrop`, `rim`, `plate`.
**Watch.** Cloth and backdrop must differ clearly. A white logo needs a dark `plate`.
**By hand.** Film a real cloth over a disc or box on a table, pulled off in one move; or lay a cloth clip with a clear background over the logo, line the edge of the cloth up with a mask on the logo, add a light sweep 0.3 s after the cloth clears.

## glint
**Idea.** Light proves something is there before you can see it. Quick, clean and hard to get wrong.
**Beats.** 0.3 to 1.75 s a slanted band crosses; 1.92 s everything on with a small pop; 2.3 s name.
**Settings.** `plate` (tile colour).
**By hand.** Logo on a tile. Mask it with a soft slanted mask, keyframe the mask left to right, cut to the full tile on the beat, scale 112% to 100%.

## beam
**Idea.** Restraint. Showing a third of the mark at a time makes people read its shape.
**Beats.** 0.3 to 1.7 s the beam crosses the mark; 0.85 to 2.15 s a second beam crosses the name; 2.3 s both on, a faint edge light in the brand colour.
**Watch.** Needs a simple mark in one light colour. Crowded crests look broken here.
**By hand.** White logo on black, linear mask with heavy feather at about 55 degrees, keyframe across; repeat for the name half a second later.

## device
**Idea.** The brand lives on a screen and leaves it. Cube, phone and panels show the logo from many sides without any copy.
**Beats.** 0 to 2.7 s cube spins over a turning phone; 2.7 s fly into the cube; glass panels tumble past the camera and line up; then the logo lands over a lit floor with dust; name and address.
**Watch.** The phone is a plain invented one. Do not add another maker's marks.
**By hand.** Phone mock-up clip, four vertical crops of the logo sliding in from top and bottom 0.26 s apart, blur-zoom to a final card.

## neon
**Idea.** Switch it on. The outline comes first, so the shape is learned before the colour.
**Beats.** 0.2 s three faint copies; 0.85 s a spark traces the edge; 2.35 s it fills with colour; 2.6 s punch in; 3.55 s the name lands letter by letter; with `"exit": true` the sign tears into coloured smoke.
**Settings.** `accent` is the electric colour, `brand` the glow behind. `face: "wide"` suits it.
**Watch.** Bold shapes only. Keep flicker slow; faster than three flashes a second can harm people with photosensitive epilepsy.
**By hand.** Find-edges effect on a copy of the logo, add glow, reveal with a clock wipe, flash, cut to the colour version, type-on text with a scale-down.

## craft
**Idea.** Show the hand before the name. Parts of a thing make people guess the whole, and good detail stands for good work.
**Beats.** 1.25 s per close-up, light moving across, no wide shot until last; the last one slides away; half a second of black silence; the logo glows.
**Media.** 2 to 4 files. Get very close, one side lit, dark background, nothing else in the frame.
**Settings.** `colour: true` keeps full colour; `backdrop` for the final card.
**By hand.** Darken the clips, slow push on each, a moving light or gradient in multiply, hard cuts on the beat, cut the music for half a second before the logo.

## gear
**Idea.** Many parts, one job. The logo is the last part, and nothing works until it locks in.
**Beats.** 0 to 2.7 s the camera swings from low to straight on while rings fly in; 3.35 s the logo locks with a hit; a wall of copies rolls by and one turns over like a coin; back to the single mark and the name. `"encore": false` stops after the lock.
**Settings.** `accent` colours some of the rings, `ring` the band around the logo.
**Watch.** Name the trade in `line`; cogs alone could be any factory.
**By hand.** Ring and cog pictures with clear backgrounds, each spinning at its own speed and stopping within half a second of each other, logo scales in with a spin, shake and flash on the lock.

## world
**Idea.** One thing stays still while everything else changes, so the eye keeps returning to it. By the end the logo feels as if it has always been there.
**Beats.** 0.5 s of plain paper; a new world about every half second, the logo locked to the same spot and size; then calm: the plain logo grows, name and line under it.
**Media.** 0 to 8 photos or clips. Clear-background pictures of clothes and bags get the logo printed on them; other photos fill the screen behind it. Paper, construction lines, tiles, brand colour, night and outlined names fill the gaps by themselves.
**Settings.** `order` mixes them by hand: numbers are your media, words are `paper`, `lines`, `brand`, `tile`, `night`, `outline`, and three places drawn for you: `wall` (sunlit concrete), `bag` (cloth tote) and `book` (black notebook with an elastic band). In a media item: `mark` is where on the shirt the logo sits (`[0.5, 0.42]`), `logo` its size there, `badge: false` for no light disc behind it, `dark` how much to dim a photo.
**Watch.** This shows how things *could* look. If the shirts do not exist yet, say "preview". Do not jump between black and white pictures again and again; it flashes.
**By hand.** Lock the logo on the top layer, put clips under it, cut them every 12 to 15 frames on the beat.

## Sound
Every look has a hit exactly when the logo is complete. If you replace the music (`"sound": "track.mp3"`), slide it with `sound_start` until its strongest beat falls there. Use only music the person owns or has licensed.
