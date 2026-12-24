# Math Stage 1: Logic, proofs, and discrete structures

This module continues [Math Stage 0](../stage-0/README.md): logic, sets, proof techniques, induction, basic number theory, relations, functions, graphs, and state machines. Calculus and linear algebra belong to Stage 2 of the [roadmap](../../ROADMAP.md).

## How to use this module

In Stage 0 you learned to calculate. In Stage 1 you learn to prove: to show that a statement is true in every case, not only in the examples you tried. Chapters 1 to 3 give you the language (logic and sets), Chapters 4 to 7 give you the proof techniques, and Chapters 8 to 13 use those techniques on structures from computer science.

Every chapter has the same order: why it matters, core concepts, worked examples, partially worked examples, common mistakes, a recall check, 14 exercises, an answer key, and further reading. Work through the chapters in order.

- **Read proofs with a pencil.** After each sentence, ask why it is true and which earlier sentence it follows from. The Self-explanation parts train this habit, and their answers are in the key.
- **Write your own proof before you open the key.** The proof in the key is one correct answer. Yours may be different, as long as every step is valid.
- **Do the recall check with the book closed.** Write the answers from memory, then check.
- **Keep the problems you got wrong.** Redo them a few days later, and do Chapter 14 (the mixed review) after Chapter 13.

The notation follows *Book of Proof*: ℕ = {1, 2, 3, ...} without 0. The book *Mathematics for Computer Science* (MCS) includes 0 in ℕ, so always check the definitions in the book you are reading.

## Chapters

| Chapter | Main content | Hours |
|---|---|---|
| [1. Propositional logic](01-propositional-logic.md) | Statements, truth tables, implication, contrapositive, De Morgan's laws | 12 to 16 |
| [2. Quantifiers and predicate logic](02-quantifiers-and-predicate-logic.md) | ∀ and ∃, negating quantifiers, the order of quantifiers, counterexamples | 12 to 16 |
| [3. Sets](03-sets.md) | Set notation, operations, power sets, A × B, inclusion-exclusion | 10 to 14 |
| [4. Direct proof](04-direct-proof.md) | Even, odd, divisibility, proving A ⊆ B | 14 to 18 |
| [5. Contrapositive, proof by cases, and if-and-only-if statements](05-contrapositive-proof-by-cases-and-if-and-only-if-statements.md) | Contrapositive, cases, if and only if, existence, disproving | 14 to 18 |
| [6. Proof by contradiction](06-proof-by-contradiction.md) | √2 is irrational, infinitely many primes, uniqueness | 12 to 16 |
| [7. Mathematical induction](07-mathematical-induction.md) | Ordinary and strong induction, the well-ordering principle, Fibonacci | 16 to 22 |
| [8. Divisibility, GCD, and the Euclidean algorithm](08-divisibility-gcd-and-the-euclidean-algorithm.md) | The division algorithm, Euclid, Bézout, the fundamental theorem of arithmetic | 14 to 20 |
| [9. Modular arithmetic](09-modular-arithmetic.md) | Congruence, modular inverses, Fermat's little theorem, check digits, toy RSA | 14 to 18 |
| [10. Relations](10-relations.md) | Properties of relations, equivalence relations and partitions, partial orders, Hasse diagrams | 12 to 16 |
| [11. Functions and cardinality](11-functions-and-cardinality.md) | Injective, surjective, bijective, the pigeonhole principle, countable sets, Cantor's diagonal argument | 16 to 22 |
| [12. Graphs](12-graphs.md) | Degree, paths, trees, Euler, bipartite graphs, coloring, BFS | 16 to 22 |
| [13. State machines and invariants](13-state-machines-and-invariants.md) | State machines, the invariant principle, termination, DFAs | 12 to 16 |
| [14. Mixed review, Chapters 1 to 13](14-mixed-review-chapters-1-to-13.md) | 32 mixed problems, including 11 proofs, and a way to grade yourself | 6 to 10 |

The whole module takes about 180 to 245 hours, including reading, all exercises, and checking the key. These are estimates, not measurements.

- **At 8 to 10 hours of math per week**, it takes about 5 to 7 months, next to CS50x.
- **One chapter every 1 to 2 weeks** is a reasonable pace. Chapters 7, 11, and 12 usually take the longest.
- **After Chapter 7**, start reading *Book of Proof* and do the problems of the matching chapters there. After Chapters 13 and 14, go on to MCS Parts I and II with the MIT 6.1200J lectures.
- **You are ready for Stage 2** when your score in Chapter 14 reaches the mark in its "Grade yourself" part and you can write a proof by induction and a proof by contrapositive without looking at an example.
