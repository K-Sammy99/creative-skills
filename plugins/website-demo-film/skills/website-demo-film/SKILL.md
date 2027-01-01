---
name: website-demo-film
description: Makes a short film with sound that shows off a website or app, in two looks - a tour, where a laptop opens, then a tablet and a phone each scroll the real pages with short labels before the address, and an app film, where a headline unscrambles, a phone rises and true numbers count up. Photographs the site at three screen sizes too, and points out pages that break. Use to launch, relaunch, demo or promote a website, web app, online shop, portal or landing page, for a client handover, case study, status, Reel, pitch or event screen, or when someone says "make a video of my website".
---

# Website Demo Film

Anyone can say "our new site is live". This film proves it: the real pages, working, on every screen. **Show the site doing its job, name one benefit at a time, end with the address.**

## 1. Choose the look

| Look | Idea behind it | It makes people feel | Best for |
|---|---|---|---|
| `tour` | The same site moves from computer to tablet to phone | "This is finished, and it works for me" | Launches, relaunches, client handovers, schools, councils, charities, portfolios |
| `scene` | The client's small request, then the finished site on a laptop, on a real-looking table where its users sit | "They listened", calm, a wink | Designers and agencies showing one job, cafés, study sites, workshops, first posts about a new site |
| `app` | One phone and a few true numbers | "This is quick and it adds up" | Money, booking, study, delivery and health apps, online shops |

For `scene`, the idea is the gap between the two lines: the brief is modest ("Just a simple page"), the reply is modest too, and the picture does the boasting. Pick the `setting` where a visitor would open the site.

Only a phone version is good? Use `app`. Only a computer version? Use `tour` with one item and say so. Matches by organisation are in `references/who-needs-what.md`.

## 2. Photograph the site

`python scripts/capture.py https://the-site.com shots`

It writes `laptop.png`, `tablet.png` and `phone.png` as long pictures, plus the height of any fixed header. It also warns when a page is wider than the screen. **Tell the owner about that before filming.** A film makes a broken page famous.

If the workspace cannot reach the site, use browser tools to take window-sized shots while scrolling, or ask the person for screenshots, and join them. Only film a site the person owns or may show. Keep out names, faces, messages and balances of real users; use a demo account.

Look at the shots. Leave out pages with other companies' artwork (film posters, album covers).

## 3. Write the words

- Hook, 3 to 6 words: the visitor's problem or a promise. "Group project coming up?"
- Labels, 1 to 4 words each, in the order the page scrolls. Each names a benefit the viewer can see at that moment.
- Numbers must be true and checkable on the site. No invented users, ratings or downloads.
- Finish with the name, one line and the address, letter for letter. A question at the end brings comments.

## 4. Make it

1. Write the project file: `examples/` has one per look, every field is in `references/project-file.md`.
2. `python scripts/render.py project.json --check`
3. `python scripts/render.py project.json look.jpg --stills 1,3,6,10,14,19` and open the picture.
4. `python scripts/render.py project.json film.mp4`

Read every NOTE it prints.

## 5. Check

- Does each label match what is on the screen at that moment? If not, change the label or `scroll`.
- Can the address be read for 2 seconds on a phone at arm's length? Type it and open it.
- 15 to 25 seconds. Longer sites need fewer labels, not a longer film.

Hand over the film, the caption with the address in text, and any faults found on the site.
