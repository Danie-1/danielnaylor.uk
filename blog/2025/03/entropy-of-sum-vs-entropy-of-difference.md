---
title: Comparing $\ent[A + A']$ and $\ent[A - A']$
summary: Suppose $A$ is an integer valued random variable, and $A'$ is an
    identically distributed independent copy of $A$. Can we have $\ent[A + A'] >
    \ent[A - A']$? Can we have $\ent[A + A'] < \ent[A - A']$?
published: 2025/03/06
tags: maths, additive, combinatorics, entropy
---

<div style="display: none;" class="arithmatex">
\[
\newcommand\ent{\mathbf{H}}
\]
</div>

In a [Part III](https://www.maths.cam.ac.uk/postgrad/part-iii/prospective.html)
course that I have been studying this term (Entropy Methods in Combinatorics),
one of the questions on the sheet asked the following question:

> Suppose $A$ is an integer valued random variable, and $A'$ is an
    identically distributed independent copy of $A$. Can we have $\ent[A + A'] >
    \ent[A - A']$? Can we have $\ent[A + A'] < \ent[A - A']$?

Both are possible. Finding an example where $\ent[A - A'] > \ent[A + A']$ turns
out to not be very hard. In fact, it seems to be the case that a "typical"
choice of random variable $A$ will satisfy this inequality.

<br>
It is a bit harder to find a random variable $A$ satisfying $\ent[A - A'] <
\ent[A + A']$.

It turns out that they do exist, and in fact there exists an example with $A$
being uniformly distributed: one such example is to have $A$ be uniformly
distributed on $\{0, 1, 3, 4, 5, 6, 7, 8, 11\}$ (in this case we get $\ent[A -
A'] \approx 4.168$ and $\ent[A + A'] \approx 4.167$).

I tried to find the smallest $n$ such that we can find a random variable $A$
taking values in $\{0, ..., n\}$ which satisfies the above inequality, and the
best that I managed to find was for $n = 5$, and letting $A$ be distributed as
follows:

\[
  \Pbb(A = k)
  = \begin{cases}
    \frac{1}{4}
    & k = 0 \\
    \frac{1}{4}
    & k = 1 \\
    0
    & k = 2 \\
    \frac{1}{20}
    & k = 3 \\
    \frac{3}{10}
    & k = 4 \\
    \frac{3}{20}
    & k = 5 \\
    0
    & k > 5, k < 0
  \end{cases}
\]

In this case, we get $\ent[A - A'] \approx 3.142$ and $\ent[A + A'] \approx
3.147$.

I found these examples by using a script similar to the one provided below
(and some amounts of adjusting the parameters at the bottom).

```python
--8<-- "blog/2025/03/entropy_example_finding_script.py"
```
