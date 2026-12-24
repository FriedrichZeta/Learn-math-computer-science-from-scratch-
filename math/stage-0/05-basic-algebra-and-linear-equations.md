# Chapter 5. Basic algebra and linear equations

[← Chapter 4](04-exponents-roots-and-scientific-notation.md) · [All chapters](README.md) · [Chapter 6 →](06-linear-inequalities-and-absolute-value.md)

> [!NOTE]
> After this chapter, you will be able to read and simplify algebraic expressions, and replace letters with numbers to find their value. You will also be able to solve linear equations in one variable, turn word problems into equations, and rearrange a formula.
>
> **Prerequisites:** Chapters 1 to 4, especially the sign rules, the distributive property, GCD and LCM, fractions, and exponents.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Variables and expressions](#variables-and-expressions)
  - [Terms, coefficients, and constants](#terms-coefficients-and-constants)
  - [Like terms and simplifying](#like-terms-and-simplifying)
  - [The distributive property and common factors](#the-distributive-property-and-common-factors)
  - [Substitution: replacing variables with numbers](#substitution-replacing-variables-with-numbers)
  - [An equation as a balance scale](#an-equation-as-a-balance-scale)
  - [Linear equations in one variable](#linear-equations-in-one-variable)
  - [Variables on both sides](#variables-on-both-sides)
  - [Equations with fractions](#equations-with-fractions)
  - [No solution or infinitely many solutions](#no-solution-or-infinitely-many-solutions)
  - [Translating word problems](#translating-word-problems)
  - [Changing the subject of a formula](#changing-the-subject-of-a-formula)
- [Worked examples](#worked-examples)
  - [Example 1: A two-step equation](#example-1-a-two-step-equation)
  - [Example 2: Parentheses and variables on both sides](#example-2-parentheses-and-variables-on-both-sides)
  - [Example 3: An equation with fractions](#example-3-an-equation-with-fractions)
  - [Example 4: A word problem about room rent](#example-4-a-word-problem-about-room-rent)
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

Algebra is a way to write calculations when some number is still unknown. For example, a motorcycle taxi charges Rp5,000 plus Rp2,500 per kilometer (Rp is the Indonesian rupiah). If you pay Rp20,000, how many kilometers was the trip? Algebra gives you a tidy way to answer without guessing.

In programming, you will use variables all the time, for example `fare = 5000 + 2500 * km`. In machine learning, the simplest model is called linear regression and has the form y = wx + b, where wx means w × x.

In other words, the prediction y is computed from the input x using two numbers, w and b. This chapter does not cover that model yet, but every later chapter uses the language of algebra introduced here.

## Core concepts

### Variables and expressions

Suppose one vegetable fritter costs Rp2,000. Then 3 fritters cost 2,000 × 3, and 10 fritters cost 2,000 × 10. When the number of fritters has not been decided, we use a letter: n fritters cost 2,000 × n.

The letter n here is called a **variable** (a symbol, usually a letter, for a number whose value can change or is not yet known). Something like 2,000 × n or 3x + 5 is called an **algebraic expression** (a combination of numbers, variables, and operations, with no equals sign).

There are a few writing habits you need to know:

- The multiplication sign between a number and a letter is usually left out. So 3x means 3 × x, and ab means a × b.
- The number goes in front of the letter: 3x, not x3.
- 1x is simply written x, and -1x is simply written -x.
- In Python, the multiplication sign is required: `3*x`, not `3x`.

### Terms, coefficients, and constants

The expression 4x² - 3x + 7 is made of parts separated by + or - signs. Each part is called a **term**. This expression has three terms: 4x², -3x, and 7. The sign in front of a term belongs to that term.

- A **coefficient** is the number multiplied by the variable. Above, the coefficient of x² is 4, and the coefficient of x is -3.
- A **constant** is a term with no variable, so its value stays fixed. Above, the constant is 7.
- In the term x, the coefficient is 1. In the term -x, the coefficient is -1.

### Like terms and simplifying

**Like terms** are terms whose variables and exponents are exactly the same. So 3x and -5x are like terms, and so are 2a² and 7a². But 3x and 3x² are not like terms, because their exponents differ. The terms 2x and 2y are not like terms either.

You can combine like terms by adding their coefficients. Think of x as "apples": 3 apples plus 5 apples equals 8 apples, so 3x + 5x = 8x. Unlike terms cannot be combined. In the same way, 3 apples plus 2 oranges is still "3 apples and 2 oranges".

To **simplify** an expression means to combine all like terms, so that as few terms as possible are left. For example:

```math
\begin{aligned}
5x + 3 - 2x + 4 &= (5x - 2x) + (3 + 4) \\
&= 3x + 7
\end{aligned}
```

This regrouping is allowed because of the commutative and associative properties from Chapter 1. Remember too that subtracting means adding the opposite. That is why -2x moves together with its minus sign.

### The distributive property and common factors

The distributive property from Chapter 1 also works for letters: a(b + c) = ab + ac. The number outside the parentheses multiplies **every** term inside them.

- 3(x + 4) = 3x + 12
- -2(x - 5) = -2x + 10, because -2 × (-5) = 10.
- -(x - 4) = -x + 4, because a minus sign in front of parentheses is the same as -1 × (x - 4).

Going the other way is called **taking out a common factor**, or **factoring**. Find a number that divides every term, usually the GCD of the coefficients (Chapter 1), and put it outside the parentheses.

Example: the GCD of 6 and 9 is 3, so 6x + 9 = 3(2x + 3). Check by multiplying back: 3 × 2x + 3 × 3 = 6x + 9.

A common factor can also contain a variable. Example: 4x² + 10x = 2x(2x + 5), because 2x divides both terms. Recall from Chapter 4 that 2x × 2x = 4x². You will use this skill again in Chapter 7 and Chapter 9.

### Substitution: replacing variables with numbers

**Substitution** means replacing a variable with a particular number and then calculating the result. Always use parentheses when you substitute, especially for negative numbers. As an example, let us find the value of x² + 2x for x = -3.

```math
\begin{aligned}
x^2 + 2x &= (-3)^2 + 2 \times (-3) \\
&= 9 + (-6) \\
&= 3
\end{aligned}
```

Without parentheses, you might be tempted to write -3² = -9, when in fact (-3)² = 9 (Chapter 4). The order of operations stays the same: parentheses, exponents, multiplication and division, then addition and subtraction.

### An equation as a balance scale

An **equation** is a mathematical sentence that contains an equals sign, for example 3x + 2 = 17. The part to the left of the = sign is called the **left side**, and the part to its right is the **right side**.

To **solve** an equation means to find the value of the variable that makes both sides equal. That value is called the **solution**.

Picture a balanced scale. On the left pan there are 3 bags with x marbles in each, plus 2 loose marbles. On the right pan there are 17 loose marbles. The scale stays balanced as long as you do the **same** thing to both pans.

![Figure 5.1](images/ch05-balance-scale.png)

*Figure 5.1. The equation 3x + 2 = 17 as a balanced scale.*

1. Take 2 marbles from both pans: 3x + 2 - 2 = 17 - 2, so 3x = 15.
2. Split the contents of both pans into three equal parts: 3x ÷ 3 = 15 ÷ 3, so x = 5.

Check: 3 × 5 + 2 = 15 + 2 = 17. Correct, both sides are equal.

The basic rule: you may add, subtract, multiply, or divide both sides by the same number. The only thing you may not do is multiply or divide by zero.

Division by zero has no result, and multiplying by zero turns both sides into 0, so the information in the equation is lost. If you follow this rule, the new equation has the same solution as the old one.

Many people describe this method as "move it to the other side and change the sign". For example, +2 on the left "moves" to the right and becomes -2. That is only shorthand for subtracting 2 from both sides. When in doubt, go back to the picture of the scale.

### Linear equations in one variable

A **linear equation in one variable** is an equation with a single variable whose highest exponent is one. Examples are 2x + 3 = 11 and 5 - x = 3x + 1. An equation like x² = 9 is not linear, and we will cover it in Chapter 7.

General steps for solving one:

1. Remove parentheses with the distributive property.
2. If there are fractions, multiply both sides by the LCM of all the denominators.
3. Simplify each side by combining like terms.
4. Collect the variable terms on one side and the constants on the other.
5. Divide both sides by the coefficient of the variable.
6. Check by **substituting back**, that is, putting your answer into the original equation.

Not every equation needs all the steps. Skip the ones you do not need.

### Variables on both sides

Example: 5x - 4 = 2x + 11. Choose one side to collect the variable terms. People usually pick the side with the larger coefficient, so that the coefficient stays positive.

```math
\begin{aligned}
5x - 4 &= 2x + 11 \\
3x - 4 &= 11 \\
3x &= 15 \\
x &= 5
\end{aligned}
```

The second line comes from subtracting 2x from both sides. Third line: add 4 to both sides. Fourth line: divide both sides by 3.

Check: the left side is 5 × 5 - 4 = 21, the right side is 2 × 5 + 11 = 21. They are equal.

### Equations with fractions

Fractions make mistakes more likely. The way out: multiply **every term on both sides** by the LCM of all the denominators, and the fractions disappear.

Example: x/4 + 1 = 3. Multiply every term by 4 to get x + 4 = 12. So x = 8.

Notice that the term 1 is also multiplied by 4. Check: 8/4 + 1 = 2 + 1 = 3. Correct.

If a numerator has more than one term, such as (x - 1)/4, use parentheses when you multiply. Example: 12 × (x - 1)/4 = 3(x - 1), because 12 ÷ 4 = 3. Only then apply the distributive property.

### No solution or infinitely many solutions

Sometimes the variable disappears along the way. There are two possibilities.

- 2(x + 1) = 2x + 5 becomes 2x + 2 = 2x + 5. Subtract 2x from both sides, and 2 = 5 is left. This statement is always false, whatever x is. So this equation has **no solution**.
- 3(x + 2) = 3x + 6 becomes 3x + 6 = 3x + 6. Subtract 3x from both sides, and 6 = 6 is left. This statement is always true, so every number is a solution. There are **infinitely many solutions**. An equation that is always true like this is called an **identity**.

> [!TIP]
> In short: if the variable disappears and a false statement is left, there is no solution. If a true statement is left, every number is a solution.

### Translating word problems

A word problem first has to be translated into the language of algebra. Let us call "a number" x. Here is a small dictionary.

| Sentence | In algebra |
|---|---|
| a number plus 5 | x + 5 |
| a number minus 3 | x - 3 |
| twice a number | 2x |
| half of a number | x/2 |
| 4 more than twice a number | 2x + 4 |
| the result is 20 | = 20 |

Steps for working through a word problem:

1. Decide what you are looking for, then name a variable and say what it means. Example: "k = length of the trip in kilometers".
2. Write the other quantities in the problem using that variable.
3. Set up an equation from the information in the problem that says two things are equal.
4. Solve the equation, then answer in a full sentence with the unit.
5. Check that the answer fits the story and makes sense.

### Changing the subject of a formula

A formula is an equation too, only with several letters in it. The **subject of a formula** is the variable that stands alone on one side.

In the temperature formula F = 9/5 × C + 32, the subject is F. If you know the temperature C in degrees Celsius, you get F in degrees Fahrenheit right away.

What if you know F instead? Then we want a formula with C as its subject. The steps are the same as for solving an equation: free C bit by bit.

```math
\begin{aligned}
F &= \frac{9}{5}C + 32 \\
F - 32 &= \frac{9}{5}C \\
\frac{5}{9}(F - 32) &= C
\end{aligned}
```

Second line: subtract 32 from both sides. Third line: multiply both sides by 5/9, which is the reciprocal of 9/5 (Chapter 2). So C = 5/9 × (F - 32).

Check with the boiling point of water, F = 212. We get C = 5/9 × 180 = 100, and water does boil at 100 degrees Celsius. Watch the parentheses: 5/9 × (F - 32) is not the same as 5/9 × F - 32. Subtract 32 first, then multiply.

## Worked examples

### Example 1: A two-step equation

Solve 2x + 3 = 11.

1. Subtract 3 from both sides so that the variable term stands alone: 2x = 8.
2. Divide both sides by 2, the coefficient of x: x = 4.

Check: 2 × 4 + 3 = 8 + 3 = 11. Correct. So the solution is x = 4.

### Example 2: Parentheses and variables on both sides

Solve 4(x - 1) - 2 = 2(x + 3).

```math
\begin{aligned}
4(x - 1) - 2 &= 2(x + 3) \\
4x - 4 - 2 &= 2x + 6 \\
4x - 6 &= 2x + 6 \\
2x - 6 &= 6 \\
2x &= 12 \\
x &= 6
\end{aligned}
```

The second line uses the distributive property on both sides. The third line combines the constants -4 and -2. Then we subtract 2x from both sides, add 6 to both sides, and finally divide by 2.

Check: the left side is 4(6 - 1) - 2 = 20 - 2 = 18. The right side is 2(6 + 3) = 18. They are equal, so x = 6.

### Example 3: An equation with fractions

Solve x/2 + x/3 = 10.

The denominators are 2 and 3, and their LCM is 6. Multiply every term on both sides by 6.

```math
\begin{aligned}
6 \times \frac{x}{2} + 6 \times \frac{x}{3} &= 6 \times 10 \\
3x + 2x &= 60 \\
5x &= 60 \\
x &= 12
\end{aligned}
```

Second line: 6 × x/2 = 3x and 6 × x/3 = 2x. Then combine like terms and divide by 5. Check: 12/2 + 12/3 = 6 + 4 = 10. Correct.

### Example 4: A word problem about room rent

Rina's room in a boarding house costs Rp200,000 more than Sari's. Together, their rents add up to Rp1,800,000 per month. How much is each rent?

1. Name the variable: let s = Sari's monthly rent, in rupiah.
2. Rina's rent is 200,000 more, so it is s + 200,000.
3. The total is 1,800,000, so the equation is s + (s + 200,000) = 1,800,000.
4. Combine like terms: 2s + 200,000 = 1,800,000.
5. Subtract 200,000 from both sides: 2s = 1,600,000.
6. Divide by 2: s = 800,000.

Answer: Sari's rent is Rp800,000 and Rina's rent is Rp1,000,000 per month. Check: 800,000 + 1,000,000 = 1,800,000, and the difference is indeed 200,000.

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

Solve 5(x + 1) = 2x + 17.

1. Distributive property on the left side: 5x + \_\_\_ = 2x + 17.
2. Subtract 2x from both sides: \_\_\_x + 5 = 17.
3. Subtract 5 from both sides: 3x = \_\_\_.
4. Divide both sides by 3: x = \_\_\_.
5. Check with your value of x: left side 5(x + 1) = \_\_\_, right side 2x + 17 = \_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

In order: 5; 3; 12; 4; 25; 25. After distributing, 5x + 5 = 2x + 17. Then 3x + 5 = 17, 3x = 12, x = 4, and both sides equal 25.

</details>

### Example B

Solve (x - 1)/4 = (x + 2)/6.

1. The LCM of the denominators 4 and 6 is \_\_\_.
2. Multiply both sides by that LCM: 3(x - 1) = \_\_\_(x + 2).
3. Distributive property: 3x - 3 = 2x + \_\_\_.
4. Subtract 2x from both sides, then add 3 to both sides: x = \_\_\_.
5. Check with your value of x: left side (x - 1)/4 = \_\_\_, right side (x + 2)/6 = \_\_\_. Write them as fractions in simplest form.

<details>
<summary>Answer: the blanks in Example B</summary>

In order: 12; 2; 4; 7; 3/2; 3/2. Multiply by 12: 12/4 = 3 and 12/6 = 2. Then 3x - 3 = 2x + 4, so x = 7. Both sides: 6/4 = 3/2 and 9/6 = 3/2.

</details>

## Common mistakes

**Combining unlike terms.**

❌ **Wrong:** 3x + 2 = 5x. The terms 3x and 2 are not like terms, just like apples and oranges.

✅ **Correct:** 3x + 2 is already in simplest form and cannot be combined.

**Distributing only to the first term.**

❌ **Wrong:** 2(x + 3) = 2x + 3. The number outside must multiply every term inside the parentheses.

✅ **Correct:** 2(x + 3) = 2x + 6.

**Forgetting the minus sign in front of parentheses.**

❌ **Wrong:** 5 - 2(x - 1) = 5 - 2x - 2. The number being multiplied into the parentheses is -2, and -2 × (-1) = +2.

✅ **Correct:** 5 - 2(x - 1) = 5 - 2x + 2 = 7 - 2x.

**Getting the sign wrong when moving a term.**

❌ **Wrong:** going from x + 5 = 12 to x = 12 + 5. To remove +5, you must subtract 5 from both sides, not add it.

✅ **Correct:** x = 12 - 5 = 7.

**Subtracting when you should divide.**

❌ **Wrong:** going from 3x = 12 to x = 12 - 3 = 9. In 3x, the number 3 is multiplied by x, so the opposite operation is division.

✅ **Correct:** x = 12 ÷ 3 = 4.

**Multiplying only the fraction terms by the LCM.**

❌ **Wrong:** going from x/2 + 3 = 5 to x + 3 = 10. Every term must be multiplied by 2, including the 3.

✅ **Correct:** x + 6 = 10, so x = 4.

## Recall check

Write your answers without looking, and only then check them against the chapter above.

- What is the difference between an algebraic expression and an equation?
- In the expression 7x - 2, what is the coefficient of x and what is the constant?
- When are two terms called like terms? Give one example of a pair of like terms and one of a pair that is not.
- What is the "scale" rule for solving equations, and what is the only thing it forbids?
- What do you do first when a linear equation contains fractions?
- If the variable disappears while you solve an equation, how do you know whether there is no solution or infinitely many?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Simplify 3x + 5 - x + 2.

<details>
<summary>Answer 1</summary>

2x + 7. Combine like terms: (3x - x) + (5 + 2) = 2x + 7.

</details>

**2.** Find the value of 4a - 7 for a = -2.

<details>
<summary>Answer 2</summary>

-15. Substitute with parentheses: 4 × (-2) - 7 = -8 - 7 = -15.

</details>

**3.** Solve x + 9 = 4.

<details>
<summary>Answer 3</summary>

x = -5. Subtract 9 from both sides: x = 4 - 9 = -5. Check: -5 + 9 = 4.

</details>

**4.** Solve 5x - 3 = 22.

<details>
<summary>Answer 4</summary>

x = 5. Add 3 to both sides: 5x = 25. Divide by 5: x = 5. Check: 25 - 3 = 22.

</details>

### Medium

**5.** Simplify 2(3x - 4) - 3(x - 5).

<details>
<summary>Answer 5</summary>

3x + 7. Distribute: 6x - 8 - 3x + 15. Remember -3 × (-5) = +15. Combine: 3x + 7.

</details>

**6.** Solve 4(x - 3) = 2x + 6.

<details>
<summary>Answer 6</summary>

x = 9. Distribute: 4x - 12 = 2x + 6. Subtract 2x and add 12: 2x = 18, so x = 9. Check: 4(9 - 3) = 24 and 2 × 9 + 6 = 24.

</details>

**7.** Solve x/3 + 2 = x/4 + 3.

<details>
<summary>Answer 7</summary>

x = 12. The LCM of 3 and 4 is 12. Multiply every term by 12: 4x + 24 = 3x + 36, so x = 12. Check: 12/3 + 2 = 6 and 12/4 + 3 = 6.

</details>

**8.** Factor 12x - 18 by taking out the greatest common factor.

<details>
<summary>Answer 8</summary>

6(2x - 3). The GCD of 12 and 18 is 6. Check: 6 × 2x - 6 × 3 = 12x - 18.

</details>

### Challenging

**9.** For each equation, decide whether it has one solution, no solution, or infinitely many solutions.

(a) 2(x + 3) = 2x + 5.  
(b) 3(x - 2) + 6 = 3x.

<details>
<summary>Answer 9</summary>

(a) No solution. 2x + 6 = 2x + 5 becomes 6 = 5, which is always false.  
(b) Infinitely many solutions. 3x - 6 + 6 = 3x becomes 3x = 3x, which is always true.

</details>

**10.** A motorcycle taxi charges Rp5,000 plus Rp2,500 per kilometer. Dimas pays Rp20,000 for one trip. How many kilometers long is the trip?

<details>
<summary>Answer 10</summary>

6 kilometers. Let k = the distance in km: 5,000 + 2,500k = 20,000. Subtract 5,000: 2,500k = 15,000, so k = 6. Check: 5,000 + 2,500 × 6 = 20,000.

</details>

**11.** 3 notebooks and 1 pen cost Rp23,000 in total. One pen costs Rp5,000 more than one notebook. What is the price of one notebook and of one pen?

<details>
<summary>Answer 11</summary>

A notebook costs Rp4,500 and a pen costs Rp9,500. Let n = the price of one notebook: 3n + (n + 5,000) = 23,000. So 4n = 18,000 and n = 4,500. Check: 3 × 4,500 + 9,500 = 23,000.

</details>

**12.** The perimeter of a rectangle is given by the formula P = 2l + 2w, where l is the length and w is the width.

Express w in terms of P and l, that is, make w the subject of the formula. Then calculate w if P = 30 cm and l = 9 cm.

<details>
<summary>Answer 12</summary>

w = (P - 2l)/2, and w = 6 cm. Subtract 2l from both sides, then divide by 2. For P = 30 and l = 9: w = (30 - 18)/2 = 6. The form w = P/2 - l is also correct.

</details>

### Mixed review

**13.** (Chapter 2) Calculate 3/4 - 1/6.

<details>
<summary>Answer 13</summary>

7/12. The LCM of 4 and 6 is 12: 9/12 - 2/12 = 7/12.

</details>

**14.** (Chapter 4) Calculate -3² + (-2)³.

<details>
<summary>Answer 14</summary>

-17. Exponents first: -3² = -9 (only the 3 is squared), and (-2)³ = -8. So -9 + (-8) = -17.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Elementary Algebra 2e, 2.3 Solve Equations with Variables and Constants on Both Sides](https://openstax.org/books/elementary-algebra-2e/pages/2-3-solve-equations-with-variables-and-constants-on-both-sides)
- [Elementary Algebra 2e, 2.4 Use a General Strategy to Solve Linear Equations](https://openstax.org/books/elementary-algebra-2e/pages/2-4-use-a-general-strategy-to-solve-linear-equations)
- [Elementary Algebra 2e, 2.6 Solve a Formula for a Specific Variable](https://openstax.org/books/elementary-algebra-2e/pages/2-6-solve-a-formula-for-a-specific-variable)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 4](04-exponents-roots-and-scientific-notation.md) · [All chapters](README.md) · [Chapter 6 →](06-linear-inequalities-and-absolute-value.md)
