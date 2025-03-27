---
title: Incompleteness and the Halting Problem
summary: In this post, I will aim to give an informal proof of the halting
    problem, and use this to give an informal proof of incompleteness.
    I will be making this very informal, and in particular I won't use any
    jargon like “Turing machines”, “language of PA” or “syntactic proof”.
published: 2025/03/14
tags: maths, logic
---

# Introduction

I will be discussing the
[halting problem](https://en.wikipedia.org/wiki/Halting_problem) and
[Gödel's (first) incompleteness theorem](https://en.wikipedia.org/wiki/G%C3%B6del%27s_incompleteness_theorems).

> **Halting Problem (informal statement):** Does there exist a computer program
> with the following property: whenever the input can be interpreted as a
> computer program and output either `HALT` or `DOESN'T HALT`, according to
> whether the input program halts or not?

It turns out that the answer is no.

> **Gödel's incompleteness theorem**: There exists a mathematical statement that
> cannot be proved.

I will first give an informal proof of the halting problem, and then use it to
deduce the incompleteness theorem.

When I say “informal,” what I mean is that I won't be giving precise definitions
of terms such as computer program or proof[^1]; instead I will give a brief
description a reasonable guess about how to think about them.
I am doing this because this piece of writing is aimed at people who have *not*
studied any logic or computability from a rigorous perspective.

Before ending this introduction, I want to quickly say: please don't be put off
by the fact that the statements below are a bit long! The (informal) proofs will
actually be about the same length as the statements, but I think to appreciate
the proofs, you do need to spend a little bit of time digesting what the
statements are meant to be. To keep you engaged, I will give you the inform

[^1]: I apologise for being somewhat
[redundant](https://en.wikipedia.org/wiki/Curry–Howard_correspondence)
by writing both “computer program” and “proof”.

# The statements

## * The halting problem

Unfortunately, before stating the halting problem, I ought to give a brief
description of what constitutes a “computer program”. I define a *computer
program* to be some unambiguous instructions which take an input and either
eventually yield an output or simply continue running forever. We will say that
the program *halts* if it gives an output, and if it runs forever without giving
an output then we say that it *doesn't halt*.

Here, “input” and “output” mean “a finite sequence of letters and symbols,” or
if you prefer, “a finite sequence of 0s and 1s.” To interpret what “some
unambiguous instructions” means, any programming language counts as long as you
don't use any randomness
([pseudorandomness](https://en.wikipedia.org/wiki/Pseudorandomness) is fine
though). Instructions given in English (or any other human language) are also
fine, but they really must be completely unambiguous and you can't do things
like “wait an infinite amount of time and then give an output”.

*A few clarifying comments:* when discussing whether a program halts
or not, it is important that we give the program as much time and memory as it
needs. So for example, if there is a program that would theoretically give an
output if it was run on a modern day laptop for 10 billion billion years, then
we still say that the program halts. If it needs more gigabytes of memory than
there are atoms in the universe, but would theoretically give an output if given
this much computing power, then we still say that the program halts.

With this, I will remind you of the statement from earlier:

> **Halting Problem (informal statement):** Does there exist a computer program
> with the following property: whenever the input can be interpreted as a
> computer program and output either `HALT` or `DOESN'T HALT`, according to
> whether the input program halts or not?

Since we defined the input to computer programs to be a sequence of letters or
symbols, I will define the notion “can be interpreted as a computer program” to
mean that the sequence of letters or symbols makes sense as a Python program (or
“valid instructions in English” or whatever you chose as your way of defining
what “some unambiguous instructions” means).

Note that the halting problem doesn't care what the program does if the given
input is not a valid computer program. In this case, it is fine to give any
output or even to not halt.

## Gödel's (first) incompleteness theorem


