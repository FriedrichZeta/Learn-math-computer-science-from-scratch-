# Chapter 8. Systems of linear equations

[← Chapter 7](07-quadratic-equations-and-inequalities.md) · [All chapters](README.md) · [Chapter 9 →](09-polynomials.md)

> [!NOTE]
> After this chapter, you will be able to solve two linear equations in two variables at the same time, using substitution, elimination, and a combination of the two.
>
> You will understand the solution as the intersection of two lines, and recognize systems that have no solution or infinitely many solutions. You will also be able to translate word problems into systems of equations.
>
> **Prerequisites:** Chapters 1 to 5, especially Chapter 5 (linear equations and changing the subject of a formula). The review problems use Chapter 6 and Chapter 7.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Linear equations in two variables](#linear-equations-in-two-variables)
  - [Systems of two equations](#systems-of-two-equations)
  - [The substitution method](#the-substitution-method)
  - [The elimination method](#the-elimination-method)
  - [The combined method](#the-combined-method)
  - [What it means on a graph: the intersection of two lines](#what-it-means-on-a-graph-the-intersection-of-two-lines)
  - [Recognizing special cases with algebra](#recognizing-special-cases-with-algebra)
  - [Steps for solving word problems](#steps-for-solving-word-problems)
  - [A quick look: systems of three variables](#a-quick-look-systems-of-three-variables)
- [Worked examples](#worked-examples)
  - [Example 1: The combined method](#example-1-the-combined-method)
  - [Example 2: The substitution method](#example-2-the-substitution-method)
  - [Example 3: A word problem about prices](#example-3-a-word-problem-about-prices)
  - [Example 4: Recognizing special cases](#example-4-recognizing-special-cases)
- [Partially worked examples](#partially-worked-examples)
  - [Example A: Elimination](#example-a-elimination)
  - [Example B: An age problem](#example-b-an-age-problem)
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

In daily life, there are often two unknown things at once. For example, you know how much two people spent at the market, but you do not know the price of rice and sugar per kilogram.

One equation alone is not enough to find two prices. With two pieces of information, you can set up two equations and solve them together.

In machine learning, systems of linear equations are the basis of many calculations. For example, linear regression (finding the straight line that best fits the data) can be computed by solving a system of linear equations.

There, the system may contain hundreds of variables, and the computer handles it with matrices (covered in a later stage). But the idea is the same as in this chapter: get rid of the variables one at a time.

## Core concepts

### Linear equations in two variables

In Chapter 5, an equation like 2x + 3 = 11 had only one variable and one answer, x = 4. Now look at x + y = 5.

There are two variables, x and y. An equation like this is called a **linear equation in two variables**. The word "linear" means that every variable has an exponent of only one, and that no variables are multiplied together, as in xy.

What are the values of x and y? It turns out that there are very many answers:

| x | 0 | 1 | 2 | 3 | 5 | -1 | 1.5 |
|---|---|---|---|---|---|---|---|
| y | 5 | 4 | 3 | 2 | 0 | 6 | 3.5 |

Each column is one solution. We write it as an **ordered pair** (x, y), for example (3, 2).

The order matters: the first number is always x, the second number is always y. So (3, 2) means x = 3 and y = 2, while (2, 3) means x = 2 and y = 3.

To check whether a pair is a solution, substitute its values. An example with the equation 2x + 3y = 12:

- (3, 2): 2(3) + 3(2) = 6 + 6 = 12. The result is right, so (3, 2) is a solution.
- (2, 3): 2(2) + 3(3) = 4 + 9 = 13. The result is not 12, so (2, 3) is not a solution.

A linear equation in two variables has infinitely many solutions. A quick way to make them is to change the subject of the formula (Chapter 5). From x + y = 5 we get y = 5 - x. Pick any x, then calculate y.

### Systems of two equations

Now add a second condition: x - y = 1. We are looking for a pair (x, y) that satisfies **both** equations at once. A collection of two equations like this is called a **system of linear equations in two variables**. It is written with a curly brace:

```math
\begin{cases} x + y = 5 \\ x - y = 1 \end{cases}
```

Take another look at the table above. Which pair also satisfies x - y = 1? Only (3, 2), because 3 - 2 = 1.

The pair (2, 3) gives 2 - 3 = -1, and (5, 0) gives 5. So the **solution of the system** is x = 3 and y = 2.

Searching with a table is not practical, especially when the answer is a fraction. That is why we use three algebraic methods: substitution, elimination, and a combined method.

### The substitution method

**Substitution** means replacing. The idea: from one equation, express one variable in terms of the other. Then put it into the other equation. The result is an equation in one variable, which you have been able to solve since Chapter 5.

Example:

```math
\begin{cases} y = 2x - 1 \\ 3x + y = 14 \end{cases}
```

1. The first equation already expresses y: y = 2x - 1.
2. Replace y in the second equation: 3x + (2x - 1) = 14.
3. Solve: 5x - 1 = 14, so 5x = 15 and x = 3.
4. Put x = 3 into y = 2x - 1: y = 6 - 1 = 5.
5. Check in both equations: 5 = 2(3) - 1 is true, and 3(3) + 5 = 14 is true.

The solution is (3, 5). This method is most convenient when one of the variables already stands alone, or has a coefficient of 1.

### The elimination method

**Elimination** means removing. The idea: add or subtract the two equations so that one variable disappears.

Why are we allowed to add two equations? Remember the picture of the scale from Chapter 5.

If two scales are both balanced, then the contents of the two left pans together weigh the same as the contents of the two right pans together. So left plus left equals right plus right.

An example that needs no multiplying first:

```math
\begin{cases} 3x + 2y = 16 \\ x + 2y = 8 \end{cases}
```

The coefficient of y is 2 in both. Subtract the second equation from the first: (3x - x) + (2y - 2y) = 16 - 8. The result is 2x = 8, so x = 4.

To find y, substitute: 4 + 2y = 8, so y = 2. The solution is (4, 2).

Often the coefficients do not match yet. In that case, first multiply one or both equations by suitable numbers. Remember: **every** term on both sides must be multiplied.

```math
\begin{aligned}
2x + 3y = 13 \quad &\xrightarrow{\times 2} \quad 4x + 6y = 26 \\
3x - 2y = 0 \quad &\xrightarrow{\times 3} \quad 9x - 6y = 0
\end{aligned}
```

Now the coefficients of y are 6 and -6. Add: 13x = 26, so x = 2. Substitute into 3x - 2y = 0: 6 - 2y = 0, so y = 3. Check: 2(2) + 3(3) = 13 and 3(2) - 2(3) = 0. The solution is (2, 3).

Practical rules for elimination:

- Same coefficient with the same sign: subtract.
- Same coefficient but opposite signs: add.
- Coefficients that do not match yet: multiply first to make them match, usually up to the LCM (Chapter 1) of the two coefficients.

### The combined method

The **combined method** uses elimination to find the first variable, then substitution for the second. It is used most often because it is usually the fastest.

You have already seen it in the elimination examples above: once x was known, we found y by substitution. A complete example is in Example 1.

### What it means on a graph: the intersection of two lines

This section only gives you a picture. Graphs are covered fully in Chapter 10. Figure 8.1 and the table below help you imagine it.

Picture two number lines that are perpendicular and cross at 0. The horizontal line is for x, the vertical line is for y.

Each pair (x, y) points to one point: go x steps to the right (left if negative), then y steps up (down if negative). The flat plane with these two number lines is called the **coordinate plane**.

If you mark all the solutions of x + y = 5 in that plane, the points line up and form one straight line. The name "linear" indeed comes from the word line. So:

- one linear equation in two variables describes one straight line,
- the solution of the system is the point that lies on both lines, that is, the **intersection** of the two lines.

The following table compares y = 5 - x (from x + y = 5) and y = x - 1 (from x - y = 1):

| x | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| y on the line x + y = 5 | 4 | 3 | 2 | 1 | 0 |
| y on the line x - y = 1 | 0 | 1 | 2 | 3 | 4 |

On the first line, y gets smaller as x increases (the line goes down). On the second line, y gets larger (the line goes up). The two meet exactly at x = 3, y = 2. That is the intersection (3, 2).

![Figure 8.1](images/ch08-two-lines.png)

*Figure 8.1. Left: two lines intersect at (3, 2), so there is one solution. Right: two parallel lines never meet, so there is no solution.*

Two straight lines in a plane have only three possibilities:

- They **intersect** at one point: exactly one solution.
- They are **parallel**, that is, they never meet: no solution.
- They **coincide**, that is, the two lines are really the same line: infinitely many solutions.

### Recognizing special cases with algebra

**Parallel lines.** Look at the system x + y = 5 and x + y = 2. The sum of two numbers cannot be 5 and 2 at the same time.

If you subtract the two equations, you get 0 = 3, a false statement. This means that the system has no solution.

If you make a table like the one above (y = 5 - x and y = 2 - x), then for every x the y value on the first line is always 3 greater than on the second line. So the two never meet.

**Coinciding lines.** Look at x + y = 5 and 2x + 2y = 10. The second equation is just the first equation multiplied by 2.

If you multiply the first equation by 2 and then subtract, you get 0 = 0, a statement that is always true. This means that every solution of x + y = 5 is also a solution of the system.

There are infinitely many of them, namely all pairs (x, 5 - x).

This is similar to Chapter 5. Equations that end in a false statement (such as 3 = 5) have no solution. Equations that end in a statement that is always true (such as 0 = 0) have infinitely many solutions.

A quick test before you calculate: write both equations in the form ax + by = c. Then check whether the left side of the second equation equals the left side of the first equation multiplied by one single number, which we will call k.

- If yes, and the right side is also multiplied by exactly k: the lines coincide, infinitely many solutions.
- If yes, but the right side is not equal to k times the first right side: the lines are parallel, no solution.
- If no: the lines intersect, exactly one solution.

### Steps for solving word problems

1. Decide which two things are unknown, then name the variables (write down their units).
2. Translate the two pieces of information in the problem into two equations.
3. Solve the system with whichever method is easiest.
4. Check the answer against the sentences in the problem, not only against the equations.
5. Write the answer in a full sentence.

Three types of word problems that come up often:

- **Prices**: "2 kg of rice and 3 kg of sugar cost Rp82,000" (Rp is the Indonesian rupiah) becomes 2r + 3s = 82,000.
- **Mixtures**: the total weight gives one equation, and the total cost (weight × price per kg) gives the other equation.
- **Ages**: "five years ago" means subtract 5 from each person's age, and "three years from now" means add 3.

### A quick look: systems of three variables

Sometimes three things are unknown, for example x, y, and z. Then we need three equations. The method is **step-by-step elimination**: remove one variable to get a system of two variables, then solve that as usual.

```math
\begin{cases} x + y + z = 6 & (1) \\ x - y + z = 2 & (2) \\ 2x + y - z = 1 & (3) \end{cases}
```

1. Subtract (2) from (1). The variables x and z disappear at the same time, leaving 2y = 4, so y = 2.
2. Put y = 2 into (1): x + z = 4. Put it into (3) as well: 2x + 2 - z = 1, so 2x - z = -1.
3. Now we have a system of two variables: x + z = 4 and 2x - z = -1. Add: 3x = 3, so x = 1.
4. From x + z = 4, we get z = 3.
5. Check all three equations: 1 + 2 + 3 = 6, 1 - 2 + 3 = 2, and 2 + 2 - 3 = 1. All are correct.

The solution is x = 1, y = 2, z = 3. For larger systems, this step-by-step approach is organized into a method with matrices, which you will meet in linear algebra.

## Worked examples

### Example 1: The combined method

Solve the system x + y = 5 and x - y = 1.

1. The coefficients of y are 1 and -1, with opposite signs. Add the two equations: (x + x) + (y - y) = 5 + 1, so 2x = 6.
2. Divide both sides by 2: x = 3.
3. Substitute into x + y = 5: 3 + y = 5, so y = 2.
4. Check: 3 + 2 = 5 is true, and 3 - 2 = 1 is true.

The solution is x = 3 and y = 2, or the pair (3, 2). This matches the intersection in the table in the Core concepts section.

### Example 2: The substitution method

Solve 2x + y = 7 and 3x - 2y = 7.

1. In the first equation, y has a coefficient of 1. Make it the subject: y = 7 - 2x.
2. Replace y in the second equation: 3x - 2(7 - 2x) = 7.
3. Expand carefully: 3x - 14 + 4x = 7. Notice that (-2) × (-2x) = +4x.
4. Combine like terms: 7x - 14 = 7, so 7x = 21 and x = 3.
5. Calculate y: y = 7 - 2(3) = 1.
6. Check: 2(3) + 1 = 7 is true, and 3(3) - 2(1) = 9 - 2 = 7 is true.

The solution is (3, 1).

### Example 3: A word problem about prices

At the market, Mrs. Sari buys 2 kg of rice and 3 kg of sugar for Rp82,000. Mr. Andi buys 3 kg of rice and 1 kg of sugar for Rp60,000. What is the price of 1 kg of rice and of 1 kg of sugar?

1. Let r be the price of 1 kg of rice and s the price of 1 kg of sugar, in rupiah.
2. The two equations: 2r + 3s = 82,000 and 3r + s = 60,000.
3. Multiply the second equation by 3 so that the coefficients of s match: 9r + 3s = 180,000.
4. Subtract the first equation from that result: (9r - 2r) + (3s - 3s) = 180,000 - 82,000. So 7r = 98,000 and r = 14,000.
5. Substitute into 3r + s = 60,000: 42,000 + s = 60,000, so s = 18,000.
6. Check against the problem. Mrs. Sari: 2(14,000) + 3(18,000) = 28,000 + 54,000 = 82,000. Mr. Andi: 3(14,000) + 18,000 = 60,000. Both match.

Answer: rice costs Rp14,000 per kg and sugar costs Rp18,000 per kg.

### Example 4: Recognizing special cases

Determine how many solutions each system has.

(a) 2x - 4y = 6 and -x + 2y = 3.

Multiply the second equation by 2: -2x + 4y = 6. Add it to the first equation: 0 = 12. This statement is false, so the system has no solution. The two lines are parallel.

With the quick test: the second left side equals the first left side multiplied by -1/2. But 6 × (-1/2) = -3, not 3.

(b) 2x - 4y = 6 and x - 2y = 3.

Multiply the second equation by 2: 2x - 4y = 6, exactly the same as the first equation.

If you subtract, the result is 0 = 0, which is always true. So the system has infinitely many solutions, and the two lines coincide.

From x - 2y = 3 we get x = 3 + 2y. Examples of solutions are (3, 0), (5, 1), and (1, -1). Check (5, 1): 10 - 4 = 6 and 5 - 2 = 3.

## Partially worked examples

### Example A: Elimination

Solve 4x + y = 11 and 2x + y = 7.

1. The coefficient of y is 1 in both, with the same sign, so we \_\_\_ the two equations.
2. The result is 2x = \_\_\_, so x = \_\_\_.
3. Substitute into 2x + y = 7: y = 7 - 2(\_\_\_) = \_\_\_.
4. Check in 4x + y = 11: \_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

We subtract the two equations. 2x = 4, so x = 2. y = 7 - 2(2) = 3. Check: 4(2) + 3 = 11, correct.

</details>

### Example B: An age problem

Mr. Hasan is three times as old as his child, Dimas. Their ages add up to 48 years. How old is each of them?

1. Let h be Mr. Hasan's age and d be Dimas's age, in years.
2. The two equations: h = \_\_\_ and h + d = \_\_\_.
3. Substitute: \_\_\_ + d = 48, so \_\_\_d = 48 and d = \_\_\_.
4. Then h = \_\_\_. Check: the sum is \_\_\_.

<details>
<summary>Answer: the blanks in Example B</summary>

h = 3d and h + d = 48. 3d + d = 48, so 4d = 48 and d = 12. Then h = 36. Check: 36 + 12 = 48. Mr. Hasan is 36 years old and Dimas is 12.

</details>

## Common mistakes

**Multiplying only some of the terms.**

❌ **Wrong:** x - y = 1 multiplied by 2 becomes 2x - y = 2. Every term on both sides must be multiplied, just like doubling the contents of both sides of the scale.

✅ **Correct:** 2x - 2y = 2.

**Getting signs wrong when subtracting equations.**

❌ **Wrong:** (3x + 2y) - (x - 2y) = 2x. Subtracting -2y is the same as adding 2y (Chapter 1).

✅ **Correct:** (3x + 2y) - (x - 2y) = 2x + 4y. When in doubt, first multiply the second equation by -1, then add.

**Stopping after finding one variable.**

Writing just "x = 3" is not the end. The solution of a system is a pair, so find y as well and write (3, 2).

**Checking in only one equation.**

The pair (4, 1) satisfies x + y = 5, but 4 - 1 = 3, not 1. A solution must satisfy both equations, so always check in both.

**Misreading 0 = 0.**

Some people conclude that x = 0, or that there is "no answer". But 0 = 0 is always true: the lines coincide and there are infinitely many solutions. What means no solution is a false statement such as 0 = 12.

**Swapping the order of the pair.**

If x = 3 and y = 2, the answer is (3, 2), not (2, 3). The first number is always x.

## Recall check

Close this chapter. Write your answers to the following questions on paper without looking, and only then check them above.

- What does an ordered pair (x, y) mean, and why does the order matter?
- Explain the steps of the substitution method in your own words.
- In the elimination method, when do you add the two equations and when do you subtract them?
- What does the solution of a system mean if you see the two equations as two lines?
- What do the elimination results 0 = 0 and 0 = 5 each mean?
- Name the steps of step-by-step elimination for a system of three variables.

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Check whether (2, 3) and (3, 2) are solutions of 3x - y = 3.

<details>
<summary>Answer 1</summary>

(2, 3) is a solution, (3, 2) is not. 3(2) - 3 = 3, which is correct. 3(3) - 2 = 7, not 3.

</details>

**2.** Write three pairs of whole numbers (x, y) that satisfy x + 2y = 8.

<details>
<summary>Answer 2</summary>

For example (0, 4), (2, 3), and (4, 2). Other pairs that are also correct: (6, 1) and (8, 0). Check (2, 3): 2 + 2(3) = 8.

</details>

**3.** Solve by substitution: y = x + 2 and x + y = 10.

<details>
<summary>Answer 3</summary>

x = 4, y = 6. x + (x + 2) = 10, so 2x = 8 and x = 4. Then y = 4 + 2 = 6.

</details>

**4.** Solve by elimination: x + y = 9 and x - y = 3.

<details>
<summary>Answer 4</summary>

x = 6, y = 3. Add: 2x = 12, so x = 6. Then 6 + y = 9, so y = 3.

</details>

### Medium

**5.** Solve 2x + 3y = 12 and 5x - 3y = 9.

<details>
<summary>Answer 5</summary>

x = 3, y = 2. The coefficients of y are opposites, so add: 7x = 21 and x = 3. Then 6 + 3y = 12, so y = 2.

</details>

**6.** Solve 3x + 2y = 7 and 2x + 5y = 12.

<details>
<summary>Answer 6</summary>

x = 1, y = 2. Multiply by 2 and 3: 6x + 4y = 14 and 6x + 15y = 36. Subtract: 11y = 22, so y = 2. Then 3x + 4 = 7, so x = 1.

</details>

**7.** Solve by substitution: x = 2y - 1 and 3x - 4y = 5.

<details>
<summary>Answer 7</summary>

x = 7, y = 4. 3(2y - 1) - 4y = 5, so 6y - 3 - 4y = 5, 2y = 8, and y = 4. Then x = 2(4) - 1 = 7.

</details>

**8.** Without solving all the way, decide whether each system has exactly one, no, or infinitely many solutions:

(a) x + 3y = 4 and 2x + 6y = 8;  
(b) x + 3y = 4 and 2x + 6y = 5;  
(c) x + 3y = 4 and 2x - y = 1. For (c), find the solution as well.

<details>
<summary>Answer 8</summary>

(a) Infinitely many (the lines coincide): the second equation is the first equation multiplied by 2, including its right side.

(b) None (parallel): the left side is multiplied by 2, but 4 × 2 = 8, not 5.

(c) Exactly one, namely x = 1, y = 1. From 2x - y = 1, y = 2x - 1; then x + 3(2x - 1) = 4, so 7x = 7.

</details>

### Challenging

**9.** At a stall, 3 notebooks and 2 pens cost Rp23,000, while 2 notebooks and 4 pens cost Rp26,000. What is the price of one notebook and of one pen?

<details>
<summary>Answer 9</summary>

A notebook costs Rp5,000 and a pen costs Rp4,000. Let n = the price of one notebook and p = the price of one pen.

Multiply 3n + 2p = 23,000 by 2: 6n + 4p = 46,000. Subtract 2n + 4p = 26,000: 4n = 20,000, so n = 5,000. Then 2p = 23,000 - 15,000, so p = 4,000.

</details>

**10.** A seller mixes type A coffee, which costs Rp80,000 per kg, with type B coffee, which costs Rp120,000 per kg. The goal is 10 kg of a mixture worth Rp96,000 per kg. How many kg of each type of coffee should go into the mixture?

<details>
<summary>Answer 10</summary>

6 kg of coffee A and 4 kg of coffee B. Let a and b be the weights of coffee A and coffee B in kg. Then a + b = 10 and 80,000a + 120,000b = 10 × 96,000 = 960,000.

Divide the second equation by 40,000: 2a + 3b = 24. With a = 10 - b: 20 + b = 24, so b = 4 and a = 6.

</details>

**11.** Five years ago, Rani was twice as old as Tio, Rani's younger sibling. Now their ages add up to 31 years. How old are they now?

<details>
<summary>Answer 11</summary>

Rani is 19 years old and Tio is 12. Let r and t be the ages of Rani and Tio now. Then r + t = 31 and r - 5 = 2(t - 5), so r = 2t - 5.

Then (2t - 5) + t = 31, 3t = 36, t = 12. Check: five years ago they were 14 and 7.

</details>

**12.** Solve the following system of three variables: x + y + z = 10 (1), 2x - y + z = 6 (2), and x + 2y - z = 3 (3).

<details>
<summary>Answer 12</summary>

x = 2, y = 3, z = 5.

(1) + (3) gives 2x + 3y = 13.

(2) + (3) gives 3x + y = 9, so y = 9 - 3x. Then 2x + 27 - 9x = 13 gives x = 2, y = 3, and z = 10 - 2 - 3 = 5.

</details>

### Mixed review

**13.** (Chapter 7) Solve x² - 7x + 10 = 0.

<details>
<summary>Answer 13</summary>

x = 2 or x = 5. Factor: (x - 2)(x - 5) = 0.

</details>

**14.** (Chapter 6) Solve 5 - 2x ≥ -3, then write the answer in interval notation.

<details>
<summary>Answer 14</summary>

x ≤ 4, that is, (-∞, 4]. Subtract 5 from both sides: -2x ≥ -8. Divide by -2 and flip the sign: x ≤ 4.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Precalculus 2e, 9.1 Systems of Linear Equations: Two Variables](https://openstax.org/books/precalculus-2e/pages/9-1-systems-of-linear-equations-two-variables)
- [Precalculus 2e, 9.2 Systems of Linear Equations: Three Variables](https://openstax.org/books/precalculus-2e/pages/9-2-systems-of-linear-equations-three-variables)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 7](07-quadratic-equations-and-inequalities.md) · [All chapters](README.md) · [Chapter 9 →](09-polynomials.md)
