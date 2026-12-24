# Chapter 10. Functions and graphs

[← Chapter 9](09-polynomials.md) · [All chapters](README.md) · [Chapter 11 →](11-exponential-and-logarithmic-functions.md)

> [!NOTE]
> After this chapter, you can read and locate points in the coordinate plane, understand a function as an input-output rule, and find its domain and range. You can also analyze straight lines and parabolas without having to draw them, shift graphs, and work with compositions of functions and inverse functions.
>
> **Prerequisites:** Chapters 5 to 9, especially changing the subject of a formula (Chapter 5), interval notation (Chapter 6), quadratic equations (Chapter 7), and polynomials (Chapter 9).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [The coordinate plane](#the-coordinate-plane)
  - [A function as an input-output machine](#a-function-as-an-input-output-machine)
  - [Domain and range](#domain-and-range)
  - [Tables of values and graphs](#tables-of-values-and-graphs)
  - [Linear functions and slope](#linear-functions-and-slope)
  - [Quadratic functions and parabolas](#quadratic-functions-and-parabolas)
  - [Shifting graphs](#shifting-graphs)
  - [Composition of functions](#composition-of-functions)
  - [Inverse functions](#inverse-functions)
- [Worked examples](#worked-examples)
  - [Example 1: Function values and domain](#example-1-function-values-and-domain)
  - [Example 2: The equation of a line through two points](#example-2-the-equation-of-a-line-through-two-points)
  - [Example 3: The parabola f(x) = x² - 5x + 6](#example-3-the-parabola-fx--x²---5x--6)
  - [Example 4: Composition and inverse](#example-4-composition-and-inverse)
- [Partially worked examples](#partially-worked-examples)
  - [Example A: A line through two points](#example-a-a-line-through-two-points)
  - [Example B: A parabola](#example-b-a-parabola)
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

Many everyday things are functions. The fare of a motorcycle taxi depends on the distance, an electricity bill depends on how much you use, and the height of a thrown ball depends on time. Whenever one quantity is determined by another, we are using a function.

In machine learning, a **model** is basically a function: data goes in, a prediction comes out. The simplest model, linear regression, has the form y = mx + c, which you will learn in this chapter.

A neural network is built from many functions that run one after another, and that is a composition of functions.

The domain also has a practical meaning: in Python, dividing by zero raises an error called ZeroDivisionError. Chapter 11 will cover exponential and logarithmic functions using the tools from this chapter.

## Core concepts

### The coordinate plane

The **coordinate plane** is formed by two number lines that cross at a right angle. The horizontal line is called the **x-axis**, and the vertical line is called the **y-axis**. The point where they cross is called the **origin**, written (0, 0).

Every point is written as an ordered pair (x, y). The first number tells you how many steps to go right (positive) or left (negative) from the origin.

The second number tells you how many steps to go up (positive) or down (negative). The point (3, 2) means 3 steps right and then 2 steps up. The order matters: (2, 3) is a different point.

Coordinates can also be decimals. The comma then separates x from y, and the point is the decimal point. For example, (2.5, -0.25) means x = 2.5 and y = -0.25.

The two axes divide the plane into four **quadrants**, numbered counterclockwise starting from the upper right.

| Quadrant | Position | Sign of x | Sign of y | Example point |
|---|---|---|---|---|
| I | upper right | + | + | (3, 2) |
| II | upper left | - | + | (-3, 2) |
| III | lower left | - | - | (-3, -2) |
| IV | lower right | + | - | (3, -2) |

A point that lies exactly on one of the axes, such as (0, 5) or (-4, 0), does not belong to any quadrant.

![Figure 10.1](images/ch10-coordinate-plane.png)

*Figure 10.1. The four quadrants, with one example point in each.*

### A function as an input-output machine

Imagine a machine. You put in a number, the machine processes it with a fixed rule, and out comes another number. That is a **function**: a rule that pairs every input with **exactly one** output.

Functions are usually named with a letter, such as f. The notation **f(x)** is read "f of x" and means the output of the function f for the input x. It is not f multiplied by x.

For example, f(x) = 2x + 3 means "multiply the input by 2, then add 3". The variable can have another name, such as h(t), where t stands for time.

To **evaluate a function**, replace every x with the input. Use parentheses to keep negative signs safe, as in Chapter 5.

- f(4) = 2(4) + 3 = 11.
- f(-1) = 2(-1) + 3 = 1.
- f(0) = 2(0) + 3 = 3.

Two inputs may give the same output. For example, g(x) = x² gives g(2) = 4 and g(-2) = 4. What is not allowed is one input giving two outputs.

The rule "pair x with a number whose square is x" is not a function, because the input 4 is paired with 2 and also with -2.

### Domain and range

The **domain** is the set of all inputs that are allowed. The **range** is the set of all outputs that can appear. In this chapter we use only real numbers, so there are two things to avoid.

- **Division by zero.** For f(x) = 1/(x - 2), the input x = 2 makes the denominator 0. So the domain is all real numbers except 2, written x ≠ 2.
- **The square root of a negative number.** For g(x) = √(x - 3), the expression under the root must not be negative. The condition is x - 3 ≥ 0, so x ≥ 3. In interval notation (Chapter 6), the domain is [3, ∞).

The range of g(x) = √(x - 3) is y ≥ 0, because a square root is never negative.

As another example, h(x) = x² has all real numbers as its domain, but its range is y ≥ 0, because the square of any number is not negative.

The domain of a polynomial (Chapter 9) is always all real numbers, because it uses only multiplication, addition, and subtraction.

### Tables of values and graphs

We often write y = f(x), so y is the output. The **graph** of a function is the collection of all points (x, y) with y = f(x). To picture it, we make a **table of values**.

1. Choose some values of x, for example -2 to 2.
2. Compute f(x) for each value.
3. Mark each pair (x, f(x)) as a point.
4. Connect the points with a smooth line or curve.

For f(x) = 2x - 1, the table of values is as follows.

| x | -2 | -1 | 0 | 1 | 2 |
|---|---|---|---|---|---|
| f(x) | -5 | -3 | -1 | 1 | 3 |

Every time x goes up by 1, the value of f(x) goes up steadily by 2. The points lie on one straight line that rises from the lower left to the upper right. The line crosses the y-axis at (0, -1).

The **vertical line test** is a way to check whether a graph is the graph of a function. Imagine a vertical line sliding from left to right.

If any vertical line crosses the graph at two or more points, the graph is not a function.

An example is the curve x = y², the collection of points whose x equals the square of y. This curve contains the points (4, 2) and (4, -2). The vertical line x = 4 crosses it twice, so one input has two outputs.

### Linear functions and slope

A **linear function** has the form f(x) = mx + c, and its graph is a straight line. The number m is called the **slope** (how steep the line is).

The slope tells you how much y changes each time x goes up by 1. For two points (x₁, y₁) and (x₂, y₂) on the line:

```math
m = \frac{y_2 - y_1}{x_2 - x_1}
```

Example: the line through (1, 3) and (3, 7) has slope (7 - 3)/(3 - 1) = 4/2 = 2. The sign of the slope means:

- m > 0: the line rises from left to right.
- m < 0: the line falls from left to right.
- m = 0: the line is horizontal, for example y = 4.

The number c is the **y-intercept**, because f(0) = c. So the line crosses the y-axis at (0, c). You find the **x-intercept** by solving f(x) = 0.

For y = 2x - 6, we solve 2x - 6 = 0 and get x = 3, so the intercept is (3, 0).

You find the **equation of a line through two points** in two steps. First, compute m with the formula above. Second, substitute one of the points into y = mx + c to find c.

For the points (1, 3) and (3, 7) with m = 2: 3 = 2(1) + c, so c = 1. The equation is y = 2x + 1. Check the second point: 2(3) + 1 = 7. Correct.

![Figure 10.2](images/ch10-line-slope.png)

*Figure 10.2. The line y = 2x + 1. From (1, 3) to (3, 7), x goes up by 2 and y goes up by 4, so the slope is 2.*

Two lines are **parallel** if they have the same slope, for example y = 2x + 1 and y = 2x - 5. In Chapter 8 you saw that parallel lines never meet.

Two lines are **perpendicular** (they cross at a right angle) if the product of their slopes is -1, that is, m₁ × m₂ = -1. For example, slopes 2 and -1/2, because 2 × (-1/2) = -1.

A vertical line such as x = 3 has no slope, because x₂ - x₁ = 0 and we cannot divide by zero. A vertical line also fails the vertical line test, so it is not a function.

A horizontal line and a vertical line are perpendicular to each other, even though the rule m₁ × m₂ = -1 cannot be used for this pair.

### Quadratic functions and parabolas

A **quadratic function** has the form f(x) = ax² + bx + c with a ≠ 0. Its graph is called a **parabola**. Let's look at f(x) = x² - 2x - 3.

| x | -2 | -1 | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| f(x) | 5 | 0 | -3 | -4 | -3 | 0 | 5 |

From the left, the value of f(x) falls to -4 at x = 1, then rises again. The shape is like the letter U. Notice the mirror pattern around x = 1: f(0) = f(2) = -3, f(-1) = f(3) = 0, and f(-2) = f(4) = 5.

Important features of a parabola:

- **Direction.** If a > 0, the parabola opens upward (a U shape) and has a lowest point. If a < 0, the parabola opens downward (an upside-down U) and has a highest point.
- **The y-intercept** is (0, c). Here it is (0, -3).
- **The x-intercepts** are the roots of f(x) = 0, found with the methods from Chapter 7. Here x² - 2x - 3 = (x + 1)(x - 3), so the intercepts are (-1, 0) and (3, 0). If the discriminant is negative, the parabola does not cross the x-axis.
- **The axis of symmetry** is the vertical line that splits the parabola into two halves that mirror each other.
- **The vertex** is the lowest or highest point, and it always lies on the axis of symmetry.

The formulas for the axis of symmetry and the vertex are as follows.

```math
x = -\frac{b}{2a}, \qquad \text{vertex} = \left(-\frac{b}{2a},\; f\!\left(-\frac{b}{2a}\right)\right)
```

For f(x) = x² - 2x - 3, we have a = 1 and b = -2, so x = -(-2)/(2 × 1) = 1.

The vertex is (1, f(1)) = (1, -4). The formula makes sense: the axis of symmetry is exactly halfway between the two roots, and (-1 + 3)/2 = 1.

Completing the square (Chapter 7) shows the reason: x² - 2x - 3 = (x - 1)² - 4.

The part (x - 1)² is never negative, and it equals 0 only at x = 1. So the smallest value of f(x) is -4. The range of this function is y ≥ -4.

![Figure 10.3](images/ch10-parabola.png)

*Figure 10.3. The parabola f(x) = x² - 2x - 3 with its intercepts, axis of symmetry, and vertex.*

### Shifting graphs

From one familiar graph, we can make new graphs by shifting it. Take f(x) = x², and compare it with g(x) = x² + 3 and p(x) = (x - 2)².

| x | -1 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| f(x) = x² | 1 | 0 | 1 | 4 | 9 |
| g(x) = x² + 3 | 4 | 3 | 4 | 7 | 12 |
| p(x) = (x - 2)² | 9 | 4 | 1 | 0 | 1 |

- **f(x) + k** shifts the graph k units up (down if k is negative). Every value of g is exactly 3 more than the value of f. The vertex of g moves from (0, 0) to (0, 3).
- **f(x - h)** shifts the graph h units to the right (to the left if h is negative). The lowest value of p(x), which is 0, now appears at x = 2. So the vertex moves to (2, 0).

The direction of f(x - h) often feels backward. Take p(x) = (x - 2)² as an example.

To get the output that used to appear at x = 0, you now need x - 2 = 0, which means x = 2. So the graph of (x - h)² + k is the parabola x² with its vertex moved to (h, k).

### Composition of functions

**Composition of functions** means running two machines one after the other: the output of the first machine becomes the input of the second. The notation (f ∘ g)(x) is read "f composed with g of x" and means f(g(x)). The machine g runs first, then f.

Take f(x) = 2x + 1 and g(x) = x².

- (f ∘ g)(x) = f(x²) = 2x² + 1.
- (g ∘ f)(x) = g(2x + 1) = (2x + 1)² = 4x² + 4x + 1.

The results are different, so the order matters. With numbers: (f ∘ g)(3) = f(9) = 19, but (g ∘ f)(3) = g(7) = 49.

### Inverse functions

The **inverse function** f⁻¹ is the machine that undoes the work of f. For example, f(x) = 2x + 3 turns 4 into 11. Then f⁻¹ turns 11 back into 4. The ⁻¹ here is not a negative exponent from Chapter 4, so f⁻¹(x) is not the same as 1/f(x).

How to find an inverse:

1. Write y = f(x).
2. Solve that equation for x (change the subject of the formula, as in Chapter 5).
3. Swap the variable names: write the result as f⁻¹(x).

For f(x) = 2x + 3: y = 2x + 3, so 2x = y - 3 and x = (y - 3)/2. Then f⁻¹(x) = (x - 3)/2. Check: f(4) = 11, and f⁻¹(11) = 8/2 = 4.

You get the table of values of the inverse by swapping the x and y rows. The function f passes through (0, 3), (1, 5), and (2, 7). So f⁻¹ passes through (3, 0), (5, 1), and (7, 2).

The graph of the inverse is the mirror image of the graph of f across the line y = x, the slanted line through (0, 0), (1, 1), and (2, 2).

Not every function has an inverse. The function g(x) = x² gives g(2) = g(-2) = 4. An inverse machine cannot know whether 4 should go back to 2 or to -2.

A function has an inverse only if every output comes from exactly one input. Such a function is called a **one-to-one function**. If the domain of x² is restricted to x ≥ 0, its inverse is √x.

## Worked examples

### Example 1: Function values and domain

Let f(x) = √(x + 4) and g(x) = 6/(x - 1). Compute f(5), f(-4), g(4), and g(-2). Then find the domain of both functions.

Step 1, values of f: f(5) = √9 = 3 and f(-4) = √0 = 0.

Step 2, values of g: g(4) = 6/3 = 2 and g(-2) = 6/(-3) = -2.

Step 3, domain of f: the expression under the root must not be negative, so x + 4 ≥ 0, which means x ≥ -4 or [-4, ∞). The range of f is y ≥ 0.

Step 4, domain of g: the denominator must not be zero, so x - 1 ≠ 0, which means x ≠ 1.

### Example 2: The equation of a line through two points

Find the equation of the line through (-1, 5) and (2, -1), its intercepts with both axes, and the slope of a line perpendicular to it.

Step 1, the slope:

```math
m = \frac{-1 - 5}{2 - (-1)} = \frac{-6}{3} = -2
```

Step 2, find c with the point (-1, 5): 5 = -2(-1) + c = 2 + c, so c = 3. The equation is y = -2x + 3.

Step 3, the intercepts. The y-axis: (0, 3). The x-axis: -2x + 3 = 0, so x = 1.5 and the intercept is (1.5, 0).

Step 4, the perpendicular slope: m₂ = -1/(-2) = 1/2, because (-2) × (1/2) = -1.

This line falls from the upper left to the lower right. Check the second point: -2(2) + 3 = -1. Correct.

### Example 3: The parabola f(x) = x² - 5x + 6

Find the direction, the intercepts, the axis of symmetry, the vertex, and the range of f(x) = x² - 5x + 6.

Step 1, direction: a = 1 > 0, so the parabola opens upward (a U shape).

Step 2, y-intercept: (0, 6).

Step 3, x-intercepts: solve x² - 5x + 6 = (x - 2)(x - 3) = 0. This gives x = 2 or x = 3, so the points are (2, 0) and (3, 0).

Step 4, axis of symmetry and vertex with b = -5:

```math
\begin{aligned}
x &= -\frac{-5}{2 \cdot 1} = 2.5 \\
f(2.5) &= 6.25 - 12.5 + 6 = -0.25
\end{aligned}
```

The vertex is (2.5, -0.25), and the range is y ≥ -0.25. The axis of symmetry x = 2.5 is indeed exactly halfway between the roots 2 and 3.

The following table of values shows the mirror pattern.

| x | 0 | 1 | 2 | 2.5 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|---|
| f(x) | 6 | 2 | 0 | -0.25 | 0 | 2 | 6 |

Here is the picture: from the left, the curve drops steeply from (0, 6) and crosses the x-axis at (2, 0). The curve reaches its shallow bottom at (2.5, -0.25), then rises again through (3, 0) up to (5, 6).

Check by completing the square: (x - 2.5)² - 0.25 = x² - 5x + 6.25 - 0.25 = x² - 5x + 6.

### Example 4: Composition and inverse

Let f(x) = 3x - 2 and g(x) = x² + 1. Find (f ∘ g)(x), (g ∘ f)(x), and f⁻¹(x).

Step 1: (f ∘ g)(x) = f(x² + 1) = 3(x² + 1) - 2 = 3x² + 1.

Step 2: (g ∘ f)(x) = g(3x - 2) = (3x - 2)² + 1. Expand with the identity (a - b)² from Chapter 9: 9x² - 12x + 4 + 1 = 9x² - 12x + 5.

Step 3: write y = 3x - 2. Then 3x = y + 2 and x = (y + 2)/3. So f⁻¹(x) = (x + 2)/3.

Check: f⁻¹(7) = 9/3 = 3, and f(3) = 9 - 2 = 7. The inverse does undo f.

## Partially worked examples

### Example A: A line through two points

Find the equation of the line through (1, -1) and (4, 5).

Slope: m = (5 - (-1))/(4 - 1) = \_\_\_/3 = \_\_\_.

Find c with the point (1, -1): -1 = \_\_\_ × 1 + c, so c = \_\_\_. The equation is y = \_\_\_.

The x-intercept: solve \_\_\_ = 0, so the point is (\_\_\_, 0). The slope of a line perpendicular to it: \_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

m = 6/3 = 2. Then -1 = 2 × 1 + c, so c = -3, and the equation is y = 2x - 3. Solve 2x - 3 = 0, so the x-intercept is (1.5, 0). The slope of a perpendicular line: -1/2.

</details>

### Example B: A parabola

Analyze f(x) = x² + 4x - 5.

The y-intercept: (0, \_\_\_).

The x-intercepts: x² + 4x - 5 = (x + 5)(\_\_\_) = 0, so x = \_\_\_ or x = \_\_\_.

Axis of symmetry: x = -4/(2 × 1) = \_\_\_. Vertex: f(\_\_\_) = 4 - 8 - 5 = \_\_\_, so the vertex is (\_\_\_, \_\_\_). Because a = 1 > 0, this vertex is the \_\_\_ point, and the range is y ≥ \_\_\_.

<details>
<summary>Answer: the blanks in Example B</summary>

The y-intercept is (0, -5). The factors are (x + 5)(x - 1), so x = -5 or x = 1. Axis of symmetry x = -2.

At the vertex, f(-2) = -9, so the vertex is (-2, -9). This vertex is the lowest point, and the range is y ≥ -9.

</details>

## Common mistakes

**Reading f(x) as f times x.**

❌ **Wrong:** from f(x) = 2x + 3, thinking that f(4) = f × 4. The notation f(x) is the name of the output, not a multiplication.

✅ **Correct:** f(4) = 2(4) + 3 = 11.

**Turning the slope upside down, or using an inconsistent order.**

Wrong for (1, 3) and (3, 7): computing (3 - 1)/(7 - 3) = 1/2. Also wrong: (7 - 3)/(1 - 3) = -2.

The slope is the change in y divided by the change in x, with the points in the same order on the top and on the bottom.

✅ **Correct:** (7 - 3)/(3 - 1) = 2.

**Shifting f(x - h) in the wrong direction.**

❌ **Wrong:** thinking that (x - 2)² is x² shifted 2 to the left. The table of values shows that its lowest value appears at x = 2.

✅ **Correct:** (x - 2)² is x² shifted 2 to the right, with vertex (2, 0).

**Thinking that f⁻¹(x) = 1/f(x).**

❌ **Wrong:** for f(x) = 2x + 3, writing f⁻¹(x) = 1/(2x + 3). The ⁻¹ on the name of a function means the inverse function, not the reciprocal of a number.

✅ **Correct:** f⁻¹(x) = (x - 3)/2. Check: f⁻¹(11) = 4.

**Reversing the order of a composition.**

❌ **Wrong:** with f(x) = 2x + 1 and g(x) = x², writing (f ∘ g)(x) = (2x + 1)². That is (g ∘ f)(x). In f(g(x)), the machine g runs first.

✅ **Correct:** (f ∘ g)(x) = 2x² + 1.

**Forgetting to check the domain.**

❌ **Wrong:** evaluating f(x) = √(x - 3) at x = 1 and treating √(-2) as a real number. The value x = 1 is outside the domain [3, ∞).

✅ **Correct:** f(1) is undefined in the real numbers.

## Recall check

Write your answers without looking back. Only when you are finished, check them against the Core concepts section.

- What condition must a rule meet to be called a function, and how does the vertical line test check it?
- Which two things limit the domain of a function in the real numbers?
- Write the formula for the slope of a line through two points, and the slope conditions for parallel and perpendicular lines.
- What decides the direction in which a parabola opens, and what is the formula for its axis of symmetry?
- Which way does the graph shift for f(x) + k and for f(x - h)?
- What does (f ∘ g)(x) mean, and what are the three steps for finding an inverse function?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Describe where the points A(3, -2), B(-4, -1), C(-2, 5), and D(0, 6) lie: in which quadrant, or on which axis.

<details>
<summary>Answer 1</summary>

A is in quadrant IV, B is in quadrant III, C is in quadrant II, and D is on the y-axis (not in any quadrant). A: x positive, y negative. B: both negative. C: x negative, y positive. D: x = 0.

</details>

**2.** Let f(x) = 3x² - 2x + 1. Compute f(2), f(-1), and f(0).

<details>
<summary>Answer 2</summary>

f(2) = 9, f(-1) = 6, f(0) = 1. Compute: 3(4) - 4 + 1 = 9, then 3(1) + 2 + 1 = 6, then 0 - 0 + 1 = 1.

</details>

**3.** Find the slope of the line through (2, 3) and (6, 11). Does the line rise or fall?

<details>
<summary>Answer 3</summary>

Slope 2, the line rises. m = (11 - 3)/(6 - 2) = 8/4 = 2, and 2 > 0.

</details>

**4.** For the line y = -3x + 6, find the slope, the y-intercept, and the x-intercept.

<details>
<summary>Answer 4</summary>

Slope -3, y-intercept (0, 6), x-intercept (2, 0). For the x-intercept, solve -3x + 6 = 0, which gives x = 2.

</details>

### Medium

**5.** Find the domain of (a) f(x) = 5/(x + 2), (b) g(x) = √(6 - 2x), and (c) h(x) = x² - 1. Also find the range of g.

<details>
<summary>Answer 5</summary>

(a) x ≠ -2.

(b) x ≤ 3, or (-∞, 3].

(c) All real numbers. The range of g is y ≥ 0. For (a), the denominator x + 2 must not be 0. For (b), 6 - 2x ≥ 0, so 2x ≤ 6. For (c), a polynomial has no restrictions.

</details>

**6.** Find the equation of the line through (-2, -1) and (2, 7).

<details>
<summary>Answer 6</summary>

y = 2x + 3. The slope is m = (7 - (-1))/(2 - (-2)) = 8/4 = 2. From the point (-2, -1): -1 = -4 + c, so c = 3.

</details>

**7.** Consider the line y = 4x - 1.

(a) Find the equation of the line that is parallel to it and passes through (1, 2).  
(b) Find the equation of the line that is perpendicular to it and passes through (0, 5).

<details>
<summary>Answer 7</summary>

(a) y = 4x - 2.

(b) y = -(1/4)x + 5. For (a), the slope is the same, 4, and then 2 = 4 + c gives c = -2. For (b), the slope is -1/4 because 4 × (-1/4) = -1, and the point (0, 5) gives c = 5.

</details>

**8.** For f(x) = x² - 6x + 8, find the x-intercepts, the y-intercept, the axis of symmetry, the vertex, and the range.

<details>
<summary>Answer 8</summary>

The x-intercepts are (2, 0) and (4, 0). The y-intercept is (0, 8). Axis of symmetry x = 3, vertex (3, -1), range y ≥ -1.

Factor: (x - 2)(x - 4). The axis of symmetry is x = 6/2 = 3, and f(3) = 9 - 18 + 8 = -1.

</details>

### Challenging

**9.** A ball is thrown upward. Its height after t seconds is h(t) = -5t² + 20t meters.

(a) When does the ball reach its highest point, and how high is it then?  
(b) After how many seconds does the ball return to the ground?

<details>
<summary>Answer 9</summary>

(a) At t = 2 seconds, at a height of 20 meters.

(b) After 4 seconds. The vertex is at t = -20/(2 × (-5)) = 2, and h(2) = -20 + 40 = 20. For (b), -5t² + 20t = -5t(t - 4) = 0 gives t = 0 (when it is thrown) or t = 4.

</details>

**10.** The graph of f(x) = x² is shifted 3 units to the right and 2 units down, giving the graph of g. Write g(x) in the form (x - h)² + k and in standard form, then find its vertex.

<details>
<summary>Answer 10</summary>

g(x) = (x - 3)² - 2 = x² - 6x + 7, with vertex (3, -2). Shifting right by 3 means replacing x with x - 3, and shifting down by 2 means subtracting 2. Expand: x² - 6x + 9 - 2.

</details>

**11.** Let f(x) = x - 3 and g(x) = 2x². Find (f ∘ g)(x) and (g ∘ f)(x) in standard form, then compute (f ∘ g)(2) and (g ∘ f)(2).

<details>
<summary>Answer 11</summary>

(f ∘ g)(x) = 2x² - 3 and (g ∘ f)(x) = 2x² - 12x + 18. The values are (f ∘ g)(2) = 5 and (g ∘ f)(2) = 2.

For (g ∘ f), 2(x - 3)² = 2(x² - 6x + 9). Check with numbers: f(g(2)) = f(8) = 5 and g(f(2)) = g(-1) = 2.

</details>

**12.** The fare of an app-based motorcycle taxi is f(x) = 2,500x + 5,000 rupiah for a trip of x km.

(a) How much does a trip of 8 km cost?  
(b) Find f⁻¹(x).  
(c) Dimas pays Rp30,000 (Rp is the Indonesian rupiah). How many km is the trip?

<details>
<summary>Answer 12</summary>

(a) Rp25,000.

(b) f⁻¹(x) = (x - 5,000)/2,500.

(c) 10 km. For (a), 2,500 × 8 + 5,000 = 25,000. For (b), y = 2,500x + 5,000 gives x = (y - 5,000)/2,500. For (c), (30,000 - 5,000)/2,500 = 10.

</details>

### Mixed review

**13.** (Chapter 9) Without dividing, find the remainder when x³ - 4x + 7 is divided by x + 2.

<details>
<summary>Answer 13</summary>

The remainder is 7. Use the remainder theorem with k = -2: (-2)³ - 4(-2) + 7 = -8 + 8 + 7 = 7.

</details>

**14.** (Chapter 3) A pair of shoes that costs Rp200,000 is discounted by 20%, then discounted again by 10% of the price after the first discount. What is the final price?

<details>
<summary>Answer 14</summary>

Rp144,000. After the 20% discount: 80% × 200,000 = 160,000. After the 10% discount: 90% × 160,000 = 144,000.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Precalculus 2e, 1.1 Functions and Function Notation](https://openstax.org/books/precalculus-2e/pages/1-1-functions-and-function-notation)
- [Precalculus 2e, 2.1 Linear Functions](https://openstax.org/books/precalculus-2e/pages/2-1-linear-functions)
- [Precalculus 2e, 3.2 Quadratic Functions](https://openstax.org/books/precalculus-2e/pages/3-2-quadratic-functions)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 9](09-polynomials.md) · [All chapters](README.md) · [Chapter 11 →](11-exponential-and-logarithmic-functions.md)
