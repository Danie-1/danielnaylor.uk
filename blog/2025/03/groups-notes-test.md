---
title: Notes on Group Theory
published: 2025/03/07
summary: Some notes on Group Theory largely based on the 2021 Michaelmas
    lectures at Cambridge.
tags: maths, notes, group theory

---

# * Introduction

Book recommendations:

- Algebra & Geometry, Alan Beardon

/// result
    type: notation
    
$\forall$ denotes "forall", $\exists$ denotes "there exists", $\implies$
denotes "implies", $\therefore$ denotes "therefore".

$\Zbb$, $\Nbb$, $\Qbb$, $\Rbb$ and $\Cbb$ denote the integers, naturals,
rationals, reals and complex numbers respectively.
///

# Basic Definitions and Examples

/// result | Binary Operation
    type: definition

A *binary operation* $*$ on a set $X$ is a way of combining $2$ elements of $X$
to unambiguously give another element of $X$, i.e. $* : X \times X \to X$.
///

/// result | Group
    type: definition

If $G$ is a set and $*$ is a binary operation on $G$, then $(G, *)$ is a
group if the following $4$ axioms hold:

i. $x, y \in G \implies x * y \in G$ (closure).

i. $\exists$ an element $e \in G$ satisfying
    \[
      x * e = e * x \qquad \forall x \in G
    \]
    (existence of an identity).

i. $\forall x \in G, \exists y \in G$ such that
    \[
      x * y = e = y * x
    \]
    (existence of inverses)

i. $\forall x, y, z \in G$, we have:
    \[
      x * (y * z) = (x * y) * z
    \]
    (associative law)
///

/// result
    type: remark

We can prove that $G$ has only one identity.

As a result, we can also prove that every element has only one inverse.
///

Both of these claims will be proved in @cref:lemma1.

## Examples of Groups

1. $(\Zbb, +)$, $e = 0$, $x^{-1} = -x$.
2. $(\Qbb, +)$, $(\Rbb, +)$.
3. $(\Zbb, +)$ is *not* a group because associativity fails.
4. $(\Zbb, +)$ is *not* a group because no inverses.
5. $(\Qbb, \times)$ is *not* a group because $0^{-1}$ does not exist.
6. $(\Qbb \setminus \{0\}, \times)$.
7. $(\{\pm 1\}, \times)$.
    We can write a multiplication table:
    
    /// table | c|cc

    $x$
    &
    $1$
    &
    $-1$
    \\
    \hline
    $1$
    &
    $1$
    &
    $-1$
    \\
    $-1$
    &
    $-1$
    &
    $1$
    ///
    
    note that closure holds, $e = 1$ and $(-1)^{-1} = -1$.

8. $(\{0, 1, 2\}, +_3)$.

    /// table | c|ccc
    
    $+_3$
    &
    $0$
    &
    $1$
    &
    $2$
    \\
    \hline
    $0$
    &
    $0$
    &
    $1$
    &
    $2$
    \\
    $1$
    &
    $1$
    &
    $2$
    &
    $0$
    \\
    $2$
    &
    $2$
    &
    $0$
    &
    $1$
    \\
    ///
    
    and we have $e = 0$ and $1^{-1} = 2$.

9. {li#groupex} $(\{e, a, b, c\}, *)$

    /// table | c|cccc

    $*$
    &
    $e$
    &
    $a$
    &
    $b$
    &
    $c$
    \\
    \hline
    $e$
    &
    $e$
    &
    $a$
    &
    $b$
    &
    $c$
    \\
    $a$
    &
    $a$
    &
    $e$
    &
    $c$
    &
    $b$
    \\
    $b$
    &
    $b$
    &
    $c$
    &
    $e$
    &
    $a$
    \\
    $c$
    &
    $c$
    &
    $b$
    &
    $a$
    &
    $e$
    ///

TODO

/// result
    type: lemma
    label: lemma1

Let $(G, *)$ be a group. Then:

1. The identity element is unique.
1. Inverses are unique.
///

/// proof

1. Suppose $e$ and $e'$ are both identities, so
    \[
      a * e = a = e * a
    \]
    and
    \[
      a * e' = a = e' * a
    \]
    for all $e \in G$. Then in particular, we have
    \[
      e = e * e' = e'
    \]
    so $e = e'$, so the identity must be unique.

1. Suppose both $y$ and $z$ are inverses for $x$, so
    \[
      x * y = e = y * x
    \]
    and
    \[
      x * z = e = z * x
      .
    \]
    Then
    \begin{align*}
        y
        &= y * e \\
        &= y * (x * z) \\
        &= (y * x) * z \\
        &= e * z \\
        &= z
    \end{align*}
    so $y = z$.
///

/// result | Unnecessary brackets
    type: remark

Since the definition of a group involves associativity, we can omit brackets,
i.e. $x * y * z$ is unambiguous.
///

/// result | Omitting $*$
    type: remark

We often omit "$*$" and write $xy := x * y$ and also write $G = (G, *)$. (This
is only done when the binary operation can be easily inferred).
///

/// result | Inverse of product
    type: remark

$(xy)^{-1} = y^{-1} x^{-1}$. This follows immediately by the uniqueness, as it
is easy to verify that this is a possible inverse:
\[
  (xy)y^{-1} x^{-1}
  = x(yy^{-1}) x^{-1}
  = xx^{-1}
  = e
  .
\]
///

/// result | Inverse of inverse
    type: remark

$(x^{-1})^{-1} = x$.
///

/// result | Coset stuff
    type: remark

If $xy = xz$ then $y = z$; this easily follows from the existence of inverses.
///

/// result | Abelian groups
    type: definition

A group $G$ is *abelian* (or commutative) if $xy = yx$ for all $x, y \in G$.
///

/// result
    type: remark

Note all our examples above are abelian except . (Symmetries of the triangle,
and the general linear group).
///
