---
name: product-showcase
description: Builds product pages where the product itself runs the page, in two working designs - a colour switcher, where choosing a colour turns the product, background, name and price together, and a glass carousel, where the chosen item stands in front of angled glass cards. Prepares product photos with clear backgrounds too. Use for a product page, shop landing page, colour or flavour picker, catalogue slider, product carousel, new arrivals or collection page, menu highlights, or when someone has photos of shoes, jerseys, phones, headphones, cosmetics, drinks, books, food or furniture and wants to sell them online. Not for full online shops with payments.
---

# Product Showcase

People buy what they can picture owning. So the product is big, everything around it takes its colour from it, and one tap shows the next choice. **The product controls the mood of the page.**

## 1. Choose the design

| Design | Idea behind it | Best for | Avoid for |
|---|---|---|---|
| `switcher.html` | One product, two to six versions. The page changes with it, so each colour feels like its own product | Shoes, jerseys, phones, headsets, bags, bottles, lipstick, drink flavours | Products that differ in shape or use |
| `carousel.html` | A few different things, one in focus, the next one peeping in | New arrivals, books, films, dishes, albums, courses, team kits | More than about eight items, or shoppers who must compare: use a grid |

Not sure? Same shape: switcher. Different things: carousel. Matches by trade are in `references/who-needs-what.md`.

## 2. Get the photos right first

The effect depends on photos taken **from the same angle, at the same size, in the same light**, on a plain background. 1000 px or more. Then:

`python scripts/cutout.py red.jpg blue.jpg green.jpg --out img`

removes the background and crops every photo in a set to the same box, so nothing jumps when the colour changes. Photos in one set share one outline, taken from the photo that stands out best. Open the results on a dark and a light background and look at the edges. Pale products on white need a photo on grey, or a background tool the person already has.

Also ask for: exact names, prices with currency, which are in stock, and where "Add to bag" should go. Do not invent prices, discounts, reviews or "only 2 left". Mark samples as samples.

## 3. Build

Copy `assets/`. Everything about the products is one list (`ITEMS`) near the bottom of each file.

- **Switcher:** give each item a page colour (`bg`) and a dark colour (`deep`). Take `bg` from the product, lighter and softer; never the same tone, or the product disappears. `deep` must be readable on `bg` (4.5 to 1). Put the best seller first.
- **Carousel:** `a` and `b` are the lights behind the glass. Glass only looks like glass with something colourful behind it. Keep words on the card short.
- The buttons only show a message. Connect them to the shop's real basket, an order form, or a WhatsApp link (`https://wa.me/` plus the number, with the product name in `?text=`).

Change the lettering, layout and wording for the brand. The result should not be recognisable as the sample.

The "sketch to finished" opening (`switcher.html?reveal`) is for launch films and presentations, not for shoppers.

## 4. Non-negotiables

- Colour choices are named in words as well as shown as dots.
- Works by swipe, tap and keyboard. The slideshow starts paused, and always has a pause button.
- Price and button are visible without scrolling on a phone.
- With "reduce motion" on, items change without flying.

## 5. Check

At 390 by 844 and 1280 by 720: switch quickly five times in a row; is the picture, name and price always the same product? Is the text readable on every colour? Tab through everything. Then publish or hand over the folder with one line on why this design fits.
