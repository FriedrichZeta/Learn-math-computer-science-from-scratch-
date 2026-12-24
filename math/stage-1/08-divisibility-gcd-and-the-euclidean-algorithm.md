# Chapter 8. Divisibility, GCD, and the Euclidean algorithm

[← Chapter 7](07-mathematical-induction.md) · [All chapters](README.md) · [Chapter 9 →](09-modular-arithmetic.md)

> [!NOTE]
> In Stage 0 you found the GCD through prime factorization. After this chapter, you will be able to find the GCD with the Euclidean algorithm, which is much faster, write the GCD as a linear combination, and prove the basic properties of divisibility.
>
> You will also understand why prime factorization is always unique and when the equation ax + by = c has integer solutions.
>
> **Prerequisites:** Chapter 4 (the definitions of a | b and prime), Chapters 5 and 6 (proof by cases and by contradiction), Chapter 7 (induction, the well-ordering principle, and the existence of prime factorizations), plus GCD, LCM, and the `%` operator from Stage 0.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Divisibility, a reminder](#divisibility-a-reminder)
  - [The division algorithm](#the-division-algorithm)
  - [The GCD, formally](#the-gcd-formally)
  - [The key lemma and the Euclidean algorithm](#the-key-lemma-and-the-euclidean-algorithm)
  - [Bézout's identity and the extended Euclidean algorithm](#bézouts-identity-and-the-extended-euclidean-algorithm)
  - [Relatively prime numbers and Euclid's lemma](#relatively-prime-numbers-and-euclids-lemma)
  - [The fundamental theorem of arithmetic](#the-fundamental-theorem-of-arithmetic)
  - [The LCM](#the-lcm)
  - [Linear Diophantine equations](#linear-diophantine-equations)
- [Worked examples](#worked-examples)
  - [Example 1: Division with a negative number](#example-1-division-with-a-negative-number)
  - [Example 2: GCD, Bézout, and LCM of 1071 and 462](#example-2-gcd-bézout-and-lcm-of-1071-and-462)
  - [Example 3: Two numbers that are always relatively prime](#example-3-two-numbers-that-are-always-relatively-prime)
  - [Example 4: Two relatively prime divisors](#example-4-two-relatively-prime-divisors)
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

The GCD shows up when you simplify fractions, split items into groups of equal size, or work out when two repeating schedules meet.

The Euclidean algorithm is one of the oldest algorithms still in use, and a good example of a fast one: the number of steps is at most proportional to the number of digits, not to the size of the numbers.

In computer science, its extended version is used to find modular inverses (Chapter 9), which are a foundation of RSA cryptography.

In machine learning, number theory is rarely used directly. But the operations `%` and `//` appear everywhere, for example when splitting data into batches or in hash functions, and this chapter explains their exact rules.

## Core concepts

### Divisibility, a reminder

From Chapter 4: for integers a ≠ 0 and b, a | b means b = ac for some integer c.

For example, 6 | 18 because 18 = 6 × 3, and every a ≠ 0 divides 0 because 0 = a × 0.

Chapter 4 also proved: if a | b and a | c, then a | (bx + cy) for all integers x, y. The form bx + cy is called a **linear combination** of b and c.

One more fact: if d | a and a ≠ 0, then |d| ≤ |a|. The reason is that a = dc with c a nonzero integer, so |c| ≥ 1 and |a| = |d| × |c| ≥ |d|. So a nonzero number has only finitely many divisors.

### The division algorithm

Dividing 17 by 5 gives 17 = 3 × 5 + 2: quotient 3 and remainder 2. For negative numbers, we still require the remainder to be nonnegative: -7 = (-3) × 3 + 2, not (-2) × 3 - 1.

In Python, `-7 // 3` gives -3 and `-7 % 3` gives 2, which matches this rule. Be careful: C and Java give -2 and -1.

> **Theorem (division algorithm).** For every integer a and every integer b > 0, there is exactly one pair of integers q and r with a = qb + r and 0 ≤ r < b.

The number q is called the **quotient** and r is called the **remainder**. This remainder is written a mod b, so -7 mod 3 = 2. For b > 0, Python computes q with `a // b` and r with `a % b`.

**Proof.** Existence. Let S = {a - xb : x ∈ ℤ and a - xb ≥ 0}.

With x = -|a| we get a + |a|b ≥ a + |a| ≥ 0, so S is not empty. If 0 ∈ S, take r = 0.

If not, S ⊆ ℕ, and by the well-ordering principle (Chapter 7) S has a least element r. In both cases r = a - qb for some q ∈ ℤ, and r ≥ 0.

Suppose, for contradiction, that r ≥ b. Then r - b = a - (q + 1)b ≥ 0 is also in S, yet r - b < r. This contradicts the choice of r as the least element, so 0 ≤ r < b.

Uniqueness. Suppose a = qb + r = q'b + r' with 0 ≤ r, r' < b. Then r' - r = b(q - q'), so r' - r is a multiple of b and -b < r' - r < b.

If q - q' ≠ 0, then |r' - r| = b × |q - q'| ≥ b, which is impossible. So q = q', and then r = r'. ■

> **Corollary (parity).** Every integer n is even or odd, and not both.

**Proof.** Let n be an integer. Apply the division algorithm with a = n and b = 2: there is exactly one pair of integers q, r with n = 2q + r and 0 ≤ r < 2, so r = 0 or r = 1.

If r = 0, then n = 2q is even. If r = 1, then n = 2q + 1 is odd. So n is even or odd.

Suppose, for contradiction, that n is both even and odd, that is, n = 2k and n = 2j + 1 for some integers k and j.

Then (q, r) = (k, 0) and (q, r) = (j, 1) are two different pairs that both satisfy n = 2q + r with 0 ≤ r < 2. This contradicts uniqueness, so n is not both even and odd. ■

This corollary keeps the promise made in Chapter 4 and Chapter 5: the parity fact that we accepted there is now proved from the division algorithm (the "not both" part was also proved by contradiction in Chapter 6).

With b = 3, the same method gives the fact used in Chapter 6: every integer has the form 3k, 3k + 1, or 3k + 2.

### The GCD, formally

The positive divisors of 12 are 1, 2, 3, 4, 6, 12, and the positive divisors of 18 are 1, 2, 3, 6, 9, 18. Their greatest common divisor is 6.

> **Definition (GCD).** Let a and b be integers that are not both zero. The **greatest common divisor** of a and b, written gcd(a, b), is the greatest integer d with d | a and d | b.

The GCD always exists: 1 is a common divisor, and by the fact above there are only finitely many common divisors. So gcd(a, b) ≥ 1. Signs do not matter, for example gcd(-12, 18) = 6.

For a ≠ 0 we have gcd(a, 0) = |a|, because every divisor of a divides 0 and the greatest divisor of a is |a|. The value gcd(0, 0) is not defined, although `math.gcd(0, 0)` in Python returns 0 by convention.

> **Definition (relatively prime).** The numbers a and b are called **relatively prime** if gcd(a, b) = 1. An example is 8 and 15, even though neither of them is prime.

### The key lemma and the Euclidean algorithm

The common divisors of 252 and 198 are exactly the same as the common divisors of 198 and 54, because 252 = 1 × 198 + 54. This is the idea of the Euclidean algorithm.

> **Lemma.** Let a, b, q, r be integers with b ≠ 0 and a = qb + r. Then gcd(a, b) = gcd(b, r). In particular, for b > 0 we have gcd(a, b) = gcd(b, a mod b).

**Proof.** We show that a, b and b, r have the same common divisors. If d | a and d | b, then d divides the linear combination a × 1 + b × (-q) = r.

Conversely, if d | b and d | r, then d divides qb + r = a. So the two sets of common divisors are equal, and therefore their greatest elements are equal too. ■

The **Euclidean algorithm** for integers a and b > 0 works as follows.

1. Divide a by b: a = qb + r with 0 ≤ r < b.
2. If r = 0, the answer is b.
3. If r ≠ 0, replace (a, b) with (b, r), then go back to step 1.

For gcd(252, 198):

| Step | Division | Remainder |
|---|---|---|
| 1 | 252 = 1 × 198 + 54 | 54 |
| 2 | 198 = 3 × 54 + 36 | 36 |
| 3 | 54 = 1 × 36 + 18 | 18 |
| 4 | 36 = 2 × 18 + 0 | 0 |

So gcd(252, 198) = gcd(198, 54) = gcd(54, 36) = gcd(36, 18) = gcd(18, 0) = 18. Figure 8.1 shows the same steps as cutting squares out of a rectangle.

![Figure 8.1](images/ch08-euclid-squares.png)

*Figure 8.1. A 252 × 198 rectangle is cut into squares that are as large as possible; the last squares are 18 × 18, which is gcd(252, 198).*

This algorithm is guaranteed to stop, because the remainders strictly decrease and stay nonnegative: 54 > 36 > 18 > 0. A strictly decreasing sequence of nonnegative integers cannot go on forever.

The answer is correct, because by the lemma the value of the gcd does not change from row to row, and at the end gcd(d, 0) = d.

```python
def gcd(a, b):
    while b != 0:
        a, b = b, a % b      # (a, b) becomes (b, a mod b)
    return abs(a)

print(gcd(252, 198), gcd(-12, 18), gcd(7, 0))   # 18 6 7
```

This algorithm is very fast. Lamé's theorem (not proved here) says that the number of division steps is at most five times the number of digits of the smaller number. Even 30-digit numbers are finished in at most 150 steps.

### Bézout's identity and the extended Euclidean algorithm

Read the table above from bottom to top. From row 3, 18 = 54 - 1 × 36. From row 2, 36 = 198 - 3 × 54. From row 1, 54 = 252 - 1 × 198. Substitute one at a time:

```math
\begin{aligned}
18 &= 54 - 1 \times 36 = 54 - (198 - 3 \times 54) = 4 \times 54 - 198 \\
   &= 4 \times (252 - 198) - 198 = 252 \times 4 + 198 \times (-5).
\end{aligned}
```

Check: 1,008 - 990 = 18. So the GCD can be written as a linear combination of the two numbers.

> **Theorem (Bézout's identity).** Let a and b be integers that are not both zero. Then there are integers x and y with ax + by = gcd(a, b). In fact, gcd(a, b) is the smallest positive integer of the form ax + by.

**Proof.** Let S = {ax + by : x, y ∈ ℤ and ax + by > 0}.

With x = a and y = b we get a² + b² > 0, so S ⊆ ℕ is not empty. By the well-ordering principle, S has a least element d = ax₀ + by₀. We show that d = gcd(a, b).

First, d | a. By the division algorithm, a = qd + r with 0 ≤ r < d. Then r = a - q(ax₀ + by₀) = a(1 - qx₀) + b(-qy₀) also has the form ax + by.

If r > 0, then r ∈ S and r < d, which contradicts the choice of d as the least element. So r = 0 and d | a.

In the same way, d | b. So d is a common divisor, and therefore d ≤ gcd(a, b).

Second, let g = gcd(a, b). Since g | a and g | b, g divides the linear combination ax₀ + by₀ = d. Since d > 0, the fact at the start of this chapter gives g ≤ d. So d = g. ■

The **extended Euclidean algorithm** finds x and y along the way. It keeps two rows of the form "remainder = x × (original a) + y × (original b)" and updates them with the same quotients. The following function is meant for a, b ≥ 0.

```python
def extended_gcd(a, b):
    x0, y0, x1, y1 = 1, 0, 0, 1   # a = 1*a + 0*b and b = 0*a + 1*b
    while b != 0:
        q = a // b
        a, b = b, a - q * b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return a, x0, y0               # gcd, x, y

print(extended_gcd(252, 198))      # (18, 4, -5)
```

### Relatively prime numbers and Euclid's lemma

> **Corollary.** gcd(a, b) = 1 if and only if there are integers x, y with ax + by = 1.

**Proof.** The direction (⇒) is Bézout's identity. For the direction (⇐), suppose ax + by = 1. Every positive common divisor d of a and b divides ax + by = 1, so d ≤ 1. Hence gcd(a, b) = 1. ■

> **Lemma.** Let a, b, c be integers with a ≠ 0. If a | bc and gcd(a, b) = 1, then a | c.

**Proof.** By the corollary above, ax + by = 1 for some integers x, y. Multiply by c: c = acx + bcy. Since a | bc, write bc = at with t an integer. Then c = a(cx) + a(ty) = a(cx + ty), so a | c. ■

> **Theorem (Euclid's lemma).** If p is prime and p | ab, then p | a or p | b.

**Proof.** If p | a, we are done. Suppose p ∤ a.

The only positive divisors of p are 1 and p, and p is not a divisor of a. So the only positive common divisor of p and a is 1, which means gcd(p, a) = 1. By the previous lemma, p | ab gives p | b. ■

The condition that p is prime matters: 6 | 4 × 9 = 36, but 6 ∤ 4 and 6 ∤ 9. By induction on the number of factors, Euclid's lemma extends: if p is prime and p | a₁a₂...aₙ, then p divides at least one of the aᵢ.

### The fundamental theorem of arithmetic

**Fundamental theorem of arithmetic.** Every integer n ≥ 2 can be written as a product of primes, n = p₁ × p₂ × ... × pᵣ with r ≥ 1, and this way of writing it is unique if the order of the factors is ignored.

Existence was already proved in Chapter 7 by strong induction (a prime counts as a product of one prime). This is the reason 1 is not considered prime: if 1 were prime, 6 = 2 × 3 = 1 × 2 × 3 would be written in two ways.

**Proof of uniqueness.** Suppose, for contradiction, that some number can be written in two different ways.

By the well-ordering principle there is a smallest one, call it n, with n = p₁ × ... × pᵣ = q₁ × ... × qₛ where the two lists are not the same as unordered lists.

Since p₁ | q₁ × ... × qₛ, the extended form of Euclid's lemma gives p₁ | qⱼ for some j. Since qⱼ is prime and p₁ > 1, we have p₁ = qⱼ.

Cross out p₁ from the first list and qⱼ from the second list. The two remaining lists are still different, and both have the product n/p₁.

If r = 1, then n/p₁ = 1, so the rest of the second list is also empty and the two original lists were the same, a contradiction.

If r ≥ 2, then 2 ≤ n/p₁ < n, and n/p₁ can be written in two different ways. This contradicts the choice of n as the smallest. ■

### The LCM

> **Definition (LCM).** For positive integers a and b, the **least common multiple** lcm(a, b) is the smallest positive integer m with a | m and b | m.

> **Theorem.** For positive integers a and b, gcd(a, b) × lcm(a, b) = ab.

**Proof.** Let g = gcd(a, b) and write a = ga', b = gb'. From Bézout, g = ax + by, so dividing by g gives 1 = a'x + b'y, and therefore gcd(a', b') = 1.

Let m = ga'b'. Then m = ab' = a'b, so m is a positive common multiple of a and b.

Let M be any positive common multiple. Write M = ak = ga'k and M = bs = gb's. Then a'k = b's, so b' | a'k.

Since gcd(b', a') = 1, the lemma gives b' | k, say k = b't. So M = ga'b't = mt, and t ≥ 1 because M and m are positive. Then M ≥ m, and therefore lcm(a, b) = m = ab/g. ■

Example: lcm(252, 198) = 252 × 198/18 = 2,772. Check: 2,772 = 252 × 11 = 198 × 14.

### Linear Diophantine equations

You have plenty of Rp200 and Rp500 coins (Rp is the Indonesian rupiah). Can you pay exactly Rp1,300? Rp1,250? This is the problem of finding integers x, y with 200x + 500y = c. An equation like this is called a **linear Diophantine equation**.

> **Theorem.** Let a, b be integers that are not both zero and let c be an integer. The equation ax + by = c has an integer solution if and only if gcd(a, b) | c.

**Proof.** Let g = gcd(a, b). (⇒) If ax + by = c for some integers x, y, then g divides the linear combination ax + by, which is c. (⇐) If g | c, write c = gt.

By Bézout, ax₀ + by₀ = g for some x₀, y₀. Multiply by t: a(x₀t) + b(y₀t) = c. ■

Since gcd(200, 500) = 100 and 100 ∤ 1,250, Rp1,250 is impossible. For Rp1,300, divide by 100: 2x + 5y = 13. One solution is (4, 1): four Rp200 coins and one Rp500 coin.

If (x, y) is a solution, then so is (x + 5, y - 2), because 2 × 5 - 5 × 2 = 0. It can be proved that all solutions have the form (4 + 5t, 1 - 2t) with t ∈ ℤ (Figure 8.2).

![Figure 8.2](images/ch08-diophantine-points.png)

*Figure 8.2. The integer points on the line 2x + 5y = 13 are equally spaced, each shifted by (5, -2); only (4, 1) has both coordinates nonnegative.*

Negative solutions have a meaning too. The equation 2x + 5y = 1 is satisfied by x = -2, y = 1: pay with one Rp500 coin and get two Rp200 coins back as change, so you pay Rp100. The theorem guarantees integer solutions; the nonnegative condition has to be checked separately.

## Worked examples

### Example 1: Division with a negative number

Find q and r for a = -23 and b = 5.

1. Find the greatest multiple of 5 that does not exceed -23. The multiples are ..., -30, -25, -20, ...; the greatest one that is ≤ -23 is -25 = (-5) × 5. So q = -5.
2. The remainder is r = -23 - (-25) = 2, and 0 ≤ 2 < 5 meets the condition.
3. So -23 = (-5) × 5 + 2. Writing -23 = (-4) × 5 - 3 is not valid because the remainder is negative.

In Python, `divmod(-23, 5)` gives `(-5, 2)`. For a = 23 we get 23 = 4 × 5 + 3.

### Example 2: GCD, Bézout, and LCM of 1071 and 462

1. 1071 = 2 × 462 + 147.
2. 462 = 3 × 147 + 21.
3. 147 = 7 × 21 + 0. The remainder is zero, so gcd(1071, 462) = 21.
4. Work backward: 21 = 462 - 3 × 147 = 462 - 3 × (1071 - 2 × 462) = 7 × 462 - 3 × 1071.
5. Check: 7 × 462 - 3 × 1071 = 3,234 - 3,213 = 21.
6. lcm(1071, 462) = 1071 × 462/21 = 23,562. Check: 23,562 = 1071 × 22 = 462 × 51.

### Example 3: Two numbers that are always relatively prime

> **Proposition.** For every integer n, gcd(3n + 2, 5n + 3) = 1.

On scratch paper, look for a combination that cancels n: multiply 3n + 2 by 5 and 5n + 3 by 3, then subtract.

**Proof.** Let n be an integer. Note that 5(3n + 2) + (-3)(5n + 3) = 15n + 10 - 15n - 9 = 1. So there are integers x = 5 and y = -3 with (3n + 2)x + (5n + 3)y = 1.

By the corollary of Bézout's identity, gcd(3n + 2, 5n + 3) = 1. ■

**Self-explanation.**

(a) Why do we look for a combination that cancels n?

(b) Why is it enough to find one pair x, y that gives 1, even though the GCD is defined as the greatest divisor?

<details>
<summary>Answer: the self-explanation question</summary>

(a) So that the result is a fixed number that does not depend on n. The result 1 immediately gives GCD 1 for all n at once.

(b) Because of the corollary of Bézout's identity: every positive common divisor divides that linear combination, which is 1, so no common divisor is greater than 1.

</details>

### Example 4: Two relatively prime divisors

> **Proposition.** Let a, b, c be integers with a, b ≠ 0. If a | c, b | c, and gcd(a, b) = 1, then ab | c.

**Proof.** Since a | c, there is an integer s with c = as. Since b | c, we have b | as.

Since gcd(b, a) = 1, the lemma gives b | s, so s = bt for some integer t. Then c = abt, and therefore ab | c. ■

The relatively prime condition matters: 4 | 12 and 6 | 12, but 24 ∤ 12, because gcd(4, 6) = 2.

**Self-explanation.**

(a) The lemma we used says "if a | bc and gcd(a, b) = 1, then a | c". Which letters play the roles of a, b, c when it is used in this proof?

(b) Why is the condition a, b ≠ 0 needed?

<details>
<summary>Answer: the self-explanation question</summary>

(a) The role of a is played by b, the role of b by a, and the role of c by s: from b | as and gcd(b, a) = 1 we get b | s.

(b) Because a | c and b | c are defined only for nonzero divisors (Chapter 4), and the lemma also needs a nonzero divisor.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

Find gcd(390, 72) and integers x, y with 390x + 72y = gcd(390, 72).

1. 390 = \_\_\_ × 72 + 30.
2. 72 = 2 × 30 + \_\_\_.
3. 30 = 2 × 12 + \_\_\_.
4. 12 = 2 × 6 + 0, so gcd(390, 72) = \_\_\_.
5. Work backward: 6 = 30 - 2 × 12 = 30 - 2 × (72 - 2 × 30) = \_\_\_ × 30 - 2 × 72.
6. Replace 30 = 390 - 5 × 72: 6 = 5 × 390 - \_\_\_ × 72.

<details>
<summary>Answer: the blanks in Example A</summary>

In order: 5; 12; 6; 6; 5; 27. Step 5: 30 - 2 × 72 + 4 × 30 = 5 × 30 - 2 × 72.

Step 6: 5 × (390 - 5 × 72) - 2 × 72 = 5 × 390 - 27 × 72. Check: 1,950 - 1,944 = 6.

</details>

### Example B

> **Proposition.** Let a, b, c be integers with c ≠ 0. If gcd(a, b) = 1 and c | a, then gcd(c, b) = 1.

**Proof.** Since gcd(a, b) = 1, the corollary of Bézout's identity gives integers x, y with \_\_\_ = 1. Since c | a, write a = \_\_\_ for some integer k.

Substituting gives c(\_\_\_) + by = 1. So c and b have a linear combination that equals \_\_\_, and by the same corollary gcd(c, b) = 1. ■

<details>
<summary>Answer: the blanks in Example B</summary>

In order: ax + by; ck; kx; 1. From a = ck, ax + by = ckx + by = c(kx) + by = 1.

</details>

## Common mistakes

**Thinking that `%` in Python is the same as in C.**

❌ **Wrong:** thinking that `-7 % 3` is -1 and `-7 // 3` is -2, as in C or Java. Python rounds the quotient down so that the remainder satisfies 0 ≤ r < b.

✅ **Correct:** `-7 // 3` is -3 and `-7 % 3` is 2, because -7 = (-3) × 3 + 2.

**A remainder outside the range.**

❌ **Wrong:** "23 = 6 × 3 + 5, so the remainder of 23 divided by 3 is 5". The remainder must satisfy 0 ≤ r < 3.

✅ **Correct:** 23 = 7 × 3 + 2, the remainder is 2.

**Euclid's lemma for a number that is not prime.**

❌ **Wrong:** "6 | 4 × 9, so 6 | 4 or 6 | 9". The lemma holds only for p prime.

✅ **Correct:** for a general number a, you need both a | bc and gcd(a, b) = 1 before you may conclude a | c.

**Reading Bézout backward.**

❌ **Wrong:** "252 × 1 + 198 × (-1) = 54, so gcd(252, 198) = 54". A linear combination can equal many numbers.

✅ **Correct:** from ax + by = d you can conclude only that gcd(a, b) | d. Only if d = 1 do you get gcd(a, b) = 1.

**A "proof" of the key lemma in one direction only.**

❌ **Wrong:** "If d | a and d | b, then d | r. So gcd(a, b) = gcd(b, r)." This shows only that common divisors of a, b are also common divisors of b, r, so gcd(a, b) ≤ gcd(b, r).

✅ **Correct:** also show the other direction, that d | b and d | r imply d | a.

**Using the two-number formula for three numbers.**

❌ **Wrong:** assuming that "GCD × LCM = product" also holds for three numbers. For 2, 2, 2, the GCD and the LCM are both 2, but 2 × 2 = 4 ≠ 8 = 2 × 2 × 2.

✅ **Correct:** the formula is only for two positive numbers.

## Recall check

Answer without looking, then check against the earlier parts of this chapter.

- State the division algorithm theorem, including the condition on the remainder.
- Write the key lemma of the Euclidean algorithm and the idea of its proof.
- What does Bézout's identity say? What can and cannot be concluded from ax + by = d?
- State Euclid's lemma. Give an example showing that the prime condition is needed.
- When does ax + by = c have an integer solution?
- How are gcd(a, b), lcm(a, b), and ab related?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Find the quotient and the remainder for (a) 100 divided by 7, (b) -100 divided by 7, (c) 7 divided by 100. Also write what `-100 // 7` and `-100 % 7` give in Python.

<details>
<summary>Answer 1</summary>

(a) q = 14, r = 2, because 100 = 14 × 7 + 2.

(b) q = -15, r = 5, because -100 = (-15) × 7 + 5, and -105 is the greatest multiple of 7 that is ≤ -100.

(c) q = 0, r = 7, because 7 = 0 × 100 + 7. Python: `-100 // 7` gives -15 and `-100 % 7` gives 5.

</details>

**2.** Compute gcd(84, 120) with the Euclidean algorithm, with a full table of steps. Compare it with the result of the prime factorization method from Stage 0.

<details>
<summary>Answer 2</summary>

gcd(84, 120) = 12. The steps: 120 = 1 × 84 + 36, 84 = 2 × 36 + 12, 36 = 3 × 12 + 0. This matches the prime factorization method from Stage 0: 84 = 2² × 3 × 7 and 120 = 2³ × 3 × 5, so GCD = 2² × 3 = 12.

</details>

**3.** Which pairs are relatively prime: (35, 48), (91, 65), (17, 51), (100, 63)?

<details>
<summary>Answer 3</summary>

(35, 48) and (100, 63) are relatively prime. On the other hand, gcd(91, 65) = 13 because 91 = 7 × 13 and 65 = 5 × 13, and gcd(17, 51) = 17 because 51 = 3 × 17.

</details>

**4.** Compute lcm(84, 120) with the formula gcd × lcm = ab.

<details>
<summary>Answer 4</summary>

lcm(84, 120) = 84 × 120/12 = 840, the same as the Stage 0 result.

</details>

### Medium

**5.** Compute gcd(1001, 357), then find integers x, y with 1001x + 357y = gcd(1001, 357).

<details>
<summary>Answer 5</summary>

gcd = 7, with x = 5 and y = -14. The steps: 1001 = 2 × 357 + 287, 357 = 1 × 287 + 70, 287 = 4 × 70 + 7, 70 = 10 × 7 + 0.

Backward: 7 = 287 - 4 × 70 = 287 - 4 × (357 - 287) = 5 × 287 - 4 × 357 = 5 × (1001 - 2 × 357) - 4 × 357 = 5 × 1001 - 14 × 357. Check: 5,005 - 4,998 = 7.

</details>

**6.** Prove that for every integer n, gcd(n, n + 2) is 1 or 2. Then prove that its value is 1 if n is odd.

<details>
<summary>Answer 6</summary>

**Proof.** Let n be an integer. The numbers n and n + 2 are not both zero, so d = gcd(n, n + 2) is defined and d ≥ 1.

Since d | n and d | (n + 2), d divides the linear combination (n + 2) - n = 2. The only positive divisors of 2 are 1 and 2, so d = 1 or d = 2.

If n is odd, then 2 ∤ n, so d ≠ 2 and d = 1. ■

</details>

**7.** Let p be prime and a an integer. Prove: if p | a², then p | a. Conclude that p² | a².

<details>
<summary>Answer 7</summary>

**Proof.** Since a² = a × a and p | a², Euclid's lemma gives p | a or p | a, that is, p | a. Write a = pt for some integer t. Then a² = p²t², so p² | a². ■

</details>

**8.** (a) Show that 6x + 9y = 100 has no integer solution.

(b) Museum tickets cost Rp7,000 for an adult and Rp4,000 for a child. A group pays exactly Rp57,000. Find all possible numbers of adults and children.

<details>
<summary>Answer 8</summary>

(a) gcd(6, 9) = 3 and 3 ∤ 100, so by the Diophantine theorem there is no integer solution.

(b) There are two possibilities: 3 adults and 9 children, or 7 adults and 2 children. The equation is 7x + 4y = 57 with x, y nonnegative integers. Since 7x ≤ 57, x is at most 8.

Trying x = 0 to 8, 57 - 7x is divisible by 4 only for x = 3 (36 left, y = 9) and x = 7 (8 left, y = 2).

</details>

### Challenging

**9.** Let a, b be integers that are not both zero. Prove that every common divisor c of a and b divides gcd(a, b).

<details>
<summary>Answer 9</summary>

**Proof.** By Bézout's identity, gcd(a, b) = ax + by for some integers x, y. Let c be a common divisor of a and b. Then c divides every linear combination of a and b, in particular ax + by. So c | gcd(a, b). ■

</details>

**10.** Find the mistake in the following proof. Claim: lcm(a, b) = ab for all positive integers a, b.

"Proof": ab = a × b, so a | ab. Also ab = b × a, so b | ab. So ab is a common multiple of a and b, and therefore lcm(a, b) = ab.

<details>
<summary>Answer 10</summary>

The proof shows only that ab is a common multiple, not that it is the least one. Counterexample: a = 4, b = 6 gives ab = 24, but 12 is also a common multiple, and lcm(4, 6) = 12.

The claim is true only if gcd(a, b) = 1, which agrees with the formula lcm = ab/gcd.

</details>

**11.** Recall the Fibonacci sequence from Chapter 7. Prove by induction that gcd(Fₙ, Fₙ₊₁) = 1 for every n ∈ ℕ.

<details>
<summary>Answer 11</summary>

**Proof.** Base case: gcd(F₁, F₂) = gcd(1, 1) = 1. Inductive step: let k ∈ ℕ and assume gcd(Fₖ, Fₖ₊₁) = 1. By definition, Fₖ₊₂ = 1 × Fₖ₊₁ + Fₖ, which is valid because k + 2 ≥ 3.

Since Fₖ₊₁ ≥ 1, and in particular Fₖ₊₁ ≠ 0, the key lemma with q = 1 gives gcd(Fₖ₊₂, Fₖ₊₁) = gcd(Fₖ₊₁, Fₖ).

Since the GCD does not depend on the order, gcd(Fₖ₊₁, Fₖ₊₂) = gcd(Fₖ, Fₖ₊₁) = 1. By the principle of induction, the statement is true for every n ∈ ℕ. ■

</details>

**12.** (Programming) Write a Python function `steps(a, b)` that counts the divisions in the Euclidean algorithm. What does it return for (144, 89) and for (1000, 999)? What do you notice about 144 and 89?

<details>
<summary>Answer 12</summary>

10 steps for (144, 89) and 2 steps for (1000, 999). One correct function:

```python
def steps(a, b):
    count = 0
    while b != 0:
        a, b = b, a % b
        count += 1
    return count

print(steps(144, 89), steps(1000, 999))   # 10 2
```

The numbers 144 and 89 are F₁₂ and F₁₁. Every quotient is 1 (except the last), so the remainders shrink very slowly: 55, 34, 21, ..., 1, 0. Consecutive Fibonacci numbers are the slowest case for their size, and 10 steps is exactly Lamé's bound, 5 × 2 digits.

</details>

### Mixed review

**13.** (Chapter 7) Prove by induction that 7 | (8ⁿ - 1) for every n ∈ ℕ.

<details>
<summary>Answer 13</summary>

**Proof.** Base case: 8¹ - 1 = 7 = 7 × 1.

Inductive step: let k ∈ ℕ and assume 8ᵏ - 1 = 7m for some integer m. Then 8ᵏ⁺¹ - 1 = 8 × 8ᵏ - 8 + 7 = 8(8ᵏ - 1) + 7 = 8 × 7m + 7 = 7(8m + 1). So 7 | (8ᵏ⁺¹ - 1).

By the principle of induction, 7 | (8ⁿ - 1) for every n ∈ ℕ. ■

</details>

**14.** (Chapter 5) Prove by cases that for every integer n, the remainder of n² divided by 4 is 0 or 1.

<details>
<summary>Answer 14</summary>

**Proof.** By the parity corollary, every integer n is even or odd. Case 1: n is even, n = 2k. Then n² = 4k² = 4 × k² + 0.

Case 2: n is odd, n = 2k + 1. Then n² = 4k² + 4k + 1 = 4(k² + k) + 1.

In both cases n² = 4q + r with r = 0 or r = 1, and 0 ≤ r < 4. By the uniqueness part of the division algorithm, r is the remainder of n² divided by 4. ■

</details>

## Further reading

- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Sections 9.1 to 9.4 (Divisibility, GCD, Fundamental Theorem of Arithmetic).
- [MIT 6.1200J, readings for each lecture](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/): lecture 8.
- Extra practice: the problems at the end of each MCS section listed above.

---

[← Chapter 7](07-mathematical-induction.md) · [All chapters](README.md) · [Chapter 9 →](09-modular-arithmetic.md)
