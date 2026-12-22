# Hamiltonian cycles in cubic plane graphs

Start with a cycle drawn in the plane. Attach a tree inside it, then ask what
changes if a second tree is allowed outside. Does the resulting graph always
have a **Hamiltonian cycle**, a cycle that visits every vertex exactly once?

Each tree has degree three at every internal vertex. Its leaves lie on the
cycle, and every cycle vertex belongs to exactly one tree. The drawing has no
crossings. Every vertex therefore has degree three, so the graph is **cubic**.

| Construction | Answer | Materials |
| --- | --- | --- |
| One tree (a cubic Halin graph) | Always | [Illustrated proof](halin.pdf) · [Source](halin.py) |
| Two trees, one on each side | No | [Counterexample, proof and adjacency list](graph42.pdf) · [Source](graph42.py) |

## One tree

Join the leaves of a plane tree in their cyclic order around the tree.
For the three-leaf star the result is the complete graph on four vertices.

For a larger tree, choose an endpoint of the subtree induced by its internal
vertices. Its two leaf neighbors are consecutive on the cycle, so the three
vertices form a triangle. Contract it to get a smaller cubic Halin graph.
A Hamiltonian cycle in that graph uses two of the three edges at the contracted
vertex. Expand the triangle and route the cycle between those two edges via
the third vertex. This proves the claim by induction.

## Two trees

In the [numbered drawing](graph42.pdf), vertices 1–23 form the shared cycle,
24–33 are internal to the outside tree, and 34–42 are internal to the inside
tree. The graph has 63 edges and 23 faces, including the unbounded face.

| Face length | 4 | 5 | 8 | 11 |
| --- | ---: | ---: | ---: | ---: |
| Number of faces | 1 | 19 | 2 | 1 |

Suppose a Hamiltonian cycle exists. Consider its side containing the unique
quadrilateral. Every vertex is on the cycle, so each of the *m* additional
edges on that side splits a face in two. The resulting *m* + 1 faces have
total boundary length 42 + 2*m*. Subtracting two per face cancels the
contribution of each additional edge.

$$
\sum_F (|F|-2) = 42 + 2m - 2(m+1) = 40.
$$

Here the sum runs over the faces on the chosen side. Each face contributes a
multiple of three except the quadrilateral, which contributes two. The sum
must therefore have remainder two modulo three, but 40 has remainder one.
This contradiction rules out a Hamiltonian cycle. No minimality claim is made.

## Historical connection

A likely source for the remembered question is **BCC16.1 (DM315)**,
*Hamiltonian planar cubic graphs*, proposed by Stanislav Jendroľ and
Zdzisław Skupień at the 16th British Combinatorial Conference in London,
7–11 July 1997. The conference list also mentions the one-tree case and
the case where the second tree is a single edge.

The published problem asks whether every **bipartite, 3-connected, cubic
planar graph** whose edges partition into two trees and a cycle is Hamiltonian.
It specifies an edge partition without prescribing the drawing used above.

**The 42-vertex example does not settle BCC16.1.** Its shared cycle has
odd length 23, which alone rules out bipartiteness.

- [BCC problem list, page 30, problem BCC16.1](https://webspace.maths.qmul.ac.uk/p.j.cameron/bcc/allprobs.pdf#page=30).
  The problems appeared in *Discrete Mathematics* 197–198 (1999), pp. 799–812.
- [Conference archive](https://webspace.maths.qmul.ac.uk/p.j.cameron/bcc16.html).

### 2026 update — Barnette’s conjecture

**The answer to BCC16.1 is yes.** Barnette’s conjecture asserts that every
finite simple cubic, bipartite, 3-connected planar graph has a Hamiltonian
cycle. Every graph in BCC16.1 satisfies these hypotheses. The extra condition
that its edges split into two trees and a cycle is unnecessary.

OpenAI presented a proof in the 24 September 2026 preprint
[*Paired states and Hamiltonian cycles in cubic bipartite planar graphs*](https://github.com/openai/math/tree/main/preprints/Paired-states-and-Hamiltonian-cycles-in-cubic-bipartite-planar-graphs-September-24-2026).
On 21 October 2026, Zhentao Li posted
[*A note on the proof of Barnette’s conjecture*](https://arxiv.org/abs/2610.30490),
an exposition that replaces an exponential sum with a combinatorial argument.

## Rebuild the PDFs

Run the following from this directory with Python 3.8+ and Ghostscript
(`gs`) on the path. Both scripts write to the current working directory.

```sh
python3 halin.py
python3 graph42.py
```

The second script checks the degrees, drawing segments and face counts
using Python assertions. Keep assertions enabled when verifying the example.
