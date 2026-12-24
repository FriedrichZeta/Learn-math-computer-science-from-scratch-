# Chapter 13. Sequences and series

[← Chapter 12](12-trigonometry.md) · [All chapters](README.md) · [Chapter 14 →](14-introduction-to-vectors.md)

> [!NOTE]
> After this chapter, you can recognize number patterns, write a formula for the nth term, and add up many terms quickly. You will master arithmetic sequences and series, geometric sequences and series, infinite geometric series, and sigma notation.
>
> **Prerequisites:** Chapters 1 to 6 (especially fractions, exponents, linear equations, and absolute value), Chapter 10 (functions), and Chapter 11 (repeated multiplication as growth).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Sequences, terms, and patterns](#sequences-terms-and-patterns)
  - [Arithmetic sequences](#arithmetic-sequences)
  - [Arithmetic series](#arithmetic-series)
  - [Geometric sequences](#geometric-sequences)
  - [Finite geometric series](#finite-geometric-series)
  - [Infinite geometric series](#infinite-geometric-series)
  - [The discount factor in reinforcement learning](#the-discount-factor-in-reinforcement-learning)
  - [Sigma notation](#sigma-notation)
- [Worked examples](#worked-examples)
  - [Example 1: The 20th term and the sum of 20 terms](#example-1-the-20th-term-and-the-sum-of-20-terms)
  - [Example 2: Savings that grow by a constant step](#example-2-savings-that-grow-by-a-constant-step)
  - [Example 3: Growth by a constant factor](#example-3-growth-by-a-constant-factor)
  - [Example 4: A bouncing ball](#example-4-a-bouncing-ball)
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

Many everyday things follow a pattern. Savings whose deposits rise by Rp10,000 every month (Rp is the Indonesian rupiah) grow by a constant step.

A colony of bacteria that divides every hour grows by a constant factor. Sequences and series give you formulas for the 100th term, or for the sum of 100 terms, without writing them all out.

In programming, adding many terms is a job for a loop, and sigma notation is the way mathematics writes that loop.

You will meet sigma notation in almost every machine learning formula, for example the formula for an average and the formula for error (the difference between a model's guess and the true answer). Geometric series also appear directly in reinforcement learning.

There, future rewards are multiplied by a discount factor such as 0.9, so the sum 1 + 0.9 + 0.9² + ... equals 10.

## Core concepts

### Sequences, terms, and patterns

Look at the list 2, 4, 6, 8, 10. A list of numbers arranged in a definite order is called a **sequence**. Each number in it is called a **term**.

The first term is written U₁, the second term U₂, and so on. The nth term is written Uₙ, where n is a natural number 1, 2, 3, and so on.

In the sequence 2, 4, 6, 8, 10 we have U₁ = 2, U₂ = 4, and U₅ = 10.

Often we can find the **pattern** (the rule that builds the sequence) and write it as a formula. In the sequence above, every term is twice its position, so Uₙ = 2n.

With that formula, U₅₀ = 2 × 50 = 100, and there is no need to write 50 terms.

Another example: 1, 4, 9, 16, 25. The terms are 1², 2², 3², 4², 5², so Uₙ = n². Then U₁₂ = 12² = 144.

A formula for the nth term is much like a function from Chapter 10. The input is the position n, and the output is the value of the term.

The difference is that a sequence only accepts natural numbers as input. The two most important kinds of sequence are arithmetic sequences and geometric sequences.

### Arithmetic sequences

Look at the sequence 3, 7, 11, 15, 19. You get each term by adding 4 to the term before it. A sequence in which the difference between consecutive terms is always the same is called an **arithmetic sequence**. That constant difference is called the **common difference**, written b.

To find the common difference, take a term and subtract the term before it: b = U₂ - U₁ = U₃ - U₂, and so on. The first term is usually written a. For 3, 7, 11, 15, 19 we have a = 3 and b = 4.

How do you find the nth term? Count how many times the common difference is added:

- U₁ = 3 (nothing added yet)
- U₂ = 3 + 1 × 4 = 7
- U₃ = 3 + 2 × 4 = 11
- U₄ = 3 + 3 × 4 = 15

To reach the nth term, the common difference is added n - 1 times. So the formula is:

```math
U_n = a + (n - 1)\,b
```

For this sequence, U₁₀ = 3 + 9 × 4 = 39. The formula can also be simplified: Uₙ = 3 + (n - 1) × 4 = 4n - 1. Check: 4 × 10 - 1 = 39.

The common difference may be negative. The sequence 20, 17, 14, 11 has b = 17 - 20 = -3, so the sequence goes down. Its 8th term is U₈ = 20 + 7 × (-3) = -1.

> [!TIP]
> Summary: the common difference is any term minus the term before it, and Uₙ = a + (n - 1)b.

### Arithmetic series

A **series** is the sum of the terms of a sequence. The sum of the first n terms is written Sₙ. For the sequence 3, 7, 11, 15, 19, the series is 3 + 7 + 11 + 15 + 19, and S₅ = 55.

How can you add many terms quickly? There is a famous story about the mathematician Carl Friedrich Gauss as a child. He was asked to add 1 + 2 + 3 + ... + 100. He wrote the series twice, once forward and once backward:

- Forward: 1 + 2 + 3 + ... + 98 + 99 + 100
- Backward: 100 + 99 + 98 + ... + 3 + 2 + 1

Each pair, one number above the other, adds up to 101 (1 + 100, 2 + 99, and so on). There are 100 pairs, so twice the sum of the series is 100 × 101 = 10,100. The original series is half of that, which is 5,050.

The same method works for every arithmetic series. Each pair adds up to a + Uₙ (the first term plus the last term), and there are n pairs. Divide the result by two:

```math
S_n = \frac{n}{2}\,(a + U_n)
```

If you do not know the last term yet, replace Uₙ with a + (n - 1)b:

```math
S_n = \frac{n}{2}\,\bigl(2a + (n - 1)\,b\bigr)
```

Check with 3 + 7 + 11 + 15 + 19: S₅ = 5/2 × (3 + 19) = 5/2 × 22 = 55. It matches.

> [!TIP]
> Summary: use Sₙ = n/2 (a + Uₙ) when you know the last term, and Sₙ = n/2 (2a + (n - 1)b) when you know the common difference instead.

### Geometric sequences

Now look at 3, 6, 12, 24, 48. Here you get each term by multiplying the term before it by 2. A sequence in which the quotient of consecutive terms is always the same is called a **geometric sequence**. That constant quotient is called the **common ratio**, written r.

To find the common ratio, take a term and divide it by the term before it: r = U₂/U₁ = U₃/U₂, and so on.

For 3, 6, 12, 24, 48 we have a = 3 and r = 6/3 = 2. The pattern is like that of an arithmetic sequence, but multiplication replaces addition:

- U₁ = 3
- U₂ = 3 × 2 = 6
- U₃ = 3 × 2 × 2 = 3 × 2² = 12
- U₄ = 3 × 2³ = 24

You multiply by the common ratio n - 1 times, so:

```math
U_n = a \times r^{\,n-1}
```

For example, U₈ = 3 × 2⁷ = 3 × 128 = 384.

The common ratio may be a fraction. The sequence 80, 40, 20, 10 has r = 40/80 = 1/2, so its terms shrink. The common ratio may also be negative. The sequence 2, -6, 18, -54 has r = -6/2 = -3, so its signs alternate.

Geometric sequences are close relatives of the exponential functions in Chapter 11. The formula Uₙ = a × rⁿ⁻¹ describes growth by a constant factor, except that the input is a natural number.

### Finite geometric series

What is 3 + 6 + 12 + 24 + 48? Adding directly gives 93. For many terms, we need a formula. Here is the trick: multiply the series by the common ratio, then subtract.

```math
\begin{array}{rcrcrcrcrcrcr}
S &=& 3 &+& 6 &+& 12 &+& 24 &+& 48 & & \\
2S &=& & & 6 &+& 12 &+& 24 &+& 48 &+& 96
\end{array}
```

Subtract the first line from the second. The terms in the middle cancel, which leaves 2S - S = 96 - 3. So S = 93.

The same method applied to the general series a + ar + ar² + ... + arⁿ⁻¹ gives the formula for the sum of the first n terms:

```math
S_n = \frac{a\,(r^n - 1)}{r - 1} = \frac{a\,(1 - r^n)}{1 - r}, \qquad r \neq 1
```

The two forms have the same value (the numerator and the denominator are both multiplied by -1). The second form is more convenient when r is between -1 and 1, because then 1 - rⁿ and 1 - r are both positive.

Check: a = 3, r = 2, n = 5 gives 3 × (2⁵ - 1)/(2 - 1) = 3 × 31 = 93. It matches.

If r = 1, every term equals a, so Sₙ = n × a. The formula above is not used in that case because its denominator would be zero.

### Infinite geometric series

Imagine that you walk toward a door 1 meter away. Your first step covers half the distance. Your next step covers half of the remaining distance, and so on. The total distance is 1/2 + 1/4 + 1/8 + 1/16 + ... without end.

| Number of terms n | Sum Sₙ (fraction) | Sum Sₙ (decimal) |
|---|---|---|
| 1 | 1/2 | 0.5 |
| 2 | 3/4 | 0.75 |
| 3 | 7/8 | 0.875 |
| 4 | 15/16 | 0.9375 |
| 10 | 1023/1024 | about 0.999 |

The sum gets closer and closer to 1 but never passes it. We say that this infinite series equals 1. An infinite series whose sum approaches one particular number is called **convergent**. A series that does not do this is called **divergent**.

![Figure 13.1](images/ch13-infinite-series.png)

*Figure 13.1. The sum 1/2 + 1/4 + 1/8 + ... gets closer and closer to 1.*

Why does this happen? Look at the form Sₙ = a(1 - rⁿ)/(1 - r). If r is between -1 and 1, written |r| < 1, then rⁿ gets closer to 0 as n gets larger.

For example, (1/2)¹⁰ = 1/1024, which is less than 0.001. So 1 - rⁿ approaches 1, and the infinite sum, written S∞, is:

```math
S_\infty = \frac{a}{1 - r}, \qquad \text{provided } |r| < 1
```

For 1/2 + 1/4 + 1/8 + ...: a = 1/2 and r = 1/2, so S∞ = (1/2)/(1 - 1/2) = 1. This matches the table.

If |r| ≥ 1, the terms do not shrink, and the sum does not approach any number. For example, 1 + 2 + 4 + 8 + ... keeps growing without limit. That series is divergent, and you must not use the formula for S∞.

### The discount factor in reinforcement learning

In **reinforcement learning**, a program called an agent learns from the **reward** (a number that works like a score) it receives at every step.

A reward that arrives later is considered less valuable than a reward now. So the reward at each following step is multiplied one more time by the **discount factor**. This factor is usually written γ (gamma), for example γ = 0.9.

Suppose the agent receives a reward of 1 at every step, without end. The total value is 1 + 0.9 + 0.9² + 0.9³ + .... This is an infinite geometric series with a = 1 and r = 0.9. Because |r| < 1:

```math
S_\infty = \frac{1}{1 - 0.9} = \frac{1}{0.1} = 10
```

So rewards that keep coming forever still have a finite total, namely 10. This is one of the reasons the discount factor is used. The rest of reinforcement learning is far beyond this stage. All you need to take with you is the formula for S∞.

![Figure 13.2](images/ch13-discount-factor.png)

*Figure 13.2. The total reward 1 + 0.9 + 0.9² + ... approaches 10.*

### Sigma notation

Writing 1 + 2 + 3 + ... + 100 takes a lot of space. Mathematics has a shorthand for it, called **sigma notation**. It uses the Greek letter Σ (capital sigma), which means "add up".

```math
\sum_{k=1}^{4} k^2 = 1^2 + 2^2 + 3^2 + 4^2 = 1 + 4 + 9 + 16 = 30
```

Read it as "the sum of k² for k from 1 to 4". The letter k is called the **index**.

The number below Σ is the starting value of the index, and the number above it is the final value. Replace k with 1, 2, 3, 4 one at a time, then add the results.

Another example, with the term formula 2k + 1:

```math
\sum_{k=1}^{4} (2k + 1) = 3 + 5 + 7 + 9 = 24
```

Arithmetic and geometric series can also be written with sigma. For example, 1 + 2 + ... + 100 is Σ k for k from 1 to 100.

In Python, sigma notation is the same thing as a loop. The command `sum(range(1, 101))` adds the numbers 1 to 100, because `range(1, 101)` stops just before 101. The result is 5,050 (Python prints it as 5050, without a comma).

## Worked examples

### Example 1: The 20th term and the sum of 20 terms

Take the sequence 5, 8, 11, 14, and so on. Find U₂₀ and S₂₀.

1. Check the kind of sequence: 8 - 5 = 3, 11 - 8 = 3, 14 - 11 = 3. The difference is constant, so this is an arithmetic sequence with a = 5 and b = 3.
2. The 20th term: U₂₀ = 5 + 19 × 3 = 5 + 57 = 62.
3. Now you know the last term, so use the pairing formula: S₂₀ = 20/2 × (5 + 62) = 10 × 67 = 670.

Check with the second formula: S₂₀ = 10 × (2 × 5 + 19 × 3) = 10 × (10 + 57) = 670. The result is the same.

### Example 2: Savings that grow by a constant step

Sari saves Rp50,000 in the first month. Every month the deposit is Rp10,000 more than the month before. How much is the deposit in month 12, and how much has Sari saved in total over 12 months?

1. The deposits form an arithmetic sequence with a = 50,000 and b = 10,000.
2. The deposit in month 12: U₁₂ = 50,000 + 11 × 10,000 = 160,000.
3. The total over 12 months: S₁₂ = 12/2 × (50,000 + 160,000) = 6 × 210,000 = 1,260,000.

Answer: the deposit in month 12 is Rp160,000, and the total is Rp1,260,000. Check: pair month 1 with month 12, month 2 with month 11, and so on. Each pair adds up to Rp210,000. There are 6 pairs, so the total is 6 × Rp210,000 = Rp1,260,000.

### Example 3: Growth by a constant factor

On the first day, 2 people receive a message about a job opening. Every day, the number of new recipients is three times the number of new recipients the day before.

How many new recipients are there on day 6, and how many recipients are there in total over the 6 days?

1. The numbers of new recipients form a geometric sequence with a = 2 and r = 3.
2. Day 6: U₆ = 2 × 3⁵ = 2 × 243 = 486 people.
3. For the total over 6 days, use the formula for a finite geometric series:

```math
S_6 = \frac{2\,(3^6 - 1)}{3 - 1} = \frac{2 \times 728}{2} = 728
```

Check by adding directly: 2 + 6 + 18 + 54 + 162 + 486 = 728. It matches.

### Example 4: A bouncing ball

A ball is dropped from a height of 10 m. After each bounce, the ball rises to 0.6 times its previous height. What total distance does the ball travel before it stops?

1. The first fall is 10 m.
2. After that, every bounce goes up and then down by the same height. The ball rises 6 m and falls 6 m, then rises 3.6 m and falls 3.6 m, and so on.
3. The bounce heights 6 + 3.6 + 2.16 + ... form an infinite geometric series with a = 6 and r = 0.6. Because |r| < 1, you may use the formula for S∞.

```math
S_\infty = \frac{6}{1 - 0.6} = \frac{6}{0.4} = 15
```

4. The ball rises 15 m in total, and after the first fall it also falls 15 m in total. The total distance is 10 + 2 × 15 = 40 m.

Check in another way: all the downward distances are 10 + 6 + 3.6 + ..., which is 10/(1 - 0.6) = 25 m.

All the upward distances are 15 m. The total is 25 + 15 = 40 m. This model is a simplification, because a real ball stops after some number of bounces.

## Partially worked examples

### Example A

Take the sequence 7, 12, 17, 22, and so on. Which term has the value 102?

1. Common difference: b = 12 - 7 = \_\_\_.
2. Write the equation: 7 + (n - 1) × 5 = 102.
3. Subtract 7 from both sides: (n - 1) × 5 = \_\_\_.
4. Divide both sides by 5: n - 1 = \_\_\_.
5. So n = \_\_\_. Check it yourself by substituting back into the formula for Uₙ.

<details>
<summary>Answer: the blanks in Example A</summary>

b = 5; (n - 1) × 5 = 95; n - 1 = 19; n = 20. Check: U₂₀ = 7 + 19 × 5 = 102.

</details>

### Example B

Find the infinite sum 12 + 4 + 4/3 + 4/9 + ....

1. Common ratio: r = 4/12 = \_\_\_.
2. May you use the formula for S∞? |r| = \_\_\_, and this value is less than 1, so the formula \_\_\_.
3. S∞ = 12/(1 - \_\_\_) = 12/(2/3) = \_\_\_.

<details>
<summary>Answer: the blanks in Example B</summary>

r = 1/3; |r| = 1/3, so the formula for S∞ may be used (the series is convergent); S∞ = 12/(1 - 1/3) = 18.

</details>

## Common mistakes

**Using a + nb for the nth term.**

For 3, 7, 11, ..., someone writes U₁₀ = 3 + 10 × 4 = 43. This is wrong because nothing has been added to the first term yet, so the common difference is added only 9 times.

✅ **Correct:** U₁₀ = 3 + 9 × 4 = 39.

**Finding the common ratio by subtracting.**

For 3, 6, 12, someone writes r = 6 - 3 = 3. This is wrong because the ratio is a quotient, not a difference.

✅ **Correct:** r = 6/3 = 2. Check: 6 × 2 = 12, which matches the third term.

**Subtracting in the wrong order for the common difference.**

For 20, 17, 14, someone writes b = 20 - 17 = 3. This sequence goes down, so its common difference must be negative.

✅ **Correct:** b = 17 - 20 = -3.

**Using the exponent n instead of n - 1.**

For 3, 6, 12, someone writes U₄ = 3 × 2⁴ = 48.

✅ **Correct:** U₄ = 3 × 2³ = 24, because you multiply by the common ratio 3 times to reach the fourth term.

**Using S∞ when |r| ≥ 1.**

For 1 + 2 + 4 + ..., someone writes S∞ = 1/(1 - 2) = -1. This result is impossible, because a sum of positive numbers cannot be negative. The series is divergent and has no infinite sum.

**Mixing up Uₙ and Sₙ.**

A question about "the total saved over 12 months" gets only the deposit of month 12 as an answer. Uₙ is one term, while Sₙ is the sum of n terms. Read again what the question asks.

## Recall check

Write your answers without looking, and only then check them against the chapter above.

- What is the difference between an arithmetic sequence and a geometric sequence? How do you compute the common difference and the common ratio?
- Write the formula for the nth term of an arithmetic sequence and of a geometric sequence.
- Write the two formulas for the sum of the first n terms of an arithmetic series. When do you use each one?
- Write the formula for the sum of the first n terms of a geometric series. For which value of r is that formula not used?
- What condition must an infinite geometric series meet to have a sum, and what is the formula?
- What does the notation Σ mean when the index k runs from 1 to n?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Find the next three terms of the sequence 4, 9, 14, 19, ....

<details>
<summary>Answer 1</summary>

24, 29, 34. The common difference is 5, so 19 + 5 = 24, 24 + 5 = 29, 29 + 5 = 34.

</details>

**2.** For the arithmetic sequence 2, 9, 16, ..., find the common difference and the 15th term.

<details>
<summary>Answer 2</summary>

Common difference 7, U₁₅ = 100. b = 9 - 2 = 7, then U₁₅ = 2 + 14 × 7 = 100.

</details>

**3.** For the geometric sequence 5, 10, 20, ..., find the common ratio and the 7th term.

<details>
<summary>Answer 3</summary>

Common ratio 2, U₇ = 320. r = 10/5 = 2, then U₇ = 5 × 2⁶ = 5 × 64 = 320.

</details>

**4.** Compute the following sum.

```math
\sum_{k=1}^{4} (3k - 1)
```

<details>
<summary>Answer 4</summary>

26\. For k = 1, 2, 3, 4 we get 2 + 5 + 8 + 11 = 26.

</details>

### Medium

**5.** Find the sum of the first 20 terms of the series 3 + 7 + 11 + 15 + ....

<details>
<summary>Answer 5</summary>

820\. a = 3 and b = 4, so S₂₀ = 10 × (2 × 3 + 19 × 4) = 10 × (6 + 76) = 820.

</details>

**6.** An arithmetic sequence has U₃ = 11 and U₈ = 26. Find the first term, the common difference, and the 20th term.

<details>
<summary>Answer 6</summary>

a = 5, b = 3, U₂₀ = 62. From U₈ - U₃ = 5b we get 26 - 11 = 15, so b = 3. Then a = U₃ - 2b = 11 - 6 = 5, and U₂₀ = 5 + 19 × 3 = 62.

</details>

**7.** Find the sum of the first 6 terms of the geometric series 1 + 3 + 9 + 27 + ....

<details>
<summary>Answer 7</summary>

364\. a = 1 and r = 3, so S₆ = 1 × (3⁶ - 1)/(3 - 1) = 728/2 = 364.

</details>

**8.** Find the infinite sum 8 + 4 + 2 + 1 + ....

<details>
<summary>Answer 8</summary>

16\. a = 8 and r = 4/8 = 1/2, so S∞ = 8/(1 - 1/2) = 8/(1/2) = 16.

</details>

### Challenging

**9.** Mrs. Wati sells rice at the market. On the first day she sells 40 kg, and every day her sales go up by 5 kg. How many kg of rice does she sell on day 10, and how much does she sell in total over the 10 days?

<details>
<summary>Answer 9</summary>

Day 10: 85 kg; total over 10 days: 625 kg. U₁₀ = 40 + 9 × 5 = 85, then S₁₀ = 10/2 × (40 + 85) = 5 × 125 = 625.

</details>

**10.** An app has 1,000 users in its first month. Every month the number of users becomes 2 times as large.

(a) How many users are there in month 6?  
(b) In which month does the number of users exceed 100,000 for the first time?

<details>
<summary>Answer 10</summary>

(a) 32,000 users.

(b) Month 8. Uₙ = 1,000 × 2ⁿ⁻¹, so U₆ = 1,000 × 2⁵ = 32,000. To exceed 100,000 we need 2ⁿ⁻¹ > 100. Since 2⁶ = 64 and 2⁷ = 128, we get n - 1 = 7 and n = 8 (month 8 has 128,000 users).

</details>

**11.** A ball is dropped from a height of 8 m. After each bounce, the ball rises to 3/4 of its previous height. What total distance does the ball travel before it stops?

<details>
<summary>Answer 11</summary>

56 m. The bounce heights 6 + 4.5 + ... have a = 6 and r = 3/4, so their sum is 6/(1 - 3/4) = 24. Total distance: 8 + 2 × 24 = 56 m.

</details>

**12.** A reinforcement learning agent receives a reward of 1 at every step, without end. Its total discounted reward is 1 + γ + γ² + γ³ + ....

(a) Find the total for γ = 0.8.  
(b) Find the total for γ = 0.95.  
(c) What value of γ makes the total 50?

<details>
<summary>Answer 12</summary>

(a) 5.

(b) 20.

(c) γ = 0.98. The total is 1/(1 - γ). So 1/0.2 = 5 and 1/0.05 = 20. For 1/(1 - γ) = 50 we need 1 - γ = 1/50 = 0.02, so γ = 0.98.

</details>

### Mixed review

**13.** (Chapter 11) Solve the equation 3ˣ⁺¹ = 81.

<details>
<summary>Answer 13</summary>

x = 3. 81 = 3⁴, so x + 1 = 4 and x = 3.

</details>

**14.** (Chapter 7) Solve the equation x² - 7x + 12 = 0.

<details>
<summary>Answer 14</summary>

x = 3 or x = 4. Factor: (x - 3)(x - 4) = 0, then use the zero product property.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Precalculus 2e, 11.2 Arithmetic Sequences](https://openstax.org/books/precalculus-2e/pages/11-2-arithmetic-sequences)
- [Precalculus 2e, 11.3 Geometric Sequences](https://openstax.org/books/precalculus-2e/pages/11-3-geometric-sequences)
- [Precalculus 2e, 11.4 Series and Their Notations](https://openstax.org/books/precalculus-2e/pages/11-4-series-and-their-notations)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 12](12-trigonometry.md) · [All chapters](README.md) · [Chapter 14 →](14-introduction-to-vectors.md)
