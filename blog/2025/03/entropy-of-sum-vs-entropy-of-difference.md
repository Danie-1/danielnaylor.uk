title: Comparing $\ent[A + A']$ and $\ent[A - A']$
summary: Suppose $A$ is an integer valued random variable, and $A'$ is an
    identically distributed independent copy of $A$. Can we have $\ent[A + A'] >
    \ent[A - A']$? Can we have $\ent[A + A'] < \ent[A - A']$?
published: 2025/03/06
tags: maths, additive combinatorics, entropy

---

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
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
import math
import random
from typing import Callable


class RV[T]:
    def __init__(self, probs: dict[T, float]) -> None:
        assert abs(sum(probs.values()) - 1) < 10**-10
        self.probs = {k: p for k, p in probs.items() if p > 10**-15}

    def apply[U](self, f: Callable[[T], U]) -> RV[U]:
        dictionary = defaultdict(float)
        for k, p in self.probs.items():
            dictionary[f(k)] += p
        return RV(dict(dictionary))

    def entropy(self) -> float:
        return sum(p * math.log(1 / p, 2) for p in self.probs.values())

    def support(self) -> set[T]:
        return set(self.probs.keys())


def independent_product_rv[T, U](A: RV[T], B: RV[U]) -> RV[tuple[T, U]]:
    return RV(
        {(k1, k2): p1 * p2 for k1, p1 in A.probs.items() for k2, p2 in B.probs.items()}
    )


class IntRV(RV[int]):
    def __add__(self, other: RV[int]) -> RV[int]:
        return independent_product_rv(self, other).apply(lambda t: t[0] + t[1])

    def __sub__(self, other: RV[int]) -> RV[int]:
        return independent_product_rv(self, other).apply(lambda t: t[0] - t[1])

    def __str__(self) -> str:
        return (
            "{"
            + ", ".join(
                [
                    f"{k}: {Fraction(p).limit_denominator()}"
                    for k, p in sorted(self.probs.items(), key=lambda x: x[0])
                ]
            )
            + "}"
        )


def test_hypothesis(A: IntRV) -> None:
    plus = A + A
    minus = A - A
    if plus.entropy() > minus.entropy() + 10**-3:
        print("Counterexample!")
        print(A)
        print(plus.entropy(), minus.entropy())
        print(plus.entropy() - minus.entropy())


def supported_on(support: set[int]) -> IntRV:
    n = len(support)
    return IntRV({s: 1 / n for s in support})


def values_with_mult(values: list[int]) -> IntRV:
    n = len(values)
    dictionary = defaultdict(float)
    for v in values:
        dictionary[v] += 1 / n
    return IntRV(dictionary)


if __name__ == "__main__":
    for i in range(10000):
        for j in range(20):
            rand_list = []
            for _ in range(j + 3):
                rand_list.append(random.randint(0, 20))
            A = values_with_mult(rand_list)
            test_hypothesis(A)
            A = supported_on(set(rand_list))
            test_hypothesis(A)
        if i % 1000 == 0:
            print(i)
```
