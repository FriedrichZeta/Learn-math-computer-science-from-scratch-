# Chapter 4. Direct proof

[← Chapter 3](03-sets.md) · [All chapters](README.md) · [Chapter 5 →](05-contrapositive-proof-by-cases-and-if-and-only-if-statements.md)

> [!NOTE]
> This chapter is your first step from calculating to proving. After it, you will be able to use the formal definitions of even, odd, divisibility, prime, and rational, and write direct proofs of statements of the form "if P, then Q".
>
> You will also be able to prove that one set is contained in another, or that two sets are equal.
>
> **Prerequisites:** Chapter 1 (implications and when they are true), Chapter 2 (quantifiers, "for some" and "for every", universally quantified implications), and Chapter 3 (subsets, set equality, set operations). From Stage 0: algebra, the distributive property, and factoring.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Vocabulary: theorems, proofs, and friends](#vocabulary-theorems-proofs-and-friends)
  - [What you may use without proof](#what-you-may-use-without-proof)
  - [Formal definitions](#formal-definitions)
  - [The structure of a direct proof](#the-structure-of-a-direct-proof)
  - [Working backward on scratch paper](#working-backward-on-scratch-paper)
  - [Proving statements about sets](#proving-statements-about-sets)
  - [Proof-writing style](#proof-writing-style)
  - [Reading proofs with self-explanation](#reading-proofs-with-self-explanation)
- [Worked examples](#worked-examples)
  - [Example 1: Divisibility is transitive](#example-1-divisibility-is-transitive)
  - [Example 2: Linear combinations](#example-2-linear-combinations)
  - [Example 3: Proving a subset statement](#example-3-proving-a-subset-statement)
  - [Example 4: Proving that two sets are equal in two directions](#example-4-proving-that-two-sets-are-equal-in-two-directions)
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

Calculate 1 + 3 = 4, 5 + 7 = 12, and 9 + 11 = 20. Is the sum of two odd numbers always even?

Even a thousand examples say nothing certain about example one thousand and one, because there are infinitely many odd numbers. A **proof** is an argument that guarantees that a statement is true in all cases at once, without checking them one by one.

In programming, testing checks a limited number of inputs, while a proof covers all inputs. The two complement each other. ML papers are full of statements like "this algorithm converges" or "the error is at most this much", complete with proofs.

Most everyday ML work does not involve writing proofs, but to understand why a method works, and when it fails, you need to be able to read them.

## Core concepts

### Vocabulary: theorems, proofs, and friends

Math books put a label on every statement they prove. The label shows the role of the statement, not how true it is.

- **Theorem**: a statement that has been proved true, usually an important one.
- **Proposition**: a less important theorem. In Chapter 1, the word "proposition" meant a statement that is either true or false. The MCS book uses *proposition* for both meanings (*Book of Proof* calls the first meaning a *statement*), and context tells them apart.
- **Lemma**: a small theorem used to prove another theorem.
- **Corollary**: a statement that follows immediately from a theorem that was just proved.
- **Definition**: an agreement about what a term means. A definition is not proved, but it must be used exactly as written.
- **Axiom**: a basic statement accepted as true without proof, as a starting point.
- **Conjecture**: a statement believed to be true but not yet proved. An example is Goldbach's conjecture: every even number greater than 2 is the sum of two primes.

A proof is made of steps. Each step must follow from a definition, from a fact you are allowed to use, or from an earlier step.

### What you may use without proof

We will not prove Stage 0 algebra again. You may use the commutative, associative, and distributive properties, the sign rules, and factoring directly. The same goes for the fact that the product of two nonzero numbers is nonzero.

One fact appears in almost every proof in this chapter: the integers are **closed** under addition, subtraction, and multiplication. This means that if a, b ∈ ℤ, then a + b, a - b, and ab are also integers.

The integers are not closed under division, because 1 and 2 are integers but 1/2 is not.

### Formal definitions

The number 6 can be written as 2 × 3, and 7 can be written as 2 × 3 + 1. This pattern is what we turn into a definition.

> **Definition (even and odd).** An integer n is **even** if n = 2k for some k ∈ ℤ. An integer n is **odd** if n = 2k + 1 for some k ∈ ℤ.

So 0 = 2 × 0 is even, -6 = 2 × (-3) is even, and -7 = 2 × (-4) + 1 is odd. The words "for some" are the quantifier ∃ from Chapter 2: n is even means ∃k ∈ ℤ (n = 2k).

Whether an integer is even or odd is called its **parity**, and two integers have the same parity if both are even or both are odd.

For now, you may accept the fact that every integer is even or odd, and never both. The proof uses the division algorithm in Chapter 8.

Figure 4.1 gives the intuition. An even number is a group of dots that can be paired up completely, while an odd number always leaves one dot over.

![Figure 4.1](images/ch04-even-odd.png)

*Figure 4.1. Even means the dots pair up completely; two odd numbers contribute two leftover dots that form one new pair.*

> **Definition (divisibility).** Let a and b be integers with a ≠ 0. We say that a **divides** b, written a | b, if b = ac for some c ∈ ℤ.
>
> In this case a is called a **divisor** of b, and b is a **multiple** of a. If a does not divide b, we write a ∤ b.

For example, 3 | 12 because 12 = 3 × 4, and -3 | 12 because 12 = (-3) × (-4). Also, 5 | 0 because 0 = 5 × 0.

On the other hand, 4 ∤ 10, because 10 = 4c forces c = 2.5, which is not an integer.

Notice that a | b is a statement (true or false), while a/b is a number. The statement "n is even" means the same as 2 | n.

> **Definition (prime and composite).** An integer p is **prime** if p > 1 and its only positive divisors are 1 and p. An integer n is **composite** if n = ab for some integers a > 1 and b > 1.

The primes below 30 are 2, 3, 5, 7, 11, 13, 17, 19, 23, and 29. The number 2 is the only even prime. The number 1 is neither prime nor composite, while 15 = 3 × 5 is composite.

> **Definition (rational).** A real number x is **rational** if x = a/b for some a, b ∈ ℤ with b ≠ 0. A real number that is not rational is called **irrational**.

This definition matches ℚ from Chapter 3. For example, 0.75 = 3/4 and -5 = -5/1 are rational, while √2 is irrational (proved in Chapter 6).

### The structure of a direct proof

Most theorems have the form ∀x (P(x) ⇒ Q(x)), as in Chapter 2. A **direct proof** takes an arbitrary x, assumes that P(x) is true, and then derives Q(x) step by step.

The word "arbitrary" means that we do not pick a particular number, so whatever we derive holds for every x that satisfies P(x).

Why is this method valid? From Chapter 1, the implication P ⇒ Q is false only when P is true and Q is false.

A direct proof shows that whenever P is true, Q is also true, so the one dangerous row of the truth table (P is T, Q is F) never happens.

If P is false, the implication is automatically true, so there is no need to check that case.

**Template for a direct proof.** To prove "If P, then Q", write: *Suppose P. [Unpack P using the definitions.] [Work with algebra, and give the reason for each important step.] [Recognize the form that the definition of Q asks for.] Therefore Q.* ■

Here are two special templates that you will copy often:

- *Suppose n is an odd integer. Then n = 2k + 1 for some integer k. ... So [expression] = 2m + 1 with m = ..., and m is an integer because ℤ is closed under the operations used. Hence [expression] is odd.*
- *Suppose a | b. Then b = ac for some integer c. ... So [expression] = a × (...), and (...) is an integer. Hence a | [expression].*

Here is the first example, in full. Figure 4.2 shows its flow.

> **Proposition.** If m and n are odd integers, then m + n is even.

**Proof.** Suppose m and n are odd integers. By the definition of odd, m = 2j + 1 and n = 2k + 1 for some integers j and k. Then m + n = (2j + 1) + (2k + 1) = 2j + 2k + 2 = 2(j + k + 1).

Since ℤ is closed under addition, c = j + k + 1 is an integer. So m + n = 2c with c ∈ ℤ, and therefore m + n is even by the definition of even. ■

Notice that we use two different letters, j and k. Using the same letter would quietly force m = n.

![Figure 4.2](images/ch04-proof-flow.png)

*Figure 4.2. A direct proof moves forward from the hypothesis to the conclusion; on scratch paper you may think backward from the goal.*

### Working backward on scratch paper

Sometimes the first step is hard to see. Work on scratch paper first, from both ends at once. Suppose we want to prove that if n is odd, then n² is odd.

1. Write the goal: we need n² = 2m + 1 for some integer m.
2. Write what is known: n = 2k + 1 for some integer k.
3. Connect them: n² = (2k + 1)² = 4k² + 4k + 1. To get the form 2m + 1, factor 2 out of the first two terms: 4k² + 4k + 1 = 2(2k² + 2k) + 1.
4. Find m: m = 2k² + 2k, which is an integer because ℤ is closed.

Scratch paper may be messy and may run backward. The proof you hand in is written forward, from the hypothesis to the conclusion.

> **Proposition.** If n is an odd integer, then n² is odd.

**Proof.** Suppose n is an odd integer. Then n = 2k + 1 for some integer k. Hence n² = (2k + 1)² = 4k² + 4k + 1 = 2(2k² + 2k) + 1.

The number m = 2k² + 2k is an integer because ℤ is closed under multiplication and addition. So n² = 2m + 1 with m ∈ ℤ, and therefore n² is odd. ■

A program can help you test a conjecture before you prove it. The following program checks one million pairs of odd numbers.

```python
odds = range(-999, 1000, 2)
print(len(odds))                                           # 1000
print(all((m + n) % 2 == 0 for m in odds for n in odds))   # True
```

One million pairs is still only a tiny part of infinitely many pairs. A program is good for finding counterexamples or catching calculation mistakes, but only a proof covers all cases.

### Proving statements about sets

In Chapter 3, A ⊆ B means ∀x (x ∈ A ⇒ x ∈ B). This is a universally quantified implication, so a direct proof fits it well.

**Template for proving A ⊆ B.** *Let x ∈ A be arbitrary. [Unpack what x ∈ A means, using the definition of A.] ... [Show that x meets the membership condition of B.] So x ∈ B. Since x was an arbitrary element of A, A ⊆ B.* ■

**Template for proving A = B.** Prove two things separately: A ⊆ B, then B ⊆ A. By Chapter 3, together they mean A = B.

The chain of equivalences from Chapter 3 is a shortcut that works only if every step holds in both directions. Proving the two subset statements separately is more general.

A proof of ⊆ is also useful on its own, for example when only one direction is true, as in Example 3.

### Proof-writing style

A proof is a piece of writing for humans to read, not a row of formulas. Follow these rules.

- Write complete sentences. A formula is part of a sentence, and it ends with a period when the sentence is finished.
- Introduce every new variable along with its type, for example "for some integer k".
- Use different letters for numbers that may be different.
- Do not start from the conclusion. Scratch paper may run backward, but the proof is written forward.
- Keep "for some" and "for every" apart. The sentence "n = 2k + 1 for some k" refers to one particular k, while "for every k" means all k at once.
- Give the reason for each important step (a definition, closure, algebra), and avoid the word "clearly" for steps that are not clear.

### Reading proofs with self-explanation

Reading a proof is different from reading a story. The **self-explanation** technique asks you to stop at every sentence and ask: "Why is this sentence true? Which definition or sentence does it follow from? Why did the author choose this step?"

Education research has found that learners who explain things to themselves this way understand better than those who only reread. That is why each example proof below is followed by a self-explanation exercise.

## Worked examples

### Example 1: Divisibility is transitive

Check with numbers first: 3 | 6 and 6 | 24, and indeed 3 | 24.

> **Proposition.** Let a, b, and c be integers with a ≠ 0 and b ≠ 0. If a | b and b | c, then a | c.

**Proof.** Suppose a | b and b | c. By the definition of divisibility, b = ad for some integer d, and c = be for some integer e. Substitute b = ad into the second equation: c = (ad)e = a(de), by the associative property.

Since ℤ is closed under multiplication, de is an integer. So c = a × (de) with de ∈ ℤ and a ≠ 0, and therefore a | c. ■

**Self-explanation.**

(1) Why does the proof use two letters, d and e, instead of one?  
(2) Why does it need to say that de is an integer?  
(3) How do we know that the condition a ≠ 0 in the definition of a | c is met?

<details>
<summary>Answer: the self-explanation question</summary>

(1) Because the factor in b = ad and the factor in c = be may be different; using one letter would quietly assume that they are equal.

(2) Because the definition of a | c asks for c = a × (an integer), so we must make sure that de is an element of ℤ.

(3) From the hypothesis of the proposition, which states a ≠ 0.

</details>

### Example 2: Linear combinations

Check first: 4 | 8 and 4 | 12, and with x = 5, y = -3 we get 8 × 5 + 12 × (-3) = 4, which is indeed divisible by 4.

> **Proposition.** Let a, b, and c be integers with a ≠ 0. If a | b and a | c, then a | (bx + cy) for all integers x and y.

**Proof.** Suppose a | b and a | c, and let x and y be arbitrary integers. By definition, b = ad and c = ae for some integers d and e. Then bx + cy = adx + aey = a(dx + ey), by the distributive property.

Since ℤ is closed under multiplication and addition, dx + ey is an integer. So a | (bx + cy). ■

> **Corollary.** With a, b, and c as above, if a | b and a | c, then a | (b + c) and a | (b - c). Take x = y = 1 for the first, and x = 1, y = -1 for the second.

**Self-explanation.**

(1) Why is dx + ey an integer?

(2) Why does the proof not choose particular values of x and y, even though the statement says "for all integers x and y"?

(3) Why is the result about b - c called a corollary and not a new theorem?

<details>
<summary>Answer: the self-explanation question</summary>

(1) Because d, e, x, and y are integers, and ℤ is closed under multiplication and addition.

(2) Because x and y are arbitrary; whatever we derive without choosing their values holds for all x and y. Choosing particular values would prove only one case.

(3) Because the result comes directly from the proposition by choosing x = 1 and y = -1, with no new argument.

</details>

### Example 3: Proving a subset statement

> **Proposition.** {n ∈ ℤ : 6 | n} ⊆ {n ∈ ℤ : 2 | n}.

**Proof.** Let A = {n ∈ ℤ : 6 | n} and B = {n ∈ ℤ : 2 | n}.

Let x ∈ A be arbitrary. Then x is an integer and 6 | x, so x = 6c for some integer c. Hence x = 2(3c), and 3c is an integer because ℤ is closed under multiplication. So 2 | x, and therefore x ∈ B. Since x was an arbitrary element of A, A ⊆ B. ■

The two sets are not equal. The number 2 is an element of B but not of A, because 2 = 6c forces c = 1/3. So A ⊊ B, and the reverse direction, B ⊆ A, is false.

**Self-explanation.**

(1) Why does the proof begin with "let x ∈ A be arbitrary" and not with an example such as x = 12?

(2) Why do we write 6c as 2(3c)? What form are we looking for?

(3) Why is one number, namely 2, enough to show that B ⊈ A?

<details>
<summary>Answer: the self-explanation question</summary>

(1) Because A ⊆ B means that every element of A is in B; the example x = 12 checks only one element, while an arbitrary x stands for all of them.

(2) Because the definition of 2 | x asks for the form x = 2 × (an integer), so we factor out a 2.

(3) Because B ⊆ A is a ∀ statement, and one counterexample is enough to disprove a ∀ statement (Chapter 2).

</details>

### Example 4: Proving that two sets are equal in two directions

> **Proposition.** For all sets A, B, and C, A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C).

**Proof.** We prove two directions. First, A ∩ (B ∪ C) ⊆ (A ∩ B) ∪ (A ∩ C). Let x ∈ A ∩ (B ∪ C) be arbitrary.

By the definition of intersection, x ∈ A and x ∈ B ∪ C, so x ∈ B or x ∈ C. If x ∈ B, then x ∈ A ∩ B because x ∈ A. If x ∈ C, then x ∈ A ∩ C for the same reason.

In either case, x ∈ (A ∩ B) ∪ (A ∩ C) by the definition of union.

Second, (A ∩ B) ∪ (A ∩ C) ⊆ A ∩ (B ∪ C).

Let x ∈ (A ∩ B) ∪ (A ∩ C) be arbitrary, so x ∈ A ∩ B or x ∈ A ∩ C. If x ∈ A ∩ B, then x ∈ A and x ∈ B; since x ∈ B, also x ∈ B ∪ C, and therefore x ∈ A ∩ (B ∪ C).

If x ∈ A ∩ C, then in the same way x ∈ A and x ∈ B ∪ C, and therefore x ∈ A ∩ (B ∪ C).

Since both directions are proved, A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C). ■

Splitting a proof into several possibilities like this is covered in more detail in Chapter 5, under the name proof by cases.

**Self-explanation.**

(1) Why is the proof split into two parts?  
(2) Why may we conclude x ∈ B ∪ C from x ∈ B?  
(3) Why must both possibilities, x ∈ B and x ∈ C, be checked, and not just one of them?

<details>
<summary>Answer: the self-explanation question</summary>

(1) Because A = B means A ⊆ B and B ⊆ A, and each direction needs its own proof.

(2) Because, by the definition of union, x ∈ B ∪ C only requires x ∈ B or x ∈ C, and x ∈ B already satisfies it.

(3) Because all we know is "x ∈ B or x ∈ C", without knowing which one; the argument must work in every possible case.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

> **Proposition.** If n is an even integer, then 3n + 7 is odd.

**Proof.** Suppose n is an integer that is \_\_\_. Then n = \_\_\_ for some integer k. Hence 3n + 7 = \_\_\_ = 2(\_\_\_) + 1.

Since ℤ is closed under \_\_\_ and \_\_\_, the number m inside the parentheses is an integer. So 3n + 7 = 2m + 1, and therefore 3n + 7 is \_\_\_ by definition. ■

<details>
<summary>Answer: the blanks in Example A</summary>

In order: even; 2k; 6k + 7; 3k + 3; multiplication; addition; odd. Check: 2(3k + 3) + 1 = 6k + 7.

</details>

### Example B

> **Proposition.** If x and y are rational numbers, then x + y is rational.

**Proof.** Suppose x and y are rational. By definition, x = a/b and y = c/d for some integers a, b, c, d with b ≠ 0 and d ≠ 0. Then x + y = a/b + c/d = (\_\_\_)/(\_\_\_).

The numerator ad + bc is an integer because \_\_\_. The denominator bd is an integer, and bd ≠ 0 because \_\_\_. So x + y can be written as a quotient of two integers with a nonzero denominator, and therefore x + y is \_\_\_. ■

<details>
<summary>Answer: the blanks in Example B</summary>

In order: ad + bc; bd; ℤ is closed under multiplication and addition; b ≠ 0 and d ≠ 0 (the product of two nonzero numbers is nonzero); rational.

</details>

## Common mistakes

**Treating examples as a proof.**

❌ **Wrong:** "3 + 5 = 8, 7 + 9 = 16, 11 + 13 = 24, so the sum of two odd numbers is always even." Examples check only particular cases, but the statement is about all odd numbers.

✅ **Right:** write a proof with arbitrary m = 2j + 1 and n = 2k + 1. Remember from Chapter 2: one counterexample is enough to disprove a ∀ statement, but matching examples are never enough to prove it.

**The same letter for different numbers.**

❌ **Wrong:** "m and n are odd, so m = 2k + 1 and n = 2k + 1." This quietly assumes m = n, so only that case is proved.

✅ **Right:** m = 2j + 1 and n = 2k + 1 for some integers j and k.

**Starting from the conclusion.**

❌ **Wrong:** "To prove that m + n is even, let m + n = 2c. Since m and n are odd, this is possible, so it is proved." This argument assumes the very thing it is supposed to prove.

✅ **Right:** start from the hypothesis (m and n are odd) and derive the form 2c, as in Core concepts.

**Forgetting to check that the factor is an integer.**

❌ **Wrong:** "Every integer n is even, because n = 2 × (n/2)." The definition of even asks for an integer factor, and n/2 need not be an integer; for n = 7, n/2 = 3.5.

✅ **Right:** that statement really is false, because 7 is odd; in every proof, show why the factor is an element of ℤ.

**Confusing a | b with a/b.**

❌ **Wrong:** "3 | 12 = 4", or "12 | 3 because 12/3 = 4". The notation a | b is a statement, not a quotient, and the order matters.

✅ **Right:** 3 | 12 is true because 12 = 3 × 4, while 12 | 3 is false because 3 = 12c forces c = 1/4.

**"For every" in place of "for some".**

❌ **Wrong:** "Since n is odd, n = 2k + 1 for every integer k." That sentence says that n equals 1, 3, 5, ... all at once, which is impossible.

✅ **Right:** "n = 2k + 1 for some integer k."

## Recall check

Answer without looking, then check against the sections above.

- Write the definitions of even, odd, a | b, prime, composite, and rational.
- Write the template for a direct proof of "If P, then Q".
- How do you prove A ⊆ B? How do you prove A = B?
- What is the difference between a theorem, a lemma, and a corollary?
- Why does a direct proof not need to check what happens when P is false?
- What are the three self-explanation questions to ask when you read a sentence in a proof?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Show each of these from the definition.

(a) -17 is odd.  
(b) 0 is even.  
(c) 4n + 6 is even for every integer n.

<details>
<summary>Answer 1</summary>

(a) -17 = 2 × (-9) + 1 with -9 ∈ ℤ, so -17 is odd.

(b) 0 = 2 × 0 with 0 ∈ ℤ, so 0 is even.

(c) Let n be an arbitrary integer. Then 4n + 6 = 2(2n + 3), and 2n + 3 is an integer because ℤ is closed under multiplication and addition, so 4n + 6 is even.

</details>

**2.** Decide whether each statement is true or false, with a reason based on the definition.

(a) 7 | 91.  
(b) 6 | 27.  
(c) -4 | 28.  
(d) 9 | 0.  
(e) 12 | 4.

<details>
<summary>Answer 2</summary>

(a) True, because 91 = 7 × 13.  
(b) False, because 27 = 6c forces c = 4.5 ∉ ℤ.  
(c) True, because 28 = (-4) × (-7).  
(d) True, because 0 = 9 × 0.  
(e) False, because 4 = 12c forces c = 1/3 ∉ ℤ.

</details>

**3.** Classify each number as prime, composite, or neither: 1, 2, 51, 53, 91.

<details>
<summary>Answer 3</summary>

The number 1 is neither, because prime and composite numbers must be greater than 1. The numbers 2 and 53 are prime. The numbers 51 = 3 × 17 and 91 = 7 × 13 are composite.

</details>

**4.** Show that each of these numbers is rational by writing it as a/b:

(a) 0.75.  
(b) -5.  
(c) 1.2.  
(d) -2.5.

<details>
<summary>Answer 4</summary>

(a) 0.75 = 3/4.  
(b) -5 = -5/1.  
(c) 1.2 = 6/5.  
(d) -2.5 = -5/2. Every numerator and denominator is an integer, and every denominator is nonzero.

</details>

### Medium

**5.** Prove that the sum of two even integers is even.

<details>
<summary>Answer 5</summary>

**Proof.** Suppose m and n are even integers. Then m = 2j and n = 2k for some integers j and k. Hence m + n = 2j + 2k = 2(j + k), and j + k is an integer because ℤ is closed under addition. So m + n is even. ■

</details>

**6.** Prove: if n is an odd integer, then 5n + 3 is even.

<details>
<summary>Answer 6</summary>

**Proof.** Suppose n is an odd integer. Then n = 2k + 1 for some integer k. Hence 5n + 3 = 10k + 5 + 3 = 10k + 8 = 2(5k + 4), and 5k + 4 is an integer because ℤ is closed under multiplication and addition. So 5n + 3 is even. ■

</details>

**7.** Let a and b be integers with a ≠ 0. Prove: if a | b, then a² | b².

<details>
<summary>Answer 7</summary>

**Proof.** Suppose a | b. Then b = ac for some integer c. Hence b² = (ac)² = a²c², and c² is an integer because ℤ is closed under multiplication.

Since a ≠ 0, also a² ≠ 0. So b² = a² × c² with c² ∈ ℤ, and therefore a² | b². ■

</details>

**8.** Prove: if x is a rational number and x ≠ 0, then 1/x is rational.

<details>
<summary>Answer 8</summary>

**Proof.** Suppose x is rational and x ≠ 0. Then x = a/b for some integers a and b with b ≠ 0.

If a = 0, then x = 0, but x ≠ 0; so a ≠ 0. Hence 1/x = b/a, where b and a are integers and the denominator a ≠ 0. So 1/x is rational. ■

</details>

### Challenging

**9.** Prove: if n is an integer with n ≥ 3, then n² - 1 is composite. Why is the condition n ≥ 3 needed?

<details>
<summary>Answer 9</summary>

**Proof.** Suppose n is an integer with n ≥ 3. Then n² - 1 = (n - 1)(n + 1). Both factors are integers because ℤ is closed under subtraction and addition.

Since n ≥ 3, we have n - 1 ≥ 2 > 1 and n + 1 ≥ 4 > 1. So n² - 1 is a product of two integers that are each greater than 1, and therefore n² - 1 is composite. ■

The condition n ≥ 3 is needed because for n = 2 the factor n - 1 = 1, and indeed 2² - 1 = 3 is prime.

</details>

**10.** Let A, B, and C be sets. Prove: if A ⊆ B and B ⊆ C, then A ⊆ C.

<details>
<summary>Answer 10</summary>

**Proof.** Suppose A ⊆ B and B ⊆ C. Let x ∈ A be arbitrary. Since A ⊆ B, x ∈ B. Since B ⊆ C, x ∈ C. Since x was an arbitrary element of A, A ⊆ C. ■

</details>

**11.** Find the mistake in the following "theorem" and "proof", then give a counterexample.

"Theorem: if m and n are even, then 4 | (m + n). Proof: since m and n are even, m = 2k and n = 2k, so m + n = 4k, and therefore 4 | (m + n). ■"

<details>
<summary>Answer 11</summary>

The mistake: the proof uses the same letter k for both m and n, so it quietly assumes m = n.

The correct form is m = 2j and n = 2k, which gives m + n = 2(j + k), and this only guarantees that m + n is even.

Counterexample: m = 2 and n = 4 are even, but m + n = 6 and 4 ∤ 6, because 6 = 4c forces c = 1.5. So the "theorem" is false.

</details>

**12.** A friend runs `all((n*n - 1) % 4 == 0 for n in range(-1001, 1002, 2))` in Python and gets `True`.

(a) Is this a proof that 4 | (n² - 1) for every odd integer n? Explain.  
(b) Prove the statement.

<details>
<summary>Answer 12</summary>

(a) No. The program checks only the 1,002 odd numbers from -1001 to 1001, but there are infinitely many odd numbers. The result `True` only makes the conjecture plausible.

(b) **Proof.** Suppose n is an odd integer. Then n = 2k + 1 for some integer k. Hence n² - 1 = 4k² + 4k + 1 - 1 = 4(k² + k), and k² + k is an integer because ℤ is closed under multiplication and addition. So 4 | (n² - 1). ■

</details>

### Mixed review

**13.** (Chapter 3) Given A = {1, 2, 3} and B = {2, 3, 4}, find (a) (A ∪ B) - (A ∩ B), (b) |𝒫(A ∩ B)|, and (c) |A × B|.

<details>
<summary>Answer 13</summary>

(a) A ∪ B = {1, 2, 3, 4} and A ∩ B = {2, 3}, so (A ∪ B) - (A ∩ B) = {1, 4}.

(b) |A ∩ B| = 2, so |𝒫(A ∩ B)| = 2² = 4.

(c) |A × B| = 3 × 3 = 9.

</details>

**14.** (Chapter 2) Write the negation of "For every integer n, if n is even then n² is even" in symbols and in words, without a ¬ sign in front of an implication.

<details>
<summary>Answer 14</summary>

In symbols: ∃n ∈ ℤ (n is even ∧ n² is not even). In words: "There is an integer n that is even but whose square n² is not even." The steps: the negation of ∀ becomes ∃ (Chapter 2), then ¬(P ⇒ Q) ≡ P ∧ ¬Q (Chapter 1).

</details>

## Further reading

- [Book of Proof, 3rd edition, Hammack](https://www.people.vcu.edu/~rhammack/BookOfProof/indexRED.html): Chapter 4 (Direct Proof) and Chapter 8 (Proofs Involving Sets).
- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Sections 1.3 to 1.5.
- [MIT 6.1200J, list of readings by lecture](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/): lecture 1.
- Extra practice: do the exercises in the matching chapters of Book of Proof. Answers to some of them are at the back of the book.

---

[← Chapter 3](03-sets.md) · [All chapters](README.md) · [Chapter 5 →](05-contrapositive-proof-by-cases-and-if-and-only-if-statements.md)
