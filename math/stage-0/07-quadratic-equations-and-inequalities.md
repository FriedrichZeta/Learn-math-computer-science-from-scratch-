# Chapter 7. Quadratic equations and inequalities

[← Chapter 6](06-linear-inequalities-and-absolute-value.md) · [All chapters](README.md) · [Chapter 8 →](08-systems-of-linear-equations.md)

> [!NOTE]
> After this chapter, you will be able to multiply two binomials, factor quadratic expressions, and solve quadratic equations in three ways: factoring, completing the square, and the quadratic formula.
>
> You will also be able to read the discriminant to find out how many roots there are. Finally, you will be able to solve quadratic inequalities with a number line and test points.
>
> **Prerequisites:** Chapters 1 to 6, especially Chapter 4 (exponents and roots), Chapter 5 (algebra and linear equations), and Chapter 6 (inequalities and interval notation).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [What is a quadratic equation](#what-is-a-quadratic-equation)
  - [Multiplying two binomials](#multiplying-two-binomials)
  - [Factoring: the reverse of multiplying](#factoring-the-reverse-of-multiplying)
  - [The zero product property](#the-zero-product-property)
  - [Completing the square](#completing-the-square)
  - [The quadratic formula](#the-quadratic-formula)
  - [The discriminant: how many roots there are](#the-discriminant-how-many-roots-there-are)
  - [Choosing a method](#choosing-a-method)
  - [Quadratic inequalities](#quadratic-inequalities)
  - [Word problems: the area of a rectangle](#word-problems-the-area-of-a-rectangle)
- [Worked examples](#worked-examples)
  - [Example 1: Factoring, then checking with the quadratic formula](#example-1-factoring-then-checking-with-the-quadratic-formula)
  - [Example 2: A trinomial with a ≠ 1](#example-2-a-trinomial-with-a--1)
  - [Example 3: A quadratic inequality](#example-3-a-quadratic-inequality)
  - [Example 4: A word problem about a garden](#example-4-a-word-problem-about-a-garden)
- [Partially worked examples](#partially-worked-examples)
  - [Example A: Factoring](#example-a-factoring)
  - [Example B: The quadratic formula](#example-b-the-quadratic-formula)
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

Many everyday calculations multiply two quantities that are both unknown. One example is the area of a floor: length times width.

If the length depends on the width, x × x = x² appears, and the equation becomes a quadratic equation. The same form shows up in the path of a thrown ball and in a seller's profit and loss calculations.

Squares appear often in machine learning. The most common measure of error, the **squared error** (the difference between the prediction and the correct answer, then squared), is a quadratic expression.

You will rarely solve quadratic equations by hand there, though. So think of this chapter as preparation: factoring and understanding roots will be used again in Chapter 9 (polynomials) and Chapter 10 (quadratic functions).

## Core concepts

### What is a quadratic equation

In Chapter 5 you solved linear equations, such as 2x + 3 = 11. There, the highest power of x is one. A **quadratic equation** is an equation in which the highest power of the variable is two. Its general form is:

```math
ax^2 + bx + c = 0, \quad a \neq 0
```

Here a, b, and c are known numbers. The number a is the coefficient of x², b is the coefficient of x, and c is the constant (terms from Chapter 5). The condition a ≠ 0 matters. If a = 0, the x² term disappears and the equation becomes linear.

Examples of reading off a, b, and c:

- 2x² - 3x + 1 = 0: a = 2, b = -3, c = 1.
- x² - 9 = 0: a = 1, b = 0, c = -9.
- x² = 5x - 6 must first be moved to one side: x² - 5x + 6 = 0. So a = 1, b = -5, c = 6.

Notice that b and c carry the signs in front of them. A value of x that makes the equation true is called a **root** or solution of the equation.

The word "root" here is different from the square root in Chapter 4. It only means "a value of x that works". A quadratic equation has at most two roots.

### Multiplying two binomials

A **binomial** is an expression made of two terms, for example x + 2 or 2x - 1. To multiply two binomials, use the distributive property from Chapter 5 twice. Every term in the first parentheses is multiplied by every term in the second parentheses.

```math
\begin{aligned}
(x + 2)(x + 3) &= x(x + 3) + 2(x + 3) \\
&= x^2 + 3x + 2x + 6 \\
&= x^2 + 5x + 6
\end{aligned}
```

There are four multiplications: x × x, x × 3, 2 × x, and 2 × 3. Remember from Chapter 4 that x × x = x². After that, combine like terms: 3x + 2x = 5x.

A few more results that we will use often:

- (x - 4)(x + 1) = x² + x - 4x - 4 = x² - 3x - 4
- (2x + 1)(x - 3) = 2x² - 6x + x - 3 = 2x² - 5x - 3
- (x + 3)(x - 3) = x² - 3x + 3x - 9 = x² - 9
- (x + 3)² = (x + 3)(x + 3) = x² + 3x + 3x + 9 = x² + 6x + 9

The last two results are special. In (x + 3)(x - 3), the two middle terms cancel each other. In (x + 3)², the middle term is 6x (twice 3x), and the last term is 3² = 9.

**Summary:** multiply every term in the first parentheses by every term in the second (four multiplications), then combine like terms.

### Factoring: the reverse of multiplying

**Factoring** means writing an expression as a product. It is the reverse of expanding (multiplying out the parentheses). Expanding (x + 2)(x + 3) gives x² + 5x + 6. Factoring x² + 5x + 6 gives (x + 2)(x + 3). There are four patterns you need to recognize.

**Pattern 1: a common factor.** If all terms contain the same factor, take that factor out (as in Chapter 5).

- x² - 5x = x(x - 5), because both terms contain x.
- 3x² + 6x = 3x(x + 2), because both terms contain 3 and x.

**Pattern 2: the difference of two squares.** An expression of the form "a square minus a square" can always be factored like this:

```math
a^2 - b^2 = (a + b)(a - b)
```

In this formula, a and b are just names for any two expressions, not the a and b from the general form of a quadratic equation.

- x² - 9 = x² - 3² = (x + 3)(x - 3)
- 4x² - 25 = (2x)² - 5² = (2x + 5)(2x - 5)

> [!WARNING]
> Be careful: x² + 9 (the sum of two squares) cannot be factored with this pattern.

**Pattern 3: trinomials with a = 1.** A **trinomial** is an expression with three terms, for example x² + 7x + 12. For the form x² + bx + c, look for two numbers p and q that meet two conditions:

- p × q = c (their product equals the constant), and
- p + q = b (their sum equals the coefficient of x).

Then x² + bx + c = (x + p)(x + q).

Example: x² + 7x + 12. The pairs whose product is 12 are 1 and 12, 2 and 6, and 3 and 4. The pair whose sum is 7 is 3 and 4. So x² + 7x + 12 = (x + 3)(x + 4).

An example with negative signs: x² - 3x - 4. The product must be -4 and the sum must be -3.

The pair -4 and 1 works, because (-4) × 1 = -4 and -4 + 1 = -3. So x² - 3x - 4 = (x - 4)(x + 1).

Hints about signs (from the sign rules in Chapter 1):

- If c is positive, p and q have the same sign, namely the sign of b.
- If c is negative, p and q have opposite signs.

**Pattern 4: trinomials with a ≠ 1.** For an expression like 2x² - 5x - 3, use the method of **splitting the middle term**:

1. Calculate a × c. Here it is 2 × (-3) = -6.
2. Find two numbers whose product is a × c and whose sum is b. Here they are -6 and 1, because (-6) × 1 = -6 and -6 + 1 = -5.
3. Split the middle term using those two numbers: 2x² - 6x + x - 3.
4. Factor the first two terms and the last two terms: 2x(x - 3) + 1(x - 3).
5. Take out the shared parentheses: (2x + 1)(x - 3).

This matches the multiplication in the previous subsection. A good habit: after factoring, multiply the result out again to check it.

### The zero product property

This is the key that makes factoring useful. The **zero product property** says: if A × B = 0, then A = 0 or B = 0 (or both). The reason is simple. The product of two numbers that are both nonzero can never be zero.

Example: solve (x - 4)(x + 1) = 0. One of the parentheses must be zero:

- x - 4 = 0, so x = 4, or
- x + 1 = 0, so x = -1.

So the roots are x = 4 or x = -1. Check: (4 - 4)(4 + 1) = 0 × 5 = 0, and (-1 - 4)(-1 + 1) = (-5) × 0 = 0. Both are correct.

The full steps for solving a quadratic equation by factoring:

1. Move all terms to one side so that the right side is 0.
2. Factor the left side.
3. Set each factor equal to 0, then solve.
4. Check by substituting back.

Example: x² = 5x. First move everything to one side: x² - 5x = 0. Factor: x(x - 5) = 0. So x = 0 or x = 5. Do not divide both sides by x, because you would lose the root x = 0.

### Completing the square

Not every quadratic expression is easy to factor. The second method uses the pattern (x + 3)² = x² + 6x + 9. Notice that 9 is the square of half the coefficient of x: 6 ÷ 2 = 3, and 3² = 9. In general:

```math
x^2 + bx + \left(\frac{b}{2}\right)^2 = \left(x + \frac{b}{2}\right)^2
```

Adding (b/2)² to get a perfect square is called **completing the square**.

Example: solve x² + 6x - 7 = 0.

1. Move the constant to the right: x² + 6x = 7.
2. Half of 6 is 3, and its square is 9. Add 9 to both sides: x² + 6x + 9 = 16.
3. Write the left side as a square: (x + 3)² = 16.
4. There are two numbers whose square is 16, namely 4 and -4. So x + 3 = 4 or x + 3 = -4.
5. Then x = 1 or x = -7.

Step 4 is important. In Chapter 4, √16 = 4 means the positive square root. But (-4)² is also 16. So when you solve y² = 16, the answer is y = 4 or y = -4.

The two are often written together with the symbol **±** (read "plus or minus"): y = ±4.

This method also works when the roots are not integers. Example: x² - 4x - 1 = 0. Move the constant: x² - 4x = 1. Half of -4 is -2, and its square is 4.

Add 4 to both sides: (x - 2)² = 5. So x - 2 = ±√5, which gives x = 2 + √5 or x = 2 - √5.

Note: this method is easiest when a = 1. If a is not 1, first divide every term by a.

### The quadratic formula

If you complete the square on the general form ax² + bx + c = 0, the result is a ready-made formula. It is called the **quadratic formula**. You do not need to memorize how it is derived, only the formula itself:

```math
x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
```

The ± sign gives two roots: one uses +, the other uses -. The whole numerator, including -b, is divided by 2a.

Example: 2x² + 3x - 2 = 0. Here a = 2, b = 3, and c = -2.

```math
\begin{aligned}
x &= \frac{-3 \pm \sqrt{3^2 - 4(2)(-2)}}{2(2)} = \frac{-3 \pm \sqrt{9 + 16}}{4} = \frac{-3 \pm 5}{4} \\
x &= \frac{2}{4} = \frac{1}{2} \quad \text{or} \quad x = \frac{-8}{4} = -2
\end{aligned}
```

The quadratic formula always works, even when factoring is hard.

Example: x² - 4x - 1 = 0, with a = 1, b = -4, c = -1. Then b² - 4ac = 16 + 4 = 20, and √20 = 2√5 (simplifying radicals, Chapter 4). So x = (4 ± 2√5)/2 = 2 ± √5. This is the same result as with completing the square.

### The discriminant: how many roots there are

The part under the square root sign in the quadratic formula is called the **discriminant**, written D:

```math
D = b^2 - 4ac
```

Before we discuss what it means, we need one more term. The **real numbers** are all the numbers that have a place on the number line: integers, fractions, and irrational numbers such as √2.

The square of a real number is never negative. As a result, the square root of a negative number is not a real number.

The sign of D determines how many real roots there are:

| Value of D | Meaning | Example |
|---|---|---|
| D > 0 | two different real roots | x² - 5x + 6 = 0: D = 25 - 24 = 1, the roots are 2 and 3 |
| D = 0 | one root (called a **repeated root**) | x² - 6x + 9 = 0: D = 36 - 36 = 0, the root is 3 |
| D < 0 | no real roots | x² + x + 1 = 0: D = 1 - 4 = -3 |

Why does D = 0 give only one root? Because √0 = 0, the plus and the minus give the same result.

Indeed, x² - 6x + 9 = (x - 3)², and only x = 3 makes it zero. It is as if the root appears twice with the same value, which is why it is called repeated.

When D < 0, we would have to take the square root of a negative number, and no real number is the result.

### Choosing a method

- If the left side is easy to factor (the constant is 0, it is a difference of squares, or you quickly find the pair of numbers): use factoring.
- If it has the form x² + bx + c with b even but is hard to factor: completing the square is fairly quick.
- Otherwise, or when in doubt: use the quadratic formula. It always works.

If you suspect that there are no roots, calculate D first.

### Quadratic inequalities

A **quadratic inequality** is an inequality that contains a quadratic expression, for example x² - 4 > 0. The method from Chapter 6 cannot be used directly.

For instance, taking the square root of both sides would lose part of the answer. Instead, we use a number line and test points.

The idea is this. The value of x² - 4 can only change sign (from positive to negative, or the other way around) at a point where it is zero. So the roots of the equation x² - 4 = 0 divide the number line into several regions. Within one region, the sign is always the same.

The steps:

1. Move all terms to one side so that the right side is 0.
2. Find the roots of the quadratic equation (replace the inequality sign with =).
3. Mark those roots on a number line. The line is divided into several regions.
4. Take one test number from each region, substitute it, and look at the sign.
5. Choose the regions that work. For ≤ or ≥, the roots are included (closed circles). For < or >, the roots are not included (open circles).

Example: x² - 4 > 0. The roots of x² - 4 = 0 are x = -2 and x = 2. There are three regions:

| Region | Test number | Value of x² - 4 | Is it > 0? |
|---|---|---|---|
| x < -2 | -3 | 9 - 4 = 5 | yes |
| -2 < x < 2 | 0 | 0 - 4 = -4 | no |
| x > 2 | 3 | 9 - 4 = 5 | yes |

The answer is x < -2 or x > 2. In the interval notation of Chapter 6, this is written (-∞, -2) ∪ (2, ∞).

Remember, ∞ is read "infinity" and means without limit. The symbol ∪ is read "union" and means "or".

On the number line, the answer has two pieces: all numbers to the left of -2 and all numbers to the right of 2, with open circles at -2 and 2.

If the problem is x² - 4 ≥ 0, the roots are included. The answer is x ≤ -2 or x ≥ 2, that is, (-∞, -2] ∪ [2, ∞).

![Figure 7.1](images/ch07-quadratic-inequality.png)

*Figure 7.1. The graph of y = x² - 4. Its value is positive to the left of -2 and to the right of 2, and negative in between. Graphs of quadratic functions are covered fully in Chapter 10.*

### Word problems: the area of a rectangle

Remember, the area of a rectangle equals length × width. Example: a garden is 3 m longer than it is wide, and its area is 40 m². Let the width = x meters, so the length = x + 3 meters.

1. Set up the equation: x(x + 3) = 40, that is, x² + 3x = 40.
2. Make the right side zero: x² + 3x - 40 = 0.
3. Factor. Two numbers with product -40 and sum 3 are 8 and -5. So (x + 8)(x - 5) = 0.
4. The roots are x = -8 or x = 5.

A width cannot be negative, so x = -8 is thrown out. The width is 5 m and the length is 8 m.

Check: 5 × 8 = 40. The lesson: a quadratic equation can give a root that makes no sense in the situation. Always check which root to use.

## Worked examples

### Example 1: Factoring, then checking with the quadratic formula

Solve x² - 5x + 6 = 0.

1. The right side is already 0. This is a trinomial with a = 1, b = -5, c = 6.
2. Find two numbers with product 6 and sum -5. Because c is positive and b is negative, both are negative. The pair -2 and -3 works.
3. Factor: (x - 2)(x - 3) = 0.
4. Use the zero product property: x = 2 or x = 3.

Now check with the quadratic formula. D = (-5)² - 4(1)(6) = 25 - 24 = 1. Because D > 0, there are two roots.

```math
x = \frac{-(-5) \pm \sqrt{1}}{2(1)} = \frac{5 \pm 1}{2}, \quad \text{so } x = 3 \ \text{or}\ x = 2
```

The result is the same. Check by substitution: 3² - 5(3) + 6 = 9 - 15 + 6 = 0, and 2² - 5(2) + 6 = 4 - 10 + 6 = 0.

### Example 2: A trinomial with a ≠ 1

Solve 3x² + 5x - 2 = 0.

1. Calculate a × c = 3 × (-2) = -6.
2. Two numbers with product -6 and sum 5 are 6 and -1.
3. Split the middle term: 3x² + 6x - x - 2 = 0.
4. Group: 3x(x + 2) - 1(x + 2) = 0, which gives (3x - 1)(x + 2) = 0.
5. From 3x - 1 = 0 we get x = 1/3. From x + 2 = 0 we get x = -2.

Check x = -2: 3(4) + 5(-2) - 2 = 12 - 10 - 2 = 0. Check x = 1/3:

```math
3\left(\frac{1}{3}\right)^2 + 5\left(\frac{1}{3}\right) - 2 = \frac{3}{9} + \frac{5}{3} - 2 = \frac{1}{3} + \frac{5}{3} - 2 = 0
```

### Example 3: A quadratic inequality

Solve x² - 5x + 6 < 0.

1. The right side is already 0. The roots of x² - 5x + 6 = 0 are 2 and 3 (from Example 1).
2. The number line is divided into three regions: x < 2, 2 < x < 3, and x > 3.
3. Test one number in each region:

| Region | Test number | Value of x² - 5x + 6 | Is it < 0? |
|---|---|---|---|
| x < 2 | 0 | 6 | no |
| 2 < x < 3 | 2.5 | 6.25 - 12.5 + 6 = -0.25 | yes |
| x > 3 | 4 | 16 - 20 + 6 = 2 | no |

4. The sign is "<", so the roots 2 and 3 are not included.

Answer: 2 < x < 3, or (2, 3) in interval notation. On the number line, the answer is the segment between 2 and 3, with open circles at both ends.

A quick check: x = 3 gives the value 0, and 0 is not less than 0, so x = 3 is indeed not included.

### Example 4: A word problem about a garden

Mr. Budi has a rectangular garden. It is 4 m longer than it is wide, and its area is 60 m². What are its length and width?

1. Let the width = x meters, so the length = x + 4 meters.
2. From the area: x(x + 4) = 60, so x² + 4x - 60 = 0.
3. Two numbers with product -60 and sum 4 are 10 and -6. Factor: (x + 10)(x - 6) = 0.
4. The roots are x = -10 or x = 6. A width cannot be negative, so x = 6.

The width is 6 m and the length is 10 m. Check: 6 × 10 = 60 m², and 10 is indeed 4 more than 6.

## Partially worked examples

### Example A: Factoring

Solve x² + x - 12 = 0.

1. Find two numbers with product -12 and sum 1. Because the product is negative, their signs are opposite. The pair that works: \_\_\_ and \_\_\_.
2. Factor: (x + \_\_\_)(x - \_\_\_) = 0.
3. The roots: x = \_\_\_ or x = \_\_\_.
4. Check one of the roots by substitution: \_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

The pair is 4 and -3. (x + 4)(x - 3) = 0. The roots are x = -4 or x = 3. Check x = 3: 9 + 3 - 12 = 0 (or x = -4: 16 - 4 - 12 = 0).

</details>

### Example B: The quadratic formula

Solve x² - 2x - 2 = 0, and write the roots in simplest radical form.

1. a = 1, b = \_\_\_, c = \_\_\_.
2. D = b² - 4ac = \_\_\_ - 4(1)(-2) = \_\_\_.
3. Simplify the radical: √12 = \_\_\_.
4. x = (2 ± \_\_\_)/2 = \_\_\_ ± \_\_\_.

<details>
<summary>Answer: the blanks in Example B</summary>

b = -2 and c = -2. D = (-2)² - 4(1)(-2) = 4 + 8 = 12. √12 = 2√3. x = (2 ± 2√3)/2 = 1 ± √3.

</details>

## Common mistakes

**Using the zero product property when the right side is not zero.**

❌ **Wrong:** (x - 1)(x - 2) = 6, so x - 1 = 6 or x - 2 = 6. The property only holds for a product that equals 0, while a product of 6 can come from many pairs.

✅ **Correct:** first expand to x² - 3x + 2 = 6, then x² - 3x - 4 = 0, (x - 4)(x + 1) = 0, so x = 4 or x = -1.

**Dividing both sides by x.**

❌ **Wrong:** x² = 5x, divide by x, so x = 5. If x = 0, we are dividing by zero, and the root x = 0 is lost.

✅ **Correct:** x² - 5x = 0, x(x - 5) = 0, so x = 0 or x = 5.

**Thinking that (x + 3)² = x² + 9.**

This forgets the two multiplications in the middle.

✅ **Correct:** (x + 3)² = (x + 3)(x + 3) = x² + 6x + 9. Check with x = 1: (1 + 3)² = 16, while 1² + 9 = 10.

**Taking only the positive root.**

❌ **Wrong:** x² = 16, so x = 4 only. But (-4)² is also 16.

✅ **Correct:** x = 4 or x = -4.

**Sign errors in the quadratic formula.**

For x² - 5x + 6 = 0, the value of b is -5.

❌ **Wrong:** -b = -5, or b² = -25.

✅ **Correct:** -b = 5 and b² = (-5)² = 25 (Chapter 4: the square of a negative number is positive). Also, the whole numerator is divided by 2a, not just the square root part.

**Solving a quadratic inequality as if it were linear.**

❌ **Wrong:** x² < 9, so x < 3. But x = -5 satisfies x < 3, and (-5)² = 25 is not less than 9.

✅ **Correct:** the roots of x² - 9 = 0 are -3 and 3, and the test points give -3 < x < 3.

## Recall check

Close this chapter. Write your answers to the following questions on paper without looking, and only then check them above.

- Write the general form of a quadratic equation. Why may a not be 0?
- What does the zero product property say, and what must you make sure of before you use it?
- Factor the general form a² - b².
- Write the quadratic formula and the formula for the discriminant.
- What do D > 0, D = 0, and D < 0 mean?
- Name the five steps for solving a quadratic inequality with test points.

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Expand (x + 4)(x + 5).

<details>
<summary>Answer 1</summary>

x² + 9x + 20. The four multiplications give x² + 5x + 4x + 20, then 5x + 4x = 9x.

</details>

**2.** Factor x² - 49.

<details>
<summary>Answer 2</summary>

(x + 7)(x - 7). This is a difference of two squares: x² - 7².

</details>

**3.** Factor x² + 8x + 15.

<details>
<summary>Answer 3</summary>

(x + 3)(x + 5). Two numbers with product 15 and sum 8 are 3 and 5.

</details>

**4.** Solve (x - 6)(x + 2) = 0.

<details>
<summary>Answer 4</summary>

x = 6 or x = -2. Zero product property: x - 6 = 0 or x + 2 = 0.

</details>

### Medium

**5.** Solve x² - x - 20 = 0 by factoring.

<details>
<summary>Answer 5</summary>

x = 5 or x = -4. The numbers with product -20 and sum -1 are -5 and 4, so (x - 5)(x + 4) = 0.

</details>

**6.** Factor 2x² + 7x + 3.

<details>
<summary>Answer 6</summary>

(2x + 1)(x + 3). a × c = 6, and the numbers 6 and 1 add up to 7. So 2x² + 6x + x + 3 = 2x(x + 3) + 1(x + 3).

</details>

**7.** Solve x² + 4x - 5 = 0 by completing the square.

<details>
<summary>Answer 7</summary>

x = 1 or x = -5. Rewrite as x² + 4x = 5, then add (4/2)² = 4: (x + 2)² = 9. So x + 2 = ±3.

</details>

**8.** Calculate the discriminant, then determine the number of real roots of each equation:

(a) x² - 4x + 4 = 0,  
(b) x² + 2x + 5 = 0,  
(c) 2x² - 3x - 1 = 0.

<details>
<summary>Answer 8</summary>

(a) D = 16 - 16 = 0, one repeated root (x = 2).  
(b) D = 4 - 20 = -16, no real roots.  
(c) D = 9 + 8 = 17, two different real roots.

</details>

### Challenging

**9.** Solve 2x² - 4x - 3 = 0 with the quadratic formula. Write the roots in simplest radical form, then round them to two decimal places.

<details>
<summary>Answer 9</summary>

x = (2 + √10)/2 ≈ 2.58 or x = (2 - √10)/2 ≈ -0.58. D = 16 + 24 = 40 and √40 = 2√10, so x = (4 ± 2√10)/4 = (2 ± √10)/2.

With √10 ≈ 3.1623: (2 + 3.1623)/2 ≈ 2.58 and (2 - 3.1623)/2 ≈ -0.58.

</details>

**10.** Solve x² - 2x - 8 ≤ 0. Write the answer in interval notation.

<details>
<summary>Answer 10</summary>

-2 ≤ x ≤ 4, that is, [-2, 4]. Factor: (x - 4)(x + 2), so the roots are -2 and 4.

Testing x = 0 gives -8 ≤ 0 (works); testing x = -3 and x = 5 gives 7 (does not work). The ≤ sign means both endpoints are included.

</details>

**11.** Solve x² + 3x > 10.

<details>
<summary>Answer 11</summary>

x < -5 or x > 2, that is, (-∞, -5) ∪ (2, ∞).

First move everything to one side: x² + 3x - 10 > 0, then (x + 5)(x - 2) > 0. Testing x = 0 gives -10 (does not work); testing x = -6 and x = 3 gives 8 (works).

</details>

**12.** A room in a boarding house is rectangular. It is 2 m longer than it is wide, and its area is 24 m². Find the length and width of the room.

<details>
<summary>Answer 12</summary>

The width is 4 m and the length is 6 m. x(x + 2) = 24, so x² + 2x - 24 = 0 and (x + 6)(x - 4) = 0.

The root x = -6 is thrown out because a width is not negative. Check: 4 × 6 = 24.

</details>

### Mixed review

**13.** (Chapter 6) Solve |x - 3| < 4, then write the answer in interval notation.

<details>
<summary>Answer 13</summary>

-1 < x < 7, that is, (-1, 7). |x - 3| < 4 means -4 < x - 3 < 4. Add 3 to all the parts.

</details>

**14.** (Chapter 4) Simplify √50 - √8.

<details>
<summary>Answer 14</summary>

3√2. √50 = √(25 × 2) = 5√2 and √8 = √(4 × 2) = 2√2. So 5√2 - 2√2 = 3√2.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Elementary Algebra 2e, 7.6 Quadratic Equations](https://openstax.org/books/elementary-algebra-2e/pages/7-6-quadratic-equations)
- [Intermediate Algebra 2e, 9.3 Solve Quadratic Equations Using the Quadratic Formula](https://openstax.org/books/intermediate-algebra-2e/pages/9-3-solve-quadratic-equations-using-the-quadratic-formula)
- [Intermediate Algebra 2e, 9.8 Solve Quadratic Inequalities](https://openstax.org/books/intermediate-algebra-2e/pages/9-8-solve-quadratic-inequalities)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 6](06-linear-inequalities-and-absolute-value.md) · [All chapters](README.md) · [Chapter 8 →](08-systems-of-linear-equations.md)
