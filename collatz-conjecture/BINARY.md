# Collatz in binary

Can we understand a large number by following its separate “islands” of
ones? Start with two ones separated by seven zeros.

```text
     100000001    n = 257
+   1000000010    2n (shift left once)
--------------
    1100000011    3n
+            1
--------------
    1100000100    3n + 1 = 772
      11000001    193 (strip two trailing zeros)
```

All the digits above are binary except the decimal values in the comments.
The low 1 comes back as a 1. The high 1 becomes 11 and moves two places
to the right. The gap shrinks.

## One step from odd to odd

Dividing an even number by two removes one trailing zero. We can remove
all trailing zeros at once to reach the next odd number. Starting with an
odd $n$, write

$$
F(n)=\frac{3n+1}{2^s},
$$

where $s$ is the number of trailing zeros in $3n+1$. This groups together
the odd step in [CYCLE.md](CYCLE.md) and any following even steps.

## How long do the islands stay separate?

Split the bits into a high part $A$ and an odd low part $B$ occupying the
bottom $g$ positions, including any leading zeros. Then

$$
n=A2^g+B, \qquad 3n+1=(3A)2^g+(3B+1).
$$

If $3B+1<2^g$, the two terms occupy disjoint bit positions. We can work
on each part separately. Only the low part gets the extra 1, and it
determines how far **both** parts shift right. With $s$ trailing zeros
in $3B+1$, we get

$$
F(n)=(3A)2^{g-s}+F(B).
$$

This explains why the islands can evolve separately for a while, but also
why we cannot assume that each one disappears on its own.

## Following the gap in 257

Here $B=1$, so $3B+1=4$ and $s=2$. As long as $g>2$, each odd-to-odd
step triples the high part and reduces the low part's width by two.

| Step | Binary | Decimal | High part and low part |
| ---: | ---: | ---: | --- |
| 0 | `100000001` | 257 | $1\cdot 2^8+1$ |
| 1 | `11000001` | 193 | $3\cdot 2^6+1$ |
| 2 | `10010001` | 145 | $9\cdot 2^4+1$ |
| 3 | `1101101` | 109 | $27\cdot 2^2+1$ |

At 109 the low part produces $4=2^2$, exactly where the high part starts.
The two contributions now overlap.

$$
3\cdot109+1=(81+1)\cdot4=164.
$$

In binary, `10100100` has **three** trailing zeros. Removing them gives
`101001` (41). The extra division depends on the high part too.

## A family we can predict

Start with $n=2^g+1$ for $g\ge 1$. After $j$ odd-to-odd steps, as long as
$2j<g$, the same argument gives

$$
F^j(2^g+1)=3^j 2^{g-2j}+1.
$$

So every two extra zeros in the initial gap buy one more predictable step.
The value above 1 shrinks by a factor of $3/4$ at each such step, even
though the number of ones can grow. Once the parts meet, this formula
alone says nothing about whether the sequence eventually reaches 1.
