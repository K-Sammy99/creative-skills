---
name: skit-cuts
description: Edits people's own phone clips into short comedy skits with sound for TikTok, Reels, Shorts and status, in two formats - "later" (what they expected, a time card, what really happened) and "spoken" (words light up as they are said, then a hard cut to the reaction). Writes the joke, shot list and captions too. Use for a funny video, skit, relatable or couple or family video, reaction edit, before-and-after gag, "a few moments later" style cut, talking-head captions, or a light brand joke, for creators, shops, schools, offices or teams. For fail clips that end in credits use punchline-promo instead.
---

# Skit Cuts

Both formats joke the same way: **the viewer is given a picture of what will happen, and the cut takes it away.** Nobody explains it. The face does the work, so real people and real clips matter more than effects.

## 1. Pick the format

| Format | The joke is | Needs | Length |
|---|---|---|---|
| `later` | Time. Confidence, a card, the result | Two clips of the same people in the same place. Four for side by side | 8 to 15 s |
| `spoken` | Words. Someone says something, someone else hears it | One talking clip, one silent reaction | 6 to 15 s |

`later` side by side (`"layout": "duo"`) suits friends, couples, parent and child, boss and worker: two people reacting to one thing at the same moment.

Who uses it: creators and families; small shops ("I'll just look around" / four bags later); schools and student groups (exam week); offices (the quick meeting / three hours later); churches and youth groups (fast before lunch); gyms, salons, drivers. It suits a brand when **the customer's everyday problem is the joke**. It does not suit health scares, money trouble, accidents or grief.

## 2. Write it

Fill one line: "They think ___. The card says ___. Then ___."

- Make the first half completely sincere. If they act funny early, nothing is left for the cut.
- Be exact. "Four minutes later" beats "later". The more precise the time, the bigger the laugh.
- The after shot has the same framing, light and clothes. One thing has changed.
- The reaction is still. Hold one beat longer than feels right, then cut while it is still funny.
- For `spoken`: one short line at a time. The turn comes on the last words.
- Aim the joke at the situation or at yourself. Not at looks, accents, faith, tribe, poverty or anyone who did not agree to be in it.

Write your own line and your own card. Famous time cards, cartoon pictures, voices and TV themes belong to someone else, so the card here is drawn fresh and says what you type.

## 3. Shot list to send the person

1. Phone upright, on something steady, at eye level, window in front of you.
2. Before: 3 to 6 seconds. Say the confident line. Stop. Do not smile at the end.
3. Do not move the phone. Change the one thing.
4. After: 4 seconds, silent, look at the camera or at each other.
5. Record in a quiet room and leave music off. Everyone in it agrees to it being posted.

## 4. Make it

`later`
```json
{ "look": "later", "media": ["before.mp4", "after.mp4"], "card": "Four minutes later",
  "caption_before": "I’ll do it in one trip.", "caption_after": "It was not one trip.",
  "end": {"name": "Shop name", "line": "Trolleys are free.", "link": "shop.example"} }
```
`spoken`
```json
{ "look": "spoken", "media": ["talk.mp4", "reaction.mp4"], "reaction": "…",
  "words": [ {"text": "It’s only a few books", "at": 0.2, "to": 1.4}, {"text": "I can see perfectly fine", "at": 1.5, "to": 2.8} ] }
```

Get the times in `words` by listening, from a transcript with timings, or by asking the person. If you cannot hear the clip, say so and ask for the words and rough times. Do not guess what someone said.

`python scripts/render.py project.json look.jpg --stills 1,3,5,7`, then `python scripts/render.py project.json skit.mp4`. The clips keep their own voices, and there is no music unless `"music"` asks for it. Every field is in `references/project-file.md`.

## 5. Check

- Understandable with the sound off, from captions and faces.
- The cut lands on the end of the confident line. Try 0.2 s earlier and keep the funnier one.
- Captions match what is said and do not cover a face.
- The brand appears after the laugh and never before it. For a private skit leave `end` out.
- Someone who was not there laughs, or at least says "that's us".

By hand in CapCut: two clips, a 1.5 s card between them with one sound, automatic captions with word highlight, hard cuts only.
