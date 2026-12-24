# Chapter 14. Mixed review, Chapters 1 to 13

[← Chapter 13](13-state-machines-and-invariants.md) · [All chapters](README.md)

This review tests everything you have learned in Chapters 1 to 13: logic, sets, proof techniques, induction, number theory, relations, functions, graphs, and state machines. It takes about 2.5 to 3 hours.

You may split it into two sessions, for example Parts A and B in the first session and Parts C and D in the second, at most two days apart.

Work with your book closed. Have paper and a pencil ready. You may use a simple calculator for arithmetic, but do not open any chapter, Python, or the internet. Write every proof as complete prose, as you have practiced since Chapter 4.

Within each part, problems from different chapters are shuffled on purpose, and the chapter they come from is not shown. In a regular chapter, the title already tells you which technique a problem needs.

Here you have to recognize it yourself: does this problem call for the contrapositive, induction, the pigeonhole principle, or an invariant?

Choosing a method is half the work of proving something, and mixed practice like this makes your memory last much longer. It is normal if your score is lower than on the exercises in each chapter.

There are 32 problems. Eleven of them are proof problems: 8, 9, 12, 13, 14, 16, 17, 23, 30, 31, and 32. When you finish, compare your work with the answer folded under each problem, then compute your score with the guide in the section Grade yourself.

<details>
<summary>Everything in this chapter</summary>

- [Part A: Logic and sets](#part-a-logic-and-sets)
- [Part B: Proof techniques and induction](#part-b-proof-techniques-and-induction)
- [Part C: Number theory](#part-c-number-theory)
- [Part D: Relations, functions, graphs, and state machines](#part-d-relations-functions-graphs-and-state-machines)
- [Grade yourself](#grade-yourself)

</details>

## Part A: Logic and sets

**1.** Let U = {1, 2, ..., 12}. Let A be the set of even numbers in U, B = {x ∈ U : x² < 30}, and C = {3, 6, 9, 12}.

Find (a) (A ∪ B)ᶜ, (b) A ∩ B ∩ C, (c) (A - C) ∩ B, (d) |𝒫(B - A)|, and (e) |A × C|.

<details>
<summary>Answer 1</summary>

(a) {7, 9, 11};

(b) ∅;

(c) {2, 4};

(d) 8;

(e) 24. First write A = {2, 4, 6, 8, 10, 12} and B = {1, 2, 3, 4, 5}, because 5² = 25 < 30 but 6² = 36 ≥ 30. Then A ∪ B = {1, 2, 3, 4, 5, 6, 8, 10, 12}, and its complement in U is {7, 9, 11}.

Next, A ∩ B = {2, 4}, which has no element in common with C, so A ∩ B ∩ C = ∅. Then A - C = {2, 4, 8, 10}, so (A - C) ∩ B = {2, 4}.

Because B - A = {1, 3, 5} has 3 elements, |𝒫(B - A)| = 2³ = 8. Finally, |A × C| = |A| × |C| = 6 × 4 = 24. (Chapter 3)

</details>

**2.** Suppose P is F, Q is T, and R is F. Find the truth value of (a) ¬P ⇒ (Q ∧ R), (b) (P ∨ ¬Q) ⇔ R, (c) ¬(P ∧ Q) ∨ R, and (d) (P ⇒ R) ∧ (R ⇒ Q).

<details>
<summary>Answer 2</summary>

(a) F;

(b) T;

(c) T;

(d) T. (a) ¬P is T and Q ∧ R is F, so T ⇒ F is F. (b) P ∨ ¬Q = F ∨ F is F, and F ⇔ F is T. (c) P ∧ Q is F, so ¬(P ∧ Q) is T, and T ∨ F is T. (d) P ⇒ R = F ⇒ F is T and R ⇒ Q = F ⇒ T is T, so the conjunction is T. (Chapter 1)

</details>

**3.** With ℤ as the universe, find the truth value of each statement and give a short reason.

(a) ∀x ∃y, x = 2y.  
(b) ∃x ∀y, xy = y.  
(c) ∀x ∀y, (x < y ⇒ x + 1 ≤ y).  
(d) ∃y ∀x, x ≤ y². Does the truth value of (c) change if the universe is ℝ?

<details>
<summary>Answer 3</summary>

(a) F;

(b) T;

(c) T, but F if the universe is ℝ;

(d) F. (a) Counterexample x = 1: the equation 1 = 2y has no integer solution, because 1 is odd. (b) Choose x = 1, then 1 × y = y for every y. (c) If x < y in ℤ, then y - x is a positive integer, so y - x ≥ 1, that is, x + 1 ≤ y.

In ℝ this statement is false: x = 0 and y = 1/2 satisfy x < y, but x + 1 = 1 > 1/2. (d) Its negation is ∀y ∃x, x > y², and this negation is true: for any y, choose x = y² + 1. (Chapter 2)

</details>

**4.** Check whether each argument is valid, then name its pattern of reasoning.

(a) "If the test data leaked into the training data, then the test accuracy is too high. The test accuracy is not too high. So the test data did not leak."

(b) "If the test data leaked into the training data, then the test accuracy is too high. The test data did not leak. So the test accuracy is not too high."

<details>
<summary>Answer 4</summary>

(a) Valid, modus tollens.

(b) Not valid, denying the hypothesis. Let P be "the test data leaked" and Q be "the test accuracy is too high". Argument (a) has the form P ⇒ Q and ¬Q, so ¬P, which is modus tollens.

Argument (b) has the form P ⇒ Q and ¬P, so ¬Q. The row P = F and Q = T makes both premises true but the conclusion false.

In everyday words: the accuracy can be too high for another reason, for example because the test data is too easy. (Chapter 1)

</details>

**5.** A streaming service surveys 160 customers. Of these, 90 people watch films, 75 people watch series, and 60 people watch documentaries.

There are 40 people who watch films and series, 30 who watch films and documentaries, and 25 who watch series and documentaries. There are 18 customers who watch none of the three.

(a) How many customers watch all three?  
(b) How many customers watch exactly one type of show?

<details>
<summary>Answer 5</summary>

(a) 12 people;

(b) 71 people. Call the three sets F (films), S (series), and D (documentaries). The number of people who watch at least one type is 160 - 18 = 142.

By the inclusion-exclusion principle, |F ∪ S ∪ D| = 90 + 75 + 60 - 40 - 30 - 25 + |F ∩ S ∩ D| = 130 + |F ∩ S ∩ D|.

From 130 + |F ∩ S ∩ D| = 142 we get |F ∩ S ∩ D| = 12.

The number who watch only films is 90 - 40 - 30 + 12 = 32, only series 75 - 40 - 25 + 12 = 22, and only documentaries 60 - 30 - 25 + 12 = 17. So exactly one type: 32 + 22 + 17 = 71.

Check: the number who watch exactly two types is 28 + 18 + 13 = 59, and 71 + 59 + 12 = 142. (Chapter 3)

</details>

**6.** Make an 8-row truth table for (P ⇒ Q) ⇒ R and for P ⇒ (Q ⇒ R). Are the two equivalent? What does this mean for writing P ⇒ Q ⇒ R without parentheses?

<details>
<summary>Answer 6</summary>

Not equivalent; the two statements differ in the rows with P = F, R = F. The table is as follows.

| P | Q | R | P ⇒ Q | (P ⇒ Q) ⇒ R | Q ⇒ R | P ⇒ (Q ⇒ R) |
|---|---|---|---|---|---|---|
| T | T | T | T | T | T | T |
| T | T | F | T | F | F | F |
| T | F | T | F | T | T | T |
| T | F | F | F | T | T | T |
| F | T | T | T | T | T | T |
| F | T | F | T | F | F | T |
| F | F | T | T | T | T | T |
| F | F | F | T | F | T | T |

The fifth and seventh columns differ in the sixth and eighth rows. So the ⇒ sign is not associative, unlike ∧ and ∨. Written without parentheses, P ⇒ Q ⇒ R can be read in two ways with different truth values, so always write the parentheses. (Chapter 1)

</details>

**7.** Consider the statement "for every real number ε > 0 there is an N ∈ ℕ such that 1/N < ε".

(a) Write this statement in symbols.  
(b) Write its negation without a ¬ sign in front of a quantifier.  
(c) Which one is true, the statement or its negation? Give a reason.

<details>
<summary>Answer 7</summary>

(a) ∀ε > 0 ∃N ∈ ℕ, 1/N < ε, where ε ranges over ℝ. The full form is ∀ε ∈ ℝ, (ε > 0 ⇒ ∃N ∈ ℕ, 1/N < ε).

(b) ∃ε > 0 ∀N ∈ ℕ, 1/N ≥ ε, that is, "there is a positive real number ε such that 1/N ≥ ε for every natural number N".

(c) The original statement is the true one. Take any ε > 0. The natural numbers do not stop at any real number, so there is a natural number N > 1/ε, for example the smallest integer greater than 1/ε.

Because N > 1/ε > 0 and ε > 0, multiply by ε/N to get 1/N < ε.

Example: for ε = 0.003 we have 1/ε = 333.3..., so N = 334 is enough. This is the "for every ε > 0 there is ..." form that often appears in ML papers: an opponent chooses ε first, and then we answer with N. (Chapter 2)

</details>

**8.** Prove with the laws of equivalence, without a truth table, that P ⇒ (Q ⇒ R) ≡ (P ∧ Q) ⇒ R.

<details>
<summary>Answer 8</summary>

The equivalence is true. The proof follows the template for equivalence proofs.

**Proof.** We start from the left side, P ⇒ (Q ⇒ R). By the implication law, this is equivalent to ¬P ∨ (Q ⇒ R).

By the implication law once more, applied to the part inside the parentheses, this is equivalent to ¬P ∨ (¬Q ∨ R).

By the associative law, this is equivalent to (¬P ∨ ¬Q) ∨ R. By De Morgan's law, ¬P ∨ ¬Q ≡ ¬(P ∧ Q), so we get ¬(P ∧ Q) ∨ R. Finally, by the implication law with P ∧ Q as the hypothesis, this is equivalent to (P ∧ Q) ⇒ R. Because each step is equivalent to the step before it, P ⇒ (Q ⇒ R) ≡ (P ∧ Q) ⇒ R. ■

Compare this with Problem 6: P ⇒ (Q ⇒ R) is equivalent to (P ∧ Q) ⇒ R, but not to (P ⇒ Q) ⇒ R. That is why you may prove a theorem with two hypotheses by assuming both of them at once. (Chapter 1)

</details>

**9.** (a) Prove that for all sets A and B, 𝒫(A) ∪ 𝒫(B) ⊆ 𝒫(A ∪ B).  
(b) Show with an example that the equality 𝒫(A) ∪ 𝒫(B) = 𝒫(A ∪ B) is not always true.

<details>
<summary>Answer 9</summary>

(a) True for all A and B.

(b) Example A = {1} and B = {2}: the set {1, 2} is an element of 𝒫(A ∪ B) but not an element of 𝒫(A) ∪ 𝒫(B).

**Proof.** (a) Take any X ∈ 𝒫(A) ∪ 𝒫(B).

By the definition of union, X ∈ 𝒫(A) or X ∈ 𝒫(B), that is, X ⊆ A or X ⊆ B. Case 1: X ⊆ A. Take any x ∈ X. Then x ∈ A, so x ∈ A ∪ B. Because x is an arbitrary element of X, X ⊆ A ∪ B. Case 2: X ⊆ B. In the same way, every x ∈ X satisfies x ∈ B, so x ∈ A ∪ B, and X ⊆ A ∪ B. In both cases X ⊆ A ∪ B, that is, X ∈ 𝒫(A ∪ B).

Because X is an arbitrary element of 𝒫(A) ∪ 𝒫(B), we have 𝒫(A) ∪ 𝒫(B) ⊆ 𝒫(A ∪ B). ■

(b) For A = {1} and B = {2}, 𝒫(A) ∪ 𝒫(B) = {∅, {1}, {2}} has 3 elements, while 𝒫(A ∪ B) = {∅, {1}, {2}, {1, 2}} has 4.

The missing element is {1, 2}, which contains an element from A and an element from B at the same time.

Watch out: the elements of 𝒫(A) are sets, so "X ∈ 𝒫(A)" means "X ⊆ A", not "X ∈ A". (Chapter 3 and Chapter 4)

</details>

## Part B: Proof techniques and induction

**10.** Disprove the statement "for every natural number n, n! + 1 is prime" with the smallest counterexample, then factor its value.

<details>
<summary>Answer 10</summary>

n = 4, because 4! + 1 = 25 = 5 × 5. For n = 1, 2, 3 the values are 2, 3, and 7, all prime. For n = 4 the value is 25, which is composite. One counterexample is enough to disprove a ∀ statement. (Chapter 5)

</details>

**11.** For each of the following statements, choose the most suitable proof technique (direct, contrapositive, contradiction, induction, or constructive), then write the first one or two sentences of the proof. You do not need to finish the proof.

(a) For every integer n, if n² + 4n is odd, then n is odd.  
(b) There is no integer n with n² = 4n + 2.  
(c) For every n ∈ ℕ, 7 | (2ⁿ⁺² + 3²ⁿ⁺¹).  
(d) There is an integer n with n² = n + 6.

<details>
<summary>Answer 11</summary>

(a) Contrapositive. "We prove the contrapositive: if n is even, then n² + 4n is even. Suppose n is even, so n = 2k for some integer k." It continues with n² + 4n = 4k² + 8k = 2(2k² + 4k), which is even.

(b) Contradiction. "Suppose, for contradiction, that there is an integer n with n² = 4n + 2. Then n² = 2(2n + 1) is even, so n is even (Chapter 5)."

It continues: n = 2k for some integer k, so 4k² = 8k + 2, that is, 2k² = 4k + 1, but the left side is even and the right side is odd.

(c) Induction. "We use induction on n. Base case: for n = 1, 2³ + 3³ = 8 + 27 = 35 = 7 × 5." The inductive step uses 2ᵏ⁺³ + 3²ᵏ⁺³ = 2(2ᵏ⁺² + 3²ᵏ⁺¹) + 7 × 3²ᵏ⁺¹.

(d) Constructive. "Choose n = 3. Then n² = 9 = 3 + 6 = n + 6." One example finishes the proof, because the statement has the form ∃. (Chapter 4, Chapter 5, Chapter 6, and Chapter 7)

</details>

**12.** Let a, b, and c be integers with a ≠ 0.

(a) Prove: if a | b and a | (b² - c), then a | c.

(b) Is the statement "if a | c and a | (b² - c), then a | b" true? Prove or disprove it.

<details>
<summary>Answer 12</summary>

(a) True.  
(b) False; counterexample a = 4, b = 2, c = 4.

**Proof.** (a) Suppose a | b and a | (b² - c). By the definition of divisibility, b = ak and b² - c = al for some integers k and l. Then c = b² - (b² - c) = (ak)² - al = a(ak² - l).

The number ak² - l is an integer because ℤ is closed under multiplication and subtraction. So a | c by definition. ■

(b) For a = 4, b = 2, and c = 4 we have c = 4 × 1 and b² - c = 0 = 4 × 0, so a | c and a | (b² - c). But 4 ∤ 2, because 2 = 4d forces d = 1/2, which is not an integer.

One counterexample is enough to disprove a ∀ statement. From the two hypotheses of (b) we only get a | b², because b² = (b² - c) + c, and a | b² does not imply a | b. (For a prime, statement (b) is true by Euclid's lemma in Chapter 8.)

Watch out: do not write b = ak and b² - c = ak with the same letter, because the two factors need not be equal. (Chapter 4 and Chapter 5)

</details>

**13.** Prove by induction that the following equality holds for every n ∈ ℕ.

```math
\frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \cdots + \frac{1}{n(n+1)} = \frac{n}{n+1}
```

<details>
<summary>Answer 13</summary>

The equality is true for every n ∈ ℕ.

**Proof.** We use induction on n. Base case: for n = 1, the left side is 1/(1 × 2) = 1/2 and the right side is 1/(1 + 1) = 1/2.

Inductive step: let k ∈ ℕ and assume that the sum up to the kth term equals k/(k + 1).

We will show that the sum up to the (k + 1)th term equals (k + 1)/(k + 2). The (k + 1)th term is 1/((k + 1)(k + 2)). With the inductive hypothesis we compute as follows.

```math
\begin{aligned}
\frac{1}{1 \cdot 2} + \cdots + \frac{1}{k(k+1)} + \frac{1}{(k+1)(k+2)}
&= \frac{k}{k+1} + \frac{1}{(k+1)(k+2)}
 = \frac{k(k+2) + 1}{(k+1)(k+2)} \\
&= \frac{(k+1)^2}{(k+1)(k+2)}
 = \frac{k+1}{k+2}
\end{aligned}
```

The last division is allowed because k + 1 ≠ 0. This is the right side for n = k + 1. By the principle of induction, the equality is true for every n ∈ ℕ. ■

Watch out: the key step is k(k + 2) + 1 = k² + 2k + 1 = (k + 1)². Another correct proof: each term satisfies 1/(j(j + 1)) = 1/j - 1/(j + 1), so the sum "telescopes" to 1 - 1/(n + 1). (Chapter 7)

</details>

**14.** Let m and n be integers. Prove: if m + n ≥ 15, then m ≥ 8 or n ≥ 8. Why is the condition "integers" needed?

<details>
<summary>Answer 14</summary>

The statement is true; without the condition that m and n are integers, m = n = 7.5 is a counterexample.

**Proof.** We prove the contrapositive. By De Morgan's law, the negation of "m ≥ 8 or n ≥ 8" is "m < 8 and n < 8". So suppose m < 8 and n < 8. Because m and n are integers, m ≤ 7 and n ≤ 7.

Adding the two inequalities gives m + n ≤ 14, so m + n < 15, that is, it is not true that m + n ≥ 15. This is the contrapositive of the original statement, so the original statement is proved. ■

The step "m < 8, so m ≤ 7" holds only for integers. For real numbers, m = n = 7.5 gives m + n = 15 ≥ 15, but m < 8 and n < 8.

A direct proof feels hard here because the hypothesis "m + n ≥ 15" tells you nothing about m alone; the contrapositive turns it into two facts that are easy to add. (Chapter 5)

</details>

**15.** Find the mistake in the following "proof", then decide whether the claim is true. Claim: there is exactly one real number x with x³ = x. "Proof": Existence: x = 1 works, because 1³ = 1.

Uniqueness: let x be a real number with x³ = x. Divide both sides by x, so x² = 1. Take the square root of both sides, so x = 1. Hence every solution equals 1. ■

<details>
<summary>Answer 15</summary>

The claim is false: there are exactly three solutions, namely -1, 0, and 1. The existence part is correct, but the uniqueness part has two mistakes.

First, dividing by x is allowed only if x ≠ 0, so the solution x = 0 gets lost; indeed 0³ = 0.

Second, from x² = 1 we get x = 1 or x = -1, and "taking the square root" silently throws away x = -1; indeed (-1)³ = -1.

The correct way: x³ = x ⇔ x³ - x = 0 ⇔ x(x - 1)(x + 1) = 0.

A product of real numbers is 0 exactly when one of its factors is 0, so the solutions are exactly x = 0, x = 1, and x = -1.

Because there is more than one solution, the statement ∃!x ∈ ℝ, x³ = x is false, although ∃x ∈ ℝ, x³ = x is true.

The lesson: a uniqueness proof must not throw away possibilities; factor, and do not divide by a number that might be 0. (Chapter 6 and Chapter 2)

</details>

**16.** Prove that log₂ 3 is irrational. Remember from Stage 0: log₂ 3 is the real number x with 2ˣ = 3.

<details>
<summary>Answer 16</summary>

log₂ 3 is irrational.

**Proof.** Suppose, for contradiction, that log₂ 3 is rational. Then log₂ 3 = a/b for some integers a and b with b ≠ 0.

If b < 0, replace a and b with -a and -b; the value of the fraction stays the same. So we may assume b ≥ 1. By the definition of the logarithm, 2^(a/b) = 3. Raise both sides to the power b: 2ᵃ = 3ᵇ.

If a ≤ 0, then 2ᵃ ≤ 1, but 3ᵇ ≥ 3 because b ≥ 1; this is impossible, so a ≥ 1. Then 2ᵃ = 2 × 2ᵃ⁻¹ with 2ᵃ⁻¹ an integer, so 2ᵃ is even.

On the other hand, 3ᵇ is a product of b odd numbers, and the product of two odd numbers is always odd (Chapter 5); using that fact repeatedly, 3ᵇ is odd. So the integer 2ᵃ = 3ᵇ is both even and odd, but no such integer exists. This contradiction shows that log₂ 3 is irrational. ■

Watch out: if you do not make sure that a ≥ 1 and b ≥ 1, the two sides of 2ᵃ = 3ᵇ need not be integers, so you may not use the even-and-odd argument yet. (Chapter 6 and Chapter 5)

</details>

**17.** The sequence a₁, a₂, a₃, ... is defined by a₁ = 1, a₂ = 3, and aₙ = aₙ₋₁ + 2aₙ₋₂ for n ≥ 3.

(a) Compute a₃ to a₆.  
(b) Prove that aₙ = (2ⁿ⁺¹ + (-1)ⁿ)/3 for every n ∈ ℕ.

<details>
<summary>Answer 17</summary>

(a) a₃ = 5, a₄ = 11, a₅ = 21, a₆ = 43.

(b) The formula is true for every n ∈ ℕ.

Computation for (a): a₃ = 3 + 2 × 1 = 5, a₄ = 5 + 2 × 3 = 11, a₅ = 11 + 2 × 5 = 21, and a₆ = 21 + 2 × 11 = 43. This matches the formula: for example, for n = 6, (2⁷ + 1)/3 = 129/3 = 43.

**Proof.** We use strong induction on n. Base cases: for n = 1, (2² + (-1)¹)/3 = (4 - 1)/3 = 1 = a₁, and for n = 2, (2³ + (-1)²)/3 = (8 + 1)/3 = 3 = a₂.

Inductive step: let k ≥ 2 and assume the formula is true for every j with 1 ≤ j ≤ k.

Because k + 1 ≥ 3, we have aₖ₊₁ = aₖ + 2aₖ₋₁, and because 1 ≤ k - 1 < k, the inductive hypothesis applies to aₖ and aₖ₋₁. With (-1)ᵏ = -(-1)ᵏ⁻¹ we compute as follows.

```math
\begin{aligned}
a_{k+1} = a_k + 2a_{k-1}
&= \frac{2^{k+1} + (-1)^{k}}{3} + \frac{2 \cdot 2^{k} + 2(-1)^{k-1}}{3} \\
&= \frac{2^{k+1} + 2^{k+1} - (-1)^{k-1} + 2(-1)^{k-1}}{3} \\
&= \frac{2^{k+2} + (-1)^{k-1}}{3}
 = \frac{2^{k+2} + (-1)^{k+1}}{3}
\end{aligned}
```

The last step uses (-1)ᵏ⁺¹ = (-1)ᵏ⁻¹ × (-1)² = (-1)ᵏ⁻¹. This is the formula for n = k + 1. By strong induction, the formula is true for every n ∈ ℕ. ■

Watch out: the step uses the two previous terms, so you need two base cases, and the step starts from k ≥ 2. If the step started from k = 1, the undefined term a₀ would appear. (Chapter 7)

</details>

## Part C: Number theory

**18.** Compute gcd(803, 154) with the Euclidean algorithm, showing all the steps. Express this gcd as 803x + 154y with x and y integers, then compute lcm(803, 154).

<details>
<summary>Answer 18</summary>

gcd(803, 154) = 11 = 803 × 5 + 154 × (-26), and lcm(803, 154) = 11,242.

Euclidean steps: 803 = 5 × 154 + 33, then 154 = 4 × 33 + 22, then 33 = 1 × 22 + 11, then 22 = 2 × 11 + 0.

The last nonzero remainder is 11. Working backward: 11 = 33 - 22 = 33 - (154 - 4 × 33) = 5 × 33 - 154.

Replace 33 = 803 - 5 × 154: 11 = 5 × (803 - 5 × 154) - 154 = 5 × 803 - 26 × 154. Check: 4,015 - 4,004 = 11.

Finally, lcm = 803 × 154 / 11 = 123,662 / 11 = 11,242. Check by factoring: 803 = 11 × 73 and 154 = 2 × 7 × 11, so lcm = 2 × 7 × 11 × 73 = 11,242. (Chapter 8)

</details>

**19.** (a) Find the remainder of 6⁵⁰ divided by 17.  
(b) Find the remainder of 2¹⁰⁰ divided by 17 by using the fact 2⁴ ≡ -1 (mod 17).

<details>
<summary>Answer 19</summary>

(a) 2;

(b) 16. (a) Because 17 is prime and 17 ∤ 6, Fermat's little theorem gives 6¹⁶ ≡ 1 (mod 17).

Because 50 = 3 × 16 + 2, we get 6⁵⁰ = (6¹⁶)³ × 6² ≡ 1 × 36 = 36 ≡ 2 (mod 17). (b) Because 100 = 4 × 25, 2¹⁰⁰ = (2⁴)²⁵ ≡ (-1)²⁵ = -1 ≡ 16 (mod 17).

The fact 2⁴ ≡ -1 is true because 16 - (-1) = 17. (Chapter 9)

</details>

**20.** A stationery store sells pens for Rp3,500 and notebooks for Rp5,000 (Rp is the Indonesian rupiah). Dina pays exactly Rp61,000 for some pens and notebooks.

(a) Find all possible numbers of pens and notebooks that Dina bought.  
(b) Explain why a total of exactly Rp61,200 is impossible.

<details>
<summary>Answer 20</summary>

(a) 6 pens and 8 notebooks, or 16 pens and 1 notebook.

(b) Every possible total is a multiple of Rp500, but 61,200 is not. (a) Let x be the number of pens and y the number of notebooks, both nonnegative integers.

The equation is 3,500x + 5,000y = 61,000. Divide by 500: 7x + 10y = 122. Look at it modulo 10: 7x ≡ 122 ≡ 2 (mod 10).

The inverse of 7 modulo 10 is 3, because 7 × 3 = 21 ≡ 1. So x ≡ 3 × 2 = 6 (mod 10).

Because 7x ≤ 122, x ≤ 17, so x = 6 or x = 16. For x = 6, y = (122 - 42)/10 = 8. For x = 16, y = (122 - 112)/10 = 1.

Check: 6 × 3,500 + 8 × 5,000 = 21,000 + 40,000 = 61,000, and 16 × 3,500 + 5,000 = 56,000 + 5,000 = 61,000. (b) The equation 3,500x + 5,000y = 61,200 divided by 100 becomes 35x + 50y = 612.

Because gcd(35, 50) = 5 and 5 ∤ 612, this Diophantine equation has no integer solutions at all. (Chapter 8 and Chapter 9)

</details>

**21.** (a) Find the inverse of 8 modulo 21 with the extended Euclidean algorithm.  
(b) Solve 8x ≡ 5 (mod 21).  
(c) Explain why 6x ≡ 5 (mod 21) has no solution.

<details>
<summary>Answer 21</summary>

(a) 8;

(b) x ≡ 19 (mod 21);

(c) gcd(6, 21) = 3 does not divide 5. (a) Euclidean algorithm: 21 = 2 × 8 + 5, 8 = 1 × 5 + 3, 5 = 1 × 3 + 2, 3 = 1 × 2 + 1.

Working backward: 1 = 3 - 2 = 3 - (5 - 3) = 2 × 3 - 5 = 2 × (8 - 5) - 5 = 2 × 8 - 3 × 5 = 2 × 8 - 3 × (21 - 2 × 8) = 8 × 8 - 3 × 21.

So 8 × 8 ≡ 1 (mod 21), and the inverse of 8 modulo 21 is 8 itself. Check: 64 = 3 × 21 + 1. (b) Multiply both sides by 8: x ≡ 40 ≡ 19 (mod 21).

Check: 8 × 19 = 152 = 7 × 21 + 5. (c) If 6x ≡ 5 (mod 21), then 6x - 5 = 21k for some integer k, so 5 = 6x - 21k = 3(2x - 7k). Then 3 | 5, which is impossible.

Here 6 has no inverse modulo 21 because gcd(6, 21) = 3 ≠ 1. (Chapter 9 and Chapter 8)

</details>

**22.** (a) Explain why 10ⁿ ≡ (-1)ⁿ (mod 11) for every n ∈ ℕ.

(b) Let the natural number m be written with the digits dₖ ... d₂d₁d₀, where d₀ is the ones digit, so m = dₖ × 10ᵏ + ... + d₁ × 10 + d₀. Conclude that m ≡ d₀ - d₁ + d₂ - ... + (-1)ᵏdₖ (mod 11).

(c) Without long division, decide whether 918,082 and 527,394 are divisible by 11. For any that is not divisible, find the remainder.

<details>
<summary>Answer 22</summary>

(a) Because 10 ≡ -1 (mod 11).

(b) Add the terms modulo 11.

(c) 918,082 is divisible by 11; 527,394 is not, and its remainder is 10. (a) We have 10 - (-1) = 11, so 10 ≡ -1 (mod 11).

Use induction on n: the base case is the fact just stated, and if 10ᵏ ≡ (-1)ᵏ (mod 11), then the multiplication property of congruence gives 10ᵏ⁺¹ = 10ᵏ × 10 ≡ (-1)ᵏ × (-1) = (-1)ᵏ⁺¹ (mod 11). (b) Each term satisfies dᵢ × 10ⁱ ≡ dᵢ × (-1)ⁱ (mod 11) by (a) and the multiplication property, and then the addition property of congruence gives m ≡ d₀ - d₁ + d₂ - ... + (-1)ᵏdₖ (mod 11). (c) For 918,082, starting from the ones digit: 2 - 8 + 0 - 8 + 1 - 9 = -22 = 11 × (-2), so it is divisible by 11.

Indeed, 918,082 = 11 × 83,462. For 527,394: 4 - 9 + 3 - 7 + 2 - 5 = -12, and -12 ≡ -12 + 22 = 10 (mod 11), so the remainder is 10. (Chapter 9 and Chapter 7)

</details>

**23.** Let a and b be integers with gcd(a, b) = 1. Prove that gcd(a + b, ab) = 1.

<details>
<summary>Answer 23</summary>

The statement is true.

**Proof.** First, gcd(a + b, ab) is defined. If a + b = 0 and ab = 0, then one of a and b is zero, and because their sum is 0, both are zero. This is impossible, because gcd(a, b) = 1 requires that a and b are not both zero.

Let d = gcd(a + b, ab), so d ≥ 1. Suppose, for contradiction, that d > 1. Then d has a prime factor p (Chapter 7).

Because p | d, d | (a + b), and d | ab, the transitive property of divisibility gives p | (a + b) and p | ab. By Euclid's lemma, p | a or p | b.

If p | a, then p divides b = (a + b) - a, because p divides both terms of that difference.

If p | b, then for the same reason p divides a = (a + b) - b.

In both cases p is a common divisor of a and b, so p ≤ gcd(a, b) = 1 by the definition of the gcd as the greatest common divisor. This contradicts p ≥ 2. So d = 1. ■

Example: a = 4 and b = 9 gives gcd(13, 36) = 1. Without the condition gcd(a, b) = 1, the conclusion can fail: a = 2 and b = 6 gives gcd(8, 12) = 4.

Watch out: Euclid's lemma applies only to prime divisors, so we need to go down from d to one of its prime factors. (Chapter 8, Chapter 6, and Chapter 7)

</details>

**24.** The number of marbles in a jar is less than 100. If you count them by threes, 2 are left over. If you count them by fives, 3 are left over.

If you count them by sevens, 2 are left over. How many marbles are there? Show how to get the answer, not just a guess that you check.

<details>
<summary>Answer 24</summary>

23 marbles. Let x be the number of marbles. From the first condition, x = 2 + 3t for some integer t. The second condition becomes 2 + 3t ≡ 3 (mod 5), that is, 3t ≡ 1 (mod 5).

The inverse of 3 modulo 5 is 2, because 3 × 2 = 6 ≡ 1, so t ≡ 2 (mod 5), that is, t = 2 + 5s, and x = 8 + 15s. The third condition becomes 8 + 15s ≡ 2 (mod 7).

Because 8 ≡ 1 and 15 ≡ 1 (mod 7), this becomes 1 + s ≡ 2, so s ≡ 1 (mod 7), that is, s = 1 + 7u, and x = 23 + 105u.

The only value with 0 ≤ x < 100 is x = 23. Check: 23 = 3 × 7 + 2 = 5 × 4 + 3 = 7 × 3 + 2. (Chapter 9 and Chapter 8)

</details>

## Part D: Relations, functions, graphs, and state machines

**25.** Let A = {-2, -1, 0, 1, 2, 3} and f : A → ℤ with f(n) = n² - n.

(a) Find the range of f.  
(b) Is f injective? Is f surjective?  
(c) Find f({0, 1, 2}), f⁻¹({2, 6}), and f⁻¹({1}).

<details>
<summary>Answer 25</summary>

(a) {0, 2, 6};

(b) not injective and not surjective;

(c) f({0, 1, 2}) = {0, 2}, f⁻¹({2, 6}) = {-2, -1, 2, 3}, and f⁻¹({1}) = ∅. The values are f(-2) = 6, f(-1) = 2, f(0) = 0, f(1) = 0, f(2) = 2, and f(3) = 6.

The function f is not injective because f(0) = f(1) although 0 ≠ 1. The function f is not surjective because 1 ∈ ℤ is not a value of f.

The preimage of {1} is empty because there is no n ∈ A with f(n) = 1. Notice that f⁻¹({1}) is still defined even though f has no inverse. (Chapter 11)

</details>

**26.** The graph G has V = {a, b, c, d, e, f} and E = {ab, bc, cd, de, ef, fa, ad}.

(a) Find the degree of each vertex and check the handshake lemma.  
(b) Is G bipartite? What is χ(G)?  
(c) Does G have an Euler circuit?  
(d) Run BFS from a, taking neighbors in alphabetical order, then find the distance from a to each vertex.

<details>
<summary>Answer 26</summary>

(a) deg(a) = deg(d) = 3, the other vertices have degree 2, and the sum is 14 = 2 × 7.

(b) Bipartite, χ(G) = 2.

(c) No.

(d) Distance 0 to a, 1 to b, d, f, and 2 to c, e. (a) The neighbors of a are b, d, f, and the neighbors of d are a, c, e; the vertices b, c, e, f have two neighbors each.

The sum of the degrees is 3 + 2 + 2 + 3 + 2 + 2 = 14, and |E| = 7. (b) Choose L = {a, c, e} and R = {b, d, f}.

Each of the seven edges ab, bc, cd, de, ef, fa, ad has one end in L and one in R. Give color 1 to L and color 2 to R; one color is not enough because there are edges, so χ(G) = 2. (c) The vertices a and d have odd degree, so there is no Euler circuit. (d) From a, the queue contains b, d, f at distance 1.

Taking b finds c (distance 2). Taking d finds e (distance 2), while c already has a distance. Taking f, c, and e finds no new vertices. (Chapter 12)

</details>

**27.** On A = {1, 2, 3, 4}, let R = {(1, 1), (2, 2), (3, 3), (4, 4), (1, 3), (3, 1), (2, 4)}.

(a) Decide whether R is reflexive, symmetric, antisymmetric, and transitive. For each property that fails, give a counterexample.  
(b) Find the smallest equivalence relation that contains R, together with its equivalence classes.  
(c) Is R a partial order? If not, which single pair can you remove so that the result is a partial order?

<details>
<summary>Answer 27</summary>

(a) Reflexive and transitive; not symmetric and not antisymmetric.

(b) R ∪ {(4, 2)}, with classes {1, 3} and {2, 4}.

(c) No; it is enough to remove (1, 3) or (3, 1). (a) All four pairs (x, x) are present, so R is reflexive.

R is not symmetric because (2, 4) ∈ R but (4, 2) ∉ R. R is not antisymmetric because (1, 3) and (3, 1) are in R although 1 ≠ 3.

For transitivity, check all pairs (x, y), (y, z) in R. If one of them is a pair (t, t), the result is the other pair, which is already in R. The only remaining chains are (1, 3), (3, 1), which requires (1, 1), and (3, 1), (1, 3), which requires (3, 3); both are present.

So R is transitive. (b) Every equivalence relation that contains R must contain (4, 2), because it is symmetric.

The relation R ∪ {(4, 2)} is the relation of the partition {{1, 3}, {2, 4}}, so it is an equivalence relation. Hence it is the smallest one, and its classes are [1] = [3] = {1, 3} and [2] = [4] = {2, 4}. (c) R is not a partial order because it is not antisymmetric.

If (1, 3) is removed, what remains is still reflexive, becomes antisymmetric, and is still transitive because there are no longer any chains of two pairs that do not involve some (t, t). The same is true if (3, 1) is removed instead. (Chapter 10)

</details>

**28.** A DFA with alphabet {0, 1} has states A, B, C, start state A, and set of accepting states {C}. Its transition function is as follows.

| State | Reading 0 | Reading 1 |
|---|---|---|
| A | B | A |
| B | B | C |
| C | B | A |

(a) For each of the strings 1101, 0110, 001, and ε, write the sequence of states and decide whether the string is accepted.

(b) Explain the meaning of each state, then find the language of this DFA and write a regular expression for it.

<details>
<summary>Answer 28</summary>

(a) 1101 is accepted, 0110 is rejected, 001 is accepted, ε is rejected.

(b) The language is the set of strings that end in 01, with regular expression `(0|1)*01`. (a) The sequences of states: 1101 gives A → A → A → B → C; 0110 gives A → B → C → A → B; 001 gives A → B → B → C; and ε stays in A, which is not an accepting state. (b) After reading w, the DFA is in B exactly when the last symbol of w is 0, in C exactly when w ends in 01, and in A otherwise, that is, when w is empty, w = 1, or w ends in 11.

The reason: reading 0 always leads to B, reading 1 from B leads to C (the last two symbols are 01), and reading 1 from A or C leads to A. Because only C accepts, the DFA accepts exactly the strings that end in 01. (Chapter 13)

</details>

**29.** (a) A simple graph has 14 edges. Four of its vertices have degree 4, and all other vertices have degree 3. How many vertices does it have?

(b) A tree has exactly 3 vertices of degree 3 and exactly 2 vertices of degree 2, while all other vertices are leaves. How many leaves and how many vertices does it have?

(c) Can a simple graph with 10 vertices have 46 edges?

<details>
<summary>Answer 29</summary>

(a) 8 vertices;

(b) 5 leaves and 10 vertices;

(c) impossible. (a) By the handshake lemma, the sum of the degrees is 2 × 14 = 28. The four vertices of degree 4 contribute 16, so the remaining 12 comes from vertices of degree 3, which makes 4 vertices. The total is 8.

Such a graph does exist. (b) Let L be the number of leaves, so the number of vertices is n = 5 + L. A tree with n vertices has n - 1 edges, so the sum of the degrees is 2(n - 1) = 2(4 + L) = 8 + 2L.

On the other hand, the sum of the degrees is 3 × 3 + 2 × 2 + L = 13 + L. From 13 + L = 8 + 2L we get L = 5 and n = 10. (c) In a simple graph, each vertex is adjacent to at most 9 other vertices, so its degree is at most 9.

By the handshake lemma, 2|E| ≤ 10 × 9 = 90, so |E| ≤ 45. This bound is reached by K₁₀, which has 10 × 9/2 = 45 edges. So 46 edges are impossible. (Chapter 12)

</details>

**30.** On ℤ, define a ~ b if 5 | (a² - b²). Prove that ~ is an equivalence relation. Then find how many equivalence classes there are, and write out each class.

<details>
<summary>Answer 30</summary>

~ is an equivalence relation with exactly 3 classes: [0] = {n ∈ ℤ : n ≡ 0 (mod 5)}, [1] = {n ∈ ℤ : n ≡ 1 or n ≡ 4 (mod 5)}, and [2] = {n ∈ ℤ : n ≡ 2 or n ≡ 3 (mod 5)}.

**Proof.** Reflexive: for a ∈ ℤ, a² - a² = 0 = 5 × 0, so a ~ a.

Symmetric: if a ~ b, then a² - b² = 5k for some k ∈ ℤ, so b² - a² = 5(-k) with -k ∈ ℤ, and therefore b ~ a.

Transitive: if a ~ b and b ~ c, then a² - b² = 5k and b² - c² = 5l for some k, l ∈ ℤ.

Adding the two gives a² - c² = 5(k + l) with k + l ∈ ℤ, so a ~ c. Hence ~ is an equivalence relation. ■

For the classes, a ~ b means a² ≡ b² (mod 5), that is, a² and b² have the same remainder when divided by 5 (Chapter 9).

If a ≡ r (mod 5), the multiplication property of congruence gives a² ≡ r² (mod 5).

For r = 0, 1, 2, 3, 4, the remainder of r² divided by 5 is 0, 1, 4, 4, 1. So the remainder of a² is 0 if a ≡ 0, 1 if a ≡ 1 or 4, and 4 if a ≡ 2 or 3.

Because these three remainders are different, there are exactly three classes. For example, [1] = {..., -6, -4, -1, 1, 4, 6, 9, ...} and [2] = {..., -7, -3, -2, 2, 3, 7, 8, ...}.

Watch out: in the transitive part, add the two equations, do not multiply them. (Chapter 10 and Chapter 9)

</details>

**31.** Prove that among any 7 integers a₁, a₂, ..., a₇ there are two, aᵢ and aⱼ with i ≠ j, whose sum or difference is divisible by 10. Also show that 6 integers are not enough.

<details>
<summary>Answer 31</summary>

The statement is true, and the example 0, 1, 2, 3, 4, 5 shows that 6 numbers are not enough.

**Proof.** Split the set of remainders {0, 1, ..., 9} into six disjoint boxes: {0}, {5}, {1, 9}, {2, 8}, {3, 7}, and {4, 6}. Put each aᵢ into the box that contains its remainder when divided by 10.

There are 7 numbers and 6 boxes, and 7 > 6, so by the pigeonhole principle there are two indexes i ≠ j such that aᵢ and aⱼ go into the same box.

Write aᵢ = 10q + r and aⱼ = 10q' + r' with q, q' integers and r, r' the respective remainders.

Case 1: r = r'. Then aᵢ - aⱼ = 10(q - q'), so 10 | (aᵢ - aⱼ). Case 2: r ≠ r'.

The boxes {0} and {5} contain only one remainder, so the box is one of {1, 9}, {2, 8}, {3, 7}, {4, 6}, and r + r' = 10. Then aᵢ + aⱼ = 10(q + q') + 10 = 10(q + q' + 1), so 10 | (aᵢ + aⱼ). ■

For 0, 1, 2, 3, 4, 5: the difference of two different numbers among them has absolute value 1 to 5, and their sum is 1 to 9, so none of these is divisible by 10.

Watch out: choose the boxes so that "same box" gives the conclusion directly; the usual ten remainder boxes do not work because 7 < 10. (Chapter 11 and Chapter 8)

</details>

**32.** The numbers 1, 2, 3, ..., 10 are written on a board. In one step, you erase two of the numbers on the board, say a and b (their values may be equal), and write |a - b|. After 9 steps one number is left.

(a) Prove that the last number is odd, so it cannot be 0.  
(b) Show a sequence of steps that makes the last number equal to 1.

<details>
<summary>Answer 32</summary>

(a) The last number is always odd.  
(b) An example sequence is below.

**Proof.** (a) View this process as a state machine. A state is the collection of nonnegative integers on the board (the same number may appear more than once), the start state is 1, 2, ..., 10, and each transition replaces two entries a and b with |a - b|.

Define the predicate P: "the sum of all the numbers on the board is odd". The start state satisfies P because 1 + 2 + ... + 10 = 55 = 2 × 27 + 1.

Suppose P is true in some state with sum S, so S = 2t + 1 for some integer t.

In one transition, name the two erased numbers so that a ≥ b. Then |a - b| = a - b, and the new sum is S - a - b + (a - b) = S - 2b = 2(t - b) + 1, which is odd. So P is preserved by every transition.

By the invariant principle, P is true in every reachable state. Each step reduces the number of entries on the board by 1, so after 9 steps exactly one number x is left, and the sum of all the numbers on the board is x itself.

Because P is true, x is odd, and in particular x ≠ 0. ■

(b) Pair 10 with 9, 8 with 7, 6 with 5, 4 with 3, and 2 with 1. These five steps leave five 1s. Pair two 1s to get 0, then two more 1s to get 0, so the board contains 0, 0, 1.

Pair the two 0s to get 0, then 0 and 1 to get 1. The total is 5 + 2 + 2 = 9 steps, and the last number is 1.

Watch out: an invariant must hold for every choice of a and b, not only for the choices you tried. (Chapter 13)

</details>

## Grade yourself

Score each problem with the following rules, then add up the scores.

- **Non-proof problems** (21 problems): 2 if all parts are correct, 1 if more than half of the parts are correct or there is only one small arithmetic mistake, and 0 otherwise.
- **Proof problems** (11 problems: 8, 9, 12, 13, 14, 16, 17, 23, 30, 31, 32): 0 to 3 according to the rubric below. Extra parts in the same problem, such as the counterexamples in Problems 9 and 12 or the list of classes in Problem 30, count toward that 0 to 3 score.

Rubric for proof problems:

- **3**: the proof is complete and valid. Every variable is introduced, every step follows from a definition or a result that you name, and no case is missing. A proof that differs from the answer given still earns 3 if it is valid.
- **2**: the strategy and the main steps are correct, but there is one small gap, for example one reason is not stated or one easy case is not written.
- **1**: the technique and the opening assumption are right, but there is a wrong step, an important missing case, a missing base case, or the proof stops halfway.
- **0**: blank, only checks a few numerical examples, starts from the conclusion, or uses the very thing to be proved.

Grade honestly and a bit strictly, as if you were a grader who does not know the writer. If you hesitate between two scores, take the lower one.

The maximum score for each part:

| Part | Problems | Maximum score |
|---|---|---|
| A: Logic and sets | 1 to 9 | 20 |
| B: Proof techniques and induction | 10 to 17 | 21 |
| C: Number theory | 18 to 24 | 15 |
| D: Relations, functions, graphs, state machines | 25 to 32 | 19 |
| Total | 32 problems | 75 |

Your proof score is the sum of the scores of the eleven proof problems, at most 33.

| Total score | Meaning | What to do next |
|---|---|---|
| 60 to 75, proof score at least 24, and every part at least half of its maximum | Ready for Stage 2 | Fix the problems you got wrong by rereading their chapters, then move on. |
| 60 to 75, but the proof score is below 24 or some part is below half | Strong at calculation, not yet steady at writing proofs | Rewrite every proof that scored below 3 without looking at the answer, then do extra proof exercises as described below. |
| 45 to 59 | Almost ready, but there are still gaps | Review the chapter of each problem where you lost points, redo the Challenging exercises in that chapter, then repeat this review about two weeks later. |
| 0 to 44 | You need more review | Find the part with the lowest score and review its chapters from the lowest number up, one chapter every few days. This is not a failure, only a sign that you need more time. |

The threshold of 24 out of 33 for proofs is separate on purpose. Stage 2 involves a lot of reading and writing proofs, so a high calculation score cannot make up for proofs that are not yet solid. Also look at the kind of mistakes you make.

If your proofs often score 1 because of steps without a reason, practice the habit of writing "by the definition of ..." or "because ..." on every line.

If they often score 0 because you do not know where to start, review the proof templates in Chapters 4 to 7 and the self-explanation exercises in their examples.

For extra practice, *Book of Proof* provides solutions to the odd-numbered exercises.

Do five to ten odd-numbered exercises from the chapters that match your mistakes: Sets and Logic for Part A; Direct Proof, Contrapositive Proof, Proof by Contradiction, Disproof, and Mathematical Induction for Part B; Relations, Functions, and Cardinality of Sets for the relations and functions in Part D. For number theory, graphs, and state machines, use the problems in the chapters Number Theory, Simple Graphs, and State Machines of MCS.

After that, do this review again from the beginning and compare your scores.

---

[← Chapter 13](13-state-machines-and-invariants.md) · [All chapters](README.md)
