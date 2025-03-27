---
title: Entropy Methods in Combinatorics
summary: Some notes on Entropy Methods largely based on the 2025 Lent
    lectures at Cambridge.
published: 2025/03/10
tags: maths, notes, combinatorics, entropy
---

<div style="display: none;" class="arithmatex">
\[
\newcommand\ent[1]{\mathbf{H}[#1]}
\newcommand\cent[2]{\mathbf{H}[#1 \mid #2]}

\newcommand\muti[2]{\mathbf{I}[#1 : #2]}
\newcommand\cmuti[3]{\mathbf{I}[#1 : #2 \mid #3]}

\DeclareMathOperator{\perinternal}{per}
\newcommand\per{\perinternal}

\newcommand\ebound{\partial}
\newcommand\shadow{\partial}

\newcommand\h{h}

\newcommand\entd[2]{d[#1; #2]}
\newcommand\ruzd[2]{d(#1, #2)}

\newcommand\centd[4]{d[#1 \mid #2; #3 \mid #4]}
\newcommand\scentd[3]{d[#1; #2 ~\|~ #3]}


\newcommand\qedhere{}
\newcommand\half{\frac{1}{2}}
\newcommand\eqdef{:=}
\let\ub\underbrace
\let\ob\overbrace
\]
</div>


# The Khinchin (Shannon?) axioms for entropy


> [!note]
>
> In this course, "random variable" will mean "discrete random variable"
> (unless otherwise specified).
> 
> All logarithms will be base $2$ (unless otherwise specified).


> [!definition] Entropy
> 
> The *entropy* of a discrete random variable $X$ is a quantity $\mathbf{H}[X]$
> that takes real values and has the following properties:
> 
>   i. *Normalisation*: If $X$ is uniform on $\{0, 1\}$ then $\mathbf{H}[X] =
>      1$.
>  ii. *Invariance*: If $X$ takes values in $A$, $Y$ takes values in $B$, $f$ is
>      a bijection from $A$ to $B$, and for every $a \in A$ we have $\Pbb[X = a]
>      = \Pbb[Y = f(a)]$, then $\mathbf{H}[Y] = \mathbf{H}[X]$.
> iii. *Extendability*: If $X$ takes values in a set $A$, and $B$ is disjoint
>      from $A$, $Y$ takes values in $A \cup B$, and for all $a \in A$ we have
>      $\Pbb[Y = a] = \Pbb[X = a]$, then $\mathbf{H}[Y] = \mathbf{H}[X]$.
>  iv. *Maximality*: If $X$ takes values in a finite set $A$ and $Y$ is
>      uniformly distributed in $A$, then $\mathbf{H}[X] \le \mathbf{H}[Y]$.
>   v. *Continuity*: $\mathbf{H}$ depends continuously on $X$ with respect to
>      total variation distance (defined by the distance between $X$ and $Y$ is
>      $\sup_E |\Pbb[X \in E] - \Pbb[Y \in E]|$).
>
> For the last axiom we need a definition:
> 
> Let $X$ and $Y$ be random variables. The *conditional entropy* $\mathbf{H}[X
> \mid Y]$ of $X$ given $Y$ is
> $$
>     \sum_y \Pbb[Y = y] \mathbf{H}[X \mid Y = y]
>     .
> $$
> vi. *Additivity*: $\mathbf{H}[X, Y] = \mathbf{H}[Y] + \mathbf{H}[X \mid Y]$.


> [!lemma]
> [label: lemma:1.1]
> 
> Assuming that:
>
>   - $X$ and $Y$ are independent random variables
>
> Then
> $$
>     \ent{X, Y} = \ent X + \ent Y
>     .
> $$


Proof:
:   $\cent XY = \sum_y \Pbb[Y = y] \ent{X \mid Y = y}$.
:
:   Since $X$ and $Y$ are independent, the distribution of $X$ is unaffected by
:   knowing $Y$ (so by invariance, $\ent{X \mid Y = y} = \ent X$), so
:   $$
:       \ent{X \mid Y = y} = \ent X
:   $$
:   for all $y$, which gives the result.


> [!corollary]
> [label: coro:1.2]
> 
> Assuming:
>
>   - $X_1, \ldots, X_n$ are independent
>
> Then
> $$
>     \ent{X_1, \ldots, X_n} = \ent{X_1} + \cdots +
>     \ent{X_n}
>     .
> $$


Proof:
:    @cref:{lemma:1.1} and obvious induction.


> [!lemma] Chain rule
> [label: lemma:1.3]
> 
> Assuming that:
>
>   - $X_1, \ldots, X_n$ are random variables
>
> Then
> $$
>     \ent{X_1, \ldots, X_n}
>     = \ent{X_1}
>     + \cent{X_2}{X_1}
>     + \cent{X_3}{X_1, X_2}
>     + \cdots
>     + \cent{X_n}{X_1, \ldots, X_{n - 1}}
>     .
> $$


Proof:
:   The case $n = 2$ is additivity. In general,
:   $$
:       \ent{X_1, \ldots, X_n}
:       = \ent{X_1, \ldots, X_{n - 1}}
:       + \cent{X_n}{X_1, \ldots, X_{n - 1}}
:   $$
:   so we are done by induction.


> [!lemma]
> [label: lemma:1.4]
> 
> Assuming that:
>
>   - $Y = f(X)$
>
> Then
> $$
>     \ent{X, Y} = \ent X
>     .
> $$
> Also,
> $$
>     \cent Z{X, Y} = \cent ZX
>     .
> $$


Proof:
:   The map $g : x \mapsto (x, f(x))$ is a :   bijection, and $(X, Y) = g(X)$.
:   So the first statement follows by invariance. For the second statement:
:   \begin{align*}
:       \cent Z{X, Y}
:       &= \ent{Z, X, Y} - \ent{X, Y}
:       &&\text{(by additivity)} \\
:       &= \ent{Z, X} - \ent X
:       &&\text{(by first part)} \\
:       &= \cent ZX
:       && \text{(by additivity)}
:   \end{align*}


> [!lemma]
> [label: lemma:1.5]
> 
> Assuming that:
>
>   - $X$ takes only one value
>
> Then
> $\ent X = 0$.


Proof:
:   $X$ and $X$ are independent. Therefore, by @cref:{lemma:1.1}, $\ent{X, X} =
:   2\ent X$. But by invariance, $\ent{X, X} = \ent X$. So $\ent X = 0$.


> [!proposition]
> [label: prop:1.6]
> 
> Assuming that:
>
>   - $X$ is uniformly distributed on a set of size $2^n$
>
> Then
> $\ent X = n$.


Proof:
:   Let $X_1, \ldots, X_n$ be independent random variables uniformly distributed
:   on $\{0, 1\}$. By @cref:{coro:1.2} and normalisation, $\ent{X_1, \ldots,
:   X_n} = n$. But $(X_1, \ldots, X_n)$ is uniformly distributed on $\{0,
:   1\}^n$, so by invariance, the result follows.


> [!proposition]
> [label: prop:1.7]
>
> Assuming that:
>
>   - $X$ is uniformly distributed on a set $A$ of size $n$
>
> Then
> $\ent X = \log n$.


Reminder: $\log$ here is to the base $2$ (which is
the convention for this course).


Proof:
:   Let $r$ be a positive integer and let $X_1, \ldots, X_r$ be independent
:   copies of $X$.
:   
:   Then $(X_1, \ldots, X_r)$ is uniform on $A^r$ and
:   $$
:       \ent{X_1, \ldots, X_r} = r\ent X
:       .
:   $$
:   Now pick $k$ such that $2^k \le n^r \le 2^{k + 1}$. Then by invariance,
:   maximality, and @cref:{prop:1.6}, we have that
:   $$
:       k \le r \ent X \le k + 1
:       .
:   $$
:   So
:   $$
:       \frac{k}{r} \le \log n \le \frac{k + 1}{r}
:       \implies
:       \frac{k}{r} \le \ent X \le \frac{k + 1}{r}
:       \qquad \forall k, r
:       .
:   $$
:   Therefore, $\ent X = \log n$ as claimed.


> [!notation]
> We will write $p_a = \Pbb[X = a]$.
> 
> We will also use the notation $[n] = \{1, 2, \ldots, n\}$.

> [!theorem] Khinchin
> [label: thm:1.8]
>
> Assuming that:
>
>   - $H$ satisfies the Khinchin axioms
>   - $X$ takes values in a finite set $A$
>
> Then
> $$
>     \ent X = \sum_{a \in A} p_a \log \left(
>     \frac{1}{p_a} \right)
>     .
> $$


Proof:
:   First we do the case where all $p_a$ are rational (and then can finish
:   easily by the continuity axiom).
:   
:   Pick $n \in \Nbb$ such that for all $a$, there
:   is some $m_a \in \Nbb \cup \{0\}$ such that $p_a = \frac{m_a}{n}$.
:   
:   Let $Z$ be uniform on $[n]$. Let $(E_a : a \in A)$ be a partition of $[n]$
:   into sets with $|E_a| = m_a$. By invariance we may assume that $X = a \iff Z
:   \in E_a$. Then
:   \begin{align*}
:       \log n
:       &= \ent Z \\
:       &= \ent{Z, X} \\
:       &= \ent X + \cent ZX \\
:       &= \ent X + \sum_{a \in A} p_a \cent Z{X = a} \\
:       &= \ent X + \sum_{a \in A} p_a \log(m_a) \\
:       &= \ent X + \sum_{a \in A} p_a (\log p_a + \log n)
:   \end{align*}
:   Hence
:   $$
:       \ent X = -\sum_{a \in A} p_a \log p_a
:       = \sum_{a \in A} p_a \log \left( \frac{1}{p_a} \right)
:       .
:   $$
:   By continuity, since this holds if all $p_a$ are rational, we conclude that
:   the formula holds in general.


> [!corollary]
> [label: coro:1.9]
>
> Assuming that:
>
>   - $X$ and $Y$ random variables
>
> Then
> $\ent X \ge 0$ and $\cent XY \ge 0$.


Proof:
:   Immediate consequence of @cref:{thm:1.8}.


> [!corollary]
> [label: coro:1.10]
>
> Assuming that:
>
>   - $Y = f(X)$
>
> Then
> $\ent Y \le \ent X$.


Proof:
:   $\ent X = \ent{X, Y} = \ent Y + \cent XY$. But $\cent XY \ge 0$.


> [!proposition] Subadditivity
> [label: prop:1.11, subadd]
>
> Assuming that:
>
>   - $X$ and $Y$ be random variables
>
> Then
> $\ent{X, Y} \le \ent X + \ent Y$.


Proof:
:   Note that for any two random variables $X, Y$ we have
:   \begin{align*}
:       \ent{X, Y}
:       &\le \ent X + \ent Y \\
:       \iff
:       \cent XY
:       &\le \ent X \\
:       \iff
:       \cent YX
:       &\le \ent Y
:   \end{align*}
:   Next, observe that $\cent XY \le \ent X$ if $X$ is uniform on a finite set.
:   That is because
:   \begin{align*}
:       \cent XY
:       &= \sum_y \Pbb[Y = y] \cent X{Y = y} \\
:       &\le \sum_y \Pbb[Y = y] \ent X
:       &&\text{(by maximality)} \\
:       &= \ent X
:   \end{align*}
:   By the equivalence noted above, we also have that $\cent XY \le \ent X$ if
:   $Y$ is uniform.
:   
:   Now let $p_{ab} = \Pbb[(X, Y) = (a, b)]$ and assume that all $p_{ab}$ are
:   rational. Pick $n$ such that we can write $p_{ab} = \frac{m_{ab}}{n}$ with
:   each $m_{ab}$ an integer. Partition $[n]$ into sets $E_{ab}$ of size
:   $m_{ab}$. Let $Z$ be uniform on $[n]$. Without loss of generality (by
:   invariance) $(X, Y) = (a, b) \iff Z \in E_{ab}$.
:   
:   Let $E_b = \cup_a E_{ab}$ for each $b$. So $Y = b \iff Z \in E_b$. Now
:   define a random variable $W$ as follows: If $Y = b$, then $W \in E_b$, but
:   then $W$ is uniformly distributed in $E_b$ and independent of $X$ (or $Z$ if
:   you prefer).
:   
:   So $W$ and $X$ are conditionally independent given $Y$, and $W$ is uniform
:   on $[n]$.
:   
:   Then
:   \begin{align*}
:       \cent XY
:       &= \cent X{Y, W}
:       &&\text{(by conditional independence)} \\
:       &= \cent XW
:       &&\text{(as $W$ determines $Y$)} \\
:       &\le \ent X
:       &&\text{(as $W$ is uniform)}
:   \end{align*}
:   By continuity, we get the result for general probabilities.


> [!corollary]
> [label: coro:1.12]
>
> Assuming that:
>
>   - $X$ a random variable
>
> Then
> $\ent X \ge 0$.


Proof:
:   By @nameref:{prop:1.11}, $\cent XX \le \ent X$. But $\cent XX = 0$.


> [!corollary]
> [label: coro:1.13]
>
> Assuming that:
>
>   - $X_1, \ldots, X_n$ are random variables
>
> Then
> $$
>     \ent{X_1, \ldots, X_n}
>     \le \ent{X_1} + \cdots + \ent{X_n}
>     .
> $$


Proof:
:   Induction using @nameref:{prop:1.11}.


> [!proposition] Submodularity
> [label: prop:1.14, submod]
>
> Assuming that:
>
>   - $X, Y, Z$ are random variables
>
> Then
> $$
>     \cent X{Y, Z} \le \cent XZ
>     .
> $$

Proof:
:   Calculate:
:   \begin{align*}
:       \cent X{Y, Z}
:       &= \sum_z \Pbb[Z = z] \cent X{Y, Z = z} \\
:       &\le \sum_z \Pbb[Z = z] \cent X{Z = z} \\
:       &= \cent XZ \qedhere
:   \end{align*}


@nameref:{prop:1.14} can be expressed in many ways.

Expanding using additivity gives the following inequalities:
\begin{align*}
    \ent{X, Y, Z} - \ent{Y, Z}
    &\le \ent{X, Z} - \ent Z \\
    \ent{X, Y, Z}
    &\le \ent{X, Z} + \ent{Y, Z} - \ent Z \\
    \ent{X, Y, Z} + \ent Z
    &\le \ent{X, Z} + \ent{Y, Z}
\end{align*}


> [!lemma]
> [label: lemma:1.15]
>
> Assuming that:
>
>   - $X, Y, Z$ random variables
>   - $Z = f(Y)$
>
> Then
> $$
>     \cent XY \le \cent XZ
>     .
> $$


Proof:
:   \begin{align*}
:       \cent XY
:       &= \ent{X, Y} - \ent Y \\
:       &= \ent{X, Y, Z} - \ent{Y, Z} \\
:       &\le \ent{X, Z} - \ent Z 
:       &&\text{(@nameref:{submod})} \\
:       &= \cent XZ
:       &&
:   \end{align*}


> [!lemma]
> [label: lemma:1.16]
>
> Assuming that:
>
>   - $X, Y, Z$ random variables
>   - $Z = f(X) = g(Y)$
>
> Then
> $$
>     \ent{X, Y} + \ent Z \le \ent X + \ent Y
>     .
> $$


Proof:
:   @nameref:{submod} says:
:   $$
:       \ent{X, Y, Z} = \ent Z
:       \le \ent{X, Z} + \ent{Y, Z}
:   $$
:   which implies the result since $Z$ depends on $X$ and $Y$.


> [!lemma]
> [label: lemma:1.17]
>
> Assuming that:
>
>   - $X$ takes values in a finite set $A$
>   - $Y$ is uniform on $A$
>   - $\ent X = \ent Y$
>
> Then
> $X$ is uniform.


Proof:
:   Let $p_a = \Pbb[X = a]$. Then
:   \begin{align*}
:       \ent X
:       &= \sum_{a \in A} p_a \log \left(
:       \frac{1}{p_a} \right) \\
:       &= |A| \sum_{a \in A} p_a \log \left(
:       \frac{1}{p_a} \right)
:   \end{align*}
:   The function $x \mapsto x \log \frac{1}{x}$ is concave on $[0, 1]$. So, by
:   Jensen's inequality this is at most
:   $$
:       |A| (\Ebb_a p_a) \log \left( \frac{1}{\Ebb_a
:       p_a} \right) = \log (|A|) = \ent Y
:       .
:   $$
:   Equality holds if and only if $a \mapsto p_a$ is constant -- i.e. $X$ is
:   uniform.


> [!corollary]
> [label: coro:1.18]
>
> Assuming that:
>
>   - $X, Y$ random variables
>   - $\ent{X, Y} = \ent X + \ent Y$
>
> Then
> $X$ and $Y$ are independent.


Proof:
:   We go through the proof of @nameref:{subadd} and check when equality holds.
:   
:   Suppose that $X$ is uniform on $A$. Then
:   \begin{align*}
:       \cent XY
:       &= \sum_y \Pbb[Y = y] \cent X{Y = y} \\
:       &\le \ent X
:   \end{align*}
:   with equality if and only if $\cent X{Y = y}$ is uniform on $A$ for all $y$
:   (by @cref:{lemma:1.17}), which implies that $X$ and $Y$ are independent.
:   
:   At the last stage of the proof we used
:   $$
:       \cent XY = \cent X{Y, W} = \cent XW \le \ent X
:   $$
:   where $W$ was uniform. So equality holds only if $X$ and $W$ are
:   independent, which implies (since $Y$ depends on $W$) that $X$ and $Y$ are
:   indpendent.


> [!definition] Mutual information
> 
> Let $X$ and $Y$ be random variables. The *mutual information* $\mathbf{I}[X :
> Y]$ is
> \begin{align*}
>     \ent X + \ent Y - \ent{X, Y}
>     &= \ent X - \cent XY \\
>     &= \ent Y - \cent YX
> \end{align*}


@nameref:{subadd} is equivalent to the statement that $\muti XY \ge 0$ and
@cref:{coro:1.18} implies that $\muti XY = 0$ if and only if $X$ and $Y$ are
independent.

Note that
$$
    \ent{X, Y} = \ent X + \ent Y - \muti XY
    .
$$


> [!definition] Conditional mutual information
> 
> Let $X$, $Y$ and $Z$ be random variables. The *conditional mutual information*
> of $X$ and $Y$ given $Z$, denoted by $\mathbf{I}[X : Y | Z]$ is
> \begin{align*}
>     &\sum_z \Pbb[Z = z] \muti{X \mid Z = z}{Y \mid
>     Z = z} \\
>     &= \sum_z \Pbb[Z = z] (\cent X{Z = z} + \cent
>     Y{Z = z} - \cent{X, Y}{Z = z}) \\
>     &= \cent XZ + \cent YZ - \cent{X, Y}Z \\
>     &= \ent{X, Z} + \ent{Y< Z} - \ent{X, Y, Z} -
>     \ent Z
> \end{align*}


@nameref:{submod} is equivalent to the statement that $\cent XYZ \ge 0$.



# A special case of Sidorenko's conjecture


Let $G$ be a bipartite graph with vertex sets $X$ and $Y$ (finite) and density
$\alpha$ (defined to be $\frac{|E(G)|}{|X||Y|}$). Let $H$ be another (think of
it as 'small') bipartite graph with vertex sets $U$ and $V$ and $m$ edges.

Now let $\phi : U \to X$ and $\psi : V \to Y$ be random functions. Say that
$(\phi, \psi)$ is a *homomorphism* if $\phi(x)\phi(y) \in E(G)$ for every $xy
\in E(H)$.

Sidorenko conjectured that: for every $G, H$, we have
$$
    \Pbb[\text{$(\phi, \psi)$ is a homomorphism}]
    \ge \alpha^m
    .
$$
Not hard to prove when $H$ is $K_{r, s}$. Also not hard to prove when $H$ is
$K_{2, 2}$ (use Cauchy Schwarz).


> [!theorem]
> [label: thm:2.1]
>
> Sidorenko's conjecture is true if $H$ is a path of length $3$.


Proof:
:   We want to show that if $G$ is a bipartite graph of density $\alpha$ with
:   vertex sets $X, Y$ of size $m$ and $n$ and we choose $x_1, x_2 \in X$, $y_1,
:   y_2 \in Y$ independently at random, then
:   $$
:       \Pbb[x_1 y_1, x_2 y_2, x_3 y_3 \in E(G)]
:       \ge \alpha^3
:       .
:   $$
:   It would be enough to let $P$ be a P3 chosen uniformly at random and show
:   that $\ent P \ge \log(\alpha^3 m^2 n^2)$.
:   
:   Instead we shall define a *different* random variable taking values in the
:   set of all P3s (and then apply maximality).
:   
:   To do this, let $(X_1, Y_1)$ be a random edge of $G$ (with $X_1, \in X$,
:   $Y_1 \in Y$). Now let $X_2$ be a random neighbour of $Y_1$ and let $Y_2$ be
:   a random neighbour of $X_2$.
:   
:   It will be enough to prove that
:   $$
:       \ent{X_1, Y_1, X_2, Y_2}
:       \ge \log(\alpha^3 m^2 n^2)
:       .
:   $$
:   
:   We can choose $X_1 Y_1$ in three equivalent ways:
:   
:     1.  Pick an edge uniformly from all edges.
:     2.  Pick a vertex $x$ with probability proportional to its degree $d(x)$,
:         and then pick a random neighbour $y$ of $x$.
:     3.  Same with $x$ and $y$ exchanged.
:   
:   It follows that $Y_1 = y$ with probability $\frac{d(y)}{|E(G)|}$, so $X_2
:   Y_1$ is uniform in $E(G)$, so $X_2 = x'$ with probability
:   $\frac{d(x')}{|E(G)|}$, so $X_2 Y_2$ is uniform in $E(G)$.
:   
:   Therefore,
:   \begin{align*}
:       \ent{X_1, Y_1, X_2, Y_2}
:       &= \ent{X_1} + \cent{Y_1}{X_1} +
:       \cent{X_2}{X_1, Y_1} + \cent{Y_2}{X_1, Y_1,
:       X_2} \\
:       &= \ent{X_1} + \cent{Y_1}{X_1} +
:       \cent{X_2}{Y_1} + \cent{Y_2}{X_2} \\
:       &= \ent{X_1} + \ent{X_1, Y_1} - \ent{X_1} +
:       \ent{X_2, Y_1} - \ent{Y_1} + \ent{Y_2, X_2} -
:       \ent{X_2} \\
:       &= 3\ent{U_{E(G)}} - \ent{Y_1} - \ent{X_2} \\
:       &\ge 3\ent{U_{E(G)}} - \ent{U_Y} - \ent{U_X} \\
:       &= 3\log(\alpha mn) - \log m - \log n \\
:       &= \log(\alpha^3 m^2 n^2)
:   \end{align*}
:   So we are done my maximality.
:   
:   Alternative finish (to avoid using $\log$!):
:   
:   Let $X', Y'$ be uniform in $X, Y$ and independent of each other and $X_1,
:   Y_1, X_2, Y_2$. Then:
:   \begin{align*}
:       \ent{X_1, Y_2, X_2, Y_2, X', Y'}
:       &= \ent{X_1, Y_1, X_2, Y_2} + \ent{U_X} +
:       \ent{U_Y} \\
:       &\ge 3\ent{U_{E(G)}}
:   \end{align*}
:   So by maximality,
:   $$
:       \#P_3s \times |X| \times |Y| \ge |E(G)|^3
:       .
:   $$


# Brégman's Theorem


> [!definition] Permanent of a matrix
> 
> Let $A$ be an $n \times n$ matrix over $\Rbb$. The *permanent* of $A$, denoted
> $\perinternal(A)$, is
> $$
>     \sum_{\sigma \in S_n} \prod_{i = 1}^n
>     A_{i\sigma(i)}
>     ,
> $$
> i.e. "the determinant without the signs".


Let $G$ be a bipartite graph with vertex sets $X, Y$ of size $n$. Given $(x, y)
\in X_Y$, let
$$
    A_{xy} = \begin{cases}
        1 & xy \in E(G) \\
        0 & xy \notin E(G)
    \end{cases}
$$
ie $A$ is the bipartite adjacency matrix of $G$.

Then $\per(A)$ is the number of perfect matchings in $G$.

Brégman's theorem concerns how large $\per(A)$ can be if $A$ is a $01$-matrix
and the sum of entres in the $i$-th row is $d_i$.

Let $G$ be a disjoint union of $K_{a_i a_i}$s for $i = 1, \ldots, k$, with $a_1
+ \cdots + a_k = n$.

Then the number of perfect matchings in $G$ is
$$
    \prod_{i = 1}^k a_i!
    .
$$


> [!theorem] Brégman
> [label: thm:3.1]
> 
> Assuming that:
>
>   - $G$ a bipartite graph with vertex sets $X, Y$ of size $n$
>
> Then
> the number of perfect matchings in $G$ is at most
> $$
>     \prod_{x \in X} (d(x)!)^{\frac{1}{d(x)}}
>     .
> $$

Proof:[Proof (Radhakrishnan)]
:   Each matching corresponds to a bijection $\sigma : X \to Y$ such that
:   $x\sigma(x) \in E(G)$ for every $x$. Let $\sigma$ be chosen uniformly from
:   all such bijections.
:   $$
:       \ent{\sigma} = \ent{\sigma(x_1)} +
:       \cent{\sigma(x_2)}{\sigma(x_1)}
:       + \cdots
:       + \cent{\sigma(x_n)}{\sigma(x_1), \ldots,
:       \sigma(x_{n - 1})}
:       ,
:   $$
:   where $x_1, \ldots, x_n$ is some enumeration of $X$.
:   
:   Then
:   \begin{align*}
:       \ent{\sigma(x_1)}
:       &\le \log d(x_1) \\
:       \cent{\sigma(x_2)}{\sigma(x_1)}
:       &\le \Ebb_\sigma \log d_{x_1}^\sigma(x_2)
:   \end{align*}
:   where
:   $$
:       d_{x_i}^\sigma(x_2) = |N(x_2) \setminus
:       \{\sigma(x_1)\}|
:       .
:   $$
:   In general,
:   $$
:       \ent{\sigma(x_i)}{\sigma(x_1), \ldots,
:       \sigma(x_{i - 1})}
:       \le \Ebb_\sigma \log d_{x_1, \ldots, x_{i -
:       1}}^\sigma(x_i)
:       ,
:   $$
:   where
:   $$
:       d_{x_1, \ldots, x_{i - 1}}^\sigma(x_i)
:       = |N(x_i) \setminus \{\sigma(x_1), \ldots,
:       \sigma(x_{i - 1})\}|
:       .
:   $$
:   
:   **Key idea:** we now regard $x_1, \ldots, x_n$ as a *random* enumeration of
:   $X$ and take the average.
:   
:   For each $x \in X$, define the *contribution* of $x$ to be
:   $$
:       \log(d_{x_1, \ldots, x_{i - 1}}^\sigma(x_i))
:   $$
:   where $x_i = x$ (note that this "contribution" is a random variable rather
:   than a constant).
:   
:   We shall now fix $\sigma$. Let the neighbours of $x$ be $y_1, \ldots, y_k$.
:   <div class='text-center'>
:     ![[https://danielnaylor.uk/notes/III/Lent/EMC/HTML/images/0b09257615d24c01.png|40%]]
:   </div>
:   Then one of the $y_j$ will be $\sigma(x)$, say $y_h$. Note that $d_{x_1,
:   \ldots, x_{i - 1}}^\sigma(x_i)$ (given that $x_i = x$) is
:   $$
:       d(x) - |\{j : \text{$\sigma^{-1}(y_j)$ comes
:       earlier than $x = \sigma^{-1}(y_h)$}\}|
:       .
:   $$
:   All positions of $\sigma^{-1}(y_h)$ are equally likely, so the average
:   contribution of $x$ is
:   $$
:       \frac{1}{d(x)} \left( \log d(x) + \log (d(x) -
:       1) + \cdots + \log 1 \right)
:       = \frac{1}{d(x)} \log (d(x)!)
:       .
:   $$
:   By linearity of expectation,
:   $$
:       \ent \sigma \le \sum_{x \in X} \frac{1}{d(x)}
:       \log(d(x)!)
:       ,
:   $$
:   so the number of matchings is at most
:   $$
:       \prod_{x \in X} (d(x)!)^{\frac{1}{d(x)}}
:       .
:   $$


> [!definition] $1$-factor
> 
> Let $G$ be a graph with $2n$ vertices. A *$1$-factor* in $G$ is a collection
> of $n$ disjoint edges.


> [!theorem] Kahn-Lovasz
> [label: thm:3.2]
> 
> Assuming that:
>
>   - $G$ a graph with $2n$ vertices
>
> Then
> the number of plonefac in $G$ is at most
> $$
>     \prod_{x \in V(G)} (d(x)!)^{\frac{1}{2d(x)}}
>     .
> $$


Proof:[Proof (Alon, Friedman)]
:   Let $\mathcal{M}$ be the set of $1$-factors of $G$, and let $(M_1, M_2)$ be
:   a uniform random element of $\mathcal{M}^2$. For each $M_1, M_2$, the union
:   $M_1 \cup M_2$ is a collection of disjoint edges and even cycles that covers
:   all the vertices of $G$.
:   <div class='text-center'>
:     ![[https://danielnaylor.uk/notes/III/Lent/EMC/HTML/images/a92d21cb6dfe425a.png|40%]]
:   </div>
:   Call such a union a \emph{cover of $G$ by edges and even cycles}.
:   
:   If we are given such a cover, then the number of pairs $(M_1, M_2)$ that
:   could give rise to it is $2^k$, where $k$ is the number of even cycles.
:   
:   Now let's build a bipartite graph $G_2$ out of $G$. $G_2$ has two vertex
:   sets (call them $V_1, V_2$), both copies of $V(G)$. Join $x \in V_1$ to $y
:   \in V_2$ if and only if $xy \in E(G)$.
:   
:   For example:
:   <div class='text-center'>
:     ![[https://danielnaylor.uk/notes/III/Lent/EMC/HTML/images/446a168023094c19.png|60%]]
:   </div>
:   By @nameref:{thm:3.1}, the number of perfect matchings in $G_2$ is $\le
:   \prod_{x \in V(G)} (d(x)!)^{\frac{1}{d(x)}}$. Each matching gives a
:   permutation $\sigma$ of $V(G)$, such that $x\sigma(x) \in E(G)$ for every $x
:   \in V(G)$.
:   
:   Each such $\sigma$ has a cycle decomposition, and each cycle gives a cycle
:   in $G$. So $\sigma$ gives a cover of $V(G)$ by isolated vertices, edges and
:   cycles.
:   
:   Given such a cover with $k$ cycles, each edge can be directed in two ways,
:   so the number of $\sigma$ that give rise to is is $2^k$, where $k$ is the
:   number of cycles.
:   
:   So there is an injection from $\mathcal{M}^2$ to the set of matchings of
:   $G_2$, since every cover by edges and even cycles is a cover by vertices,
:   edges and cycles.
:   
:   So
:   $$
:       |\mathcal{M}|^2 \le \prod_{x \in V(G)}
:       (d(x)!)^{\frac{1}{d(x)}}
:       .
:   $$


# Shearer's lemma and applications


> [!notation]
> Given a random variable $X = (X_1, \ldots, X_n)$ and $A = \{a_1, \ldots, a_k\}
> \subset [n]$ with $a_1 < a_2 < \cdots < a_k$, write $X_A$ for the random
> variable $(X_{a_1}, X_{a_2}, \ldots, X_{a_k})$.


> [!lemma] Shearer
> [label: lemma:4.1]
>
> Assuming that:
>
>   - $X = (X_1, \ldots, X_n)$ a random variable
>   - $\mathcal{A}$ a family of subsets of $[n]$ such that every $i \in [n]$
>     belongs to at least $r$ of the sets $A \in \mathcal{A}$
> Then
> $$
>     \ent{X_1, \ldots, X_n}
>     \le \frac{1}{r} \sum_{A \in \mathcal{A}}
>     \ent{X_A}
>     .
> $$


Proof:
:   For each $a \in [n]$, write $X_{< a}$ for $(X_1, \ldots, X_{a - 1})$.
:   
:   For each $A \in \mathcal{A}$, $A = \{a_1, \ldots, a_k\}$ with $a_1 < \cdots
:   < a_k$, we have
:   \begin{align*}
:       \ent{X_A}
:       &= \ent{X_{a_1}} + \cent{X_{a_2}}{X_{a_1}}
:       + \cdots
:       + \cent{X_{a_k}}{X_{a_1}, \ldots, X_{a_k}} \\
:       &\ge \cent{X_{a_1}}{X_{<a_1}}
:       + \cent{X_{a_2}}{X_{<a_2}}
:       + \cdots
:       + \cent{X_{a_k}}{X_{<a_k}}
:       &&\text{(@cref:{lemma:1.15})} \\
:       &= \sum_{a \in A} \cent{X_a}{X_{<a}}
:   \end{align*}
:   Therefore,
:   \begin{align*}
:       \sum_{A \in \mathcal{A}} \ent{X_A}
:       &\ge \sum_{A \in \mathcal{A}} \sum_{a \in A}
:       \cent{X_a}{X_{<a}} \\
:       &\ge r \sum_{a = 1}^n \cent{X_a}{X_{<a}} \\
:       &= r \ent X
:       \qedhere
:   \end{align*}


Alternative version:


> [!lemma] Shearer, expectation version
> [label: lemma:4.2]
>
> Assuming that:
>
>   - $X = (X_1, \ldots, X_n)$ a random variable
>   - $A \subset [n]$ a randomly chosen subset of $[n]$, according to some
>     probability distribution (don't need any independence conditions!)
>   - for each $i \in [n]$, $\Pbb[i \in A] \ge \mu$
>
> Then
> $$
>     \ent X
>     \le \mu^{-1} \Ebb_A \ent{X_A}
>     .
> $$

Proof:
:   As before,
:   $$
:       \ent{X_A}
:       \ge \sum_{a \in A} \cent{X_a}{X_{< a}}
:       .
:   $$
:   So
:   \begin{align*}
:       \Ebb_A \ent{X_A}
:       &\ge \Ebb_A \sum_{a \in A} \cent{X_a}{X_{< a}}
:       \\
:       &\ge \mu \sum_{a = 1}^n \cent{X_a}{X_{<a}} \\
:       &= \mu \ent X
:   \end{align*}


> [!definition] $P_A$
> Let $E \subset \Zbb^n$ and let $A \subset [n]$. Then we write $P_A E$ for the
> set of all $u \in \Zbb$ such that there exists $v \in \Zbb^{[n] \setminus A}$
> such that $[u, v] \in E$, where $[u, v]$ is $u$ suitably intertvined with $v$
> (i.e. $u \cup v$ as functions).


> [!corollary]
> [label: coro:4.3]
>
> Assuming that:
>
>   - $E \subset \Zbb^n$
>   - $\mathcal{A}$ a family of subsets of $[n]$ such that every $i \in [n]$ is
>     contained at least $r$ sets $A \in \mathcal{A}$
> Then
> $$
>     |E|
>     \le \prod_{A \in \mathcal{A}} |P_A E|^{\frac{1}{r}}
>     .
> $$


Proof:
:   Let $X$ be a uniform random element of $E$. Then by @nameref:{lemma:4.1},
:   $$
:       \ent X
:       \le \frac{1}{r} \sum_{A \in \mathcal{A}}
:       \ent{X_A}
:       .
:   $$
:   But $X_A$ tkaes values in $P_A E$, so
:   $$
:       \ent{X_A}
:       \le \log|P_A X
:       ,
:   $$
:   so
:   $$
:       \log|E|
:       \le \frac{1}{r} \sum_A \log|P_A E|
:       .
:   $$


If $\mathcal{A} = \{[n] \setminus \{i\} : i = 1, \ldots, n\}$ we get
$$
    |E|
    \le \prod_{i = 1}^{n} |P_{[n] \setminus \{i\}} E|^{\frac{1}{n - 1}}
    .
$$

This case is the discrete Loomis-Whitney theorem.


> [!theorem]
> [label: thm:4.4]
>
> Assuming that:
>
>   - $G$ a graph with $m$ edges
>
> Then
> $G$ has at most $\frac{(2m)^{\frac{3}{2}}}{6}$ triangles.


Is this bound natural? Yes: if $m = {n \choose 2}$, and we consider a complete
graph on $n$ vertices, then we get approximately $\frac{(2m)^{\frac{2}{3}}}{6}$
triangles.


Proof:
:   Let $(X_1, X_2, X_3)$ be a random ordered triangle (without loss of
:   generality $G$ has a triangle so that this is possible).
:   
:   Let $t$ be the number of triangles in $G$. By @nameref:{lemma:4.1},
:   $$
:       \log(6t)
:       = \ent{X_1, X_2, X_3}
:       \le \half (\ent{X_1, X_2} + \ent{X_1, X_3} +
:       \ent{X_2, X_3})
:       .
:   $$
:   Each edge $\ent{X_i, X_j}$ is supported in the set of edges $G$, given a
:   direction, i.e.
:   $$
:       \half (\ent{X_1, X_2} + \ent{X_1, X_3} + \ent{X_2, X_3})
:       \le \frac{3}{2} \cdot \log(2m)
:       .
:   $$


> [!definition]
> Let $X$ be a set of size $n$ and let $\mathcal{G}$ be a set of graphs with
> vertex set $X$. Then $\mathcal{G}$ is *$\Delta$-intersecting* (read as
> "triangle-intersecting") if for all $G_1, G_2 \in \mathcal{G}$, $G_1 \cap G_2$
> contains a triangle.


> [!theorem]
> [label: thm:4.5]
>
> Assuming that:
>
>   - $|V| = n$
>   - $\mathcal{G}$ a tint family with vertex
>     set $V$
>
> Then
> $\mathcal{G}$ has size at most $2^{{n \choose 2} - 2}$.


Proof:
:   Let $X$ be chosen uniformly at random from $\mathcal{G}$. We write $V^{(2)}$
:   for the set of (unordered) pairs of elements of $V$. Think of any $G \in
:   \mathcal{G}$ as a function from $V^{(2)}$ to $\{0, 1\}$. So $X = (X_e : e
:   \in V^{(2)})$.
:   
:   For each $R \subset V$, let $G_R$ be the graph $K_R \cup K_{V \setminus R}$
:   <div class='text-center'>
:     ![[https://danielnaylor.uk/notes/III/Lent/EMC/HTML/images/ac52c73cf5694a15.png|60%]]
:   </div>
:   For each $R$, we shall look at the projection $X_{G_R}$, which we can think
:   of as taking values in the set $\{G \cap G_R : G \in \mathcal{G}\} \eqdef
:   \mathcal{G}_R$.
:   
:   Note that if $G_1, G_2 \in \mathcal{G}$, $R \subset [n]$, then $G_1 \cap G_2
:   \cap G_R \neq \emptyset$, since $G_1 \cap G_2$ contains a triangle, which
:   must intersect $G_R$ by Pigeonhole Principle.
:   
:   Thus, $\mathcal{G}_R$ is an intersecting family, so it has size at most
:   $2^{|E(G_R)| - 1}$. By @nameref:{lemma:4.2},
:   \begin{align*}
:       \ent X
:       &\le 2 \Ebb_R \ent{X_{G_R}}
:       &&(\text{since each $e$ belongs to $G_R$ with probability $1/2$}) \\
:       &\le 2\Ebb_R (|E(G_R)| - 1) \\
:       &= 2 \left( \half {m \choose 2} - 1 \right) \\
:       &= {n \choose 2} - 2
:   \end{align*}


> [!definition] Edge-boundary
> Let $G$ be a graph and let $A \subset V(G)$. The *edge-boundary* $\partial A$
> of $A$ is the set of edges $xy$ such that $y \notin A$.
> 
> If $G = \Zbb^n$ or $\{0, 1\}^n$ and $i \in [n]$, then the $i$-th boundary
> $\partial_i A$ is the set of edges $xy \in \partial A$ such that $x - y = \pm
> e_i$, i.e. $\partial_i A$ consists of deges pointing in direction $i$.


> [!theorem] Edge-isoperimetric inequality in $Z^n$
> [label: thm:4.6]
>
> Assuming that:
>
>   - $A \subset \Zbb^n$ a finite set
>
> Then
> $|\ebound A| \ge 2n|A|^{\frac{n - 1}{n}}$.


Proof:
:   By the thm:dlw inequality,
:   \begin{align*}
:       |A|
:       &\le \prod_{i = 1}^n |P_{[n] \setminus \{i\}}
:       A|^{\frac{1}{n - 1}} \\
:       &= \left( \prod_{i = 1}^n |P_{[n] \setminus
:       \{i\}} A|^{\frac{1}{n}} \right)^{\frac{n}{n -
:       1}} \\
:       &\le \left( \frac{1}{n} \sum_{i = 1}^n |P_{[n]
:       \setminus \{i\}} A| \right)^{\frac{n}{n - 1}}
:   \end{align*}
:   But $|\ebound_i A| \ge 2|P_{[n] \setminus \{i\}} A|$ since each fibre
:   contributes at least 2.
:   
:   So
:   \begin{align*}
:       |A|
:       &\le \left( \frac{1}{2n} \sum_{i = 1}^{n}
:       |\ebound_i A| \right)^{\frac{n}{n - 1}} \\
:       &= \left( \frac{1}{2n} |\ebound A|
:       \right)^{\frac{n}{n - 1}}
:       \qedhere
:   \end{align*}


%%FORMATTED UP TO HERE%%

> [!theorem] Edge-isoperimetric inequality in the cube
> [label: thm:4.7]
>   Assuming that:
>
> - $A \subset \{0, 1\}^n$ (where we take the
>   usual graph)
> Then
> $|\ebound A| \ge |A| (n - \log |A|)$.

> [!proof]
> Let $X$ be a uniform random element of $A$ and
> write $X = (X_1, \ldots, X_n)$. Write
> $X_{\setminus i}$ for $(X_1, \ldots, X_{i - 1},
> X_{i + 1}, \ldots, X_n)$. By
> @nameref:{lemma:4.1},
> \begin{align*}
>   \ent X
>   &\le \frac{1}{n - 1} \sum_{i = 1}^{r}
>   \ent{X_{\setminus i}} \\
>   &= \frac{1}{n - 1} \sum_{i = 1}^{n} \ent X -
>   \cent{X_i}{X_{\setminus i}}
> \end{align*}
> Hence
> $$
>   \sum_{i = 1}^{n}  \cent{X_i}{X_{\setminus i}}
>   \le \ent X
> .
> $$
> Note
> $$
>   \cent{X_i}{X_{\setminus i} = u}
>   = \begin{cases}
>     1 & |P_{[n] \setminus \{i\}}^{-1}(u)| = 2 \\
>     0 & |P_{[n] \setminus \{i\}}^{-1}(u)| = 1
>   \end{cases}
> $$
> The number of points of the second kind is
> $|\partial_i A|$, so $\cent{X_i}{X_{\setminus
> i}} = 1 - \frac{|\partial_i A|}{|A|}$. So
> \begin{align*}
>   \ent X
>   &\ge \sum_{i = 1}^{n} \left( 1 -
>   \frac{|\ebound_i A|}{|A|} \right) \\
>   &= n - \frac{|\ebound A|}{|A|}
> \end{align*}
> Also, $\ent X = \log |A|$. So we are done.

> [!definition] Lower shadow
> 
> Let $\mathcal{A}$ be a family of sets of size
> $d$. The *lower shadow* $\partial
> \mathcal{A}$ is $\{B : |B| = d - 1, \exists A
> \in \mathcal{A}, B \subset A\}$.

> [!notation]
> 
> Let $h(x) = x\log \frac{1}{x} + (1 - x) \log
> \frac{1}{1 - x}$ (for $x \in [0, 1]$).

> [!theorem] Kruskal-Katona
>   Assuming that:
>
> - $|\mathcal{A}| = {t \choose d} = \frac{t(t -
>   1) \cdots (t - d - 1)}{d!}$ for some real
>   number $t$
> Then
> $|\shadow \mathcal{A}| \ge {t \choose d - 1}$.

> [!proof]
> Let $X = (X_1, \ldots, X_d)$ be a random
> ordering of the elements of a uniformly random
> $A \in \mathcal{A}$. Then
> $$
>   \ent X = \log\left(d! {t \choose d}\right)
> .
> $$
> Note that $(X_1, \ldots, X_{d - 1})$ is an
> ordering of the elements of some $B \in \shadow
> \mathcal{A}$, so
> $$
>   \ent{X_1, \ldots, X_{d - 1}}
>   \le \log\left((d - 1)! |\shadow \mathcal{A}|\right)
> .
> $$
> So it's enough to show
> $$
>   \ent{X_1, \ldots, X_{d - 1}}
>   \ge \log\left((d - 1)! {t \choose d - 1}\right)
> .
> $$
> Also,
> $$
>   \ent X
>   = \ent{X_1, \ldots, X_{d - 1}}
>   + \cent{X_d}{X_1, \ldots, X_{d - 1}}
> $$
> and
> $$
>   \ent X
>   = \ent{X_1}
>   + \cent{X_2}{X_1}
>   + \cdots
>   + \cent{X_d}{X_1, \ldots, X_{d - 1}}
> .
> $$
> We would like an *upper bound* for
> $\ent{X_d}{X_{<d}}$. Our strategy will be to
> obtain a *lower bound* for
> $\cent{X_k}{X_{<k}}$ in terms of $\cent{X_{k +
> 1}}{X_{< k + 1}}$. We shall prove that
> $$
>   2^{\cent{X_k}{X_{< k}}} \ge 2^{\cent{X_{k +
>   1}}{X_{< k + 1}}} + 1 \qquad \forall k
> .
> $$
> Let $T$ be chosen independently of $X_1, \ldots,
> X_{k - 1}$ with
> $$
>   T = \begin{cases}
>     0 & \text{probability $p$} \\
>     1 & \text{probability $1 - p$}
>   \end{cases}
> $$
> ($p$ will be chosen and optimised later).
> 
> Given $X_1, \ldots, X_{k - 1}$, let
> $$
>   X^* = \begin{cases}
>     X_{k + 1} & T = 0 \\
>     X_k & T = 1
>   \end{cases}
> $$
> Note that $X_k$ and $X_{k + 1}$ have the same
> distribution (given $X_1, \ldots, X_{k - 1}$),
> so $X^*$ does as well. Then
> \begin{align*}
>   \cent{X_k}{X_{<k}}
>   &= \cent{X^*}{X_{< k}} \\
>   &\ge \cent{X^*}{X_{\le k}}
>   &&\text{(@nameref:{submod})} \\
>   &= \cent{X^*, T}{X_{\le k}}
>   &&\text{($X_{\le k}$ and $X^*$ determine $T$)}
>   \\
>   &= \cent{T}{X_{\le k}} + \cent{X^*}{T, X_{\le
>   k}}
>   &&\text{(additivity)}
>   \\
>   &= \ent T
>   + p \cent{X_{k + 1}}{X_1, \ldots, X_k} \\
>   &~~~+ (1 - p) \cent{X_k}{X_1, \ldots, X_k} \\
>   &= \h(p) + ps
> \end{align*}
> 
> where $\h(p) = p \log \frac{1}{p} + (1 - p) \log
> \frac{1}{1 - p}$ and $s = \cent{X_{k + 1}}{X_1,
> \ldots, X_k}$.
> 
> It turns out that this is maximised when $p =
> \frac{2^s}{2^s + 1}$. Then we get
> $$
>   \frac{2^s}{2^s + 1} (\log(2^s + 1) - \log 2^s)
>   + \frac{\log(2^s + 1)}{2^s + 1} +
>   \frac{s2^s}{2^s + 1}
>   = \log(2^s + 1)
> .
> $$
> This proves the claim.
> 
> Let $r = 2^{\cent{X_d}{X_1, \ldots, X_{d -
> 1}}}$. Then
> \begin{align*}
>   \ent X
>   &= \ent{X_1} + \cdots + \cent{X_d}{X_1,
>   \ldots, X_{d - 1}} \\
>   &\ge \log r + \log(r + 1) + \cdots + \log(r +
>   d - 1) \\
>   &= \log \left( \frac{(r + d - 1)!}{(r - 1)!}
>   \right) \\
>   &= \log \left( d! {r + d - 1 \choose d} \right)
> \end{align*}
> Since $\ent X = \log \left( d! {t \choose d}
> \right)$, it follows that
> $$
>   r + d - 1 \le t, \qquad r \le t + 1 - d
> .
> $$
> It follows that
> \begin{align*}
>   \ent{X_1, \ldots, X_{d - 1}}
>   &= \log \left( d! {t \choose d} \right) - \log
>   r \\
>   &\ge \log \left( d! \frac{t!}{d!(t - d)!(t + 1
>   - d)} \right) \\
>   &= \log \left( (d - 1)! {t \choose d - 1} \right)
>   \qedhere
> \end{align*}

# The union-closed conjecture

> [!definition] Union-closed
> 
> Let $\mathcal{A}$ be a (finite) family of sets.
> Say that $\mathcal{A}$ is *union closed* if
> for any $A, B \in \mathcal{A}$, we have $A \cup B
> \in \mathcal{A}$.

> [!conjecture]
> If $\mathcal{A}$ is a non-empty uclosed
> family, then there exists $x$ that belongs to at
> least $\half |\mathcal{A}|$ sets in
> $\mathcal{A}$.

> [!theorem] Justin Gilmer
> 
> There exists $c > 0$ such that if $\mathcal{A}$
> is a uclosed family, then there exists $x$
> that belongs to at least $c|\mathcal{A}|$ of the
> sets in $\mathcal{A}$.

Justin Gilmer's constant was about
$\frac{1}{100}$.

His method has a "natural barrier" of $\frac{3 -
\sqrt{5}}{2}$.

We will briefly and "informally" discuss this.

A reason for this is that if we weaken the
property uclosed to "almost union-closed"
(if we pick two elements randomly, then with high
probability the union is in the family), then
$\frac{3 - \sqrt{5}}{2}$ is the right bound.

Let $\mathcal{A} = [n]^{(pn)} \cup [n]^{(\ge (2p -
p^2 - o(1))n)}$. With high probability, if $A, B$
are random elements of $[n]^{(pn)}$, then $|A \cup
B| \ge (2 p -p^2 - o(1))n$.

If $1 - (2p - p^2 - o(1)) = p$ then almost all of
$\mathcal{A}$ is $[n]^{(pn)}$.
<div class='text-center'>
  ![[https://danielnaylor.uk/notes/III/Lent/EMC/HTML/images/3dc18982fa724acf.png|30%]]
</div>
One of the roots of the quadratic $1 - 3p + p^2 =
0$ is $p = \frac{3 - \sqrt{5}}{2}$.

If we want to prove gilmer, it is natural
to let $A, B$ be independent uniformly random
elements of $\mathcal{A}$ and to consider $\ent{A
\cup B}$. Since $\mathcal{A}$ is uclosed, $A
\cup B \in \mathcal{A}$, so $\ent{A \cup B} \le
\log|\mathcal{A}|$. Now we would like to get a
lower bound for $\ent{A \cup B}$ assuming that no
$x$ belongs to more than $p|\mathcal{A}|$ sets in
$\mathcal{A}$.
$$
  \h(xy)
  \ge c(x\h(y) + y\h(x)),
  \qquad
  \h(x^2)
  \ge 2cx\h(x)
.
$$

> [!lemma]
> [label: lemma:5.1]
>   Assuming that:
>
> - $c > 0$ is such that
>   $$
>     \h(xy) \ge c(x\h(y) + y\h(x))
>   $$
>   for every $x, y \in [0, 1]$
> - $\mathcal{A}$ is a family of sets such that
>   every element (of $\bigcup \mathcal{A}$) belongs
>   to fewer than $p|\mathcal{A}|$ members of $\mathcal{A}$
> Then
> $\ent{A \cup B} > c(1 - p)(\ent A + \ent B)$.

> [!proof]
> Think of $A, B$ as characteristic functions.
> Write $A_{< k}$ for $(A_1, \ldots, A_{k - 1})$
> etc. By the @nameref:{lemma:1.3} it is enough to
> prove for every $k$ that
> $$
>   \cent{(A \cup B)_k}{(A \cup B)_{<k}}
>   > c(1 - p)(\cent{A_k}{A_{<k}} +
>   \cent{B_k}{B_{<k}})
> .
> $$
> By @nameref:{submod},
> $$
>   \cent{(A \cup B)_k}{(A \cup B)_{< k}}
>   \ge \cent{(A \cup B)_k}{A_{<k}, B_{<k}}
> .
> $$
> For each $u, v \in \{0, 1\}^{k - 1}$ write $p(u)
> = \Pbb(A_k = 0 \mid A_{< k} = u)$, $q(v) =
> \Pbb(B_k = 0 \mid B_{< k} = v)$.
> 
> Then
> $$
>   \cent{(A \cup B)_k}{A_{<k} = u, B_{< k} = v}
>   = \h(p(u)q(v))
> $$
> which by hypothesis is at least
> $$
>   c( p(u) \h(q(v)) + q(v) \h(p(u)) )
> .
> $$
> So
> $$
>   \cent{(A \cup B)_k}{(A \cup B)_{<k}}
>   \ge c \sum_{u, v} \Pbb(A_{< k} = u)
>   \Pbb(B_{<k} = v) \left( p(u) \h(q(v)) + q(v)
>   \h(p(u)) \right)
> .
> $$
> But
> $$
>   \sum_u \Pbb(A_{< k} = u) \Pbb(A_k = 0 \mid
>   A_{< k} = u)
>   = \Pbb(A_k = 0)
> $$
> and
> $$
>   \sum_v \Pbb(B_{<k} = v) \h(q(v))
>   = \sum_v \Pbb(B_{<k} = v) \cent{B_k}{B_{< k} =
>   v}
>   = \cent{B_k}{B_{<k}}
> .
> $$
> Similarly for the other term, so the RHS equals
> $$
>   c(\Pbb(A_k = 0) \cent{B_k}{B_{<k}} + \Pbb(B_k =
>   0) \cent{A_k}{A_{<k}})
> ,
> $$
> which by hypothesis is greater than
> $$
>   c(1 - p)(\cent{A_k}{A_{<k}} + \cent{B_k}{B_{<k}})
> $$
> as required.

This shows that if $\mathcal{A}$ is uclosed,
then $c(1 - p) \le \half$, so $p \ge 1 -
\frac{1}{2c}$. Non-trivial as long as $c > \half$.

We shall obtain $\frac{1}{\sqrt{5} - 1}$. We start
by proving the diagonal case -- i.e. when $x =
y$.

> [!lemma] Boppana
> [label: lemma:5.2]
> For every $x \in [0, 1]$,
> $$
>   \h(x^2) \ge \phi x \h(x)
> .
> $$

> [!proof]
> Write $\psi$ for $\phi^{-1} = \frac{\sqrt{5} -
> 1}{2}$. Then $\psi^2 = 1 - \psi$, so $\h(\psi^2)
> = \h(1 - \psi) = \h(\psi)$ and $\phi \psi = 1$,
> so $\h(\psi^2) = \phi\psi \h(\psi)$. Equality also
> when $x = 0, 1$.
> <div class='text-center'>
>   ![[https://danielnaylor.uk/notes/III/Lent/EMC/HTML/images/e5dfb88e0fc54db3.png|60%]]
> </div>
> Toolkit:
> \begin{align*}
>   \ln 2 \h(x)
>   &= -x \ln x - (1 - x) \ln (1 - x) \\
>   \ln 2 \h'(x)
>   &= -\ln x - 1 + \ln(1 - x) + 1 \\
>   &= \ln(1 - x) - \ln x \\
>   \ln 2 \h''(x)
>   &= -\frac{1}{x} - \frac{1}{1 - x} \\
>   \ln 2 \h'''(x)
>   &= \frac{1}{x^2} - \frac{1}{(1 - x)^2}
> \end{align*}
> Let $f(x) = \h(x^2) - \phi x \h(x)$. Then
> \begin{align*}
>   f'(x)
>   &= 2x\h'(x^2) - \phi \h(x) - \phi x \h'(x) \\
>   f''(x)
>   &= 2\h'(x^2) + 4x^2 \h''(x^2) - 2\phi\h'(x) -
>   \phi x \h''(x) \\
>   f'''(x)
>   &= 4x \h''(x^2) + 8x \h''(x^2) + 8x^3\h'''(x^2)
>   - 3\phi\h''(x) - \phi x\h'''(x) \\
>   &= 12x \h''(x^2) + 8x^3 \h'''(x^2) - 3\phi
>   \h''(x) - \phi x \h'''(x) \\
> \end{align*}
> So
> \begin{align*}
>   \ln 2 f'''(x)
>   &= \frac{-12x}{x^2(1 - x^2)}
>   + \frac{8x^3(1 - 2x^2)}{x^4(1 - x^2)^2}
>   + \frac{3\phi}{x(1 - x)}
>   - \frac{\phi x(1 - 2x)}{x^2(1 - x)^2} \\
>   &= \frac{-12}{x(1 - x^2)}
>   + \frac{8(1 - 2x^2)}{x(1 - x^2)^2}
>   + \frac{3\phi}{x(1 - x)}
>   - \frac{\phi(1 - 2x)}{x(1 - x)^2} \\
>   &= \frac{-12(1 - x^2) + 8(1 - 2x^2) + 3\phi(1
>   - x)(1+  x)^2 - \phi(1 - 2x)(1 + x)^2}
>   {x(1 - x)^2(1 + x)^2}
> \end{align*}
> This is zero if and only if
> $$
>   -12 + 12x^2 + 8 - 16x^2 + 3\phi(1 + x - x^2
>   -x^3) - \phi(1 - 3x^2 - 2x^3)
>   = 0
> $$
> which simplifies to
> $$
>   -\phi x^3 - 4x^2 + 3\phi x - 4 + 2\phi = 0
> .
> $$
> 
> Since this is a cubic with negative leading
> coefficient and constant term, it has a negative
> root, so it has at most two roots in $(0, 1)$.
> It follows (using Rolle's theorem) that $f$ has
> at most five roots in $[0, 1]$, up to
> multiplicity.
> 
> But
> $$
>   f'(x)
>   = 2x(\log (1 - x^2) - \log x^2)
>   + \phi(x \log x + (1 - x) \log (1 - x))
>   - \phi x(\log(1 - x) - \log x)
> .
> $$
> So $f'(0) = 0$, so $f$ has a double root at $0$.
> 
> We can also calculate (using $\psi^2 + \psi =
> 1$):
> \begin{align*}
>   f'(\psi)
>   &= 2\psi(\log \psi - 2\log \psi) + \phi(\psi
>   \log \psi + 2(1 - \psi)\log \psi)
>   - (2\log \psi - \log \psi) \\
>   &= -2\psi \log \psi + \log \psi + 2\phi \log
>   \psi - 2\log \psi - \log \psi \\
>   &= 2\log \psi(-\psi + \phi - 1) \\
>   &= 2\phi \log \psi(-\psi^2 + 1 - \psi) \\
>   &= 0
> \end{align*}
> So there's a double root at $\psi$.
> 
> Also, note $f(1) = 0$.
> 
> So $f$ is either non-negative on all of $[0, 1]$
> or non-positive on all of $[0, 1]$.
> 
> If $x$ is small,
> \begin{align*}
>   f(x)
>   &= x^2 \log \frac{1}{x^2}
>   + (1 - x^2) \log \frac{1}{1 - x^2}
>   - \phi x \left( x \log \frac{1}{x} + (1 - x)
>   \log \frac{1}{1 - x} \right) \\
>   &= 2x^2 \log \frac{1}{x} - \phi x^2 \log
>   \frac{1}{x} + O(x^2)
> \end{align*}
> so there exists $x$ such that $f(x) > 0$.

> [!lemma]
> [label: lemma:5.3]
> The function $f(x, y) = \frac{\h(xy)}{x\h(y) +
> y\h(x)}$ is minimised on $(0, 1)^2$ at a point
> where $x = y$.

> [!proof]
> We can extend $f$ continuously to the boundary
> by setting $f(x, y) = 1$ whenever $x$ or $y$ is
> $0$ or $1$. To see this, note first that it's
> valid if neither $x$ nor $y$ is $0$.
> <div class='text-center'>
>   ![[https://danielnaylor.uk/notes/III/Lent/EMC/HTML/images/49b9b6ad365d4367.png|15%]]
> </div>
> If either $x$ or $y$ is small, then
> \begin{align*}
>   \h(xy)
>   &= -xy (\log x + \log y)
>   + O(xy) \\
>   x\h(y) + y\h(x)
>   &= -x(y \log y + O(y)) - y(x \log x + O(x)) \\
>   &= h(x) + O(xy)
> \end{align*}
> So it tends to $1$ again.
> 
> One can check that $f \left( \half, \half
> \right) < 1$, so $f$ is minimised somewhere in
> $(0, 1)^2$.
> 
> Let $(x^*, y^*)$ be a minimum with $f(x^*, y^*)
> = \alpha$.
> 
> Let $g(x) = \frac{h(x)}{x}$ and note that
> $$
>   f(x, y) = \frac{g(xy)}{g(x) + g(y)}
> .
> $$
> Also,
> $$
>   g(xy) - \alpha (g(x) + g(y)) \ge 0
> $$
> with equality at $(x^*, y^*)$. So the partial
> derivatives of LHS are both $0$ at $(x^*, y^*)$.
> \begin{align*}
>   y^* g'(x^* y^*) - \alpha g'(x^*)
>   &= 0 \\
>   x^* g'(x^* y^*) - \alpha g'(y^*)
>   &= 0
> \end{align*}
> So $x^* g'(x^*) = y^* g'(y^*)$. So it's enough
> to prove that $x g'(x)$ is an injection.
> $g'(x) = \frac{\h'(x)}{x} - \frac{\h(x)}{x^2}$,
> so
> \begin{align*}
>   xg'(x)
>   &= \h'(x) - \frac{\h(x)}{x} \\
>   &= \log (1 - x) - \log x + \frac{x\log x + (1
>   - x) \log (1 - x)}{x} \\
>   &= \frac{\log(1 - x)}{x}
> \end{align*}
> Differentiating gives
> $$
>   \frac{-1}{x(1 - x)} - \frac{\log(x - 1)}{x^2}
>   = \frac{-x - (1 - x) \log(1 - x)}{x^2(1 - x)}
> .
> $$
> The numerator differentiates to $-1 + 1 + \log(1
> - x)$, which is negative everywhere. Also, it
> equals $0$ at $0$. So it has a constant sign.

Combining this with @cref:{lemma:5.2}, we get that
$$
  \h(xy)
  \ge \frac{\phi}{2} (x\h(y) + y\h(x))
.
$$
This allows us to take $1 - \frac{1}{\phi} = 1 -
\frac{\sqrt{5} - 1}{2} = \frac{3 - \sqrt{5}}{2}$.

# Entropy in additive combinatorics

We shall need two "simple" results from additive
combinatorics due to Imre Ruzsa.

> [!definition] Sum set / difference set / etc
> Let $G$ be an abelian group and let $A, B \subset
> G$.
> 
> The *sumset* $A + B$ is the set $\{x + y :
> x \in A, y \in B\}$.
> 
> The *difference set* $A - B$ is the set
> $\{x - y : x \in A, y \in B\}$.
> 
> We write $2A$ for $A + A$, $3A$ for $A + A + A$,
> etc.

> [!definition] Ruzsa distance
> 
> The *Ruzsa distance* $d(A, B)$ is
> $$
>   \frac{|A - B|}{|A|^{\half} |B|^{\half}}
> .
> $$

> [!lemma] Ruzsa triangle inequality
> [label: lemma:6.1]
> $\ruzd AC \le \ruzd AB + \ruzd BC$.

> [!proof]
> This is equivalent to the statement
> $$
>   |A - C| |B|
>   \le |A - B| |B - C|
> .
> $$
> For each $x \in A - C$, pick $a(x) \in A$, $c(x)
> \in C$ such that $a(x) - c(x) = x$. Define a map
> \begin{align*}
>   \phi : (A - C) \times B
>   &\to (A - B, B - C) \\
>   (x, b)
>   &\mapsto (a(x) - b, b - c(x))
> \end{align*}
> Adding the coordinates of $\phi(x, b)$ gives
> $x$, so we can calculate $a(x)$ (and $c(x)$)
> from $\phi(x, b)$, and hence can calculate $b$.
> So $\phi$ is an injection.

> [!lemma] Ruzsa covering lemma
> [label: lemma:6.2]
>   Assuming that:
>
> - $G$ an abelian group
> - $A, B$ finite subsets of $G$
> Then
> $A$ can be covered by at most $\frac{|A +
> B|}{|B|}$ translates of $B - B$.

> [!proof]
> Let $\{x_1, \ldots, x_k\}$ be a maximal subset
> of $A$ such that the sets $x_i + B$ are
> disjoint.
> 
> Then if $a \in A$, there exists $i$ such that
> $(a + B) \cap (x_i + B) \neq \emptyset$. Then $a
> \in x_i + B - B$.
> 
> So $A$ can be covered by $k$ translates of $B -
> B$. But
> $$
>   |B|k
>   = |\ub{\{x_1, \ldots, x_k\} + B}_{\subset A +
>   B}|
>   \le |A + B|
>   .
>   \qedhere
> $$

Let $X$, $Y$ be discrete random variables taking
values in an abelian group. What is $X + Y$ when
$X$ and $Y$ are independent?

For each $z$, $\Pbb(X + Y = z) = \sum_{x + y = z}
\Pbb(X = x)\Pbb(Y = y)$. Writing $p_x$ and $q_y$
for $\Pbb(X = x)$ and $\Pbb(Y = y)$ respectively,
this givesim $\sum_{x + y = z} p_x q_y = p * q(z)$
where $p(x) = p_x$ and $q(y) = z_y$.

So, sums of independent random variables
$\leftrightarrow$ convolutions.

> [!definition] Entropic Ruzsa distance
> 
> Let $G$ be an abelian group and let $X$, $Y$ be
> $G$-valued random variables. The \emph{entropic
> Ruzsa distance} $d[X; Y]$ is
> $$
>   \ent{X' - Y'} - \half \ent X - \half \ent Y
> $$
> where $X'$, $Y'$ are independent copies of $X$
> and $Y$.

> [!lemma]
> [label: lemma:6.3]
>   Assuming that:
>
> - $A$, $B$ are finite subsets of $G$
> - $X$, $Y$ are uniformly distributed on $A$, $B$
>   respectively
> Then
> $$
>   \entd XY
>   \le \log \ruzd AB
> .
> $$

> [!proof]
> Without loss of generality $X$, $Y$ are
> indepent. Then
> \begin{align*}
>   \entd X Y
>   &= \ent{X - Y} - \half \ent X - \half \ent Y
>   \\
>   &\le \log |A - B| - \half \log A - \half \log
>   B \\
>   &= \log \ruzd AB
>   \qedhere
> \end{align*}

> [!lemma]
> [label: lemma:6.4]
>   Assuming that:
>
> - $X$, $Y$ are $G$-valued random variables
> Then
> $$
>   \ent{X + Y}
>   \ge \max \{\ent X, \ent Y\}
>   - \muti XY
> .
> $$

> [!proof]
> \begin{align*}
>   \ent{X + Y}
>   &\ge \cent{X + Y}{Y}
>   &&\text{(by @nameref:{subadd})} \\
>   &= \ent{X + Y, Y} - \ent Y \\
>   &= \ent{X, Y} - \ent Y \\
>   &= \ent X + \ent Y - \ent Y - \muti XY \\
>   &= \ent X - \muti XY
> \end{align*}
> By symmetry we also have
> $$
>   \ent{X + Y}
>   \ge \ent Y - \muti XY
>   .
>   \qedhere
> $$

> [!corollary]
> Assuming that:
> 
>   -  $X$, $Y$ are $G$-valued random variables
> 
> Then:
> $$
>   \ent{X - Y}
>   \ge \max \{\ent X, \ent Y\}
>   - \muti XY
> .
> $$

> [!corollary]
> [label: coro:6.5]
>   Assuming that:
>
> - $X$, $Y$ are $G$-valued random variables
> Then
> $$
>   \entd XY \ge 0
> .
> $$

> [!proof]
> Without loss of generality $X$, $Y$ are
> independent. Then $\muti XY = 0$, so
> \begin{align*}
>   \ent{X - Y}
>   &\ge \max \{\ent X, \ent Y\} \\
>   &\ge \half (\ent X + \ent Y)
>   \qedhere
> \end{align*}

> [!lemma]
> [label: lemma:6.6]
>   Assuming that:
>
> - $X$, $Y$ are $G$-valued random variables
> Then
> \begin{iffc}
>   \lhs
>   $\entd XY = 0$
>   \rhs
>   there is some (finite) subgroup $H$ of $G$
>   such that $X$ and $Y$ are uniform on cosets of
>   $H$.
> \end{iffc}

Iffproof:
=>: If $X$, $Y$ are uniform on $x + H$, $y + H$, then
    $X' - Y'$ is uniform on $x - y + H$, so
    $$
        \ent{X' - Y'} = \ent X = \ent Y
        .
    $$
    So $\entd XY = 0$.

<=: Suppose that $X$, $Y$ are independent. ...

\begin{iffproof}
  \leftimpl
  If $X$, $Y$ are uniform on $x + H$, $y + H$,
  then $X' - Y'$ is uniform on $x - y + H$, so
  $$
    \ent{X' - Y'} = \ent X = \ent Y
  .
  $$
  So $\entd XY = 0$.

  \rightimpl
  Suppose that $X$, $Y$ are independent and
  $\ent{X - Y} = \half (\ent X + \ent Y)$.

  From the first line of the proof of
  @cref:{lemma:6.4}, it follows that $\cent{X -
  Y}{Y} = \ent{X - Y}$. Therefore, $X - Y$ and $Y$
  are independent. So for every $z \in A - B$ and
  every $y_1, y_2 \in B$,
  $$
    \Pbb(X - Y = z \mid Y = y_1)
    = \Pbb(X - Y = z \mid Y = y_2)
  $$
  where $A = \{x : p_x \neq 0\}$, $B = \{y : q_y
  \neq 0\}$, i.e. for all $y_1, y_2 \in B$,
  $$
    \Pbb(X = y_1 + z)
    = \Pbb(X = y_2 + z)
  .
  $$
  So $p_x$ is constant on $z + B$.

  In particular, $A \supset z + B$.

  By symmetry, $B \supset A - z$.

  So $A = B + z$ for any $z \in A - B$. So for
  every $x \in A$, $y \in B$, $A = B + x - y$, so
  $A - x = B - y$. So $A - x$ is the same for
  every $x \in A$. Therefore, $A - x = A - A$ for
  every $x \in A$.

  It follows that
  $$
    A - A + A - A
    = (A - x) - (A - x)
    = A - A
  .
  $$
  So $A - A$ is a subgroup. Also, $A = A - A + c$,
  so $A$ is a coset of $A - A$. $B = A + z$, so
  $B$ is also a coset of $A - A$.
\end{iffproof}

Recall @cref:{lemma:1.16}: If $Z = f(X) = g(Y)$,
then:
$$
  \ent{X + Y} + \ent Z
  \le \ent X + \ent Y
.
$$

> [!lemma] The entropic Ruzsa triangle inequality
> [label: lemma:6.7]
>   Assuming that:
>
> - $X$, $Y$, $Z$ are $G$-valued random variables
> Then
> $$
>   \entd XZ
>   \le \entd XY + \entd YZ
> .
> $$

> [!proof]
> We must show that (assuming without loss of
> generality that $X$, $Y$ and $Z$ are
> independent) that
> $$
>   \ent{X - Z} - \half \ent X - \half \ent Z
>   \le \ent{X - Y} - \half \ent X - \half \ent Y
>   + \ent{Y - Z} - \half \ent Y - \half \ent Z
> ,
> $$
> i.e. that
> $$
>   \ent{X - Z} + \ent Y
>   \le \ent{X - Y} + \ent{Y - Z}
>   \tag{$*$}
>   \label{lec11eq1}
> .
> $$
> Since $X - Z$ is a function of $(X - Y, Y - Z)$
> and is also a function of $(X, Z)$, we get using
> @cref:{lemma:1.16} that
> $$
>   \ent{X - Y, Y - Z, X, Z}
>   + \ent{X - Z}
>   \le \ent{X - Y, Y - Z} + \ent{X, Z}
> .
> $$
> This is the same as
> $$
>   \ent{X, Y, Z} + \ent{X - Z}
>   \le \ent{X, Z} + \ent{X - Y, Y - Z}
> .
> $$
> By independence, cancelling common terms and
> @nameref:{subadd}, we get \eqref{lec11eq1}.

> [!lemma] Submodularity for sums
> [label: lemma:6.8]
>   Assuming that:
>
> - $X$, $Y$, $Z$ are independent $G$-valued
>   random variables
> Then
> $$
>   \ent{X + Y + Z} + \ent Z
>   \le \ent{X + Z} + \ent{Y + Z}
> .
> $$

> [!proof]
> $X + Y + Z$ is a function of $(X + Z, Y)$ and
> also a function of $(X, Y + Z)$. Therefore
> (using @cref:{lemma:1.16}),
> $$
>   \ent{X + Z, Y X, Y + Z} + \ent{X + Y + Z}
>   \le \ent{X + Z, Y} + \ent{X, Y + Z}
> .
> $$
> Hence
> $$
>   \ent{X, Y, Z} + \ent{X + Y + Z}
>   \le \ent{X + Z} + \ent Y + \ent X + \ent{Y + Z}
> .
> $$
> By independence and cancellation, we get the
> desired inequality.

> [!lemma]
> [label: lemma:6.9]
>   Assuming that:
>
> - $G$ an abelian group
> - $X$ a $G$-valued random variable
> Then
> $$
>   \entd{X}{-X}
>   \le 2\entd{X}{X}
> .
> $$

> [!proof]
> Let $X_1$, $X_2$, $X_3$ be independent copies of
> $X$. Then
> \begin{align*}
>   \entd{X}{-X}
>   &= \ent{X_1 + X_2} - \half \ent{X_1} - \half
>   \ent{X_2} \\
>   &\le \ent{X_1 + X_2 - X_3} - \ent X \\
>   &\le \ent{X_1 - X_3} + \ent{X_2 - X_3} -
>   \ent{X_3} - \ent X \\
>   &= 2\entd{X}{X}
> \end{align*}
> (as $X_1, X_2, X_3$ are all copies of $X$).

> [!corollary]
> [label: lemma:6.10]
>   Assuming that:
>
> - $X$ and $Y$ are $G$-valued random variables
> Then
> $$
>   \entd{X}{-Y}
>   \le 5 \entd{X}{Y}
> .
> $$

> [!proof]
> \begin{align*}
>   \entd{X}{-Y}
>   &\le \entd XY + \entd{Y}{-Y} \\
>   &\le \entd XY + 2\entd YY \\
>   &\le \entd XY + 2(\entd YX + \entd XY) \\
>   &= 5 \entd XY
>   \qedhere
> \end{align*}

### Conditional Distances

> [!definition] Conditional distance
> 
> Let $X, Y, U, V$ be $G$-valued random variables
> (in fact, $U$ and $V$ don't have to be
> $G$-valued for the definition to make sense).
> Then the *conditional distance* is
> $$
>   d[X \mid U ; Y \mid V]
>   = \sum_{u, v} \Pbb[U = u] \Pbb[V = v] \entd{X
>   \mid U = u}{Y \mid V = v}
> .
> $$

The next definition is not completely standard.

> [!definition] Simultaneous conditional distance
> 
> Let $X, Y, U$ be $G$-valued random variables.
> The \emph{simultaneous conditional distance of
> $X$ to $Y$ given $U$} is
> $$
>   d[X ; Y \| U]
>   = \sum_u \Pbb[U = u] \entd{X \mid U = u}{Y
>   \mid U = u}
> .
> $$
> We say that $X'$, $Y'$ are \emph{conditionally
> independent trials} of $X$, $Y$ given $U$ if:
> 
>   -  $X'$ is distributed like $X$.
>   -  $Y'$ is distributed like $Y$.
>   -  For each $u \in U$, $X' \mid U = u$ is
>     distributed like $X \mid U = u$,
>   -  For each $u \in U$, $Y' \mid U = u$
>     is distributed like $Y \mid U = u$.
>   -  $X' \mid U = u$ and $Y' \mid U = u$ are
>     independent.
> 
> Then
> $$
>   d[X; Y \| U]
>   = \cent{X' - Y'}U - \half \cent{X'}U - \half
>   \cent{Y'}U
> $$
> (as can be seen directly from the formula).

> [!lemma] The entropic BSG theorem
> [label: lemma:6.11]
>   Assuming that:
>
> - $A$ and $B$ are $G$-valued random variables
> Then
> $$
>   \scentd{A}{B}{A+B}
>   \le 3 \muti AB + 2\ent{A + B} - \ent A - \ent
>   B
> .
> $$

> [!remark]
> The last few terms look like $2\entd{A}{-B}$.
> But they aren't equal to it, because $A$ and $B$
> aren't (necessarily) independent!

> [!proof]
> $$
>   \scentd{A}{B}{A + B}
>   = \cent{A' - B'}{A + B} - \half \cent{A'}{A +
>   B} - \half \cent{B'}{A + B}
> $$
> where $A'$, $B'$ are condindept of $A$,
> $B$ given $A + B$. Now calculate
> \begin{align*}
>   \cent{A'}{A + B}
>   &= \cent{A}{A + B} \\
>   &= \ent{A, A + B} - \ent{A + B} \\
>   &= \ent{A, B} - \ent{A + B} \\
>   &= \ent A + \ent B - \muti AB - \ent{A + B}
> \end{align*}
> Similarly, $\cent{B'}{A + B}$ is the same, so
> $\half \cent{A'}{A + B} + \half \cent{B'}{A +
> B}$ is also the same.
> $$
>   \cent{A' - B'}{A + B}
>   \le \ent{A' - B'}
> .
> $$
> Let $(A_1, B_1)$ and $(A_2, B_2)$ be
> conditionally independent trials of $(A, B)$
> given $A + B$. Then $\ent{A' - B'} = \ent{A_1 -
> B_2}$. By @nameref:{submod},
> \begin{align*}
>   \ent{A_1 - B_2}
>   &\le \ent{A_1 - B_2, A} + \ent{A_1 - B_2, B_1}
>   - \ent{A_1 - B_2, A_1, B_1} \\
>   \ent{A_1 - B_2, A_1}
>   &= \ent{A_1, B_2} \\
>   &\le \ent{A_1} + \ent{B_2} \\
>   &= \ent A + \ent B \\
>   \ent{A_1 - B_2, B_1}
>   &= \ent{A_2 - B_1, B_1}
>   &&\text{(since $A_1 + B_1 = A_2 + B_2$)} \\
>   &= \ent{A_2, B_1} \\
>   &\le \ent A + \ent B
> \end{align*}
> Finally,
> \begin{align*}
>   \ent{A_1 - B_2, A_1, B_1}
>   &= \ent{A_1, B_1, A_2, B_2} \\
>   &= \cent{A_1, B_1, A_2, B_2}{A + B}
>   + \ent{A + B} \\
>   &= 2\ent{A, B}{A + B} + \ent{A + B}
>   &&\text{(by conditional independence of $(A_1,
>   B_1)$ and $(A_2, B_2)$)} \\
>   &= 2\ent{A, B} - \ent{A + B} \\
>   &= 2\ent A + 2\ent B - 2\muti AB - \ent{A + B}
> \end{align*}
> Adding or subtracting as appropriate all these
> terms gives the required inequality.

%%# A proof of Martan's conjecture in $\Fbb_2^n$%%

We shall prove the following theorem.

> [!theorem] Green, Manners, Tao, Gowers
> [label: thm:7.1]
> There is a polynomial $p$ with the following
> property:
> 
> If $n \in \Nbb$ and $A \subset \Fbb_2^n$ is such
> that $|A + A| \le C|A|$, then there is a
> subspace $H \subset \Fbb_2^n$ of size at most
> $|A|$ such that $A$ is contained in the union of
> at most $p(C)$ translates of $H$. (Equivalently,
> there exists $K \subset \Fbb_2^n$, $|K| \le
> p(C)$ such that $A \subset K + H$).

This is known as "Polynomial Freiman--Ruzsa".

In fact, we shall prove the following statement.

> [!theorem] Entropic Polynomial Freiman--Ruzsa
> [label: thm:7.2]
> There exists an absolute constant $\alpha$
> satisfying the following:
> 
> Let $G = \Fbb_2^n$ and let $X, Y$ be $G$-valued
> random variables. Then there exists a subsgroup
> $H$ of $G$ such that
> $$
>   \entd{X}{U_H} + \entd{U_H}{Y}
>   \le \alpha \entd XY
> $$
> where $U_H$ is the uniform distribution on $H$.

> [!lemma]
> [label: lemma:7.3]
>   Assuming that:
>
> - $X$ a discrete random variable (and write
>   $p_x$ for $\Pbb(X = x)$)
> Then
> there exists $x$ such that $p_x \ge 2^{-\ent
> X}$.

> [!proof]
> If not, then
> $$
>   \ent X
>   = \sum_x p_x \log \left( \frac{1}{p_x} \right)
>   > \ent X \sum_x p_x
>   = \ent X
> ,
> $$
> contradiction.

> [!proposition]
> [label: prop:7.4]
> @cref:{thm:7.2} implies @cref:{thm:7.1}.

> [!proof]
> Let $A \subset \Fbb_2^n$, $|A + A| \le C|A|$.
> Let $X$ and $Y$ be independent copies of $U_A$.
> Then by @cref:{thm:7.2}, there exists $H$ (a
> subgroup) such that
> $$
>   \entd{X}{U_H} + \entd{U_H}{X}
>   \le \alpha \entd XY
> $$
> so
> $$
>   \entd{X}{U_H}
>   \le \frac{\alpha}{2} \entd XY
> .
> $$
> But
> \begin{align*}
>   \entd XY
>   &= \ent{U_A - U_A'} - \ent{U_A} \\
>   &= \ent{U_A + U_A'} - \ent{U_A}
>   &&\text{(characteristic 2)} \\
>   &\le \log (C|A|) - \log |A| \\
>   &= \log C
> \end{align*}
> So $\entd{X}{U_H} \le \frac{\alpha \log C}{2}$.
> Therefore
> \begin{align*}
>   \ent{X + U_H}
>   &\le \half \ent X + \half \ent{U_H} +
>   \frac{\alpha \log C}{2} \\
>   &= \half \log |A| + \half \log |H| +
>   \frac{\alpha \log C}{2}
> \end{align*}
> Therefore, by @cref:{lemma:7.3}, there exists $z$
> such that
> $$
>   \Pbb(X + U_H = z)
>   \ge |A|^{-\half} |H|^{-\half}
>   C^{-\frac{\alpha}{2}}
> .
> $$
> But
> $$
>   \Pbb(X + U_H = z)
>   = \frac{|A \cap (z - H)|}{|A| |H|} = \frac{|A
>   \cap (z + H)|}{|A| |H|}
> $$
> (using characteristic 2). So there exists $z \in
> G$ such that
> $$
>   |A \cap (z + H)| \ge C^{-\frac{\alpha}{2}}
>   |A|^{\half} |H|^{\half}
> .
> $$
> Let $B = A \cap (z + H)$. By the
> @nameref:{lemma:6.2}, we can cover $A$ by at most
> $\frac{|A + B|}{|B|}$ translates of $B + B$. But
> $B \subset z + H$ so $B + B \subset H + H = H$,
> so $A$ can be covered by at most $\frac{|A +
> B|}{|B|}$ translates of $H$.
> 
> But using $B \subset A$,
> $$
>   |A + B|
>   \le |A + A|
>   \le C|A|
> .
> $$
> So
> $$
>   \frac{|A + B|}{|B|}
>   \le \frac{C|A|}{C^{-\frac{\alpha}{2}}
>   |A|^{\half} |H|^{\half}}
>   = C^{\frac{\alpha}{2} + 1}
>   \frac{|A|^{\half}}{|H|^{\half}}
> .
> $$
> Since $B$ is contained in $z + H$,
> $$
>   |H|
>   \ge C^{-\frac{\alpha}{2}} |A|^{\half}
>   |H|^{\half}
> $$
> so $|H| \ge C^{-\alpha} |A|$, so
> $$
>   C^{\frac{\alpha}{2} + 1}
>   \frac{|A|^{\half}}{|H|^{\half}}
>   \le C^{\alpha + 1}
> .
> $$
> If $|H| \le |A|$ then we are done. Otherwise,
> since $B \subset A$,
> $$
>   |A|
>   \ge C^{-\frac{\alpha}{2}} |A|^{\half}
>   |H|^{\half}
> $$
> so $|H| \le C^{\alpha} |A|$.
> 
> Pick a subgroup $H'$ of $H$ of size between
> $\frac{|A|}{2}$ and $|A|$. Then $H$ is a union
> of at most $2C^{\alpha}$ translates of $H'$, so
> $A$ is a union of at most $2C^{2\alpha + 1}$
> translates of $H'$.

Now we reduce further. We shall prove the
following statement:

> [!theorem]
> [label: thm:7.5]
> 
> There is a constant $\eta > 0$ such that if $X$
> and $Y$ are any two $\Fbb_2^n$-valued random
> variables with $\entd XY > 0$, then there exists
> $\Fbb_2^n$-valued random variables $U$ and $V$
> such that
> 
> $$
>     \entd UV + \eta(\entd UX + \entd VY)
>     < \entd XY
>   .
> $$
