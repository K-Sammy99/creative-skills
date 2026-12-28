---
name: punchline-promo
description: Makes short promotional videos built on one reversal - a confident setup, a close-up, then a sudden failure or surprise, a hard cut to black at the best frame, deadpan credits, and a clear product message. Use for funny ads, social clips, launch teasers, "Directed by" style meme edits, fail edits, bloopers, or a professional promo that needs a hook, whether from the person's own footage or animated from scratch. Works for any product, service, event or team.
---

# Punchline Promo

The joke is not the failure. It is the **cut**: the picture leaves at the most awkward frame, and the calm credits let the viewer finish the scene in their head. The promotion works when the failure is the exact problem the product solves.

## 1. Find the reversal

Write one sentence: "Someone is sure that ___, and then ___." Three routes:

| Tone | The reversal | Then the message |
|---|---|---|
| **Funny** | doing it without the product goes wrong | "Next time, use ___" |
| **Professional** | everyone expects failure, and it calmly works | the result, then the name |
| **Warm** | the expert fails, the beginner succeeds | "Anyone can" |

Examples: a baker lifts a perfect cake out of a cheap box (cut as the base gives way) for packaging; a presenter clicks to slide one with total calm (cut as 47 tabs appear) for a slide tool; a nervous owner opens the shop on launch morning and there is a queue (professional version) for an agency.

Nobody should look hurt, and the joke should fall on a situation or on the person who agreed to it, never on a customer or a bystander. For health, finance, safety or bad news, use the professional route.

## 2. Shape

| Time | Shot | Purpose |
|---|---|---|
| 0 to 2 s | wide, camera moving into place | where are we, who is confident |
| 2 to 3.3 s | close-up: a look, sunglasses, a nod | raise the confidence |
| 3.3 to 5.9 s | wide again, the attempt, the first sign of trouble | dread |
| cut | black, on the frame **before** the consequence | the laugh |
| + 0.4 s | silence, then a light bouncy tune | timing |
| 2 to 3 cards | small white serif on black, 1.6 to 2.6 s each | deadpan |
| last 4 to 5 s | bright end card | name, one line, where to get it |

Total 12 to 20 s, vertical for social, wide for a site or event screen. One caption at the top states the confident claim ("Launch day. Nothing can go wrong.").

## 3. Credits

First cards are the joke, and name ideas rather than real people: "Directed by OVERCONFIDENCE", "Written by NOBODY". Then real credits by role: the person who had the idea and approved it is creator or director; whoever wrote, animated, edited or scored it gets that role; tools come last. Do not use real directors' names, or a TV show's theme tune.

## 4. Make it

**From the person's footage.** Ask for the clip if it is not attached. Look at frames every 0.1 s around the fail to pick the cut. Write a plan file (all fields are explained at the top of the script), then:

```
python scripts/soundtrack.py comic music.wav --seconds 19.6 --hits 5.9
python scripts/make_promo.py plan.json promo.mp4
```

`--hits` is the cut time: tension builds to it, then silence, then the tune. Set `--seconds` to the total the second script prints.

**From nothing.** Animate a simple scene as a web page with `window.DURATION` and `window.seek(t)`, film it with `scripts/film.py`, and use that clip. `assets/example-scene.html` shows the level needed: one character, one prop, one surprise. Expressions matter more than detail.

**Filming it themselves.** Give a shot list: phone upright, three takes of the wide, one close-up, hold two seconds after the fail, bright light, no music in the room.

## 5. Check

- Watch the cut frame by frame. If the consequence is visible, cut earlier; if the trouble is not visible, cut later. Try two versions 0.15 s apart.
- With the sound off, is it still clear and funny?
- Does the last card say what the product is, in words a stranger understands?
- Everyone shown has agreed, footage and music are owned or licensed, and claims are true.
