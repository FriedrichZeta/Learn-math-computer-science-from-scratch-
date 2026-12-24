# Chapter 5. Contrapositive, proof by cases, and if-and-only-if statements

[← Chapter 4](04-direct-proof.md) · [All chapters](README.md) · [Chapter 6 →](06-proof-by-contradiction.md)

> [!NOTE]
> In Chapter 4 you proved "if P then Q" by walking straight from P to Q. In this chapter you add three tools: proof by contrapositive, proof by cases, and two-direction proofs of "if and only if" statements.
>
> You will also learn how to prove "there exists" statements and how to disprove false statements.
>
> **Prerequisites:** Chapter 1 (implications, contrapositive, De Morgan's laws), Chapter 2 (quantifiers, counterexamples, negating quantifiers), Chapter 4 (definitions of even, odd, a | b, prime, and direct proof), and absolute value from Stage 0.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [The parity fact](#the-parity-fact)
  - [Proof by contrapositive](#proof-by-contrapositive)
  - [Proof by cases](#proof-by-cases)
  - [Without loss of generality](#without-loss-of-generality)
  - [Consecutive integers and parity](#consecutive-integers-and-parity)
  - [If-and-only-if statements](#if-and-only-if-statements)
  - [Existence statements](#existence-statements)
  - [Disproving statements](#disproving-statements)
- [Worked examples](#worked-examples)
  - [Example 1: Contrapositive with a quadratic expression](#example-1-contrapositive-with-a-quadratic-expression)
  - [Example 2: Proof by cases using parity](#example-2-proof-by-cases-using-parity)
  - [Example 3: The triangle inequality](#example-3-the-triangle-inequality)
  - [Example 4: An if-and-only-if statement](#example-4-an-if-and-only-if-statement)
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

Direct proofs do not always go smoothly. From the hypothesis "n² is even", for example, you do not immediately know the form of n. The techniques in this chapter give you valid detours, like using the side door when the front door is stuck.

In programming, proof by cases is the same idea as `if`/`elif`/`else` branches: a program is correct only if every branch is correct and no input slips past all the branches.

In ML papers you will often meet "necessary and sufficient conditions", which are if-and-only-if statements. And one counterexample is enough to refute the claim "this method always works".

## Core concepts

### The parity fact

The number 10 = 2 × 5 is even and 7 = 2 × 3 + 1 is odd.

Recall the term from Chapter 4: whether an integer is even or odd is called its parity. Two integers have the same parity if both are even or both are odd. Otherwise, they have different parity.

**Fact (parity).** Every integer is even or odd, and no integer is both even and odd.

As in Chapter 4, we accept this fact for now; the full proof uses the division algorithm in Chapter 8. The "never both" part will be proved earlier, in Chapter 6, as the first example of proof by contradiction.

Here is a consequence that we will use all the time: "n is not even" means the same as "n is odd", and "n is not odd" means the same as "n is even".

### Proof by contrapositive

Try to prove this directly: "For every integer n, if n² is even, then n is even." You assume n² = 2k, and then perhaps write n = √(2k). This step is a dead end, because the root does not tell you whether n has the form 2m.

Recall from Chapter 1 that P ⇒ Q ≡ ¬Q ⇒ ¬P. So it is enough to prove: if n is not even, then n² is not even.

The new hypothesis "n is odd" immediately gives the form n = 2k + 1, which you can work with. Figure 5.1 compares the two routes.

![Figure 5.1](images/ch05-two-routes.png)

*Figure 5.1. The direct route gets stuck at the root, while the contrapositive route runs smoothly with ordinary algebra.*

> **Proposition.** For every integer n, if n² is even, then n is even.

**Proof.** We prove the contrapositive: if n is not even, then n² is not even.

Suppose n is an integer that is not even. By the parity fact, n is odd, so n = 2k + 1 for some integer k. Then n² = 4k² + 4k + 1 = 2(2k² + 2k) + 1.

Since 2k² + 2k is an integer, n² is odd, and therefore n² is not even by the parity fact. ■

> **Definition (proof by contrapositive).** A **proof by contrapositive** of the statement P ⇒ Q is a direct proof of ¬Q ⇒ ¬P. It is valid because the two implications are logically equivalent.

Here is a template you can copy: "We prove the contrapositive. Suppose [¬Q]. Then [unpack ¬Q using the definitions] ... [work with algebra] ... Therefore [¬P]."

When is the contrapositive worth trying?

- The hypothesis talks about a complicated expression (n², x² - 6x + 5), while the conclusion talks about a simple variable (n, x).
- The hypothesis or the conclusion is negative. Example: for integers a, b, c with a ≠ 0, "if a ∤ bc, then a ∤ b". The contrapositive is "if a | b, then a | bc", and its proof is one line: b = ak for some integer k, so bc = a(kc) with kc an integer.
- The first step is always to write the negations correctly. Remember De Morgan: ¬(A ∨ B) ≡ ¬A ∧ ¬B and ¬(A ∧ B) ≡ ¬A ∨ ¬B.

### Proof by cases

Is n² + n always even? Try a few values: n = 0, 1, 2, 3, -3 give 0, 2, 6, 12, 6. All of them are even. Since every integer is even or odd, we can check these two groups in general.

> **Proposition.** For every integer n, n² + n is even.

**Proof.** Let n be an integer. By the parity fact, n is even or n is odd.

Case 1: n is even. Then n = 2k for some integer k, so n² + n = 4k² + 2k = 2(2k² + k), which is even.

Case 2: n is odd. Then n = 2k + 1 for some integer k, so n² + n = (4k² + 4k + 1) + (2k + 1) = 2(2k² + 3k + 1), which is also even.

The two cases cover all integers, so n² + n is even for every integer n. ■

> **Definition (proof by cases).** A **proof by cases** of a statement Q goes like this: split all the possibilities into cases P₁, P₂, ..., Pₘ that together cover every possibility, then prove Pᵢ ⇒ Q for each case. Its logical basis is the following tautology (for two cases), which you can check with an 8-row truth table.

```math
\big[(P_1 \lor P_2) \land (P_1 \Rightarrow Q) \land (P_2 \Rightarrow Q)\big] \Rightarrow Q
```

Important rules:

- The cases must cover all possibilities. The cases "x > 0" and "x < 0" miss x = 0.
- The cases may overlap. The cases "x ≥ 0" and "x ≤ 0" are fine, even though x = 0 falls into both.
- Choose a split that gives you a concrete form: parity gives 2k or 2k + 1, and the sign of a number gives a formula for its absolute value.
- End with a sentence saying that all possibilities have been handled.

### Without loss of generality

Sometimes two cases differ only in names. For "if m and n have different parity, then m + n is odd", the cases "m even, n odd" and "m odd, n even" are the same argument with the names swapped.

It is enough to write: "**Without loss of generality** (abbreviated WLOG), suppose m is even and n is odd." This phrase is valid only if the statement does not change when the names are swapped. Here m + n = n + m, so it is valid.

### Consecutive integers and parity

The numbers 7 and 8 are consecutive: one is odd, the other is even. The same goes for -4 and -3. Two **consecutive** integers have the form n and n + 1.

> **Proposition.** Any two consecutive integers have different parity.

**Proof.** Let n and n + 1 be two consecutive integers. Case 1: n is even, so n = 2k for some integer k. Then n + 1 = 2k + 1 is odd, so the parities are different.

Case 2: n is odd, so n = 2k + 1 for some integer k. Then n + 1 = 2k + 2 = 2(k + 1) is even, so the parities are again different.

By the parity fact, the two cases cover all possibilities, and no integer is both even and odd, so in each case n and n + 1 really do have different parity. ■

As a consequence, n(n + 1) is always even: one of the factors has the form 2k, the other is some integer m, and their product is 2k × m = 2(km).

Since n² + n = n(n + 1), this is a second proof that n² + n is even.

### If-and-only-if statements

From Chapter 1, P ⇔ Q ≡ (P ⇒ Q) ∧ (Q ⇒ P). So a proof of an **if and only if** statement (often abbreviated *iff*) always has two directions.

The (⇒) direction proves P ⇒ Q, and the (⇐) direction proves Q ⇒ P. Each direction may use a different technique. Another phrase with the same meaning is "P is a **necessary and sufficient condition** for Q".

> **Theorem.** For every integer n, n is even if and only if n² is even.

**Proof.** Let n be an integer. (⇒) Suppose n is even, so n = 2k for some integer k.

Then n² = 4k² = 2(2k²), and since 2k² is an integer, n² is even. (⇐) This direction is the proposition we already proved by contrapositive: if n² is even, then n is even. Both directions are true, so n is even if and only if n² is even. ■

Since P ⇔ Q ≡ ¬P ⇔ ¬Q, the parity fact also gives us: n is odd if and only if n² is odd.

### Existence statements

From Chapter 2, a statement ∃x P(x) is proved by showing one x that satisfies it. This is called a **constructive proof**, because the object is actually presented.

> **Proposition.** There is a natural number that can be written as the sum of two cubes of natural numbers in two different ways.

**Proof.** The number 1,729 works, because 1³ + 12³ = 1 + 1,728 = 1,729 and 9³ + 10³ = 729 + 1,000 = 1,729. The pairs {1, 12} and {9, 10} are different. ■

The story goes that G. H. Hardy called his taxi's number, 1,729, boring, and Srinivasa Ramanujan replied that it is the smallest number with the property above. Problem 12 checks this with a program.

There are also **non-constructive proofs**: they prove that an object exists without showing the object. A classic example uses the fact that √2 is irrational, which will be proved in Chapter 6.

The claim: there are irrational numbers a and b such that aᵇ is rational. Look at the number x below, then split into two cases.

```math
x = \sqrt{2}^{\sqrt{2}}, \qquad x^{\sqrt{2}} = \left(\sqrt{2}^{\sqrt{2}}\right)^{\sqrt{2}} = \sqrt{2}^{\sqrt{2} \times \sqrt{2}} = \sqrt{2}^{2} = 2
```

Case 1: x is rational. Then a = b = √2 works.

Case 2: x is irrational. Then a = x and b = √2 are both irrational, and by the line above aᵇ = 2 is rational. In both cases the pair exists, even though this proof does not tell us which case actually happens.

### Disproving statements

From Chapter 2, ¬∀x P(x) ≡ ∃x ¬P(x). So a "for every" statement is disproved by one **counterexample**.

Is n² - n + 41 prime for every integer n ≥ 0? This expression gives 41, 41, 43, 47, 53, 61, ... for n = 0, 1, 2, 3, 4, 5.

All of these are prime, and the pattern holds up to n = 40 (where the value is 1,601). But at n = 41 the value is 41² - 41 + 41 = 41² = 1,681, which is composite. The following program checks every n from 0 to 41.

```python
from sympy import isprime

failures = [n for n in range(0, 42) if not isprime(n*n - n + 41)]
print(failures)               # [41]
print(41*41 - 41 + 41)        # 1681
```

The lesson: 41 successful examples do not prove a "for every" statement. For a statement of the form "for every x, if P(x) then Q(x)", a counterexample is an x that makes P(x) true and Q(x) false.

Example: "for every integer n, if n² + n is even, then n is even" is disproved by n = 1, because 1² + 1 = 2 is even, while 1 is odd.

In the other direction, ¬∃x P(x) ≡ ∀x ¬P(x). To disprove "there is an integer n such that n² + n is odd", trying out values is not enough.

You must prove the negation, which is "for every integer n, n² + n is not odd". We have already done that: n² + n is always even.

| Form | How to prove it | How to disprove it |
|---|---|---|
| ∀x P(x) | a general argument for an arbitrary x | one counterexample |
| ∃x P(x) | one example, or a non-constructive proof | prove ∀x ¬P(x) |
| P ⇒ Q | direct, contrapositive, or by cases | show values that make P true and Q false |
| P ⇔ Q | prove both directions | disprove one of the directions |

## Worked examples

### Example 1: Contrapositive with a quadratic expression

> **Proposition.** Let x be an integer. If x² - 6x + 5 is even, then x is odd.

The hypothesis is complicated and the conclusion is simple, so we use the contrapositive: if x is not odd, then x² - 6x + 5 is not even.

**Proof.** We prove the contrapositive. Suppose x is not odd. By the parity fact, x is even, so x = 2a for some integer a. Then x² - 6x + 5 = 4a² - 12a + 5 = (4a² - 12a + 4) + 1 = 2(2a² - 6a + 2) + 1.

Since 2a² - 6a + 2 is an integer, x² - 6x + 5 is odd, and therefore x² - 6x + 5 is not even by the parity fact. ■

**Self-explanation.**

(a) Why does the proof not start from x² - 6x + 5 = 2k?  
(b) Why is 5 split into 4 + 1?  
(c) Why does the last sentence mention the parity fact?

<details>
<summary>Answer: the self-explanation question</summary>

(a) From x² - 6x + 5 = 2k we cannot get the form of x right away, just as the direct route gets stuck in Figure 5.1.

(b) To give the expression the form 2(an integer) + 1, which is the definition of odd.

(c) What must be proved is "not even"; the parity fact is the bridge from "odd" to "not even".

</details>

### Example 2: Proof by cases using parity

> **Proposition.** For every integer n, n² + 3n + 5 is odd.

Check first: n = 0, 1, -1, 2 give 5, 9, 3, 15. All of them are odd, so the claim is plausible.

**Proof.** Let n be an integer. By the parity fact, n is even or odd.

Case 1: n is even, so n = 2k for some integer k. Then n² + 3n + 5 = 4k² + 6k + 5 = 2(2k² + 3k + 2) + 1, which is odd.

Case 2: n is odd, so n = 2k + 1 for some integer k. Then n² + 3n + 5 = (4k² + 4k + 1) + (6k + 3) + 5 = 4k² + 10k + 9 = 2(2k² + 5k + 4) + 1, which is also odd.

The two cases cover all integers, so n² + 3n + 5 is odd for every integer n. ■

**Self-explanation.**

(a) Why are two cases enough?  
(b) Why may the letter k be used in both cases?  
(c) Why is checking n = 0, 1, -1, 2 at the start not part of the proof?

<details>
<summary>Answer: the self-explanation question</summary>

(a) By the parity fact, every integer is even or odd, so no n is missed.  
(b) Each case is a separate argument; k is introduced afresh in each case.  
(c) Four values do not represent infinitely many integers. Examples are useful for guessing, not for proving.

</details>

### Example 3: The triangle inequality

> **Proposition.** For all real numbers x and y, |x + y| ≤ |x| + |y|.

This statement is called the **triangle inequality**. ML uses its version for vectors all the time to measure distance.

Recall from Stage 0: |a| = a if a ≥ 0, and |a| = -a if a < 0. We split into cases by the signs of x and y, as in Figure 5.2.

![Figure 5.2](images/ch05-sign-cases.png)

*Figure 5.2. The plane split by the signs of x and y; the gray region is the same as Case 3 after x and y are swapped.*

**Proof.** Let x and y be real numbers. Case 1: x ≥ 0 and y ≥ 0. Then x + y ≥ 0, so |x + y| = x + y = |x| + |y|.

Case 2: x < 0 and y < 0. Then x + y < 0, so |x + y| = -(x + y) = (-x) + (-y) = |x| + |y|.

Case 3: one of them is nonnegative and the other is negative.

Neither side of the inequality changes when x and y are swapped, so without loss of generality suppose x ≥ 0 and y < 0. Then |x| = x and |y| = -y. Since y < 0 < -y, we have y < -y.

We split Case 3 again. Case 3a: x + y ≥ 0. Then |x + y| = x + y < x + (-y) = |x| + |y|.

Case 3b: x + y < 0. Then |x + y| = -x - y. Since x ≥ 0, we have -x ≤ x, so -x - y ≤ x - y = |x| + |y|.

Every pair x and y falls into one of the cases, so |x + y| ≤ |x| + |y| always holds. ■

**Self-explanation.**

(a) Why do Cases 1, 2, and 3 (together with its swapped version) cover all pairs x and y?  
(b) Why is "without loss of generality" valid here?  
(c) Why does Case 3 still need to be split?

<details>
<summary>Answer: the self-explanation question</summary>

(a) Every real number is ≥ 0 or < 0, so there are only four possible sign combinations for (x, y): Case 1, Case 2, Case 3, and the swapped version of Case 3.

(b) Because |x + y| = |y + x| and |x| + |y| = |y| + |x|, swapping the names does not change the statement.

(c) The formula for |x + y| depends on the sign of x + y, and in Case 3 that sign can be positive or negative.

</details>

### Example 4: An if-and-only-if statement

> **Proposition.** For all integers a and b, a + b is even if and only if a and b have the same parity.

**Proof.** Let a and b be integers. (⇐) Suppose a and b have the same parity.

If both are even, then a = 2k and b = 2l for some integers k and l, so a + b = 2(k + l).

If both are odd, then a = 2k + 1 and b = 2l + 1 for some integers k and l, so a + b = 2k + 2l + 2 = 2(k + l + 1). In both cases a + b is even.

(⇒) We prove the contrapositive: if a and b have different parity, then a + b is not even.

Suppose a and b have different parity. What we want to prove does not change when a and b are swapped, so without loss of generality suppose a is even and b is odd.

Then a = 2k and b = 2l + 1 for some integers k and l, so a + b = 2(k + l) + 1 is odd. By the parity fact, a + b is not even. Both directions are proved. ■

**Self-explanation.**

(a) Why do we use two letters k and l, and not k for both?  
(b) Why is "different parity" the negation of "same parity"?  
(c) Why is "without loss of generality" valid in the (⇒) direction?

<details>
<summary>Answer: the self-explanation question</summary>

(a) Using k for both would quietly assume a = b, but a and b are arbitrary and may be different.

(b) By the parity fact, every integer is even or odd, so "not the same parity" can only mean that one is even and one is odd.

(c) a + b = b + a, and "a and b have different parity" does not change when the names are swapped.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

> **Proposition.** For every integer n, n² + 5n - 3 is odd.

**Proof.** Let n be an integer. By the parity fact, n is even or odd.

Case 1: n is even, so n = \_\_\_ for some integer k. Then n² + 5n - 3 = 4k² + 10k - 3 = 2(\_\_\_) + 1, which is odd.

Case 2: n is odd, so n = 2k + 1 for some integer k. Then n² + 5n - 3 = (4k² + 4k + 1) + (\_\_\_) - 3 = 4k² + 14k + 3 = 2(\_\_\_) + 1, which is odd.

Since \_\_\_, n² + 5n - 3 is odd for every integer n. ■

<details>
<summary>Answer: the blanks in Example A</summary>

In order: 2k; 2k² + 5k - 2; 10k + 5; 2k² + 7k + 1; the two cases cover all integers (by the parity fact). In Case 1, -3 is split into -4 + 1.

</details>

### Example B

> **Proposition.** For all integers m and n, if mn is even, then m is even or n is even.

**Proof.** We prove the contrapositive. By De Morgan's law, the negation of "m is even or n is even" is "\_\_\_".

By the parity fact, this is the same as "m and n are both \_\_\_". So suppose m = 2a + 1 and n = 2b + 1 for some integers a and b. Then mn = \_\_\_ = 2(\_\_\_) + 1.

Since the number in the parentheses is an integer, mn is odd, and therefore mn is not even. ■

Example B gives a by-product that will be useful in Chapter 6: the product of two odd numbers is always odd.

<details>
<summary>Answer: the blanks in Example B</summary>

In order: m is not even and n is not even; odd; 4ab + 2a + 2b + 1; 2ab + a + b.

</details>

## Common mistakes

**Proving the converse instead of the contrapositive.**

A wrong "proof" of "if n² is even, then n is even": "Suppose n is even, n = 2k. Then n² = 2(2k²) is even. ■" This proves "if n is even then n² is even", which is the converse and is not equivalent to the original statement.

Correct version: suppose n is not even (odd), then show that n² is not even.

**Negating "or" incorrectly.**

❌ **Wrong:** writing the contrapositive of "if mn is even, then m is even or n is even" as "if m is odd or n is odd, then mn is odd". This new statement is actually false: m = 1 and n = 2 give mn = 2, which is even.

Correct version, by De Morgan: "if m is odd and n is odd, then mn is odd".

**Incomplete cases.**

A "proof" of |xy| = |x||y| with the cases "x > 0, y > 0", "x < 0, y < 0", and "x > 0, y < 0" (plus its swapped version) misses x = 0 or y = 0.

Correct version: use the cases x ≥ 0 and x < 0 (and likewise for y), so that every real number falls into some case.

**Proving only one direction.**

A "proof" of "n is even if and only if n² + n is even": "Suppose n = 2k, then n² + n = 2(2k² + k) is even. ■"

The (⇐) direction is forgotten, and that direction is false: n = 1 gives n² + n = 2, which is even, but 1 is odd. Correct version: check both directions. If one direction is false, the whole ⇔ statement is false.

**Invalid use of "without loss of generality".**

A "proof" that |x - y| = x - y for all real numbers x, y: "Without loss of generality, suppose x ≥ y. Then x - y ≥ 0, so |x - y| = x - y. ■"

Swapping x and y changes the right side to y - x, so this swap is not allowed. Counterexample: x = 0, y = 1 gives |0 - 1| = 1, but 0 - 1 = -1.

## Recall check

Answer without looking, then check against the sections above.

- What is the contrapositive of P ⇒ Q, and why is proving it enough?
- Write a template for a proof by cases based on parity, for a statement about all integers n.
- When may you use the phrase "without loss of generality"?
- Which two implications must you prove for P ⇔ Q?
- What is the difference between a constructive and a non-constructive existence proof?
- How do you disprove a "for every" statement, and how do you disprove a "there exists" statement?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Write the contrapositive of each statement, in its simplest form.

(a) For an integer n: if n² is odd, then n is odd.  
(b) For real numbers x and y: if x > 3 and y > 3, then xy > 9.

<details>
<summary>Answer 1</summary>

(a) "If n is even, then n² is even." The contrapositive in its raw form is "if n is not odd, then n² is not odd", which we then simplify with the parity fact.

(b) "If xy ≤ 9, then x ≤ 3 or y ≤ 3." By De Morgan, the negation of "x > 3 and y > 3" is "x ≤ 3 or y ≤ 3", and the negation of xy > 9 is xy ≤ 9.

</details>

**2.** Give a counterexample.

(a) For all integers a and b, if a² = b², then a = b.  
(b) For every real number x, if x² > 4, then x > 2.

<details>
<summary>Answer 2</summary>

(a) a = 1 and b = -1: a² = b² = 1, but a ≠ b.  
(b) x = -3: x² = 9 > 4, but -3 > 2 is false.

</details>

**3.** The statement "for every natural number n, n² + n + 1 is prime" is false. Find the smallest counterexample and factor its value.

<details>
<summary>Answer 3</summary>

n = 4, because 4² + 4 + 1 = 21 = 3 × 7. For n = 1, 2, 3 the values are 3, 7, 13, which are all prime.

</details>

**4.** For an integer n, consider "4 | n if and only if n is even". Split it into two implications, then decide which one is true and which one is false (give a reason or a counterexample).

<details>
<summary>Answer 4</summary>

The (⇒) direction, "if 4 | n, then n is even", is true: n = 4k = 2(2k) for some integer k. The (⇐) direction, "if n is even, then 4 | n", is false: n = 2 is even, but 4 ∤ 2. So the ⇔ statement is false.

</details>

### Medium

**5.** Let n be an integer. Prove by contrapositive: if 7n + 4 is even, then n is even.

<details>
<summary>Answer 5</summary>

**Proof.** We prove the contrapositive: if n is not even, then 7n + 4 is not even.

Suppose n is not even. By the parity fact, n = 2k + 1 for some integer k. Then 7n + 4 = 14k + 11 = 2(7k + 5) + 1.

Since 7k + 5 is an integer, 7n + 4 is odd, so it is not even. ■

Another correct proof: directly, if 7n + 4 = 2a for some integer a, then n = (7n + 4) - (6n + 4) = 2a - 2(3n + 2) = 2(a - 3n - 2) is even.

</details>

**6.** Prove by cases: for every integer n, 3n² + n + 14 is even.

<details>
<summary>Answer 6</summary>

**Proof.** Let n be an integer. Case 1: n = 2k for some integer k. Then 3n² + n + 14 = 12k² + 2k + 14 = 2(6k² + k + 7), which is even.

Case 2: n = 2k + 1 for some integer k. Then 3n² + n + 14 = (12k² + 12k + 3) + (2k + 1) + 14 = 12k² + 14k + 18 = 2(6k² + 7k + 9), which is even.

By the parity fact, the two cases cover all integers. ■ Another correct proof: 3n² + n + 14 = 2(n² + 7) + (n² + n), a sum of two even numbers.

</details>

**7.** Let a be an integer. Prove: a² + 4a + 5 is odd if and only if a is even.

<details>
<summary>Answer 7</summary>

**Proof.** (⇐) Suppose a is even, a = 2k for some integer k. Then a² + 4a + 5 = 4k² + 8k + 5 = 2(2k² + 4k + 2) + 1, which is odd. (⇒) We prove the contrapositive: if a is not even, then a² + 4a + 5 is not odd.

Suppose a is not even, so a = 2k + 1 for some integer k. Then a² + 4a + 5 = (4k² + 4k + 1) + (8k + 4) + 5 = 4k² + 12k + 10 = 2(2k² + 6k + 5), which is even and therefore not odd. Both directions are proved. ■

</details>

**8.** Decide whether each statement is true or false, then prove or disprove it.

(a) There is a real number x with x² < x.

(b) For all integers a, b, c with a ≠ 0, if a | bc, then a | b or a | c.

<details>
<summary>Answer 8</summary>

(a) True. Take x = 1/2: x² = 1/4 < 1/2.

(b) False. Take a = 6, b = 2, c = 3: bc = 6 and 6 | 6, but 6 ∤ 2 and 6 ∤ 3. (In Chapter 8 you will see that this implication is true if a is prime.)

</details>

### Challenging

**9.** Prove: for every real number x, |x - 3| + |x + 1| ≥ 4. For which values of x does equality hold?

<details>
<summary>Answer 9</summary>

Equality holds exactly for -1 ≤ x ≤ 3. **Proof.** Let x be a real number.

Case 1: x < -1. Then x - 3 < 0 and x + 1 < 0, so the sum is (3 - x) + (-x - 1) = 2 - 2x. Since x < -1, -2x > 2, so the sum is greater than 4.

Case 2: -1 ≤ x ≤ 3. Then x - 3 ≤ 0, so |x - 3| = 3 - x (also true when x - 3 = 0), and x + 1 ≥ 0, so |x + 1| = x + 1.

The sum is (3 - x) + (x + 1) = 4.

Case 3: x > 3. Then both expressions are positive and the sum is (x - 3) + (x + 1) = 2x - 2 > 6 - 2 = 4.

The three cases cover all real numbers, so |x - 3| + |x + 1| ≥ 4. ■ The cases also show that equality holds only in Case 2.

</details>

**10.** Let x and y be integers. Prove: x²(y + 3) is even if and only if x is even or y is odd.

<details>
<summary>Answer 10</summary>

**Proof.** (⇐) Case x even: x = 2a for some integer a, so x² = 2(2a²) is even, and x²(y + 3) = 2(2a²(y + 3)) is even.

Case y odd: y = 2b + 1 for some integer b, so y + 3 = 2(b + 2) is even, and x²(y + 3) = 2(x²(b + 2)) is even. (⇒) We prove the contrapositive.

By De Morgan and the parity fact, the negation of "x is even or y is odd" is "x is odd and y is even".

Suppose x is odd and y is even, y = 2b for some integer b. By Chapter 4, x² is odd, and y + 3 = 2(b + 1) + 1 is odd.

By Example B, the product of two odd numbers is odd, so x²(y + 3) is odd, and therefore not even. ■

</details>

**11.** Find the mistake in the following proof, then show that the proposition is false. An integer m is called a perfect square if m = t² for some integer t.

"Proposition. If m and n are odd integers, then mn is a perfect square. Proof. Suppose m and n are odd. Then m = 2k + 1 and n = 2k + 1 for some integer k. So mn = (2k + 1)², the square of the integer 2k + 1. ■"

<details>
<summary>Answer 11</summary>

The mistake: the same letter k is used for both m and n, so the proof quietly assumes m = n. It should be m = 2k + 1 and n = 2l + 1, where k and l may be different.

The proposition is false: m = 1 and n = 3 are odd, but mn = 3 is not a perfect square, because t² is 0 (for t = 0), 1 (for t = ±1), or at least 4 (for |t| ≥ 2).

</details>

**12.** (Programming) Write a Python program that finds the smallest natural number that can be written as a³ + b³ with 1 ≤ a ≤ b in two different ways.

Explain why trying a and b up to 12 is enough to be sure that no number smaller than 1,729 has this property, and why this check by program is valid as a proof, while checking 41 values of n² - n + 41 is not.

<details>
<summary>Answer 12</summary>

The answer is 1,729 = 1³ + 12³ = 9³ + 10³. Sample program:

```python
ways = {}
for a in range(1, 13):
    for b in range(a, 13):
        m = a**3 + b**3
        ways.setdefault(m, []).append((a, b))
two_ways = sorted(m for m in ways if len(ways[m]) >= 2)
print(two_ways[0], ways[two_ways[0]])       # 1729 [(1, 12), (9, 10)]
```

The reason for the limit 12: if a³ + b³ ≤ 1,729 with a ≥ 1, then b³ ≤ 1,728 = 12³, so b ≤ 12 and also a ≤ b ≤ 12.

So every way of writing a number no larger than 1,729 has been tried, and the program shows that among those numbers only 1,729 has two ways. This is an exhaustive check of finitely many cases, so it is valid as a proof.

The statement about n² - n + 41 involves infinitely many n, so 41 checks are not enough (and it does fail at n = 41).

</details>

### Mixed review

**13.** (Chapter 2) Write the negation of "for every integer n, if n² is even, then n is even" without using the words "it is not true that". Which one is true, the statement or its negation?

<details>
<summary>Answer 13</summary>

The negation: "there is an integer n such that n² is even and n is odd". The original statement is true (proved in this chapter), so its negation is false.

</details>

**14.** (Chapter 4) Let a, b, and c be integers with a ≠ 0. Prove directly: if a | b and a | c, then a² | bc.

<details>
<summary>Answer 14</summary>

**Proof.** Suppose a | b and a | c. Then b = ad and c = ae for some integers d and e. Hence bc = (ad)(ae) = a²(de), and de is an integer because ℤ is closed under multiplication.

Since a ≠ 0, also a² ≠ 0. So bc = a² × (de) with de ∈ ℤ, and therefore a² | bc. ■ Compare this with Example 2 of Chapter 4: a² | (b + c) is not always true.

For example, a = 2, b = 2, c = 4 give b + c = 6, but 4 ∤ 6.

</details>

## Further reading

- [Book of Proof, 3rd edition, Hammack](https://www.people.vcu.edu/~rhammack/BookOfProof/indexRED.html): Chapter 5 (Contrapositive Proof), Chapter 7 (Proving Non-Conditional Statements), Chapter 9 (Disproof).
- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Sections 1.6 and 1.7.
- Extra practice: do the exercises in the matching chapters of Book of Proof. Answers to some of them are at the back of the book.

---

[← Chapter 4](04-direct-proof.md) · [All chapters](README.md) · [Chapter 6 →](06-proof-by-contradiction.md)
