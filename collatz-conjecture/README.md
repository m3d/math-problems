# The Collatz conjecture

Pick any positive integer. If it is even, divide it by 2. If it is odd,
multiply it by 3 and add 1. Repeat with the result.

**Does every starting number eventually reach 1?**

This question is also known as the *3n + 1 problem*. The Collatz conjecture
says the answer is yes.

## Starting with 7

```text
7 → 22 → 11 → 34 → 17 → 52 → 26 → 13 → 40
  → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1
```

It takes 16 steps to reach 1. If we keep going, we repeat the cycle
1 → 4 → 2 → 1. That is why we stop at the first visit to 1.

## Computational verification

As of 20 December 2026, the [Brno verification project](https://pcbarina.fit.vutbr.cz/)
reported that every starting value from 1 through **N = 2,392,518,188,130,438,742,015**
had been verified to reach 1 under the *3n + 1* rule.

This is a snapshot of the consecutive range. The first incomplete work unit
started at $2\,175\,982\,616 \times 2^{40} = N + 1$. All earlier units were complete.

The earlier [2025 paper by David Bařina](https://link.springer.com/article/10.1007/s11227-025-07337-0)
reported verification for all positive integers below $2^{71}$.
Neither finite bound proves the conjecture for every positive integer.

## What if we subtract 1 instead?

Keep the even rule and change the odd rule to *3n − 1*. Start with 7 again.

```text
7 → 20 → 10 → 5 → 14 → 7
```

After five steps we are back at 7. The next step is always determined by
the current number, so this loop repeats forever without reaching 1.

The same starting number illustrates the difference between an example
and a counterexample. Reaching 1 from 7 tells us what happens for one input
under the original rule. The loop from 7 disproves the claim for the
subtraction rule.
