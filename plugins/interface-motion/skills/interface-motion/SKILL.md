---
name: interface-motion
description: Adds well-judged movement to any website or app - scroll entrances, staggered lists, zoom-outs, stacking cards, counters, button hover effects, eight pop-up styles, a day and night switch whose sun breaks into grains and becomes the moon, and six page openings (tilted tiles, doors, colour block, fade and grow, falling letters, travelling title) - as ready CSS and a small script with no libraries. Shows the 12 principles behind good interface motion as moving examples and says which effect suits which brand. Use when someone wants animations, transitions, hover effects, scroll effects, pop-ups, modals, micro-interactions or a dark mode switch, says a site feels flat, dead or cheap, or asks why an animation feels wrong. Not for making a video.
---

# Interface Motion

Movement on a page is an answer. It tells the visitor what is new, where it came from, what belongs together, or that their tap worked. **If you cannot say which question a movement answers, leave it out.** One effect used everywhere looks designed; five effects look like a sample sheet.

## 1. Decide before adding

1. Find the one thing on each screen the visitor must notice. That may move. The rest stays still.
2. Pick one arrival style, one button style and one pop-up style for the whole site, from the tables below.
3. Set the feel once, in the first lines of `assets/motion.css`: `--quick` (answers to a finger, 0.1 to 0.2 s), `--calm` (things arriving, 0.4 to 0.8 s), `--ease`.

| Brand | Arrive | Button | Pop-up | Speed |
|---|---|---|---|---|
| Law, finance, health, government | `rise`, short distance | `b-slide` | `scale` | quick, no bounce |
| Schools, charities, churches | `rise` in groups | `b-slide` or `b-bounce` | `scale`, `sheet` on phones | medium |
| Fashion, hotels, architecture | `mask`, `blur` | `b-slide` | `blur` | slow, long |
| Technology, data, finance apps | `rise`, count up | `b-edge` | `zoom` | quick |
| Games, music, nightlife | `tilt`, `zoom` | `b-glow` | `spring`, `flip` | punchy |
| Children, food, toys | `pop`, `drop` | `b-bounce` | `spring` | bouncy |
| Photography, travel, film | `zoom`, `data-zoom` | `b-glass` | `blur` | slow |

What each effect does, when to use it and when to avoid it is in `references/effects.md`. The 12 principles, with how to use them to repair a movement that feels wrong, are in `references/principles.md`: read it when someone says "it feels off". `assets/principles.html` shows all twelve moving; open it to explain a choice to someone who does not know the words.

## 2. Add it

Copy `motion.css` and `motion.js` into the site and link both (`<link rel="stylesheet" href="motion.css">`, and the script before `</body>`). Then mark the page:

```html
<div data-group="rise">…children arrive one after another…</div>
<h2 data-in="mask">Headline</h2>
<b data-count="1200" data-after="+">1,200+</b>
<div data-zoom><img src="field.jpg" alt="…"></div>
<a class="m-btn b-slide" href="/join">Join us</a>
<button data-open="hours">Opening hours</button>
<dialog id="hours" data-pop="sheet" aria-labelledby="h">…<button data-close>Close</button></dialog>
```

Two bigger moments have a page of their own. `assets/openings.html` holds six ways to open a site; copy one section and its styles, never two. `assets/switch.html` is the large day and night switch: the icon breaks into grains, crosses over and rebuilds while the room changes light. `assets/demo.html` shows every other effect working; open it to compare, and copy from it. In React, Vue or another framework, keep the CSS and call `Motion.watch()` after new content appears. If the project already has a motion library, use that one and take only the choices and timings from here.

## 3. Rules that keep it good

- Move only `transform`, `opacity`, `filter` and masks. Moving `width`, `top` or `margin` makes phones stutter.
- Things arrive slower than they leave. Nothing blocks reading or tapping while it moves.
- Once is enough: arrivals do not replay when the visitor scrolls back up.
- Text the visitor came for is never hidden behind a long delay. A group of more than eight should not be staggered.
- No flashing more than three times a second, no endless movement beside text.
- Hover does not exist on phones: anything shown on hover must also be reachable by tap and by keyboard.
- The calm version at the end of `motion.css` stays. People who ask their device for less movement get the finished page.

## 4. Check

Look at it on a phone-sized screen and at 1280 wide. Scroll fast from top to bottom: is any part empty while you wait? Turn on "reduce motion": is everything there? Use only the keyboard: can every pop-up be opened and closed? Then remove one effect. If nothing is lost, keep it out.
