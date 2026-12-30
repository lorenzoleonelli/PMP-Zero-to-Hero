"""Builds the mock exam chapters from _editorial/mock/*.txt.

In the sources the correct option is marked "+"; this script shuffles the
options (same order on every run) and writes the matching answer key, so the
two cannot drift apart. Run build.py afterwards.
"""
import random
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "PART6 - MOCK EXAM"
LETTERS = "ABCDE"
MATCH = "PQRS"
DOMAIN = {"1": "People", "2": "Process", "3": "Business Environment"}
APPROACH = {"P": "Predictive", "A": "Agile", "H": "Hybrid"}


def parse(path):
    items, case = [], None
    for raw in re.split(r"^(?=@@)", path.read_text(encoding="utf-8"), flags=re.M):
        lines = [l.rstrip() for l in raw.strip().splitlines() if l.strip()]
        if not lines:
            continue
        head = lines[0][2:].strip()
        if head == "case":
            case = {"text": " ".join(lines[1:]), "questions": []}
            items.append(case)
            continue
        if head == "end":
            case = None
            continue
        task, approach = head.split()
        q = {"task": task, "approach": approach, "kind": "single",
             "stem": [], "table": [], "right": [], "wrong": [], "pairs": [], "why": ""}
        for line in lines[1:]:
            if line.startswith("+ "):
                q["right"].append(line[2:])
            elif line.startswith("- "):
                q["wrong"].append(line[2:])
            elif line.startswith("= "):
                q["why"] = line[2:]
            elif line.startswith("m "):
                q["pairs"].append([p.strip() for p in line[2:].split("|")])
            elif line.startswith("|"):
                q["table"].append(line)
            else:
                word = line.split()[0]
                if word in ("match", "graphic", "choose2"):
                    q["kind"] = word
                    line = line[len(word) + 1:]
                q["stem"].append(line)
        where = f"{path.name}: {' '.join(q['stem'])[:60]}"
        assert q["why"], where
        if q["kind"] == "match":
            assert len(q["pairs"]) == 4, where
        else:
            want = (2, 3) if q["kind"] == "choose2" else (1, 3)
            assert (len(q["right"]), len(q["wrong"])) == want, where
        (case["questions"] if case else items).append(q)
    return items


def order(items):
    """Mixes a section; a case set stays together."""
    rng = random.Random(2026)
    rng.shuffle(items)
    return items


def render(q, number, letters_used):
    """Returns (question markdown, answer markdown)."""
    rng = random.Random(1000 + number)
    out = [f"**Question {number}.** " + " ".join(q["stem"]), ""]
    if q["table"]:
        out += q["table"] + [""]
    if q["kind"] == "match":
        rights = [p[1] for p in q["pairs"]]
        shuffled = rights[:]
        while shuffled == rights:
            rng.shuffle(shuffled)
        out += ["| Item | Choice |", "|---|---|"]
        out += [f"| {i}. {p[0]} | {MATCH[i - 1]}. {shuffled[i - 1]} |"
                for i, p in enumerate(q["pairs"], 1)]
        key = ", ".join(f"{i}-{MATCH[shuffled.index(p[1])]}" for i, p in enumerate(q["pairs"], 1))
    else:
        options = q["right"] + q["wrong"]
        if q["kind"] == "choose2":
            rng.shuffle(options)
        else:
            # keep the correct letter evenly spread: take the least used so far
            target = min(range(4), key=lambda i: (letters_used[i], rng.random()))
            letters_used[target] += 1
            options = q["wrong"][:]
            rng.shuffle(options)
            options.insert(target, q["right"][0])
        out += [f"- {LETTERS[i]}. {o}" for i, o in enumerate(options)]
        key = " and ".join(sorted(LETTERS[options.index(r)] for r in q["right"]))
    answer = (f"**{number}: {key}.** {q['why']} "
              f"*({DOMAIN[q['task'][0]]}, Task {q['task'].split('.')[1]}; {APPROACH[q['approach']]})*")
    return "\n".join(out), answer


def page(title, subtitle, body):
    return f"{{{{banner}}}}\n\n# {title}\n\n{subtitle}\n\n---\n\n{body}\n\n{{{{nav}}}}\n"


def main():
    OUT.mkdir(exist_ok=True)
    number = 0
    domains, approaches, tasks = Counter(), Counter(), set()
    by_domain = {d: [] for d in DOMAIN}
    ranges = []
    letters_used = [0, 0, 0, 0]
    for section in (1, 2, 3):
        items = order(parse(ROOT / "_editorial" / "mock" / f"part{section}.txt"))
        first = number + 1
        questions, answers = [], []
        for item in items:
            group = item.get("questions", [item])
            if "questions" in item:
                questions.append(f"### Case set (questions {number + 1} to {number + len(group)})\n\n*{item['text']}*")
            for q in group:
                number += 1
                text, answer = render(q, number, letters_used)
                questions.append(text)
                answers.append(answer)
                domains[q["task"][0]] += 1
                approaches[q["approach"]] += 1
                tasks.add(q["task"])
                by_domain[q["task"][0]].append(number)
        span = f"{first} to {number}"
        ranges.append(span)
        assert span == ["1 to 60", "61 to 120", "121 to 180"][section - 1], (section, span)
        (OUT / f"Chapter{section + 1}_ Questions {span}.md").write_text(
            page(f"Questions {span}", f"**Mock exam, section {section}** | Time allowed: 80 minutes. "
                 "Choose one answer unless the question says otherwise.", "\n\n".join(questions)), encoding="utf-8")
        (OUT / f"Chapter{section + 4}_ Answers {span}.md").write_text(
            page(f"Answers {span}", f"**Mock exam, section {section}** | Open only after finishing the section.",
                 "\n\n".join(answers)), encoding="utf-8")

    sheet = "\n".join(f"| {DOMAIN[d]} | {len(n)} | {', '.join(map(str, n))} | |" for d, n in by_domain.items())
    body = f"""## How to sit it

This is a full-length rehearsal: 180 original questions in 240 minutes, in three sections of 60.

1. Sit it in one day, in a quiet place, without notes. A calculator is allowed for practice.
2. Allow 80 minutes a section. Take a short break between sections and do not go back.
3. Write your answers on paper. Flag the ones you are unsure of.
4. Mark only when all three sections are done.

The questions follow the outline's domain weights and mix predictive, agile and hybrid situations. The real exam also has interactive question types that paper cannot reproduce.

## Score sheet

| Domain | Questions | Question numbers | Correct |
|---|---|---|---|
{sheet}
| **Total** | **180** | | |

A multiple-response or matching question counts only if every part is right.

## Reading your result

This score does not predict your exam result: PMI does not publish a pass percentage, and these questions have not been statistically calibrated. Use it to find weak areas. Each answer names its domain and task, so go back to those chapters. As a study rule of thumb, aim for about three quarters or better in **every** domain on your first sitting, and check that your flagged guesses are not carrying the score."""
    (OUT / "Chapter1_ Instructions and score sheet.md").write_text(
        page("Instructions and Score Sheet", "**Mock exam** | 180 questions, 240 minutes", body), encoding="utf-8")

    print("questions", number, dict(domains), dict(approaches), "tasks", len(tasks), "letters", letters_used)


if __name__ == "__main__":
    main()
