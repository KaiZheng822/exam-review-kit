# Scope rule (strict)

Booklets that drill a topic the exam won't test waste the student's last days. This rule decides what goes in, for every workflow in this kit.

## The rule

**The current term's course materials define scope:** the schedule, syllabus, Required pages and videos, tutorials, extras, assignments, review sessions and the formula sheet.

- **Past exams and textbooks are never evidence that a topic is in scope.** A topic that appears only in past exams or the textbook must not go in the booklets.
- **Removed means out.** A topic that this term's pages mark as removed, optional or "not tested" must not go in the booklets.
- **No source, no topic.** Before building, list every topic with its current-term source (page, video or file name). A topic with no source is out.
- **Borderline is labelled.** Anything borderline (marked optional but still taught, or appearing only on the formula sheet) is kept, but labelled as borderline in every booklet that uses it.
- **When unsure, ask first.** Flag the item to the student and do not edit existing files until they decide.

## What past exams are for

Past exams only **set the exam level** and **weight topics that are already in scope**. They never add a topic.

When you retype a past exam (step 7 of [final-review.md](../workflows/final-review.md)), keep an out-of-scope question in the *Questions* PDF so the paper stays faithful, but in the *Answered* PDF replace its solution with a short skip note that says why, for example:

```
=== 6 | | | 12 marks
Q:
Find the surface area of the surface obtained by rotating …
A:
Not in scope this term: skip.
S:
*Skip.* Surface area of revolution is not on this term's schedule or Required pages, so it won't be tested. Left in so the paper matches the original.
```

## The scope table

Make this table before writing anything, show it to the student, and keep it in `courses/<CODE>/scope.md`:

| Topic | Status | Current-term source |
|---|---|---|
| Taylor series | In | Schedule Week 9; Required video "Taylor series 2"; Assignment 4 |
| Ratio test | Borderline | Formula sheet only |
| Surface area of revolution | Out | Week 5 page: "removed this year" |
| Hyperbolic functions | Out | Only in Final 2019 Q3 and textbook §6.9 |

- **In**: at least one current-term source listed.
- **Borderline**: kept and labelled (e.g. a "Borderline: formula sheet only" callout in the knowledge booklet and in the topic header of the problem file).
- **Out**: not in any booklet. Past-exam questions on it get a skip note.

When the student adds to an existing set later, re-check its topics against the table before adding anything.
