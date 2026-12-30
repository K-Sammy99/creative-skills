---
name: story-website
description: Builds one-page websites that tell a story as you scroll, in two working designs - "shape story", where one cloud of glowing dots turns from shape to shape (globe, network, heart, word, or any picture) beside each message, and "person first", where a real person's photo opens the page, then their work, method and contact follow in colours taken from the photo. Use for a portfolio, personal site, founder or leader page, consultant, artist or speaker site, or a landing page for a charity, association, health, science, education or technology project, whenever someone wants a site that is memorable, explains a big idea, or puts a face first. For a walk through a 3D place use scroll-world-site instead.
---

# Story Website

A story page has one thing that stays with the visitor from top to bottom. In **shape story** it is an object that keeps changing. In **person first** it is a face. Everything else on the page is quiet so that thing can speak.

## 1. Choose the design

| Design | Idea behind it | Best for | Avoid for |
|---|---|---|---|
| `shape-story.html` | Many parts become one meaning. The dots show what the words say | Associations, charities, health, science, data, education, movements: anything hard to photograph | Shops, menus, anything people must find fast |
| `person-first.html` | People trust a person before a list | Portfolios, founders, pastors, coaches, consultants, artists, speakers, candidates for a post | Organisations whose leaders change often, or people who prefer privacy |

`references/who-needs-what.md` matches more organisations and lists which shape fits which message.

## 2. Get the story

Ask once for: the single sentence a visitor should repeat to a friend; three or four true points in order; what the visitor should do at the end; and for `person-first` a full-length or head-to-thigh photo with a clear background, at least 1400 px tall, plus three real pieces of work with pictures and links. Do not invent awards, clients, numbers or quotes. Label sample text.

Write the page before building it, as: problem people recognise, what changes, proof, invitation. Four sections beat eight.

## 3. Build

Copy `assets/` with `fonts/` and `img/`.

**Shape story.** Each `section` has `data-shape`: `scatter`, `sphere`, `network`, `heart`, `wave`, `word:TEXT` (up to about 10 letters) or `image:img/logo.png` (clear background, simple outline; a logo, a map, a tool). `data-side` moves the shape: 0.24 to the right, -0.24 to the left, 0 to the middle; words go on the other side. Change the colours in `:root`. The shape must agree with the sentence beside it. A heart next to a price list means nothing.

**Person first.** Take the colours from the photo with a colour picker: the strongest one for the background, a light one for the page, a bright one for the main button. Borrow one pattern or shape from the clothes or tools for the background (the sample repeats the squares of the shirt). The headline sits behind the person and must be readable before anyone moves. Keep two or three words.

Rebuild layout and lettering for the brand; the result should not be recognisable as the sample.

## 4. Non-negotiables

- All words are real text in the page, readable if the script fails, and in the right order for a screen reader.
- With "reduce motion" on, the dots stand still and change only with the section, and nothing drifts.
- Contact, price or donation can be reached from the top in one tap.
- The person shown agreed to be on a public page. If the photo is AI-made or AI-styled, do not pass it off as evidence of an event.
- Aim for a smooth scroll on an ordinary phone; lower the number of dots (`N`) before anything else.

## 5. Check

View the start, each section and the end at 390 by 844 and 1280 by 720. Is a face or word covered? Is there sideways scrolling? Read only the headings: do they tell the story alone? Then publish or hand over the folder.
