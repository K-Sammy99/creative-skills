---
name: story-website
description: Builds one-page websites that tell a story as you scroll, in four working designs - "face of light", where a real face made of light crumbles into linked points, "shape story", where one cloud of dots turns from shape to shape beside each message, "person first", where a real photo opens the page and gives it its colours, and "stage", where the person stands on a lit 3D stage and a glass globe shows each service. Use for a portfolio, personal site, founder or leader page, consultant, artist or speaker site, or a landing page for a charity, association, health, science, education or technology project, whenever someone wants a site that is memorable, explains a big idea, or puts a face first. For a walk through a 3D place use scroll-world-site instead.
---

# Story Website

A story page has one thing that stays with the visitor from top to bottom. In **shape story** it is an object that keeps changing. In **person first** it is a face. **Face of light** and **stage** join the two. Everything else on the page is quiet so that thing can speak.

## 1. Choose the design

| Design | Idea behind it | Best for | Avoid for |
|---|---|---|---|
| `shape-story.html` | Many parts become one meaning. The dots show what the words say | Associations, charities, health, science, data, education, movements: anything hard to photograph | Shops, menus, anything people must find fast |
| `face-of-light.html` | A human face, then the web of help behind it: the face crumbles and its grains join into linked points, one of them lit, that rearrange beside each message. The end sends you back to the start | Health, eye care, science, biotech, AI, memorial and family-tracing projects | Light or funny subjects |
| `person-first.html` | People trust a person before a list | Portfolios, founders, pastors, coaches, consultants, artists, speakers, candidates for a post | Organisations whose leaders change often, or people who prefer privacy |

| `stage.html` | The person as the main act: a lit stage, a glass globe whose contents change with each service, moving chrome, work, questions, a form | Creative directors, studios, developers, event hosts, agencies of one | Slow phones as the main audience; people who want to stay modest |

`references/who-needs-what.md` matches more organisations and lists which shape fits which message.

## 2. Get the story

Ask once for: the single sentence a visitor should repeat to a friend; three or four true points in order; what the visitor should do at the end; and for `person-first` a full-length or head-to-thigh photo with a clear background, at least 1400 px tall, plus three real pieces of work with pictures and links. Do not invent awards, clients, numbers or quotes. Label sample text.

Write the page before building it, as: problem people recognise, what changes, proof, invitation. Four sections beat eight.

## 3. Build

Copy `assets/` with `fonts/` and `img/`.

**Shape story.** Each `section` has `data-shape`: `scatter`, `sphere`, `network`, `heart`, `wave`, `word:TEXT` (up to about 10 letters) or `image:img/logo.png` (clear background, simple outline; a logo, a map, a tool). `data-side` moves the shape: 0.24 to the right, -0.24 to the left, 0 to the middle; words go on the other side. Change the colours in `:root`. The shape must agree with the sentence beside it. A heart next to a price list means nothing.

**Face of light.** `data-shape="portrait:img/face.webp"` reads a photo with a clear background and puts the dots on its edges, folds and outline, so it still looks like that person. Use a front-facing photo with side light, from the chest up. `nodes:0` to `nodes:3` are arrangements of linked points; edit `NP` (places), `LK` (links) and `HN` (which point is lit). Light the point the sentence is about. `data-k` on the closing sentence lists the words to light.

**Stage.** The photo is `img/person.webp`, head to thigh or longer. `icons` in the script holds one small 3D object per service, made of simple shapes: draw your own, one idea each, in the same order as the cards and tabs. Three to five services. The sample form opens a GitHub message; point it at the person's own form service or address. Keep the two `three` files beside the page.

**Person first.** Take the colours from the photo with a colour picker: the strongest one for the background, a light one for the page, a bright one for the main button. Borrow one pattern or shape from the clothes or tools for the background (the sample repeats the squares of the shirt). The headline sits behind the person and must be readable before anyone moves. Keep two or three words.

Rebuild layout and lettering for the brand; the result should not be recognisable as the sample.

## 4. Non-negotiables

- All words are real text in the page, readable if the script fails, and in the right order for a screen reader.
- With "reduce motion" on, the dots stand still and change only with the section, the stage draws one still picture at a time, and nothing drifts.
- Contact, price or donation can be reached from the top in one tap.
- The person shown agreed to be on a public page. If the photo is AI-made or AI-styled, do not pass it off as evidence of an event.
- Aim for a smooth scroll on an ordinary phone; lower the number of dots (`N`) before anything else.

## 5. Check

View the start, each section and the end at 390 by 844 and 1280 by 720. Is a face or word covered? Is there sideways scrolling? Read only the headings: do they tell the story alone? Then publish or hand over the folder.
