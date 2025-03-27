---
title: Test post.
author: Daniel Naylor
published: 2025/03/01
edited: 2025/03/02
summary: This is a summary
    of a blog post.
---

[TOC]

Test
# heading
aff

> [!theorem] Central Limit
> The central limit theorem states that...

^thm-clt

This is a test [^1]

[^1]: This is a footnote

* This is a test.
  And this is some more?
* This is another

> [!proof]
> We begin by noticing that...

> [!example]
> We have:
> This is a thing.
> > [!proof]
> > asdf
> asdfad

Br\'egman's theorem.

THis is a long paragraph. Will the thing asfd then maybe a whatsything will do the trick   ^1f7ef

# Subset

- asdfa
- asdf
- asdf


test?   ^g9d9e

{ #test } asdf

%% ![[blog/test#^1f7ef|this is a longpara]] %%

@cref[[blog/test#^g9d9e|test]]

1. asdf
2. asdf
3. asdf

hi
@cref:asdf
@cref:1
@nameref:1
@ref:1
@cref:2
@nameref:2
@ref:2
hi

@cref:asdf

@cref:1

@nameref:1

@ref:1

@fullref:1

@cref:2

@nameref:2

@ref:2

@fullref:2

hi

> [!proof]
> This is my proof.

> [!theorem] Markov's Inequality
> Hiya?

/// result
    type: conjecture
    label: 1

Euler's Last Theorem

This states that I can do stuff.
///

/// proof

This is a test of whether proving stuff works.
This is a test of whether proving stuff works.
This is a test of whether...
///

/// result | Markov Inequality
    type: theorem
    label: 2
    
Let $X$ be a random variable.
///

## Test...

Can we do maths? $\int_0^1 is a thing.1 + 1 = 2$.

\[
  \int_0^1 \frac{1}{2}
.\]

$$
1 + 1 = 2
$$

\begin{equation}
  \begin{CD}
    A @>>> B \\
    @VVV   @VVV \\
    C @>>> D
  \end{CD}
\end{equation}

This is a paragraph talking about the code.

This is a longer running
sentence to see how line
wrapping works.

[test?](https://google.com)

Does `#!py3 import pymdownx; pymdownx.__version__` code work well?

Then I show you the code:

```python {hl_lines="1 2"}
def test_highlighting(x: int) -> None:
    ...

def test_other(x: int) -> None:
    ...
```

```python
def test_highlighting(x: int) -> None:
    ...

def test_other(x: int) -> None:
    ...
```

```asdfasdf
ooo
```

How about this?

```bash {title="My title."}
sudo apt-get install ssh
```

Test:

```py {hl_lines="1 2"}
def test_highlighting(x: int) -> None:
    ...

def test_other(x: int) -> None:
    ...
```

Then I show you the code:

    :::python hl_lines="1 2"
    def test_highlighting(x: int) -> None:
        ...

    def test_other(x: int) -> None:
        ...

How about this?

    :::bash
    sudo apt-get install ssh

Test:

    #!python hl_lines="1 2"
    def test_highlighting(x: int) -> None:
        ...

    def test_other(x: int) -> None:
        ...

Then I show you the code:

    :::python hl_lines="1 2"
    def test_highlighting(x: int) -> None:
        ...

    def test_other(x: int) -> None:
        ...

How about this?

    :::bash
    sudo apt-get install ssh

Test:

    #!python hl_lines="1 2"
    def test_highlighting(x: int) -> None:
        ...

    def test_other(x: int) -> None:
        ...

\[
  \int_M \mathrm{d} \omega
  = \int_{\partial M} \omega
  .
  \tag{1}
  \label{eq1}
\]

This is a tag @eqref:eq1

> "He studied Euclid until he could demonstrate with ease all the propositions in the six books." (Herndon's Life of Lincoln, as quoted in [7]) 

@cite:milicevic2019polynomial

# * References

[printbib]
