---
name: step-teacher
description: Makes short teaching videos with captions and sound, in three looks - a split screen with the speaker below and clear animated cards above (tables, lists, do and don't, folder trees, typed prompts) that arrive as each word is spoken, a level-up film where one thing improves step by step with a counter, and a 3D drive where a street made of blocks becomes a real-looking night city in ten named steps. Checks every fact first, writes the script, and can make a natural voice for free. Use for a tutorial, lesson, explainer, revision or exam video, how-to, training clip, tips video, step-by-step Reel or TikTok, before-and-after improvement, or when someone has a talking clip and wants it to teach better, for teachers, schools, churches, trainers, coaches, health workers and creators.
---

# Step Teacher

People remember what they see and hear **at the same moment**. So each card item appears on the word that names it, one idea is on screen at a time, and the viewer always knows how far they have to go.

## 1. Check that it is true

Do this before anything else, also when the person sends a finished clip.

1. Write down every claim in the clip or script. Listen with a transcription tool; do not guess from the picture. Read any text in the picture too.
2. Check each one against a good source: the textbook or syllabus, an official body, documentation. Two sources for health, law, money and exams.
3. Test the example by hand. Do the numbers, tables and names agree from step to step?
4. Report what was wrong in a line or two and use the corrected script.

AI-made clips often look like teaching but say nothing: scrambled words on the board, or speech that is not real words. If so, keep the picture, drop the sound, and write a true script.

## 2. Choose the look

| Look | Idea behind it | Best for |
|---|---|---|
| `split` | A face to trust, a board to read | Lessons, rules, tools, health advice, sermons in three points, staff training |
| `levels` | People stay to see the last level | Craft, cooking, design, building, editing, revision techniques: anything that visibly improves |

| `drive` | Show the finished thing, drop back to blocks, then earn it step by step: ten steps, ten visible jumps | Ten-step lists about quality: design, film, code, writing, craft, study, business. Course and channel openers |

More matches are in `references/who-needs-what.md`.

## 3. Write it

- One lesson, three steps (five at most), 30 to 60 seconds, 110 to 140 words.
- Hook in the first 2 seconds: the result, not "Hello, today we will".
- One example carried through all the steps. Short sentences a listener can follow once.
- Last step: the whole lesson again in one short list. Then one request, such as "Save this for your exam".

For `drive`: each step is one or two words plus a short plain line. The picture shows a street, so the words carry your subject. The street gains shapes, colour, shadows, surfaces, life, golden light, rain and neon, weight, impact, slow motion, in that order; write steps that match ("Colour" for a first choice, "Impact" for the boldest). If your ten steps fight the picture, use `levels` with your own photos.

Pick the card from the content: `tables` for before and after data, `compare` for do and don't, `list` for steps, `tree` for folders or structure, `prompt` for something to type.

## 4. Get the voice and the word times

**The person's own voice is best.** Film upright, face in the upper middle, a plain wall, a quiet room. Then type the words, one sentence a line with `---` where a new step starts:

`python scripts/voice.py --own talk.mp4 script.txt words.json --start 0.4 --end 38.2`

Times are spread by word length, so check three words and split the clip if they drift. A transcription tool that gives word times is better; save them in the same form.

**No voice?** `python scripts/voice.py script.txt voice.wav --voice 16` makes one for free, offline, with word times. For `drive` and other films with fixed scenes, start a line with the second it belongs to (`@5.7 Real shapes.`) and name each step as it lands: the ear confirms the jump the eye just saw. Say in the credits that the voice is computer-made. With a clip of someone else's mouth moving, keep the picture small and never use it to put words in a real person's mouth.

## 5. Make it

1. Write the project file: `examples/` has one per look, every field is in `references/project-file.md`.
2. `python scripts/render.py project.json --check`
3. `python scripts/render.py project.json look.jpg --stills 1,6,12,20,30` and open the picture.
4. `python scripts/render.py project.json film.mp4`

Read every NOTE it prints.

An item with `"at": "becomes"` arrives when that word is spoken in its step.

## 6. Check

- Sound off: can the lesson be understood? Picture off: can it be followed?
- Read every word on every card aloud. Spelling mistakes in a lesson are taught too.
- Nothing important in the bottom fifth or the right edge, where the app puts its buttons.
- The person shown agreed. For children, a parent agreed.

Hand over the film, the list of facts with their sources, and a caption.
