# Chapter 4. Exponents, roots, and scientific notation

[← Chapter 3](03-percentages-and-ratios.md) · [All chapters](README.md) · [Chapter 5 →](05-basic-algebra-and-linear-equations.md)

> [!NOTE]
> After this chapter, you can calculate and simplify expressions with exponents, including zero, negative, and fractional exponents. You can also simplify radicals and rationalize simple denominators. Finally, you can write very large or very small numbers in scientific notation.
>
> **Prerequisites:** Chapter 1 (order of operations, prime factorization) and Chapter 2 (fractions and decimals). Chapter 3 is used in one review problem.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Exponents as repeated multiplication](#exponents-as-repeated-multiplication)
  - [Rules of exponents](#rules-of-exponents)
  - [Zero and negative exponents](#zero-and-negative-exponents)
  - [Negative bases and parentheses](#negative-bases-and-parentheses)
  - [The complete order of operations](#the-complete-order-of-operations)
  - [Square roots and cube roots](#square-roots-and-cube-roots)
  - [Simplifying radicals](#simplifying-radicals)
  - [Adding and multiplying radicals](#adding-and-multiplying-radicals)
  - [Rationalizing the denominator](#rationalizing-the-denominator)
  - [Fractional exponents](#fractional-exponents)
  - [Scientific notation](#scientific-notation)
- [Worked examples](#worked-examples)
  - [Example 1: Using the rules of exponents](#example-1-using-the-rules-of-exponents)
  - [Example 2: Negative signs, negative exponents, and the order of operations](#example-2-negative-signs-negative-exponents-and-the-order-of-operations)
  - [Example 3: Simplifying and adding radicals](#example-3-simplifying-and-adding-radicals)
  - [Example 4: Scientific notation](#example-4-scientific-notation)
- [Partially worked examples](#partially-worked-examples)
  - [Example A: Fractional exponents](#example-a-fractional-exponents)
  - [Example B: Rationalizing the denominator](#example-b-rationalizing-the-denominator)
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

Exponents show up whenever something is multiplied repeatedly. The area of a floor in m², the volume of a tub in m³, and the size of computer memory (2¹⁰ = 1,024 bytes, often called 1 KB) all use exponents.

Roots go the other way: if the area of a square is 49 m², its side length is √49 = 7 m.

In machine learning, exponents and roots are used constantly, although the computer usually does the calculating. The **error** (the difference between the model's guess and the true answer) is often squared so that negative and positive differences do not cancel each other out.

The length of a vector in Chapter 14 uses a square root. A **learning rate** (the step size while a model learns) such as 0.001 is usually written `1e-3` in Python code. This chapter also prepares you directly for Chapter 11 on exponentials and logarithms.

## Core concepts

### Exponents as repeated multiplication

Look at the product 2 × 2 × 2 × 2 × 2. It is long to write, so we shorten it to 2⁵. The result is 32.

In 2⁵, the number 2 is called the **base** (the number that is multiplied repeatedly). The number 5 is called the **exponent** or **power** (how many copies of the base are multiplied). We read 2⁵ as "2 to the power of 5".

- The exponent 2 is called a **square**: 7² = 7 × 7 = 49, read "7 squared".
- The exponent 3 is called a **cube**, or the third power: 4³ = 4 × 4 × 4 = 64.
- The exponent 1 gives the number itself: 9¹ = 9.
- Powers of 10 are easy: 10³ = 1,000 and 10⁶ = 1,000,000. Write a 1 followed by as many zeros as the exponent says.

In Python, you write an exponent with two asterisks: `2 ** 5` gives 32.

One note on writing. To state rules that hold for all numbers, we use letters to stand for numbers. In this chapter, the letters a and b stand for any base, while m and n stand for exponents. Letters like these are covered more fully in Chapter 5.

### Rules of exponents

You do not need to memorize the rules of exponents blindly. You can derive each one by writing out the repeated multiplication.

**Multiplying with the same base.** Look at 2³ × 2² = (2 × 2 × 2) × (2 × 2). Five 2s are multiplied, so the result is 2⁵. The exponents are added: 3 + 2 = 5.

**Dividing with the same base.** Look at 3⁵ ÷ 3². Write it as a fraction: five 3s on top and two 3s on the bottom.

Two pairs cancel, which leaves three 3s on top. So 3⁵ ÷ 3² = 3³ = 27, and the exponents are subtracted: 5 - 2 = 3.

**A power of a power.** Look at (5²)³ = 5² × 5² × 5². By the first rule, the exponent is 2 + 2 + 2 = 6. So (5²)³ = 5⁶, and the exponents are multiplied: 2 × 3 = 6.

**A power of a product.** Look at (2 × 5)³ = (2 × 5) × (2 × 5) × (2 × 5). Rearrange it with the commutative property (Chapter 1) to get 2³ × 5³ = 8 × 125 = 1,000. The result is the same as 10³.

**A power of a quotient.** Look at (2/3)² = 2/3 × 2/3 = 4/9. The numerator and the denominator are both raised to the power.

Summary of the rules (a and b are not zero):

```math
\begin{aligned}
a^m \times a^n &= a^{m+n} \\
a^m \div a^n &= a^{m-n} \\
(a^m)^n &= a^{m \times n} \\
(a \times b)^n &= a^n \times b^n \\
\left(\frac{a}{b}\right)^n &= \frac{a^n}{b^n}
\end{aligned}
```

There are two important warnings. First, the multiplication and division rules work only for the same base, so 2³ × 3² cannot be combined into a single power.

Second, the rule for a power of a product does not hold for addition. For example, (2 + 3)² = 5² = 25, but 2² + 3² = 13.

### Zero and negative exponents

What do 2⁰ or 2⁻¹ mean? Multiplying 2 zero times does not make direct sense. So let us look at the pattern.

| Form | Value |
|---|---|
| 2³ | 8 |
| 2² | 4 |
| 2¹ | 2 |
| 2⁰ | 1 |
| 2⁻¹ | 1/2 |
| 2⁻² | 1/4 |
| 2⁻³ | 1/8 |

Each time the exponent goes down by one, the value is divided by 2. If this pattern continues, 2⁰ = 1, then 2⁻¹ = 1/2, and so on.

The division rule agrees: 5² ÷ 5² is clearly equal to 1, and by that rule the result is 5²⁻² = 5⁰. So 5⁰ must equal 1.

```math
a^0 = 1 \qquad a^{-n} = \frac{1}{a^n} \qquad (a \neq 0)
```

A negative exponent does not make the result negative. 2⁻³ = 1/2³ = 1/8, not -8. A negative exponent means "take the reciprocal". For fractions, (2/3)⁻² = (3/2)² = 9/4.

We leave out the form 0⁰ on purpose, and this module does not use it.

### Negative bases and parentheses

Parentheses make all the difference. (-3)² means (-3) × (-3) = 9, because the base is -3. But -3² means -(3²) = -(3 × 3) = -9, because the exponent belongs only to the 3.

For negative bases inside parentheses, the sign follows a pattern. An even exponent gives a positive result: (-2)⁴ = 16. An odd exponent gives a negative result: (-2)³ = -8. This follows the sign rules from Chapter 1: every pair of negative numbers multiplied together gives a positive number.

Python follows the same rules. `-3 ** 2` gives -9, while `(-3) ** 2` gives 9.

### The complete order of operations

In Chapter 1, the order of operations did not include exponents yet. Here is the complete order:

1. Do whatever is inside parentheses.
2. Calculate exponents. Roots, which we cover in a moment, are also calculated in this step.
3. Multiply and divide, from left to right.
4. Add and subtract, from left to right.

Example: 2 + 3 × 4². Exponent first: 4² = 16. Then multiply: 3 × 16 = 48. Finally add: 2 + 48 = 50. Compare this with (2 + 3)² = 5² = 25, where the parentheses are done first.

### Square roots and cube roots

A **square root** is the reverse of a square. The form √9 asks: "which non-negative number gives 9 when you square it?" The answer is 3, because 3² = 9. The symbol √ is called the **radical sign**.

It is true that (-3)² also equals 9. But by agreement, the symbol √ always gives a result that is not negative. So √9 = 3, not -3.

![Figure 4.1](images/ch04-squares-and-roots.png)

*Figure 4.1. Squaring a length gives the area of a square, and the square root gives the length of its side: 3² = 9 and √9 = 3.*

Numbers such as 1, 4, 9, 16, 25, 36, 49, 64, 81, and 100 are called **perfect squares**, because their square roots are integers.

The square root of any whole number that is not a perfect square, for example √2 ≈ 1.414, is an irrational number (the symbol ≈ means "approximately equal to"). Its decimal never stops and never repeats.

No number on the number line has a negative square. That is why the square root of a negative number, such as √(-4), has no value in this module.

A **cube root**, written ∛, is the reverse of a cube. ∛8 = 2 because 2³ = 8, and ∛125 = 5 because 5³ = 125. Unlike the square root, the cube root of a negative number does have a value: ∛(-27) = -3, because (-3)³ = -27.

In general, the **nth root** of a number is the number that gives the original number when raised to the power n.

If n is even, we take the result that is not negative, as with √. For example, the fourth root of 16 is 2, because 2⁴ = 16. We write this as ⁴√16 = 2.

### Simplifying radicals

You can split the root of a product. For example, √(4 × 9) = √36 = 6, and √4 × √9 = 2 × 3 = 6.

The results are the same. We use this property to simplify radicals. In the formula below, the symbol ≥ means "greater than or equal to".

```math
\sqrt{a \times b} = \sqrt{a} \times \sqrt{b} \qquad \sqrt{\frac{a}{b}} = \frac{\sqrt{a}}{\sqrt{b}} \qquad (a \geq 0,\ b > 0)
```

The steps for simplifying √12:

1. Find the factors of 12 that are perfect squares, and choose the largest. Here it is 4, because 12 = 4 × 3.
2. Split the root: √12 = √4 × √3.
3. Take the root of the perfect square: √4 = 2. The result is 2√3.

The form 2√3 is read "2 root 3" and means 2 × √3. Another example: √72 = √(36 × 2) = 6√2.

If you choose a smaller factor, for example √72 = √(4 × 18) = 2√18, the radical can still be simplified further. Prime factorization from Chapter 1 helps you find the largest square factor.

This property does not hold for addition. √(9 + 16) = √25 = 5, but √9 + √16 = 3 + 4 = 7.

### Adding and multiplying radicals

**Like radicals** are radicals with the same number under the root, for example 2√3 and 5√3. You add like radicals the way you count objects. Just as 2 apples + 5 apples = 7 apples, we have 2√3 + 5√3 = 7√3.

Radicals that are not alike cannot be combined. √2 + √3 stays √2 + √3, and its value is not √5. Sometimes radicals look unlike but become like radicals after you simplify them: √12 + √27 = 2√3 + 3√3 = 5√3.

Multiplication is more flexible. Multiply the numbers outside the roots together, and multiply the numbers inside the roots together.

- √2 × √8 = √16 = 4.
- 2√3 × 4√5 = (2 × 4)√(3 × 5) = 8√15.
- √3 × √3 = √9 = 3. A square root multiplied by itself gives the number inside it.

### Rationalizing the denominator

A fraction such as 6/√3 has a radical in its denominator. The custom in mathematics is to remove radicals from the denominator. This step is called **rationalizing the denominator**.

The method: multiply the numerator and the denominator by the same radical. This is allowed because √3/√3 = 1, and multiplying by 1 does not change the value, just like equivalent fractions in Chapter 2.

```math
\frac{6}{\sqrt{3}} = \frac{6}{\sqrt{3}} \times \frac{\sqrt{3}}{\sqrt{3}} = \frac{6\sqrt{3}}{3} = 2\sqrt{3}
```

Another example: 1/√2 = √2/2, about 0.707. This chapter covers only denominators with a single radical term, such as √3 or 2√5.

### Fractional exponents

What does 9 to the power of 1/2 mean? Use the rule for a power of a power.

If you square 9 to the power of 1/2, the exponent becomes 1/2 × 2 = 1, so the result is 9. The non-negative number whose square is 9 is 3, so 9 to the power of 1/2 equals √9 = 3.

In general, the exponent 1/n means the nth root. The exponent m/n means take the nth root, then raise the result to the power m. In this chapter, the base of a fractional exponent is always a positive number.

```math
a^{\frac{1}{n}} = \sqrt[n]{a} \qquad a^{\frac{m}{n}} = \left(\sqrt[n]{a}\right)^m
```

An example with base 8:

```math
\begin{aligned}
8^{\frac{1}{3}} &= \sqrt[3]{8} = 2 \\
8^{\frac{2}{3}} &= \left(\sqrt[3]{8}\right)^2 = 2^2 = 4 \\
8^{-\frac{2}{3}} &= \frac{1}{8^{\frac{2}{3}}} = \frac{1}{4}
\end{aligned}
```

> [!TIP]
> A tip: take the root first, then raise to the power, so the numbers stay small. Computing 8² = 64 and then ∛64 = 4 is also correct, but the numbers are larger. In Python, `8 ** (1/3)` gives `2.0`, which is how Python writes the decimal number 2.

### Scientific notation

Very large or very small numbers are hard to read. The distance from the Earth to the Sun is about 150,000,000 km. The size of one bacterium is about 0.000002 m. Just counting the zeros is tiring.

**Scientific notation** writes a number as a front number from 1 up to (but not including) 10, times a power of 10.

The form is a × 10ⁿ, where 1 ≤ a < 10 (the symbol ≤ means "less than or equal to") and n is an integer. So 150,000,000 = 1.5 × 10⁸ and 0.000002 = 2 × 10⁻⁶.

The steps for converting to scientific notation:

1. Move the decimal point until exactly one nonzero digit is left in front of it. In an integer, the decimal point is hidden at the far right.
2. Count how many places the decimal point moved. That is the size of the exponent.
3. If the point moved to the left (the original number is large), the exponent is positive. If the point moved to the right (the original number is less than 1), the exponent is negative.

Example: 3,400,000 = 3.4 × 10⁶, because the point moved 6 places to the left. And 0.001 = 1 × 10⁻³, because the point moved 3 places to the right. Remember that 10⁻³ = 1/10³ = 1/1,000 = 0.001, so the values are indeed the same.

Multiplying and dividing in scientific notation use the rules of exponents. Multiply the front numbers, then add the exponents of 10.

Example: (3 × 10⁴) × (2 × 10⁵) = 6 × 10⁹. To divide, divide the front numbers and subtract the exponents: (8 × 10⁶) ÷ (2 × 10²) = 4 × 10⁴.

If the front number becomes 10 or more, tidy it up again. Example: (4 × 10³) × (5 × 10⁻⁷) = 20 × 10⁻⁴. Because 20 = 2 × 10¹, the result becomes 2 × 10⁻³.

In Python and many other programming languages, the part "× 10 to the power of" is written with the letter e. So 1 × 10⁻³ is written `1e-3`, and 3.4 × 10⁶ is written `3.4e6`.

## Worked examples

### Example 1: Using the rules of exponents

Simplify 2³ × 2⁴ ÷ 2⁵, then calculate its value.

1. Multiplying with the same base, add the exponents: 2³ × 2⁴ = 2⁷.
2. Dividing with the same base, subtract the exponents: 2⁷ ÷ 2⁵ = 2².
3. Calculate: 2² = 4.

Check the long way: 2³ × 2⁴ = 8 × 16 = 128, then 128 ÷ 32 = 4. It matches.

### Example 2: Negative signs, negative exponents, and the order of operations

Compute -3² + (-2)³ × 2⁻¹.

1. Exponents first. -3² = -(3²) = -9, because the exponent belongs only to the 3.
2. (-2)³ = (-2) × (-2) × (-2) = -8. An odd exponent gives a negative result.
3. 2⁻¹ = 1/2, because a negative exponent means the reciprocal.
4. Multiply before adding: -8 × 1/2 = -4.
5. Add: -9 + (-4) = -13.

The result is -13. Check in Python: `-3**2 + (-2)**3 * 2**-1` gives `-13.0`.

### Example 3: Simplifying and adding radicals

Simplify √12 + √48 - √27.

1. √12 = √(4 × 3) = 2√3.
2. √48 = √(16 × 3) = 4√3.
3. √27 = √(9 × 3) = 3√3.
4. All three are like radicals: 2√3 + 4√3 - 3√3 = (2 + 4 - 3)√3 = 3√3.

Check with decimals rounded to three decimal places: √12 ≈ 3.464, √48 ≈ 6.928, and √27 ≈ 5.196. Then 3.464 + 6.928 - 5.196 = 5.196. On the other side, 3√3 ≈ 3 × 1.732 = 5.196. It matches.

### Example 4: Scientific notation

Write 0.001 in scientific notation. Then compute (6 × 10⁻⁴) × (5 × 10⁷) in scientific notation and in ordinary form.

1. In 0.001, the decimal point moves 3 places to the right to give 1. The original number is less than 1, so the exponent is negative: 0.001 = 1 × 10⁻³.
2. Multiply the front numbers: 6 × 5 = 30.
3. Add the exponents of 10: -4 + 7 = 3. The result so far is 30 × 10³.
4. Tidy up: 30 = 3 × 10¹, so 30 × 10³ = 3 × 10⁴.

In ordinary form, 3 × 10⁴ = 30,000. Check: 6 × 10⁻⁴ = 0.0006 and 5 × 10⁷ = 50,000,000. Their product is 0.0006 × 50,000,000 = 30,000. It matches.

## Partially worked examples

### Example A: Fractional exponents

Compute these two expressions.

```math
16^{\frac{3}{4}} \qquad \text{and} \qquad 16^{-\frac{3}{4}}
```

1. Take the fourth root first: ⁴√16 = \_\_\_, because \_\_\_⁴ = 16.
2. Raise the result to the power 3: \_\_\_³ = \_\_\_. So 16 to the power of 3/4 equals \_\_\_.
3. A negative exponent means the reciprocal, so 16 to the power of -3/4 equals 1/\_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

Step 1: 2, then 2. Step 2: 2, then 8, then 8. Step 3: 8, so the result is 1/8. The fourth root of 16 is 2, and 2³ = 8.

</details>

### Example B: Rationalizing the denominator

Rationalize the denominator of 10/√5, then simplify.

1. Multiply the numerator and the denominator by \_\_\_.
2. The numerator becomes 10√5. The denominator becomes √5 × √5 = \_\_\_.
3. Simplify: 10√5/\_\_\_ = \_\_\_.

Check with decimals: √5 ≈ 2.236, so 10/√5 ≈ 4.472. Your answer must also be about 4.472.

<details>
<summary>Answer: the blanks in Example B</summary>

Step 1: √5, that is, multiply by √5/√5. Step 2: 5. Step 3: 5, then 2√5. The result 2√5 ≈ 2 × 2.236 = 4.472 matches the check.

</details>

## Common mistakes

**Multiplying the base by the exponent.**

❌ **Wrong:** 2³ = 6. An exponent means repeated multiplication, not the base times the exponent.

✅ **Correct:** 2³ = 2 × 2 × 2 = 8.

**Ignoring the parentheses around a negative base.**

❌ **Wrong:** -3² = 9. Without parentheses, the exponent belongs only to the 3.

✅ **Correct:** -3² = -9, while (-3)² = 9.

**Multiplying the exponents or the bases when you multiply powers.**

❌ **Wrong:** 2³ × 2⁴ = 2¹², or 2³ × 2⁴ = 4⁷. The base stays the same, and the exponents are added.

✅ **Correct:** 2³ × 2⁴ = 2⁷ = 128.

**Thinking that a negative exponent gives a negative number.**

❌ **Wrong:** 2⁻³ = -8. A negative exponent means the reciprocal.

✅ **Correct:** 2⁻³ = 1/8.

**Spreading an exponent or a root over addition.**

❌ **Wrong:** (2 + 3)² = 2² + 3² = 13. Also wrong: √(9 + 16) = 3 + 4 = 7. This rule works only for multiplication and division.

✅ **Correct:** (2 + 3)² = 25 and √(9 + 16) = √25 = 5.

**Adding radicals that are not alike.**

❌ **Wrong:** √2 + √3 = √5. Check with decimals: 1.414 + 1.732 = 3.146, but √5 ≈ 2.236.

✅ **Correct:** √2 + √3 cannot be simplified any further.

## Recall check

Write your answers without looking at the sections above. When you are done, go back and check them against Core concepts.

- In 5³, which number is the base and which is the exponent? What is its value?
- Write down the five rules of exponents, each with one number example.
- What is the value of a⁰, and what does a negative exponent mean?
- What is the difference between (-4)² and -4²?
- What are the steps for simplifying √45?
- What condition must the number a meet in the scientific notation a × 10ⁿ?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Compute 3⁴.

<details>
<summary>Answer 1</summary>

81\. 3 × 3 × 3 × 3 = 9 × 9 = 81.

</details>

**2.** Write 5² × 5³ ÷ 5⁴ as a single power, then calculate it.

<details>
<summary>Answer 2</summary>

5¹ = 5. The exponent is 2 + 3 - 4 = 1.

</details>

**3.** Compute 4⁰ and 4⁻².

<details>
<summary>Answer 3</summary>

1 and 1/16. 4⁰ = 1, and 4⁻² = 1/4² = 1/16.

</details>

**4.** Simplify √50.

<details>
<summary>Answer 4</summary>

5√2. √50 = √(25 × 2) = √25 × √2 = 5√2.

</details>

### Medium

**5.** Compute (-2)⁴ and -2⁴.

<details>
<summary>Answer 5</summary>

16 and -16. (-2)⁴ = 16 because the exponent is even. -2⁴ = -(2⁴) = -16.

</details>

**6.** Compute 10 - 2 × 3² + (8 - 5)³.

<details>
<summary>Answer 6</summary>

19\. Parentheses first: 8 - 5 = 3. Exponents: 3² = 9 and 3³ = 27. Then 10 - 2 × 9 + 27 = 10 - 18 + 27 = 19.

</details>

**7.** Simplify √18 + √32.

<details>
<summary>Answer 7</summary>

7√2. √18 = √(9 × 2) = 3√2 and √32 = √(16 × 2) = 4√2. The sum is 7√2.

</details>

**8.** Write in scientific notation: 45,000,000 and 0.00072.

<details>
<summary>Answer 8</summary>

4.5 × 10⁷ and 7.2 × 10⁻⁴. In 45,000,000, the decimal point moves 7 places to the left. In 0.00072, it moves 4 places to the right.

</details>

### Challenging

**9.** Compute (2³)² × 2⁻⁴ + (2/3)⁻². Write the result as a fraction.

<details>
<summary>Answer 9</summary>

25/4 (or 6 1/4). (2³)² = 2⁶, then 2⁶ × 2⁻⁴ = 2² = 4. (2/3)⁻² = (3/2)² = 9/4. The sum is 16/4 + 9/4 = 25/4.

</details>

**10.** Compute these two expressions.

```math
27^{\frac{2}{3}} \qquad \text{and} \qquad 32^{-\frac{2}{5}}
```

<details>
<summary>Answer 10</summary>

9 and 1/4. ∛27 = 3, then 3² = 9. The fifth root of 32 is 2, then 2² = 4, and the negative exponent gives 1/4.

</details>

**11.** (a) Simplify 2√3 × 3√6.  
(b) Rationalize the denominator of 12/√6, then simplify.

<details>
<summary>Answer 11</summary>

(a) 18√2.

(b) 2√6. (a) (2 × 3)√(3 × 6) = 6√18 = 6 × 3√2 = 18√2. (b) 12/√6 × √6/√6 = 12√6/6 = 2√6.

</details>

**12.** A language model has 7 × 10⁹ parameters (the numbers that the model learns). Each parameter is stored in 2 bytes. How many bytes of memory are needed, in scientific notation? How many gigabytes (GB) is that if 1 GB is taken as 10⁹ bytes?

<details>
<summary>Answer 12</summary>

1.4 × 10¹⁰ bytes, which is 14 GB. 7 × 10⁹ × 2 = 14 × 10⁹ = 1.4 × 10¹⁰. Dividing by 10⁹ gives 14 GB.

</details>

### Mixed review

**13.** (Chapter 3) The price of a bag, Rp120,000 (Rp is the Indonesian rupiah), rises 15%. What is the new price?

<details>
<summary>Answer 13</summary>

Rp138,000. The multiplier is 1.15, so 1.15 × 120,000 = 138,000.

</details>

**14.** (Chapter 2) Compute 3/4 - 2/3 × 1/2. Write the result in simplest form.

<details>
<summary>Answer 14</summary>

5/12. Multiply first: 2/3 × 1/2 = 2/6 = 1/3. Then 3/4 - 1/3 = 9/12 - 4/12 = 5/12.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Prealgebra 2e, 10.5 Integer Exponents and Scientific Notation](https://openstax.org/books/prealgebra-2e/pages/10-5-integer-exponents-and-scientific-notation)
- [Intermediate Algebra 2e, 8.3 Simplify Rational Exponents](https://openstax.org/books/intermediate-algebra-2e/pages/8-3-simplify-rational-exponents)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 3](03-percentages-and-ratios.md) · [All chapters](README.md) · [Chapter 5 →](05-basic-algebra-and-linear-equations.md)
