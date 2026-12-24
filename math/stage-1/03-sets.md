# Chapter 3. Sets

[← Chapter 2](02-quantifiers-and-predicate-logic.md) · [All chapters](README.md) · [Chapter 4 →](04-direct-proof.md)

> [!NOTE]
> This chapter introduces sets, the basic language of almost every branch of mathematics and computer science. After this chapter, you can write sets in two ways and find unions, intersections, differences, complements, power sets, and Cartesian products.
>
> You can also use Venn diagrams and inclusion-exclusion for survey problems, and recognize the laws of sets as the logic laws of Chapter 1 in different clothes.
>
> **Prerequisites:** Chapter 1 (¬, ∧, ∨, ⇒, ⇔, De Morgan's laws, implications with a false hypothesis) and Chapter 2 (open sentences, quantifiers, counterexamples). From Stage 0: integers, fractions, √2, sigma notation, and the coordinate plane.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Sets and members](#sets-and-members)
  - [Equality of sets and cardinality](#equality-of-sets-and-cardinality)
  - [Number sets and set-builder notation](#number-sets-and-set-builder-notation)
  - [Subsets](#subsets)
  - [Power sets](#power-sets)
  - [Cartesian products](#cartesian-products)
  - [Set operations](#set-operations)
  - [De Morgan's laws and other laws](#de-morgans-laws-and-other-laws)
  - [The inclusion-exclusion principle](#the-inclusion-exclusion-principle)
  - [Families of sets, disjoint sets, and partitions](#families-of-sets-disjoint-sets-and-partitions)
  - [Sets in Python](#sets-in-python)
- [Worked examples](#worked-examples)
  - [Example 1: From set-builder notation to list notation](#example-1-from-set-builder-notation-to-list-notation)
  - [Example 2: Operations and a check of De Morgan](#example-2-operations-and-a-check-of-de-morgan)
  - [Example 3: A survey with three sets](#example-3-a-survey-with-three-sets)
  - [Example 4: Equality of sets with a chain of equivalences](#example-4-equality-of-sets-with-a-chain-of-equivalences)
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

We group things all the time: a shopping list, the members of a WhatsApp group, the customers who buy coffee and also bread.

Sets give us a precise language for this kind of grouping. The question "how many customers buy coffee or bread?" has a definite answer once you know how to count a union.

Python has a `set` type with exactly the same operations as this chapter. In ML, a dataset is often seen as a set of examples, and selecting features means choosing a subset of all the features.

However, real datasets often contain duplicate rows, while sets have no duplicate members. So "a dataset as a set" is a useful model, not a perfect picture.

## Core concepts

### Sets and members

The working days of a week can be collected into one object: {Monday, Tuesday, Wednesday, Thursday, Friday}. The curly braces mean "the collection of these objects, seen as a single thing".

A **set** is a collection of objects. The objects in it are called **members** or **elements**. We write x ∈ A for "x is a member of A" and x ∉ A for "x is not a member of A".

Writing a set by naming all its members is called **list notation**, for example P = {2, 3, 5, 7}, so that 5 ∈ P and 4 ∉ P.

The members of a set may themselves be sets. The set A = {1, {1, 2}} has two members: the number 1 and the set {1, 2}. So 1 ∈ A and {1, 2} ∈ A, but 2 ∉ A, because 2 is inside a box that is inside the box.

### Equality of sets and cardinality

A set only cares about who its members are, not about order or repetition. So {1, 2, 3} = {3, 1, 2} = {1, 1, 2, 3}.

> **Definition (equality of sets).** Sets A and B are **equal**, written A = B, if they have exactly the same members. In the language of Chapter 2: ∀x (x ∈ A ⇔ x ∈ B).

A set is called **finite** if its number of members is some nonnegative integer; otherwise, the set is **infinite**.

The **cardinality** of a finite set A, written |A|, is the number of distinct members. So |{1, 1, 2, 3}| = 3 and |{1, {1, 2}}| = 2. The symbol |...| is also used for absolute value, and the context decides the meaning.

A set with no members is called the **empty set**, written ∅ or {}, and |∅| = 0. Be careful: {∅} has one member, namely ∅, so |{∅}| = 1. Think of a bag that contains one empty bag.

### Number sets and set-builder notation

The standard symbols for number sets are:

- ℕ = {1, 2, 3, ...}, the **natural numbers**,
- ℤ = {..., -2, -1, 0, 1, 2, ...}, the integers,
- ℚ, the rational numbers: numbers that can be written a/b with a, b ∈ ℤ and b ≠ 0,
- ℝ, the real numbers: all points on the number line.

So -3 ∈ ℤ but -3 ∉ ℕ, 0.5 = 1/2 ∈ ℚ, and √2 ∈ ℝ (Chapter 6 proves that √2 ∉ ℚ). This module follows *Book of Proof*, so 0 ∉ ℕ.

The book Mathematics for Computer Science (MCS) includes 0, so there ℕ = {0, 1, 2, ...}. Always check the definition in the book you are reading.

The set {-3, -2, -1, 0, 1, 2, 3} can be described as "all integers whose square is less than 10".

In symbols: {x ∈ ℤ : x² < 10}, read "the set of all x in ℤ such that x² < 10". Check: 3² = 9 < 10, but 4² = 16 is not.

This way of writing is called **set-builder notation**. The form {x ∈ S : P(x)} contains all members of S that make the open sentence P(x) from Chapter 2 true, that is, its truth set.

Some books use a vertical bar: {x ∈ ℤ | x² < 10}. The universe S matters a lot: {x ∈ ℕ : x² < 10} = {1, 2, 3}, while {x ∈ ℝ : x² < 10} is infinite.

There is also the form {expression : condition}, for example {2k : k ∈ ℤ} = {..., -4, -2, 0, 2, 4, ...}, which is all the even numbers.

An **interval** is the set of real numbers between two endpoints. A square bracket means the endpoint is included, a parenthesis means it is not:

- [a, b] = {x ∈ ℝ : a ≤ x ≤ b} and (a, b) = {x ∈ ℝ : a < x < b},
- [a, b) and (a, b] contain exactly one endpoint,
- [a, ∞) = {x ∈ ℝ : x ≥ a} and (-∞, b) = {x ∈ ℝ : x < b}.

So {x ∈ ℝ : x² < 10} = (-√10, √10). On the ∞ side we always use a parenthesis, because ∞ is not a number. Watch out: (1, 3) can mean an interval or an ordered pair; the context decides.

### Subsets

Suppose A = {1, 2} and B = {1, 2, 3}. Every member of A is also a member of B, so A is "contained" in B.

> **Definition (subset).** A is a **subset** of B, written A ⊆ B, if every member of A is also a member of B: ∀x (x ∈ A ⇒ x ∈ B).
>
> If even one member of A is not a member of B, we write A ⊈ B. A is a **proper subset** of B, written A ⊊ B, if A ⊆ B and A ≠ B.

So {1, 2} ⊊ {1, 2, 3}, while {1, 2, 3} ⊆ {1, 2, 3} but it is not a proper subset. Some books write ⊂, which sometimes means ⊆ and sometimes ⊊. Some important facts:

- A ⊆ A, and ℕ ⊊ ℤ ⊊ ℚ ⊊ ℝ.
- A = B exactly when A ⊆ B and B ⊆ A. This is the standard way to prove that sets are equal, and you will practice it in Chapter 4.
- ∅ ⊆ A for every set A.

The last fact often feels strange. By definition, ∅ ⊆ A means: for every x, if x ∈ ∅ then x ∈ A. The hypothesis x ∈ ∅ is always F, and from Chapter 1 an implication with hypothesis F is T. This is a vacuously true statement, as in Chapter 1: ∅ has no member that could serve as a counterexample.

Keep ∈ and ⊆ apart. The symbol ∈ connects a member to a set, while ⊆ connects a set to a set. So 1 ∈ {1, 2} and {1} ⊆ {1, 2}, but {1} ∉ {1, 2}.

### Power sets

The set {a, b} has four subsets: ∅, {a}, {b}, and {a, b}. All four can be collected into one new set.

> **Definition (power set).** The **power set** of A, written 𝒫(A), is the set of all subsets of A: 𝒫(A) = {X : X ⊆ A}.

So 𝒫({a, b}) = {∅, {a}, {b}, {a, b}}, and 𝒫(∅) = {∅}. To form a subset, we decide the fate of each member: in or out. There are 2 choices for a and 2 choices for b, so 2 × 2 = 4.

**Fact.** If A is finite and |A| = n, then |𝒫(A)| = 2ⁿ.

The reason is the same: n members, each with 2 independent choices, give 2 × 2 × ... × 2 = 2ⁿ subsets. Every subset can be encoded as a string of n bits.

For {a, b, c}, the string 101 means {a, c}. The number 2ⁿ grows very fast: just 20 candidate features already give 2²⁰ = 1,048,576 subsets, so trying every combination of features in ML is almost always too expensive.

### Cartesian products

A food stall offers rice or noodles, with chicken, egg, or tempeh. Each order is a pair (staple, side dish), and there are 2 × 3 = 6 different orders.

An **ordered pair** (a, b) pays attention to order: (a, b) = (c, d) only if a = c and b = d. So (1, 2) ≠ (2, 1), even though {1, 2} = {2, 1}.

> **Definition (Cartesian product).** The **Cartesian product** A × B is the set of all ordered pairs (a, b) with a ∈ A and b ∈ B: A × B = {(a, b) : a ∈ A, b ∈ B}.

If A = {1, 2, 3} and B = {x, y}, then A × B = {(1, x), (1, y), (2, x), (2, y), (3, x), (3, y)}. In general, |A × B| = |A| × |B|, because each a is paired with each b.

Usually A × B ≠ B × A, since (1, x) ∈ A × B but (1, x) ∉ B × A. The coordinate plane of Stage 0 is ℝ² = ℝ × ℝ, and one row of a data table with three columns is an ordered triple, a member of the product of three sets.

### Set operations

Take U = {1, 2, ..., 8}, A = {1, 2, 3, 4}, and B = {3, 4, 5, 6}.

The members that are in A or B are {1, 2, 3, 4, 5, 6}, those in A and B are {3, 4}, the members of A that are not in B are {1, 2}, and the members of U that are not in A are {5, 6, 7, 8}. All four have names.

The **universal set** U contains all the objects under discussion. In the following definitions, the notation {x : ...} means that x ranges over U.

> **Definition (set operations).** For sets A and B inside a universal set U:

- **union**: A ∪ B = {x : x ∈ A ∨ x ∈ B},
- **intersection**: A ∩ B = {x : x ∈ A ∧ x ∈ B},
- **difference**: A - B = {x : x ∈ A ∧ x ∉ B},
- **complement**: Aᶜ = U - A = {x ∈ U : x ∉ A}.

Some books write the difference as A \ B. The complement always depends on U: for A = {1, 2}, Aᶜ = {3} when U = {1, 2, 3}, but Aᶜ = {3, 4, 5, ...} when U = ℕ.

A **Venn diagram** draws U as a rectangle and each set as a circle, as in Figure 3.1.

![Figure 3.1](images/ch03-venn-operations.png)

*Figure 3.1. The shaded regions for A ∪ B, A ∩ B, A - B, and Aᶜ inside the universal set U.*

Notice the connecting words in those definitions. The word "or" becomes ∪, "and" becomes ∩, and "not" becomes the complement. This is what turns the logic laws of Chapter 1 directly into laws of sets.

| Logic | Sets |
|---|---|
| x ∈ A ∨ x ∈ B | x ∈ A ∪ B |
| x ∈ A ∧ x ∈ B | x ∈ A ∩ B |
| ¬(x ∈ A) | x ∈ Aᶜ |
| ∀x (x ∈ A ⇒ x ∈ B) | A ⊆ B |

### De Morgan's laws and other laws

In the example above, (A ∪ B)ᶜ = {7, 8}. On the other hand, Aᶜ = {5, 6, 7, 8} and Bᶜ = {1, 2, 7, 8}, so Aᶜ ∩ Bᶜ = {7, 8} as well. This is no coincidence.

> **Theorem (De Morgan for sets).** For all sets A and B inside a universal set U, we have (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ and (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ.

**Proof.** We prove the first law; the second law is in Example B. Both sides are subsets of U, so it is enough to check every x ∈ U. For every x ∈ U, the following chain holds.

```math
\begin{aligned}
x \in (A \cup B)^c &\Leftrightarrow \neg(x \in A \cup B) && \text{definition of complement}\\
&\Leftrightarrow \neg(x \in A \lor x \in B) && \text{definition of union}\\
&\Leftrightarrow \neg(x \in A) \land \neg(x \in B) && \text{De Morgan for logic}\\
&\Leftrightarrow x \in A^c \land x \in B^c && \text{definition of complement}\\
&\Leftrightarrow x \in A^c \cap B^c && \text{definition of intersection}
\end{aligned}
```

So every x ∈ U is a member of the left side exactly when it is a member of the right side. By the definition of equality of sets, (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ. ■

We call this method a **chain of equivalences**. Every link must hold in both directions. Here are other useful laws, each one paired with a law of logic:

- distributive: A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) and A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C),
- double complement: (Aᶜ)ᶜ = A,
- difference as an intersection: A - B = A ∩ Bᶜ,
- commutative and associative, for example A ∪ B = B ∪ A and A ∩ (B ∩ C) = (A ∩ B) ∩ C.

The second method is a **membership table**, which is similar to a truth table. Every x in U falls into exactly one row according to its membership in A and B, so the rows cover all cases. Here is the table for A - B = A ∩ Bᶜ.

| x ∈ A | x ∈ B | x ∈ A - B | x ∈ Bᶜ | x ∈ A ∩ Bᶜ |
|---|---|---|---|---|
| T | T | F | F | F |
| T | F | T | T | T |
| F | T | F | F | F |
| F | F | F | T | F |

The third and fifth columns are the same in every row, so A - B = A ∩ Bᶜ.

### The inclusion-exclusion principle

In an office, 30 people bring a laptop, 22 bring a tablet, and 12 bring both. The number who bring a laptop or a tablet is not 30 + 22 = 52 people, since those twelve people are counted twice. The answer is 52 - 12 = 40.

The **inclusion-exclusion principle** for finite sets A, B, and C:

```math
\begin{aligned}
|A \cup B| &= |A| + |B| - |A \cap B| \\
|A \cup B \cup C| &= |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|
\end{aligned}
```

Check the second formula region by region in a Venn diagram. A member that is in all three sets is counted 3 times, subtracted 3 times by the pairwise intersections, then added once: 3 - 3 + 1 = 1.

A member that is in exactly two sets is counted 2 times and then subtracted once, and a member of exactly one set is counted once. So every member of the union is counted exactly once.

### Families of sets, disjoint sets, and partitions

Let Aᵢ = {1, 2, ..., i} for i = 1, 2, ..., 5. The collection {A₁, ..., A₅} is called a **family of sets** with **index** i. Its union and intersection are written much like sigma notation:

```math
\bigcup_{i=1}^{5} A_i = A_1 \cup A_2 \cup \cdots \cup A_5 = \{1, 2, 3, 4, 5\},
\qquad
\bigcap_{i=1}^{5} A_i = A_1 \cap A_2 \cap \cdots \cap A_5 = \{1\}
```

A member of the union is an x contained in at least one Aᵢ (the quantifier "there is an i"), while a member of the intersection is contained in every Aᵢ ("for every i").

The index may be infinite: the union of all [0, i] for i ∈ ℕ is [0, ∞), and their intersection is [0, 1].

> **Definition (disjoint).** A and B are **disjoint** if A ∩ B = ∅. A family of sets is disjoint if every two different sets in it are disjoint. For disjoint A and B, |A ∪ B| = |A| + |B|.

> **Definition (partition).** A **partition** of A is a family of subsets of A that satisfies three conditions: each set is nonempty, the sets are disjoint, and the union of all of them equals A.

For A = {1, 2, 3, 4, 5, 6}, the family {{1, 4}, {2, 5}, {3, 6}} is a partition, namely the grouping by remainder on division by 3.

The family {{1, 2}, {2, 3}, {4, 5, 6}} is not a partition because 2 appears twice, and {{1, 2}, {4, 5, 6}} is not one either because 3 is left out. In ML, the training, validation, and test data should form a partition of the dataset.

If an example ends up in both the training data and the test data, the test score is too optimistic; this is called **data leakage**.

### Sets in Python

The `set` type in Python follows the rules of this chapter: order does not matter and duplicate members are dropped.

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print(A | B)              # {1, 2, 3, 4, 5, 6}
print(A & B)              # {3, 4}
print(A - B)              # {1, 2}
print({3, 4} <= A)        # True
print({3, 4} < A)         # True
print(len({1, 1, 2, 3}))  # 3
```

The operator `|` is union, `&` is intersection, `-` is difference, `<=` means ⊆, and `<` means ⊊. The empty set is written `set()`, because `{}` is an empty dict.

The function `itertools.product` produces a Cartesian product, for example `list(product([1, 2], "xy"))` gives `[(1, 'x'), (1, 'y'), (2, 'x'), (2, 'y')]`.

## Worked examples

### Example 1: From set-builder notation to list notation

Write each set in list notation and find its cardinality.

- (a) {x ∈ ℕ : x ≤ 20 and x is divisible by 3} = {3, 6, 9, 12, 15, 18}, cardinality 6. The number 0 is not included because 0 ∉ ℕ.
- (b) {2k + 1 : k ∈ {0, 1, 2, 3}} = {1, 3, 5, 7}, cardinality 4. Substitute k = 0, 1, 2, 3 one at a time.
- (c) {x ∈ ℤ : -2 ≤ x < 3} = {-2, -1, 0, 1, 2}, cardinality 5. The left endpoint is included, the right endpoint is not.
- (d) {x ∈ ℝ : x² = -1} = ∅, cardinality 0, because the square of a real number is never negative.

### Example 2: Operations and a check of De Morgan

Given U = {1, 2, ..., 10}, A = {2, 4, 6, 8, 10}, and B = {1, 2, 3, 4, 5}.

1. A ∪ B = {1, 2, 3, 4, 5, 6, 8, 10}, with 2 and 4 written only once.
2. A ∩ B = {2, 4}, because only 2 and 4 are in both.
3. A - B = {6, 8, 10} and B - A = {1, 3, 5}. So the difference is not commutative.
4. Aᶜ = {1, 3, 5, 7, 9} and Bᶜ = {6, 7, 8, 9, 10}.
5. (A ∪ B)ᶜ = {7, 9} and Aᶜ ∩ Bᶜ = {7, 9}, as De Morgan says.
6. Inclusion-exclusion: |A| + |B| - |A ∩ B| = 5 + 5 - 2 = 8, and indeed |A ∪ B| = 8.

### Example 3: A survey with three sets

A survey asked 120 data workers. Of them, 80 use Python, 70 use SQL, and 30 use R. There are 50 who use Python and SQL, 20 who use Python and R, 15 who use SQL and R, and 10 who use all three.

How many use none of them, and how many use exactly one language?

Let P, Q, and R be the sets of users of Python, SQL, and R. By inclusion-exclusion, |P ∪ Q ∪ R| = 80 + 70 + 30 - 50 - 20 - 15 + 10 = 105. So 120 - 105 = 15 people use none of them.

For "exactly one", fill in the Venn diagram from the center outward (Figure 3.2).

1. The center region (all three): 10.
2. Exactly two: Python and SQL only 50 - 10 = 40, Python and R only 20 - 10 = 10, SQL and R only 15 - 10 = 5.
3. Exactly one: Python only 80 - 40 - 10 - 10 = 20, SQL only 70 - 40 - 5 - 10 = 15, R only 30 - 10 - 5 - 10 = 5.
4. So 20 + 15 + 5 = 40 people use exactly one language.

Check: the seven regions add up to 20 + 15 + 5 + 40 + 10 + 5 + 10 = 105, which matches the formula.

![Figure 3.2](images/ch03-venn-survey.png)

*Figure 3.2. The number of people in each region of the Venn diagram for the survey in Example 3.*

### Example 4: Equality of sets with a chain of equivalences

> **Proposition.** For all sets A, B, and C, we have A - (B ∪ C) = (A - B) ∩ (A - C).

**Proof.** By the definition of equality of sets, we need to show that for every object x, x ∈ A - (B ∪ C) exactly when x ∈ (A - B) ∩ (A - C). Let x be an arbitrary object. Then the following chain holds.

```math
\begin{aligned}
x \in A - (B \cup C) &\Leftrightarrow x \in A \land \neg(x \in B \lor x \in C)\\
&\Leftrightarrow x \in A \land (x \notin B \land x \notin C)\\
&\Leftrightarrow (x \in A \land x \notin B) \land (x \in A \land x \notin C)\\
&\Leftrightarrow x \in A - B \land x \in A - C\\
&\Leftrightarrow x \in (A - B) \cap (A - C)
\end{aligned}
```

The first line uses the definition of difference and then the definition of union, and the second line uses De Morgan for logic.

The third line is valid because P ∧ (Q ∧ R) and (P ∧ Q) ∧ (P ∧ R) are both T exactly when P, Q, and R are all T. The fourth line uses the definition of difference twice, and the last line uses the definition of intersection.

Because x was arbitrary, the two sets have exactly the same members, so A - (B ∪ C) = (A - B) ∩ (A - C). ■

**Self-explanation.**

(1) Why is showing "x ∈ left side ⇔ x ∈ right side for every x" enough to conclude that the two sets are equal?

(2) Why may ¬(x ∈ B ∨ x ∈ C) be replaced by x ∉ B ∧ x ∉ C?

(3) In the third line, x ∈ A appears twice. Why is that allowed?

<details>
<summary>Answer: the self-explanation question</summary>

(1) Because that is the definition of equality of sets: A = B means ∀x (x ∈ A ⇔ x ∈ B), and every line of the chain holds in both directions.

(2) Because of De Morgan's law for logic, ¬(P ∨ Q) ≡ ¬P ∧ ¬Q, where P means x ∈ B and Q means x ∈ C.

(3) Because P ≡ P ∧ P, so writing the condition x ∈ A twice does not change the truth value; the commutative and associative properties of ∧ then let us rearrange the parts.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

Given A = {1, 2} and B = {p, q, r}.

1. The set 𝒫({1, 2, 3}) has \_\_\_ members. Its members of cardinality two are {1, 2}, {1, 3}, and \_\_\_.
2. A × B = {(1, p), (1, q), (1, r), (2, p), \_\_\_, \_\_\_}, so |A × B| = \_\_\_.
3. By the result of item 2, the set 𝒫(A × B) has 2 to the power \_\_\_, that is, \_\_\_ members.

<details>
<summary>Answer: the blanks in Example A</summary>

In order: 8; {2, 3}; (2, q); (2, r); 6; 6; 64. The power set of {1, 2, 3} has 2³ = 8 members, and 2⁶ = 64.

</details>

### Example B

Complete the proof of (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ for sets A and B inside a universal set U.

**Proof.** Both sides are subsets of U, so it is enough to check every x ∈ U. By the definition of complement, x ∈ (A ∩ B)ᶜ ⇔ ¬(x ∈ \_\_\_).

By the definition of intersection, this is equivalent to ¬(x ∈ A \_\_\_ x ∈ B). By \_\_\_'s law for logic, this is equivalent to \_\_\_ ∨ ¬(x ∈ B).

By the definition of complement, this is equivalent to x ∈ Aᶜ ∨ x ∈ \_\_\_, and by the definition of union, to x ∈ \_\_\_.

Because this chain holds for every x ∈ U, by the definition of \_\_\_ of sets, (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ. ■

<details>
<summary>Answer: the blanks in Example B</summary>

In order: A ∩ B; ∧; De Morgan; ¬(x ∈ A); Bᶜ; Aᶜ ∪ Bᶜ; equality.

</details>

## Common mistakes

**Mixing up ∈ and ⊆.**

❌ **Wrong:** 1 ⊆ {1, 2}, or {1} ∈ {1, 2}. The number 1 is not a set, and {1} is not one of the members of {1, 2}.

✅ **Right:** 1 ∈ {1, 2} and {1} ⊆ {1, 2}.

**Thinking that {∅} is empty.**

❌ **Wrong:** |{∅}| = 0. The set {∅} has one member, namely ∅.

✅ **Right:** |∅| = 0 and |{∅}| = 1.

**Counting duplicate members.**

❌ **Wrong:** |{2, 3, 3, 5}| = 4. Cardinality counts distinct members.

✅ **Right:** {2, 3, 3, 5} = {2, 3, 5}, so its cardinality is 3.

**Ignoring the order in a pair.**

❌ **Wrong:** (2, 5) = (5, 2), so A × B = B × A.

✅ **Right:** for A = {2} and B = {5}, A × B = {(2, 5)} while B × A = {(5, 2)}.

**Forgetting to subtract the intersection.**

❌ **Wrong:** with 30 people bringing a laptop and 22 bringing a tablet, 52 people bring at least one of them. The twelve people who bring both are counted twice.

✅ **Right:** 30 + 22 - 12 = 40.

**A complement without a universal set.**

❌ **Wrong:** "the complement of {1, 2} is {3}" without naming U. The result depends on U.

✅ **Right:** Aᶜ = {3} if U = {1, 2, 3}, but Aᶜ = {3, 4, 5, ...} if U = ℕ.

## Recall check

Answer without looking, then check against the earlier parts of this chapter.

- Write the definition of A ⊆ B using a quantifier and an implication.
- Why is ∅ ⊆ A for every set A?
- What is |𝒫(A)| if |A| = n, and what is the reason?
- Write the inclusion-exclusion principle for three sets.
- What are the three conditions for a partition?
- What is the difference between ℕ in *Book of Proof* and in MCS?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Decide whether each is true or false.

(a) 3 ∈ {1, 2, 3}.  
(b) {3} ∈ {1, 2, 3}.  
(c) {3} ⊆ {1, 2, 3}.  
(d) ∅ ∈ {1, 2}.  
(e) ∅ ⊆ {1, 2}.  
(f) {1, 2} ∈ {1, {1, 2}}.

<details>
<summary>Answer 1</summary>

(a) T.

(b) F.

(c) T.

(d) F.

(e) T.

(f) T. In (b), the members of {1, 2, 3} are numbers, not the set {3}.

In (d), ∅ is not a member of {1, 2}, but in (e) ∅ ⊆ {1, 2} is vacuously true. In (f), {1, 2} really is one of the two members of {1, {1, 2}}.

</details>

**2.** Write in list notation and find the cardinality.

(a) {x ∈ ℤ : x² ≤ 4}.  
(b) {x ∈ ℕ : x² ≤ 4}.  
(c) {n² : n ∈ {-2, -1, 0, 1, 2}}.  
(d) {x ∈ ℝ : x² + 1 = 0}.

<details>
<summary>Answer 2</summary>

(a) {-2, -1, 0, 1, 2}, cardinality 5.  
(b) {1, 2}, cardinality 2.  
(c) {0, 1, 4}, cardinality 3, because the results are 4, 1, 0, 1, 4 and repeated values are written once.  
(d) ∅, cardinality 0.

</details>

**3.** Given U = {1, 2, ..., 9}, A = {1, 3, 5, 7, 9}, and B = {1, 2, 3, 4}. Find A ∪ B, A ∩ B, B - A, Aᶜ, and (A ∩ B)ᶜ.

<details>
<summary>Answer 3</summary>

A ∪ B = {1, 2, 3, 4, 5, 7, 9}, A ∩ B = {1, 3}, B - A = {2, 4}, Aᶜ = {2, 4, 6, 8}, and (A ∩ B)ᶜ = {2, 4, 5, 6, 7, 8, 9}.

Check with De Morgan: Bᶜ = {5, 6, 7, 8, 9}, and Aᶜ ∪ Bᶜ gives the same set.

</details>

**4.** Given A = {0, 1}. Write out A × A and 𝒫(A). What is |𝒫(A × A)|?

<details>
<summary>Answer 4</summary>

A × A = {(0, 0), (0, 1), (1, 0), (1, 1)} and 𝒫(A) = {∅, {0}, {1}, {0, 1}}. Because |A × A| = 4, we have |𝒫(A × A)| = 2⁴ = 16.

</details>

### Medium

**5.** Write all the subsets of {1, 2, 3} that contain 1. Then explain why a set with n members (n ≥ 1) has exactly 2ⁿ⁻¹ subsets that contain one particular member.

<details>
<summary>Answer 5</summary>

There are 4: {1}, {1, 2}, {1, 3}, {1, 2, 3}. The general reason: the fate of that particular member is already fixed, namely in.

There are n - 1 other members left, each of which is independently in or out, so there are 2ⁿ⁻¹ choices. For n = 3 the result is 2² = 4, which matches.

</details>

**6.** An office has 50 employees: 30 bring a laptop, 22 bring a tablet, and 12 bring both. How many bring at least one, how many bring neither, and how many bring only a laptop?

<details>
<summary>Answer 6</summary>

At least one: 30 + 22 - 12 = 40. Neither: 50 - 40 = 10. Only a laptop: 30 - 12 = 18.

</details>

**7.** Prove with a chain of equivalences that A ∩ (B - C) = (A ∩ B) - C for all sets A, B, and C.

<details>
<summary>Answer 7</summary>

**Proof.** Let x be an arbitrary object. By the definitions of intersection and difference, x ∈ A ∩ (B - C) ⇔ x ∈ A ∧ (x ∈ B ∧ x ∉ C).

By the associative law for ∧, this is equivalent to (x ∈ A ∧ x ∈ B) ∧ x ∉ C. By the definition of intersection, this is equivalent to x ∈ A ∩ B ∧ x ∉ C, and by the definition of difference, to x ∈ (A ∩ B) - C. Because x was arbitrary, A ∩ (B - C) = (A ∩ B) - C. ■

</details>

**8.** Prove with a membership table that A ∪ (A ∩ B) = A for all sets A and B.

<details>
<summary>Answer 8</summary>

The membership table:

| x ∈ A | x ∈ B | x ∈ A ∩ B | x ∈ A ∪ (A ∩ B) |
|---|---|---|---|
| T | T | T | T |
| T | F | F | T |
| F | T | F | F |
| F | F | F | F |

**Proof.** Every object x falls into exactly one of the four rows, according to its membership in A and B. In every row, the column x ∈ A ∪ (A ∩ B) is the same as the column x ∈ A. So every x is a member of A ∪ (A ∩ B) exactly when it is a member of A, and therefore A ∪ (A ∩ B) = A. ■

Another correct proof: a chain of equivalences with the **absorption law** of logic, P ∨ (P ∧ Q) ≡ P, which you can check with a four-row truth table.

</details>

### Challenging

**9.** A survey of 200 customers of digital services: 120 use a movie service (F, for film), 100 music (M), and 50 podcasts (P).

There are 60 who use F and M, 25 who use F and P, 20 who use M and P, and 10 who use all three. How many use none of them, and how many use exactly two services?

<details>
<summary>Answer 9</summary>

None of them: 25. Exactly two: 75. By inclusion-exclusion, |F ∪ M ∪ P| = 120 + 100 + 50 - 60 - 25 - 20 + 10 = 175, so 200 - 175 = 25.

Exactly two is each pairwise intersection minus the center region: (60 - 10) + (25 - 10) + (20 - 10) = 75. Check: F only 45, M only 30, P only 15, and 45 + 30 + 15 + 75 + 10 = 175.

</details>

**10.** Prove with a chain of equivalences that (A ∪ B) - C = (A - C) ∪ (B - C) for all sets A, B, and C.

<details>
<summary>Answer 10</summary>

**Proof.** Let x be an arbitrary object. By the definitions of difference and union, x ∈ (A ∪ B) - C ⇔ (x ∈ A ∨ x ∈ B) ∧ x ∉ C. By the distributive law of logic (P ∨ Q) ∧ R ≡ (P ∧ R) ∨ (Q ∧ R), this is equivalent to (x ∈ A ∧ x ∉ C) ∨ (x ∈ B ∧ x ∉ C).

By the definition of difference, this is equivalent to x ∈ A - C ∨ x ∈ B - C, and by the definition of union, to x ∈ (A - C) ∪ (B - C).

Because x was arbitrary, (A ∪ B) - C = (A - C) ∪ (B - C). ■

</details>

**11.** Someone conjectures that A - (B - C) = (A - B) - C for all sets A, B, and C. Show that this conjecture is false.

<details>
<summary>Answer 11</summary>

One counterexample is enough, as in Chapter 2. Take A = B = C = {1}. Left side: B - C = ∅, so A - (B - C) = {1}.

Right side: A - B = ∅, so (A - B) - C = ∅. Because {1} ≠ ∅, the conjecture is false.

</details>

**12.** A dataset contains examples numbered 0 to 9. A friend splits it into training data {0, 1, 2, 3, 4, 5}, validation data {6, 7}, and test data {7, 8, 9}.

Is this a partition of {0, 1, ..., 9}? Write a short Python program that checks the three conditions for a partition.

<details>
<summary>Answer 12</summary>

It is not a partition, because 7 is in both the validation data and the test data. The other two conditions hold: all three sets are nonempty and their union is {0, 1, ..., 9}. The following program checks the three conditions.

```python
data = set(range(10))
parts = [{0, 1, 2, 3, 4, 5}, {6, 7}, {7, 8, 9}]
nonempty = all(len(X) > 0 for X in parts)
disjoint = all(not (parts[i] & parts[j])
               for i in range(3) for j in range(i + 1, 3))
covers_all = set().union(*parts) == data
print(nonempty, disjoint, covers_all)  # True False True
```

</details>

### Mixed review

**13.** (Chapter 1) For the statement "If x ∈ A, then x ∈ B", write the converse and the contrapositive. Which one is logically equivalent to the original statement?

<details>
<summary>Answer 13</summary>

Converse: "If x ∈ B, then x ∈ A." Contrapositive: "If x ∉ B, then x ∉ A." The contrapositive is logically equivalent to the original statement, while the converse is not.

As a result, for A and B inside a universal set U, A ⊆ B means the same as Bᶜ ⊆ Aᶜ.

</details>

**14.** (Chapter 2) Write the negation of each statement, then decide which is true, the statement or its negation.

(a) Every natural number n satisfies n² ≥ n.  
(b) There is an integer x with x² = 2.

<details>
<summary>Answer 14</summary>

(a) Negation: there is a natural number n with n² < n. The original statement is the true one, because for n ≥ 1 we have n² - n = n(n - 1) ≥ 0.

(b) Negation: for every integer x, x² ≠ 2. The negation is the true one. If x ∈ {-1, 0, 1}, then x² ≤ 1; for any other integer, x² ≥ 4. In both cases x² ≠ 2.

</details>

## Further reading

- [Book of Proof, 3rd edition, Hammack](https://www.people.vcu.edu/~rhammack/BookOfProof/indexRED.html): Chapter 1 (Sets).
- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Section 4.1 (Sets).
- Extra practice: do the exercises of the matching chapter in Book of Proof. Answers to some of them are at the back of the book.

---

[← Chapter 2](02-quantifiers-and-predicate-logic.md) · [All chapters](README.md) · [Chapter 4 →](04-direct-proof.md)
