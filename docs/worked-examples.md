# Worked examples: show the full process

Booklets are for a student who is seeing an idea for the first time, often the night before the exam. A worked example that jumps steps teaches nothing; it only shows that the answer exists. This rule applies to every worked example and every solution, in the knowledge booklet, the answers booklet and the answered past exams.

## Every example has these parts, in this order

1. **The exact question.** State it in full before solving, copied from its source (assignment, past exam, textbook) with all its numbers and conditions. Never "as in Q3" or a paraphrase.
2. **Which result or method applies, and why.** Name the known result or method, then say how to recognise it from the question ("the terms have $n!$ in them, so try the ratio test"). This is the step students most need and most often miss.
3. **Every step.** Each line of algebra and calculus written out: substitutions, simplifications, limits, integrals, sign changes. No "it can be shown", no "simplifying gives" over three hidden steps. If you would do it on scrap paper, write it.
4. **The final answer**, clearly marked.
5. **A one-line check**: units, sign, a special case, a numeric check, or plugging back in.

## What "compact" means

"Compact" means compact in **content**: no padding, no repeating the same explanation, no filler prose. It never means skipped steps or squeezed layout.

If an example is too long, **cut examples, not steps**. Fewer fully worked examples beat many half-worked ones.

## Notation

Define every piece of notation at its first use, even when it feels standard: binomial coefficients $\binom{n}{k}$, $n!$, $\sum$ limits, $\vec r\,'(t)$, the instructor's own symbols. One short clause is enough: "$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$, the number of ways to choose $k$ items from $n$".

## Example

Not this:

> $\sum \frac{2^n}{n!}$ converges by the ratio test.

This:

> **Question.** Does $\displaystyle\sum_{n=0}^{\infty} \frac{2^n}{n!}$ converge or diverge? ($n! = 1\cdot2\cdots n$, with $0! = 1$.)
>
> **Which test, and why.** The terms contain $n!$ and a power $2^n$. Factorials and powers simplify nicely in a ratio $a_{n+1}/a_n$, so use the **ratio test**: if $L = \lim_{n\to\infty} \left|\frac{a_{n+1}}{a_n}\right| < 1$, the series converges.
>
> **Write $a_n$ and $a_{n+1}$.** $a_n = \dfrac{2^n}{n!}$, $a_{n+1} = \dfrac{2^{n+1}}{(n+1)!}$.
>
> **Form the ratio.** $\dfrac{a_{n+1}}{a_n} = \dfrac{2^{n+1}}{(n+1)!}\cdot\dfrac{n!}{2^n}$.
>
> **Simplify.** $\dfrac{2^{n+1}}{2^n} = 2$ and $\dfrac{n!}{(n+1)!} = \dfrac{n!}{(n+1)\,n!} = \dfrac{1}{n+1}$, so $\dfrac{a_{n+1}}{a_n} = \dfrac{2}{n+1}$.
>
> **Take the limit.** $L = \lim_{n\to\infty} \dfrac{2}{n+1} = 0$.
>
> **Conclude.** $L = 0 < 1$, so the series **converges**.
>
> **Check ✓** This is the Maclaurin series of $e^x$ at $x = 2$, which equals $e^2$, a finite number.
