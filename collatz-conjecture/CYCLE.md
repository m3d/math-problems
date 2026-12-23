# Can a Collatz sequence return to its starting point?

We use the shortened rule. Every odd step produces an even number under
the [original rule](README.md), so we can include the next division by two.

| Symbol | Input | Output |
| --- | --- | --- |
| E | Even | $n/2$ |
| O | Odd | $(3n+1)/2$ |

Read the letters from left to right. We usually stop at 1. To study cycles
we keep going and count $1 \to 2 \to 1$ as the trivial cycle.

## Start with a few equations

A return after one odd step requires $(3n+1)/2=n$, so $n=-1$.
This is a fixed point outside the positive integers.

For OE we get $(3n+1)/4=n$, so $n=1$. This gives the trivial cycle.

For OO the second odd step gives

$$
\frac{3((3n+1)/2)+1}{2}=n
\quad\Longrightarrow\quad
3(3n+1)+2=4n
\quad\Longrightarrow\quad
9n+5=4n.
$$

Again $n=-1$. We visited the same fixed point twice.

## Two different quantities

Let $\ell$ count **all steps**, each of which divides by two, and let
$k$ count the odd steps. After a prescribed sequence the result is

$$
\frac{3^k n+C}{2^\ell}.
$$

Start with $C=0$. If we have already taken $j$ steps, an E leaves $C$
unchanged and an O replaces it by $3C+2^j$. The $2^j$ comes from writing
the added 1 over the current denominator.

Returning to the start therefore requires

$$
(2^\ell-3^k)n=C.
$$

With at least one O, we have $C>0$. For a positive cycle we need
$2^\ell>3^k$ and $2^\ell-3^k$ must divide $C$. With only E steps,
every positive starting value decreases.

## Which constants are possible for fixed counts?

The difference of powers $m=3^k-2^\ell$ is fixed by the counts.
The constant $C=-mn$ depends on the order. For example, take two odd
steps in four steps total. Then $m=9-16=-7$.

| Steps | $C$ | Candidate $n=C/7$ |
| --- | ---: | ---: |
| OOEE | 5 | 5/7 |
| OEOE | 7 | 1 |
| OEEO | 11 | 11/7 |
| EOOE | 10 | 10/7 |
| EOEO | 14 | 2 |
| EEOO | 20 | 20/7 |

The two integer rows trace the same trivial cycle twice, starting at
different points. A return after four steps need not have period four.

More generally, number the steps from zero. If the O steps occur at
$0\le a_1<\cdots<a_k<\ell$, then

$$
C=\sum_{i=1}^{k}3^{k-i}2^{a_i}.
$$

Each O contributes a power of two, multiplied by three for every later O.
Choosing all increasing position lists gives exactly the possible constants.
Putting the odd steps first or last gives the extremes

$$
3^k-2^k \le C \le 2^{\ell-k}(3^k-2^k).
$$

## Can we work backwards from the constant?

For a given positive $C$ and a proposed $k$, the odd positions can be
recovered one at a time. Only consider $k$ with $3^k-2^k\le C$.

1. Find the largest power of two dividing $C$. Its exponent is $a_1$
   because the first term has an odd coefficient and every later term
   is divisible by a higher power of two.
2. Subtract $3^{k-1}2^{a_1}$ and repeat with the remainder and one fewer
   odd step. Reject a nonpositive remainder before the final subtraction.
3. Accept exactly when the positions increase and the final remainder is zero.

For example, $C=7$ and $k=2$ give $7=3\cdot 1+4$, so the odd steps
are at positions 0 and 2. This determines OEO followed by any number of
E steps. Trailing E steps leave $C$ unchanged. For a positive cycle,
$n\ge1$ gives a finite range of lengths to check:

$$
3^k < 2^\ell \le 3^k+C.
$$

For each length, test divisibility and replay the prescribed steps from
the candidate integer to check the parities and the return.

## Can we work backwards from the difference of powers?

Given $m=3^k-2^\ell$, look for $1\le k\le\ell$. There can be several
answers, even with the sign fixed:

$$
-5=3^1-2^3=3^3-2^5.
$$

For each $k$, test whether $3^k-m$ is a power of two at least $2^k$.
If so, its exponent is $\ell$. There is a rigorous stopping rule.

[Michael Bennett, Proposition 2.2](https://personal.math.ubc.ca/~bennett/B-Pillai.pdf)
bounds the distance from $(3/2)^k$ to the nearest integer below by
$2^{-0.8k}$ for $k\ge5$. Since $2^{\ell-k}$ is an integer,

$$
|m|=2^k\left|(3/2)^k-2^{\ell-k}\right|>2^{k/5}.
$$

Thus check $k=1,2,3,4$ directly. For $k\ge5$ stop as soon as
$2^k\ge |m|^5$. This uses integer arithmetic throughout.

This solves the exponent search for a **given** difference. A hypothetical
cycle supplies no advance bound on that difference, so the search alone
cannot rule out every nontrivial cycle.
