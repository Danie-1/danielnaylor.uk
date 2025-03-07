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
