# Chapter 10. Relations

[← Chapter 9](09-modular-arithmetic.md) · [All chapters](README.md) · [Chapter 11 →](11-functions-and-cardinality.md)

> [!NOTE]
> This chapter is about relations: the way mathematics records "who is related to whom".
>
> After this chapter, you will be able to present a relation in several ways, check and prove that a relation is reflexive, symmetric, antisymmetric, or transitive, and work with equivalence relations, equivalence classes, and partial orders together with their Hasse diagrams.
>
> **Prerequisites:** Chapters 1 and 2 (implications, vacuously true implications, quantifiers), Chapter 3 (Cartesian products, power sets, partitions), Chapters 4 to 6 (proof techniques and properties of divisibility), Chapter 9 (congruence).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [A relation as a set of pairs](#a-relation-as-a-set-of-pairs)
  - [Ways to present a relation](#ways-to-present-a-relation)
  - [Four properties of a relation on A](#four-properties-of-a-relation-on-a)
  - [Equivalence relations](#equivalence-relations)
  - [Equivalence classes form a partition](#equivalence-classes-form-a-partition)
  - [Partial orders](#partial-orders)
  - [Composition and transitive closure](#composition-and-transitive-closure)
- [Worked examples](#worked-examples)
  - [Example 1: Checking properties from a matrix](#example-1-checking-properties-from-a-matrix)
  - [Example 2: Divisibility is a partial order on ℕ](#example-2-divisibility-is-a-partial-order-on-ℕ)
  - [Example 3: Equivalent fractions](#example-3-equivalent-fractions)
  - [Example 4: A "close to" relation that is not transitive](#example-4-a-close-to-relation-that-is-not-transitive)
- [Partially worked examples](#partially-worked-examples)
  - [Example A](#example-a)
  - [Example B](#example-b)
- [Common mistakes](#common-mistakes)
- [Recall check](#recall-check)
- [Exercises](#exercises)
  - [Easy](#easy)
  - [Medium](#medium)
  - [Challenging](#challenging)
  - [Mixed review](#mixed-review)
- [Further reading](#further-reading)

</details>

## Why this matters

Many everyday things are relations: "is friends with", "is older than", "must be finished before", "is in the same class as". Mathematics handles all of them with one simple definition, so one proof works for all of them.

In programming, a relational database stores tables, and mathematically a table is a relation: a subset of a Cartesian product of several sets.

Package managers such as pip and build tools work out an installation order from the relation "depends on", which gives a partial order. The sorting function `sorted` needs a comparison that behaves like a total order.

In machine learning, clustering algorithms such as k-means produce a partition of the data, and a partition amounts to the same thing as an equivalence relation. Deep learning frameworks compute gradients by walking through the computation graph in reverse topological order.

## Core concepts

### A relation as a set of pairs

Let A = {Ani, Budi, Citra} be a set of students and B = {Calculus, Logic} a set of courses. Ani takes Logic, Budi takes both, and Citra has not taken anything yet.

The information "takes" is recorded completely by the set of pairs R = {(Ani, Logic), (Budi, Calculus), (Budi, Logic)}, which is a subset of A × B.

> **Definition (relation).** A **relation** from A to B is a subset R ⊆ A × B. If (a, b) ∈ R, we write a R b and say "a is related to b". A relation from A to A is called a **relation on A**.

Relations you already know, such as <, ≤, =, and |, are relations on sets of numbers. On A = {1, 2, 3, 4}, the relation < is {(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)}.

Since a relation from A to B is an element of 𝒫(A × B), there are exactly 2ᵐⁿ relations from A to B, where m = |A| and n = |B| (Chapter 3).

### Ways to present a relation

Besides a list of pairs, there are three other ways. In an **arrow diagram**, A and B are drawn separately, and each pair (a, b) becomes an arrow from a to b.

In a **0-1 matrix**, the rows stand for elements of A, the columns stand for elements of B, and an entry of 1 means "related".

For a relation on A, we can use a **directed graph**: each element is one dot, each pair is one arrow, and (a, a) becomes a **loop**. Graphs are covered in Chapter 12.

![Figure 10.1](images/ch10-representations.png)

*Figure 10.1. Left: an arrow diagram of the relation "takes"; right: a directed graph of the relation "divides" on {1, 2, 3, 4}.*

Here is the matrix of the relation "divides" (a | b) on {1, 2, 3, 4}, with row a and column b:

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 |
| 2 | 0 | 1 | 0 | 1 |
| 3 | 0 | 0 | 1 | 0 |
| 4 | 0 | 0 | 0 | 1 |

### Four properties of a relation on A

Let R be a relation on A. The following four properties are quantified statements (Chapter 2).

- R is **reflexive** if x R x for every x ∈ A.
- R is **symmetric** if for all x, y ∈ A, x R y ⇒ y R x.
- R is **antisymmetric** if for all x, y ∈ A, (x R y ∧ y R x) ⇒ x = y.
- R is **transitive** if for all x, y, z ∈ A, (x R y ∧ y R z) ⇒ x R z.

To disprove a property, one counterexample is enough. For example, R is not symmetric if there are x, y with x R y but (y, x) ∉ R. In the matrix, R is reflexive if the diagonal is all 1s, symmetric if the matrix is a mirror image of itself across the diagonal, and antisymmetric if no two entries of 1 off the diagonal are mirror images of each other.

Examples on A = {1, 2, 3}:

| Relation on {1, 2, 3} | Reflexive | Symmetric | Antisymmetric | Transitive |
|---|---|---|---|---|
| {(1, 1), (2, 2), (3, 3)} | yes | yes | yes | yes |
| ≤ | yes | no | yes | yes |
| < | no | no | yes | yes |
| {(1, 2), (2, 1)} | no | yes | no | no |
| ∅ | no | yes | yes | yes |
| A × A | yes | yes | no | yes |

Three rows deserve attention. The equality relation in the first row is symmetric **and** antisymmetric at the same time, so these two properties are not opposites.

The relation {(1, 2), (2, 1)} is not transitive, because 1 R 2 and 2 R 1 would require 1 R 1. The empty relation is symmetric, antisymmetric, and transitive because the hypotheses of those implications are never true (vacuously true implications, Chapter 1).

These checks are easy to program:

```python
def properties(A, R):
    ref = all((x, x) in R for x in A)
    sym = all((y, x) in R for (x, y) in R)
    anti = all(x == y for (x, y) in R if (y, x) in R)
    tran = all((x, w) in R for (x, y) in R for (z, w) in R if y == z)
    return ref, sym, anti, tran

A = {1, 2, 3}
print(properties(A, {(1, 2), (2, 1)}))   # (False, True, False, False)
print(properties(A, set()))              # (False, True, True, True)
```

### Equivalence relations

On a group of people, "is the same age as" is reflexive, symmetric, and transitive. So is congruence modulo n, as proved in Chapter 9. Relations like these cut a set into groups whose members are "considered the same".

> **Definition (equivalence relation).** A relation R on A is an **equivalence relation** if R is reflexive, symmetric, and transitive.

> **Definition (equivalence class).** If R is an equivalence relation on A and a ∈ A, the **equivalence class** of a is [a] = {x ∈ A : x R a}.

For congruence modulo 3 on ℤ there are three classes: [0] = {..., -3, 0, 3, 6, ...}, [1] = {..., -2, 1, 4, 7, ...}, and [2] = {..., -1, 2, 5, 8, ...}.

Notice that [4] = [1], because the same class can be named after any of its elements.

In general, congruence modulo n has exactly n classes [0], [1], ..., [n - 1], since every integer is congruent to exactly one remainder (Chapter 9). Book of Proof calls this set of classes ℤₙ.

![Figure 10.2](images/ch10-classes-mod-3.png)

*Figure 10.2. Congruence modulo 3 cuts the integers into three disjoint classes.*

### Equivalence classes form a partition

Recall from Chapter 3: a **partition** of A is a collection of nonempty subsets of A that are pairwise disjoint and whose union is A. Figure 10.2 shows that the classes modulo 3 form a partition of ℤ. The same is true for every equivalence relation.

> **Lemma.** Let R be an equivalence relation on A and let a, b ∈ A. Then [a] = [b] if and only if a R b.

**Proof.** Assume [a] = [b]. Since R is reflexive, a R a, so a ∈ [a] = [b], which means a R b.

Conversely, assume a R b. Let x ∈ [a] be arbitrary, so x R a. From x R a and a R b, transitivity gives x R b, so x ∈ [b]. Hence [a] ⊆ [b].

Since R is symmetric, b R a, and the same argument with the roles of a and b swapped gives [b] ⊆ [a]. Therefore [a] = [b]. ■

> **Theorem.** If R is an equivalence relation on A, then the set of all equivalence classes {[a] : a ∈ A} is a partition of A.

**Proof.** Every class [a] is a subset of A, and it is nonempty because a ∈ [a] (reflexivity). The union of all the classes is A, because every a ∈ A lies in its own class [a].

It remains to show that any two classes are either equal or disjoint. Suppose [a] ∩ [b] ≠ ∅, and take c in the intersection, so c R a and c R b.

Symmetry gives a R c, and then transitivity with c R b gives a R b. By the lemma, [a] = [b]. So two classes that are not disjoint must be equal. ■

The converse is also true: every partition P of A gives an equivalence relation "x and y are in the same block", and its classes are exactly the blocks of P. You will prove the first part in Example B.

For the second part, take x in a block X. Then y ~ x exactly when y and x are in the same block, and since the blocks are disjoint, the only block containing x is X. So [x] = X. In this way, equivalence relations and partitions are two ways of looking at the same thing.

The link to ML: k-means gives a partition of the data points, and "is in the same cluster as" is an equivalence relation. But "is similar to", for example being closer than some threshold, is usually not transitive (Example 4). That is why grouping by similarity needs extra rules.

### Partial orders

The relations ≤ on ℝ, ⊆ on 𝒫(A), and | on ℕ all put elements in order, but in different ways. With ≤, any two numbers can always be compared. With |, the numbers 2 and 3 cannot be compared, because 2 ∤ 3 and 3 ∤ 2.

> **Definition (partial order).** A relation R on A is a **partial order** if R is reflexive, antisymmetric, and transitive. The pair (A, R) is called a **partially ordered set**, or **poset**.
>
> If in addition any two elements x, y satisfy x R y or y R x, then R is called a **total order**.

So ≤ on ℝ is a total order, while | on ℕ and ⊆ on 𝒫({a, b}) are partial orders that are not total ({a} and {b} are incomparable). On ℤ, | is not a partial order: 2 | -2 and -2 | 2, yet 2 ≠ -2.

A partial order on a finite set is drawn as a **Hasse diagram**. If x R y and x ≠ y, then y is drawn higher than x.

A line is drawn between x and y exactly when there is no other element z with x R z and z R y. Loops and lines implied by transitivity are not drawn, and arrows are not needed because the direction is always upward.

![Figure 10.3](images/ch10-hasse.png)

*Figure 10.3. Hasse diagrams: left, the divisors of 12 ordered by |; right, 𝒫({a, b, c}) ordered by ⊆.*

An element x is called the **least element** if x R y for every element y, and a **minimal element** if there is no element y ≠ x with y R x.

Among the divisors of 12 in Figure 10.3, 1 divides everything, so 1 is the least element.

If we remove 1, the set {2, 3, 4, 6, 12} has no least element, but 2 and 3 are both minimal: no other element divides 2, and none divides 3. Least means below everything; minimal only means that nothing is below it.

In the other direction, x is the **greatest element** if y R x for every element y, and a **maximal element** if there is no element y ≠ x with x R y. Among the divisors of 12, the greatest element is 12.

For tasks that depend on each other, "must be finished before, or is the same task as" is a partial order. A **topological sort** arranges all the tasks in a single sequence that respects that order. Python 3.9 and later provides it:

```python
from graphlib import TopologicalSorter
requires = {"shoes": {"socks", "pants"}, "pants": {"underwear"},
            "belt": {"pants"}}
print(list(TopologicalSorter(requires).static_order()))
# ['socks', 'underwear', 'pants', 'shoes', 'belt']
```

### Composition and transitive closure

If R is a relation from A to B and S is a relation from B to C, the **composition** S ∘ R is {(a, c) : there is b ∈ B with a R b and b S c}.

The order of writing is the same as for the composition of functions g ∘ f, which you know from Stage 0 and will meet again in Chapter 11: the one on the right goes first.

Some books use the opposite order, so check the definition. Example: if R is "is a parent of", then R ∘ R is "is a grandparent of".

The **transitive closure** of R is the smallest transitive relation that contains R. On a finite set with n elements, it is R ∪ (R ∘ R) ∪ (R ∘ R ∘ R) ∪ ... up to n terms.

Example: if R is "has a direct flight to", its transitive closure is "has a flight route to, with layovers if needed". On A = {1, 2, 3, 4}, the transitive closure of {(1, 2), (2, 3), (3, 4)} is the relation < above.

## Worked examples

### Example 1: Checking properties from a matrix

On A = {1, 2, 3, 4}, the relation R has the following matrix. Determine its properties.

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | 1 | 0 | 1 | 0 |
| 2 | 0 | 1 | 0 | 1 |
| 3 | 1 | 0 | 1 | 0 |
| 4 | 0 | 1 | 0 | 1 |

1. Reflexive: the diagonal is all 1s.
2. Symmetric: the matrix is a mirror image across the diagonal; for example, entries (1, 3) and (3, 1) are both 1.
3. Not antisymmetric: 1 R 3 and 3 R 1, yet 1 ≠ 3.
4. Transitive: R contains exactly all the pairs within {1, 3} and all the pairs within {2, 4}. If x R y and y R z, then x, y, z are in the same group, so x R z.

So R is an equivalence relation with classes {1, 3} and {2, 4}. In fact, R is congruence modulo 2 on A.

### Example 2: Divisibility is a partial order on ℕ

> **Proposition.** The relation | on ℕ is a partial order.

**Proof.** Reflexive: for a ∈ ℕ, a = a × 1, so a | a.

Antisymmetric: let a, b ∈ ℕ with a | b and b | a. Then b = am and a = bk for some m, k ∈ ℤ, so a = amk.

Since a ≠ 0, we may divide both sides by a, which gives mk = 1, so m | 1.

Since b = am with a and b positive, m is positive too, and the only positive integer that divides 1 is 1. Hence m = 1 and b = a.

Transitive: if a | b and b | c, then a | c, as proved in Chapter 4. ■

**Self-explanation.**

(a) Where does the proof of antisymmetry use the fact that a and b are positive?  
(b) Why are we allowed to divide by a?  
(c) Why does this proof fail on ℤ?

<details>
<summary>Answer: the self-explanation question</summary>

(a) To conclude from b = am that m is positive, so that m | 1 forces m = 1; without it, m = -1 would also be possible.

(b) Because a ∈ ℕ, so a ≠ 0.

(c) On ℤ we can have m = -1, for example with a = 2 and b = -2, so antisymmetry fails.

</details>

### Example 3: Equivalent fractions

The fractions 1/2 and 2/4 have the same value even though they are written differently. Let us capture this without using division. Let A = {(a, b) : a, b ∈ ℤ, b ≠ 0}, and define (a, b) ~ (c, d) if ad = bc.

> **Proposition.** The relation ~ is an equivalence relation on A.

**Proof.** Reflexive: ab = ba, so (a, b) ~ (a, b). Symmetric: if ad = bc, then cb = da, so (c, d) ~ (a, b).

Transitive: suppose (a, b) ~ (c, d) and (c, d) ~ (e, f), so ad = bc and cf = de, with b, d, f ≠ 0. Multiply the first equation by f: adf = bcf.

Replace cf with de: adf = bde. So d(af - be) = 0, and since d ≠ 0, we must have af - be = 0, that is, af = be. Hence (a, b) ~ (e, f). ■

The class [(1, 2)] = {(1, 2), (2, 4), (-3, -6), ...} is the rational number we write as 1/2. So rational numbers can be defined as equivalence classes.

**Self-explanation.**

(a) Why does the proof of transitivity not divide by c?  
(b) Where is the condition d ≠ 0 used?  
(c) Why is (0, 1) ~ (0, 5)?

<details>
<summary>Answer: the self-explanation question</summary>

(a) Because c can be 0, for example (0, 1) ~ (0, 2); dividing by c would not be valid.  
(b) In the last step: from d(af - be) = 0 we conclude af - be = 0 because d ≠ 0.  
(c) Because 0 × 5 = 1 × 0; both represent the rational number 0.

</details>

### Example 4: A "close to" relation that is not transitive

On ℤ, define x ≈ y if |x - y| ≤ 1. This relation is reflexive (|x - x| = 0) and symmetric (|x - y| = |y - x|). But it is not transitive: 0 ≈ 1 and 1 ≈ 2, while |0 - 2| = 2 > 1.

As a result, the "classes" {x : x ≈ 1} = {0, 1, 2} and {x : x ≈ 2} = {1, 2, 3} overlap but are not equal, so they do not form a partition. This is why the partition theorem needs transitivity, and why "similar" is not an equivalence relation.

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

On A = {1, 2, 3}, let R = {(1, 2), (2, 3), (3, 1)}. Compute its transitive closure.

1. R ∘ R: from 1 to 2 and then to 3 gives (1, 3); from 2 to 3 and then to 1 gives \_\_\_; from 3 to 1 and then to 2 gives \_\_\_.
2. R ∘ R ∘ R = {\_\_\_, \_\_\_, \_\_\_}.
3. The union of R, R ∘ R, and R ∘ R ∘ R has \_\_\_ pairs, which is all of \_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

In order: (2, 1); (3, 2); (1, 1), (2, 2), (3, 3); 9; A × A.

</details>

### Example B

> **Proposition.** Let P be a partition of A. Define x ~ y if there is X ∈ P with x ∈ X and y ∈ X. Then ~ is an equivalence relation.

**Proof.** Reflexive: let x ∈ A. Since the union of all the blocks of P is \_\_\_, there is X ∈ P with x ∈ X, so x ~ x.

Symmetric: if x ~ y, there is X ∈ P containing x and y, and the same block \_\_\_ shows that y ~ x.

Transitive: suppose x ~ y via the block X and y ~ z via the block Y. Then y ∈ \_\_\_, so X and Y are not disjoint.

Since distinct blocks of a partition are \_\_\_, we must have X = Y. So x and z are both in X, and \_\_\_. ■

<details>
<summary>Answer: the blanks in Example B</summary>

In order: A; X; X ∩ Y; disjoint; x ~ z.

</details>

## Common mistakes

**Thinking that antisymmetric is the opposite of symmetric.**

❌ **Wrong:** "R is not symmetric, so it is antisymmetric." On {1, 2, 3}, R = {(1, 2), (2, 1), (1, 3)} is not symmetric (we have 1 R 3 without 3 R 1) and is not antisymmetric either (1 R 2, 2 R 1, 1 ≠ 2).

On the other hand, the equality relation has both properties. Check each property from its definition.

**Thinking that the empty relation has no properties at all.**

❌ **Wrong:** "∅ is not transitive because it has no pairs." An implication whose hypothesis is never true has the value T, so ∅ is symmetric, antisymmetric, and transitive. It is not reflexive on A ≠ ∅, because reflexivity requires x R x for every x.

**A "proof" that symmetric and transitive imply reflexive.**

"Take x. From x R y, symmetry gives y R x, and then transitivity gives x R x." Here is the error: there may be no y with x R y. Counterexample: on A = {1, 2}, R = {(1, 1)} is symmetric and transitive, but (2, 2) ∉ R.

**Treating minimal and least as the same.**

❌ **Wrong:** "2 is minimal in ({2, 3, 4, 6, 12}, |), so 2 is the least element." But 2 ∤ 3.

✅ **Correct:** 2 and 3 are both minimal, and there is no least element.

**Taking | on ℤ to be a partial order.**

Since 2 | -2 and -2 | 2 with 2 ≠ -2, divisibility on ℤ is not antisymmetric.

✅ **Correct:** | is a partial order on ℕ (Example 2).

**Drawing every line in a Hasse diagram.**

❌ **Wrong:** drawing a line from 1 to 4 or from 1 to 12 for the divisors of 12. Those lines are already implied by 1 to 2 to 4 to 12.

✅ **Correct:** draw a line only between elements that have no other element between them, as in Figure 10.3.

## Recall check

Answer without looking, then check against the earlier parts of this chapter.

- What is the definition of a relation from A to B?
- Write the definitions of reflexive, symmetric, antisymmetric, and transitive with quantifiers.
- What is an equivalence class, and how is it connected to partitions?
- Why is [a] = [b] when a R b? Name the properties used.
- What is the difference between a partial order and a total order? Give one example of each.
- What is the difference between a minimal element and a least element?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Let A = {1, 2, 3} and B = {x, y}.

(a) How many relations are there from A to B?  
(b) How many relations are there on A?  
(c) How many of those are reflexive?

<details>
<summary>Answer 1</summary>

(a) 64, because |A × B| = 6 and it has 2⁶ subsets.  
(b) 512 = 2⁹.  
(c) 64: the three diagonal pairs must be present, and the other six pairs are free, so 2⁶.

</details>

**2.** On A = {1, 2, 3, 4}, let R = {(a, b) ∈ A × A : b = a + 1}. Write R as a list of pairs and determine all four properties.

<details>
<summary>Answer 2</summary>

R = {(1, 2), (2, 3), (3, 4)}. Not reflexive ((1, 1) ∉ R), not symmetric ((2, 1) ∉ R), antisymmetric (no pair appears in both directions), not transitive (1 R 2 and 2 R 3 but (1, 3) ∉ R).

</details>

**3.** Determine all four properties for each relation on {1, 2, 3}: R₁ = {(1, 1), (2, 2), (3, 3), (1, 2)}, R₂ = {(1, 2), (2, 3)}, R₃ = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1), (2, 3), (3, 2)}.

<details>
<summary>Answer 3</summary>

R₁: reflexive, not symmetric, antisymmetric, transitive. R₂: not reflexive, not symmetric, antisymmetric, not transitive ((1, 3) ∉ R₂). R₃: reflexive, symmetric, not antisymmetric, not transitive (1 R₃ 2 and 2 R₃ 3 but (1, 3) ∉ R₃).

</details>

**4.** On A = {0, 1, ..., 11}, write all the equivalence classes of congruence modulo 4. Is [5] = [9]?

<details>
<summary>Answer 4</summary>

{0, 4, 8}, {1, 5, 9}, {2, 6, 10}, {3, 7, 11}. Yes, [5] = [9] because 5 ≡ 9 (mod 4).

</details>

### Medium

**5.** On ℤ, define x R y if 3 | (x + 2y). Prove that R is an equivalence relation, then describe its classes.

<details>
<summary>Answer 5</summary>

**Proof.** Reflexive: x + 2x = 3x, so 3 | (x + 2x). Symmetric: suppose x + 2y = 3k with k ∈ ℤ. Then y + 2x = 3(x + y) - (x + 2y) = 3(x + y - k), so y R x.

Transitive: suppose x + 2y = 3k and y + 2z = 3l with k, l ∈ ℤ. Add them: x + 3y + 2z = 3(k + l), so x + 2z = 3(k + l - y), and x R z. ■

Since x + 2y = (x - y) + 3y, we have 3 | (x + 2y) ⇔ 3 | (x - y). So R is the same as congruence modulo 3, and its classes are [0], [1], [2].

</details>

**6.** On ℝ, define x ~ y if x - y ∈ ℤ. Prove that ~ is an equivalence relation, then write some elements of [1/2].

<details>
<summary>Answer 6</summary>

**Proof.** Reflexive: x - x = 0 ∈ ℤ. Symmetric: if x - y = k ∈ ℤ, then y - x = -k ∈ ℤ.

Transitive: if x - y = k and y - z = l with k, l ∈ ℤ, then x - z = k + l ∈ ℤ. ■ [1/2] = {..., -3/2, -1/2, 1/2, 3/2, 5/2, ...}, that is, all real numbers that differ from 1/2 by an integer.

</details>

**7.** Draw the Hasse diagram of the divisors of 30 ordered by |, by listing all the pairs joined by a line. What are the least and greatest elements? Is this order total?

<details>
<summary>Answer 7</summary>

Divisors of 30: 1, 2, 3, 5, 6, 10, 15, 30. Lines: 1-2, 1-3, 1-5, 2-6, 2-10, 3-6, 3-15, 5-10, 5-15, 6-30, 10-30, 15-30 (12 lines, in the shape of a cube, like 𝒫({a, b, c})).

The least element is 1, the greatest is 30. It is not total; for example, 2 and 3 are incomparable.

</details>

**8.** Prove that for every set A, the relation ⊆ is a partial order on 𝒫(A).

<details>
<summary>Answer 8</summary>

**Proof.** Reflexive: every X ∈ 𝒫(A) satisfies X ⊆ X, because every element of X is an element of X. Antisymmetric: if X ⊆ Y and Y ⊆ X, then X = Y by the definition of set equality (Chapters 3 and 4).

Transitive: suppose X ⊆ Y and Y ⊆ Z, and let x ∈ X be arbitrary. Then x ∈ Y because X ⊆ Y, and so x ∈ Z because Y ⊆ Z. Hence X ⊆ Z. ■

</details>

### Challenging

**9.** Find the mistake. Claim: if R and S are equivalence relations on A, then so is R ∪ S. "Proof: reflexivity and symmetry are clear. For transitivity, suppose (x, y) and (y, z) are in R ∪ S. Both are in R or both are in S, so (x, z) is in R or in S." Is the claim true?

<details>
<summary>Answer 9</summary>

The claim is false. The mistake is in "both are in R or both are in S": it can happen that (x, y) ∈ R and (y, z) ∈ S. Counterexample on {1, 2, 3}: let R come from the partition {{1, 2}, {3}} and S from the partition {{1}, {2, 3}}.

Then (1, 2) ∈ R and (2, 3) ∈ S, but (1, 3) ∉ R ∪ S.

</details>

**10.** Prove that if R and S are equivalence relations on A, then R ∩ S is also an equivalence relation.

<details>
<summary>Answer 10</summary>

**Proof.** Reflexive: for x ∈ A, (x, x) ∈ R and (x, x) ∈ S, so (x, x) ∈ R ∩ S. Symmetric: if (x, y) ∈ R ∩ S, then (y, x) ∈ R because R is symmetric and (y, x) ∈ S because S is symmetric, so (y, x) ∈ R ∩ S. Transitive: if (x, y) and (y, z) are in R ∩ S, then both are in R, so (x, z) ∈ R, and both are in S, so (x, z) ∈ S. Hence (x, z) ∈ R ∩ S. ■

</details>

**11.** Find all equivalence relations on {1, 2, 3} and explain why there are as many of them as there are partitions of {1, 2, 3}. How many equivalence relations are there on {1, 2, 3, 4}?

<details>
<summary>Answer 11</summary>

There are 5, matching the partitions {{1, 2, 3}}, {{1}, {2, 3}}, {{2}, {1, 3}}, {{3}, {1, 2}}, and {{1}, {2}, {3}}.

For example, the partition {{1}, {2, 3}} gives the relation {(1, 1), (2, 2), (3, 3), (2, 3), (3, 2)}.

The numbers are equal because the two directions of the theorem undo each other: a relation R gives the partition into its classes, and the relation that comes from that partition is R again, because x and y are in the same class ⇔ [x] = [y] ⇔ x R y (by the lemma).

Conversely, a partition P gives a relation whose classes are exactly the blocks of P. On {1, 2, 3, 4} there are 15: 1 partition with a single block, 4 with the pattern 3 + 1, 3 with the pattern 2 + 2, 6 with the pattern 2 + 1 + 1, and 1 with four single-element blocks.

</details>

**12.** An ML workflow has the tasks D (download the data), C (clean it), F (select features), S (split into training and test data), T (train the model), and E (evaluate), with the direct prerequisites D before C, C before F, C before S, F before T, S before T, and T before E.

(a) Are F and S comparable in the order "must be finished before, or is the same as"?

(b) Write two different topological orders.

(c) Prove: if the direct prerequisites form a cycle x₁ before x₂, x₂ before x₃, ..., xₖ before x₁ with k ≥ 2 distinct tasks, then there is no topological order.

<details>
<summary>Answer 12</summary>

(a) No. There is no chain of prerequisites from F to S or from S to F.  
(b) D, C, F, S, T, E and D, C, S, F, T, E.

(c) **Proof.** Suppose, for contradiction, that there is a topological order, and let pos(x) be the position of task x in that sequence. Every direct prerequisite "x before y" means pos(x) < pos(y).

The cycle therefore gives pos(x₁) < pos(x₂) < ... < pos(xₖ) < pos(x₁), so pos(x₁) < pos(x₁). This is a contradiction. ■ This fits with antisymmetry: x₁ must come before x₂ and, through the chain, x₂ must come before x₁, even though x₁ ≠ x₂.

</details>

### Mixed review

**13.** (Chapter 9) Find the inverse of 9 modulo 20, then solve 9x ≡ 4 (mod 20).

<details>
<summary>Answer 13</summary>

The inverse of 9 modulo 20 is 9, because 81 = 4 × 20 + 1. Then x ≡ 9 × 4 = 36 ≡ 16 (mod 20). Check: 9 × 16 = 144 = 7 × 20 + 4.

</details>

**14.** (Chapter 4) Prove that A × (B ∩ C) = (A × B) ∩ (A × C).

<details>
<summary>Answer 14</summary>

**Proof.** Let (x, y) ∈ A × (B ∩ C). Then x ∈ A and y ∈ B ∩ C, so y ∈ B and y ∈ C. It follows that (x, y) ∈ A × B and (x, y) ∈ A × C, so (x, y) ∈ (A × B) ∩ (A × C).

Conversely, let (x, y) ∈ (A × B) ∩ (A × C).

From (x, y) ∈ A × B we get x ∈ A and y ∈ B, and from (x, y) ∈ A × C we get y ∈ C. So y ∈ B ∩ C and (x, y) ∈ A × (B ∩ C). Both inclusions are proved, so the two sets are equal. ■

</details>

## Further reading

- [Book of Proof, 3rd edition, Hammack](https://www.people.vcu.edu/~rhammack/BookOfProof/indexRED.html): Chapter 11 (Relations).
- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Sections 4.4 (Binary Relations) and 10.6 to 10.11 (Partial Orders, Equivalence Relations).
- [MIT 6.1200J, readings for each lecture](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/): lecture 15.
- Extra practice: do the exercises of the matching chapter in Book of Proof; some of the answers are at the back of the book.

---

[← Chapter 9](09-modular-arithmetic.md) · [All chapters](README.md) · [Chapter 11 →](11-functions-and-cardinality.md)
