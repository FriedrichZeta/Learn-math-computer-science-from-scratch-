# Chapter 14. Introduction to vectors

[← Chapter 13](13-sequences-and-series.md) · [All chapters](README.md) · [Chapter 15 →](15-mixed-review-chapters-1-to-14.md)

> [!NOTE]
> After this chapter, you can write vectors as arrows and as lists of numbers, then add them, subtract them, and multiply them by a number.
>
> You can also compute the length of a vector, the dot product, and the angle between two vectors, and you can check whether two vectors are perpendicular.
>
> **Prerequisites:** Chapters 1 to 6 (negative numbers, fractions, roots, absolute value), Chapter 10 (the coordinate plane), and Chapter 12 (the Pythagorean theorem, cosines of special angles, the law of cosines).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Scalars and vectors](#scalars-and-vectors)
  - [Vectors as arrows](#vectors-as-arrows)
  - [Vectors as lists of components](#vectors-as-lists-of-components)
  - [Vectors in three-dimensional space](#vectors-in-three-dimensional-space)
  - [Addition and subtraction](#addition-and-subtraction)
  - [Multiplication by a scalar](#multiplication-by-a-scalar)
  - [The length of a vector (norm)](#the-length-of-a-vector-norm)
  - [Unit vectors](#unit-vectors)
  - [The dot product](#the-dot-product)
  - [The angle between two vectors](#the-angle-between-two-vectors)
  - [Perpendicular vectors](#perpendicular-vectors)
  - [Vectors in Python and machine learning](#vectors-in-python-and-machine-learning)
- [Worked examples](#worked-examples)
  - [Example 1: Basic operations](#example-1-basic-operations)
  - [Example 2: A motorcycle taxi ride](#example-2-a-motorcycle-taxi-ride)
  - [Example 3: The angle between two vectors](#example-3-the-angle-between-two-vectors)
  - [Example 4: A simple embedding](#example-4-a-simple-embedding)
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

One number is not enough to describe many quantities. The sentence "the motorcycle taxi moved 5 km" is incomplete, because we do not know in which direction.

A vector stores size and direction together. That is why vectors are used in maps and navigation, in the physics of motion, and in computer graphics.

In machine learning, vectors are the main language. One data item, for example a house with its area, number of rooms, and distance to the station, is stored as a list of numbers, which is a vector. Words and sentences are turned into vectors too, called **embeddings**.

How similar two embeddings are is often measured by **cosine similarity**, which is the cosine of the angle between the two vectors. This chapter is the foundation for the linear algebra you will study in more depth later.

## Core concepts

### Scalars and vectors

A **scalar** is a quantity that one number describes completely. Examples are a temperature of 30 degrees Celsius, a mass of 2 kg, and a price of Rp15,000 (Rp is the Indonesian rupiah).

A **vector** is a quantity that has a size and a direction. Examples are a displacement of 3 km to the east, or a wind velocity of 20 km/h to the north.

The size of a vector is also called its magnitude, or its length. A distance of 5 km is a scalar. A displacement of 5 km to the east is a vector, because the direction is given as well.

### Vectors as arrows

Picture the coordinate plane from Chapter 10. Draw an arrow from the origin (0, 0) to the point (3, 4). This arrow moves 3 units to the right and 4 units up, so it leans to the upper right. An arrow like this is a picture of a vector.

The starting point of the arrow is called its **tail**, and the pointed end is called its **head**. The direction of the vector is the direction from tail to head. The length of the arrow shows the size of the vector.

A vector is determined only by its length and direction, not by its position.

The arrow from (1, 1) to (4, 5) also moves 3 to the right and 4 up. So it is the same vector as the arrow from (0, 0) to (3, 4). Imagine sliding the arrow without turning or stretching it.

![Figure 14.1](images/ch14-vector-arrows.png)

*Figure 14.1. The arrow from (0, 0) to (3, 4) and the arrow from (1, 1) to (4, 5) are the same vector.*

### Vectors as lists of components

A vector is fully determined by "how far to the right" and "how far up", so two numbers are enough: a = (3, 4). These numbers are called **components**.

The first component gives the horizontal movement: positive is right, negative is left. The second component gives the vertical movement: positive is up, negative is down.

For example, (-2, 1) is an arrow that goes 2 units left and 1 unit up, so it leans to the upper left. The vector (0, -3) is an arrow pointing straight down with length 3 units.

In this module, vector names are ordinary lowercase letters, such as a, b, u, and v. Many books use bold letters or put a small arrow above the letter. The components of a vector a are usually written a₁ and a₂, so a = (a₁, a₂).

Components can be stacked vertically, which is called a **column vector**, or placed side by side, which is called a **row vector**:

```math
a = \begin{pmatrix} 3 \\ 4 \end{pmatrix}
\qquad \text{or} \qquad
a = \begin{pmatrix} 3 & 4 \end{pmatrix}
```

The content is the same; only the way of writing it differs. Inside a sentence, this module writes a vector as (3, 4).

The notation (3, 4) can mean a point or a vector. A point is a location, while a vector is a movement. The context of the sentence tells you which one is meant.

**The vector from one point to another.** The vector from point P to point Q, written vector PQ, comes from the rule "head minus tail".

For P = (1, 2) and Q = (4, 6), vector PQ = (4 - 1, 6 - 2) = (3, 4). The vector (0, 0) is called the **zero vector**: there is no movement, its length is 0, and its direction is undefined.

### Vectors in three-dimensional space

A plane has two axes. Space, such as the inside of a room, needs three axes. Picture the floor of the room as a plane with an x-axis and a y-axis. The third axis, the z-axis, stands perpendicular to the floor, and up is positive.

A vector in space has three components, for example b = (2, -1, 3). This arrow moves 2 units in the positive x direction, 1 unit opposite to the y direction, and 3 units up. As a column vector:

```math
b = \begin{pmatrix} 2 \\ -1 \\ 3 \end{pmatrix}
```

The number of components is called the **dimension** of the vector. The vector (3, 4) has dimension 2, and (2, -1, 3) has dimension 3. In machine learning, vectors can have hundreds of dimensions.

Such vectors cannot be drawn, but all the rules in this chapter still apply. That is why we learn to compute with components and not only with pictures.

### Addition and subtraction

A concrete example first. You walk along a = (3, 1), which is 3 steps to the right and 1 up. Then you walk along b = (1, 2).

In total you have gone 4 to the right and 3 up. So a + b = (3 + 1, 1 + 2) = (4, 3).

> [!IMPORTANT]
> The rule: add the components in matching positions, **component by component**.

Geometrically it means this.

Put the tail of arrow b exactly at the head of arrow a. Then a + b is the arrow from the tail of a to the head of b. This is called the **triangle rule**, because the three arrows form a triangle.

![Figure 14.2](images/ch14-vector-sum.png)

*Figure 14.2. The triangle rule: a + b = (3, 1) + (1, 2) = (4, 3).*

For subtraction, we need the **opposite vector**. The opposite of b = (1, 2) is -b = (-1, -2). It has the same length but the opposite direction, like an arrow whose head and tail have been swapped. Subtraction is defined as adding the opposite, just as in Chapter 1:

```math
a - b = a + (-b) = \begin{pmatrix} 3 - 1 \\ 1 - 2 \end{pmatrix} = \begin{pmatrix} 2 \\ -1 \end{pmatrix}
```

Geometrically: if a and b have their tails at the same point, a - b is the arrow from the head of b to the head of a.

Check: the head of b is at (1, 2) and the head of a is at (3, 1), and (3 - 1, 1 - 2) = (2, -1). It matches.

Two notes. First, a + b = b + a, just like the commutative property in Chapter 1. Second, you may only add vectors of the same dimension. The sum (1, 2) + (3, 4, 5) is undefined.

### Multiplication by a scalar

To multiply a vector by a number (a scalar), multiply every component by that number. For a = (3, 1):

- 2a = (6, 2): same direction, twice the length.
- -a = (-3, -1): same length, opposite direction.
- 0.5 × (4, 6) = (2, 3): same direction, half the length.

> [!IMPORTANT]
> The rule: k × (a₁, a₂) = (k × a₁, k × a₂). If k is positive, the direction stays the same.

If k is negative, the direction is reversed. The length is always multiplied by |k|. Two vectors are called **parallel** if one of them is a multiple of the other.

### The length of a vector (norm)

The arrow (3, 4) moves 3 units horizontally and 4 units vertically. These two movements are the legs of a right triangle, and the arrow is the hypotenuse. By the Pythagorean theorem from Chapter 12, its length is √(3² + 4²) = √25 = 5.

The length of a vector is also called its **norm**, written |a| (some books write ‖a‖). For vectors of dimension 2 and 3:

```math
|a| = \sqrt{a_1^2 + a_2^2}
\qquad\qquad
|a| = \sqrt{a_1^2 + a_2^2 + a_3^2}
```

The three-dimensional formula comes from using the Pythagorean theorem twice. First compute the diagonal on the floor, √(a₁² + a₂²). Then that diagonal and the height a₃ are the legs of a new right triangle. For example, |(2, 3, 6)| = √(4 + 9 + 36) = √49 = 7.

Negative components do not make the length negative, because their squares are positive. For example, |(-5, 12)| = √(25 + 144) = √169 = 13. Scalar multiplication agrees with this formula too: |2 × (3, 4)| = |(6, 8)| = √100 = 10 = 2 × 5.

### Unit vectors

A **unit vector** is a vector of length 1. It stores only a direction.

To get the unit vector in the same direction as a, divide every component of a by the length of a. This process is called **normalization**, and the result is written â (read "a hat"). For example, for a = (3, 4), with |a| = 5:

```math
\hat{a} = \frac{1}{|a|}\, a = \frac{1}{5} \begin{pmatrix} 3 \\ 4 \end{pmatrix} = \begin{pmatrix} 0.6 \\ 0.8 \end{pmatrix}
```

So the unit vector in the direction of (3, 4) is (0.6, 0.8). Check its length: √(0.36 + 0.64) = √1 = 1. The simplest examples of unit vectors are (1, 0), in the positive x direction, and (0, 1), in the positive y direction.

### The dot product

The **dot product** of two vectors is written a · b. To compute it, multiply the components in matching positions, then add everything up. The result is a number (a scalar), not a vector.

```math
a \cdot b = a_1 b_1 + a_2 b_2 \qquad \text{(three dimensions: } a_1 b_1 + a_2 b_2 + a_3 b_3\text{)}
```

Example: (1, 2) · (3, 4) = 1 × 3 + 2 × 4 = 3 + 8 = 11. A three-dimensional example: (1, 2, 3) · (4, -5, 6) = 4 - 10 + 18 = 12.

An everyday example: you buy 2 books, 3 pens, and 1 folder. They cost Rp5,000, Rp2,000, and Rp10,000 each.

The dot product of the quantity vector (2, 3, 1) and the price vector (5000, 2000, 10000) is 10,000 + 6,000 + 10,000 = 26,000. That is your total bill, Rp26,000. Weighted sums like this one appear everywhere in machine learning.

Notice also the dot product of a vector with itself: a · a = a₁² + a₂² = |a|². For example, (3, 4) · (3, 4) = 9 + 16 = 25 = 5².

### The angle between two vectors

Place two vectors with their tails at the same point. The angle θ between them is from 0° to 180°. The dot product and that angle are related by:

```math
a \cdot b = |a|\,|b| \cos\theta
\qquad\Longrightarrow\qquad
\cos\theta = \frac{a \cdot b}{|a|\,|b|}
```

Where does this formula come from? The arrows a, b, and a - b form a triangle. The law of cosines from Chapter 12 for that triangle, and then the same calculation with components, give two forms of |a - b|²:

```math
\begin{aligned}
|a - b|^2 &= |a|^2 + |b|^2 - 2\,|a|\,|b|\cos\theta \\
|a - b|^2 &= (a_1 - b_1)^2 + (a_2 - b_2)^2 = |a|^2 + |b|^2 - 2\,(a_1 b_1 + a_2 b_2)
\end{aligned}
```

Compare the two lines, and you get a · b = |a| |b| cos θ. You do not have to memorize this derivation, but it is good to know that the formula is not magic.

Example: a = (1, 0) and b = (1, 1). Their dot product is 1 × 1 + 0 × 1 = 1. Their lengths are |a| = 1 and |b| = √2.

So cos θ = 1/√2 = √2/2, which gives θ = 45°. This makes sense: a points straight to the right, while b points to the upper right, exactly halfway between right and up.

The sign of the dot product tells you the type of angle right away, because the cosine is positive for angles below 90°, zero at 90°, and negative for angles between 90° and 180°:

- a · b positive: the angle is acute (less than 90°), and the arrows point in roughly the same direction.
- a · b zero: the angle is exactly 90°.
- a · b negative: the angle is obtuse (more than 90°), and the arrows point in roughly opposite directions.

If cos θ is negative, the angle is in quadrant II (Chapter 12). First find the acute angle whose cosine has the same size but is positive, then subtract that angle from 180°.

For example, cos θ = -1/2: the acute angle with cosine 1/2 is 60°, so θ = 180° - 60° = 120°.

### Perpendicular vectors

Two vectors that are not the zero vector are called **perpendicular** (or **orthogonal**) if their dot product is zero.

For example, (2, 3) · (3, -2) = 6 - 6 = 0, so these two are perpendicular. The arrow (2, 3) leans to the upper right, and the arrow (3, -2) leans to the lower right, so together they form a right angle.

A trick for two dimensions: swap the two components, then change the sign of one of them. From (2, 3) you get (3, -2) or (-3, 2), and both are perpendicular to (2, 3).

### Vectors in Python and machine learning

In Python, the simplest way to store a vector is a list, for example `a = [3, 4]`.

> [!WARNING]
> Be careful: the `+` sign on lists means joining, not adding. `[3, 4] + [1, 2]` gives `[3, 4, 1, 2]`, not `[4, 6]`.

You have to write vector addition component by component yourself, or later use a **library** (a collection of ready-made code) such as NumPy.

The dot product of two two-dimensional vectors can be written `a[0]*b[0] + a[1]*b[1]`. Remember that list indexes in Python start at 0, so `a[0]` is the first component.

In machine learning, every word can be turned into a vector with hundreds of components, namely an embedding.

Words with similar meanings tend to get vectors with similar directions. Their similarity is measured by cosine similarity, which is cos θ from the formula above. Its value goes from -1 to 1: the value 1 means the same direction, 0 means perpendicular, and -1 means opposite directions.

Cosine similarity looks only at direction, not at length. The numbers inside an embedding are learned by the model, and you usually cannot read off directly what each component means.

## Worked examples

### Example 1: Basic operations

Given a = (2, -1) and b = (-3, 4), compute a + b, a - b, and 3a - 2b.

1. Add component by component: a + b = (2 + (-3), -1 + 4) = (-1, 3).
2. Subtract component by component: a - b = (2 - (-3), -1 - 4) = (5, -5).
3. Do the scalar multiplications first: 3a = (6, -3) and 2b = (-6, 8).
4. Then subtract: 3a - 2b = (6 - (-6), -3 - 8) = (12, -11).

Check: (a - b) + b must bring you back to a. Indeed, (5, -5) + (-3, 4) = (2, -1).

### Example 2: A motorcycle taxi ride

On a map, the x-axis points east and the y-axis points north, with km as the unit. The taxi stand is at P = (1, 2), and the customer's house is at Q = (7, 10). Find the displacement vector, the straight-line distance, and the unit vector of the direction.

1. The displacement vector is head minus tail: PQ = (7 - 1, 10 - 2) = (6, 8). This means 6 km east and 8 km north.
2. Straight-line distance: |PQ| = √(6² + 8²) = √(36 + 64) = √100 = 10 km.
3. Unit vector: divide every component by 10, which gives (0.6, 0.8).

Check: 0.6² + 0.8² = 0.36 + 0.64 = 1, so its length is indeed 1. And 10 × (0.6, 0.8) = (6, 8), which is the displacement vector again.

### Example 3: The angle between two vectors

Find the angle between a = (2, 2) and b = (0, 5).

1. Dot product: a · b = 2 × 0 + 2 × 5 = 10.
2. Lengths: |a| = √(4 + 4) = √8 = 2√2, and |b| = √(0 + 25) = 5.
3. Put these into the formula, then simplify and rationalize the denominator (Chapter 4):

```math
\cos\theta = \frac{10}{2\sqrt{2} \times 5} = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}
```

4. From the special angles in Chapter 12, cos 45° = √2/2. So θ = 45°.

Check with a picture: a = (2, 2) leans to the upper right, at exactly 45° from the rightward direction. The arrow b = (0, 5) points straight up, 90° from the rightward direction. The difference is 90° - 45° = 45°. It matches.

### Example 4: A simple embedding

Three documents are represented by the vectors u = (1, 2, 2), v = (2, 1, 2), and w = (2, -2, 1). Which document is more similar to u according to cosine similarity?

1. All three have the same length: |u| = √(1 + 4 + 4) = 3, and in the same way |v| = 3 and |w| = 3.
2. u · v = 2 + 2 + 4 = 8, so the cosine similarity of u and v is 8/(3 × 3) = 8/9, about 0.89.
3. u · w = 2 - 4 + 2 = 0, so the cosine similarity of u and w is 0. They are perpendicular.
4. Conclusion: v is much more similar to u than w is.

If you want the angle itself, press the cos⁻¹ key on a calculator (this key finds an angle from its cosine; make sure the calculator is in degree mode, usually marked DEG).

For 8/9, the result is about 27°. Check: 8/9 is positive and close to 1, so the angle should indeed be acute and small.

## Partially worked examples

### Example A

Given a = (4, -3) and b = (1, 2), compute 2a + b and the length of a, and find the type of angle between a and b.

1. Multiply by the scalar: 2a = (\_\_\_, \_\_\_).
2. Add: 2a + b = (\_\_\_, \_\_\_).
3. Length: |a| = √(4² + (-3)²) = √\_\_\_ = \_\_\_.
4. Dot product: a · b = 4 × 1 + (-3) × 2 = \_\_\_. Because the result is \_\_\_ (positive, zero, or negative), the angle between a and b is \_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

2a = (8, -6); 2a + b = (9, -4); |a| = √25 = 5; a · b = -2. The result is negative, so the angle is obtuse.

</details>

### Example B

Find k so that (2, k) is perpendicular to (6, -4).

1. Condition for perpendicular vectors: the dot product equals \_\_\_.
2. Write the equation: 2 × 6 + k × (-4) = 0, that is, 12 - 4k = 0.
3. Solve: 4k = 12, so k = \_\_\_.
4. Check: (2, \_\_\_) · (6, -4) = 12 - \_\_\_ = 0.

<details>
<summary>Answer: the blanks in Example B</summary>

The dot product equals 0; k = 3; check: (2, 3) · (6, -4) = 12 - 12 = 0.

</details>

## Common mistakes

**Treating the length as the sum of the components.**

Someone writes |(3, 4)| = 3 + 4 = 7. This is wrong because the length is the hypotenuse of a right triangle, not the sum of the other two sides.

✅ **Correct:** |(3, 4)| = √(9 + 16) = 5.

**Squaring a negative component incorrectly.**

Someone writes |(-3, 4)| = √(-9 + 16) = √7. This is wrong because (-3)² = 9, not -9 (remember Chapter 4).

✅ **Correct:** √(9 + 16) = 5.

**Thinking the dot product is a vector.**

Someone writes (1, 2) · (3, 4) = (3, 8). This is wrong because the products of the pairs of components still have to be added.

✅ **Correct:** (1, 2) · (3, 4) = 3 + 8 = 11, a scalar.

**Reversing the order in vector PQ.**

For P = (1, 2) and Q = (4, 6), someone writes PQ = P - Q = (-3, -4). This arrow points the wrong way, from Q to P.

✅ **Correct:** head minus tail, PQ = Q - P = (3, 4).

**Adding vectors of different dimensions, or adding a vector and a scalar.**

Examples are (1, 2) + (3, 4, 5) = (4, 6, 5) and (1, 2) + 3 = (4, 5). Neither of these is defined in this chapter. Addition works only for two vectors of the same dimension, while a scalar may only multiply a vector.

## Recall check

Write your answers without looking, and only then check them against the chapter above.

- What is the difference between a scalar and a vector? Give one example of each.
- How do you add two vectors using components, and what does it mean in a picture with arrows?
- Write the formula for the length of a vector of dimension 2 and of dimension 3. Which theorem do these formulas come from?
- How do you get the unit vector in the same direction as a?
- Write the formula for the dot product and the formula for cos θ between two vectors.
- What is the condition for two vectors to be perpendicular?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Given a = (2, 5) and b = (3, -1), compute a + b and a - b.

<details>
<summary>Answer 1</summary>

a + b = (5, 4) and a - b = (-1, 6). Component by component: (2 + 3, 5 + (-1)) and (2 - 3, 5 - (-1)).

</details>

**2.** Given a = (4, -2, 1), compute 3a and -a.

<details>
<summary>Answer 2</summary>

3a = (12, -6, 3) and -a = (-4, 2, -1). Multiply every component by 3, then by -1.

</details>

**3.** Find the length of the vector (6, 8) and the length of the vector (-5, 12).

<details>
<summary>Answer 3</summary>

10 and 13. √(36 + 64) = √100 = 10, and √(25 + 144) = √169 = 13.

</details>

**4.** Compute (2, 3) · (4, -1).

<details>
<summary>Answer 4</summary>

5\. 2 × 4 + 3 × (-1) = 8 - 3 = 5.

</details>

### Medium

**5.** Given the points P = (2, -1) and Q = (5, 3), find vector PQ and its length.

<details>
<summary>Answer 5</summary>

PQ = (3, 4), with length 5. Head minus tail: (5 - 2, 3 - (-1)) = (3, 4), then √(9 + 16) = 5.

</details>

**6.** Find the length of the vector (2, -1, 2), then find the unit vector in the same direction.

<details>
<summary>Answer 6</summary>

The length is 3, and the unit vector is (2/3, -1/3, 2/3). √(4 + 1 + 4) = √9 = 3, then divide every component by 3.

</details>

**7.** Check whether the following pairs of vectors are perpendicular.

(a) (3, -6) and (4, 2).  
(b) (1, 2, 3) and (2, 1, -1).

<details>
<summary>Answer 7</summary>

(a) Perpendicular.

(b) Not perpendicular. (a) 3 × 4 + (-6) × 2 = 12 - 12 = 0. (b) 1 × 2 + 2 × 1 + 3 × (-1) = 2 + 2 - 3 = 1, not zero.

</details>

**8.** Find the angle between (2, 0) and (1, √3).

<details>
<summary>Answer 8</summary>

60°. The dot product is 2 × 1 + 0 × √3 = 2. The lengths are 2 and √(1 + 3) = 2, so cos θ = 2/(2 × 2) = 1/2, and cos 60° = 1/2.

</details>

### Challenging

**9.** Find k so that (k, 4) is perpendicular to (2, -3).

<details>
<summary>Answer 9</summary>

k = 6. The condition is k × 2 + 4 × (-3) = 0, that is, 2k - 12 = 0, so k = 6.

</details>

**10.** Mr. Joko, a motorcycle taxi driver, sets off from the taxi stand. He rides 6 km east, then 8 km north, then 12 km west. Let the x-axis point east and the y-axis point north.

(a) Find his total displacement vector.  
(b) What is the straight-line distance from the stand to his final position?  
(c) How far did he ride?

<details>
<summary>Answer 10</summary>

(a) (-6, 8).

(b) 10 km.

(c) 26 km. Add (6, 0) + (0, 8) + (-12, 0) = (-6, 8). The straight-line distance is √(36 + 64) = 10 km, while the distance he rode is 6 + 8 + 12 = 26 km.

</details>

**11.** Three users rate three movies. Their ratings are written as the vectors A = (4, 0, 3), B = (3, 0, 4), and C = (0, 5, 0). Compute the cosine similarity between A and B, and between A and C. Which user's taste is more similar to A's?

<details>
<summary>Answer 11</summary>

A and B: 24/25 = 0.96. A and C: 0. User B is more similar to A. A · B = 12 + 0 + 12 = 24 and |A| = |B| = 5, so 24/25. A · C = 0 + 0 + 0 = 0.

</details>

**12.** Find the angle between a = (2, -2) and b = (-3, 0).

<details>
<summary>Answer 12</summary>

135°. a · b = 2 × (-3) + (-2) × 0 = -6, |a| = √8 = 2√2, and |b| = 3. So cos θ = -6/(6√2) = -√2/2. The angle in quadrant II with cosine -√2/2 is 180° - 45° = 135°.

</details>

### Mixed review

**13.** (Chapter 12) A right triangle has a hypotenuse of 10 cm, and one of its acute angles is 30°. Find the length of the side opposite the 30° angle and the length of the side adjacent to the 30° angle.

<details>
<summary>Answer 13</summary>

Opposite side 5 cm, adjacent side 5√3 cm. Opposite side = 10 × sin 30° = 10 × 1/2 = 5. Adjacent side = 10 × cos 30° = 10 × √3/2 = 5√3.

</details>

**14.** (Chapter 8) Solve the system of equations x + 2y = 7 and 3x - y = 7.

<details>
<summary>Answer 14</summary>

x = 3 and y = 2. From the second equation, y = 3x - 7. Substitute: x + 2(3x - 7) = 7, so 7x = 21 and x = 3, then y = 9 - 7 = 2.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Precalculus 2e, 8.8 Vectors](https://openstax.org/books/precalculus-2e/pages/8-8-vectors)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 13](13-sequences-and-series.md) · [All chapters](README.md) · [Chapter 15 →](15-mixed-review-chapters-1-to-14.md)
