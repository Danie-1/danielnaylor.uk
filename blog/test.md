title: Test post.
author: Daniel Naylor
published: 2025/03/01
edited: 2025/03/02
summary: This is a summary
    of a blog post.

---

[TOC]

# Subset

- asdfa
- asdf
- asdf


test?

1. asdf
2. asdf
3. asdf

hi
@cref:asdf:
@cref:1:
@nameref:1:
@ref:1:
@cref:2:
@nameref:2:
@ref:2:
hi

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
