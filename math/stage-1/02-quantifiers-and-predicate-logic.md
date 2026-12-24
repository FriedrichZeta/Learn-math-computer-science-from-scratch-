# Chapter 2. Quantifiers and predicate logic

[← Chapter 1](01-propositional-logic.md) · [All chapters](README.md) · [Chapter 3 →](03-sets.md)

> [!NOTE]
> After this chapter, you can turn open sentences into statements with the quantifiers "for every" and "there exists", find their truth values, and negate them correctly. You will also understand why the order of quantifiers matters, translate everyday sentences into symbols, and prove and disprove quantified statements with clear templates.
>
> **Prerequisites:** Chapter 1, especially implications, De Morgan's laws, and negating an implication. From Stage 0: integers, fractions, squares, and inequalities.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Predicates and the universe of discourse](#predicates-and-the-universe-of-discourse)
  - [The universal quantifier](#the-universal-quantifier)
  - [The existential quantifier](#the-existential-quantifier)
  - [Proving and disproving](#proving-and-disproving)
  - [Negating quantifiers](#negating-quantifiers)
  - [Translating everyday sentences](#translating-everyday-sentences)
  - [Nested quantifiers](#nested-quantifiers)
  - [The most common form of a theorem](#the-most-common-form-of-a-theorem)
  - [Quantifiers in Python](#quantifiers-in-python)
- [Worked examples](#worked-examples)
  - [Example 1: The universe decides the value](#example-1-the-universe-decides-the-value)
  - [Example 2: Translating and negating](#example-2-translating-and-negating)
  - [Example 3: The order of quantifiers](#example-3-the-order-of-quantifiers)
  - [Example 4: Uniqueness](#example-4-uniqueness)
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

Almost every theorem contains the word "every" or "exists", often hidden.

"The square of a real number is never negative" really means "for every real number x, x² ≥ 0". Its negation must be precise too: the opposite of "all trains today are on time" is "there is a train today that is late", not "all trains today are late".

In Python, `all()` and `any()` are quantifiers for finite data, and a single failing test is a counterexample.

ML papers are full of sentences like "for every ε > 0 there exists ... such that ...", which you can read only if you understand the order of quantifiers. This chapter gives you the language; the analysis behind such sentences comes much later.

## Core concepts

### Predicates and the universe of discourse

In Chapter 1, "x > 3" was not a statement because its value depends on x. A sentence like this is called a **predicate** and is written P(x). Let P(x) be "x² = 4". Then P(2) is a true statement and P(3) is a false statement.

Before judging it, we must know what x may be replaced with. The collection of those values is called the **universe of discourse** or **domain**. We use the symbol ℤ for the integers and ℝ for the real numbers.

The notation x ∈ ℤ is read "x is a member of ℤ", which means x is an integer; the symbol ∈ is covered formally in Chapter 3.

All the values in the universe that make P(x) true form the **truth set** of P(x). For "x² = 4" with universe ℤ, the truth set consists of 2 and -2. If the universe is the positive integers, it is only 2. So the universe affects the answer.

A predicate may have more than one variable, for example Q(x, y) is "x + y = 0". In Python, a predicate is a function that returns `True` or `False`, for example `def P(x): return x * x == 4`.

### The universal quantifier

"For every real number x, x² ≥ 0" is written ∀x ∈ ℝ, x² ≥ 0. The symbol ∀ is called the **universal quantifier** and is read "for every" or "for all".

> **Definition (universal quantifier).** The statement ∀x P(x) is T if P(x) is true for every x in the universe. It is F if there is at least one x in the universe that makes P(x) false. Such a value of x is called a **counterexample**.

For example, ∀x ∈ ℝ, x² ≥ x is F. For x = 1/2 we get x² = 1/4, yet 1/4 < 1/2. One counterexample is enough.

If the universe is finite, say only the numbers 1, 2, and 3, then ∀x P(x) is the same as P(1) ∧ P(2) ∧ P(3). The universal quantifier is a long conjunction.

### The existential quantifier

"There is an integer x such that x² = 9 and x < 0" is written ∃x ∈ ℤ, (x² = 9 ∧ x < 0).

The symbol ∃ is called the **existential quantifier** and is read "there is", "there exists", or "for some". The last form often appears at the end of a sentence: "n = 2k for some integer k" means ∃k ∈ ℤ, n = 2k.

> **Definition (existential quantifier).** The statement ∃x P(x) is T if at least one x in the universe makes P(x) true. It is F if P(x) is false for every x in the universe.

The statement above is T, because x = -3 satisfies both conditions. For the universe 1, 2, 3, the statement ∃x P(x) is the same as P(1) ∨ P(2) ∨ P(3), so the existential quantifier is a long disjunction.

In mathematics, "there is" means "there is at least one". For "there is exactly one" we use the **unique existential quantifier** ∃!. The statement ∃!x P(x) means that there is an x that makes P(x) true, and every y that makes P(y) true is equal to x. In symbols:

```math
\exists! x\, P(x) \quad \text{means} \quad \exists x\, \big(P(x) \land \forall y\, (P(y) \Rightarrow y = x)\big)
```

For example, ∃!x ∈ ℝ, 2x + 1 = 7 is T, because only x = 3 works. On the other hand, ∃!x ∈ ℤ, x² = 4 is F, because there are two solutions, 2 and -2.

### Proving and disproving

| Statement | To prove it | To disprove it |
|---|---|---|
| ∀x P(x) | show P(x) for an arbitrary x | give one counterexample |
| ∃x P(x) | give one x that makes P(x) true | show ¬P(x) for an arbitrary x |

The word **arbitrary** is important here. We do not choose a particular x, and the argument may use only the fact that x is a member of the universe. That is why the argument works for every x.

Many examples never prove a ∀ statement. The numbers 2^(2ⁿ) + 1 for n = 0, 1, 2, 3, 4 are 3, 5, 17, 257, and 65,537, all of them prime.

Pierre de Fermat conjectured that this pattern continues forever. Almost a hundred years later, Leonhard Euler found that for n = 5 the number is 4,294,967,297 = 641 × 6,700,417, so it is not prime.

**Proof templates.** You can copy the following templates.

- Proof of ∀x ∈ D, P(x): "Let x ∈ D be arbitrary. (An argument that uses only x ∈ D.) So P(x) is true. Because x was arbitrary, P(x) is true for every x ∈ D. ■"
- Proof of ∃x ∈ D, P(x): "Choose x = (a specific value). This value is a member of D, and (a calculation) shows that P(x) is true. ■"
- Proof of ∀x ∃y, Q(x, y): "Let x be arbitrary. Choose y = (a formula that may use x). Then (a calculation), so Q(x, y) is true. ■"
- Proof of ∃!x, P(x): "Existence: choose x = ... and check P(x). Uniqueness: suppose u and v both satisfy P; show that u = v. ■"

### Negating quantifiers

"All trains today are on time" is false exactly when there is a train today that is not on time. "There is a train that broke down" is false exactly when every train did not break down. These two observations are the laws for negating quantifiers.

```math
\begin{aligned}
\neg \forall x\, P(x) &\equiv \exists x\, \neg P(x) \\
\neg \exists x\, P(x) &\equiv \forall x\, \neg P(x)
\end{aligned}
```

For a finite universe, these laws are De Morgan's laws from Chapter 1: ¬(P(1) ∧ P(2) ∧ P(3)) ≡ ¬P(1) ∨ ¬P(2) ∨ ¬P(3).

The practical rule is that when ¬ passes a quantifier, ∀ turns into ∃ and the other way around. After that, use the laws of Chapter 1 on the part inside.

For example, the negation of ∀x ∈ ℝ, (x > 2 ⇒ x² > 4) is ∃x ∈ ℝ, ¬(x > 2 ⇒ x² > 4). By the law of negated implication, this becomes ∃x ∈ ℝ, (x > 2 ∧ x² ≤ 4).

**Bounded quantifiers.** The notation ∀x > 0, P(x) is short for ∀x (x > 0 ⇒ P(x)). The notation ∃x > 0, P(x) is short for ∃x (x > 0 ∧ P(x)).

By negating the quantifier and then the implication, ¬(∀x > 0, P(x)) ≡ ∃x (x > 0 ∧ ¬P(x)), which is ∃x > 0, ¬P(x). So the bound x > 0 stays, and only the quantifier and P change.

Bounded quantifiers also explain the vacuous truth from Chapter 1. The statement "every real number x with x² < 0 satisfies x = 7" is T. There is no real number with x² < 0, so every implication x² < 0 ⇒ x = 7 has a false hypothesis.

### Translating everyday sentences

Take all animals as the universe. Let C(x) be "x is a cat", M(x) be "x is a mammal", B(x) be "x is black", and E(x) be "x lays eggs".

| Sentence | Symbols |
|---|---|
| Every cat is a mammal. | ∀x (C(x) ⇒ M(x)) |
| There is a cat that is black. | ∃x (C(x) ∧ B(x)) |
| Not all mammals are cats. | ¬∀x (M(x) ⇒ C(x)), or ∃x (M(x) ∧ ¬C(x)) |
| No cat lays eggs. | ¬∃x (C(x) ∧ E(x)), or ∀x (C(x) ⇒ ¬E(x)) |

The general pattern: ∀ goes with ⇒, and ∃ goes with ∧. Writing ∀x (C(x) ∧ M(x)) means "every animal is a cat and a mammal", clearly not what we want.

Writing ∃x (C(x) ⇒ B(x)) is already true if there is a single dog, because the hypothesis C(dog) is false.

Quantifiers are also often hidden. "The square of a real number is not negative" means ∀x ∈ ℝ, x² ≥ 0. "If n is even, then n² is even" usually means "for every integer n, ...".

### Nested quantifiers

Take all people as the universe, and let M(y, x) now be "y is the birth mother of x".

The sentence "everyone has a birth mother" is written ∀x ∃y M(y, x), and it is T. The sentence "there is someone who is the birth mother of everyone" is written ∃y ∀x M(y, x), and it is clearly F. Only the order of the quantifiers differs, yet the meanings are far apart.

Here is a mathematical example, with universe ℤ:

- ∀x ∃y, x + y = 0 is T. For every x, choose y = -x.
- ∃y ∀x, x + y = 0 is F. No single y works for all x.

![Figure 2.1](images/ch02-quantifier-order.png)

*Figure 2.1. A grid of x and y from -3 to 3; green dots satisfy the predicate. Left: x + y = 0, every column has a green dot but no row is all green. Right: xy = 0, the row y = 0 is all green.*

Figure 2.1 shows this on a small part of ℤ. The statement ∀x ∃y is true if every column x contains at least one green dot.

The statement ∃y ∀x is true if there is one row y that is entirely green, like the row y = 0 for the predicate xy = 0.

Another way to understand this is as a game. Read the quantifiers from left to right: at ∀, your opponent picks the value, and at ∃, you pick it.

In ∀x ∃y, your opponent picks x first, and then you answer with a y that may depend on x. In ∃y ∀x, you must fix y before you know which x your opponent will pick.

A few more rules:

- Two quantifiers of the same kind may be swapped: ∀x ∀y ≡ ∀y ∀x, and ∃x ∃y ≡ ∃y ∃x.
- If ∃y ∀x Q(x, y) is true, then ∀x ∃y Q(x, y) is also true, because the same y can be used for every x. The other direction does not hold.
- Negation is done one quantifier at a time: ¬∀x ∃y Q(x, y) ≡ ∃x ¬∃y Q(x, y) ≡ ∃x ∀y ¬Q(x, y).

For example, the negation of ∀x ∈ ℝ ∃y ∈ ℝ, y > x is ∃x ∈ ℝ ∀y ∈ ℝ, y ≤ x. In words, "there is a largest real number".

The sentence "for every ε > 0 there exists ..." in ML papers also has the form ∀ then ∃. Your opponent picks ε first, and your answer may depend on ε.

### The most common form of a theorem

Most theorems have the form ∀x ∈ D, (P(x) ⇒ Q(x)). An example is "for every integer n, if n is even then n² is even".

The proof template is: "Let n be an arbitrary integer and assume n is even. ... So n² is even." The formal definition of an even number is in Chapter 4, and the full proof is in Chapter 5.

The negation of this form is ∃x ∈ D, (P(x) ∧ ¬Q(x)). So a counterexample must satisfy the hypothesis and break the conclusion. For the theorem above, n = 3 is not a counterexample, because 3 is not even and so the implication is vacuously true.

### Quantifiers in Python

For a finite universe, `all()` plays the role of ∀ and `any()` plays the role of ∃. Nested quantifiers become nested `all()` and `any()`.

```python
values = range(-1000, 1001)
print(all(x * x >= x for x in values))
print(any(x * x == 2 for x in values))
print(all(any(x + y == 0 for y in values) for x in values))
print(any(all(x + y == 0 for x in values) for y in values))
print(all([]), any([]))
```

The output is, in order, `True`, `False`, `True`, `False`, and then `True False`. The last line is vacuous truth: "all members of an empty list satisfy the condition" is true, while "there is a member of an empty list that satisfies the condition" is false.

Remember the limits. This program checks only the numbers -1000 to 1000, not all of ℤ. A result of `True` from `all()` is a hint, not a proof. But a single counterexample found by a program is enough to disprove a ∀ statement.

## Worked examples

### Example 1: The universe decides the value

Find the truth value of (a) ∀x ∈ ℝ, x² ≥ x, (b) ∃x ∈ ℝ, x² < x, (c) ∃x ∈ ℤ, 2x = 5, and (d) ∀x ∈ ℝ, (x > 2 ⇒ x² > 4).

(a) F. A counterexample is x = 1/2, because (1/2)² = 1/4 < 1/2. In the universe ℤ, this statement is actually true; its proof uses proof by cases from Chapter 5.

(b) T, with the same example, x = 1/2. Notice that (b) is the negation of (a), so their values must be opposite.

(c) F. If 2x = 5, then x = 5/2, which is not an integer. So for every integer x, 2x ≠ 5.

(d) T. Let x ∈ ℝ be arbitrary with x > 2, so x is positive. We may multiply both sides of x > 2 by x without reversing the sign, so x² > 2x. Because x > 2, we also have 2x > 4, so x² > 4.

The converse, ∀x ∈ ℝ, (x² > 4 ⇒ x > 2), is F, with counterexample x = -3.

**Self-explanation.**

(1) In (d), why do we need to know that x is positive before multiplying?  
(2) Why does x = -3 disprove the converse in (d), but not (d) itself?

<details>
<summary>Answer: the self-explanation question</summary>

(1) Multiplying both sides of an inequality by a negative number reverses its sign (Stage 0), so we need to know that x > 0 for the sign to stay the same.

(2) For x = -3, the hypothesis x² > 4 of the converse is true and the conclusion x > 2 is false. For (d) itself, the hypothesis x > 2 is already false, so the implication is vacuously true.

</details>

### Example 2: Translating and negating

The universe is all students in a class. Let E(x) be "x passed the exam", A(x) be "x submitted all assignments", and H(y, x) be "y has helped x". Translate and negate the following two sentences.

First sentence: "Every student who passed the exam submitted all assignments." It has the form "every ... is ...", so we use ∀ with ⇒: ∀x (E(x) ⇒ A(x)). Its negation is ∃x ¬(E(x) ⇒ A(x)) ≡ ∃x (E(x) ∧ ¬A(x)).

In words: "There is a student who passed the exam but did not submit all assignments."

Second sentence: "Every student has been helped by another classmate." In symbols, ∀x ∃y (y ≠ x ∧ H(y, x)). The condition y ≠ x makes sure that the helper is someone else. We work out the negation one step at a time.

```math
\begin{aligned}
\neg \forall x\, \exists y\, (y \neq x \land H(y,x)) &\equiv \exists x\, \forall y\, \neg (y \neq x \land H(y,x)) \\
&\equiv \exists x\, \forall y\, (y = x \lor \neg H(y,x)) \\
&\equiv \exists x\, \forall y\, (y \neq x \Rightarrow \neg H(y,x))
\end{aligned}
```

The first line negates a quantifier twice, the second line uses De Morgan, and the third line uses the implication law. In words: "There is a student who has never been helped by any classmate."

### Example 3: The order of quantifiers

Prove that ∀x ∈ ℤ ∃y ∈ ℤ, x + y = 0 is true, while ∃y ∈ ℤ ∀x ∈ ℤ, x + y = 0 is false.

**Proof.** First, let x be an arbitrary integer. Choose y = -x, which is also an integer. Then x + y = x + (-x) = 0. Because x was arbitrary, for every integer x there is an integer y with x + y = 0.

Second, we prove the negation of the second statement, which is ∀y ∈ ℤ ∃x ∈ ℤ, x + y ≠ 0.

Let y be an arbitrary integer, and choose x = 1 - y, which is also an integer. Then x + y = (1 - y) + y = 1 ≠ 0.

Because its negation is true, the statement ∃y ∀x, x + y = 0 is false. ■

**Self-explanation.**

(1) Why may y depend on x in the first part, but not in the second statement?  
(2) Why do we need to check that -x and 1 - y are integers?  
(3) Why is proving the negation enough to show that the second statement is false?

<details>
<summary>Answer: the self-explanation question</summary>

(1) In ∀x ∃y, x is chosen first, so y may be adjusted to x. In ∃y ∀x, one y must be fixed first and must work for all x.

(2) The quantifiers talk about the universe ℤ, so the values we choose must be members of ℤ.

(3) A statement is false exactly when its negation is true.

</details>

### Example 4: Uniqueness

Prove that for every real number a, there is exactly one real number x with 2x + 1 = a. Then show that ∀a ∈ ℤ ∃x ∈ ℤ, 2x + 1 = a is false.

In symbols, the first statement is ∀a ∈ ℝ ∃!x ∈ ℝ, 2x + 1 = a. We use the ∃! template inside the ∀ template.

**Proof.** Let a ∈ ℝ be arbitrary. For existence, choose x = (a - 1)/2, which is a real number. Then 2x + 1 = (a - 1) + 1 = a.

For uniqueness, suppose u and v are real numbers with 2u + 1 = a and 2v + 1 = a. Then 2u + 1 = 2v + 1.

Subtract 1 from both sides, then divide by 2, which gives u = v. Because a was arbitrary, the statement holds for every a ∈ ℝ. ■

For the universe ℤ, choose a = 2 as a counterexample.

If 2x + 1 = 2, then x = 1/2, which is not an integer. So there is no integer x with 2x + 1 = 2, and the statement ∀a ∈ ℤ ∃x ∈ ℤ, 2x + 1 = a is false.

**Self-explanation.**

(1) Why does the uniqueness proof start with two solutions u and v, and not with the formula x = (a - 1)/2?

(2) Which step in the existence proof fails if the universe is ℤ?

(3) Why is the single value a = 2 enough to disprove the statement in the universe ℤ?

<details>
<summary>Answer: the self-explanation question</summary>

(1) The formula shows only that one solution exists. Uniqueness means there is no other solution, so we must start from any two solutions and show that they are equal.

(2) The step that chooses x = (a - 1)/2, because for a = 2 it gives 1/2, which is not an integer.

(3) A ∀a statement is false if there is one a that has no matching x.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

The statement "there is a largest integer" is written ∃M ∈ ℤ ∀n ∈ ℤ, n ≤ M. Show that this statement is false.

Its negation is ∀M ∈ ℤ ∃n ∈ ℤ, \_\_\_.

**Proof.** We prove the negation. Let M be an \_\_\_ integer. Choose n = \_\_\_, which is also an integer. Then n - M = \_\_\_, which is positive, so n > M. Because M was arbitrary, the negation is true, so the statement "there is a largest integer" has the value \_\_\_. ■

<details>
<summary>Answer: the blanks in Example A</summary>

In order: n > M; arbitrary; M + 1; 1; F (false).

</details>

### Example B

Prove that ∀x ∈ ℝ, x² - 6x + 10 > 0, then disprove ∀x ∈ ℝ, x² - 6x + 9 > 0.

**Proof.** Let x ∈ ℝ be \_\_\_. By completing the square, x² - 6x + 10 = (x - \_\_\_)² + \_\_\_.

The square of a real number is always \_\_\_ 0, so (x - 3)² + 1 ≥ \_\_\_ > 0. Because x was arbitrary, the inequality holds for every real number. ■

The second statement is false, with counterexample x = \_\_\_, because there x² - 6x + 9 equals \_\_\_, which is not greater than 0.

<details>
<summary>Answer: the blanks in Example B</summary>

In order: arbitrary; 3; 1; ≥ (greater than or equal to); 1; 3; 0.

</details>

## Common mistakes

**Negating ∀ into another ∀.**

❌ **Wrong:** the negation of "all students passed" is "all students did not pass". Both can be false at once, for example if half the class passed.

✅ **Right:** "there is a student who did not pass", following ¬∀x P(x) ≡ ∃x ¬P(x).

**Treating many examples as a proof of ∀.**

❌ **Wrong:** "2^(2ⁿ) + 1 is prime for n = 0 to 4, so it is prime for every n." Examples, no matter how many, are only a hint, and n = 5 disproves the claim.

✅ **Right:** a ∀ statement is proved with an argument for an arbitrary n.

**Swapping the order of quantifiers.**

❌ **Wrong:** "For every x, y = -x satisfies x + y = 0. So there is a y that works for all x." The value y = -x changes when x changes, so it is not one fixed y.

✅ **Right:** ∀x ∃y does not imply ∃y ∀x.

**Pairing a quantifier with the wrong operator.**

❌ **Wrong:** "there is a black cat" written as ∃x (C(x) ⇒ B(x)), or "every cat is a mammal" written as ∀x (C(x) ∧ M(x)). The first form is already true if there is a single dog, and the second form says that all animals are cats.

✅ **Right:** ∃x (C(x) ∧ B(x)) and ∀x (C(x) ⇒ M(x)).

**Changing the bound when negating.**

❌ **Wrong:** the negation of ∀x > 0, x² > x written as ∃x ≤ 0, x² ≤ x. The bound x > 0 is a hypothesis, and negating an implication keeps the hypothesis.

✅ **Right:** ∃x > 0, x² ≤ x, which is indeed true with x = 1/2.

**A counterexample that does not satisfy the hypothesis.**

❌ **Wrong:** "x = -3 disproves ∀x ∈ ℝ, (x > 2 ⇒ x² > 4), because -3 > 2 is false." For x = -3 the hypothesis is false, so the implication is vacuously true.

✅ **Right:** a counterexample must make x > 2 true and x² > 4 false. Example 1 shows that no such x exists.

## Recall check

Answer without looking, then check against the earlier parts of this chapter.

- What are a predicate and a universe of discourse? How does a predicate become a statement?
- How do you prove and disprove ∀x P(x)? What about ∃x P(x)?
- Write the negations of ∀x P(x), ∃x P(x), and ∀x > 0, P(x).
- Why does "every A is a B" use ⇒, while "there is an A that is a B" uses ∧?
- Give an example showing that ∀x ∃y and ∃y ∀x have different meanings.
- Write the proof template for a statement ∃!x P(x).

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** With universe ℤ, find the truth value of (a) ∀x, x² ≥ 0, (b) ∃x, x² = 5, (c) ∃x, x + 3 = 1, (d) ∀x, 2x > x.

<details>
<summary>Answer 1</summary>

(a) T,

(b) F,

(c) T,

(d) F. (a) The square of an integer is never negative. (b) If |x| ≤ 2 then x² ≤ 4, and if |x| ≥ 3 then x² ≥ 9, so x² is never 5. (c) x = -2. (d) A counterexample is x = 0, because 0 > 0 is false.

</details>

**2.** With universe ℝ, write each sentence in symbols and then find its truth value.

(a) "There is a real number whose square is equal to itself."  
(b) "Every positive real number is greater than half of itself."  
(c) "There is no real number whose square is negative."

<details>
<summary>Answer 2</summary>

(a) ∃x ∈ ℝ, x² = x, which is T with x = 1 (also x = 0).

(b) ∀x > 0, x > x/2, or ∀x ∈ ℝ, (x > 0 ⇒ x > x/2), which is T because x - x/2 = x/2 > 0.

(c) ¬∃x ∈ ℝ, x² < 0, or ∀x ∈ ℝ, x² ≥ 0, which is T.

</details>

**3.** Write the negation so that no ¬ sign stands in front of a quantifier.

(a) ∀x ∈ ℝ, x² > 0.  
(b) ∃x ∈ ℤ, (x² = 2x ∧ x > 5).  
(c) "All cats like fish." For (a) and (b), decide which one is true: the original statement or its negation.

<details>
<summary>Answer 3</summary>

(a) ∃x ∈ ℝ, x² ≤ 0. The negation is the true one, with x = 0.

(b) ∀x ∈ ℤ, (x² ≠ 2x ∨ x ≤ 5). The negation is the true one: x² = 2x only for x = 0 and x = 2, and neither is greater than 5.

(c) "There is a cat that does not like fish."

</details>

**4.** The universe is only the numbers 1, 2, 3, and 4. Let P(x) be "x² > 5" and Q(x) be "x < 3". Find the value of (a) ∀x P(x), (b) ∃x P(x), (c) ∀x (P(x) ∨ Q(x)), (d) ∃x (P(x) ∧ Q(x)). Also write (a) as a conjunction.

<details>
<summary>Answer 4</summary>

(a) F,

(b) T,

(c) T,

(d) F. The squares are 1, 4, 9, 16, so P is true only for 3 and 4, while Q is true only for 1 and 2. (a) is P(1) ∧ P(2) ∧ P(3) ∧ P(4), which is false because P(1) is false. (c) is true because every x satisfies one of the two. (d) is false because no x satisfies both.

</details>

### Medium

**5.** (a) Prove ∀x ∈ ℝ ∃y ∈ ℝ, y > x.  
(b) Prove that ∃y ∈ ℝ ∀x ∈ ℝ, y > x is false.

<details>
<summary>Answer 5</summary>

Parts (a) and (b) are proved as follows.

**Proof.** (a) Let x ∈ ℝ be arbitrary. Choose y = x + 1, which is also a real number. Then y - x = 1 > 0, so y > x. Because x was arbitrary, statement (a) is true.

(b) We prove the negation, ∀y ∈ ℝ ∃x ∈ ℝ, y ≤ x. Let y ∈ ℝ be arbitrary and choose x = y. Then y ≤ x is true. So the negation is true, and statement (b) is false. ■

</details>

**6.** Prove or disprove.

(a) ∀x ∈ ℝ, x² + 4 ≥ 4x.  
(b) ∀x ∈ ℝ, x² + 4 > 4x.

<details>
<summary>Answer 6</summary>

(a) True.  
(b) False, with counterexample x = 2.

**Proof.** (a) Let x ∈ ℝ be arbitrary. We have x² + 4 - 4x = (x - 2)², and the square of a real number is always ≥ 0. So x² + 4 - 4x ≥ 0, that is, x² + 4 ≥ 4x. Because x was arbitrary, statement (a) is true. ■

For (b), x = 2 gives x² + 4 = 8 and 4x = 8, and 8 > 8 is false.

</details>

**7.** The universe is all people, and L(x, y) means "x likes y". Translate into symbols:

(a) "Everyone likes someone."  
(b) "There is a person whom everyone likes."  
(c) "There is no person who likes everyone", also in a form without ¬ in front of a quantifier.  
(d) If (b) is true, must (a) be true? If (a) is true, must (b) be true?

<details>
<summary>Answer 7</summary>

(a) ∀x ∃y L(x, y).

(b) ∃y ∀x L(x, y).

(c) ¬∃x ∀y L(x, y), or ∀x ∃y ¬L(x, y).

(d) If (b) is true, (a) must be true: the person y whom everyone likes is the "someone" that each x likes.

If (a) is true, (b) need not be true: for example, suppose there are at least two people and each person likes only themselves. In (a), "someone" may be the person themselves, because the sentence does not forbid it.

</details>

**8.** (a) Write the negation of "for every integer n, if n² is odd then n is odd" in symbols and in words.  
(b) Find the value of ∀x ∈ ℝ ∃y ∈ ℝ, xy = 1, then prove your answer.

<details>
<summary>Answer 8</summary>

(a) ∃n ∈ ℤ, (n² is odd ∧ n is not odd). In words: "There is an integer n whose square is odd but n itself is even."

(b) False.

**Proof.** For (b), we prove the negation, which is ∃x ∈ ℝ ∀y ∈ ℝ, xy ≠ 1. Choose x = 0. For every y ∈ ℝ, xy = 0 · y = 0 ≠ 1. So the negation is true, and statement (b) is false. ■

</details>

### Challenging

**9.** Prove that for all real numbers a and b with a ≠ 0, there is exactly one real number x with ax + b = 0. What happens if a = 0?

<details>
<summary>Answer 9</summary>

The solution is unique, namely x = -b/a.

**Proof.** Let a, b ∈ ℝ be arbitrary with a ≠ 0. For existence, choose x = -b/a, which exists because a ≠ 0. Then ax + b = a(-b/a) + b = -b + b = 0.

For uniqueness, suppose u and v are real numbers with au + b = 0 and av + b = 0.

Subtract the two equations to get a(u - v) = 0. Because a ≠ 0, we may divide by a, so u - v = 0 and u = v. ■

If a = 0, the equation becomes b = 0. For b ≠ 0 there is no solution, and for b = 0 every real number is a solution. In both cases, "exactly one" fails.

</details>

**10.** Find the mistake in the following "proof". Claim: there is an integer y that is greater than every integer, that is, ∃y ∈ ℤ ∀x ∈ ℤ, x < y.

"Proof: Let x be an arbitrary integer. Choose y = x + 1, which is also an integer. Then x < x + 1 = y. Because x was arbitrary, there is a y that is greater than every x. ■" Is the claim true?

<details>
<summary>Answer 10</summary>

The claim is false, and the "proof" actually proves a different statement. The value y = x + 1 depends on x, so the "proof" shows only ∀x ∃y, x < y.

The claim ∃y ∀x asks for one y that is fixed before x is chosen. That claim is false: for any integer y, choose x = y, and then x < y is false.

</details>

**11.** (a) Write a Python expression with `all()` that checks "for every integer n from 1 to 1000, n² + n is even", then find its result.

(b) Does that result prove that n² + n is even for every positive integer n?

(c) Someone conjectures: "for every positive integer n, n² + n + 1 is prime." Use Python to find the smallest counterexample, then check it by hand.

<details>
<summary>Answer 11</summary>

(a) The expression is `all((n * n + n) % 2 == 0 for n in range(1, 1001))`, and its result is `True`.

(b) No. The program checks only 1000 values; the proof for all n is in Chapter 5.

(c) The smallest counterexample is n = 4, because 4² + 4 + 1 = 21 = 3 × 7. For n = 1, 2, 3 the results are 3, 7, 13, all prime. A program you can use:

```python
def is_prime(m):
    return m >= 2 and all(m % d != 0 for d in range(2, int(m ** 0.5) + 1))

values = range(1, 1001)
print(all((n * n + n) % 2 == 0 for n in values))
print(next(n for n in values if not is_prime(n * n + n + 1)))
```

The output is `True` and then `4`.

</details>

**12.** Prove that ∀a ∈ ℝ ∀b ∈ ℝ, (a < b ⇒ ∃c ∈ ℝ, a < c < b). Then show that the same statement with universe ℤ everywhere is false.

<details>
<summary>Answer 12</summary>

In ℝ it is true, with c = (a + b)/2. In ℤ it is false, with counterexample a = 1, b = 2.

**Proof.** Let a, b ∈ ℝ be arbitrary and assume a < b. Choose c = (a + b)/2, which is a real number.

Add a to both sides of a < b to get 2a < a + b, then divide by 2 to get a < c.

Add b to both sides of a < b to get a + b < 2b, then divide by 2 to get c < b. So a < c < b. ■

For the universe ℤ, choose a = 1 and b = 2. The hypothesis 1 < 2 is true, but there is no integer c with 1 < c < 2, so the conclusion is false.

</details>

### Mixed review

**13.** (Stage 0) Find the GCD and LCM of 84 and 120 by prime factorization.

<details>
<summary>Answer 13</summary>

The GCD is 12 and the LCM is 840. The factorizations are 84 = 2² × 3 × 7 and 120 = 2³ × 3 × 5.

The GCD takes the common factors with the smallest exponents: 2² × 3 = 12. The LCM takes all the factors with the largest exponents: 2³ × 3 × 5 × 7 = 840.

</details>

**14.** (Stage 0) Solve the inequality |2x - 1| < 5.

<details>
<summary>Answer 14</summary>

-2 < x < 3. The inequality |2x - 1| < 5 means -5 < 2x - 1 < 5. Add 1 to all parts: -4 < 2x < 6. Divide by 2: -2 < x < 3.

</details>

## Further reading

- [Book of Proof, 3rd edition, Hammack](https://www.people.vcu.edu/~rhammack/BookOfProof/indexRED.html): Chapter 2 (Logic), the sections on quantifiers and negating quantifiers.
- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Sections 1.2 (Predicates) and 3.6 (Predicate Formulas).
- [MIT 6.1200J, readings for each lecture](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/): lecture 1.
- Extra practice: do the exercises of the matching chapter in Book of Proof. Answers to some of them are at the back of the book.

---

[← Chapter 1](01-propositional-logic.md) · [All chapters](README.md) · [Chapter 3 →](03-sets.md)
