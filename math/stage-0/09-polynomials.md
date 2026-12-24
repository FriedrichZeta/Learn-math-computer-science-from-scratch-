# Chapter 9. Polynomials

[← Chapter 8](08-systems-of-linear-equations.md) · [All chapters](README.md) · [Chapter 10 →](10-functions-and-graphs.md)

> [!NOTE]
> After this chapter, you can recognize a polynomial, name its degree and coefficients, and add, subtract, and multiply polynomials. You can also divide polynomials with long division and synthetic division, use the remainder theorem and the factor theorem, and factor polynomials of degree three.
>
> **Prerequisites:** Chapter 4 (exponent rules), Chapter 5 (like terms and the distributive property), and Chapter 7 (factoring quadratics and the roots of an equation).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Terms, coefficients, and degree](#terms-coefficients-and-degree)
  - [Adding and subtracting polynomials](#adding-and-subtracting-polynomials)
  - [Multiplying polynomials](#multiplying-polynomials)
  - [Three special identities](#three-special-identities)
  - [Long division](#long-division)
  - [Synthetic division](#synthetic-division)
  - [The remainder theorem](#the-remainder-theorem)
  - [The factor theorem](#the-factor-theorem)
  - [Factoring polynomials of degree three](#factoring-polynomials-of-degree-three)
  - [How many roots does a polynomial have?](#how-many-roots-does-a-polynomial-have)
- [Worked examples](#worked-examples)
  - [Example 1: Subtracting and reading the standard form](#example-1-subtracting-and-reading-the-standard-form)
  - [Example 2: Multiplying two polynomials](#example-2-multiplying-two-polynomials)
  - [Example 3: Long division with a quadratic divisor](#example-3-long-division-with-a-quadratic-divisor)
  - [Example 4: Factoring a polynomial of degree three](#example-4-factoring-a-polynomial-of-degree-three)
- [Partially worked examples](#partially-worked-examples)
  - [Example A: Synthetic division](#example-a-synthetic-division)
  - [Example B: Factoring with a missing term](#example-b-factoring-with-a-missing-term)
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

Polynomials appear whenever a quantity is calculated by adding up powers of a variable. One example is the volume of a box made from a sheet of cardboard.

If you cut squares x cm wide from the corners, the volume becomes a polynomial of degree three in x. The quadratic expressions in Chapter 7 are actually polynomials too: polynomials of degree two.

In machine learning, polynomials are used in **polynomial regression**: a model that predicts a value with a formula such as y = w₀ + w₁x + w₂x².

The computer looks for the coefficients w₀, w₁, w₂ that fit the data best. A degree that is too high makes the curve follow every data point, including the random disturbances (noise), so its predictions for new data are actually poor.

To be honest, this chapter does not yet cover how to find those coefficients. It gives you the language: degree, coefficients, and how to work with polynomials. Chapter 10 will use this language to read the graphs of functions.

## Core concepts

### Terms, coefficients, and degree

Look at the expression 3x² - 5x + 7. It has three **terms** (the parts separated by a + or - sign): 3x², -5x, and 7.

A **polynomial** is a sum of terms of the form a·xⁿ, where a is a number and n is a whole number (0, 1, 2, 3, and so on).

Every term has a **coefficient**, the number in front of the variable. The coefficient of 3x² is 3, and the coefficient of -5x is -5. Remember that -x² has coefficient -1 and x³ has coefficient 1. A term without a variable, such as 7, is called the **constant term**.

The **degree** of a term is the exponent of its variable. The term 3x² has degree 2, the term -5x has degree 1, and the term 7 has degree 0 (because 7 = 7x⁰; remember x⁰ = 1 from Chapter 4).

The **degree of a polynomial** is the degree of its highest term. So 3x² - 5x + 7 has degree 2.

A polynomial is in **standard form** when its terms are ordered from the highest power to the lowest. The coefficient of the first term in standard form is called the **leading coefficient**. Look at the following table.

| Polynomial | Standard form | Degree | Leading coefficient | Constant term |
|---|---|---|---|---|
| 4 + 2x | 2x + 4 | 1 | 2 | 4 |
| 7 - x² + 3x | -x² + 3x + 7 | 2 | -1 | 7 |
| 5x - 2x³ + x⁴ | x⁴ - 2x³ + 5x | 4 | 1 | 0 |

A polynomial of degree 1 is called **linear**, degree 2 is called **quadratic**, and degree 3 is called **cubic**. Expressions such as 1/x, √x, or 2ˣ are not polynomials.

The reason: 1/x = x⁻¹ has a negative exponent, √x is x to the power 1/2 (a fractional exponent), and 2ˣ puts the variable in the exponent.

### Adding and subtracting polynomials

Adding polynomials means combining like terms, as in Chapter 5. Like terms are terms with the same variable and the same exponent. For example:

(2x² + 3x - 5) + (x² - 4x + 1) = 3x² - x - 4.

Here is how: 2x² + x² = 3x², then 3x - 4x = -x, then -5 + 1 = -4.

When you subtract, the minus sign in front of the parentheses applies to **every** term inside them. Change all the signs first, then combine.

```math
\begin{aligned}
&(5x^3 - 2x + 1) - (2x^3 + x^2 - 3x + 4) \\
&= 5x^3 - 2x + 1 - 2x^3 - x^2 + 3x - 4 \\
&= 3x^3 - x^2 + x - 3
\end{aligned}
```

### Multiplying polynomials

Multiplication uses the exponent rule from Chapter 4: xᵃ · xᵇ = xᵃ⁺ᵇ. So x² · x³ = x⁵, not x⁶. To multiply one term by a polynomial, use the distributive property:

2x(3x² - x + 4) = 6x³ - 2x² + 8x.

To multiply two polynomials, multiply **every** term of the first polynomial by **every** term of the second. Then combine like terms. For example:

```math
\begin{aligned}
(x + 2)(x^2 - 3x + 1) &= x^3 - 3x^2 + x + 2x^2 - 6x + 2 \\
&= x^3 - x^2 - 5x + 2
\end{aligned}
```

Notice the degrees. A polynomial of degree 1 times a polynomial of degree 2 gives degree 1 + 2 = 3. This rule always holds: the degree of a product equals the sum of the degrees of the two polynomials.

### Three special identities

The following three products come up very often, so it is worth memorizing them. All three come from ordinary multiplication.

```math
\begin{aligned}
(a + b)^2 &= a^2 + 2ab + b^2 \\
(a - b)^2 &= a^2 - 2ab + b^2 \\
(a + b)(a - b) &= a^2 - b^2
\end{aligned}
```

Examples of their use:

- (x + 3)² = x² + 6x + 9, because 2 · x · 3 = 6x.
- (2x - 5)² = 4x² - 20x + 25, because (2x)² = 4x² and 2 · 2x · 5 = 20x.
- (x + 4)(x - 4) = x² - 16.

These identities also help with quick mental arithmetic. For example, 49 × 51 = (50 - 1)(50 + 1) = 2,500 - 1 = 2,499. Another example: 101² = (100 + 1)² = 10,000 + 200 + 1 = 10,201.

### Long division

Recall division with a remainder from Chapter 1: 17 divided by 5 is 3 with remainder 2, because 17 = 5 × 3 + 2. Polynomials can be divided in the same way.

To make this easier, we give the polynomial a name, such as P(x), read "P of x". The notation P(2) means the value of P(x) when x is replaced by 2 (substitution, Chapter 5).

When P(x) is divided by D(x), we look for a **quotient** Q(x) and a **remainder** R(x) such that

```math
P(x) = D(x) \cdot Q(x) + R(x)
```

where the degree of the remainder is smaller than the degree of the **divisor** D(x). Let's divide P(x) = x³ - 2x² + 4x - 5 by x - 1.

1. Divide the first term of P(x) by the first term of the divisor: x³ ÷ x = x². This is the first term of the quotient.
2. Multiply x² by the divisor: x²(x - 1) = x³ - x². Subtract it from P(x): (x³ - 2x² + 4x - 5) - (x³ - x²) = -x² + 4x - 5.
3. Repeat with what is left: -x² ÷ x = -x. Then -x(x - 1) = -x² + x. Subtract: (-x² + 4x - 5) - (-x² + x) = 3x - 5.
4. Repeat again: 3x ÷ x = 3. Then 3(x - 1) = 3x - 3. Subtract: (3x - 5) - (3x - 3) = -2.
5. The remainder -2 has degree 0, which is smaller than the degree of the divisor (1). Stop.

So the quotient is x² - x + 3 and the remainder is -2. You can check it: (x - 1)(x² - x + 3) - 2 = x³ - 2x² + 4x - 5.

If a power is missing, write that term with coefficient 0 so the columns stay tidy. For example, write x³ - 8 as x³ + 0x² + 0x - 8.

### Synthetic division

If the divisor has the form x - k, there is a shortcut called **synthetic division** (also called Horner's method). We work only with the coefficients. For P(x) = x³ - 2x² + 4x - 5 divided by x - 1, the value of k is 1.

1. Write the coefficients of P(x) in order: 1, -2, 4, -5.
2. Bring the first coefficient (1) down to the sum row.
3. Multiply the number in the sum row by k, write the result under the next coefficient, then add.
4. Repeat step 3 until you reach the last coefficient.

| Row | x³ | x² | x | constant term |
|---|---|---|---|---|
| Coefficients of P(x) | 1 | -2 | 4 | -5 |
| Times k = 1 | | 1 | -1 | 3 |
| Sum | 1 | -1 | 3 | -2 |

The last number in the sum row (-2) is the remainder. The numbers before it (1, -1, 3) are the coefficients of the quotient, whose degree is one lower than the degree of P(x). So the quotient is x² - x + 3, the same as with long division.

> [!WARNING]
> Be careful with the sign of k. The divisor x - 1 gives k = 1, but the divisor x + 2 gives k = -2, because x + 2 = x - (-2).

### The remainder theorem

There is a faster way if you only need the remainder. The **remainder theorem** says: the remainder when P(x) is divided by x - k equals P(k).

The reason is simple. We know that P(x) = (x - k)·Q(x) + R, where R is a number (the degree of the remainder must be smaller than 1, so it is 0). Replace x with k: P(k) = (k - k)·Q(k) + R = 0 + R = R.

Check it with the example above: P(1) = 1 - 2 + 4 - 5 = -2. This matches the remainder from synthetic division.

### The factor theorem

If the remainder is zero, the division comes out exactly. This means that x - k is a **factor** of P(x). This is the **factor theorem**: x - k is a factor of P(x) if and only if P(k) = 0.

The words "if and only if" mean that it works in both directions. If P(k) = 0, then x - k is a factor.

Conversely, if x - k is a factor, then P(k) = 0. A number k that makes P(k) = 0 is called a **root** (or zero) of P(x), just like the roots of a quadratic equation in Chapter 7.

Example: P(x) = x³ - 2x² - x + 2. Compute P(1) = 1 - 2 - 1 + 2 = 0. So x - 1 is a factor of P(x).

### Factoring polynomials of degree three

How do you guess k? If the leading coefficient is 1 and all coefficients are integers, every integer root must divide the constant term. So the candidate roots are the factors of the constant term, both positive and negative. The steps are:

1. List the candidate roots: the factors of the constant term, with + and - signs.
2. Try the candidates one by one until you find a k with P(k) = 0.
3. Divide P(x) by x - k using synthetic division. The quotient is a quadratic polynomial.
4. Factor that quadratic with the methods from Chapter 7.

For P(x) = x³ - 2x² - x + 2, the constant term is 2, so the candidates are ±1 and ±2. We already know that P(1) = 0.

Synthetic division with k = 1 on the coefficients 1, -2, -1, 2 gives the sum row 1, -1, -2, 0. The quotient is x² - x - 2 = (x - 2)(x + 1). So

x³ - 2x² - x + 2 = (x - 1)(x - 2)(x + 1), with roots 1, 2, and -1.

If no candidate gives P(k) = 0, the polynomial has no integer roots, and this trial method does not work. If the leading coefficient is not 1, the roots can be fractions. This chapter does not cover that case.

### How many roots does a polynomial have?

Each root k gives one factor x - k, and each of those factors has degree 1. The factors are multiplied, so their degrees are added. For this reason, a polynomial of degree n has **at most n real roots**.

The words "at most" are important. Some examples:

- x³ - 2x² - x + 2 has degree 3 and has exactly 3 roots: 1, 2, and -1.
- x² + 1 has degree 2 but has no real roots, because its discriminant is -4 < 0 (Chapter 7).
- x³ - x² + x - 1 = (x - 1)(x² + 1) has degree 3 but has only 1 real root, which is 1.
- (x - 2)² has degree 2 and has one repeated root, which is 2.

## Worked examples

### Example 1: Subtracting and reading the standard form

Simplify (2x³ - x + 4) - (x³ - 3x² - x + 6), then find the degree, the leading coefficient, and the constant term.

Step 1, change the sign of every term in the second parentheses: 2x³ - x + 4 - x³ + 3x² + x - 6.

Step 2, combine like terms. Power 3: 2x³ - x³ = x³. Power 2: 3x². Power 1: -x + x = 0. Constant term: 4 - 6 = -2.

The result is x³ + 3x² - 2. Its degree is 3, its leading coefficient is 1, and its constant term is -2.

Check with x = 1. Original expression: (2 - 1 + 4) - (1 - 3 - 1 + 6) = 5 - 3 = 2. Final expression: 1 + 3 - 2 = 2. The results are the same.

### Example 2: Multiplying two polynomials

Expand (2x - 3)(x² + 4x - 1).

Step 1, multiply 2x by every term: 2x³ + 8x² - 2x.

Step 2, multiply -3 by every term: -3x² - 12x + 3.

Step 3, combine: 2x³ + (8x² - 3x²) + (-2x - 12x) + 3 = 2x³ + 5x² - 14x + 3.

Check with x = 1. Original expression: (2 - 3)(1 + 4 - 1) = (-1)(4) = -4. Final expression: 2 + 5 - 14 + 3 = -4. They match.

### Example 3: Long division with a quadratic divisor

Divide 2x³ + 3x² - x + 5 by x² + 1.

Step 1: 2x³ ÷ x² = 2x. Multiply: 2x(x² + 1) = 2x³ + 2x. Subtract: (2x³ + 3x² - x + 5) - (2x³ + 2x) = 3x² - 3x + 5.

Step 2: 3x² ÷ x² = 3. Multiply: 3(x² + 1) = 3x² + 3. Subtract: (3x² - 3x + 5) - (3x² + 3) = -3x + 2.

Step 3: the remainder -3x + 2 has degree 1, which is smaller than the degree of the divisor (2). Stop. The quotient is 2x + 3 and the remainder is -3x + 2.

Check: (x² + 1)(2x + 3) = 2x³ + 3x² + 2x + 3. Add the remainder: 2x³ + 3x² + 2x + 3 - 3x + 2 = 2x³ + 3x² - x + 5. This is the original polynomial.

### Example 4: Factoring a polynomial of degree three

Factor P(x) = x³ - 6x² + 11x - 6.

Step 1, candidate roots: the factors of 6, which are ±1, ±2, ±3, ±6.

Step 2, try x = 1: P(1) = 1 - 6 + 11 - 6 = 0. So x - 1 is a factor (factor theorem).

Step 3, divide using synthetic division, k = 1:

| Row | x³ | x² | x | constant term |
|---|---|---|---|---|
| Coefficients of P(x) | 1 | -6 | 11 | -6 |
| Times k = 1 | | 1 | -5 | 6 |
| Sum | 1 | -5 | 6 | 0 |

The quotient is x² - 5x + 6, with remainder 0.

Step 4, factor the quadratic (Chapter 7): x² - 5x + 6 = (x - 2)(x - 3).

So x³ - 6x² + 11x - 6 = (x - 1)(x - 2)(x - 3). The roots are 1, 2, and 3. Check: P(2) = 8 - 24 + 22 - 6 = 0 and P(3) = 27 - 54 + 33 - 6 = 0.

![Figure 9.1](images/ch09-cubic.png)

*Figure 9.1. The graph of P(x) = x³ - 6x² + 11x - 6 crosses the x-axis exactly at its roots: 1, 2, and 3. Chapter 10 covers graphs of functions in full.*

## Partially worked examples

### Example A: Synthetic division

Divide P(x) = 2x³ - 5x² + x + 7 by x - 2. Complete the following table.

| Row | x³ | x² | x | constant term |
|---|---|---|---|---|
| Coefficients of P(x) | 2 | -5 | 1 | 7 |
| Times k = 2 | | 4 | \_\_\_ | \_\_\_ |
| Sum | 2 | -1 | \_\_\_ | \_\_\_ |

Quotient: \_\_\_. Remainder: \_\_\_. Check the remainder with the remainder theorem: P(2) = 16 - 20 + 2 + 7 = \_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

The row "Times k = 2": 4, -2, -2. The sum row: 2, -1, -1, 5. Quotient 2x² - x - 1, remainder 5. P(2) = 5, the same as the remainder.

</details>

### Example B: Factoring with a missing term

Factor P(x) = x³ - 7x - 6. Notice that there is no x² term, so its coefficient is 0.

Candidate roots: ±1, ±2, ±3, ±6. Try x = -1: P(-1) = -1 + 7 - 6 = \_\_\_. So a factor is \_\_\_.

Synthetic division with k = -1 on the coefficients 1, 0, -7, -6 gives the sum row 1, \_\_\_, \_\_\_, \_\_\_.

Quotient: \_\_\_ = (x - 3)(\_\_\_). So P(x) = \_\_\_, with roots \_\_\_.

<details>
<summary>Answer: the blanks in Example B</summary>

P(-1) = 0, so a factor is x + 1. The sum row: 1, -1, -6, 0. Quotient x² - x - 6 = (x - 3)(x + 2). So P(x) = (x + 1)(x - 3)(x + 2), with roots -1, 3, and -2.

</details>

## Common mistakes

**Thinking that (a + b)² = a² + b².**

❌ **Wrong:** (x + 3)² = x² + 9. This is wrong because (x + 3)² = (x + 3)(x + 3), and the cross products give 3x twice. Check with x = 1: (1 + 3)² = 16, but 1 + 9 = 10.

✅ **Correct:** (x + 3)² = x² + 6x + 9.

**Applying the minus sign only to the first term.**

❌ **Wrong:** (5x² + 2x) - (3x² - 4x) = 2x² - 2x. A minus sign in front of parentheses applies to every term inside, so -(-4x) = +4x.

✅ **Correct:** 2x² + 6x.

**Multiplying exponents when you should add them.**

❌ **Wrong:** x² · x³ = x⁶. By Chapter 4, x² · x³ = x · x · x · x · x = x⁵. A similar mistake: 2x² + 3x² = 5x⁴. When you add like terms, the exponent stays the same: 2x² + 3x² = 5x².

**Forgetting the 0 coefficients in synthetic division.**

❌ **Wrong:** dividing x³ - 8 by x - 2 using only the coefficients 1 and -8. The columns shift and the result is a mess.

✅ **Correct:** use the coefficients 1, 0, 0, -8, which give the quotient x² + 2x + 4 with remainder 0.

**Using the wrong sign for k.**

❌ **Wrong:** dividing by x + 2 using k = 2. Synthetic division works for divisors x - k, and x + 2 = x - (-2).

✅ **Correct:** k = -2.

**Reading the degree from the term written first.**

❌ **Wrong:** saying that 3x + 2x⁴ - 1 has degree 1. The degree is set by the highest power, wherever it appears.

✅ **Correct:** the standard form is 2x⁴ + 3x - 1, with degree 4 and leading coefficient 2.

## Recall check

Write your answers without looking back. Only when you are finished, check them against the Core concepts section.

- What do the degree of a polynomial, the leading coefficient, and the constant term mean?
- Write the three special identities: (a + b)², (a - b)², and (a + b)(a - b).
- In the division P(x) = D(x)·Q(x) + R(x), what condition must the remainder R(x) satisfy?
- List the steps of synthetic division for a divisor x - k.
- What do the remainder theorem and the factor theorem say?
- At most how many real roots does a polynomial of degree 5 have?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Write 5 - 2x + 7x³ - x² in standard form. Then find its degree, leading coefficient, and constant term.

<details>
<summary>Answer 1</summary>

Standard form 7x³ - x² - 2x + 5. Degree 3, leading coefficient 7, constant term 5. Order the terms from power 3 down to power 0.

</details>

**2.** Simplify (4x² - 3x + 2) + (-x² + 5x - 7).

<details>
<summary>Answer 2</summary>

3x² + 2x - 5. Combine: 4x² - x² = 3x², then -3x + 5x = 2x, then 2 - 7 = -5.

</details>

**3.** Simplify (6x² + x - 4) - (2x² - 3x + 1).

<details>
<summary>Answer 3</summary>

4x² + 4x - 5. Change the signs in the second parentheses: 6x² + x - 4 - 2x² + 3x - 1, then combine like terms.

</details>

**4.** Expand (x - 5)².

<details>
<summary>Answer 4</summary>

x² - 10x + 25. Use (a - b)² = a² - 2ab + b² with a = x and b = 5, so 2ab = 10x.

</details>

### Medium

**5.** Expand (x + 3)(x² - 2x + 4).

<details>
<summary>Answer 5</summary>

x³ + x² - 2x + 12. The products: x³ - 2x² + 4x + 3x² - 6x + 12. Combine: -2x² + 3x² = x² and 4x - 6x = -2x.

</details>

**6.** (a) Expand (3x - 4)(3x + 4).  
(b) Compute 98 × 102 without a calculator, using the identity (a + b)(a - b).

<details>
<summary>Answer 6</summary>

(a) 9x² - 16, because (3x)² - 4² = 9x² - 16.  
(b) 9,996, because 98 × 102 = (100 - 2)(100 + 2) = 10,000 - 4.

</details>

**7.** Divide x³ + 4x² - 3x + 1 by x + 2 using synthetic division. Write the quotient and the remainder.

<details>
<summary>Answer 7</summary>

Quotient x² + 2x - 7, remainder 15. Use k = -2 on the coefficients 1, 4, -3, 1: the sum row is 1, 2, -7, 15. Check: P(-2) = -8 + 16 + 6 + 1 = 15.

</details>

**8.** Without dividing, find the remainder when x⁴ - 3x² + 2x - 5 is divided by x - 2.

<details>
<summary>Answer 8</summary>

The remainder is 3. By the remainder theorem, it is P(2) = 16 - 12 + 4 - 5 = 3.

</details>

### Challenging

**9.** Divide 2x³ - 3x² + 4x + 1 by x² - x + 1 using long division. Write the quotient and the remainder.

<details>
<summary>Answer 9</summary>

Quotient 2x - 1, remainder x + 2. Step 1: 2x³ ÷ x² = 2x, then subtract 2x³ - 2x² + 2x, which leaves -x² + 2x + 1. Step 2: -x² ÷ x² = -1, then subtract -x² + x - 1, which leaves x + 2.

</details>

**10.** Factor x³ + 2x² - 5x - 6 completely, then list all its roots.

<details>
<summary>Answer 10</summary>

(x + 1)(x - 2)(x + 3), with roots -1, 2, and -3. P(-1) = -1 + 2 + 5 - 6 = 0.

Synthetic division with k = -1 on 1, 2, -5, -6 gives 1, 1, -6, 0. The quotient is x² + x - 6 = (x - 2)(x + 3).

</details>

**11.** You are given that x - 2 is a factor of x³ + ax² - 4x + 4. Find the value of a, then factor the polynomial completely.

<details>
<summary>Answer 11</summary>

a = -1, and the polynomial is (x - 2)(x - 1)(x + 2). Factor theorem: P(2) = 8 + 4a - 8 + 4 = 4a + 4 = 0, so a = -1.

Synthetic division with k = 2 on 1, -1, -4, 4 gives 1, 1, -2, 0. Then x² + x - 2 = (x - 1)(x + 2).

</details>

**12.** Rina makes an open box (no lid) from a piece of cardboard that measures 20 cm × 12 cm. Rina cuts a square with side x cm from each corner, then folds the sides up. The volume of the box is V(x) = x(20 - 2x)(12 - 2x).

(a) Write V(x) in standard form and state its degree.  
(b) Compute the volume of the box when x = 3.

<details>
<summary>Answer 12</summary>

(a) V(x) = 4x³ - 64x² + 240x, with degree 3.

(b) 252 cm³. For (a): (20 - 2x)(12 - 2x) = 4x² - 64x + 240, then multiply by x. For (b): V(3) = 3 × 14 × 6 = 252.

</details>

### Mixed review

**13.** (Chapter 6) Solve the inequality 3 - 2x ≥ 9.

<details>
<summary>Answer 13</summary>

x ≤ -3. Subtract 3 from both sides: -2x ≥ 6. Divide by -2 and flip the inequality sign: x ≤ -3.

</details>

**14.** (Chapter 8) Solve the system of equations 2x + y = 7 and x - y = 2.

<details>
<summary>Answer 14</summary>

x = 3 and y = 1. Add the two equations: 3x = 9, so x = 3. Substitute into x - y = 2: y = 1.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Precalculus 2e, 3.5 Dividing Polynomials](https://openstax.org/books/precalculus-2e/pages/3-5-dividing-polynomials)
- [Precalculus 2e, 3.6 Zeros of Polynomial Functions](https://openstax.org/books/precalculus-2e/pages/3-6-zeros-of-polynomial-functions)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 8](08-systems-of-linear-equations.md) · [All chapters](README.md) · [Chapter 10 →](10-functions-and-graphs.md)
