# Chapter 7. Mathematical induction

[← Chapter 6](06-proof-by-contradiction.md) · [All chapters](README.md) · [Chapter 8 →](08-divisibility-gcd-and-the-euclidean-algorithm.md)

> [!NOTE]
> Many theorems have the form "for every natural number n, ...". After this chapter, you will be able to prove statements like that with mathematical induction, strong induction, and the well-ordering principle. You will also be able to read recursive definitions and find the flaw in a faulty induction proof.
>
> **Prerequisites:** Chapters 1 to 6 (implication, the quantifier ∀, direct proof, the definitions of even, odd, a | b, and prime from Chapter 4, proof by contradiction from Chapter 6), plus sequences and series from Stage 0.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [A row of dominoes](#a-row-of-dominoes)
  - [The principle of mathematical induction](#the-principle-of-mathematical-induction)
  - [The outline of an induction proof](#the-outline-of-an-induction-proof)
  - [A base case that is not 1](#a-base-case-that-is-not-1)
  - [Strong induction](#strong-induction)
  - [The well-ordering principle](#the-well-ordering-principle)
  - [Recursive definitions](#recursive-definitions)
  - [Recursion and loop invariants](#recursion-and-loop-invariants)
- [Worked examples](#worked-examples)
  - [Example 1: The sum of the first n natural numbers](#example-1-the-sum-of-the-first-n-natural-numbers)
  - [Example 2: Divisibility by 3](#example-2-divisibility-by-3)
  - [Example 3: An inequality with base case 5](#example-3-an-inequality-with-base-case-5)
  - [Example 4: Fibonacci with strong induction](#example-4-fibonacci-with-strong-induction)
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

How can you be sure that a formula is true for infinitely many n?

Trying a thousand values is not enough: in Chapter 5, n² - n + 41 was prime for n = 0 to 40, then failed at n = 41. Induction handles infinitely many cases with two finite steps.

In programming, induction is the logic behind **recursion** and loops. In machine learning, the analysis of iterative algorithms such as gradient descent often proves an error bound after t steps by induction on t. That is advanced material; here we build the tool.

## Core concepts

### A row of dominoes

Look at the following sums of odd numbers.

| n | 1 + 3 + ... + (2n - 1) | n² |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 1 + 3 = 4 | 4 |
| 3 | 1 + 3 + 5 = 9 | 9 |
| 4 | 1 + 3 + 5 + 7 = 16 | 16 |
| 5 | 1 + 3 + 5 + 7 + 9 = 25 | 25 |

Five rows are not a proof. But each row grows out of the row before it: if the sum up to the k-th term equals k², then adding the next term, 2k + 1, gives k² + 2k + 1 = (k + 1)².

Picture an endless row of dominoes (Figure 7.1). For all of them to fall, two things are enough: the first domino is knocked over, and every domino that falls knocks over the one after it.

![Figure 7.1](images/ch07-dominoes.png)

*Figure 7.1. The first domino is knocked over (base case), and every domino that falls knocks over the next one (inductive step).*

### The principle of mathematical induction

Let P(n) be an open sentence (Chapter 2) about a natural number n. The **principle of mathematical induction** says: if P(1) is true, and for every k ∈ ℕ the implication P(k) ⇒ P(k + 1) is true, then P(n) is true for every n ∈ ℕ.

The first part is called the **base case**, the first domino. The second part is called the **inductive step**, the property "domino k knocks over domino k + 1". Inside the inductive step, the assumption "P(k) is true" is called the **inductive hypothesis**.

The inductive step proves an implication for an arbitrary k; we do not assume that P(k) is true for all k. From P(1) and P(1) ⇒ P(2), modus ponens (Chapter 1) gives P(2), then P(3), and so on.

### The outline of an induction proof

Almost every induction proof can be written with this template.

*Template.* We use induction on n. Base case: for n = 1, [check directly]. So P(1) is true. Inductive step: let k ∈ ℕ and assume that P(k) is true, that is, [write P(k)].

We will show P(k + 1), that is, [write P(k + 1)]. [Work on one side until a part equal to P(k) appears, use the inductive hypothesis, then simplify.] So P(k + 1) is true. By the principle of induction, P(n) is true for every n ∈ ℕ.

On scratch paper, write P(k + 1) first so that your goal is clear, then look for where P(k) is "hiding" inside it. Let us use the template for the table above.

> **Proposition.** For every n ∈ ℕ, 1 + 3 + 5 + ... + (2n - 1) = n².

**Proof.** We use induction on n. Base case: for n = 1, both sides equal 1.

Inductive step: let k ∈ ℕ and assume 1 + 3 + ... + (2k - 1) = k². Term number k + 1 is 2(k + 1) - 1 = 2k + 1.

By the inductive hypothesis, 1 + 3 + ... + (2k - 1) + (2k + 1) = k² + 2k + 1 = (k + 1)², which is the statement for n = k + 1.

By the principle of induction, the equality holds for every n ∈ ℕ. ■

![Figure 7.2](images/ch07-dot-triangles.png)

*Figure 7.2. Left: two triangles of dots form a 4 × 5 rectangle, so 1 + 2 + 3 + 4 = 10. Right: each odd number adds one L-shaped layer to the square, so 1 + 3 + 5 + 7 = 4².*

### A base case that is not 1

Not every statement is true starting from n = 1. Compare 2ⁿ and n².

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| 2ⁿ | 2 | 4 | 8 | 16 | 32 | 64 | 128 |
| n² | 1 | 4 | 9 | 16 | 25 | 36 | 49 |
| 2ⁿ > n² | T | F | F | F | T | T | T |

The statement 2ⁿ > n² fails at n = 2, 3, 4, then seems to stay true from n = 5 on.

Induction may start from any integer m: if P(m) is true and P(k) ⇒ P(k + 1) for every integer k ≥ m, then P(n) is true for every integer n ≥ m. The proof for 2ⁿ > n² is in Example 3.

### Strong induction

Suppose you have plenty of Rp4 and Rp5 stamps (Rp is the Indonesian rupiah).

Postage of 12 to 15 rupiah can be made: 12 = 4 + 4 + 4, 13 = 4 + 4 + 5, 14 = 4 + 5 + 5, 15 = 5 + 5 + 5.

For 16, take the way to make 12 and add one Rp4 stamp. So postage k + 1 uses the way to make k - 3, not the way to make k.

**Principle of strong induction.** Let m be an integer and let P(n) be an open sentence for integers n ≥ m.

If P(m) is true, and for every k ≥ m it holds that "if P(m), P(m + 1), ..., P(k) are all true, then P(k + 1) is true", then P(n) is true for every n ≥ m.

The only difference is in the hypothesis: we may use all the earlier cases. Logically, strong induction is not stronger, because it can be derived from ordinary induction applied to Q(n): "P(m), ..., P(n) are all true".

If a step uses P(k - 3), the step is valid only when k - 3 ≥ m. Cases that the step cannot reach are checked directly as extra base cases. The proof for the stamp problem is in Example B.

Now we prove the fact that was promised in Chapter 6. Recall from Chapter 4: n is composite if n = ab for some integers a > 1 and b > 1.

By the definition of prime, an integer n > 1 that is not prime has a positive divisor other than 1 and n.

"A product of primes" means p₁ × p₂ × ... × pᵣ with r ≥ 2 primes that may repeat, for example 12 = 2 × 2 × 3.

> **Theorem.** Every integer n ≥ 2 is a prime or a product of primes.

**Proof.** We use strong induction on n. Base case: 2 is prime. Inductive step: let k ≥ 2 and assume that every integer j with 2 ≤ j ≤ k is a prime or a product of primes. If k + 1 is prime, we are done.

If k + 1 is not prime, then since k + 1 > 1, the definition of prime says that k + 1 has a positive divisor a with a ≠ 1 and a ≠ k + 1. So k + 1 = ab for some integer b.

Since a and k + 1 are positive, b is positive, so b ≥ 1 and a ≤ ab = k + 1. Hence 1 < a < k + 1.

It follows that b = (k + 1)/a satisfies b > 1 (because a < k + 1) and b < k + 1 (because a > 1). So a and b both lie between 2 and k, inclusive (in particular, k + 1 is composite).

By the inductive hypothesis, a and b are each a prime or a product of primes. Joining the two lists of prime factors writes k + 1 = ab as a product of at least two primes. By strong induction, the theorem is true for every n ≥ 2. ■

> **Corollary.** Every integer n > 1 has a prime factor.

**Proof.** If n is prime, then n itself is a prime factor of n.

If not, by the theorem above n = p₁ × p₂ × ... × pᵣ with every pᵢ prime. Then n = p₁ × c, where c = p₂ × ... × pᵣ is an integer, so p₁ | n. ■

With this, Euclid's proof in Chapter 6 that there are infinitely many primes is now complete.

### The well-ordering principle

The set {7, 12, 30} has the least element 7, and {n ∈ ℕ : n² > 50} has the least element 8. In contrast, ℤ has no least element, and by Chapter 6 there is no smallest positive rational number.

**Well-ordering principle.** Every nonempty subset of ℕ has a least element.

The MCS book takes this principle as its starting point, with the "smallest counterexample" proof pattern: suppose there is an n that makes P(n) false, take the smallest one, then derive a contradiction. This pattern explains why induction is valid.

> **Theorem.** The well-ordering principle implies the principle of mathematical induction.

**Proof.** Suppose P(1) is true and P(k) ⇒ P(k + 1) holds for every k ∈ ℕ.

Suppose, for contradiction, that P(n) is false for some n ∈ ℕ. Then the set C = {x ∈ ℕ : P(x) is false} is not empty, so by the well-ordering principle it has a least element m.

Since P(1) is true, m ≠ 1, so m ≥ 2 and m - 1 ∈ ℕ. Since m - 1 < m and m is the least element of C, m - 1 ∉ C, which means that P(m - 1) is true.

With k = m - 1, the implication P(m - 1) ⇒ P(m) shows that P(m) is true. This contradicts m ∈ C. So P(n) is true for every n ∈ ℕ. ■

### Recursive definitions

The **factorial** can be defined like this: 1! = 1, and (n + 1)! = (n + 1) × n! for n ∈ ℕ. So 2! = 2, 3! = 6, 4! = 24. The convention 0! = 1 is also common.

The **Fibonacci sequence** is defined by F₁ = 1, F₂ = 1, and Fₙ = Fₙ₋₁ + Fₙ₋₂ for n ≥ 3, so the sequence is 1, 1, 2, 3, 5, 8, 13, 21, ...

Both are examples of a **recursive definition**: starting values, then a rule that uses earlier values. This has the same shape as a base case and a step, so properties of such objects are proved by induction.

Fibonacci uses the two previous terms, so it fits strong induction with two base cases (Example 4).

### Recursion and loop invariants

```python
def factorial(n):
    if n == 1:                      # base case
        return 1
    return n * factorial(n - 1)     # uses the result for n - 1

total = 0
for i in range(1, 101):
    total = total + i
    assert total == i * (i + 1) // 2    # loop invariant
print(factorial(5), total)              # 120 5050
```

Why is `factorial(n)` correct? For n = 1 the result is 1 = 1!, and if `factorial(k)` returns k!, then `factorial(k + 1)` returns (k + 1) × k! = (k + 1)!. That is an induction proof.

The sentence "after pass number i, total = i(i + 1)/2" is called a **loop invariant**. It is true after the first pass and every pass preserves it, so it stays true forever. The `assert` line only checks; induction is what proves. This idea is developed in Chapter 13.

> [!TIP]
> In short: for "∀n ≥ m, P(n)", use ordinary induction when P(k) is enough to get P(k + 1). Use strong induction when you need cases further back, and provide enough base cases.

## Worked examples

### Example 1: The sum of the first n natural numbers

> **Proposition.** For every n ∈ ℕ,

```math
1 + 2 + 3 + \cdots + n = \frac{n(n+1)}{2}.
```

In Stage 0 this formula was found with Gauss's method (Sₙ = n/2 (a + Uₙ) with a = 1, Uₙ = n). Induction does not discover the formula, but it confirms a formula that you have already guessed.

**Proof.** We use induction on n. Base case: for n = 1, both sides equal 1. Inductive step: let k ∈ ℕ and assume 1 + 2 + ... + k = k(k + 1)/2.

The sum up to k + 1 is the sum up to k plus k + 1, so by the inductive hypothesis that sum equals

```math
\frac{k(k+1)}{2} + (k+1) = \frac{k(k+1) + 2(k+1)}{2} = \frac{(k+1)(k+2)}{2}.
```

The rightmost expression is n(n + 1)/2 for n = k + 1. By the principle of induction, the formula is true for every n ∈ ℕ. ■

**Self-explanation.**

(a) Why is the sum up to k + 1 written as "the sum up to k, plus k + 1"?  
(b) In which sentence is the inductive hypothesis used?  
(c) How do we know that (k + 1)(k + 2)/2 is the form to aim for?

<details>
<summary>Answer: the self-explanation question</summary>

(a) So that the part 1 + ... + k appears whole, because that is the part we know from the inductive hypothesis.

(b) When 1 + ... + k is replaced with k(k + 1)/2.

(c) From P(k + 1): replace n with k + 1 in n(n + 1)/2.

</details>

### Example 2: Divisibility by 3

> **Proposition.** For every n ∈ ℕ, 3 | (n³ - n).

**Proof.** We use induction on n. Base case: for n = 1, 1³ - 1 = 0 = 3 × 0, so 3 | 0.

Inductive step: let k ∈ ℕ and assume 3 | (k³ - k). By the definition of divisibility, k³ - k = 3m for some integer m. Expanding,

```math
(k+1)^3 - (k+1) = k^3 + 3k^2 + 3k + 1 - k - 1 = (k^3 - k) + 3k^2 + 3k.
```

Replace k³ - k with 3m to get (k + 1)³ - (k + 1) = 3m + 3k² + 3k = 3(m + k² + k).

Since m + k² + k is an integer (the integers are closed under + and ×), 3 | ((k + 1)³ - (k + 1)). By the principle of induction, 3 | (n³ - n) for every n ∈ ℕ. ■

**Self-explanation.**

(a) Why do we write k³ - k = 3m instead of working directly with the symbol "3 |"?  
(b) Why do we need to mention that m + k² + k is an integer?

<details>
<summary>Answer: the self-explanation question</summary>

(a) 3 | x is a sentence, not a number. The definition turns it into the equation k³ - k = 3m, which you can work with algebraically.

(b) The definition of 3 | x requires x = 3c for some integer c, so we must say that m + k² + k is an integer.

</details>

### Example 3: An inequality with base case 5

> **Proposition.** For every integer n ≥ 5, 2ⁿ > n².

**Proof.** We use induction on n with base case n = 5. Base case: 2⁵ = 32 > 25 = 5².

Inductive step: let k ≥ 5 be an integer and assume 2ᵏ > k². Then 2ᵏ⁺¹ = 2 × 2ᵏ > 2k² = k² + k².

Since k ≥ 5, we have k² = k × k ≥ 5k = 2k + 3k > 2k + 1. So 2ᵏ⁺¹ > k² + k² > k² + 2k + 1 = (k + 1)².

By the principle of induction starting from 5, 2ⁿ > n² for every integer n ≥ 5. ■

**Self-explanation.**

(a) Where is the condition k ≥ 5 used?

(b) The inequality k² > 2k + 1 is in fact already true for k ≥ 3. Why are we still not allowed to conclude that 2ⁿ > n² for n ≥ 3?

<details>
<summary>Answer: the self-explanation question</summary>

(a) In k² = k × k ≥ 5k, which is k ≥ 5 multiplied by k, and k is positive.

(b) Because P(3) is false: 2³ = 8 is not greater than 9. A valid step without a true base case does not knock over any domino.

</details>

### Example 4: Fibonacci with strong induction

> **Proposition.** For every n ∈ ℕ, Fₙ < 2ⁿ.

**Proof.** We use strong induction on n. Base cases: F₁ = 1 < 2 = 2¹ and F₂ = 1 < 4 = 2².

Inductive step: let k ≥ 2 and assume Fⱼ < 2ʲ for every j with 1 ≤ j ≤ k.

Since k + 1 ≥ 3, the definition gives Fₖ₊₁ = Fₖ + Fₖ₋₁. Since k ≥ 2, both indices k and k - 1 lie between 1 and k.

By the inductive hypothesis, Fₖ < 2ᵏ and Fₖ₋₁ < 2ᵏ⁻¹. So Fₖ₊₁ < 2ᵏ + 2ᵏ⁻¹ < 2ᵏ + 2ᵏ = 2ᵏ⁺¹. By strong induction, Fₙ < 2ⁿ for every n ∈ ℕ. ■

**Self-explanation.**

(a) Why do we need two base cases, F₁ and F₂?  
(b) Why does the inductive step start from k ≥ 2, not k ≥ 1?  
(c) Why is ordinary induction, which assumes only P(k), not enough here?

<details>
<summary>Answer: the self-explanation question</summary>

(a) The formula Fₙ = Fₙ₋₁ + Fₙ₋₂ holds only for n ≥ 3. A step with k = 1 would need F₀, which is not defined, so F₂ must be checked directly.

(b) So that k - 1 ≥ 1, which means that Fₖ₋₁ exists and is covered by the hypothesis.

(c) Ordinary induction gives only Fₖ < 2ᵏ, but we also need Fₖ₋₁ < 2ᵏ⁻¹.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

> **Proposition.** For every n ∈ ℕ, 1 × 2 + 2 × 3 + ... + n(n + 1) = n(n + 1)(n + 2)/3.

**Proof.** We use induction on n. Base case: for n = 1, the left side is 1 × 2 = \_\_\_ and the right side is 1 × 2 × 3/3 = \_\_\_.

Inductive step: let k ∈ ℕ and assume 1 × 2 + ... + k(k + 1) = \_\_\_. Term number k + 1 is \_\_\_.

By the inductive hypothesis, the sum up to term number k + 1 equals k(k + 1)(k + 2)/3 + (k + 1)(k + 2) = (k + 1)(k + 2)(\_\_\_)/3. This is the right side for n = k + 1.

By the principle of induction, the formula is true for every n ∈ ℕ. ■

<details>
<summary>Answer: the blanks in Example A</summary>

In order: 2; 2; k(k + 1)(k + 2)/3; (k + 1)(k + 2); k + 3.

In the last step, factor out (k + 1)(k + 2): k(k + 1)(k + 2)/3 + (k + 1)(k + 2) = (k + 1)(k + 2)(k/3 + 1) = (k + 1)(k + 2)(k + 3)/3.

</details>

### Example B

> **Proposition.** Every integer n ≥ 12 can be written as n = 4a + 5b with a and b nonnegative integers.

**Proof.** We use strong induction on n. Base cases: 12 = 4 × 3, 13 = 4 × 2 + 5 × \_\_\_, 14 = 4 × \_\_\_ + 5 × 2, and 15 = 5 × 3.

Since all four are checked directly, it is enough to prove the step for k ≥ \_\_\_.

Inductive step: let k ≥ 15 and assume that every integer j with 12 ≤ j ≤ k can be written in that form. Since k ≥ 15, the number k - 3 satisfies \_\_\_ ≤ k - 3 ≤ k.

By the inductive hypothesis, k - 3 = 4a + 5b for some nonnegative integers a, b. Then k + 1 = (k - 3) + 4 = 4(\_\_\_) + 5b. By strong induction, the statement is true for every n ≥ 12. ■

<details>
<summary>Answer: the blanks in Example B</summary>

In order: 1; 1; 15; 12; a + 1. The cases 13, 14, 15 are checked directly because for k = 12, 13, 14 the number k - 3 is less than 12 and is not covered by the hypothesis.

</details>

## Common mistakes

**The "proof" that all horses are the same color.**

Claim: every group of n horses has a single color. "Proof": the base case n = 1 is clear. From k + 1 horses, remove the first horse; the remaining k horses have the same color.

Remove the last horse instead; the remaining k horses also have the same color. The two groups share the horses in the middle, so all of them have the same color.

Where it goes wrong: for k = 1, each of the two groups contains just one horse, the two horses are different, and there is no horse in the middle. So P(1) ⇒ P(2) fails.

Correct version: check that the step works for every k ≥ the base case, including the smallest k.

**Forgetting the base case.**

False claim: "n² + n is odd for every n ∈ ℕ".

The step goes smoothly: (k + 1)² + (k + 1) = (k² + k) + 2(k + 1), and odd plus even is odd. But 1² + 1 = 2 is even; in fact n² + n is always even (Chapter 5). Correct version: always check the base case.

**Starting from what you want to prove.**

❌ **Wrong:** writing "k(k + 1)/2 + (k + 1) = (k + 1)(k + 2)/2", working on both sides until you get 0 = 0, then concluding that it is true. This assumes the conclusion (Chapter 4); even from -1 = 1, squaring gives 1 = 1.

Correct version: change one side step by step until it becomes the other side, as in Example 1.

**A hypothesis that is too big.**

❌ **Wrong:** "Assume P(n) is true for every n. Then P(k + 1) is true." This assumes the very thing you want to prove. Correct version: "Let k ∈ ℕ and assume that P(k) is true", for one arbitrary k.

**Too few base cases in strong induction.**

❌ **Wrong:** in the stamp problem, checking only n = 12 and then using k - 3.

For k = 12, the step uses 9, which is not covered by the hypothesis 12 ≤ j ≤ k; for k = 14 it even uses 11, which really cannot be written as 4a + 5b.

Correct version: base cases 12 to 15, then the step for k ≥ 15.

## Recall check

Answer without looking, then check against the earlier parts of this chapter.

- Write the principle of mathematical induction in full, with both of its conditions.
- What is the inductive hypothesis, and how does it differ from what you want to prove?
- Write the template sentences for the inductive step.
- How does the hypothesis of strong induction differ from that of ordinary induction? How many base cases does the problem with Rp4 and Rp5 stamps need, and why?
- State the well-ordering principle. Give one set of numbers that has no least element.
- At which step does the "proof" that all horses are the same color fail?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Let P(n) be the sentence "2 + 4 + 6 + ... + 2n = n(n + 1)". Write P(1), P(4), and P(k + 1), then check that P(4) is true.

<details>
<summary>Answer 1</summary>

P(1): 2 = 1 × 2. P(4): 2 + 4 + 6 + 8 = 4 × 5.

P(k + 1): 2 + 4 + ... + 2k + 2(k + 1) = (k + 1)(k + 2). P(4) is true because 2 + 4 + 6 + 8 = 20 = 4 × 5.

</details>

**2.** Compute 6! with the recursive definition, and write F₁ to F₁₂.

<details>
<summary>Answer 2</summary>

6! = 720. From the definition: 2! = 2 × 1 = 2, 3! = 3 × 2 = 6, 4! = 4 × 6 = 24, 5! = 5 × 24 = 120, 6! = 6 × 120 = 720.

F₁ to F₁₂: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144.

</details>

**3.** For n = 1 to 6, check whether n! > 2ⁿ. At which number should the base case of an induction for this inequality start?

<details>
<summary>Answer 3</summary>

The base case is n = 4. The comparisons: 1 < 2, 2 < 4, 6 < 8, then 24 > 16, 120 > 32, and 720 > 64. So the inequality is false for n = 1, 2, 3 and true for n = 4, 5, 6.

</details>

**4.** Write 16, 17, 18, and 19 in the form 4a + 5b with a, b nonnegative integers. Then explain why 11 cannot be written in that form.

<details>
<summary>Answer 4</summary>

16 = 4 × 4, 17 = 4 × 3 + 5, 18 = 4 × 2 + 5 × 2, 19 = 4 × 1 + 5 × 3.

For 11: if b = 0, what is left is 11, not a multiple of 4; if b = 1, what is left is 6, not a multiple of 4; if b = 2, what is left is 1, not a multiple of 4; if b ≥ 3, then 5b ≥ 15 > 11. So 11 is impossible.

</details>

### Medium

**5.** Prove by induction that for every n ∈ ℕ, 1² + 2² + ... + n² = n(n + 1)(2n + 1)/6.

<details>
<summary>Answer 5</summary>

**Proof.** Base case: for n = 1, the left side is 1 and the right side is 1 × 2 × 3/6 = 1.

Inductive step: let k ∈ ℕ and assume 1² + ... + k² = k(k + 1)(2k + 1)/6.

Then 1² + ... + k² + (k + 1)² = k(k + 1)(2k + 1)/6 + (k + 1)² = (k + 1)[k(2k + 1) + 6(k + 1)]/6 = (k + 1)(2k² + 7k + 6)/6 = (k + 1)(k + 2)(2k + 3)/6.

This is the right side for n = k + 1, because 2(k + 1) + 1 = 2k + 3. By the principle of induction, the formula is true for every n ∈ ℕ. ■

</details>

**6.** Let r be a real number with r ≠ 1. Prove that for every n ∈ ℕ, 1 + r + r² + ... + rⁿ⁻¹ = (rⁿ - 1)/(r - 1). Relate this to the geometric series formula from Stage 0.

<details>
<summary>Answer 6</summary>

**Proof.** Base case: for n = 1, the left side is 1 and the right side is (r - 1)/(r - 1) = 1, which is valid because r ≠ 1.

Inductive step: let k ∈ ℕ and assume 1 + r + ... + rᵏ⁻¹ = (rᵏ - 1)/(r - 1).

Then 1 + r + ... + rᵏ⁻¹ + rᵏ = (rᵏ - 1)/(r - 1) + rᵏ = (rᵏ - 1 + rᵏ⁺¹ - rᵏ)/(r - 1) = (rᵏ⁺¹ - 1)/(r - 1). This is the statement for n = k + 1.

By the principle of induction, the formula is true for every n ∈ ℕ. ■ Multiplying both sides by a gives the Stage 0 formula: a + ar + ... + arⁿ⁻¹ = a(rⁿ - 1)/(r - 1).

</details>

**7.** Prove that n! > 2ⁿ for every integer n ≥ 4.

<details>
<summary>Answer 7</summary>

**Proof.** Base case: 4! = 24 > 16 = 2⁴. Inductive step: let k ≥ 4 be an integer and assume k! > 2ᵏ.

Since k + 1 is positive, multiplying both sides by k + 1 gives (k + 1)! = (k + 1) × k! > (k + 1) × 2ᵏ.

Since k + 1 ≥ 5 > 2, we have (k + 1) × 2ᵏ > 2 × 2ᵏ = 2ᵏ⁺¹. So (k + 1)! > 2ᵏ⁺¹. By the principle of induction starting from 4, n! > 2ⁿ for every n ≥ 4. ■

</details>

**8.** Prove that 6 | (n³ - n) for every n ∈ ℕ. Hint: follow Example 2, then use the fact from Chapter 5 that two consecutive integers have different parity.

<details>
<summary>Answer 8</summary>

**Proof.** Base case: 1³ - 1 = 0 = 6 × 0. Inductive step: let k ∈ ℕ and assume k³ - k = 6m for some integer m.

As in Example 2, (k + 1)³ - (k + 1) = (k³ - k) + 3k(k + 1). The numbers k and k + 1 are consecutive, so one of them is even.

If k = 2j, then k(k + 1) = 2(j(k + 1)); if k + 1 = 2j, then k(k + 1) = 2(kj). So k(k + 1) = 2t for some integer t, and (k + 1)³ - (k + 1) = 6m + 6t = 6(m + t).

By the principle of induction, 6 | (n³ - n) for every n ∈ ℕ. ■

Another correct proof (using Chapter 8): n³ - n = (n - 1)n(n + 1) is a product of three consecutive integers, so it is divisible by 2 and divisible by 3; since gcd(2, 3) = 1, Example 4 of Chapter 8 gives 6 | (n³ - n).

</details>

### Challenging

**9.** Prove by strong induction that every integer n ≥ 8 can be written as 3a + 5b with a, b nonnegative integers.

<details>
<summary>Answer 9</summary>

**Proof.** Base cases: 8 = 3 × 1 + 5 × 1, 9 = 3 × 3 + 5 × 0, 10 = 3 × 0 + 5 × 2.

Inductive step: let k ≥ 10 and assume that every integer j with 8 ≤ j ≤ k can be written as 3a + 5b with a, b nonnegative.

Since k ≥ 10, the number k - 2 satisfies 8 ≤ k - 2 ≤ k, so k - 2 = 3a + 5b for some nonnegative a, b. Then k + 1 = (k - 2) + 3 = 3(a + 1) + 5b.

By strong induction, the statement is true for every n ≥ 8. ■

</details>

**10.** Find the mistake in the following proof. Claim: for every real number a ≠ 0 and every integer n ≥ 0, aⁿ = 1. "Proof": strong induction on n.

Base case: a⁰ = 1. Step: let k ≥ 0 and assume aʲ = 1 for every 0 ≤ j ≤ k. Then aᵏ⁺¹ = (aᵏ × aᵏ)/aᵏ⁻¹ = (1 × 1)/1 = 1.

<details>
<summary>Answer 10</summary>

The step fails for k = 0. The formula aᵏ⁺¹ = (aᵏ × aᵏ)/aᵏ⁻¹ uses aᵏ⁻¹ = a⁻¹, but the hypothesis for k = 0 only guarantees a⁰ = 1.

Nothing guarantees that a⁻¹ = 1/a equals 1. So P(0) ⇒ P(1) is not proved, and indeed a¹ = a, for example 2¹ = 2 ≠ 1. This step is valid only for k ≥ 1, so it would need the extra base case a¹ = 1, which is false.

</details>

**11.** Prove that for every n ∈ ℕ, F₁ + F₂ + ... + Fₙ = Fₙ₊₂ - 1.

<details>
<summary>Answer 11</summary>

**Proof.** Base case: for n = 1, the left side is F₁ = 1 and the right side is F₃ - 1 = 2 - 1 = 1.

Inductive step: let k ∈ ℕ and assume F₁ + ... + Fₖ = Fₖ₊₂ - 1. Then F₁ + ... + Fₖ + Fₖ₊₁ = Fₖ₊₂ - 1 + Fₖ₊₁ = (Fₖ₊₂ + Fₖ₊₁) - 1 = Fₖ₊₃ - 1.

The last equality uses the definition Fₖ₊₃ = Fₖ₊₂ + Fₖ₊₁, which is valid because k + 3 ≥ 3. By the principle of induction, the formula is true for every n ∈ ℕ. ■

</details>

**12.** (Programming) Look at the code `p = 1` followed by `for i in range(1, 6): p = 3 * p`. Write a loop invariant for `p`, prove it by induction, then find the value of `p` after the loop ends.

<details>
<summary>Answer 12</summary>

Invariant: after pass number i, p = 3ⁱ. The final value is p = 3⁵ = 243. **Proof.** We use induction on i.

Base case: before the loop p = 1, and the first pass changes it to 3 × 1 = 3¹.

Inductive step: let k ∈ ℕ and assume that p = 3ᵏ after pass number k. Pass number k + 1 replaces p with 3 × 3ᵏ = 3ᵏ⁺¹.

By the principle of induction, p = 3ⁱ after pass number i, no matter how many passes are run. ■ The loop stops after pass number 5 (i = 1 to 5), so p = 243.

</details>

### Mixed review

**13.** (Chapter 5) Let n be an integer. Prove by contrapositive: if 5n + 3 is even, then n is odd.

<details>
<summary>Answer 13</summary>

**Proof.** Since every integer is even or odd and not both (Chapter 5), the contrapositive is: if n is even, then 5n + 3 is odd.

Suppose n is even, so n = 2k for some integer k. Then 5n + 3 = 10k + 3 = 2(5k + 1) + 1, and 5k + 1 is an integer. So 5n + 3 is odd. ■

</details>

**14.** (Chapter 2) Write the negation of "For every natural number n, if n ≥ 5 then 2ⁿ > n²" in symbols and in words, without a ¬ sign in front of a quantifier.

<details>
<summary>Answer 14</summary>

In symbols: ∃n ∈ ℕ, (n ≥ 5 ∧ 2ⁿ ≤ n²). In words: "There is a natural number n such that n ≥ 5 and 2ⁿ ≤ n²".

The reason: ¬∀n (P(n) ⇒ Q(n)) ≡ ∃n ¬(P(n) ⇒ Q(n)) ≡ ∃n (P(n) ∧ ¬Q(n)). This negation is false, because the original statement was proved in Example 3.

</details>

## Further reading

- [Book of Proof, 3rd edition, Hammack](https://www.people.vcu.edu/~rhammack/BookOfProof/indexRED.html): Chapter 10 (Mathematical Induction).
- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Chapter 2 (The Well Ordering Principle) and Chapter 5 (Induction).
- [MIT 6.1200J, readings for each lecture](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/): lectures 2 and 3.
- Extra practice: do the exercises of the matching chapter in Book of Proof; the back of the book has answers to some of them.

---

[← Chapter 6](06-proof-by-contradiction.md) · [All chapters](README.md) · [Chapter 8 →](08-divisibility-gcd-and-the-euclidean-algorithm.md)
