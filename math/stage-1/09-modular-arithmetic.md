# Chapter 9. Modular arithmetic

[← Chapter 8](08-divisibility-gcd-and-the-euclidean-algorithm.md) · [All chapters](README.md) · [Chapter 10 →](10-relations.md)

> [!NOTE]
> This chapter invites you to calculate like a clock: only the remainder matters. After this chapter, you will be able to work with congruences a ≡ b (mod n), prove their properties, compute large powers modulo n, and find modular inverses with the extended Euclidean algorithm.
>
> You will also understand check digits, the Caesar cipher, and a toy version of RSA.
>
> **Prerequisites:** Chapter 4 (a | b and its properties), Chapter 5 (proof by cases), Chapter 7 (induction), Chapter 8 (division algorithm, gcd, extended Euclidean algorithm, Bézout, Euclid's lemma).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Calculating like a clock](#calculating-like-a-clock)
  - [Definition of congruence](#definition-of-congruence)
  - [Reflexive, symmetric, transitive](#reflexive-symmetric-transitive)
  - [Adding, subtracting, multiplying](#adding-subtracting-multiplying)
  - [Powers by repeated squaring](#powers-by-repeated-squaring)
  - [Inverses modulo n](#inverses-modulo-n)
  - [Linear congruences](#linear-congruences)
  - [Fermat's little theorem](#fermats-little-theorem)
  - [Applications](#applications)
- [Worked examples](#worked-examples)
  - [Example 1: The inverse of 7 modulo 26](#example-1-the-inverse-of-7-modulo-26)
  - [Example 2: The last digit of 7²⁰²⁶](#example-2-the-last-digit-of-7²⁰²⁶)
  - [Example 3: Proving the divisibility tests for 9 and 3](#example-3-proving-the-divisibility-tests-for-9-and-3)
  - [Example 4: Sums of two squares](#example-4-sums-of-two-squares)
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

22:00 plus 5 hours is 03:00, not 27:00. If today is Monday, 15 days from now is a Tuesday, because 15 = 2 × 7 + 1. You already do modular arithmetic every day; this chapter makes it official.

In programming, the `%` operator appears everywhere: hash table indexes, repeating patterns, even and odd tests. ISBNs and credit card numbers use check digits based on a modulus to catch typing errors. RSA, one of the public-key systems behind HTTPS, is built on powers modulo n.

In machine learning you will meet *feature hashing* (words are mapped to column numbers by a hash modulo the number of columns) and pseudorandom number generators that use modular arithmetic. This chapter will not make you a cryptography expert, but it gives you a correct foundation for reading about all of these.

## Core concepts

### Calculating like a clock

On the clock in Figure 9.1 (where 12 is replaced with 0), moving forward 5 hours from 9 ends at the number 2. So 9 + 5 = 14 is "the same as" 2, because 14 and 2 differ by 12, exactly one full turn. The numbers 26 and -10 also point to 2.

![Figure 9.1](images/ch09-clock.png)

*Figure 9.1. A clock modulo 12: moving forward 5 steps from 9 ends at 2, because 14 and 2 differ by one full turn.*

### Definition of congruence

> **Definition (congruence).** Let n ∈ ℕ. The integers a and b are **congruent modulo n**, written a ≡ b (mod n), if n | (a - b). If not, we write a ≢ b (mod n). The number n is called the **modulus**.

So a ≡ b (mod n) means a - b = kn for some k ∈ ℤ.

Examples: 17 ≡ 5 (mod 12) because 17 - 5 = 12; -3 ≡ 9 (mod 12) because -3 - 9 = -12; but 20 ≢ 6 (mod 12) because 14 is not a multiple of 12. Also, x is even if and only if x ≡ 0 (mod 2).

From Chapter 8, every a ∈ ℤ can be written uniquely as a = qn + r with 0 ≤ r < n. This remainder r is written **a mod n**, the same as `a % n` in Python, also for negative a: -3 mod 12 = 9.

> **Theorem.** For n ∈ ℕ and a, b ∈ ℤ, a ≡ b (mod n) if and only if a mod n = b mod n.

**Proof.** Write a = q₁n + r₁ and b = q₂n + r₂ with q₁, q₂ ∈ ℤ and 0 ≤ r₁, r₂ < n.

If r₁ = r₂, then a - b = (q₁ - q₂)n, so n | (a - b).

Conversely, assume a - b = kn with k ∈ ℤ. Then r₁ - r₂ = (a - q₁n) - (b - q₂n) = jn with j = k - q₁ + q₂ ∈ ℤ.

From the bounds on the remainders, -n < r₁ - r₂ < n, so -n < jn < n and -1 < j < 1. The only integer in that range is 0, so r₁ = r₂. ■

As a result, every integer is congruent modulo n to exactly one of the numbers 0, 1, ..., n - 1, namely its remainder. Also keep these two apart: "a ≡ b (mod n)" is a **statement** (its value is T or F), while "a mod n" is a **number**.

### Reflexive, symmetric, transitive

> **Proposition.** For n ∈ ℕ and a, b, c ∈ ℤ: a ≡ a; if a ≡ b then b ≡ a; if a ≡ b and b ≡ c then a ≡ c (all mod n).

**Proof.** First, a - a = 0 × n. Second, if a - b = kn with k ∈ ℤ, then b - a = (-k)n.

Third, if a - b = kn and b - c = ln with k, l ∈ ℤ, then a - c = (a - b) + (b - c) = (k + l)n. In each case the difference is a multiple of n. ■

These three properties make congruence an equivalence relation, which Chapter 10 treats in general. In practice, this means that congruences may be chained like equalities: 38 ≡ 26 ≡ 14 ≡ 2 (mod 12).

### Adding, subtracting, multiplying

Modulo 12: 17 ≡ 5 and 23 ≡ 11. The sums 17 + 23 = 40 and 5 + 11 = 16 both have remainder 4.

The products 391 = 32 × 12 + 7 and 55 = 4 × 12 + 7 both have remainder 7. This is not a coincidence.

> **Theorem.** If a ≡ b (mod n) and c ≡ d (mod n), then a + c ≡ b + d, a - c ≡ b - d, and ac ≡ bd (all mod n).

**Proof.** By hypothesis, a = b + kn and c = d + ln for some k, l ∈ ℤ. Then (a + c) - (b + d) = (k + l)n.

For multiplication, ac = (b + kn)(d + ln) = bd + n(bl + dk + kln), and bl + dk + kln is an integer because ℤ is closed under + and ×, so n | (ac - bd). You will prove the subtraction part in Example B. ■

As a result, if a ≡ b (mod n) then aᵐ ≡ bᵐ (mod n) for every m ∈ ℕ.

The proof is by induction on m: for m = 1 this is the hypothesis, and if aᵏ ≡ bᵏ, the multiplication rule gives aᵏ⁺¹ = aᵏ × a ≡ bᵏ × b = bᵏ⁺¹.

> [!TIP]
> In short, **you may replace a number with its remainder at any time** in addition, subtraction, multiplication, and the base of a power. Example: 123 ≡ 4 and 456 ≡ 1 (mod 7), so 123 × 456 ≡ 4 (mod 7) without computing 56,088.

### Powers by repeated squaring

What is 3¹⁰⁰ mod 7? The number 3¹⁰⁰ has 48 digits. Use **repeated squaring**: keep squaring, and take the remainder at every step.

| Power | 3¹ | 3² | 3⁴ | 3⁸ | 3¹⁶ | 3³² | 3⁶⁴ |
|---|---|---|---|---|---|---|---|
| Remainder mod 7 | 3 | 2 | 4 | 2 | 4 | 2 | 4 |

Each box is the square of the box before it: 3² = 9 ≡ 2, 2² = 4, 4² = 16 ≡ 2, and so on. Since 100 = 64 + 32 + 4 (binary 1100100),

```math
3^{100} = 3^{64} \cdot 3^{32} \cdot 3^{4} \equiv 4 \cdot 2 \cdot 4 = 32 \equiv 4 \pmod{7}.
```

The number of multiplications is only about twice the number of binary digits of the exponent. Python does this with `pow(a, e, n)`. A homemade version:

```python
def power_mod(a, e, n):
    result, a = 1, a % n
    while e > 0:
        if e % 2 == 1:              # the last binary digit of e is 1
            result = (result * a) % n
        a = (a * a) % n             # square
        e = e // 2
    return result

print(power_mod(3, 100, 7), pow(3, 100, 7))   # 4 4
```

### Inverses modulo n

Notice that 2 × 3 ≡ 2 × 8 (mod 10), because 6 and 16 differ by 10, but 3 ≢ 8 (mod 10). So you cannot cancel factors carelessly. To know when you can, we need inverses.

Modulo 7, 3 × 5 = 15 ≡ 1, so multiplying by 5 undoes multiplying by 3. Modulo 10, the number 2 has no such partner, because 2x - 1 is always odd and never a multiple of 10.

> **Definition (inverse modulo n).** For n ∈ ℕ and a ∈ ℤ, an integer x is called an **inverse of a modulo n** if ax ≡ 1 (mod n).

An inverse is usually reported as a number between 0 and n - 1. In Figure 9.2, a row of a multiplication table contains a 1 exactly when the number of that row has an inverse.

![Figure 9.2](images/ch09-multiplication-tables.png)

*Figure 9.2. Multiplication tables modulo 7 and modulo 10; boxes with the value 1 are colored, and the rows without a 1 belong to numbers that have no inverse.*

> **Theorem.** For n ∈ ℕ and a ∈ ℤ, a has an inverse modulo n if and only if gcd(a, n) = 1.

**Proof.** Assume gcd(a, n) = 1. By Bézout's identity (Chapter 8), there are x, y ∈ ℤ with ax + ny = 1, so ax - 1 = n(-y) and ax ≡ 1 (mod n).

Conversely, assume ax - 1 = kn for some x, k ∈ ℤ, and let d = gcd(a, n).

Since d | a and d | n, by Chapter 4 d divides ax + n(-k) = 1. The only positive integer that divides 1 is 1, so d = 1. ■

This proof also gives a way to find the inverse: the extended Euclidean algorithm gives the x in ax + ny = 1, then you take x mod n (Example 1). In Python 3.8 and later, `pow(a, -1, n)` gives the inverse, or raises `ValueError` if there is no inverse.

Now the question of canceling is settled. Suppose gcd(c, n) = 1, c' is an inverse of c, and ca ≡ cb (mod n). Then a ≡ (c'c)a = c'(ca) ≡ c'(cb) = (c'c)b ≡ b. So **canceling the factor c is valid if gcd(c, n) = 1**.

### Linear congruences

A **linear congruence** has the form ax ≡ b (mod n). If gcd(a, n) = 1 and a' is an inverse of a, every solution satisfies x ≡ a'ax ≡ a'b, and conversely a(a'b) = (aa')b ≡ b. So the solution is unique: x ≡ a'b (mod n).

If d = gcd(a, n) > 1, the congruence is the same as the equation ax - nk = b, which by Chapter 8 has an integer solution if and only if d | b.

Example: 4x ≡ 6 (mod 10). The equation 4x - 6 = 10k is equivalent to 2x - 3 = 5k, that is, 2x ≡ 3 (mod 5).

The inverse of 2 modulo 5 is 3, so x ≡ 9 ≡ 4 (mod 5). In contrast, 4x ≡ 5 (mod 10) has no solution, because 2 ∤ 5.

### Fermat's little theorem

Notice that 2¹⁰ = 1,024 = 93 × 11 + 1, so 2¹⁰ ≡ 1 (mod 11). This pattern holds for every prime modulus, and it is known as **Fermat's little theorem**.

> **Theorem (Fermat's little theorem).** If p is prime and a ∈ ℤ with p ∤ a, then aᵖ⁻¹ ≡ 1 (mod p).

Using it: 3⁶ ≡ 1 (mod 7), and 100 = 6 × 16 + 4, so

```math
3^{100} = \left(3^{6}\right)^{16} \cdot 3^{4} \equiv 1^{16} \cdot 81 \equiv 4 \pmod{7},
```

the same as the result from repeated squaring. For a prime modulus p and p ∤ a, you may replace the exponent with its remainder modulo p - 1.

The idea of the proof (not given in full here): the remainders of a, 2a, ..., (p - 1)a turn out to be 1, 2, ..., p - 1 in a different order, and then the two products are compared. The full proof is in the number theory chapter of MCS.

### Applications

**Hashing.** A hash table with m slots puts key k at index k mod m, in Python often written `hash(key) % table_size`.

With m = 10, the keys 1,234, 14, and 24 all go to index 4, and this is called a collision. Exercise 12 shows why a prime table size is often recommended.

**ISBN-10.** A number d₁d₂...d₁₀ is valid if 10d₁ + 9d₂ + ... + 2d₉ + 1d₁₀ ≡ 0 (mod 11), where X means 10.

Example: for 0-306-40615-2, the sum is 0 + 27 + 0 + 42 + 24 + 0 + 24 + 3 + 10 + 2 = 132 = 12 × 11. Credit card numbers use a similar idea modulo 10 (the Luhn algorithm).

**Caesar cipher.** With A = 0, B = 1, ..., Z = 25, the letter x is encrypted as (x + 3) mod 26. HELLO (7, 4, 11, 11, 14) becomes (10, 7, 14, 14, 17), which is KHOOR.

The affine cipher (7x + 3) mod 26 needs the inverse of 7 modulo 26 for decryption (Example 1). Neither is secure, because the keys can be tried one by one.

**Toy RSA.** Choose the primes p = 5 and q = 11, so n = 55 and (p - 1)(q - 1) = 40.

The public key is the pair (n, e) = (55, 3), where gcd(3, 40) = 1, and the secret key d = 27 is the inverse of 3 modulo 40 (81 = 2 × 40 + 1).

The message m = 9 is encrypted as c = 9³ mod 55 = 14, and c²⁷ mod 55 brings back 9.

```python
n, phi, e = 5 * 11, 4 * 10, 3
d = pow(e, -1, phi)        # inverse of 3 modulo 40
c = pow(9, e, n)           # encrypt the message 9
print(d, c, pow(c, d, n))  # 27 14 9
```

A short program can check that (m³)²⁷ ≡ m (mod 55) for all m from 0 to 54. The general reason uses Fermat's theorem and is discussed in MCS.

To be honest: 55 = 5 × 11 can be factored instantly. Real RSA uses an n with hundreds of digits and extra steps to be secure.

## Worked examples

### Example 1: The inverse of 7 modulo 26

Run the Euclidean algorithm: 26 = 3 × 7 + 5, then 7 = 1 × 5 + 2, then 5 = 2 × 2 + 1, then 2 = 2 × 1 + 0.

The last nonzero remainder is 1, so gcd(7, 26) = 1 and the inverse exists. Work backward from the third equation, replacing the remainder 2 and then the remainder 5:

```math
\begin{aligned}
1 &= 5 - 2 \cdot 2 = 5 - 2\,(7 - 5) = 3 \cdot 5 - 2 \cdot 7 \\
  &= 3\,(26 - 3 \cdot 7) - 2 \cdot 7 = 3 \cdot 26 - 11 \cdot 7.
\end{aligned}
```

So 7 × (-11) ≡ 1 (mod 26), and the inverse of 7 is -11 mod 26 = 15. Check: 7 × 15 = 105 = 4 × 26 + 1.

Using it in the affine cipher: which letter is encrypted as G (6)? We need 7x + 3 ≡ 6, that is, 7x ≡ 3 (mod 26).

Multiply by 15: x ≡ 45 ≡ 19, the letter T. Check: 7 × 19 + 3 = 136 = 5 × 26 + 6.

### Example 2: The last digit of 7²⁰²⁶

The last digit is the remainder modulo 10. Compute: 7² = 49 ≡ 9, 7³ ≡ 9 × 7 = 63 ≡ 3, 7⁴ ≡ 3 × 7 = 21 ≡ 1 (mod 10).

Since 2026 = 4 × 506 + 2, the power and multiplication rules give 7²⁰²⁶ = (7⁴)⁵⁰⁶ × 7² ≡ 1 × 49 ≡ 9. So the last digit is 9.

Fermat cannot be used directly because 10 is not prime, but we found the pattern 7⁴ ≡ 1 ourselves.

### Example 3: Proving the divisibility tests for 9 and 3

> **Proposition.** Every natural number m is congruent modulo 9 to the sum of its digits S. As a result, 9 | m ⇔ 9 | S, and 3 | m ⇔ 3 | S.

**Proof.** Let m have the decimal digits dₖ, ..., d₁, d₀, so

```math
m = \sum_{j=0}^{k} d_j \, 10^{j}, \qquad S = \sum_{j=0}^{k} d_j .
```

Since 10 - 1 = 9, we have 10 ≡ 1 (mod 9). The power rule gives 10ʲ ≡ 1ʲ = 1 for j ≥ 1, and 10⁰ = 1.

The multiplication rule (with dⱼ ≡ dⱼ) gives dⱼ × 10ʲ ≡ dⱼ (mod 9) for every j. The addition rule, used repeatedly (formally, induction on the number of terms), gives m ≡ S (mod 9).

So m - S = 9t for some t ∈ ℤ.

If 9 | m, then 9 divides m - 9t = S (a linear combination, Chapter 4); if 9 | S, then 9 | S + 9t = m. For 3, write m - S = 3(3t), so 3 | (m - S).

If 3 | m, then 3 | m - (m - S) = S; if 3 | S, then 3 | S + (m - S) = m. ■

Example: the digits of 4,581 add up to 18, and 9 | 18, so 9 | 4,581. Indeed, 4,581 = 9 × 509.

**Self-explanation.**

(a) Why is 10 ≡ 1 (mod 9) enough to conclude 10ʲ ≡ 1 (mod 9)?  
(b) Why does m - S = 9t mean that 3 | (m - S)?  
(c) Does the same test work for 11?

<details>
<summary>Answer: the self-explanation question</summary>

(a) The power rule: if a ≡ b then aʲ ≡ bʲ; use a = 10 and b = 1.

(b) 9t = 3 × (3t) with 3t an integer, so m - S is a multiple of 3 by definition.

(c) Not in the same form, because 10 ≢ 1 (mod 11). But 10 ≡ -1 (mod 11), so m is congruent modulo 11 to the alternating sum d₀ - d₁ + d₂ - ....

</details>

### Example 4: Sums of two squares

> **Proposition.** For every n ∈ ℤ, n² mod 4 is 0 or 1. As a result, no m ≡ 3 (mod 4) can be written as x² + y² with x, y ∈ ℤ.

**Proof.** There are two cases. If n is even, n = 2k for some k ∈ ℤ, so n² = 4k² ≡ 0 (mod 4).

If n is odd, n = 2k + 1 for some k ∈ ℤ, so n² = 4(k² + k) + 1 ≡ 1 (mod 4).

Now let x, y ∈ ℤ be arbitrary. By the first part and the addition rule, x² + y² is congruent to 0 + 0, 0 + 1, 1 + 0, or 1 + 1, that is, to 0, 1, or 2 (mod 4).

Suppose, for contradiction, that m = x² + y² and m ≡ 3 (mod 4). Then m is congruent to 3 and also to one of 0, 1, 2, but m is congruent to exactly one of the numbers 0, 1, 2, 3. Contradiction. ■

Example: 2,027 = 4 × 506 + 3, so 2,027 is not a sum of two squares. On the other hand, 2,026 = 45² + 1², which is no contradiction because 2,026 ≡ 2 (mod 4).

**Self-explanation.**

(a) Why do the two cases even and odd cover all integers?  
(b) Where exactly does the contradiction appear?  
(c) Why modulus 4, and not modulus 2?

<details>
<summary>Answer: the self-explanation question</summary>

(a) By the division algorithm, the remainder of n divided by 2 is 0 or 1, so n = 2k or n = 2k + 1.

(b) The assumption makes two different numbers from 0 to 3 congruent modulo 4 (through m and the transitive property), yet their remainders are different.

(c) Modulo 2, a sum of two squares can have remainder 0 or 1, so there is no remainder that can be ruled out.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

Solve 5x ≡ 4 (mod 17).

1. Euclid: 17 = \_\_\_ × 5 + 2, then 5 = 2 × 2 + \_\_\_. So gcd(5, 17) = \_\_\_.
2. Backward: 1 = 5 - 2 × 2 = 5 - 2(17 - 3 × 5) = \_\_\_ × 5 - 2 × 17.
3. The inverse of 5 modulo 17 is \_\_\_. Check: 5 × 7 = 35 = 2 × 17 + \_\_\_.
4. x ≡ 7 × 4 = 28 ≡ \_\_\_ (mod 17). Check: 5 × 11 = 55 = 3 × 17 + \_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

In order: 3; 1; 1; 7; 7; 1; 11; 4. So x ≡ 11 (mod 17).

</details>

### Example B

> **Proposition.** If a ≡ b (mod n) and c ≡ d (mod n), then a - c ≡ b - d (mod n).

**Proof.** Since a ≡ b (mod n), there is k ∈ ℤ with a - b = \_\_\_.

Since c ≡ d (mod n), there is l ∈ ℤ with \_\_\_ = ln. Then (a - c) - (b - d) = (a - b) - (\_\_\_) = kn - ln = (\_\_\_)n.

Since k - l is an integer, \_\_\_ | ((a - c) - (b - d)), so by definition \_\_\_. ■

<details>
<summary>Answer: the blanks in Example B</summary>

In order: kn; c - d; c - d; k - l; n; a - c ≡ b - d (mod n).

</details>

## Common mistakes

**Canceling factors carelessly.**

❌ **Wrong:** concluding 3 ≡ 8 (mod 10) from 2 × 3 ≡ 2 × 8 (mod 10). Canceling is valid only if gcd(c, n) = 1, but gcd(2, 10) = 2.

✅ **Correct:** 10 | 2(a - b) means 5 | (a - b), so a ≡ b (mod 5). Indeed, 3 ≡ 8 (mod 5).

**Replacing the exponent with its remainder modulo n.**

❌ **Wrong:** "10 ≡ 3 (mod 7), so 2¹⁰ ≡ 2³ ≡ 1 (mod 7)". In fact 2¹⁰ = 1,024 ≡ 2 (mod 7). Only the base may be replaced.

✅ **Correct:** by Fermat 2⁶ ≡ 1 (mod 7), so 2¹⁰ = 2⁶ × 2⁴ ≡ 16 ≡ 2.

**Thinking that `%` is the same in every language.**

In Python -7 % 3 = 2, but in C and Java it is -1. Both are congruent modulo 3, but -1 is dangerous as an array index. In other languages, write `((a % n) + n) % n` to get a remainder between 0 and n - 1.

**Reversing Fermat's theorem.**

Wrong "proof": "2³⁴⁰ ≡ 1 (mod 341), so by Fermat 341 is prime." Fermat has the form "p prime ⇒ aᵖ⁻¹ ≡ 1", and this proof is affirming the consequent (Chapter 1). In reality 341 = 11 × 31.

**Taking the square root of both sides.**

Wrong "proof": "a² ≡ b² (mod n), take the square root of both sides, so a ≡ b." Counterexample: 3² ≡ 1² (mod 8), but 3 ≢ 1 (mod 8).

There is no square root rule; all we know is n | (a - b)(a + b). If n is prime, Euclid's lemma gives a ≡ b or a ≡ -b.

**Treating an inverse as a fraction.**

❌ **Wrong:** "the inverse of 3 modulo 7 is 1/3". An inverse must be an integer x with 3x ≡ 1 (mod 7).

✅ **Correct:** x = 5.

## Recall check

Answer without looking, then check against the earlier parts of this chapter.

- Write the definition of a ≡ b (mod n) and how it relates to remainders.
- What is the difference between "a ≡ b (mod n)" and "a mod n"?
- When does a have an inverse modulo n, and how do you find it?
- Explain the steps of repeated squaring.
- Write Fermat's little theorem in full, with its conditions.
- When may you cancel the factor c from ca ≡ cb (mod n)?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** True or false?

(a) 47 ≡ 2 (mod 9).  
(b) -8 ≡ 15 (mod 7).  
(c) 100 ≡ 1 (mod 11).  
(d) 36 ≡ 11 (mod 6).

<details>
<summary>Answer 1</summary>

(a) True: 45 = 5 × 9.  
(b) False: -23 is not a multiple of 7.  
(c) True: 99 = 9 × 11.  
(d) False: 25 is not a multiple of 6.

</details>

**2.** Compute (a) 2026 mod 7, (b) -17 mod 5, (c) -1 mod 12.

<details>
<summary>Answer 2</summary>

(a) 3, because 2026 = 289 × 7 + 3.  
(b) 3, because -17 = (-4) × 5 + 3.  
(c) 11, because -1 = (-1) × 12 + 11.

</details>

**3.** Today is Thursday. What day will it be 1,000 days from now?

<details>
<summary>Answer 3</summary>

Wednesday. 1,000 = 142 × 7 + 6, so it is the same as moving 6 days forward from Thursday.

</details>

**4.** With the Caesar cipher with shift 3,

(a) encrypt PROOF,  
(b) decrypt PRGXOR.

<details>
<summary>Answer 4</summary>

(a) SURRI: 15, 17, 14, 14, 5 become 18, 20, 17, 17, 8.  
(b) MODULO: 15, 17, 6, 23, 14, 17 minus 3 become 12, 14, 3, 20, 11, 14.

</details>

### Medium

**5.** Compute (a) 2⁵⁰ mod 13 with Fermat's theorem, (b) the last digit of 3²⁰²⁶.

<details>
<summary>Answer 5</summary>

(a) 4. Since 13 is prime and 13 ∤ 2, 2¹² ≡ 1 (mod 13); with 50 = 12 × 4 + 2, 2⁵⁰ ≡ 2² = 4.

(b) 9. Modulo 10: 3² ≡ 9, 3³ ≡ 7, 3⁴ ≡ 1; with 2026 = 4 × 506 + 2, 3²⁰²⁶ ≡ 3² = 9.

</details>

**6.** Find the inverse of 11 modulo 30 with the extended Euclidean algorithm, then solve 11x ≡ 7 (mod 30).

<details>
<summary>Answer 6</summary>

The inverse of 11 modulo 30 is 11, and x ≡ 17 (mod 30). Euclid: 30 = 2 × 11 + 8, 11 = 1 × 8 + 3, 8 = 2 × 3 + 2, 3 = 1 × 2 + 1.

Backward: 1 = 3 - 2 = 3 × 3 - 8 = 3 × 11 - 4 × 8 = 11 × 11 - 4 × 30. Then x ≡ 11 × 7 = 77 ≡ 17. Check: 11 × 17 = 187 = 6 × 30 + 7.

</details>

**7.** Prove that 7 | (2³ⁿ - 1) for every n ∈ ℕ.

<details>
<summary>Answer 7</summary>

**Proof.** Let n ∈ ℕ. Since 8 - 1 = 7, we have 8 ≡ 1 (mod 7). The power rule gives 8ⁿ ≡ 1ⁿ = 1 (mod 7).

Since 2³ⁿ = (2³)ⁿ = 8ⁿ, we get 2³ⁿ ≡ 1 (mod 7), that is, 7 | (2³ⁿ - 1). ■ Another correct proof: induction on n with 2³⁽ⁿ⁺¹⁾ - 1 = 8(2³ⁿ - 1) + 7.

</details>

**8.** Prove that if n is an odd integer, then n² ≡ 1 (mod 8).

<details>
<summary>Answer 8</summary>

**Proof.** Let n = 2k + 1 with k ∈ ℤ. Then n² - 1 = 4k² + 4k = 4k(k + 1).

One of the two consecutive numbers k and k + 1 is even (Chapter 5), so k(k + 1) = 2j for some j ∈ ℤ. Hence n² - 1 = 8j, so n² ≡ 1 (mod 8). ■

</details>

### Challenging

**9.** (a) Find the check digit of the ISBN-10 0-13-110362-?.

(b) Prove: if one digit of a valid ISBN-10 is replaced with a different value (the values in each position are 0 to 10), the weighted sum is no longer congruent to 0 modulo 11.

<details>
<summary>Answer 9</summary>

(a) 8. The weighted sum of the first nine digits: 0 + 9 + 24 + 7 + 6 + 0 + 12 + 18 + 4 = 80 ≡ 3 (mod 11).

The last digit has weight 1, so we need 3 + x ≡ 0, that is, x = 8.

(b) **Proof.** Let the weighted sum of a valid ISBN be T ≡ 0 (mod 11), and let the digit in position i have weight wᵢ = 11 - i, so 1 ≤ wᵢ ≤ 10.

Suppose, for contradiction, that dᵢ is replaced with e ≠ dᵢ, where 0 ≤ e ≤ 10, and the new sum T' = T + wᵢ(e - dᵢ) is still ≡ 0.

Then 11 | wᵢ(e - dᵢ), and since 11 is prime, Euclid's lemma gives 11 | wᵢ or 11 | (e - dᵢ). Both are impossible, because 1 ≤ wᵢ ≤ 10 and 1 ≤ |e - dᵢ| ≤ 10, while every nonzero multiple of 11 has absolute value at least 11. ■

</details>

**10.** Find the mistake. Claim: if a ≡ b (mod n), then a² ≡ b² (mod n²). "Proof: a - b = kn for some k ∈ ℤ. Square both sides: a² - b² = k²n². So n² | (a² - b²)." Is the claim true?

<details>
<summary>Answer 10</summary>

The mistake is in "square both sides": (a - b)² = a² - 2ab + b², not a² - b².

The claim is false: 4 ≡ 1 (mod 3), but 16 - 1 = 15 is not a multiple of 9. All that is true is a² ≡ b² (mod n), from the multiplication rule.

</details>

**11.** Toy RSA with p = 3, q = 11, e = 3.

(a) Find n, (p - 1)(q - 1), and d.  
(b) Encrypt m = 4.  
(c) Decrypt the result by hand using 31 ≡ -2 (mod 33).

<details>
<summary>Answer 11</summary>

(a) n = 33, (p - 1)(q - 1) = 20, d = 7, because 3 × 7 = 21 ≡ 1 (mod 20).

(b) c = 64 mod 33 = 31.

(c) 31⁷ ≡ (-2)⁷ = -128 = (-4) × 33 + 4 ≡ 4 (mod 33). The message 4 is back.

</details>

**12.** A hash table uses the index k mod m for the keys 5, 15, 25, ..., 95.

(a) Find the indexes for m = 10 and m = 11.

(b) Prove: if gcd(s, m) = 1, then the keys a, a + s, ..., a + (m - 1)s get m different indexes.

(c) Why is a prime table size often recommended?

<details>
<summary>Answer 12</summary>

(a) For m = 10, all of them go to index 5. For m = 11: 5, 4, 3, 2, 1, 0, 10, 9, 8, 7, all different.

(b) **Proof.** Let 0 ≤ i, j ≤ m - 1 and suppose a + is ≡ a + js (mod m).

Subtract a from both sides: is ≡ js (mod m). Since gcd(s, m) = 1, the factor s may be canceled, so i ≡ j (mod m).

Since i and j are both between 0 and m - 1, each is its own remainder, so i = j. By contrapositive, i ≠ j gives different indexes. ■

(c) If m is prime, gcd(s, m) = 1 for every step s that is not a multiple of m, so regularly spaced keys spread out evenly instead of piling up as they do for m = 10.

</details>

### Mixed review

**13.** (Chapter 8) Compute gcd(391, 299) with the Euclidean algorithm and write it as 391x + 299y.

<details>
<summary>Answer 13</summary>

gcd = 23 = 391 × (-3) + 299 × 4. Euclid: 391 = 1 × 299 + 92, 299 = 3 × 92 + 23, 92 = 4 × 23.

Backward: 23 = 299 - 3 × 92 = 299 - 3(391 - 299) = 4 × 299 - 3 × 391.

</details>

**14.** (Chapter 7) Prove by induction that 4 | (5ⁿ - 1) for every n ∈ ℕ.

<details>
<summary>Answer 14</summary>

**Proof.** Base case: for n = 1, 5 - 1 = 4 and 4 | 4.

Inductive step: let k ∈ ℕ and assume 5ᵏ - 1 = 4t for some t ∈ ℤ. Then 5ᵏ⁺¹ - 1 = 5(5ᵏ - 1) + 4 = 4(5t + 1), so 4 | (5ᵏ⁺¹ - 1).

By the principle of induction, the statement is true for every n ∈ ℕ. ■ Another correct proof: 5 ≡ 1 (mod 4), so 5ⁿ ≡ 1 (mod 4).

</details>

## Further reading

- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Sections 9.6 to 9.11 (Modular Arithmetic to RSA).
- [MIT 6.1200J, readings for each lecture](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/): lectures 9 and 10.
- Extra practice: the problems at the end of each MCS section listed above.

---

[← Chapter 8](08-divisibility-gcd-and-the-euclidean-algorithm.md) · [All chapters](README.md) · [Chapter 10 →](10-relations.md)
