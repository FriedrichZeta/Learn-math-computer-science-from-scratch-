# Chapter 6. Linear inequalities and absolute value

[← Chapter 5](05-basic-algebra-and-linear-equations.md) · [All chapters](README.md) · [Chapter 7 →](07-quadratic-equations-and-inequalities.md)

> [!NOTE]
> After this chapter, you will be able to solve linear inequalities and write their solution sets both on a number line and in interval notation. You will also understand absolute value as a distance, and use it to solve simple equations and inequalities.
>
> **Prerequisites:** Chapters 1 to 5, especially the number line and the sign rules (Chapter 1) and linear equations (Chapter 5).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Inequality symbols](#inequality-symbols)
  - [Drawing solutions on a number line](#drawing-solutions-on-a-number-line)
  - [Interval notation](#interval-notation)
  - [Solving linear inequalities](#solving-linear-inequalities)
  - [Why the sign flips when you multiply by a negative number](#why-the-sign-flips-when-you-multiply-by-a-negative-number)
  - [Compound inequalities](#compound-inequalities)
  - [Word problems: budgets and score limits](#word-problems-budgets-and-score-limits)
  - [Absolute value as a distance](#absolute-value-as-a-distance)
  - [Absolute value equations](#absolute-value-equations)
  - [Absolute value inequalities](#absolute-value-inequalities)
  - [Thresholds in classification decisions](#thresholds-in-classification-decisions)
- [Worked examples](#worked-examples)
  - [Example 1: A two-step inequality](#example-1-a-two-step-inequality)
  - [Example 2: Variables on both sides and dividing by a negative](#example-2-variables-on-both-sides-and-dividing-by-a-negative)
  - [Example 3: A compound inequality](#example-3-a-compound-inequality)
  - [Example 4: An absolute value inequality](#example-4-an-absolute-value-inequality)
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

Many everyday decisions come as limits, not as exact numbers. Your shopping must not cost more than Rp100,000 (Rp is the Indonesian rupiah), and you need a test score of at least 75 to pass.

The top speed on the toll road is 100 km per hour. All of these sentences are inequalities, and their answers are ranges of values.

In programming, inequalities appear in many `if` statements, for example `if score >= 0.5:`. In machine learning, a classification model often makes its decision by comparing a score with a **threshold**.

Absolute value is also used to measure how far off a prediction is, for example in a measure called *mean absolute error*. This chapter gives you the basics of the language, not the models themselves.

## Core concepts

### Inequality symbols

An **inequality** is a mathematical sentence that compares two sides using one of the following symbols.

| Symbol | Read as | A true example |
|---|---|---|
| < | less than | 2 < 5 |
| > | greater than | 7 > -1 |
| ≤ | less than or equal to | 4 ≤ 4 |
| ≥ | greater than or equal to | 0 ≥ -3 |

A way to remember them: the pointed end always points to the smaller number. Remember too from Chapter 1 that on the number line, the number farther to the right is greater. That is why -2 > -5, even though the digit 5 looks bigger.

The equation x = 4 is satisfied by only one number. The inequality x > 4 is satisfied by a great many numbers: 5, 4.1, 100, and so on, but not by 4 itself.

In this chapter x may be any number at all, including fractions and decimals, unless a problem says otherwise. The collection of all values that satisfy the inequality is called the **solution set** (a set is a collection).

### Drawing solutions on a number line

A solution set is usually drawn on a number line. These are the rules, and Figure 6.1 shows examples.

- An **open circle** (a circle that is not filled in) at a point means that the point is not included. Use it for < and >.
- A **closed circle** (a circle that is filled in) means that the point is included. Use it for ≤ and ≥.
- After that, thicken the line in the direction of the numbers that work: to the right for "greater than", to the left for "less than".

Example: for x > 4, draw an open circle at 4, then thicken the line from 4 to the right without end. For x ≤ -1, draw a closed circle at -1, then thicken the line to the left.

![Figure 6.1](images/ch06-number-lines.png)

*Figure 6.1. An open circle means the point is not included, a closed circle means it is included. The thick line shows all the solutions.*

### Interval notation

**Interval notation** is a short way to write a solution set, with its two endpoints inside parentheses or brackets.

- Parentheses ( ) mean the endpoint is not included, just like an open circle.
- Square brackets [ ] mean the endpoint is included, just like a closed circle.
- The symbol ∞ is read "infinity" and means that the line keeps going to the right without end. The symbol -∞ means that it keeps going to the left. Because ∞ is not a number, its side always gets a parenthesis.

| Inequality | On the number line | Interval notation |
|---|---|---|
| x > 4 | open circle at 4, line to the right | (4, ∞) |
| x ≥ 4 | closed circle at 4, line to the right | [4, ∞) |
| x < -1 | open circle at -1, line to the left | (-∞, -1) |
| -2 < x ≤ 3 | open at -2, closed at 3, line between them | (-2, 3] |

The comma inside an interval separates the two endpoints. The endpoints may be decimals too, for example (0.5, 2).

### Solving linear inequalities

A **linear inequality** looks like a linear equation from Chapter 5, except that the = sign is replaced by one of the inequality symbols. You also solve it in almost the same way: do the same thing to both sides. Example: 3x - 5 ≤ 7.

```math
\begin{aligned}
3x - 5 &\le 7 \\
3x &\le 12 \\
x &\le 4
\end{aligned}
```

Second line: add 5 to both sides. Third line: divide both sides by 3. The solution set is (-∞, 4].

To check, test one number inside the set and one outside it. For x = 0: 3 × 0 - 5 = -5, and -5 ≤ 7 is true.

For x = 10: 30 - 5 = 25, and 25 ≤ 7 is false. These results agree with x ≤ 4.

### Why the sign flips when you multiply by a negative number

There is one important difference from equations, and it shows up when you multiply or divide by a negative number.

Start with 2 < 3, which is clearly true. Multiply both sides by -1, and we get -2 and -3. On the number line, -2 lies to the right of -3, so -2 > -3. The sign has flipped.

Multiplying by a negative number is like reflecting all numbers across zero. What was on the right moves to the left, so the order is reversed. The same thing happens when you divide by a negative number.

Example: -2x < 6. Divide both sides by -2 and flip the sign: x > -3.

Check with x = 0: -2 × 0 = 0, and 0 < 6 is true. Check with x = -5: -2 × (-5) = 10, and 10 < 6 is false. This agrees, because 0 satisfies x > -3 while -5 does not.

A summary of the rules:

- Adding or subtracting any number on both sides: the sign stays the same.
- Multiplying or dividing both sides by a positive number: the sign stays the same.
- Multiplying or dividing both sides by a negative number: the sign flips. So < becomes >, and ≤ becomes ≥, and the other way around.

If you want to avoid dividing by a negative number, collect the x terms on the side where the coefficient turns out positive.

For -2x < 6, add 2x to both sides: 0 < 6 + 2x. Subtract 6: -6 < 2x. Divide by 2: -3 < x, which means the same as x > -3.

### Compound inequalities

A **compound inequality** contains two conditions at once, for example 3 < x + 1 < 8. It means that x + 1 is greater than 3 and also less than 8.

To solve it, do the same operation to **all three parts**. Subtract 1 from all three: 2 < x < 7. The solution set is (2, 7).

### Word problems: budgets and score limits

The words in a word problem decide which symbol to use:

- "at most", "a maximum of", "no more than": ≤
- "at least", "a minimum of", "no less than": ≥
- "more than": > and "less than": <

Example: Dewi has Rp100,000. Dewi buys a bag for Rp34,000 and some books at Rp12,000 per book. What is the greatest number of books Dewi can buy?

Let n = the number of books. The total cost must not be more than the money available, so 34,000 + 12,000n ≤ 100,000.

```math
\begin{aligned}
34{,}000 + 12{,}000n &\le 100{,}000 \\
12{,}000n &\le 66{,}000 \\
n &\le 5.5
\end{aligned}
```

The number of books must be a whole number, so Dewi can buy at most 5 books. Check: 5 books bring the total to 34,000 + 60,000 = 94,000, which is still within budget. With 6 books the total is 106,000, which is more than the money available.

### Absolute value as a distance

The **absolute value** of a number a, written |a|, is the distance of that number from zero on the number line. A distance is never negative. So |5| = 5, |-5| = 5, and |0| = 0, because 5 and -5 are both 5 away from zero.

> [!IMPORTANT]
> The rule: if a ≥ 0, then |a| = a. If a < 0, then |a| = -a, which is its positive opposite. Example: |-7| = -(-7) = 7.

The two vertical bars act like parentheses: calculate what is inside first. So |3 - 8| = |-5| = 5. Be careful, |3 - 8| is not equal to |3| - |8| = -5.

The most useful fact: |x - a| is the **distance between x and a**.

For example, |7 - 3| = 4, and the distance from 7 to 3 is indeed 4 steps. The expression |x + 2| can be written as |x - (-2)|, which is the distance from x to -2.

### Absolute value equations

Solve |x - 3| = 5. This sentence asks: which numbers are at distance 5 from 3? There are two, one on the right and one on the left: 3 + 5 = 8 and 3 - 5 = -2.

In algebra, the expression inside the absolute value can equal 5 or -5. So x - 3 = 5 or x - 3 = -5, which gives x = 8 or x = -2. Check: |8 - 3| = 5 and |-2 - 3| = |-5| = 5.

General rules for |x - a| = b:

- If b > 0, there are two solutions: x = a + b or x = a - b.
- If b = 0, there is only one solution: x = a.
- If b < 0, there is no solution, because a distance cannot be negative.

### Absolute value inequalities

Solve |x - 3| < 5. We are looking for numbers whose distance from 3 is less than 5. These numbers lie between -2 and 8, so -2 < x < 8, or (-2, 8) as an interval.

In algebra, write -5 < x - 3 < 5, then add 3 to all three parts.

Now take |x - 3| > 5. We are looking for numbers whose distance from 3 is greater than 5. These numbers lie outside, in two pieces: x < -2 or x > 8. In algebra, write x - 3 > 5 or x - 3 < -5.

In interval notation this is written (-∞, -2) ∪ (8, ∞). The symbol ∪ is read **union**, and it means that a number may lie in either of the two pieces.

> [!TIP]
> Summary for b > 0:
>
> - |x - a| < b means the same as a - b < x < a + b. The solution is one piece in the middle.
> - |x - a| > b means the same as x < a - b or x > a + b. The solution is two pieces on the outside.
> - For ≤ and ≥ the rules are the same, except that the endpoints are included (closed circles, square brackets).

### Thresholds in classification decisions

**Classification** is the task of choosing a category, for example deciding whether an email is spam or not. Many classification models produce a **score** between 0 and 1. Then the model decides: spam if score ≥ 0.5. The number 0.5 is called the **threshold**, and the decision is an inequality.

Suppose a simple rule calculates the score s = 0.1k + 0.2, where k is the number of times the word "free" appears in the email.

Assume k is at most 8, so that the score stays between 0 and 1. The spam condition s ≥ 0.5 becomes 0.1k + 0.2 ≥ 0.5. Subtract 0.2: 0.1k ≥ 0.3. Divide by 0.1: k ≥ 3.

So an email that contains the word "free" 3 times or more is marked as spam.

Absolute value appears here too. If the model's prediction is p and the true value is y, the size of the error is |p - y|.

We might call a prediction close enough if |p - y| ≤ 0.1. Real models are far more complicated, but the final decision is often still a comparison like this one.

## Worked examples

### Example 1: A two-step inequality

Solve 2x + 3 > 11, then write the answer in interval notation.

1. Subtract 3 from both sides. The sign stays the same because this is only a subtraction: 2x > 8.
2. Divide both sides by 2. The sign stays the same because 2 is positive: x > 4.
3. On the number line: open circle at 4, line to the right. Interval: (4, ∞).

Check: for x = 5, 2 × 5 + 3 = 13, and 13 > 11 is true. For x = 4, the result is 11, and 11 > 11 is false. So 4 is indeed not included, which agrees with the open circle.

### Example 2: Variables on both sides and dividing by a negative

Solve 5 - 3x ≥ 2x - 10.

```math
\begin{aligned}
5 - 3x &\ge 2x - 10 \\
5 - 5x &\ge -10 \\
-5x &\ge -15 \\
x &\le 3
\end{aligned}
```

Second line: subtract 2x from both sides. Third line: subtract 5 from both sides. Fourth line: divide by -5, so the sign ≥ flips to ≤. The solution set is (-∞, 3].

Check the boundary, x = 3: the left side is 5 - 9 = -4 and the right side is 6 - 10 = -4.

Because -4 ≥ -4 is true, 3 is included. Check x = 4: the left side is -7 and the right side is -2, and -7 ≥ -2 is false. This agrees.

### Example 3: A compound inequality

Solve -1 < 2x + 3 ≤ 7, then list all the solutions that are integers.

```math
\begin{aligned}
-1 &< 2x + 3 \le 7 \\
-4 &< 2x \le 4 \\
-2 &< x \le 2
\end{aligned}
```

Second line: subtract 3 from all three parts. Third line: divide all three parts by 2, and the signs stay the same because 2 is positive. Interval: (-2, 2], that is, an open circle at -2 and a closed circle at 2.

The integers that satisfy it are -1, 0, 1, and 2. The number -2 is not included because that end is open. Check x = 2: 2 × 2 + 3 = 7, and -1 < 7 ≤ 7 is true.

### Example 4: An absolute value inequality

Solve |2x - 1| ≤ 7.

The form "absolute value ≤ 7" means that the expression inside lies between -7 and 7, with the endpoints included.

```math
\begin{aligned}
-7 &\le 2x - 1 \le 7 \\
-6 &\le 2x \le 8 \\
-3 &\le x \le 4
\end{aligned}
```

Second line: add 1 to all three parts. Third line: divide all three parts by 2. Interval: [-3, 4].

Check the endpoints. For x = -3: |-6 - 1| = |-7| = 7, and 7 ≤ 7 is true. For x = 4: |8 - 1| = 7, also true.

For x = 5 (outside): |10 - 1| = 9, and 9 ≤ 7 is false. This agrees.

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

Solve 3x - 4 ≤ 5x + 6.

1. Subtract 5x from both sides: \_\_\_x - 4 ≤ 6.
2. Add 4 to both sides: -2x ≤ \_\_\_.
3. Divide both sides by -2. The sign ≤ changes to \_\_\_: x \_\_\_ -5.
4. Interval notation: \_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

In order: -2; 10; ≥; ≥; [-5, ∞). From 3x - 5x = -2x we get -2x - 4 ≤ 6, then -2x ≤ 10. Divide by -2 and flip the sign: x ≥ -5.

</details>

### Example B

Solve |x + 2| > 3.

1. The expression inside the absolute value must be greater than 3 or less than -3: x + 2 > 3 or x + 2 < \_\_\_.
2. Subtract 2 in the first part: x > \_\_\_.
3. Subtract 2 in the second part: x < \_\_\_.
4. Interval notation: (-∞, \_\_\_) ∪ (\_\_\_, ∞).
5. As a distance: |x + 2| is the distance from x to \_\_\_, and that distance must be greater than 3.

<details>
<summary>Answer: the blanks in Example B</summary>

In order: -3; 1; -5; -5 and 1; -2. From x + 2 > 3 we get x > 1, and from x + 2 < -3 we get x < -5. So the solution is (-∞, -5) ∪ (1, ∞), and |x + 2| = |x - (-2)| is the distance from x to -2.

</details>

## Common mistakes

**Forgetting to flip the sign when dividing by a negative number.**

❌ **Wrong:** going from -3x < 9 to x < -3. Dividing by -3 reverses the order of the numbers.

✅ **Correct:** x > -3. Test x = 0: -3 × 0 = 0 < 9 is true, and 0 is indeed greater than -3.

**Flipping the sign when dividing by a positive number.**

❌ **Wrong:** going from 2x < -6 to x > -3. The sign flips only when the number you multiply or divide by is negative, not because the right side is negative.

✅ **Correct:** divide by 2, so x < -3.

**Choosing the wrong bracket.**

❌ **Wrong:** writing x ≥ 2 as (2, ∞), or as [2, ∞]. The sign ≥ means that 2 is included, while ∞ is not a number and so cannot be included.

✅ **Correct:** [2, ∞).

**Finding only one solution of an absolute value equation.**

❌ **Wrong:** answering |x - 3| = 5 with x = 8 only. There are two numbers at distance 5 from 3, one on the right and one on the left.

✅ **Correct:** x = 8 or x = -2.

**Simply dropping the absolute value bars.**

❌ **Wrong:** answering |x| < 4 with x < 4. A number like -10 satisfies x < 4, yet |-10| = 10 is not less than 4.

✅ **Correct:** -4 < x < 4.

**Changing only the middle part of a compound inequality.**

❌ **Wrong:** going from -1 < 2x + 3 ≤ 7 to -1 < 2x ≤ 4. You must subtract 3 from all three parts.

✅ **Correct:** -4 < 2x ≤ 4, then -2 < x ≤ 2.

## Recall check

Write your answers without looking, and only then check them against the chapter above.

- What is the difference between an open circle and a closed circle on a number line, and which symbols use each one?
- Why does the ∞ side in interval notation always get a parenthesis?
- When must you flip the inequality sign? Explain why with the example 2 < 3.
- What does |x - a| mean when you look at it on a number line?
- How many solutions does |x - a| = b have if b > 0, if b = 0, and if b < 0?
- Is the solution of |x - a| < b one piece or two pieces? What about |x - a| > b?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Write in interval notation.

(a) x ≥ -2.  
(b) -1 < x < 4.

<details>
<summary>Answer 1</summary>

(a) [-2, ∞). The endpoint -2 is included, so it gets a square bracket.  
(b) (-1, 4). Neither endpoint is included.

</details>

**2.** Solve x - 7 < 3, then write the answer in interval notation.

<details>
<summary>Answer 2</summary>

x < 10, interval (-∞, 10). Add 7 to both sides.

</details>

**3.** Solve 3x + 2 ≥ 14, then write the answer in interval notation.

<details>
<summary>Answer 3</summary>

x ≥ 4, interval [4, ∞). Subtract 2: 3x ≥ 12. Divide by 3: x ≥ 4.

</details>

**4.** Calculate |-8| + |3 - 5|.

<details>
<summary>Answer 4</summary>

10\. |-8| = 8 and |3 - 5| = |-2| = 2. So 8 + 2 = 10.

</details>

### Medium

**5.** Solve -4x > 20.

<details>
<summary>Answer 5</summary>

x < -5. Divide both sides by -4 and flip the sign. Check x = -6: -4 × (-6) = 24 > 20 is true.

</details>

**6.** Solve 2(x - 1) ≤ 5x + 7.

<details>
<summary>Answer 6</summary>

x ≥ -3, interval [-3, ∞). Distribute: 2x - 2 ≤ 5x + 7. Subtract 5x and add 2: -3x ≤ 9. Divide by -3 and flip the sign: x ≥ -3.

</details>

**7.** Solve 1 ≤ 3x - 2 < 10, then write the answer in interval notation.

<details>
<summary>Answer 7</summary>

1 ≤ x < 4, interval [1, 4). Add 2 to all three parts: 3 ≤ 3x < 12. Divide all three by 3.

</details>

**8.** Solve |x - 4| = 6.

<details>
<summary>Answer 8</summary>

x = 10 or x = -2. x - 4 = 6 or x - 4 = -6. Check: |10 - 4| = 6 and |-2 - 4| = 6.

</details>

### Challenging

**9.** Solve |x - 1| ≤ 3, then write the answer in interval notation.

<details>
<summary>Answer 9</summary>

-2 ≤ x ≤ 4, interval [-2, 4]. Write -3 ≤ x - 1 ≤ 3, then add 1 to all three parts.

</details>

**10.** Solve |2x + 1| > 5.

<details>
<summary>Answer 10</summary>

x < -3 or x > 2, interval (-∞, -3) ∪ (2, ∞). First part: 2x + 1 > 5, so x > 2. Second part: 2x + 1 < -5, so 2x < -6 and x < -3.

</details>

**11.** Rina's final grade is the average of three tests, that is, the sum of the three scores divided by 3. The first two scores are 70 and 80. What is the lowest score on the third test that gives a final grade of at least 75?

<details>
<summary>Answer 11</summary>

At least 75. Let n = the score on the third test: (70 + 80 + n)/3 ≥ 75. Multiply by 3: 150 + n ≥ 225, so n ≥ 75.

</details>

**12.** Internet plan A has a fixed price of Rp60,000 per month. Plan B costs Rp20,000 per month plus Rp5,000 for every GB used. For how many GB per month is plan B cheaper than plan A?

<details>
<summary>Answer 12</summary>

Less than 8 GB. Let g = the number of GB: 20,000 + 5,000g < 60,000. Subtract 20,000: 5,000g < 40,000, so g < 8. At exactly 8 GB, both plans cost the same, Rp60,000.

</details>

### Mixed review

**13.** (Chapter 5) Solve 3(x + 2) = x + 14.

<details>
<summary>Answer 13</summary>

x = 4. Distribute: 3x + 6 = x + 14. Subtract x and 6: 2x = 8, so x = 4. Check: 3(4 + 2) = 18 and 4 + 14 = 18.

</details>

**14.** (Chapter 3) A bag priced at Rp120,000 has a 25% discount. What is the price after the discount?

<details>
<summary>Answer 14</summary>

Rp90,000. The 25% discount on 120,000 is 30,000. The final price is 120,000 - 30,000 = 90,000, or 75% × 120,000.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Elementary Algebra 2e, 2.7 Solve Linear Inequalities](https://openstax.org/books/elementary-algebra-2e/pages/2-7-solve-linear-inequalities)
- [Intermediate Algebra 2e, 2.7 Solve Absolute Value Inequalities](https://openstax.org/books/intermediate-algebra-2e/pages/2-7-solve-absolute-value-inequalities)
- [Precalculus 2e, 1.6 Absolute Value Functions](https://openstax.org/books/precalculus-2e/pages/1-6-absolute-value-functions)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 5](05-basic-algebra-and-linear-equations.md) · [All chapters](README.md) · [Chapter 7 →](07-quadratic-equations-and-inequalities.md)
