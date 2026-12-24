# Chapter 11. Functions and cardinality

[← Chapter 10](10-relations.md) · [All chapters](README.md) · [Chapter 12 →](12-graphs.md)

> [!NOTE]
> In Stage 0 you used functions as formulas, such as f(x) = 2x + 1. In this chapter, functions are defined precisely as sets of pairs. You then learn to prove that a function is injective, surjective, or bijective, and to use the pigeonhole principle.
>
> Finally, you will see how to compare the sizes of infinite sets, and why ℝ is bigger than ℕ.
>
> **Prerequisites:** functions, composition, and inverses from Stage 0; sets, intervals, and A × B (Chapter 3); direct proof, contrapositive, proof by cases, and contradiction (Chapters 4 to 6); remainders (Chapters 8 and 9); relations (Chapter 10).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Functions as special relations](#functions-as-special-relations)
  - [Injective, surjective, bijective](#injective-surjective-bijective)
  - [Composition](#composition)
  - [Inverse functions](#inverse-functions)
  - [Images and preimages](#images-and-preimages)
  - [The pigeonhole principle](#the-pigeonhole-principle)
  - [Cardinality and countable sets](#cardinality-and-countable-sets)
  - [Cantor's diagonal argument](#cantors-diagonal-argument)
- [Worked examples](#worked-examples)
  - [Example 1: Checking the properties of a function on a finite set](#example-1-checking-the-properties-of-a-function-on-a-finite-set)
  - [Example 2: Injective but not surjective](#example-2-injective-but-not-surjective)
  - [Example 3: The composition of two injective functions](#example-3-the-composition-of-two-injective-functions)
  - [Example 4: A bijection from ℕ to ℤ](#example-4-a-bijection-from-ℕ-to-ℤ)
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

Every person has exactly one date of birth, so the rule "person to date of birth" is a function. Two people can be born on the same date, so this function is not injective.

A national ID number, on the other hand, is designed so that two different people never get the same number. The question "can two different inputs give the same output?" comes up everywhere.

In programming, a Python `dict` is a function on a finite set of keys. A hash function maps a very large amount of data to a small number of table slots, so collisions cannot be avoided; the pigeonhole principle proves it.

In machine learning, a classification model is a function from a feature space, for example ℝ¹⁰⁰, to a set of labels. One-hot encoding is used because it is injective: two different categories never get the same vector.

The part on cardinality is more abstract, but it gives an honest and surprising fact: there are functions that no program whatsoever can compute.

## Core concepts

### Functions as special relations

Take A = {1, 2, 3} and B = {a, b, c, d}. Recall from Chapter 10 that a relation from A to B is a subset of A × B. Look at the following three relations.

- R₁ = {(1, a), (2, c), (3, c)}. Every element of A appears in exactly one pair.
- R₂ = {(1, a), (1, b), (2, c), (3, d)}. The element 1 has two pairs.
- R₃ = {(1, a), (2, b)}. The element 3 has no pair.

Only R₁ is what we call a function. A function gives every input exactly one output: not zero, and not two.

> **Definition (function).** Let A and B be sets. A **function** f from A to B is a relation f ⊆ A × B such that for every a ∈ A there is exactly one b ∈ B with (a, b) ∈ f.
>
> We write f : A → B and f(a) = b. The set A is called the **domain** and B is called the **codomain**. The set of all outputs that actually occur is called the **range**:

```math
f(A) = \{ f(a) : a \in A \} = \{ b \in B : \exists a \in A,\ f(a) = b \}.
```

The range is always a subset of the codomain, but it does not have to equal it. The function f : ℤ → ℤ with f(n) = 2n has codomain ℤ, while its range is only the set of even numbers.

For R₁, the codomain is {a, b, c, d} and the range is {a, c}. The codomain is like a return type in programming: a function that promises to return an `int` does not have to return every `int`.

> **Definition (equality of functions).** Two functions f, g : A → B are **equal** if f(x) = g(x) for every x ∈ A. Since a function is a set of pairs, this means the same as f = g as sets.

Different formulas can give the same function: on the domain {0, 1}, f(x) = x² and g(x) = x³ are equal, because 0² = 0³ and 1² = 1³. On the domain ℤ they are different, because f(2) = 4 and g(2) = 8.

### Injective, surjective, bijective

![Figure 11.1](images/ch11-function-types.png)

*Figure 11.1. Arrow diagrams of four rules: not a function, injective but not surjective, surjective but not injective, and bijective.*

Look at Figure 11.1. In the second diagram, no two arrows point to the same dot, but there is a dot in the codomain that no arrow hits.

In the third diagram, every dot in the codomain is hit by an arrow, but one dot is hit by two arrows. The fourth diagram satisfies both conditions: the elements of A and B are paired one to one.

> **Definition (injective, surjective, bijective).** Let f : A → B.

- f is **injective**, or **one-to-one**, if for all a₁, a₂ ∈ A we have f(a₁) = f(a₂) ⇒ a₁ = a₂.
- f is **surjective**, or **onto**, if for every b ∈ B there is a ∈ A with f(a) = b. In other words, the range of f equals its codomain.
- f is **bijective** if f is injective and surjective. A bijective function is also called a **bijection**.

The condition for injective is equivalent to its contrapositive (Chapter 1): a₁ ≠ a₂ ⇒ f(a₁) ≠ f(a₂), "different inputs, different outputs". This form is easy to picture, but the original form is easier to prove because it starts from an equation.

An example from ML: the one-hot encoding e for the categories {red, green, blue} gives e(red) = (1, 0, 0), e(green) = (0, 1, 0), e(blue) = (0, 0, 1), with codomain {0, 1}³.

The function e is injective, because different categories have the digit 1 in different positions. The function e is not surjective: its codomain has 2³ = 8 elements, and (1, 1, 0) is not an output of e.

Here are **proof templates** that you can copy.

- **Proving injective.** "Let a₁, a₂ ∈ A and suppose f(a₁) = f(a₂). [Work with this equation.] ... So a₁ = a₂. Hence f is injective. ■"
- **Proving surjective.** "Let b ∈ B be arbitrary. Choose a = [formula from the scratch work]. Then a ∈ A, because [reason]. Moreover, f(a) = [compute] = b. Hence f is surjective. ■" You find the formula for a by solving f(a) = b on scratch paper. The step "a ∈ A" is often forgotten, yet that is exactly where surjectivity can fail.
- **Disproving injective.** Exhibit two elements a₁ ≠ a₂ with f(a₁) = f(a₂).
- **Disproving surjective.** Exhibit one b ∈ B, then prove that there is no a ∈ A with f(a) = b.

As an example, f : ℝ → ℝ with f(x) = 2x + 1 is bijective.

**Proof.** Let a₁, a₂ ∈ ℝ and suppose f(a₁) = f(a₂). Then 2a₁ + 1 = 2a₂ + 1, so 2a₁ = 2a₂ and a₁ = a₂. Hence f is injective.

Now let b ∈ ℝ be arbitrary and choose a = (b - 1)/2. This number is real, so a ∈ ℝ, and f(a) = 2 × (b - 1)/2 + 1 = b. Hence f is surjective, and therefore f is bijective. ■

These properties depend on the domain and codomain, not only on the formula. Write [0, ∞) for the set of nonnegative real numbers (Chapter 3).

| The function x ↦ x² | Injective? | Surjective? | Short reason |
|---|---|---|---|
| ℝ → ℝ | no | no | (-1)² = 1², and -1 is not reached because x² ≥ 0 |
| [0, ∞) → ℝ | yes | no | -1 is still not reached |
| ℝ → [0, ∞) | no | yes | (-1)² = 1², but every b ≥ 0 is reached by √b |
| [0, ∞) → [0, ∞) | yes | yes | the inverse is √x |

Why is x² injective on [0, ∞)? If a² = b² with a, b ≥ 0, then (a - b)(a + b) = 0, so a = b or a = -b. In the case a = -b, we have a ≥ 0 and a = -b ≤ 0, so a = b = 0. In both cases a = b.

For finite sets, a program can check these properties directly. The function is stored as a `dict`; f is injective exactly when the number of distinct values equals |A|.

```python
def properties(f, A, B):
    values = [f[a] for a in A]
    injective = len(set(values)) == len(A)
    surjective = set(values) == set(B)
    return injective, surjective

f = {1: "a", 2: "c", 3: "c"}
g = {1: "c", 2: "a", 3: "b"}
print(properties(f, [1, 2, 3], ["a", "b", "c", "d"]))   # (False, False)
print(properties(g, [1, 2, 3], ["a", "b", "c"]))        # (True, True)
```

### Composition

Let f(x) = x + 1 and g(x) = x² on ℝ. Then g(f(3)) = g(4) = 16, while f(g(3)) = f(9) = 10. Order matters.

> **Definition (composition).** For f : A → B and g : B → C, the **composition** g ∘ f : A → C is defined by (g ∘ f)(a) = g(f(a)). Read it as "g after f": f is done first.

In the example above, (g ∘ f)(x) = (x + 1)² and (f ∘ g)(x) = x² + 1, so in general g ∘ f ≠ f ∘ g.

The composition of two injective functions is injective (Example 3), and the composition of two surjective functions is surjective (Exercise 8). Consequently, the composition of two bijections is a bijection.

In Python, composition is `g(f(x))`. A layered neural network also has the form of a composition: the output of one layer becomes the input of the next layer.

### Inverse functions

If we reverse all the arrows of the bijective diagram in Figure 11.1, the result is a function from B to A. If f is not injective, reversing the arrows leaves some dot with two outgoing arrows; if f is not surjective, there is a dot with no outgoing arrow. In either case the result is not a function.

> **Definition (inverse).** Let f : A → B. A function g : B → A is called an **inverse** of f if g(f(a)) = a for every a ∈ A and f(g(b)) = b for every b ∈ B.

> **Theorem.** A function f : A → B has an inverse if and only if f is bijective.

**Proof.** (⇒) Let g : B → A be an inverse of f. If f(a₁) = f(a₂), apply g to both sides: a₁ = g(f(a₁)) = g(f(a₂)) = a₂, so f is injective.

If b ∈ B, choose a = g(b) ∈ A; then f(a) = f(g(b)) = b, so f is surjective.

(⇐) Suppose f is bijective and let b ∈ B. Since f is surjective, there is a ∈ A with f(a) = b. Since f is injective, this a is unique: if also f(a') = b, then f(a) = f(a'), so a = a'.

Define g(b) to be this unique a. Then g is a function from B to A, because every b gets exactly one value, and by definition f(g(b)) = b.

For a ∈ A, write b = f(a); since a is the only element that maps to b, g(f(a)) = g(b) = a. Hence g is an inverse of f. ■

This inverse is unique: if g and h are both inverses of f, then for every b ∈ B we have h(b) = h(f(g(b))) = g(b). That is why we may give it a name, f⁻¹.

The Stage 0 method "swap x and y, then solve" is really a search for this inverse, and it only works because the function is bijective.

For f(x) = 2x + 1 on ℝ, f⁻¹(y) = (y - 1)/2, exactly the formula for a in the proof of surjectivity above.

### Images and preimages

Let f : ℤ → ℤ with f(n) = n². The image of the set {-2, -1, 0, 1, 2} is {0, 1, 4}. In the other direction, the integers whose square is 4, 5, or 9 are -3, -2, 2, and 3.

> **Definition (image, preimage).** Let f : A → B, X ⊆ A, and Y ⊆ B. The **image** of X is f(X) = {f(x) : x ∈ X}. The **preimage** of Y is f⁻¹(Y) = {a ∈ A : f(a) ∈ Y}.

In the example above, f⁻¹({4, 5, 9}) = {-3, -2, 2, 3} and f⁻¹({-1}) = ∅. This function has no inverse, but preimages are still defined. So the symbol f⁻¹(Y) stands for a set, not for a value of an inverse function.

The range of f is the image of the whole domain, f(A).

### The pigeonhole principle

There are 13 people in a room and only 12 months.

If each month held at most one person, there would be room for only 12 people. So there must be two people born in the same month, even though we do not know which month. This is the **pigeonhole principle**: if more than k objects are put into k boxes, some box contains at least two objects.

> **Theorem (pigeonhole).** Let A and B be finite sets with |A| > |B|. Then there is no injective function f : A → B.

**Proof.** We prove the contrapositive: if there is an injective function f : A → B, then |A| ≤ |B|.

Since f is injective, different elements of A have different images, so f(A) has exactly |A| elements. Since f(A) ⊆ B, it has at most |B| elements. Hence |A| ≤ |B|. ■

Here the elements of A are the objects, the elements of B are the boxes, and f tells which object goes into which box. The general version uses the **ceiling** (rounding up): ⌈x⌉ is the smallest integer that is ≥ x.

For example, ⌈2.5⌉ = 3 and ⌈4⌉ = 4. In Python it is `math.ceil`.

> **Theorem (pigeonhole, general version).** If n objects are put into k boxes, with n, k ∈ ℕ, then some box contains at least ⌈n/k⌉ objects.

**Proof.** Suppose, for contradiction, that every box contains at most ⌈n/k⌉ - 1 objects. Since ⌈n/k⌉ is the smallest integer that is ≥ n/k, the smaller integer ⌈n/k⌉ - 1 is not ≥ n/k, so ⌈n/k⌉ - 1 < n/k.

Then the total number of objects is at most k(⌈n/k⌉ - 1), which is less than k × n/k = n. This contradicts the fact that there are n objects. ■

An example from geometry: among any 5 points in a square of side 1, there are always two points whose distance is ≤ √2/2. Divide the square into 4 small squares of side 1/2 (Figure 11.2).

Each point goes into one small square; a point on a boundary line is assigned to just one of the squares it touches. Since 5 > 4, two of the points are in the same small square.

The x-coordinates of these two points differ by at most 1/2, and so do their y-coordinates, so their distance is at most √((1/2)² + (1/2)²) = √2/2 ≈ 0.707.

![Figure 11.2](images/ch11-pigeonhole.png)

*Figure 11.2. Five points in a square of side 1 divided into four small squares; two of the points must land in the same small square.*

An application in computing: if a hash table has 100 slots and you store more than 100 different keys, there must be two keys in the same slot.

Likewise, a hash function from all strings to 64-bit numbers cannot be injective, because there are far more strings than 2⁶⁴. That is why every hash-based data structure needs a way to handle collisions.

### Cardinality and countable sets

If every seat in a movie theater is taken by exactly one person and nobody is standing, the number of people equals the number of seats, with no need to count. This one-to-one pairing is a bijection.

Even counting "1, 2, 3, ..., n" really means building a bijection from {1, 2, ..., n} to the set being counted.

> **Definition (same cardinality).** Sets A and B have the **same cardinality**, written |A| = |B|, if there is a bijection f : A → B.

For finite sets, this definition agrees with the cardinality of Chapter 3, the number of elements. What is new is that the definition also applies to infinite sets.

Let E = {2, 4, 6, ...} be the set of positive even numbers.

The function f : ℕ → E with f(n) = 2n is injective (2m = 2n ⇒ m = n) and surjective (every e ∈ E has the form 2k with k a positive integer, and f(k) = e). So |ℕ| = |E|, even though E ⊊ ℕ.

With infinite sets, a part can be as big as the whole.

> **Definition (countable).** A set A is **countably infinite** if |A| = |ℕ|. A set A is **countable** if A is finite or countably infinite. An infinite set that is not countable is called **uncountable**.

A bijection f : ℕ → A is the same as arranging the elements of A in a list f(1), f(2), f(3), ... that contains every element of A exactly once. So "countably infinite" means that the elements of A can be put in a queue with the numbers 1, 2, 3, and so on.

For ℤ, the queue is 0, 1, -1, 2, -2, 3, -3, ..., that is,

```math
f(n) = \begin{cases} \dfrac{n}{2} & \text{if } n \text{ is even}, \\[2mm] -\dfrac{n - 1}{2} & \text{if } n \text{ is odd}. \end{cases}
```

Example 4 proves that f is a bijection, so |ℕ| = |ℤ|.

![Figure 11.3](images/ch11-bijection-n-z.png)

*Figure 11.3. A bijection from ℕ to ℤ: even natural numbers map to the positive integers, odd natural numbers map to zero and the negative integers.*

The set ℚ⁺ of all positive rational numbers is also countably infinite. Each of its elements can be written in exactly one way as p/q with p, q ∈ ℕ and gcd(p, q) = 1.

Arrange the fractions by p + q = 2, 3, 4, ..., within each group by p from large to small, and skip fractions such as 2/2 that are not in lowest terms. This pattern walks through the grid of fractions diagonally.

Each group is finite, and each p/q appears exactly once, in the group p + q.

```python
from math import gcd

def positive_rationals(count):
    fractions, s = [], 2
    while len(fractions) < count:
        for p in range(s - 1, 0, -1):
            if gcd(p, s - p) == 1 and len(fractions) < count:
                fractions.append(f"{p}/{s - p}")
        s += 1
    return fractions

print(positive_rationals(10))
```

The output is `['1/1', '2/1', '1/2', '3/1', '1/3', '4/1', '3/2', '2/3', '1/4', '5/1']`. By alternating each element with its negative and putting 0 at the front, just as for ℤ, we see that ℚ is countable too.

### Cantor's diagonal argument

Not every infinite set is countable. An **infinite binary sequence** is a sequence b₁ b₂ b₃ ... in which every digit is 0 or 1, for example 0101... or 1111.... Let S be the set of all such sequences.

> **Theorem (Cantor).** The set S is uncountable.

**Proof.** The set S is infinite, because it contains the distinct sequences 1000..., 0100..., 0010..., and so on. Suppose, for contradiction, that S is countably infinite.

Then there is a bijection f : ℕ → S; write sₙ = f(n), so that s₁, s₂, s₃, ... is a list containing every element of S. Build a sequence d = d₁ d₂ d₃ ... by this rule: dₙ = 1 if the nth digit of sₙ is 0, and dₙ = 0 if the nth digit of sₙ is 1.

Then d ∈ S. However, for every n ∈ ℕ, the sequence d differs from sₙ in the nth digit, so d ≠ sₙ. This means that d is not in the list, so f is not surjective. This contradicts the fact that f is a bijection. Hence S is uncountable. ■

The following table shows the beginning of such a list. The bold digits are the diagonal, and d is formed by flipping each bold digit.

| | digit 1 | digit 2 | digit 3 | digit 4 | digit 5 | ... |
|---|---|---|---|---|---|---|
| s₁ | **0** | 1 | 0 | 1 | 0 | ... |
| s₂ | 1 | **1** | 1 | 1 | 1 | ... |
| s₃ | 0 | 0 | **0** | 0 | 0 | ... |
| s₄ | 1 | 0 | 1 | **1** | 0 | ... |
| s₅ | 0 | 1 | 1 | 0 | **1** | ... |
| d | 1 | 0 | 1 | 0 | 0 | ... |

The same idea shows that ℝ is uncountable: from a list x₁, x₂, x₃, ... build d = 0.d₁d₂d₃... with dₙ = 6 if the nth digit after the decimal point of xₙ is 5, and dₙ = 5 if it is not.

The digits 5 and 6 are chosen because decimal expansions that are not unique, such as 0.5000... = 0.4999..., always end in 0s forever or 9s forever. So the expansion of d is unique, and if d = xₙ, the expansion chosen for xₙ would have to be the expansion of d, yet the two differ in the nth digit.

The link to computer science, in brief: every Python program is a finite text, so all programs can be put in a queue by length and then alphabetically, and the set of programs is countable.

Every function g : ℕ → {0, 1} is the same as a binary sequence g(1) g(2) g(3) ..., so there are uncountably many such functions. Consequently, there are functions that no program computes, which is the starting point of computability theory.

## Worked examples

### Example 1: Checking the properties of a function on a finite set

Let A = {1, 2, 3, 4}, B = {p, q, r}, and f = {(1, p), (2, q), (3, p), (4, r)}. Is f a function from A to B? Find the range of f, f({1, 3}), and f⁻¹({p, q}), then check whether f is injective and surjective.

1. Each of the elements 1, 2, 3, 4 appears as a first component exactly once, and all the second components are in B. So f is a function.
2. Its range is {f(1), f(2), f(3), f(4)} = {p, q, r} = B, so f is surjective.
3. f(1) = f(3) = p although 1 ≠ 3, so f is not injective.
4. f({1, 3}) = {p}, because both elements map to p.
5. f⁻¹({p, q}) = {1, 2, 3}, the elements of A whose image is p or q.

In fact, there is no injective function from A to B at all, because |A| = 4 > 3 = |B| (pigeonhole).

### Example 2: Injective but not surjective

Prove that f : ℤ → ℤ with f(n) = 2n + 1 is injective but not surjective.

Scratch work: to reach b we need 2n + 1 = b, that is, n = (b - 1)/2. This is an integer only if b is odd. So the candidates for a b that is not reached are the even numbers, for example 2.

**Proof.** Let m, n ∈ ℤ and suppose f(m) = f(n). Then 2m + 1 = 2n + 1, so 2m = 2n and m = n. Hence f is injective.

Now we show that 2 ∈ ℤ is not in the range of f.

Suppose, for contradiction, that there is n ∈ ℤ with f(n) = 2. Then 2n + 1 = 2, so n = 1/2. This contradicts n ∈ ℤ, because 0 < 1/2 < 1 and there is no integer between 0 and 1. So there is no n ∈ ℤ with f(n) = 2, and f is not surjective. ■

**Self-explanation.**

(a) Why does the proof of injectivity start from f(m) = f(n) and not from m = n?  
(b) Why is it enough to show one number, namely 2, that is not reached?  
(c) The same formula as a function ℝ → ℝ is surjective. Which step now succeeds?

<details>
<summary>Answer: the self-explanation question</summary>

(a) Injectivity is the implication f(m) = f(n) ⇒ m = n, so we assume its hypothesis. The direction m = n ⇒ f(m) = f(n) is always true for any function, so it is of no use.

(b) Surjective means "for every b there is n with f(n) = b". Its negation (Chapter 2) is "there is b such that there is no n with f(n) = b", so one b is enough.

(c) On ℝ, the choice n = (b - 1)/2 is always an element of the domain, so the step that fails on ℤ now succeeds.

</details>

### Example 3: The composition of two injective functions

> **Proposition.** If f : A → B and g : B → C are both injective, then g ∘ f : A → C is injective.

Scratch work: we start from (g ∘ f)(a₁) = (g ∘ f)(a₂) and must arrive at a₁ = a₂. We have two tools: the injectivity of g to strip off g, and the injectivity of f to strip off f.

**Proof.** Let a₁, a₂ ∈ A and suppose (g ∘ f)(a₁) = (g ∘ f)(a₂). By the definition of composition, g(f(a₁)) = g(f(a₂)).

The elements f(a₁) and f(a₂) are in B, and g is injective, so f(a₁) = f(a₂). Since f is injective, a₁ = a₂. Hence g ∘ f is injective. ■

**Self-explanation.**

(a) Why is the injectivity of g used before the injectivity of f?  
(b) Why do we need to mention that f(a₁) and f(a₂) are in B?  
(c) Does this proof need f or g to be surjective?

<details>
<summary>Answer: the self-explanation question</summary>

(a) The starting equation has the form g(something) = g(something), and only the injectivity of g can strip off the outer g. After that, f(a₁) = f(a₂) remains, and only then does the injectivity of f help.

(b) The injectivity of g only speaks about elements of the domain of g, which is B.

(c) No; only the definition of composition and injectivity are used.

</details>

### Example 4: A bijection from ℕ to ℤ

Prove that the function f : ℕ → ℤ above, with f(n) = n/2 for even n and f(n) = -(n - 1)/2 for odd n, is a bijection.

Scratch work: a table for n = 1, 2, ..., 7 gives 0, 1, -1, 2, -2, 3, -3. Positive outputs come from even n, and outputs ≤ 0 come from odd n. The sign of the output tells us the parity of the input.

**Proof.** First, f(n) really is an integer. If n is even, then n = 2k for some k ∈ ℤ and f(n) = k; since 2k ≥ 1 and k is an integer, k ≥ 1.

If n is odd, then n = 2k + 1 for some k ∈ ℤ and f(n) = -k; since 2k + 1 ≥ 1, we have k ≥ 0. So f(n) ≥ 1 for even n and f(n) ≤ 0 for odd n.

Injective. Let m, n ∈ ℕ and suppose f(m) = f(n).

If m and n had different parity, one of the outputs would be ≥ 1 and the other ≤ 0, so they could not be equal. Hence m and n are both even or both odd.

If both are even, then m/2 = n/2, so m = n. If both are odd, then -(m - 1)/2 = -(n - 1)/2, so m - 1 = n - 1 and m = n.

Surjective. Let z ∈ ℤ be arbitrary. If z ≥ 1, choose n = 2z. Then n ∈ ℕ, n is even, and f(n) = 2z/2 = z.

If z ≤ 0, choose n = 1 - 2z. Then n ≥ 1, n is odd, and f(n) = -(1 - 2z - 1)/2 = z. So every z is in the range of f, and f is a bijection. ■

**Self-explanation.**

(a) Why does the proof of injectivity need to separate the cases of equal parity and different parity?  
(b) In the surjective part, why must we check that n = 1 - 2z ≥ 1?  
(c) What role does the first paragraph of the proof (f(n) ≥ 1 or f(n) ≤ 0) play in the injective part?

<details>
<summary>Answer: the self-explanation question</summary>

(a) The formula for f is different for even and odd n, so we need to know which formula applies to m and which to n; if the parity is the same, one formula is used on both sides.

(b) The domain of f is ℕ, so n must be a natural number; for z ≤ 0, -2z ≥ 0 and so n = 1 - 2z ≥ 1.

(c) That paragraph shows that even n gives outputs ≥ 1 and odd n gives outputs ≤ 0, and this is what rules out the case of different parity.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

Prove that f : ℝ - {1} → ℝ - {2} with f(x) = 2x/(x - 1) is bijective. (ℝ - {1} is ℝ without the number 1.)

**Proof.** First, f(x) ≠ 2 for every x ≠ 1: if 2x/(x - 1) = 2, then 2x = 2x - 2, so 0 = \_\_\_, which is impossible. So f really is a function into ℝ - {2}.

Injective. Let a, b ∈ ℝ - {1} and suppose f(a) = f(b). Multiply both sides by (a - 1)(b - 1), which is nonzero: 2a(b - 1) = \_\_\_. Expand: 2ab - 2a = 2ab - 2b, so \_\_\_ = \_\_\_, and hence a = b.

Surjective. Let y ∈ ℝ - {2}. From 2x/(x - 1) = y, the scratch work gives the choice x = \_\_\_, which is defined because y ≠ 2.

Also x ≠ 1, for if y/(y - 2) = 1 then y = y - 2, which is impossible. Then y/(y - 2) - 1 = \_\_\_/(y - 2), so f(x) = [2y/(y - 2)] / [\_\_\_/(y - 2)] = y. Hence f is bijective. ■

<details>
<summary>Answer: the blanks in Example A</summary>

In order: -2; 2b(a - 1); -2a and -2b; y/(y - 2); 2; 2. From 2a(b - 1) = 2b(a - 1) we get -2a = -2b.

From 2x = y(x - 1) we get x(2 - y) = -y, so x = y/(y - 2). Then y/(y - 2) - 1 = (y - (y - 2))/(y - 2) = 2/(y - 2), and f(x) = 2y/2 = y.

</details>

### Example B

Prove that among any 6 integers a₁, a₂, ..., a₆ there are two, aᵢ and aⱼ with i ≠ j, whose difference is divisible by 5.

**Proof.** The remainder of any integer on division by 5 is an element of {0, 1, 2, 3, 4}, which has \_\_\_ elements. Think of the remainders as boxes.

Since 6 > \_\_\_, by the pigeonhole principle there are two indices i ≠ j such that aᵢ and aⱼ have the same remainder, call it r.

Then aᵢ = 5q₁ + r and aⱼ = 5q₂ + r for some integers q₁ and q₂. So aᵢ - aⱼ = 5(\_\_\_), and since \_\_\_ is an integer, 5 | (aᵢ - aⱼ). ■

This statement does not hold for 5 integers; a counterexample is \_\_\_.

<details>
<summary>Answer: the blanks in Example B</summary>

In order: 5; 5; q₁ - q₂; q₁ - q₂; for example 0, 1, 2, 3, 4. The difference of two different numbers from 0 to 4 is 1, 2, 3, or 4 (or the negative of one of these), and none of these is divisible by 5.

</details>

## Common mistakes

**Proving injectivity from the wrong direction.**

A wrong "proof": "Suppose a = b. Then f(a) = f(b), so f is injective." That sentence is true for every function, so it proves nothing. Correct version: start from f(a) = f(b), then derive a = b.

**Forgetting to check a ∈ A when proving surjectivity.**

A wrong "proof" that f(n) = 2n + 1 from ℤ to ℤ is surjective: "Let b be given and choose n = (b - 1)/2; then f(n) = b."

The error is here: for b = 2, n = 1/2 ∉ ℤ. Correct version: after choosing a, prove that a is an element of the domain (see Example 2).

**Naming a property without the domain and codomain.**

"x² is injective" or "x² is not surjective" has no meaning yet. The table for the squaring function shows that all four combinations can happen. Correct version: always write f : A → B in full.

**Thinking that f⁻¹(Y) means f has an inverse.**

For f(n) = n² on ℤ, f⁻¹({4}) = {-2, 2} is defined even though f has no inverse. Correct version: preimages always exist, while an inverse function exists only for a bijection.

**Composing in the wrong order.**

For f(x) = x + 1 and g(x) = x², writing (g ∘ f)(x) = x² + 1. That is f ∘ g. Correct version: (g ∘ f)(x) = g(f(x)) = (x + 1)²; the function written on the right is done first.

**Misreading the diagonal argument.**

"If d is not in the list, just add d at the front, done." The new list is also a list, so the same argument produces another sequence that is not in it. Correct version: Cantor's proof works for every list, so no list is complete.

## Recall check

Answer without looking, then check against the earlier parts of this chapter.

- What condition must a relation f ⊆ A × B satisfy to be called a function? What is the difference between the codomain and the range?
- Write the proof template for showing that f is injective and the proof template for showing that f is surjective.
- Which functions have an inverse? Write the definition of an inverse.
- State the pigeonhole principle and its general version with ⌈n/k⌉.
- When is |A| = |B|? What does "countably infinite" mean?
- Explain in two sentences how the sequence d is built in Cantor's diagonal argument.

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Let A = {1, 2, 3} and B = {x, y}. Which of these relations are functions from A to B? For those that are, find the range.

(a) {(1, x), (2, y), (3, x)}.  
(b) {(1, x), (2, y)}.  
(c) {(1, x), (1, y), (2, x), (3, y)}.

<details>
<summary>Answer 1</summary>

(a) A function, with range {x, y}.  
(b) Not a function, because 3 has no pair.  
(c) Not a function, because 1 has two pairs.

</details>

**2.** Let f : {1, 2, 3, 4, 5} → {0, 1, 2, 3, 4} with f(n) = n² mod 5, the remainder when n² is divided by 5. Find the range of f, f({1, 2}), f⁻¹({4}), and f⁻¹({2, 3}). Is f injective? Is f surjective?

<details>
<summary>Answer 2</summary>

The range is {0, 1, 4}; f({1, 2}) = {1, 4}; f⁻¹({4}) = {2, 3}; f⁻¹({2, 3}) = ∅; not injective (f(2) = f(3)) and not surjective (2 is not reached).

The values are f(1) = 1, f(2) = 4, f(3) = 4, f(4) = 1, f(5) = 0, because 9 = 5 + 4 and 16 = 15 + 1.

</details>

**3.** Let f, g : ℝ → ℝ with f(x) = 3x - 2 and g(x) = x² + 1. Find (g ∘ f)(x), (f ∘ g)(x), and (g ∘ f)(1).

<details>
<summary>Answer 3</summary>

(g ∘ f)(x) = (3x - 2)² + 1 = 9x² - 12x + 5, (f ∘ g)(x) = 3(x² + 1) - 2 = 3x² + 1, and (g ∘ f)(1) = g(1) = 2.

</details>

**4.** Let A = {1, 2, 3} and B = {a, b}. How many functions are there from A to B? How many are injective? How many are surjective?

<details>
<summary>Answer 4</summary>

8 functions, 0 injective, 6 surjective. Each element of A has 2 choices for its image, so there are 2 × 2 × 2 = 8 functions. None is injective because 3 > 2 (pigeonhole).

The only functions that are not surjective are the two constant functions (everything to a, or everything to b), so there are 8 - 2 = 6 surjective functions.

</details>

### Medium

**5.** Prove that f : ℝ → ℝ with f(x) = 5 - 3x is bijective, then find f⁻¹.

<details>
<summary>Answer 5</summary>

f⁻¹(y) = (5 - y)/3.

**Proof.** Let a₁, a₂ ∈ ℝ and suppose f(a₁) = f(a₂). Then 5 - 3a₁ = 5 - 3a₂, so -3a₁ = -3a₂ and a₁ = a₂; f is injective.

Let b ∈ ℝ be arbitrary and choose a = (5 - b)/3, which is a real number. Then f(a) = 5 - 3 × (5 - b)/3 = 5 - (5 - b) = b; f is surjective. Hence f is bijective. ■

The inverse is f⁻¹(y) = (5 - y)/3, because (5 - (5 - 3x))/3 = x and f((5 - y)/3) = y as computed above.

</details>

**6.** Prove that g : ℕ → ℕ with g(n) = n² is injective but not surjective.

<details>
<summary>Answer 6</summary>

**Proof.** Let m, n ∈ ℕ and suppose g(m) = g(n), that is, m² = n². Then (m - n)(m + n) = 0.

Since m, n ≥ 1, the factor m + n ≥ 2 is nonzero, so m - n = 0 and m = n. Hence g is injective.

To show that g is not surjective, we prove that 2 is not in the range.

If n = 1, then n² = 1 ≠ 2; if n ≥ 2, then n² ≥ 4 > 2. So there is no n ∈ ℕ with n² = 2. ■

</details>

**7.** A class has 30 students, and the exam scores are integers from 0 to 10.

(a) Prove that at least 3 students have the same score.  
(b) Must there be 4 students with the same score?

<details>
<summary>Answer 7</summary>

(a) True.

(b) Not necessarily. For (a), there are 11 possible scores (boxes) and 30 students (objects), so by the general version some score is shared by at least ⌈30/11⌉ = 3 students, because 30/11 ≈ 2.73.

For (b), suppose for example that 8 of the scores are held by 3 students each and the other 3 scores by 2 students each: 8 × 3 + 3 × 2 = 30, and no score is held by 4 students.

</details>

**8.** Prove that if f : A → B and g : B → C are both surjective, then g ∘ f is surjective.

<details>
<summary>Answer 8</summary>

**Proof.** Let c ∈ C be arbitrary. Since g is surjective, there is b ∈ B with g(b) = c.

Since f is surjective, there is a ∈ A with f(a) = b. Then (g ∘ f)(a) = g(f(a)) = g(b) = c. Hence g ∘ f is surjective. ■

Notice the direction: we start from C and go backward through g, then through f.

</details>

### Challenging

**9.** Prove that f : ℕ × ℕ → ℕ with f(m, n) = 2ᵐ⁻¹(2n - 1) is bijective. Conclude that ℕ × ℕ is countably infinite.

<details>
<summary>Answer 9</summary>

**Proof.** For m, n ∈ ℕ, the numbers 2ᵐ⁻¹ and 2n - 1 are natural numbers, so f(m, n) ∈ ℕ.

Surjective. Let k ∈ ℕ. Integers a ≥ 0 with 2ᵃ | k exist (for example a = 0), and every such a satisfies a < 2ᵃ ≤ k, so there are only finitely many.

Take the largest such a, and write k = 2ᵃu with u ∈ ℕ. The number u is odd, for if u = 2w then 2ᵃ⁺¹ | k, contradicting the choice of a.

So u = 2j + 1 with j ≥ 0, and with n = j + 1 ∈ ℕ we get u = 2n - 1. Hence f(a + 1, n) = 2ᵃ(2n - 1) = k.

Injective. Suppose f(m, n) = f(p, q), that is, 2ᵐ⁻¹(2n - 1) = 2ᵖ⁻¹(2q - 1).

Without loss of generality, m ≥ p (otherwise swap the roles of the two pairs). Divide both sides by 2ᵖ⁻¹: 2ᵐ⁻ᵖ(2n - 1) = 2q - 1. The right side is odd.

If m > p, the left side is even, which is impossible. So m = p, and then 2n - 1 = 2q - 1 and n = q. Hence (m, n) = (p, q). ■

Since f is a bijection, f⁻¹ : ℕ → ℕ × ℕ is also a bijection, so |ℕ × ℕ| = |ℕ|.

</details>

**10.** Find the mistake in the following "proof", then decide whether the claim is true. Claim: f : ℝ → ℝ with f(x) = x² - 4x is injective.

"Proof": Let a, b ∈ ℝ and suppose a = b. Then a² = b² and 4a = 4b, so a² - 4a = b² - 4b, that is, f(a) = f(b). Hence f is injective.

<details>
<summary>Answer 10</summary>

The mistake: the "proof" shows a = b ⇒ f(a) = f(b), which is true for every function. Injectivity requires the opposite direction, f(a) = f(b) ⇒ a = b. The claim is false: f(0) = 0 and f(4) = 16 - 16 = 0, yet 0 ≠ 4.

</details>

**11.** Let f : A → B and g : B → C.

(a) Prove that if g ∘ f is injective, then f is injective.  
(b) Give an example of f and g such that g ∘ f is injective but g is not injective.

<details>
<summary>Answer 11</summary>

(a) **Proof.** Let a₁, a₂ ∈ A and suppose f(a₁) = f(a₂). Apply g to both sides: g(f(a₁)) = g(f(a₂)), that is, (g ∘ f)(a₁) = (g ∘ f)(a₂). Since g ∘ f is injective, a₁ = a₂. Hence f is injective. ■

(b) Take A = {1}, B = {1, 2}, C = {1}, f(1) = 1, and g(1) = g(2) = 1. The domain of g ∘ f has only one element, so g ∘ f is injective, but g is not injective because g(1) = g(2).

</details>

**12.** (Application) A hash table has 100 slots numbered 0 to 99, and an integer key k is stored in slot h(k) = k mod 100.

(a) Explain why 101 different keys must produce a collision, that is, two keys in the same slot.

(b) What is the smallest number of different keys that guarantees a slot with at least 4 keys? Show that one key fewer is not enough.

(c) Why is there no injective hash function from the set of all strings to {0, 1, ..., 99}, no matter how clever its formula is?

<details>
<summary>Answer 12</summary>

(a) View h as a function from the set of 101 keys to {0, 1, ..., 99}, which has 100 elements. Since 101 > 100, by the pigeonhole principle h is not injective on those keys, so there are two different keys in the same slot.

(b) 301. By the general version, 301 keys give a slot with at least ⌈301/100⌉ = 4 keys. With the 300 keys 0, 1, ..., 299, each slot r contains exactly 3 keys (r, r + 100, r + 200), so 300 is not enough.

(c) If such a hash function were injective, then its restriction to 101 different strings, for example "a", "aa", "aaa", and so on, would also be injective, yet 101 > 100. This contradicts the pigeonhole principle.

</details>

### Mixed review

**13.** (Chapter 10) The relation R on {1, 2, 3} is {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)}. Is R reflexive, symmetric, antisymmetric, transitive? If R is an equivalence relation, write its equivalence classes.

<details>
<summary>Answer 13</summary>

Reflexive yes, symmetric yes, antisymmetric no, transitive yes; the classes are {1, 2} and {3}. Reflexive because (1, 1), (2, 2), (3, 3) ∈ R. Symmetric because (1, 2) and (2, 1) are both present, and for the same reason not antisymmetric (1 ≠ 2).

Transitive because pairs that can be chained either involve only 1 and 2, and all pairs (a, c) with a, c ∈ {1, 2} are in R, or are (3, 3) with itself, which gives (3, 3) again.

</details>

**14.** (Chapter 8) Compute gcd(84, 36) with the Euclidean algorithm, then write it as 84x + 36y with integers x and y.

<details>
<summary>Answer 14</summary>

gcd(84, 36) = 12 = 84 × 1 + 36 × (-2). Euclidean steps: 84 = 2 × 36 + 12, then 36 = 3 × 12 + 0. From the first line, 12 = 84 - 2 × 36, so x = 1 and y = -2.

</details>

## Further reading

- [Book of Proof, 3rd edition, Hammack](https://www.people.vcu.edu/~rhammack/BookOfProof/indexRED.html): Chapter 12 (Functions) and Chapter 14 (Cardinality of Sets).
- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Sections 4.3 and 4.5, and Chapter 8 (Infinite Sets).
- Extra practice: do the exercises of the matching chapters in Book of Proof; some of the answers are at the back of the book.

---

[← Chapter 10](10-relations.md) · [All chapters](README.md) · [Chapter 12 →](12-graphs.md)
