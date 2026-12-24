# Chapter 11. Exponential and logarithmic functions

[← Chapter 10](10-functions-and-graphs.md) · [All chapters](README.md) · [Chapter 12 →](12-trigonometry.md)

> [!NOTE]
> After this chapter, you can tell growth by a fixed amount from growth by a fixed factor, and compute compound interest and half-life with exponential functions. You will also understand logarithms as the reverse of powers, use their properties, and solve simple exponential and logarithmic equations.
>
> **Prerequisites:** Chapter 3 (percentages, simple interest), Chapter 4 (negative and fractional exponents), Chapters 5 and 7 (equations), and Chapter 10 (inverse functions).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Growing by a fixed amount or by a fixed factor](#growing-by-a-fixed-amount-or-by-a-fixed-factor)
  - [Exponential functions](#exponential-functions)
  - [Percentages as multipliers](#percentages-as-multipliers)
  - [Compound interest](#compound-interest)
  - [The number e (a quick look)](#the-number-e-a-quick-look)
  - [Half-life](#half-life)
  - [Logarithms: the reverse of powers](#logarithms-the-reverse-of-powers)
  - [Logarithms as inverse functions](#logarithms-as-inverse-functions)
  - [Log base 10 and ln](#log-base-10-and-ln)
  - [Properties of logarithms](#properties-of-logarithms)
  - [Exponential equations](#exponential-equations)
  - [Logarithmic equations](#logarithmic-equations)
  - [Logarithmic scales and log-loss](#logarithmic-scales-and-log-loss)
- [Worked examples](#worked-examples)
  - [Example 1: Computing logarithms](#example-1-computing-logarithms)
  - [Example 2: Compound interest](#example-2-compound-interest)
  - [Example 3: An exponential equation solved by matching bases](#example-3-an-exponential-equation-solved-by-matching-bases)
  - [Example 4: A logarithmic equation and the argument condition](#example-4-a-logarithmic-equation-and-the-argument-condition)
- [Partially worked examples](#partially-worked-examples)
  - [Example A: Simplifying with the properties of logarithms](#example-a-simplifying-with-the-properties-of-logarithms)
  - [Example B: Half-life](#example-b-half-life)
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

Many things around us grow by multiplying, not by adding. Savings with compound interest, prices that rise a few percent every year, and news that spreads from person to person are examples.

In the other direction, the amount of medicine in your blood and the resale value of a used motorcycle shrink by multiplying. Exponential functions are the tool for calculating all of this, and logarithms are the tool for asking "how long does it take?".

In machine learning, logarithms appear very often. The **log-loss** function (a measure of the error of a model that predicts probabilities) is built from logarithms.

The **learning rate** (a number that sets how big the model's steps are while it learns) is often tried on a logarithmic scale, for example 0.1, 0.01, and 0.001. This chapter does not yet cover the full log-loss formula, but it prepares you so that the formula will feel natural later.

## Core concepts

### Growing by a fixed amount or by a fixed factor

Imagine two ways a number can change, both starting from 1. The first way: add 2 at every step. The second way: multiply by 2 at every step.

| Step | Add 2 | Multiply by 2 |
|---|---|---|
| 0 | 1 | 1 |
| 1 | 3 | 2 |
| 2 | 5 | 4 |
| 3 | 7 | 8 |
| 4 | 9 | 16 |
| 5 | 11 | 32 |
| 10 | 21 | 1,024 |

At step 10, the second way is already almost 50 times larger. Change by adding a fixed amount is called **linear growth** (like the linear functions in Chapter 10). Change by multiplying by a fixed number is called **exponential growth**.

Here is how to recognize them: in linear growth, the difference between two consecutive values is always the same. In exponential growth, the ratio of two consecutive values is always the same.

![Figure 11.1](images/ch11-linear-exponential.png)

*Figure 11.1. Adding 2 at every step compared with multiplying by 2 at every step.*

### Exponential functions

The general form of an exponential function is as follows.

```math
f(x) = a \times b^{x}
```

- **a** is the starting value, that is, the value of the function when x = 0, because b⁰ = 1.
- **b** is the **base**, the number you multiply by at each step. It must satisfy b > 0 and b ≠ 1.
- **x** is in the exponent. This is the difference from x² (Chapter 10), where the variable is the base.

Why b ≠ 1? Because 1ˣ always equals 1, so there is no growth. Why b > 0? Because a negative base produces expressions such as √(-2) when x = 1/2, and that is not a real number.

Here is the table for f(x) = 2ˣ, including negative x. Remember negative exponents from Chapter 4: 2⁻¹ = 1/2.

| x | -3 | -2 | -1 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|---|
| 2ˣ | 1/8 | 1/4 | 1/2 | 1 | 2 | 4 | 8 |

Picture these points in the coordinate plane. The graph passes through (0, 1) and rises more and more steeply to the right. To the left, the graph gets closer and closer to the x-axis but never touches it, because 2ˣ is never zero or negative.

A line that a graph keeps approaching but never touches is called an **asymptote**. For 2ˣ, the asymptote is the x-axis (the line y = 0). The domain of the function bˣ is all real numbers, and its range is y > 0.

If 0 < b < 1, the function decreases. An example is g(x) = (1/2)ˣ, whose values for x = 0, 1, 2, 3 are 1, 1/2, 1/4, and 1/8. This is called **decay** (shrinking by a fixed factor).

If b > 1, the function increases, and this is called **growth**.

### Percentages as multipliers

From Chapter 3, going up by 10% is the same as multiplying by 1.1, and going down by 20% is the same as multiplying by 0.8. So with r written as a decimal:

- growing by r per period means the base is b = 1 + r;
- shrinking by r per period means the base is b = 1 - r.

Example: the rent for a boarding house room is Rp1,000,000 per month (Rp is the Indonesian rupiah) and goes up by 10% every year. After x years, the monthly rent is 1,000,000 × 1.1ˣ rupiah. After 3 years, the rent is 1,000,000 × 1.331 = Rp1,331,000 per month.

### Compound interest

With **simple interest** (Chapter 3), the interest is always calculated from the starting amount. With **compound interest**, the interest is added to the balance, and the next interest is calculated from the new balance. So the interest itself earns interest.

Here is a starting amount of Rp1,000,000 with 10% interest per year for 3 years.

| Year | Simple interest | Compound interest |
|---|---|---|
| 0 | 1,000,000 | 1,000,000 |
| 1 | 1,100,000 | 1,100,000 |
| 2 | 1,200,000 | 1,210,000 |
| 3 | 1,300,000 | 1,331,000 |

The compound interest formula uses P for the starting amount (the principal), r for the interest rate per period (as a decimal), and n for the number of periods.

```math
A = P \times (1 + r)^{n}
```

### The number e (a quick look)

Imagine Rp1 with 100% interest per year. If the interest is added once a year, the final balance is Rp2. If the interest is added m times a year, the interest each time is 1/m, and the final balance becomes the following expression.

```math
\left(1 + \frac{1}{m}\right)^{m}
```

| m (times per year) | Final balance (4 decimal places) |
|---|---|
| 1 | 2.0000 |
| 2 | 2.2500 |
| 12 | 2.6130 |
| 365 | 2.7146 |
| 1,000,000 | 2.7183 |

The balance does not grow without limit. It approaches a fixed number named **e**, with e ≈ 2.71828. Like π, the number e is irrational. The function eˣ is called the **natural exponential function**, and in Python it is written `math.exp(x)`.

### Half-life

The **half-life** is the time it takes for an amount to drop to half of what it was.

Suppose there are 80 mg of a medicine in the blood, with a half-life of 6 hours. After 6 hours 40 mg are left, after 12 hours 20 mg are left, and after 18 hours 10 mg are left.

The formula uses N₀ for the starting amount, T for the half-life, and t for the time that has passed.

```math
N(t) = N_0 \times \left(\frac{1}{2}\right)^{t/T}
```

The exponent t/T counts how many half-lives have passed. For t = 18 and T = 6, the exponent is 3, so N = 80 × 1/8 = 10 mg.

### Logarithms: the reverse of powers

A power answers the question "what is 2³?". The answer is 8. A logarithm turns the question around: "what power of 2 gives 8?". The answer is 3.

We write this as log₂ 8 = 3, with the base as a small number at the lower right of "log". Read it as "log base 2 of 8 equals 3".

This is also the notation used in machine learning materials. Python has a function for it as well: `math.log2(8)`.

The general definition is as follows.

```math
\log_b c = x \quad \text{means} \quad b^{x} = c
```

- b is the **base**, with the conditions b > 0 and b ≠ 1 (the same as for the base of an exponential function).
- c is the **argument**, the number whose logarithm we want. It must satisfy c > 0.
- x is the value of the logarithm, that is, the exponent we are looking for.

Why must the argument be positive? Because a positive base raised to any power always gives a positive number. No exponent x makes 2ˣ = 0 or 2ˣ = -4. So log₂ 0 and log₂(-4) are undefined.

Here are some examples, each checked with a power.

| Logarithm | Value | Reason |
|---|---|---|
| log₂ 32 | 5 | 2⁵ = 32 |
| log₃ 81 | 4 | 3⁴ = 81 |
| log₂ 1 | 0 | 2⁰ = 1 |
| log₇ 7 | 1 | 7¹ = 7 |
| log₂ (1/4) | -2 | 2⁻² = 1/4 |
| log₉ 3 | 1/2 | 9 to the power 1/2 = √9 = 3 |

Two rules are visible right away. First, the logarithm of 1 is always 0 for any base, because b⁰ = 1. Second, the base b logarithm of b itself is always 1, because b¹ = b.

### Logarithms as inverse functions

In Chapter 10 you learned that an inverse function reverses the work of a function. The function f(x) = 2ˣ turns 3 into 8. The function g(x) = log₂ x turns 8 back into 3. So g is the inverse of f.

You get the table for log₂ x by swapping the two rows of the table for 2ˣ.

| x | 1/8 | 1/4 | 1/2 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|---|---|
| log₂ x | -3 | -2 | -1 | 0 | 1 | 2 | 3 |

The graph passes through (1, 0) and rises to the right, but it gets flatter and flatter. To go up by 1 unit, x must be multiplied by 2. As x approaches 0, the graph keeps falling without limit, approaching the y-axis without touching it.

![Figure 11.2](images/ch11-exponential-log.png)

*Figure 11.2. The graphs of 2ˣ and log₂ x are mirror images of each other across the line y = x.*

So the domain of log₂ x is x > 0, and its range is all real numbers. Because x and y trade places, this graph is the mirror image of the graph of 2ˣ across the line y = x, like the graph of any other inverse.

Because the two functions are inverses of each other, the following two properties hold.

```math
\log_b\left(b^{x}\right) = x \qquad\qquad b^{\log_b c} = c
```

### Log base 10 and ln

Two bases are used so often that they have their own names.

- The **common logarithm** uses base 10. On calculators and in school textbooks, log x without a base means log₁₀ x. Example: log 1,000 = 3 and log 0.01 = -2.
- The **natural logarithm** uses base e and is written **ln**. Example: ln e = 1 and ln 1 = 0.

> [!WARNING]
> Be careful with Python. The command `math.log(x)` with a single input computes ln, not the base 10 log. For base 10 use `math.log10(x)`, for base 2 use `math.log2(x)`, and for any other base use `math.log(x, b)`.

### Properties of logarithms

The properties of logarithms come straight from the exponent rules in Chapter 4. Look at this example: 4 × 8 = 2² × 2³ = 2⁵ = 32.

The exponents are added. Because a logarithm is an exponent, log₂ 32 = log₂ 4 + log₂ 8 = 2 + 3 = 5.

For M > 0, N > 0, and valid bases b and c, the following four properties hold.

```math
\begin{aligned}
\log_b (M \times N) &= \log_b M + \log_b N \\
\log_b \left(\frac{M}{N}\right) &= \log_b M - \log_b N \\
\log_b \left(M^{n}\right) &= n \times \log_b M \\
\log_b M &= \frac{\log_c M}{\log_c b}
\end{aligned}
```

- **Products** become sums, because exponents are added when you multiply numbers with the same base.
- **Quotients** become differences, because exponents are subtracted when you divide numbers with the same base.
- **Powers** come down as a multiplier in front, because if M = bᵏ, then Mⁿ = (bᵏ)ⁿ = bᵏⁿ.
- **Change of base** turns a logarithm in any base into a quotient of two logarithms in another base, for example base 10 on a calculator.

Here is an example of a change of base.

```math
\log_2 10 = \frac{\log 10}{\log 2} \approx \frac{1}{0.30103} \approx 3.32
```

This makes sense, because 2³ = 8 and 2⁴ = 16.

### Exponential equations

An **exponential equation** is an equation with the variable in the exponent. There are two main ways to solve one.

The first way is to make the bases the same. If both sides can be written with the same base, the exponents must be equal. Example: 2ˣ⁺¹ = 32. Because 32 = 2⁵, we have x + 1 = 5, so x = 4. Check: 2⁴⁺¹ = 2⁵ = 32.

Another example: 9ˣ = 27. Write 9 = 3² and 27 = 3³. Then 3²ˣ = 3³, so 2x = 3 and x = 3/2.

The second way, for bases that cannot be made the same, is to use a logarithm. Example: 2ˣ = 10. By the definition, x = log₂ 10 ≈ 3.32, as computed above.

### Logarithmic equations

A **logarithmic equation** is an equation with the variable inside the argument. The steps are as follows.

1. Combine all the logarithms into a single base b logarithm that equals a number k. Use the properties of logarithms if you need them.
2. Change to exponential form: argument = bᵏ.
3. Solve the equation you get.
4. Check the conditions: every argument in the original equation must be positive. Throw out any answer that breaks this rule.

Example: log₂(x - 1) = 3. Change to exponential form: x - 1 = 2³ = 8, so x = 9. Check the argument: 9 - 1 = 8, which is positive, so x = 9 is accepted.

Step 4 is important because step 1 can produce false answers, as in Example 4.

### Logarithmic scales and log-loss

The base 10 logarithm counts "how many times you multiply by 10". The numbers 1, 10, 100, and 1,000 have logs 0, 1, 2, and 3. On a **logarithmic scale**, equal distances mean equal factors, not equal differences.

Earthquake magnitude is an example of a logarithmic scale. Going up by 1 in magnitude means that the shaking recorded by the instrument is about 10 times larger.

In machine learning, learning rates are often tried at 0.1, 0.01, 0.001, and 0.0001. On a logarithmic scale, these values are equally spaced, because their logs are -1, -2, -3, and -4.

Now log-loss in simple terms. A **probability** is a number from 0 to 1 that says how likely something is to happen. For example, 0.9 means 90%. Suppose a model gives probability p to the answer that turns out to be correct. Its penalty is computed as -ln p.

| Probability for the correct answer (p) | Penalty -ln p (3 decimal places) |
|---|---|
| 1 | 0 |
| 0.9 | 0.105 |
| 0.5 | 0.693 |
| 0.1 | 2.303 |
| 0.01 | 4.605 |

We use the minus sign because ln p is negative for p between 0 and 1, so the penalty becomes positive. A model that is confident and correct gets almost no penalty.

A model that gives probability 0.01 to the correct answer gets a very heavy penalty, because the logarithm falls without limit as its argument approaches 0.

## Worked examples

### Example 1: Computing logarithms

Compute log₂ 8, log₃ (1/9), and log₄ 2.

- For log₂ 8, look for the exponent x with 2ˣ = 8. Because 2³ = 8, log₂ 8 = 3.
- For log₃ (1/9), look for x with 3ˣ = 1/9. Because 9 = 3², we have 1/9 = 3⁻² (negative exponents, Chapter 4). So log₃ (1/9) = -2.
- For log₄ 2, look for x with 4ˣ = 2. Because √4 = 2, 4 to the power 1/2 equals 2 (fractional exponents, Chapter 4). So log₄ 2 = 1/2.

Check: 2³ = 8, 3⁻² = 1/9, and √4 = 2. Everything matches.

### Example 2: Compound interest

Mrs. Sari saves Rp2,000,000 at 5% compound interest per year. What is the balance after 3 years, and how much more is that than with simple interest?

1. The multiplier per year is 1 + 0.05 = 1.05.
2. The balance after 3 years is A = 2,000,000 × 1.05³.
3. Compute 1.05³ = 1.05 × 1.05 × 1.05 = 1.157625.
4. Then A = 2,000,000 × 1.157625 = 2,315,250.

With simple interest, the interest is 5% × 2,000,000 = 100,000 per year, so the balance after 3 years is 2,300,000. The difference is Rp15,250, which is the interest on the interest.

Check year by year: 2,000,000 × 1.05 = 2,100,000, then 2,100,000 × 1.05 = 2,205,000, then 2,205,000 × 1.05 = 2,315,250. It matches.

### Example 3: An exponential equation solved by matching bases

Solve 4ˣ⁻¹ = 8ˣ.

```math
\begin{aligned}
4^{x-1} &= 8^{x} \\
\left(2^{2}\right)^{x-1} &= \left(2^{3}\right)^{x} \\
2^{2x-2} &= 2^{3x} \\
2x - 2 &= 3x \\
x &= -2
\end{aligned}
```

The reason: 4 and 8 are both powers of 2. Once the bases are the same, the exponents must be equal. The rest is an ordinary linear equation (Chapter 5).

Check: for x = -2, the left side is 4⁻³ = 1/64 and the right side is 8⁻² = 1/64. Both sides are equal.

### Example 4: A logarithmic equation and the argument condition

Solve log₃(x + 1) + log₃(x - 1) = 1.

1. Combine with the product property: log₃((x + 1)(x - 1)) = 1.
2. Change to exponential form: (x + 1)(x - 1) = 3¹ = 3.
3. Expand: x² - 1 = 3, so x² = 4, which gives x = 2 or x = -2.
4. Check the conditions in the original equation. For x = 2, the arguments are 3 and 1, both positive. For x = -2, the arguments are -1 and -3, both negative, so x = -2 is rejected.

Answer: x = 2. Check: log₃ 3 + log₃ 1 = 1 + 0 = 1.

The value x = -2 gets through step 3 because (-1) × (-3) = 3 is positive, even though each logarithm in the original equation is undefined. That is why step 4 is required.

## Partially worked examples

### Example A: Simplifying with the properties of logarithms

Compute log₂ 24 - log₂ 3 + log₂ 4.

1. The quotient property: log₂ 24 - log₂ 3 = log₂ (24/3) = log₂ 8.
2. The expression becomes log₂ 8 + log₂ 4 = \_\_\_ + \_\_\_.
3. The final result is \_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

Step 2: 3 + 2. Step 3: 5. Check in another way: log₂(24 ÷ 3 × 4) = log₂ 32 = 5.

</details>

### Example B: Half-life

A substance with a mass of 200 grams has a half-life of 5 days.

1. After 20 days, the number of half-lives that have passed is t/T = 20/5 = \_\_\_.
2. The amount left is 200 × (1/2)⁴ = 200 × \_\_\_ = \_\_\_ grams.
3. When will 25 grams be left? Write the equation, then divide both sides by 200.

```math
200 \times \left(\frac{1}{2}\right)^{t/5} = 25 \quad\Longrightarrow\quad \left(\frac{1}{2}\right)^{t/5} = \_\_\_
```

4. Write the result of step 3 as (1/2) raised to an integer: (1/2) to the power \_\_\_. Then t/5 = \_\_\_, so t = \_\_\_ days.

<details>
<summary>Answer: the blanks in Example B</summary>

Step 1: 4. Step 2: 1/16, then 12.5 grams. Step 3: 1/8. Step 4: the power 3, then t/5 = 3, so t = 15 days. Check: 200 → 100 → 50 → 25 in three periods of 5 days.

</details>

## Common mistakes

**Splitting the logarithm of a sum.**

❌ **Wrong:** log₂(4 + 4) = log₂ 4 + log₂ 4 = 4.

**Why it is wrong:** that property only holds for the logarithm of a product.

✅ **Correct:** log₂(4 + 4) = log₂ 8 = 3, while log₂(4 × 4) = 2 + 2 = 4.

**Confusing the quotient of two logarithms with the logarithm of a quotient.**

❌ **Wrong:** log₂ 8 ÷ log₂ 2 = log₂ 8 - log₂ 2 = 2.

**Why it is wrong:** the subtraction property holds for log₂(8/2), not for log₂ 8 divided by log₂ 2.

✅ **Correct:** log₂ 8 ÷ log₂ 2 = 3 ÷ 1 = 3, while log₂(8/2) = log₂ 4 = 2.

**Multiplying a and b before applying the exponent.**

❌ **Wrong:** for f(x) = 3 × 2ˣ, f(2) = 6² = 36.

**Why it is wrong:** exponents are done before multiplication (order of operations, Chapter 4).

✅ **Correct:** f(2) = 3 × 2² = 3 × 4 = 12.

**Adding up growth percentages.**

❌ **Wrong:** going up 10% per year for 3 years means going up 30%.

**Why it is wrong:** each increase is calculated from a value that has already gone up.

✅ **Correct:** 1.1³ = 1.331, so the increase is 33.1%.

**Forgetting the argument condition.**

❌ **Wrong:** accepting x = -2 in Example 4.

**Why it is wrong:** log₃(-1) is undefined.

✅ **Correct:** always check every argument in the original equation, and throw out answers that make one zero or negative.

**Thinking that `math.log` in Python is the base 10 log.**

❌ **Wrong:** expecting `math.log(100)` to give 2.

**Why it is wrong:** with a single input, `math.log` computes ln.

✅ **Correct:** `math.log(100)` ≈ 4.605, while `math.log10(100)` = 2.

## Recall check

Close the book, write your answers without looking, and only then check them against the sections above.

- What do a and b mean in f(x) = a × bˣ? When does this function describe decay?
- Write log₂ 8 = 3 in exponential form. What is the number 8 called here?
- Why must the argument of a logarithm be positive?
- Write the formulas for the four properties of logarithms: product, quotient, power, and change of base.
- What is the difference between log x and ln x? Which Python function computes each one?
- Why is the step of checking the conditions required for logarithmic equations?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Compute log₂ 32.

<details>
<summary>Answer 1</summary>

5\. Because 2⁵ = 32.

</details>

**2.** Compute log₃ (1/27).

<details>
<summary>Answer 2</summary>

-3. Because 27 = 3³, we have 1/27 = 3⁻³.

</details>

**3.** Write 5³ = 125 in logarithmic form. Then write log 0.01 = -2 in exponential form.

<details>
<summary>Answer 3</summary>

log₅ 125 = 3, and 10⁻² = 0.01. The base stays the base, and the exponent becomes the value of the logarithm.

</details>

**4.** For f(x) = 3 × 2ˣ, compute f(0), f(3), and f(-1).

<details>
<summary>Answer 4</summary>

f(0) = 3, f(3) = 24, and f(-1) = 3/2 = 1.5. Compute f(3) = 3 × 2³ = 3 × 8 and f(-1) = 3 × 2⁻¹ = 3 × 1/2.

</details>

### Medium

**5.** Compute log₆ 4 + log₆ 9.

<details>
<summary>Answer 5</summary>

2\. The product property: log₆(4 × 9) = log₆ 36 = 2, because 6² = 36.

</details>

**6.** Solve 3²ˣ⁻¹ = 27.

<details>
<summary>Answer 6</summary>

x = 2. Because 27 = 3³, we have 2x - 1 = 3, so x = 2. Check: for x = 2, 3²ˣ⁻¹ = 3³ = 27.

</details>

**7.** Compute log₄ 8. Hint: use the change of base property to base 2.

<details>
<summary>Answer 7</summary>

3/2. Change of base: log₄ 8 = log₂ 8 ÷ log₂ 4 = 3/2. Check: 4 to the power 3/2 = (√4)³ = 2³ = 8.

</details>

**8.** Solve log₂ x + log₂(x + 2) = 3. Do not forget to check the argument conditions.

<details>
<summary>Answer 8</summary>

x = 2. Combine: log₂(x(x + 2)) = 3, so x² + 2x = 8. Then x² + 2x - 8 = 0, or (x + 4)(x - 2) = 0.

The value x = -4 is rejected because the argument x = -4 is negative. Check: log₂ 2 + log₂ 4 = 1 + 2 = 3.

</details>

### Challenging

**9.** Dimas saves Rp5,000,000 at 6% compound interest per year. What is the balance after 2 years? How much does it differ from 6% simple interest per year?

<details>
<summary>Answer 9</summary>

The balance is Rp5,618,000, and the difference is Rp18,000. Compound interest: 5,000,000 × 1.06² = 5,000,000 × 1.1236 = 5,618,000. Simple interest: 5,000,000 + 2 × 300,000 = 5,600,000.

</details>

**10.** A bacteria culture contains 500 cells, and the number doubles every 3 hours. How many cells are there after 12 hours? After how many hours does the number reach 64,000 cells?

<details>
<summary>Answer 10</summary>

8,000 cells after 12 hours, and 64,000 cells after 21 hours. In 12 hours, the number doubles 12 ÷ 3 = 4 times: 500 × 2⁴ = 8,000. Then 64,000 ÷ 500 = 128 = 2⁷, so it takes 7 × 3 = 21 hours.

</details>

**11.** A motorcycle that costs Rp20,000,000 loses 15% of its value per year. Solve 0.85ⁿ = 0.5 with logarithms, using a calculator. Do not round the log values before dividing; then round n to two decimal places.

Next, find the first year at the end of which the motorcycle is worth less than Rp10,000,000. Also compute its value at the end of that year (round to the nearest rupiah).

<details>
<summary>Answer 11</summary>

n ≈ 4.27; the value is below Rp10,000,000 for the first time at the end of year 5, when it is about Rp8,874,106.

Compute n = log 0.5 ÷ log 0.85 ≈ 4.27. End of year 4: 20,000,000 × 0.85⁴ = Rp10,440,125 (still above). End of year 5: 20,000,000 × 0.85⁵ = 8,874,106.25 ≈ Rp8,874,106.

</details>

**12.** A model gives probability 0.8 to the correct answer on the first question, and probability 0.2 to the correct answer on the second question.

Compute the penalty -ln p for each question with a calculator, rounded to three decimal places. Which question has the larger penalty, and why does that make sense?

<details>
<summary>Answer 12</summary>

The first question gives 0.223 and the second gives 1.609, so the second question has the larger penalty. Compute -ln 0.8 ≈ 0.223 and -ln 0.2 ≈ 1.609.

On the second question, the model gave only a small probability to the correct answer, so it makes sense that its penalty is larger.

</details>

### Mixed review

**13.** (Chapter 4) Compute 16 to the power 3/4.

<details>
<summary>Answer 13</summary>

8\. First, 16 to the power 1/4 = 2, because 2⁴ = 16. Then 2³ = 8.

</details>

**14.** (Chapter 10) For f(x) = 2x + 3, find the inverse function f⁻¹(x), then compute f⁻¹(11).

<details>
<summary>Answer 14</summary>

f⁻¹(x) = (x - 3)/2 and f⁻¹(11) = 4. Write y = 2x + 3, solve for x: x = (y - 3)/2, then swap the variable names to get f⁻¹(x) = (x - 3)/2. Then f⁻¹(11) = 8/2 = 4. Check: f(4) = 2 × 4 + 3 = 11.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Precalculus 2e, 4.1 Exponential Functions](https://openstax.org/books/precalculus-2e/pages/4-1-exponential-functions)
- [Precalculus 2e, 4.3 Logarithmic Functions](https://openstax.org/books/precalculus-2e/pages/4-3-logarithmic-functions)
- [Precalculus 2e, 4.5 Logarithmic Properties](https://openstax.org/books/precalculus-2e/pages/4-5-logarithmic-properties)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 10](10-functions-and-graphs.md) · [All chapters](README.md) · [Chapter 12 →](12-trigonometry.md)
