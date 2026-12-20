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
