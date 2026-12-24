# Chapter 6. Proof by contradiction

[← Chapter 5](05-contrapositive-proof-by-cases-and-if-and-only-if-statements.md) · [All chapters](README.md) · [Chapter 7 →](07-mathematical-induction.md)

> [!NOTE]
> This chapter teaches a very powerful technique: assume the opposite of what you want to prove, then show that this assumption leads to something impossible.
>
> With it you will prove two very famous classic theorems: √2 is irrational, and there are infinitely many primes. You will also learn how to prove that there is exactly one of something.
>
> **Prerequisites:** Chapter 1 (negation, contradiction, ¬(P ⇒ Q) ≡ P ∧ ¬Q), Chapter 2 (negating quantifiers), Chapter 4 (definitions of even, odd, a | b, prime, rational, and the property "if a | b and a | c, then a | (bx + cy)"), and Chapter 5 (the parity fact, "if n² is even, then n is even", proof by contrapositive).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [The basic idea](#the-basic-idea)
  - [When to use contradiction](#when-to-use-contradiction)
  - [Contradiction for implications](#contradiction-for-implications)
  - [Comparison with the contrapositive](#comparison-with-the-contrapositive)
  - [Uniqueness proofs](#uniqueness-proofs)
- [Worked examples](#worked-examples)
  - [Example 1: An equation with no integer solutions](#example-1-an-equation-with-no-integer-solutions)
  - [Example 2: Contradiction for an implication](#example-2-contradiction-for-an-implication)
  - [Example 3: √2 is irrational](#example-3-2-is-irrational)
  - [Example 4: There are infinitely many primes](#example-4-there-are-infinitely-many-primes)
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

Detectives reason by contradiction: "Suppose A is the culprit. Then at 9:00 p.m. A was in the warehouse. But at 9:00 p.m. a camera recorded A at the station. That is impossible, so A is not the culprit."

Mathematicians use the same pattern to prove that something is impossible, does not exist, or never happens.

In computer science, there is a famous proof that no program can decide, for an arbitrary program and its input, whether that program eventually stops (the *halting problem*). That proof uses contradiction.

In ML, the proof that a strictly convex *loss function* has at most one minimum point is also usually written by contradiction: suppose there are two minimum points, then show that there is a point that is lower still.

You do not need to understand those two proofs now, but you will recognize the pattern.

## Core concepts

### The basic idea

In Chapter 4 and Chapter 5 we accepted the parity fact, including the part that no integer is both even and odd. How do we prove that part?

The statement has the form "there is no ...", so it is not clear where to start. The trick: suppose there is one, then see what follows.

> **Proposition.** No integer is both even and odd.

**Proof.** Suppose, for contradiction, that there is an integer n that is both even and odd. Then n = 2a and n = 2b + 1 for some integers a and b. So 2a = 2b + 1, which gives 2(a - b) = 1 and a - b = 1/2.

But a - b is an integer, because the integers are closed under subtraction, while 1/2 is not an integer because 0 < 1/2 < 1. This is a contradiction. Therefore no integer is both even and odd. ■

The other part of the parity fact, that every integer is even or odd, we still accept for now; its proof uses the division algorithm in Chapter 8.

Recall from Chapter 1 that a contradiction is a statement that is always false. Its basic form is C ∧ ¬C: a statement C together with its negation. In the proof above, C is "a - b is an integer".

> **Definition (proof by contradiction).** To prove P with a **proof by contradiction**, suppose ¬P, then use valid steps to derive a contradiction C ∧ ¬C. Since ¬P leads to something impossible, ¬P is false, and therefore P is true. The Latin name is *reductio ad absurdum*.

The logical basis is visible in the following truth table: the last column is exactly the same as the P column, so (¬P ⇒ (C ∧ ¬C)) ≡ P.

| P | C | ¬P | C ∧ ¬C | ¬P ⇒ (C ∧ ¬C) |
|---|---|---|---|---|
| T | T | F | F | T |
| T | F | F | F | T |
| F | T | T | F | F |
| F | F | T | F | F |

Here is a template you can copy: "Suppose, for contradiction, that [¬P]. Then [unpack using the definitions] ... So C. But [reason] also ¬C. This is a contradiction, so P is true." Figure 6.1 summarizes the flow.

![Figure 6.1](images/ch06-contradiction-flow.png)

*Figure 6.1. The flow of a proof by contradiction: the assumption ¬P is carried through valid steps until both C and ¬C appear.*

You do not need to know C from the start. Often C is a fact you already know (1 is odd, x² ≥ 0) or a part of the assumption itself (for example "r is the smallest").

### When to use contradiction

Contradiction fits best when P is a negative statement: "there is no ...", "irrational" (not rational), "infinite" (not finite), "≠". Its negation is then positive and gives you a concrete object to work with: an equation, a fraction a/b, or a list.

Example: 1/2, 1/10, and 1/1,000,000 are all positive rational numbers, and there is always a smaller one, namely half of it (Figure 6.2). We prove that there is no smallest one.

![Figure 6.2](images/ch06-smallest-rational.png)

*Figure 6.2. If r is assumed to be the smallest positive rational number, then r/2 is rational, positive, and smaller than r.*

> **Proposition.** There is no smallest positive rational number.

**Proof.** Suppose, for contradiction, that there is a smallest positive rational number, and call it r. Since r is rational, r = a/b for some integers a and b with b ≠ 0.

Consider s = r/2 = a/(2b). Since a and 2b are integers and 2b ≠ 0, s is rational.

Since r > 0, we have s > 0, and r - s = r/2 > 0, so s < r. Then s is a positive rational number smaller than r, which contradicts the assumption that r is the smallest. ■

### Contradiction for implications

Many theorems have the form P ⇒ Q. From Chapter 1, ¬(P ⇒ Q) ≡ P ∧ ¬Q. So to prove P ⇒ Q by contradiction, you suppose **both P and ¬Q**, then look for a contradiction.

If the statement has a quantifier, "for every x, if P(x) then Q(x)", its negation by Chapter 2 is "there is an x such that P(x) and ¬Q(x)". Example 2 below uses this pattern.

### Comparison with the contrapositive

| Technique | What you assume | What you aim for |
|---|---|---|
| Direct | P | Q |
| Contrapositive | ¬Q | ¬P |
| Contradiction | P and ¬Q | any contradiction |

Contradiction gives you more to work with (P and ¬Q), but the goal is vague. The contrapositive has a clear goal, namely ¬P. Look at "if n² is even, then n is even" by contradiction: suppose n² is even and n is odd.

By Chapter 4, n² is odd, so n² is both even and odd, which is impossible. This proof is correct, but it is really a repackaged proof by contrapositive: from ¬Q we get ¬P, and then we make it collide with P.

> [!TIP]
> Practical advice: try a direct proof first, then the contrapositive. Use contradiction when the conclusion is negative, or when ¬P does not give you a clear target. If your proof by contradiction ends with "so ¬P, but P", rewrite it as a proof by contrapositive to make it cleaner.

### Uniqueness proofs

From Chapter 2, ∃!x P(x) means "there is exactly one x with P(x)". The proof always has two parts. The **existence** part: show that there is an x that satisfies the condition.

The **uniqueness** part: suppose x and y both satisfy it, then show x = y. The second part can also be written by contradiction: suppose there are two different ones, then find a contradiction.

> **Proposition.** There is exactly one even prime.

**Proof.** Existence: 2 = 2 × 1 is even, and the only positive factors of 2 are 1 and 2, so 2 is prime. Uniqueness: let p be an even prime.

Then p = 2k for some integer k, so 2 | p, which means 2 is a positive factor of p. By the definition of prime, the only positive factors of p are 1 and p, so 2 = 1 or 2 = p. Since 2 ≠ 1, p = 2. So every even prime is equal to 2. ■

## Worked examples

### Example 1: An equation with no integer solutions

> **Proposition.** There are no integers a and b such that 18a + 6b = 1.

The statement has the form "there are no ...", so we suppose there are some.

**Proof.** Suppose, for contradiction, that there are integers a and b with 18a + 6b = 1. Then 1 = 2(9a + 3b).

Since 9a + 3b is an integer, 1 is even. But 1 = 2 × 0 + 1, so 1 is also odd. This contradicts the proposition that no integer is both even and odd. ■

Notice that real solutions do exist, for example a = 0 and b = 1/6. The condition "integers" is the heart of the statement.

In Chapter 8 you will see the general rule: ax + by = c has an integer solution if and only if gcd(a, b) | c, and here gcd(18, 6) = 6 ∤ 1.

**Self-explanation.**

(a) Why does 1 = 2(9a + 3b) mean that 1 is even?  
(b) What are C and ¬C in this proof?  
(c) Why does this proof fail if a and b are allowed to be real numbers?

<details>
<summary>Answer: the self-explanation question</summary>

(a) Because 1 has the form 2 times an integer, exactly the definition of even.

(b) C: "1 is even"; ¬C: "1 is not even", which holds because 1 is odd and no integer is both even and odd.

(c) The definition of even requires 9a + 3b to be an integer; for real a and b, 9a + 3b can be 1/2, and real solutions do exist.

</details>

### Example 2: Contradiction for an implication

> **Proposition.** For every real number x, if x > 0, then x + 1/x ≥ 2.

**Proof.** Suppose, for contradiction, that there is a real number x with x > 0 but x + 1/x < 2. Multiply both sides by x.

Since x > 0, the direction of the inequality does not change, so x² + 1 < 2x. Hence x² - 2x + 1 < 0, that is, (x - 1)² < 0.

But the square of a real number is never negative, so (x - 1)² ≥ 0. This is a contradiction, so x + 1/x ≥ 2 for every x > 0. ■

Equality x + 1/x = 2 holds exactly when x = 1.

**Self-explanation.**

(a) Why is x + 1/x < 2 the negation of x + 1/x ≥ 2, and not x + 1/x ≤ 2?

(b) Where is the hypothesis x > 0 used, and what happens if you drop it?

(c) Why does the proof begin with "suppose there is a real number x"?

<details>
<summary>Answer: the self-explanation question</summary>

(a) The negation of "≥" is "<", because the possibility "equal to" is already included in "≥".

(b) When multiplying by x: the direction of the inequality stays the same only because x > 0. Without that hypothesis the statement is false, for example x = -1 gives -2 < 2.

(c) The negation of "for every x, if x > 0 then ..." is "there is an x with x > 0 and not ...".

</details>

### Example 3: √2 is irrational

Recall from Chapter 4 that an irrational number is a real number that is not rational.

We also use a fact from Stage 0: every fraction can be reduced (by dividing by the GCD of its numerator and denominator) until the numerator and denominator have no positive common factor other than 1.

In that lowest-terms form, the numerator and denominator cannot both be even, because 2 would be a common factor.

> **Theorem.** √2 is irrational.

**Proof.** Suppose, for contradiction, that √2 is rational. Then √2 = a/b for some integers a and b with b ≠ 0, and we may choose this fraction in lowest terms, so that a and b are not both even.

Square both sides: 2 = a²/b², so a² = 2b². Since b² is an integer, a² is even. By Chapter 5, if n² is even then n is even, so a is even, that is, a = 2c for some integer c.

Substituting gives (2c)² = 2b², that is, 4c² = 2b², so b² = 2c². So b² is even, and by Chapter 5 again, b is even.

Now a and b are both even, but we chose a/b so that a and b are not both even. This is a contradiction, so √2 is irrational. ■

This proof has been known since ancient Greece, and it is still a standard example in every introductory book on proofs.

**Self-explanation.**

(a) Why may we choose a/b in lowest terms, and what do we lose if we do not?

(b) Why does "a² is even, so a is even" need the result from Chapter 5, and why may we not treat it as obvious?

(c) What are C and ¬C in this proof?

<details>
<summary>Answer: the self-explanation question</summary>

(a) Every fraction can be reduced by dividing by the GCD of its numerator and denominator. Without this step, "a and b are both even" does not contradict anything.

(b) All we see directly is "a² is even"; to conclude something about a itself we need a theorem, and that theorem was proved in Chapter 5.

(c) C: "a and b are not both even" (from the choice of lowest terms); ¬C: "a and b are both even".

</details>

### Example 4: There are infinitely many primes

We use one fact that will be proved in Chapter 7 by strong induction: **every integer n > 1 has at least one prime factor**.

We also use a property from Chapter 4: if a | b and a | c, then a | (bx + cy) for all integers x and y.

> **Theorem (Euclid).** There are infinitely many primes.

**Proof.** Suppose, for contradiction, that there are only finitely many primes. List them all as p₁, p₂, ..., pₖ; this list is not empty because 2 is prime.

Let N = p₁p₂⋯pₖ + 1. Each pᵢ ≥ 2, so N ≥ 3 > 1, and by the fact above N has a prime factor p. Since the list contains all primes, p = pᵢ for some i.

Then p | N, and p | p₁p₂⋯pₖ because that product equals p times the product of the other primes (or times 1 if the list has only one number).

By the property from Chapter 4 with x = 1 and y = -1, p divides N - p₁p₂⋯pₖ = 1. So 1 = pc for some integer c.

Since p > 0 and pc = 1 > 0, c is positive, so c ≥ 1 and pc ≥ p ≥ 2. This contradicts pc = 1. So there are infinitely many primes. ■

The following table shows N for lists of the first few primes. Look at the last row: N is not always prime, but its prime factors are not on the list.

| List of primes | N | Factorization of N |
|---|---|---|
| 2 | 3 | 3 |
| 2, 3 | 7 | 7 |
| 2, 3, 5 | 31 | 31 |
| 2, 3, 5, 7 | 211 | 211 |
| 2, 3, 5, 7, 11 | 2,311 | 2,311 |
| 2, 3, 5, 7, 11, 13 | 30,031 | 59 × 509 |

The following program calculates that table with sympy.

```python
from sympy import prime, factorint
from math import prod

for k in range(1, 7):
    primes = [prime(i) for i in range(1, k + 1)]
    N = prod(primes) + 1
    print(primes, N, factorint(N))
# last line: [2, 3, 5, 7, 11, 13] 30031 {59: 1, 509: 1}
```

**Self-explanation.**

(a) Why does the proof need to show N > 1?  
(b) Why is p | 1 impossible for a prime p?  
(c) Does this proof say that N is always prime?

<details>
<summary>Answer: the self-explanation question</summary>

(a) The fact "has a prime factor" holds only for integers greater than 1.

(b) From 1 = pc with p ≥ 2 we get c ≥ 1, so pc ≥ 2.

(c) No. The proof only shows that, under the assumption, N has a prime factor that cannot be on the list. The example 30,031 = 59 × 509 shows that N can be composite.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

> **Proposition.** There is no largest rational number.

**Proof.** Suppose, for contradiction, that there is a largest rational number, and call it r. Then r = a/b for some integers a and b with b ≠ 0.

Consider s = r + 1. Then s = (\_\_\_)/b, where the numerator and denominator are integers and b ≠ 0, so s is \_\_\_. Also, s - r = \_\_\_ > 0, so s is \_\_\_ r. This contradicts \_\_\_. ■

<details>
<summary>Answer: the blanks in Example A</summary>

In order: a + b; rational; 1; greater than (s > r); the assumption that r is the largest rational number.

</details>

### Example B

> **Proposition.** For all real numbers r and s, if r is rational and s is irrational, then r + s is irrational.

**Proof.** Suppose, for contradiction, that r is rational and s is irrational, but r + s is \_\_\_. Then r = a/b and r + s = c/d for some integers a, b, c, d with b ≠ 0 and d ≠ 0. Hence s = (r + s) - r = c/d - a/b = (\_\_\_)/(bd).

The numerator is an integer, and bd ≠ 0 because \_\_\_. So s is \_\_\_, which contradicts the assumption that s is irrational. ■

<details>
<summary>Answer: the blanks in Example B</summary>

In order: rational; bc - ad; b ≠ 0 and d ≠ 0 (the product of two nonzero numbers is nonzero); rational.

</details>

## Common mistakes

**Assuming what you want to prove.**

A wrong "proof" of x + 1/x ≥ 2: "Suppose x > 0. Since x + 1/x ≥ 2, multiply by x: x² + 1 ≥ 2x, so (x - 1)² ≥ 0, and this is true. ■"

The proof starts from the conclusion. Deriving a true statement from Q does not prove Q: from 1 = -1, which is false, squaring gives 1 = 1, which is true.

Correct version: suppose x + 1/x < 2 as in Example 2, or start from (x - 1)² ≥ 0 and work forward.

**Negating the conclusion incorrectly.**

❌ **Wrong:** to prove x + 1/x ≥ 2, supposing x + 1/x ≤ 2, then getting (x - 1)² ≤ 0 and calling it a contradiction. That is not a contradiction, because x = 1 gives 0 ≤ 0. Correct version: the negation of ≥ is <.

**Negating the implication incorrectly.**

❌ **Wrong:** to prove "if n² is even, then n is even", writing "Suppose n² is odd". That is only ¬P, not the negation of the implication. Correct version: "Suppose n² is even and n is odd", because ¬(P ⇒ Q) ≡ P ∧ ¬Q.

**A contradiction that is not really a contradiction.**

A "proof" that √2 is irrational that forgets to choose lowest terms: "Suppose √2 = a/b. ... So a and b are both even. Contradiction. ■"

Without the assumption of lowest terms, "a and b are even" does not contradict anything, because a fraction such as 6/4 does have an even numerator and an even denominator.

A strange or unexpected result is not necessarily a contradiction: a contradiction must have the form C and ¬C.

**Thinking that p₁p₂⋯pₖ + 1 is always prime.**

❌ **Wrong:** "By Euclid's proof, 2 × 3 × 5 × 7 × 11 × 13 + 1 is prime." In fact, 30,031 = 59 × 509. Euclid's proof only shows that the prime factors of N are not on the list.

**An unnecessary contradiction.**

"Suppose n is even but n² is odd. Since n = 2k, n² = 2(2k²) is even, a contradiction. ■"

The assumption "n² is odd" is never used until the last sentence. This is not wrong, but it is roundabout. Better version: the direct proof "n = 2k, so n² = 2(2k²) is even".

## Recall check

Answer without looking, then check against the sections above.

- Write the template for a proof by contradiction of a statement P.
- To prove P ⇒ Q by contradiction, what exactly do you suppose?
- What is the form of a contradiction?
- In the proof that √2 is irrational, where is the result from Chapter 5 used, and what is C?
- Which fact is accepted without proof in Euclid's proof, and in which chapter will it be proved?
- What are the two parts of a proof of "there is exactly one"?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Write the opening assumption for proving each statement by contradiction.

(a) √5 is irrational.  
(b) There is no largest integer.  
(c) For every integer n, if n² is odd, then n is odd.  
(d) There are infinitely many even numbers.

<details>
<summary>Answer 1</summary>

(a) √5 is rational, that is, √5 = a/b for some integers a, b with b ≠ 0 (you may take it in lowest terms).

(b) There is a largest integer N, that is, N ≥ n for every integer n.

(c) There is an integer n such that n² is odd and n is even.

(d) There are only finitely many even numbers.

</details>

**2.** Which of these are contradictions (cannot possibly be true)?

(a) n is an integer that is both even and odd.  
(b) x is a real number with 5 < x and x < 7.  
(c) x is a real number with x² < 0.  
(d) a/b is in lowest terms, but a and b are both even.  
(e) p is a prime and p = 1.

<details>
<summary>Answer 2</summary>

(a) A contradiction, by the proposition at the start of the chapter.  
(b) Not a contradiction, for example x = 6.  
(c) A contradiction, because x² ≥ 0 for every real number x.  
(d) A contradiction, because 2 would be a common factor.  
(e) A contradiction, because a prime must be greater than 1.

</details>

**3.** Someone wrongly believes that the only primes are the ones on the following lists. For each list, calculate N = (the product of the list) + 1, factor N, and name the prime factors that are not on the list.

(a) 3, 5.  
(b) 2, 7.

<details>
<summary>Answer 3</summary>

(a) N = 3 × 5 + 1 = 16 = 2⁴, new prime factor 2.

(b) N = 2 × 7 + 1 = 15 = 3 × 5, new prime factors 3 and 5. Neither N is prime, but their prime factors are indeed outside the lists.

</details>

**4.** Prove by contradiction: there are no integers x and y such that 4x + 10y = 7.

<details>
<summary>Answer 4</summary>

**Proof.** Suppose, for contradiction, that there are integers x and y with 4x + 10y = 7. Then 7 = 2(2x + 5y), and since 2x + 5y is an integer, 7 is even. But 7 = 2 × 3 + 1 is odd. So 7 is both even and odd, a contradiction. ■

</details>

### Medium

**5.** Prove: for all integers a and b, a² - 4b ≠ 2.

<details>
<summary>Answer 5</summary>

**Proof.** Suppose, for contradiction, that there are integers a and b with a² - 4b = 2. Then a² = 4b + 2 = 2(2b + 1) is even, so by Chapter 5 a is even, a = 2c for some integer c.

Substituting: 4c² - 4b = 2, so 2c² - 2b = 1, that is, 1 = 2(c² - b). Then 1 is even, but 1 is odd. Contradiction. ■

</details>

**6.** Prove: if r is rational, r ≠ 0, and s is irrational, then rs is irrational. Why is the condition r ≠ 0 needed?

<details>
<summary>Answer 6</summary>

**Proof.** Suppose, for contradiction, that r is rational, r ≠ 0, and s is irrational, but rs is rational. Write r = a/b and rs = c/d with a, b, c, d integers, b ≠ 0, d ≠ 0.

Since r ≠ 0, a ≠ 0. Then s = (rs)/r = (c/d) × (b/a) = (bc)/(ad), with ad ≠ 0. So s is rational, a contradiction. ■

The condition r ≠ 0 is needed because for r = 0, rs = 0 is rational whatever s is (and we may not divide by r).

</details>

**7.** Prove that there is no largest real number less than 1. (Hint: consider the midpoint between x and 1.)

<details>
<summary>Answer 7</summary>

**Proof.** Suppose, for contradiction, that there is a largest real number x with x < 1. Consider y = (x + 1)/2. Then y - 1 = (x - 1)/2 < 0, so y < 1.

Also y - x = (1 - x)/2 > 0, so y > x. Then y is a real number less than 1 that is greater than x, which contradicts the assumption that x is the largest. ■

</details>

**8.** Prove that there is exactly one natural number n such that n² + n = 12.

<details>
<summary>Answer 8</summary>

**Proof.** Existence: 3² + 3 = 12 and 3 is a natural number. Uniqueness: let n be a natural number with n² + n = 12. Then n² + n - 12 = 0, that is, (n - 3)(n + 4) = 0.

A product is 0 only if one of its factors is 0, so n = 3 or n = -4. Since -4 is not a natural number, n = 3. ■

</details>

### Challenging

**9.** Prove that there is exactly one prime p such that p + 2 and p + 4 are also prime.

You may use the fact that every integer has the form 3k, 3k + 1, or 3k + 2 for some integer k (the remainder on division by 3, from Stage 0; proved formally in Chapter 8).

<details>
<summary>Answer 9</summary>

The number is p = 3 (it gives 3, 5, 7). We use an observation: if q is prime and 3 | q, then q = 3, because 3 is a positive factor of q and 3 ≠ 1.

**Proof.** Existence: 3, 5, and 7 are prime. Uniqueness: suppose p, p + 2, p + 4 are prime. Case p = 3k: 3 | p, so p = 3.

Case p = 3k + 1: p + 2 = 3(k + 1), so 3 | (p + 2) and p + 2 = 3, which gives p = 1. But 1 is not prime, a contradiction, so this case is impossible.

Case p = 3k + 2: p + 4 = 3(k + 2), so p + 4 = 3 and p = -1, which is not prime, a contradiction. The three cases cover all integers, so the only possibility is p = 3. ■

</details>

**10.** Prove that √6 is irrational.

<details>
<summary>Answer 10</summary>

**Proof.** Suppose, for contradiction, that √6 is rational, √6 = a/b with a, b integers, b ≠ 0, in lowest terms, so that a and b are not both even. Then a² = 6b² = 2(3b²) is even, so by Chapter 5 a is even, a = 2c for some integer c.

Substituting: 4c² = 6b², so 2c² = 3b². Then b² = 3b² - 2b² = 2c² - 2b² = 2(c² - b²) is even, so b is even by Chapter 5 again. Both are even, a contradiction. ■

Another correct proof: from 2c² = 3b², if b were odd then b² would be odd and 3b² would be odd (a product of two odd numbers, Chapter 5), but 2c² is even; so b is even.

</details>

**11.** Find the mistake in the following proof, then show that the proposition is false.

"Proposition. For all real numbers x and y, if x + y is irrational, then x and y are both irrational. Proof. Suppose x + y is irrational, but x and y are both rational. Then x + y is rational, a contradiction. ■"

<details>
<summary>Answer 11</summary>

The mistake is in the negation of the conclusion. The negation of "x and y are both irrational" is "x is rational or y is rational" (De Morgan), not "x and y are both rational".

The proof handles only one possibility. The proposition is false: x = 1 and y = √2 give x + y = 1 + √2, which is irrational by Example B, but x is rational.

</details>

**12.** (Programming) The following function takes a list of primes and returns the smallest divisor d ≥ 2 of N = (the product of the list) + 1.

(a) What does it return for [2, 3, 5, 7, 11, 13] and for [3, 5]?  
(b) Prove by contradiction that d is always prime.  
(c) Prove that d is not on the list.

```python
def new_prime(primes):
    N = 1
    for p in primes:
        N *= p
    N += 1
    d = 2
    while N % d != 0:
        d += 1
    return d
```

<details>
<summary>Answer 12</summary>

(a) 59 for [2, 3, 5, 7, 11, 13] (because 30,031 = 59 × 509), and 2 for [3, 5] (because N = 16). The loop always stops, because at the latest d = N divides N.

(b) **Proof.** Suppose, for contradiction, that d is not prime. Since d ≥ 2, by the definition of prime d has a positive divisor e with e ≠ 1 and e ≠ d.

Write d = ef; since d and e are positive, f is a positive integer, so f ≥ 1 and e ≤ d. Then 1 < e < d.

Since e | d and d | N, by Chapter 4 e | N. But the loop has already tried all the numbers from 2 to d - 1, and none of them divides N. Contradiction, so d is prime. ■

(c) **Proof.** Suppose, for contradiction, that d = pᵢ for some prime pᵢ on the list. Then d divides the product of the list and also divides N, so d | 1, which is impossible, as in Euclid's proof. ■

</details>

### Mixed review

**13.** (Chapter 5) Prove by contrapositive: for an integer n, if n³ is even, then n is even.

<details>
<summary>Answer 13</summary>

**Proof.** We prove the contrapositive: if n is odd, then n³ is odd. Suppose n = 2k + 1 for some integer k. Then n³ = 8k³ + 12k² + 6k + 1 = 2(4k³ + 6k² + 3k) + 1 is odd, so it is not even. ■

</details>

**14.** (Chapter 2) Write the negation of "for every positive rational number r, there is a positive rational number s with s < r". Which one is true, the statement or its negation? Relate it to this chapter.

<details>
<summary>Answer 14</summary>

Negation: "there is a positive rational number r such that for every positive rational number s, s ≥ r".

The original statement is true (take s = r/2), so its negation is false. That negation is exactly the assumption "there is a smallest positive rational number" that we refuted by contradiction in this chapter.

</details>

## Further reading

- [Book of Proof, 3rd edition, Hammack](https://www.people.vcu.edu/~rhammack/BookOfProof/indexRED.html): Chapter 6 (Proof by Contradiction).
- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Sections 1.8 and 1.9.
- [MIT 6.1200J, list of readings by lecture](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/): lecture 2.
- Extra practice: do the exercises in the matching chapters of Book of Proof. Answers to some of them are at the back of the book.

---

[← Chapter 5](05-contrapositive-proof-by-cases-and-if-and-only-if-statements.md) · [All chapters](README.md) · [Chapter 7 →](07-mathematical-induction.md)
