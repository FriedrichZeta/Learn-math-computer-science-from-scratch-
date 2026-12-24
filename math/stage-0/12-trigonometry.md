# Chapter 12. Trigonometry

[← Chapter 11](11-exponential-and-logarithmic-functions.md) · [All chapters](README.md) · [Chapter 13 →](13-sequences-and-series.md)

> [!NOTE]
> After this chapter, you can measure angles in degrees and radians, use the Pythagorean theorem, and compute sin, cos, and tan from a right triangle. You will also understand the unit circle and use it to compute sin and cos for angles in all four quadrants.
>
> Finally, you will read their graphs and get to know the law of sines and the law of cosines.
>
> **Prerequisites:** Chapter 4 (roots and rationalizing the denominator), Chapter 5 (linear equations), Chapter 6 (absolute value), and Chapter 10 (the coordinate plane, graphs, and shifting graphs).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Angles and degrees](#angles-and-degrees)
  - [Radians](#radians)
  - [The Pythagorean theorem](#the-pythagorean-theorem)
  - [Opposite, adjacent, and hypotenuse](#opposite-adjacent-and-hypotenuse)
  - [Special angles from two triangles](#special-angles-from-two-triangles)
  - [The unit circle](#the-unit-circle)
  - [Signs in the four quadrants](#signs-in-the-four-quadrants)
  - [Related angles](#related-angles)
  - [Two basic identities](#two-basic-identities)
  - [Graphs of sin and cos](#graphs-of-sin-and-cos)
  - [The law of sines and the law of cosines (a quick look)](#the-law-of-sines-and-the-law-of-cosines-a-quick-look)
- [Worked examples](#worked-examples)
  - [Example 1: The 3-4-5 triangle](#example-1-the-3-4-5-triangle)
  - [Example 2: The height of the top of a ladder](#example-2-the-height-of-the-top-of-a-ladder)
  - [Example 3: Angles in other quadrants](#example-3-angles-in-other-quadrants)
  - [Example 4: Using an identity and the quadrant sign](#example-4-using-an-identity-and-the-quadrant-sign)
- [Partially worked examples](#partially-worked-examples)
  - [Example A: The angle 135°](#example-a-the-angle-135)
  - [Example B: The 5-12-13 triangle](#example-b-the-5-12-13-triangle)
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

**Trigonometry** is the study of the relationship between the angles and the side lengths of a triangle.

With it, you can calculate how high the top of a leaning ladder is, or the distance between two places that you cannot measure directly.

The functions sin and cos also describe anything that repeats, such as the turning of a wheel, sound waves, and seasonal patterns.

In programming, sin and cos are used to rotate images or objects on the screen. In machine learning, the most important connection is **cosine similarity** in Chapter 14, a way to measure how similar two lists of numbers are, using the cos of the angle between them.

Some language models also use sin and cos waves to mark the order of words. This chapter gives you the foundation for all of that, not yet the direct applications.

## Core concepts

### Angles and degrees

An **angle** is the size of the opening between two lines that meet at a point. That meeting point is called the **vertex** of the angle. The most familiar unit for angles is the **degree** (°), where one full turn equals 360°.

- A quarter turn is 90° and is called a **right angle**.
- A half turn is 180° and is called a **straight angle**.
- An angle between 0° and 90° is called an **acute angle**. An angle between 90° and 180° is called an **obtuse angle**.

We will use one fact often: the three angles inside a triangle always add up to 180°.

### Radians

Advanced mathematics and Python measure angles in **radians**. To understand them, we first need to know a little about circles.

The **radius** (r) is the distance from the center of a circle to its edge. The **diameter** is twice the radius.

The **circumference** of a circle is the length of its edge, which is 2πr. The number π ≈ 3.14159 is the circumference divided by the diameter, and its value is the same for every circle.

Now take a circle with radius 1. The size of an angle in radians is the length of the **arc** (a piece of the edge of the circle) that the angle spans when its vertex is at the center.

One full turn spans the whole circumference, which is 2π × 1 = 2π. So we have the following relationship.

```math
360^\circ = 2\pi \text{ radians} \qquad\text{so}\qquad 180^\circ = \pi \text{ radians}
```

This gives us two conversion formulas.

```math
\text{radians} = \text{degrees} \times \frac{\pi}{180} \qquad\qquad \text{degrees} = \text{radians} \times \frac{180}{\pi}
```

| Degrees | 30° | 45° | 60° | 90° | 180° | 270° | 360° |
|---|---|---|---|---|---|---|---|
| Radians | π/6 | π/4 | π/3 | π/2 | π | 3π/2 | 2π |

One radian is about 57.3°. The functions `math.sin` and `math.cos` in Python take radians, so an angle in degrees must first be converted with `math.radians`.

### The Pythagorean theorem

A **right triangle** is a triangle with one angle of 90°. The side across from the right angle is called the **hypotenuse**, and it is always the longest side. The other two sides are called the **legs**; together they form the right angle.

The **Pythagorean theorem** states the following relationship, where a and b are the legs and c is the hypotenuse.

```math
a^2 + b^2 = c^2
```

The most famous example is the 3-4-5 triangle: 3² + 4² = 9 + 16 = 25 = 5². Another example: legs 1 and 1 give a hypotenuse of √2, because 1² + 1² = 2.

To find a leg, subtract. If c = 10 and a = 6, then b² = 100 - 36 = 64, so b = 8.

### Opposite, adjacent, and hypotenuse

Take a triangle ABC with its right angle at C. Picture A at the lower left, C at the lower right, and B directly above C. So AC is the horizontal base, BC is the vertical side, and AB is the hypotenuse.

We look at the angle at point A and name it θ (read "theta").

| Side | Length | Role with respect to the angle θ at A |
|---|---|---|
| BC | 3 | **opposite side**: across from θ, does not touch point A |
| AC | 4 | **adjacent side**: touches point A, but is not the hypotenuse |
| AB | 5 | **hypotenuse**: across from the right angle at C |

The three basic trigonometric ratios are sine (sin), cosine (cos), and tangent (tan).

```math
\sin\theta = \frac{\text{opposite}}{\text{hypotenuse}} \qquad \cos\theta = \frac{\text{adjacent}}{\text{hypotenuse}} \qquad \tan\theta = \frac{\text{opposite}}{\text{adjacent}}
```

Many students memorize this as "SOH-CAH-TOA": Sine is Opposite over Hypotenuse, Cosine is Adjacent over Hypotenuse, Tangent is Opposite over Adjacent. For this triangle, sin θ = 3/5, cos θ = 4/5, and tan θ = 3/4.

These ratios depend only on the size of the angle, not on the size of the triangle. A 6-8-10 triangle has the same shape, and sin θ = 6/10 = 3/5 stays the same.

The roles of the sides change if you look at a different angle. Seen from the angle at B, the opposite side is AC = 4 and the adjacent side is BC = 3. So sin B = 4/5 and tan B = 4/3.

![Figure 12.1](images/ch12-triangle.png)

*Figure 12.1. A 3-4-5 triangle with the angle θ at A.*

### Special angles from two triangles

You can work out the values of sin, cos, and tan for 30°, 45°, and 60° without a calculator.

**The 45-45-90 triangle.** Take a right triangle whose two legs have the same length, 1. Because the two legs are equal, the two acute angles are also equal. They add up to 180° - 90° = 90°, so each one is 45°. The hypotenuse is √2 by the Pythagorean theorem.

So sin 45° = 1/√2 = √2/2 (after rationalizing the denominator, Chapter 4). In the same way, cos 45° = √2/2, and tan 45° = 1/1 = 1.

**The 30-60-90 triangle.** Start with an **equilateral triangle** with side length 2. All its sides are equal and all its angles are 60°. Draw a perpendicular line from the top corner to the middle of the base.

The result is a right triangle with hypotenuse 2, base 1 (half of 2), and height √(2² - 1²) = √3. The angle at the top is split in half into 30°, while the angle at the base is still 60°.

| Angle | Opposite side | Adjacent side | Hypotenuse |
|---|---|---|---|
| 30° | 1 | √3 | 2 |
| 60° | √3 | 1 | 2 |

From this table: sin 30° = 1/2, cos 30° = √3/2, and tan 30° = 1/√3 = √3/3. Then sin 60° = √3/2, cos 60° = 1/2, and tan 60° = √3.

The values for 0° and 90° will come up in the subsection on the unit circle. Here is the complete table you need to memorize.

| θ | 0° | 30° | 45° | 60° | 90° |
|---|---|---|---|---|---|
| sin θ | 0 | 1/2 | √2/2 | √3/2 | 1 |
| cos θ | 1 | √3/2 | √2/2 | 1/2 | 0 |
| tan θ | 0 | √3/3 | 1 | √3 | undefined |

The pattern in the sin row is easy to remember: √0/2, √1/2, √2/2, √3/2, √4/2. The cos row is the sin row in reverse order. The reason tan 90° is undefined is explained in the subsection on identities.

### The unit circle

Apart from its right angle, a right triangle contains only acute angles. For angles such as 150° or 300°, we need a broader method: the unit circle.

The **unit circle** is the circle with radius 1 and its center at the point (0, 0). The angle θ is measured from the positive x-axis, turning **counterclockwise**. The line from the center at angle θ meets the circle at one point P, and we define its coordinates as follows.

```math
P = (\cos\theta,\ \sin\theta)
```

Why does this agree with the definition from triangles? Write P = (x, y).

For an acute angle, draw a vertical line from P to the x-axis. This forms a right triangle with hypotenuse 1, adjacent side x, and opposite side y. So cos θ = x/1 = x and sin θ = y/1 = y.

![Figure 12.2](images/ch12-unit-circle.png)

*Figure 12.2. The unit circle. For the angle θ of the 3-4-5 triangle, the point P is (0.8, 0.6).*

The following four points are easy to read directly.

| θ | Point P | cos θ | sin θ |
|---|---|---|---|
| 0° | (1, 0) | 1 | 0 |
| 90° | (0, 1) | 0 | 1 |
| 180° | (-1, 0) | -1 | 0 |
| 270° | (0, -1) | 0 | -1 |

The angle 360° returns to the starting point. For this reason, the angle θ + 360° has the same sin and cos as θ.

### Signs in the four quadrants

Remember the four quadrants from Chapter 10. Because cos θ is the x-coordinate and sin θ is the y-coordinate, their signs follow the quadrant where the point P lies.

| Quadrant | Range of angles | cos θ | sin θ | tan θ |
|---|---|---|---|---|
| I | between 0° and 90° | + | + | + |
| II | between 90° and 180° | - | + | - |
| III | between 180° and 270° | - | - | + |
| IV | between 270° and 360° | + | - | - |

The angles 0°, 90°, 180°, 270°, and 360° fall exactly on an axis, so they do not belong to any quadrant (as in Chapter 10).

Read their values from the table of four points above. The sign of tan is the sign of sin divided by the sign of cos.

> [!TIP]
> In short: in quadrant I everything is positive, in quadrant II only sin, in quadrant III only tan, and in quadrant IV only cos.

### Related angles

For an angle in quadrant II, III, or IV, use the **reference angle**: the acute angle between the line from the center to P and the x-axis. The size of sin and cos (without the sign) is the same as for the reference angle. The quadrant decides the sign.

| Quadrant | Reference angle |
|---|---|
| II | 180° - θ |
| III | θ - 180° |
| IV | 360° - θ |

The steps are as follows.

1. Find the quadrant of the angle θ.
2. Compute its reference angle.
3. Take the value of sin or cos of the reference angle from the table of special angles.
4. Add the sign that fits the quadrant.

Example: sin 150°. The angle 150° is in quadrant II, with reference angle 30°. In quadrant II, sin is positive, so sin 150° = sin 30° = 1/2. By contrast, cos 150° = -cos 30° = -√3/2.

Why does this work? The point for 150° is the mirror image of the point for 30° across the y-axis. This reflection flips the sign of x (cos) but does not change y (sin).

A negative angle means turning clockwise. The point for -θ is the mirror image of the point for θ across the x-axis, so cos(-θ) = cos θ and sin(-θ) = -sin θ.

### Two basic identities

An **identity** is an equation that is true for every allowed value of the variable.

The point P = (cos θ, sin θ) lies on a circle with radius 1, so by the Pythagorean theorem x² + y² = 1. From this, and from the definition of tan, we get the following two identities.

```math
\sin^2\theta + \cos^2\theta = 1 \qquad\qquad \tan\theta = \frac{\sin\theta}{\cos\theta}
```

The notation sin²θ means (sin θ)², the value of sin θ squared. The second identity comes from opposite/adjacent = (opposite/hypotenuse) ÷ (adjacent/hypotenuse). It also explains tan 90°: cos 90° = 0, and division by zero is undefined.

Check with the 3-4-5 triangle: (3/5)² + (4/5)² = 9/25 + 16/25 = 25/25 = 1. Then (3/5) ÷ (4/5) = 3/4, the same as tan θ.

Here is how to use it: if sin θ = 5/13 and θ is acute, then cos²θ = 1 - 25/169 = 144/169. Because θ is acute, cos θ is positive, so cos θ = 12/13.

### Graphs of sin and cos

Here is a table of values for θ from 0° to 360°, rounded to two decimal places (√3/2 ≈ 0.87).

| θ | 0° | 30° | 60° | 90° | 120° | 150° | 180° | 210° | 240° | 270° | 300° | 330° | 360° |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sin θ | 0 | 0.5 | 0.87 | 1 | 0.87 | 0.5 | 0 | -0.5 | -0.87 | -1 | -0.87 | -0.5 | 0 |
| cos θ | 1 | 0.87 | 0.5 | 0 | -0.5 | -0.87 | -1 | -0.87 | -0.5 | 0 | 0.5 | 0.87 | 1 |

Picture the points of sin θ in the coordinate plane, with θ on the horizontal axis.

The graph is a smooth wave. It starts at 0 and rises to its peak of 1 at 90°. Then it falls through 0 at 180°, reaches its valley of -1 at 270°, and returns to 0 at 360°. After that, the shape repeats exactly.

The graph of cos has the same wave shape, but it starts at its peak of 1 at 0°. The graph of cos is the graph of sin shifted 90° to the left, so cos θ = sin(θ + 90°).

Remember from Chapter 10: f(x - h) shifts a graph to the right by h, so f(x + 90°) shifts it to the left by 90°.

![Figure 12.3](images/ch12-sin-cos-graph.png)

*Figure 12.3. The graphs of sin θ and cos θ from 0° to 360°.*

Two important terms for these graphs:

- The **period** is the length of one pattern before it repeats. The period of sin and cos is 360°, or 2π radians.
- The **amplitude** is half the distance from peak to valley. The amplitude of sin and cos is 1.

For y = a sin(kx) with a ≠ 0 and k > 0, the amplitude is |a| (absolute value, Chapter 6) and the period is 360°/k. Example: y = 3 sin x waves between -3 and 3. The graph of y = sin(2x) repeats twice as fast, with period 180°.

### The law of sines and the law of cosines (a quick look)

For any triangle, not only a right triangle, name the angles A, B, C and the sides across from them a, b, c. So side a is across from angle A, and so on.

```math
\text{Law of sines:}\quad \frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}
```

```math
\text{Law of cosines:}\quad c^2 = a^2 + b^2 - 2ab\cos C
```

Use the law of sines when you know two angles and one side. Example: A = 30°, B = 45°, and a = 10.

```math
b = \frac{a \times \sin B}{\sin A} = \frac{10 \times \frac{\sqrt{2}}{2}}{\frac{1}{2}} = 10\sqrt{2} \approx 14.14
```

Use the law of cosines when you know two sides and the angle between them. Example: a = 5, b = 8, and C = 60°. Then c² = 25 + 64 - 2 × 5 × 8 × 1/2 = 89 - 40 = 49, so c = 7.

If C = 90°, then cos C = 0 and the law of cosines turns back into the Pythagorean theorem. So the law of cosines is an extension of the Pythagorean theorem.

## Worked examples

### Example 1: The 3-4-5 triangle

A right triangle has legs 3 and 4. The angle θ is across from the side of length 3. Find the hypotenuse, then sin θ, cos θ, and tan θ.

1. Pythagorean theorem: c² = 3² + 4² = 25, so c = 5.
2. The roles of the sides with respect to θ: opposite 3, adjacent 4, and hypotenuse 5.
3. So sin θ = 3/5, cos θ = 4/5, and tan θ = 3/4.

Check: sin²θ + cos²θ = 9/25 + 16/25 = 1, and sin θ ÷ cos θ = 3/4 = tan θ. In decimals, sin θ = 0.6 and cos θ = 0.8.

### Example 2: The height of the top of a ladder

A 6 m ladder leans against a wall and makes a 60° angle with the floor. How high above the floor is the top of the ladder? Round to two decimal places.

1. The ladder, the wall, and the floor form a right triangle. The ladder is the hypotenuse, 6 m.
2. The height we want is across from the 60° angle, so it is the opposite side.
3. The opposite side and the hypotenuse are connected by sin: sin 60° = height/6.
4. Height = 6 × sin 60° = 6 × √3/2 = 3√3 ≈ 5.20 m.

Check: the distance from the foot of the ladder to the wall is 6 × cos 60° = 3 m. Pythagorean theorem: 3² + (3√3)² = 9 + 27 = 36 = 6². It matches.

### Example 3: Angles in other quadrants

Compute cos 240°, sin 315°, and tan 315°.

- The angle 240° is in quadrant III, with reference angle 240° - 180° = 60°. In quadrant III, cos is negative. So cos 240° = -cos 60° = -1/2.
- The angle 315° is in quadrant IV, with reference angle 360° - 315° = 45°. In quadrant IV, sin is negative and cos is positive. So sin 315° = -√2/2 and cos 315° = √2/2.
- Then tan 315° = sin 315° ÷ cos 315° = (-√2/2) ÷ (√2/2) = -1.

Check the sign: in quadrant IV only cos is positive, so tan is indeed negative. It matches.

### Example 4: Using an identity and the quadrant sign

You are given that cos θ = -3/5 and θ is in quadrant II. Find sin θ and tan θ.

```math
\begin{aligned}
\sin^2\theta &= 1 - \cos^2\theta = 1 - \frac{9}{25} = \frac{16}{25} \\
\sin\theta &= \frac{4}{5} \quad (\text{positive because of quadrant II}) \\
\tan\theta &= \frac{4/5}{-3/5} = -\frac{4}{3}
\end{aligned}
```

The reason: the identity sin²θ + cos²θ = 1 gives two possibilities, 4/5 or -4/5. Quadrant II tells us that sin is positive, so sin θ = 4/5.

Check: (4/5)² + (-3/5)² = 16/25 + 9/25 = 1. It matches.

## Partially worked examples

### Example A: The angle 135°

Convert 135° to radians, then compute sin 135° and cos 135°.

1. Radians: 135 × π/180 = \_\_\_.
2. The angle 135° is in quadrant \_\_\_.
3. Its reference angle: 180° - 135° = \_\_\_.
4. So sin 135° = \_\_\_ and cos 135° = \_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

Step 1: 3π/4. Step 2: quadrant II. Step 3: 45°. Step 4: sin 135° = √2/2 and cos 135° = -√2/2, because in quadrant II sin is positive and cos is negative.

</details>

### Example B: The 5-12-13 triangle

A right triangle has a hypotenuse of 13, and the side opposite the angle θ has length 5.

1. Adjacent side = √(13² - 5²) = √\_\_\_ = \_\_\_.
2. So sin θ = 5/13, cos θ = \_\_\_, and tan θ = \_\_\_.
3. Check: sin²θ + cos²θ = 25/169 + \_\_\_ = 1.

<details>
<summary>Answer: the blanks in Example B</summary>

Step 1: √144 = 12. Step 2: cos θ = 12/13 and tan θ = 5/12. Step 3: 144/169, because (12/13)² = 144/169 and 25/169 + 144/169 = 169/169 = 1.

</details>

## Common mistakes

**Using degrees in a function that expects radians.**

❌ **Wrong:** expecting `math.sin(30)` to give 0.5.

**Why it is wrong:** Python reads 30 as 30 radians, and the result is about -0.988.

✅ **Correct:** `math.sin(math.radians(30))` or `math.sin(math.pi/6)`, which gives 0.5 (with a very small rounding error).

**Mixing up the opposite and adjacent sides.**

❌ **Wrong:** in triangle ABC above, writing sin B = 3/5.

**Why it is wrong:** the opposite side depends on the angle you look at, and from B the opposite side is 4.

✅ **Correct:** sin B = 4/5. Mark the angle first, then name the sides.

**Adding when you look for a leg.**

❌ **Wrong:** with hypotenuse 13 and leg 5, saying the other leg is √(13² + 5²).

**Why it is wrong:** the hypotenuse is the longest side, so you subtract from its square.

✅ **Correct:** √(169 - 25) = √144 = 12.

**Treating sin like multiplication.**

❌ **Wrong:** sin 60° = 2 × sin 30° = 1.

**Why it is wrong:** sin(2θ) is not the same as 2 sin θ.

✅ **Correct:** sin 60° = √3/2 ≈ 0.87. In the same way, sin(30° + 60°) = sin 90° = 1, not sin 30° + sin 60° ≈ 1.37.

**Forgetting the sign in the quadrant.**

❌ **Wrong:** cos 120° = 1/2.

**Why it is wrong:** 120° is in quadrant II, where cos is negative.

✅ **Correct:** cos 120° = -cos 60° = -1/2.

**Reading sin²θ as sin(θ²).**

❌ **Wrong:** computing sin²30° as sin 900°.

**Why it is wrong:** sin²θ is short for (sin θ)².

✅ **Correct:** sin²30° = (1/2)² = 1/4.

## Recall check

Close the book, write your answers without looking, and only then check them against the sections above.

- How many radians is 180°? Write the formula for converting degrees to radians.
- Write the Pythagorean theorem. Which side is c?
- Write the definitions of sin θ, cos θ, and tan θ using the opposite side, the adjacent side, and the hypotenuse.
- Write the table of sin and cos for 0°, 30°, 45°, 60°, and 90° from memory.
- On the unit circle, the point for the angle θ is (\_\_\_, \_\_\_). In which quadrant is sin negative but cos positive?
- What are the period and the amplitude of the graph of y = sin x?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Convert 120° to radians, then convert 3π/2 radians to degrees.

<details>
<summary>Answer 1</summary>

2π/3 radians and 270°. Compute 120 × π/180 = 2π/3, and (3π/2) × 180/π = 270.

</details>

**2.** A right triangle has legs 9 and 12. How long is its hypotenuse?

<details>
<summary>Answer 2</summary>

15\. Compute 9² + 12² = 81 + 144 = 225 = 15².

</details>

**3.** A right triangle has sides 8, 15, and 17. The angle θ is across from the side of length 8. Find sin θ, cos θ, and tan θ.

<details>
<summary>Answer 3</summary>

sin θ = 8/17, cos θ = 15/17, and tan θ = 8/15. The opposite side is 8, the adjacent side is 15, and the hypotenuse is 17. Check: 8² + 15² = 64 + 225 = 289 = 17².

</details>

**4.** Compute sin 30° + cos 60° + tan 45°.

<details>
<summary>Answer 4</summary>

2\. Compute 1/2 + 1/2 + 1 = 2.

</details>

### Medium

**5.** Compute sin 210°, cos 300°, and tan 135°.

<details>
<summary>Answer 5</summary>

sin 210° = -1/2, cos 300° = 1/2, and tan 135° = -1. The angle 210° is in quadrant III with reference angle 30°, where sin is negative.

The angle 300° is in quadrant IV with reference angle 60°, where cos is positive. The angle 135° is in quadrant II with reference angle 45°, where tan is negative.

</details>

**6.** You are given that sin θ = 7/25 and θ is acute. Find cos θ and tan θ.

<details>
<summary>Answer 6</summary>

cos θ = 24/25 and tan θ = 7/24. Compute cos²θ = 1 - 49/625 = 576/625, so cos θ = 24/25 because θ is acute. Then tan θ = (7/25) ÷ (24/25) = 7/24.

</details>

**7.** For y = 4 sin(2x) with x in degrees, find the amplitude and the period. At which x (between 0° and 180°) does y reach its peak, and what is the peak value?

<details>
<summary>Answer 7</summary>

Amplitude 4, period 180°, and the peak 4 is reached at x = 45°. The period = 360°/2 = 180°. The value sin(2x) = 1 when 2x = 90°, which means x = 45°, so y = 4 × 1 = 4.

</details>

**8.** Simplify sin θ × cos θ × tan θ + cos²θ, for cos θ ≠ 0.

<details>
<summary>Answer 8</summary>

1\. Because tan θ = sin θ/cos θ, we have sin θ × cos θ × tan θ = sin²θ. Then sin²θ + cos²θ = 1.

</details>

### Challenging

**9.** A 5 m ladder leans against a wall, and its foot is 2.5 m from the wall. What is the angle between the ladder and the floor? How high above the floor is the top of the ladder (round to two decimal places)?

<details>
<summary>Answer 9</summary>

The angle is 60°, and the height is about 4.33 m. The floor is the adjacent side and the ladder is the hypotenuse, so cos θ = 2.5/5 = 1/2.

From the table of special angles, the acute angle with cos 1/2 is 60°. Height = 5 × sin 60° = 5√3/2 ≈ 4.33. Check: 2.5² + (5√3/2)² = 6.25 + 18.75 = 25 = 5².

</details>

**10.** From a fork in the road, two straight roads form an angle of 120°. Rani cycles 3 km along the first road, and Dimas cycles 5 km along the second road. What is the straight-line distance between Rani and Dimas?

<details>
<summary>Answer 10</summary>

7 km. Law of cosines: c² = 3² + 5² - 2 × 3 × 5 × cos 120°. Because cos 120° = -1/2, c² = 34 + 15 = 49, so c = 7.

</details>

**11.** In triangle ABC, angle A = 45°, angle B = 60°, and side a = 8. Compute side b in simplest radical form, then round it to two decimal places.

<details>
<summary>Answer 11</summary>

b = 4√6 ≈ 9.80. Law of sines: b = 8 × sin 60° ÷ sin 45° = 8 × (√3/2) ÷ (√2/2) = 8√3/√2. Rationalize: 8√3/√2 = 8√6/2 = 4√6.

</details>

**12.** A Ferris wheel has a radius of 20 m, with its center 22 m above the ground. A seat starts at the rightmost point, level with the center, then turns counterclockwise.

After turning by θ, the height of the seat above the ground is 22 + 20 sin θ meters. Compute the height of the seat when θ = 150° and when θ = 270°.

<details>
<summary>Answer 12</summary>

32 m when θ = 150°, and 2 m when θ = 270°. Because sin 150° = 1/2, the height is 22 + 20 × 1/2 = 32. Because sin 270° = -1, the height is 22 - 20 = 2.

</details>

### Mixed review

**13.** (Chapter 11) Solve 2ˣ⁺³ = 64.

<details>
<summary>Answer 13</summary>

x = 3. Because 64 = 2⁶, we have x + 3 = 6, so x = 3. Check: 2³⁺³ = 2⁶ = 64.

</details>

**14.** (Chapter 4) Rationalize the denominator of 6/√3.

<details>
<summary>Answer 14</summary>

2√3. Multiply by √3/√3: 6√3/3 = 2√3.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Precalculus 2e, 5.1 Angles](https://openstax.org/books/precalculus-2e/pages/5-1-angles)
- [Precalculus 2e, 5.2 Unit Circle: Sine and Cosine Functions](https://openstax.org/books/precalculus-2e/pages/5-2-unit-circle-sine-and-cosine-functions)
- [Precalculus 2e, 5.4 Right Triangle Trigonometry](https://openstax.org/books/precalculus-2e/pages/5-4-right-triangle-trigonometry)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 11](11-exponential-and-logarithmic-functions.md) · [All chapters](README.md) · [Chapter 13 →](13-sequences-and-series.md)
