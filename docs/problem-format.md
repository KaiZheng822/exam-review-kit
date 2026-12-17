# Problem file format

Plain UTF-8 text in `courses/<CODE>/problems/*.txt` (practice) or `courses/<CODE>/exams/*.txt` (past exams). Files are read in alphabetical order, so prefix them (`A-limits.txt`, `B-derivatives.txt`).

```
### <key> | <topic title> | <where in course> | <how finals test it>
=== <id> | <level 1-4> | <source> | <cross-reference or marks>
Q:
<question: Markdown + $inline$ and $$display$$ math>
A:
<one-line final answer>
S:
<full worked solution>
```

- `###` starts a topic; every `===` block below it belongs to it. All fields after the title are optional (`### B | Integrals | |` is fine).
- `===` starts a problem. Fields are separated by `|`; empty fields are allowed (`=== 3 | | | 10 marks` for an exam question).
- `Q:`, `A:`, `S:` must be alone on their line. `A:` and `S:` are optional (an exam question with no known answer just has `Q:`).
- Lines starting with `#` outside a block are comments.

## Writing inside Q / A / S

- Pandoc Markdown with `$...$` and `$$...$$` math, rendered by KaTeX: `\frac`, `\dfrac`, `\vec`, `\begin{pmatrix}`, `\begin{aligned}` all work.
- Start each solution step with a bold step name, e.g. `**Substitute.** …`; each one becomes its own paragraph.
- Mark checks with ✓ and traps with `*Common mistake:* …`.
- Figures: `![](fig/area.png){width=40%}`, path relative to the course folder.
- Lines starting with `(a)`, `(b)` stay as text (fancy lists are off), so multi-part questions read naturally.
- A literal dollar sign is `\$`.

## Example

```
### B | Definite integrals and area | Week 6 · §5.2–5.5 | a 10-mark area question most years
=== B3 | 3 | Final 2024 Q5 style | Knowledge §4
Q:
Find the area of the region between $y = x$ and $y = x^2$.
A:
$\tfrac16$
S:
**Intersections.** $x = x^2 \Rightarrow x = 0, 1$.
**Which is on top?** At $x = \tfrac12$: $\tfrac12 > \tfrac14$, so $y = x$.
**Integrate.**
$$A = \int_0^1 (x - x^2)\,dx = \tfrac16.$$
```
