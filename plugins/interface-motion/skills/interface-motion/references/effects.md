# Every effect: use, avoid

## Arriving (`data-in`, or `data-group` on the parent)
| Name | Use for | Avoid |
|---|---|---|
| rise | Text, cards, almost anything | Very large pictures |
| slide | Steps, timelines, things with a direction | Both sides at once |
| zoom | Products, portraits | Paragraphs |
| blur | Quotes, quiet brands | Long text, old phones with many at once |
| mask | Headlines, pictures | Small text |
| tilt | Portfolio tiles, launches | Forms |
| drop | Menus, offers, children | Serious news |
| pop | Badges, ticks, rewards | Anything larger than a card |

## Scrolling
| Name | How | Use for |
|---|---|---|
| Snap | `class="m-snap"` | A row of three to eight things to swipe |
| Stack | `class="m-stack"` | Steps in order, case studies |
| Shrinking header | `data-shrink` | Long pages |
| Zoom out | `data-zoom` around one picture | A colour or detail that becomes the whole scene |
| Count up | `data-count` | One to four true numbers |
| Drift | `data-shift` | One decoration behind the content |

## Buttons (`m-btn` plus one)
`b-glow` one main action on a dark page. `b-slide` professional and editorial. `b-bounce` friendly and small doses. `b-glass` only over photos or video; check the words stay readable. `b-edge` technology on dark. Use one style for the main action and plain links for the rest.

## Pop-ups (`dialog data-pop`)
| Name | Use for |
|---|---|
| scale | Any question; the default |
| sheet | Phones: choices, filters, sharing |
| spring | Good news |
| zoom | When it matters which button opened it |
| blur | One calm message |
| banner | News that needs no answer; it leaves by itself, so never put the only copy of something there |
| flip | Tickets, cards, a reveal |
| morph (`details.m-morph`) | One small extra in place |

Never open a pop-up on arrival, and never open one on top of another.

## First screen
`m-tiles` tilted pictures land one by one (portfolio, shop). `m-pull` the picture pulls back (travel, hotel). `m-colour` a block of brand colour lifts off (launch, agency). One second at most, and the headline is readable from the start.

Bigger openings, in `openings.html`:

| Opening | What it says | Use for |
|---|---|---|
| Tilted tiles | "Look at all we have" | Shops, portfolios, kits, menus |
| Doors | "Come in" | Hotels, venues, collections, exhibitions |
| Colour block | "This is our colour", then the photo | Launches, agencies, sports teams |
| Fade and grow | "Take a breath" | Quiet brands, food, travel |
| Letters drop | "Remember this name" | One short word: a band, a product, a theme |
| Title travels | The big title flies to the corner and becomes the menu | Personal sites, magazines, speakers |

## Day and night
`<label class="m-sky"><input type="checkbox" role="switch" aria-label="Night mode"><i></i><b></b></label>` sets `data-night="1"` on the page. Give your colours a second set under `:root[data-night="1"]`. Suits reading, weather, travel, prayer times and children; for a bank or a dashboard use a plain switch. The large one in `switch.html` breaks the sun into grains that become the moon; use it once, where changing the light is the point: a sleep, reading or prayer app, a lighting shop, a settings page.
