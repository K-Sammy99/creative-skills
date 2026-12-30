---
name: login-scenes
description: Designs sign-in, sign-up and password pages that feel like arriving somewhere, in four working scenes - a lamp whose cord you pull to light the form, a full-length character who walks in, pushes the form into place with his whole body and leans on it, a real person who brings the form and ducks while you type your password, and a calm version for banks, clinics and councils. Picks the scene that suits the organisation, restyles it to the brand and keeps it accessible. Use for any login form design, sign-in page, member or student portal, app login screen, "make our login page nicer", animated login, or when someone shares a login animation they like. Design and form behaviour only, a developer connects the real accounts.
---

# Login Scenes

A login page is a doorway. People come to it every day, usually wanting to be somewhere else, so a scene must do two jobs: say "this is our place" in one second, and get out of the way. **The scene may greet; it may never make anyone wait.**

## 1. Choose the scene

| Scene | Idea behind it | It makes people feel | Best for | Avoid for |
|---|---|---|---|---|
| `lamp.html` | You switch the light on, so the place is yours | Welcomed, at home | Hotels, cafés, reading, prayer and journal apps, interior and lighting brands, private clubs | Anything opened many times a day |
| `pusher.html` | Someone did the heavy lifting for you: he walks in, sets his shoulder to the form, pushes it into place, wipes his brow and leans on it | Amused, looked after | Start-ups, delivery and moving firms, builders, student apps, games, agencies | Money, health, serious news |
| `helper.html` | A real member of the team brings you the form and looks away while you type | Known, amused | Schools, youth associations, gyms, shops, community apps, creators | Banks, health, courts, bad-news moments |
| `calm.html` | Nothing to work out | Safe, quick | Banks, insurance, clinics, councils, government, staff systems | Brands that sell fun |

If the person names a scene, use it. If their organisation is in the "avoid" column, say so in one line and offer `calm`. More matches, including which association suits which scene, are in `references/who-needs-what.md`.

## 2. Get what is needed

Name and logo, brand colours, the greeting in their own words, which boxes the form needs (email or member number, password, one-time code), and where "Forgot password" leads. For `helper`: a clear-background photo of a real person who has agreed, facing the camera, from the chest up with hands in front if possible, 1000 px wide or more. Use the sample meanwhile and say it is a sample.

## 3. Build

Copy `assets/` whole (`login.css`, `login.js`, `fonts/`, `img/` and the scene). Then change, in this order:

1. The colour list at the top of the scene (`:root`). Take the colours from the brand or the photo.
2. The greeting, the organisation's name and the title of the page.
3. The object. The lamp can become a doorbell, a window blind or a key in a lock; keep the rule "one natural action switches the place on". The helper photo is `img/helper.webp`; the sample person is AI-made. The pusher is drawn in 3D: change his skin, shirt, trousers, shoes and hair in `LOOK`, and keep the two `three` files beside the page. What makes him work is weight: feet planted, body leaning, the form starting to move only when he does.
4. Boxes. Keep a visible label on each one, and the right `autocomplete` value so password managers work: `username`, `current-password`, `new-password`, `one-time-code`.

The finished page should not be recognisable as the sample: new object or person, new palette, new words.

## 4. Connect it

The page does not check passwords. A developer sets `window.signIn` (shown at the top of `login.js`) to call their own service or a sign-in provider. Say this plainly when handing over. Never put real passwords, keys or a list of users in the page, and serve it over https only.

## 5. Non-negotiables

- The form can be reached without playing: `lamp` has "Go straight to the form", and the cord works by tap, drag and keyboard.
- Movement is under 2 seconds and happens once. `pusher` takes about 5, so its boxes can be typed in while it moves; never lock them. Returning visitors who are in a hurry should be able to start typing at once.
- Mistakes are explained next to the box, in words, never by colour or shaking alone.
- With "reduce motion" on, the lamp is already lit and nobody walks; the pusher is already leaning. The files do this already; keep it.
- Never copy another company's login page or imitate its branding. That is how people get tricked.

## 6. Check

Open it at 390 by 844 and 1280 by 720. Try: empty form, wrong email, a password shown and hidden, the Tab key from top to bottom, the phone keyboard covering half the screen, text enlarged to 200%. Then deliver the folder or a published page, with one line on why this scene fits.
