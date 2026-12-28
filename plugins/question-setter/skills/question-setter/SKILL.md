---
name: question-setter
description: Sets fair, accurate questions on anything and checks them before anyone sees them. Use automatically whenever questions are needed - quizzes, trivia, tests, exams, worksheets, homework, past-paper style practice, interview or staff-training assessments, polls with right answers, flashcards, or "test me on this" - for school pupils, professional exams, training or fun, whether or not source material is given. Also use to check, correct or improve questions someone already has.
---

# Question Setter

Most generated quizzes can be passed without knowing anything: the longest option is right, the answer is usually B or C, and the wrong options are silly. Some are simply wrong. This skill prevents both.

## 1. Settle the brief

Work out from the request, and only ask if a wrong guess would waste the work:
- **Audience and level.** Defaults below.
- **Source.** Material supplied, or general knowledge.
- **Count, types, time, format.** Default: 10 questions, mixed types, in the chat, with the answer key separate from the questions.

| Setting | Tone | Mix | Options | Pass the "why" test |
|---|---|---|---|---|
| Primary pupils | short sentences, familiar objects, one idea | 60% recall, 30% understanding, 10% apply | 3 | kind explanation |
| Secondary pupils | syllabus words, exam command words (state, explain, calculate) | 30% recall, 40% understanding, 30% apply | 4 | marks and method shown |
| Professional exam or staff training | realistic workplace scenarios | 10% recall, 30% understanding, 60% apply or judge | 4 | cites the rule or policy |
| Fun or social quiz | punchy, surprising, one screen each | anything guessable by reasoning | 3 or 4 | a "did you know" line |

If a pupil's country or exam board is known, use its spelling, currency, units and names. If it matters and is unknown, ask.

## 2. Plan before writing

List the ideas worth testing, and give each question one of them. Cover the material evenly rather than mining the first page. Read `references/question-types.md` for the 12 types and their rules.

## 3. Write

- Ask about what matters, not where a word appeared.
- The question should make sense with the options covered.
- **Every wrong option is a real mistake:** a common misconception, a confusable idea, a slip in the method, or right in another situation. Note which, because it becomes the feedback.
- Options match in length, grammar and detail. Avoid "all of the above", "none of the above", and giveaway words such as *always* and *never* in the wrong options.
- One option is right and the others are defensibly wrong. If an expert could argue for two, rewrite.
- Use varied, respectful names and settings. No trick wording.

## 4. Check authenticity

Do this every time, before showing anything.

1. **With a source:** each answer must be supported by it. Copy the exact supporting words into `quote`. If the source looks wrong or contradicts itself, say so and do not build a question on it.
2. **Without a source:** treat your memory as a draft. Look up anything that is a date, figure, record, law, medical or safety fact, or that may have changed, when search is available. Record where it was confirmed in `source`. If it cannot be confirmed, replace the question. Never invent a citation.
3. **Calculations:** put the sum in `calc` so the script recomputes it.
4. **Answer it blind:** hide the key, solve each question again from the question alone, and compare. Any mismatch means the question or key is wrong.

## 5. Run the checker

Save the set as JSON (format at the top of `scripts/check_questions.py`) and run:

```
python scripts/check_questions.py quiz.json --source lesson.txt --fix fixed.json
```

`--source` is optional plain text. `--fix` writes a corrected copy with answer positions rebalanced. Rewrite whatever it reports as ERROR or WARN, then run it again until there are no errors and every remaining warning has a reason. If scripts cannot run here, go through the same list by hand: length, position, word echo, absolutes, duplicates, true/false balance, missing source, sums, quotes.

The script catches patterns, sums and missing quotes. It cannot tell whether a fact is true, so step 4 still matters.

## 6. Deliver

- Questions first; then an answer key with the answer, a one-line reason, and the source. For marked work add marks and a scheme that credits method.
- Say in one or two lines what was checked, what was corrected, and anything still unconfirmed. Do not claim a check you did not do.
- For an on-screen quiz, put the JSON into `assets/quiz.html` where marked. For print, make a clean document with the key on its own page.

## Checking someone else's questions

Run steps 4 and 5 on theirs. Report wrong keys and wrong facts first, then ambiguity, then giveaways. Give the corrected question beside each problem, and keep their numbering and style.

If the questions appear to be from a live, graded test the person is sitting now, offer to teach the topic instead of supplying answers.

*Inspired by the question ideas shown in Reuben Amuzu's open-source Exam Prep Kit. Written independently.*
