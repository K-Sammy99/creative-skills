#!/usr/bin/env python3
"""Check a question set for giveaways, broken keys, wrong sums and unsupported quotes.

JSON: {"title": "...", "questions": [
  {"type": "mcq", "q": "...", "options": ["...", "..."], "answer": 0,
   "why": "...", "source": "page, link or 'common knowledge'",
   "quote": "exact words from the source (optional)",
   "calc": {"expr": "0.15*240", "equals": 36} (optional)}]}
`answer` is an option's position counting from 0; a list for "multi"; true/false for "tf"; text otherwise.
Usage: check_questions.py quiz.json [--source text.txt] [--fix out.json]
Exit code 1 if there are errors.
"""
import argparse, ast, collections, copy, json, math, operator, random, re, sys

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
       ast.Mod: operator.mod, ast.FloorDiv: operator.floordiv, ast.USub: operator.neg, ast.UAdd: operator.pos}
FUN = {"sqrt": math.sqrt, "round": round, "abs": abs, "min": min, "max": max}
ABSOLUTE = re.compile(r"\b(always|never|only|every|all|none|completely|impossible)\b", re.I)
STOP = set("the a an of to in is are was were and or for with that this which what when how why who from by on at as it its be can does do did has have most best your you their they them one two".split())


def calc(expr):
    """Arithmetic only. Nothing else in the file is ever executed."""
    def ev(n):
        if isinstance(n, ast.Expression): return ev(n.body)
        if isinstance(n, ast.Constant) and type(n.value) in (int, float): return n.value
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS: return OPS[type(n.op)](ev(n.operand))
        if isinstance(n, ast.BinOp):
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Pow):
                if abs(b) > 100 or abs(a) > 1e6: raise ValueError("power too large")
                return a ** b
            if type(n.op) in OPS: return OPS[type(n.op)](a, b)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in FUN and not n.keywords:
            return FUN[n.func.id](*[ev(x) for x in n.args])
        raise ValueError("only arithmetic is allowed")
    return ev(ast.parse(expr, mode="eval"))


def norm(s): return re.sub(r"\W+", " ", str(s).lower()).strip()
def words(s): return {w for w in norm(s).split() if len(w) > 3 and w not in STOP}


def check(quiz, source=None):
    out = []
    def add(level, i, msg): out.append((level, i, msg))
    qs, seen, spots, tfs, longest, n_mcq = quiz.get("questions") or [], {}, [], [], 0, 0
    if not qs: add("ERROR", 0, "no questions found")
    for i, q in enumerate(qs, 1):
        text, kind, opts, ans = q.get("q", ""), q.get("type", "mcq"), q.get("options") or [], q.get("answer")
        if not text.strip(): add("ERROR", i, "question text is empty")
        if norm(text) in seen: add("ERROR", i, f"same question as {seen[norm(text)]}")
        seen.setdefault(norm(text), i)
        if ans is None or ans == "" or ans == []: add("ERROR", i, "no answer given")
        if not q.get("why"): add("WARN", i, "no explanation")
        if not q.get("source"): add("WARN", i, "no source: confirm the fact and record where")
        if re.search(r"\b(not|except)\b", text): add("WARN", i, "negative wording: put NOT or EXCEPT in capitals, or rephrase")
        if source is not None and q.get("quote") and norm(q["quote"]) not in norm(source):
            add("ERROR", i, "quote is not in the source")
        if source is not None and not q.get("quote"): add("WARN", i, "no supporting quote from the source")
        if q.get("calc"):
            try:
                got = calc(str(q["calc"]["expr"]))
                if not math.isclose(got, float(q["calc"]["equals"]), rel_tol=1e-6, abs_tol=1e-6):
                    add("ERROR", i, f"sum is wrong: {q['calc']['expr']} = {got:g}, not {q['calc']['equals']}")
            except Exception as e: add("ERROR", i, f"could not work out the sum ({e})")
        if kind == "tf":
            if isinstance(ans, bool): tfs.append(ans)
            else: add("ERROR", i, "true/false answer must be true or false")
        if kind in ("mcq", "multi"):
            keys = ans if isinstance(ans, list) else [ans]
            if len(opts) < 2: add("ERROR", i, "needs at least two options"); continue
            if any(type(k) is not int or not 0 <= k < len(opts) for k in keys): add("ERROR", i, "answer does not point to an option"); continue
            if len({norm(o) or str(o) for o in opts}) < len(opts): add("ERROR", i, "two options are the same")
            if any(re.search(r"\b(all|none) of (the above|these)\b", str(o), re.I) for o in opts): add("WARN", i, "uses all/none of the above")
            if kind == "multi": continue
            right, wrong = str(opts[ans]), [str(o) for j, o in enumerate(opts) if j != ans]
            n_mcq += 1; spots.append((ans, len(opts)))
            top = max(map(len, wrong)); avg = sum(map(len, wrong)) / len(wrong)
            if len(right) > top: longest += 1
            if len(right) > 12 and len(right) > 1.4 * avg and len(right) > top: add("WARN", i, "right answer is clearly the longest")
            if len(right) > 5 and len(right) < 0.6 * min(map(len, wrong)): add("WARN", i, "right answer is clearly the shortest")
            echo = (words(right) & words(text)) - set().union(*[words(o) for o in wrong])
            if echo: add("WARN", i, "only the right answer repeats a word from the question: " + ", ".join(sorted(echo)))
            if sum(bool(ABSOLUTE.search(o)) for o in wrong) >= 2 and not ABSOLUTE.search(right): add("WARN", i, "wrong options are given away by words like always/never")
    if n_mcq >= 5 and longest / n_mcq > 0.5: add("WARN", 0, f"right answer is the longest in {longest} of {n_mcq}")
    if len(spots) >= 5:
        count = collections.Counter(s for s, _ in spots); most = max(o for _, o in spots)
        if max(count.values()) > math.ceil(len(spots) / most) + 1:
            add("WARN", 0, "answers bunch up: " + ", ".join(f"{chr(65+k)}={count.get(k,0)}" for k in range(most)))
        run = best = 1
        for a, b in zip(spots, spots[1:]):
            run = run + 1 if a[0] == b[0] else 1; best = max(best, run)
        if best >= 4: add("WARN", 0, f"same letter {best} times in a row")
    if len(tfs) >= 4 and not 0.3 <= sum(tfs) / len(tfs) <= 0.7: add("WARN", 0, f"true/false is unbalanced: {sum(tfs)} true of {len(tfs)}")
    return out


def ordered(opts):
    """Lists of numbers, years or amounts should stay in order."""
    v = [re.match(r"^\W*(-?\d[\d,]*\.?\d*)", str(o)) for o in opts]
    if not all(v): return False
    v = [float(m.group(1).replace(",", "")) for m in v]
    return len(set(v)) == len(v) and v in (sorted(v), sorted(v, reverse=True))


def fix(quiz, seed=7):
    quiz, rng, used, last = copy.deepcopy(quiz), random.Random(seed), collections.Counter(), None
    movable = []
    for q in quiz.get("questions", []):
        o, a = q.get("options") or [], q.get("answer")
        if q.get("type", "mcq") != "mcq" or type(a) is not int or not 0 <= a < len(o): continue
        fixed = ordered(o) or any(re.search(r"\b(above|these|both)\b", str(x), re.I) for x in o)
        if fixed: used[a] += 1
        else: movable.append(q)
    for q in movable:
        o, a = q["options"], q["answer"]
        spots = list(range(len(o))); rng.shuffle(spots)
        spot = min(spots, key=lambda s: (used[s], s == last))
        rest = [x for j, x in enumerate(o) if j != a]; rng.shuffle(rest)
        rest.insert(spot, o[a]); q["options"], q["answer"] = rest, spot
        used[spot] += 1; last = spot
    return quiz


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("quiz"); p.add_argument("--source"); p.add_argument("--fix")
    a = p.parse_args()
    quiz = json.load(open(a.quiz, encoding="utf-8"))
    src = open(a.source, encoding="utf-8").read() if a.source else None
    if a.fix:
        quiz = fix(quiz); json.dump(quiz, open(a.fix, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
        print(f"Wrote {a.fix} with answer positions rebalanced. Checking that copy:")
    found = check(quiz, src)
    for level, i, msg in found: print(f"{level:5} {'set' if not i else 'Q'+str(i)}: {msg}")
    errors = sum(f[0] == "ERROR" for f in found)
    print(f"{len(quiz.get('questions') or [])} questions, {errors} errors, {len(found)-errors} warnings. Facts still need checking against a source.")
    sys.exit(bool(errors))


if __name__ == "__main__": main()
