# Chapter 2. Fractions and decimals

[← Chapter 1](01-numbers-and-arithmetic.md) · [All chapters](README.md) · [Chapter 3 →](03-percentages-and-ratios.md)

> [!NOTE]
> After this chapter, you will understand what fractions mean and be able to simplify, compare, add, subtract, multiply, and divide them. You will also be able to move between fractions and decimals, calculate with decimals, and round results to a given number of decimal places.
>
> **Prerequisites:** Chapter 1 (especially factors, the GCD, the LCM, and division with a remainder).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [What a fraction means](#what-a-fraction-means)
  - [Equivalent fractions](#equivalent-fractions)
  - [Simplifying fractions with the GCD](#simplifying-fractions-with-the-gcd)
  - [Ordinary fractions and mixed numbers](#ordinary-fractions-and-mixed-numbers)
  - [Comparing fractions](#comparing-fractions)
  - [Adding and subtracting fractions](#adding-and-subtracting-fractions)
  - [Multiplying fractions](#multiplying-fractions)
  - [Dividing fractions](#dividing-fractions)
  - [Decimals and place value](#decimals-and-place-value)
  - [Converting decimals to fractions and back](#converting-decimals-to-fractions-and-back)
  - [Repeating decimals (a quick look)](#repeating-decimals-a-quick-look)
  - [Calculating with decimals](#calculating-with-decimals)
  - [Rounding](#rounding)
- [Worked examples](#worked-examples)
  - [Example 1: Adding 1/2 + 1/3](#example-1-adding-12--13)
  - [Example 2: Subtracting with a mixed number, 2 1/4 - 5/6](#example-2-subtracting-with-a-mixed-number-2-14---56)
  - [Example 3: Dividing fractions, 2/3 ÷ 4/9](#example-3-dividing-fractions-23--49)
  - [Example 4: Shopping at the market with decimals](#example-4-shopping-at-the-market-with-decimals)
- [Partially worked examples](#partially-worked-examples)
  - [Example A: Compute 5/6 - 3/8](#example-a-compute-56---38)
  - [Example B: Convert 5/8 to a decimal, then round to one decimal place](#example-b-convert-58-to-a-decimal-then-round-to-one-decimal-place)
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

Fractions and decimals are everywhere: half a kilo of sugar, three quarters of an hour, the price of gas per liter, or an average score of 7.5. Without them, you could only calculate with whole objects. Yet everyday life is full of "part of something".

In programming and machine learning, almost all the numbers you process are decimals.

Examples are a probability of 0.8, a tuning number inside a model such as 0.031, or an error rate of 0.25. This chapter is also the direct foundation for percentages in Chapter 3. So it is not just an elementary school lesson, but a tool you will keep using.

## Core concepts

### What a fraction means

Imagine a pancake cut into 4 equal parts. You take 3 pieces. The part you took is 3/4 (read "three quarters" or "three fourths") of the pancake.

![Figure 2.1](images/ch02-pancake.png)

*Figure 2.1. A pancake cut into 4 equal parts. The three pieces taken are 3/4.*

A fraction has two parts:

- **Numerator** (the number above the fraction bar): how many parts are taken. In 3/4, the numerator is 3.
- **Denominator** (the number below the fraction bar): how many equal parts the object is cut into. In 3/4, the denominator is 4.

In a formula block, a fraction is written stacked, like this:

```math
\frac{3}{4} \quad \text{numerator 3, denominator 4}
```

A fraction also means division: 3/4 is the same as 3 ÷ 4. That is why the denominator may not be 0. Remember from Chapter 1 that division by 0 is undefined.

A few small facts to know:

- Every integer can be written as a fraction with denominator 1. Example: 5 = 5/1. This is why integers are rational numbers (Chapter 1).
- Fractions have a place on the number line too. For instance, 1/2 lies exactly halfway between 0 and 1.
- There are negative fractions, for example -1/2, which lies halfway between -1 and 0.
- If the numerator equals the denominator, the value is 1. Example: 4/4 = 1, which means the whole pancake.

### Equivalent fractions

Cut a pancake into 2 parts and take 1: that is 1/2. Cut the same pancake into 4 parts and take 2: that is 2/4. You eat the same amount of pancake. So 1/2 = 2/4.

Fractions with the same value are called **equivalent fractions**. The rule: multiply or divide the numerator and the denominator by the same number (not 0). The value of the fraction does not change.

```math
\frac{1}{2} = \frac{1 \times 2}{2 \times 2} = \frac{2}{4}
\qquad
\frac{1}{2} = \frac{1 \times 3}{2 \times 3} = \frac{3}{6}
```

So 1/2 = 2/4 = 3/6 = 4/8, and so on.

### Simplifying fractions with the GCD

**Simplifying** a fraction means finding an equivalent fraction with the smallest possible numbers. The method: divide the numerator and the denominator by their GCD (Chapter 1).

Example: simplify 18/24. The factors of 18 are 1, 2, 3, 6, 9, 18. The factors of 24 are 1, 2, 3, 4, 6, 8, 12, 24. The GCD is 6.

```math
\frac{18}{24} = \frac{18 \div 6}{24 \div 6} = \frac{3}{4}
```

A fraction is in **simplest form** if the GCD of its numerator and denominator is 1. No number other than 1 divides both of them any more. You may also simplify in stages, for example divide by 2 first (9/12), then by 3 (3/4). The result is the same.

### Ordinary fractions and mixed numbers

The form a/b, such as 3/4 or 7/4, is called an **ordinary fraction**. If the numerator is greater than the denominator, the value is more than 1. Example: 7/4 means 7 quarter pieces, enough for one whole pancake with 3 pieces to spare.

A number like that can be written as a **mixed number**, which combines a whole number and a fraction. We write 7/4 = 1 3/4, read "one and three quarters". It means 1 + 3/4, not 1 × 3/4. In a formula block, it looks like this:

```math
\frac{7}{4} = 1\tfrac{3}{4}
```

To go from an ordinary fraction to a mixed number, use division with a remainder from Chapter 1. Example: 7 ÷ 4 = 1 remainder 3. The quotient 1 becomes the whole part, the remainder 3 becomes the numerator, and the denominator stays 4. So 7/4 = 1 3/4.

To go from a mixed number to an ordinary fraction: multiply the whole part by the denominator, add the numerator, and keep the denominator. Example: 2 1/3 becomes (2 × 3 + 1)/3 = 7/3.

### Comparing fractions

There are three situations.

- **Same denominator**: compare the numerators. Example: 3/7 < 5/7, because 3 pieces are fewer than 5 pieces of the same size.
- **Same numerator**: a larger denominator means smaller pieces. Example: 1/8 < 1/3. A pancake cut into 8 has smaller pieces than one cut into 3.
- **Both different**: first give them the same denominator, using the LCM.

Example: compare 2/3 and 3/5. The LCM of 3 and 5 is 15. Turn both into equivalent fractions with denominator 15.

```math
\frac{2}{3} = \frac{10}{15}
\qquad
\frac{3}{5} = \frac{9}{15}
```

Because 10 > 9, we have 2/3 > 3/5.

### Adding and subtracting fractions

If the denominators are the same, it is easy. Add the numerators and keep the denominator. Example: 1/5 + 2/5 = 3/5. Think of "a fifth" as a unit, like an apple: 1 fifth plus 2 fifths equals 3 fifths.

If the denominators are different, the pieces have different sizes, so you cannot add them directly yet. Follow these steps:

1. Find the LCM of the two denominators. This LCM becomes the common denominator.
2. Turn each fraction into an equivalent fraction with that common denominator.
3. Add (or subtract) the numerators. The denominator stays the same.
4. Simplify the result if you can.

Example: 3/4 - 1/6. The LCM of 4 and 6 is 12.

```math
\frac{3}{4} - \frac{1}{6} = \frac{9}{12} - \frac{2}{12} = \frac{7}{12}
```

The common denominator can actually be any common multiple, for example 24. But the LCM keeps the numbers smallest, so the result is easier to simplify. For mixed numbers, turn them into ordinary fractions first, then add or subtract.

### Multiplying fractions

Multiplying fractions is actually the easiest: numerator times numerator, denominator times denominator. You do not need a common denominator.

```math
\frac{2}{3} \times \frac{4}{5} = \frac{2 \times 4}{3 \times 5} = \frac{8}{15}
```

Multiplying fractions means taking "a part of a part". Example: 1/2 × 1/3 means half of a third of a pancake, which is 1/6. That is why the word "of" in a word problem usually means multiply.

Example: 3/4 of 20 people is 3/4 × 20/1 = 60/4 = 15 people (remember, 20 = 20/1).

To keep the numbers from growing, you may simplify before you multiply. You may divide any numerator together with any denominator by the same factor.

Example: 4/9 × 3/8. Divide both 4 and 8 by 4, which gives 1 and 2. Divide both 3 and 9 by 3, which gives 1 and 3. The result is 1/3 × 1/2 = 1/6.

### Dividing fractions

First, we need one term. You get the **reciprocal** of a fraction by swapping its numerator and denominator. The reciprocal of 3/4 is 4/3. The reciprocal of 5 (that is, 5/1) is 1/5.

The number 0 has no reciprocal, because 0/1 flipped becomes 1/0, and the denominator may not be 0. So dividing by 0 is still undefined.

A fraction times its reciprocal always gives 1, for example 3/4 × 4/3 = 12/12 = 1.

The rule for dividing fractions: **dividing is the same as multiplying by the reciprocal of the divisor**. You flip only the second fraction (the divisor); the first fraction stays as it is.

Why does this work? Look at 6 ÷ 1/2, which asks: how many "halves" are there in 6? Every 1 whole contains 2 halves, so 6 contains 12 halves. The result is 12, the same as 6 × 2.

So dividing by 1/2 is the same as multiplying by 2/1.

```math
\frac{2}{3} \div \frac{4}{5} = \frac{2}{3} \times \frac{5}{4} = \frac{10}{12} = \frac{5}{6}
```

### Decimals and place value

In the number 352, every digit has a **place value**: 3 hundreds, 5 tens, and 2 ones. With each step to the right, the value becomes one tenth of the one before. If we continue these steps past the ones, we get **decimals**.

The whole part and the part after it are separated by a **decimal point**. The first place after the point is the tenths, the second the hundredths, the third the thousandths. Take 4.375 as an example:

| Digit | 4 | 3 | 7 | 5 |
|---|---|---|---|---|
| Place value | ones | tenths | hundredths | thousandths |
| Value | 4 | 3/10 | 7/100 | 5/1000 |

So 4.375 = 4 + 3/10 + 7/100 + 5/1000. The digits after the point are called **decimal digits**, and the spots they fill are called **decimal places**. The number 4.375 has three decimal places.

A note on punctuation. In ordinary writing, a comma separates the thousands, for example Rp1,250,000 (Rp is the Indonesian rupiah).

Python uses the decimal point just as we do, so 4.375 is written `4.375`. But it uses no thousands separator: one thousand two hundred fifty is written `1250`, not `1,250`. And `1.250` means one point two five, not one thousand two hundred fifty.

Comparing decimals: first give them the same number of decimal places by adding zeros at the end. Adding zeros at the far right, after the decimal digits, does not change the value, because 0.5 = 5/10 = 50/100 = 0.50.

Example: compare 0.5 and 0.45. Write 0.5 as 0.50. Because 50 > 45, we have 0.5 > 0.45.

### Converting decimals to fractions and back

From a decimal to a fraction: read the place value of the last decimal digit, then simplify.

- 0.6 = 6/10 = 3/5. The last digit is in the tenths place, so the denominator is 10.
- 0.75 = 75/100 = 3/4. The last digit is in the hundredths place.
- 2.5 = 25/10 = 5/2 = 2 1/2.

From a fraction to a decimal there are two ways. The first way: change the denominator to 10, 100, or 1000. Example: 3/4 = 75/100 = 0.75.

The second way always works: divide the numerator by the denominator, digit by digit, using division with a remainder from Chapter 1. Take 3/8, which is 3 ÷ 8:

1. 3 ÷ 8 = 0 remainder 3. Write 0, then the decimal point.
2. Attach a zero to the remainder: 30 ÷ 8 = 3 remainder 6. First decimal digit: 3.
3. Attach a zero to the remainder: 60 ÷ 8 = 7 remainder 4. Second decimal digit: 7.
4. Attach a zero to the remainder: 40 ÷ 8 = 5 remainder 0. Third decimal digit: 5. The remainder is 0, so you are done.

The result is 3/8 = 0.375.

### Repeating decimals (a quick look)

Try computing 1 ÷ 3 with the method above. In every step: 10 ÷ 3 = 3 remainder 1. The remainder is always 1, so the digit 3 keeps appearing without end. The result is 1/3 = 0.333... and it is called a **repeating decimal**.

Other examples: 2/11 = 0.181818... (the pattern 18 repeats) and 1/7 = 0.142857142857... (the pattern 142857 repeats). Sometimes the repeating part is marked with a line above the digits.

When does the decimal stop? Simplify the fraction first, then look at the prime factorization of the denominator. If its only prime factors are 2 and 5, the decimal stops. Example: 3/8 stops (8 = 2 × 2 × 2), but 1/3 and 2/11 repeat.

All repeating decimals are still rational numbers. Irrational numbers such as π have decimals that neither stop nor repeat (π = 3.14159...).

### Calculating with decimals

**Adding and subtracting**: write the numbers one above the other with the decimal points lined up. Fill empty places with zeros.

- 3.75 + 12.4: write 12.4 as 12.40. The result is 16.15.
- 5 - 1.26: write 5 as 5.00. The result is 3.74.

**Multiplying**: multiply as if they were whole numbers, ignoring the decimal points at first. Then count the total decimal places of the two numbers. The result has that many decimal places.

- 0.3 × 0.2: compute 3 × 2 = 6. Total decimal places: 1 + 1 = 2. The result is 0.06.
- 2.5 × 1.2: compute 25 × 12 = 300. Total decimal places: 2. The result is 3.00 = 3.

**Dividing**: move the decimal point of the divisor to the right until it is an integer.

Move the decimal point of the dividend the same number of steps, adding zeros if you run out of digits. This is the same as multiplying both by 10 or 100, just as with equivalent fractions.

- 4.2 ÷ 0.6: move one step, giving 42 ÷ 6 = 7.
- 1.5 ÷ 0.25: move two steps. The number 1.5 becomes 150 (with one zero added), so 150 ÷ 25 = 6.

Multiplying by 10 moves the decimal point one step to the right, and by 100 two steps. Dividing by 10 moves the decimal point one step to the left. Examples: 3.7 × 100 = 370 and 45 ÷ 10 = 4.5.

### Rounding

Results such as 0.333... or 3.14159... are often too long. We **round** them to a certain number of decimal places. The steps:

1. Decide how many decimal places to keep.
2. Look at the one digit right after them.
3. If that digit is 5 or more, increase the last kept digit by 1. If it is less than 5, leave it alone.
4. Drop all the digits after that.

Examples:

- 3.14159 rounded to two decimal places: the third digit is 1, less than 5. The result is 3.14.
- 7.4862 rounded to two decimal places: the third digit is 6. The result is 7.49.
- 2/3 = 0.666... rounded to two decimal places: the result is 0.67.
- 0.996 rounded to two decimal places: the third digit is 6, so 0.99 goes up to 0.99 + 0.01 = 1.00. The result is 1.00.

Rounding looks only at the one digit right after the places you keep. Do not round in stages starting from the back.

## Worked examples

### Example 1: Adding 1/2 + 1/3

Many people answer 2/5, adding top to top and bottom to bottom. Let us check: 2/5 turns out to be smaller than 1/2 (because 2/5 = 4/10 and 1/2 = 5/10). But 1/2 plus something positive must be larger. So 2/5 has to be wrong.

1. The denominators are different (2 and 3). The LCM of 2 and 3 is 6.
2. Change to denominator 6: 1/2 = 3/6 (multiply top and bottom by 3), and 1/3 = 2/6 (multiply top and bottom by 2).
3. Add the numerators.

```math
\frac{1}{2} + \frac{1}{3} = \frac{3}{6} + \frac{2}{6} = \frac{5}{6}
```

Answer: 5/6. Check by subtracting: 5/6 - 1/3 = 5/6 - 2/6 = 3/6 = 1/2. It matches.

![Figure 2.2](images/ch02-adding-fractions.png)

*Figure 2.2. You can add a half and a third only after both are cut into sixths: 3/6 + 2/6 = 5/6.*

### Example 2: Subtracting with a mixed number, 2 1/4 - 5/6

1. Turn the mixed number into an ordinary fraction: 2 1/4 = (2 × 4 + 1)/4 = 9/4.
2. The LCM of 4 and 6 is 12. Convert: 9/4 = 27/12 and 5/6 = 10/12.
3. Subtract the numerators: 27 - 10 = 17.

```math
2\tfrac{1}{4} - \frac{5}{6} = \frac{27}{12} - \frac{10}{12} = \frac{17}{12} = 1\tfrac{5}{12}
```

Answer: 17/12 or 1 5/12. The GCD of 17 and 12 is 1, so it is already in simplest form. Check: 17/12 + 10/12 = 27/12 = 9/4 = 2 1/4. It matches.

### Example 3: Dividing fractions, 2/3 ÷ 4/9

1. Flip the second fraction: the reciprocal of 4/9 is 9/4. Change the division to multiplication.
2. Multiply: numerator 2 × 9 = 18, denominator 3 × 4 = 12.
3. Simplify with the GCD 6: 18/12 = 3/2.

```math
\frac{2}{3} \div \frac{4}{9} = \frac{2}{3} \times \frac{9}{4} = \frac{18}{12} = \frac{3}{2} = 1\tfrac{1}{2}
```

Answer: 3/2 or 1 1/2. Check with multiplication, the reverse of division: 3/2 × 4/9 = 12/18 = 2/3. It matches.

### Example 4: Shopping at the market with decimals

Mrs. Lestari buys 2.5 kg of rice at Rp14,000 per kg and 0.75 kg of sugar at Rp18,000 per kg. She pays with a single Rp50,000 note. How much change does she get?

1. Rice: 2.5 × 14,000. Ignore the decimal point first: 25 × 14,000 = 350,000. Because 2.5 has one decimal place, divide the result by 10, which gives Rp35,000.
2. Sugar: 0.75 = 3/4, so 3/4 × 18,000 = 54,000/4 = 13,500. So Rp13,500.
3. Total: 35,000 + 13,500 = Rp48,500.
4. Change: 50,000 - 48,500 = Rp1,500.

Answer: Rp1,500. Check: 48,500 + 1,500 = 50,000. Notice that step 2 is easier with a fraction. You may choose whichever form is most convenient.

## Partially worked examples

Fill in every \_\_\_ on your own first, and only then open the answer below the example.

### Example A: Compute 5/6 - 3/8

1. The LCM of 6 and 8 is \_\_\_ (blank 1).
2. Convert the first fraction: 5/6 = \_\_\_/24 (blank 2). Convert the second fraction: 3/8 = \_\_\_/24 (blank 3).
3. Subtract the numerators. The result is \_\_\_ (blank 4).
4. The GCD of the numerator and denominator of that result is \_\_\_ (blank 5), so the result is already in simplest form.

<details>
<summary>Answer: the blanks in Example A</summary>

Blank 1: 24. Blank 2: 20 (5/6 = 20/24, multiplying by 4). Blank 3: 9 (3/8 = 9/24, multiplying by 3). Blank 4: 11/24. Blank 5: 1.

</details>

### Example B: Convert 5/8 to a decimal, then round to one decimal place

1. 5 ÷ 8 = 0 remainder 5. Write 0, then the decimal point.
2. 50 ÷ 8 = 6 remainder \_\_\_ (blank 1). First decimal digit: 6.
3. 20 ÷ 8 = \_\_\_ (blank 2) remainder 4. That is the second decimal digit.
4. 40 ÷ 8 = 5 remainder 0. Done. So 5/8 = \_\_\_ (blank 3).
5. Round to one decimal place. The second decimal digit is less than 5, so the result is \_\_\_ (blank 4).

<details>
<summary>Answer: the blanks in Example B</summary>

Blank 1: 2. Blank 2: 2. Blank 3: 0.625. Blank 4: 0.6.

</details>

## Common mistakes

**Adding numerator to numerator and denominator to denominator.**

❌ **Wrong:** 1/2 + 1/3 = 2/5. Halves and thirds are different sizes, so you cannot add them directly yet.

✅ **Correct:** get a common denominator with the LCM, 3/6 + 2/6 = 5/6.

**Assuming that a decimal with "more digits" must be larger.**

❌ **Wrong:** 0.45 > 0.5 because 45 > 5.

✅ **Correct:** give them the same number of decimal places first, 0.50 > 0.45. So 0.5 is larger.

**Putting the decimal point in the wrong place when multiplying decimals.**

❌ **Wrong:** 0.3 × 0.2 = 0.6. There are two decimal places in total, so the result must have two decimal places.

✅ **Correct:** 0.3 × 0.2 = 0.06. This makes sense, because 0.3 × 0.2 means three tenths of 0.2, so the result must be smaller than 0.2.

**Flipping the wrong fraction when dividing.**

❌ **Wrong:** 2/3 ÷ 4/5 = 3/2 × 4/5. You flip only the divisor, which is the second fraction.

✅ **Correct:** 2/3 ÷ 4/5 = 2/3 × 5/4 = 10/12 = 5/6.

**Canceling numbers that are being added.**

❌ **Wrong:** simplifying (2 + 3)/(2 + 5) to 3/5 by crossing out both 2s. You may cancel only factors that are multiplied, not numbers that are added.

✅ **Correct:** calculate first, (2 + 3)/(2 + 5) = 5/7.

**Rounding in stages from the back.**

❌ **Wrong:** to round 12.349 to one decimal place, first round it to 12.35, then to 12.4. Rounding looks only at the one digit after the places you keep, which is 4.

✅ **Correct:** 12.349 rounded to one decimal place is 12.3.

## Recall check

Write your answers without looking back up. When you are done, check them by rereading the Core concepts section.

- What do the numerator and the denominator mean? Why may the denominator not be 0?
- How do you simplify a fraction to its simplest form?
- State the four steps for adding two fractions with different denominators.
- What is the rule for dividing fractions? Which fraction do you flip?
- How do you decide where the decimal point goes in the product of two decimals?
- State the steps for rounding a decimal to two decimal places.

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Simplify 24/36 to simplest form.

<details>
<summary>Answer 1</summary>

2/3. The GCD of 24 and 36 is 12. Then 24 ÷ 12 = 2 and 36 ÷ 12 = 3.

</details>

**2.** (a) Convert 17/5 to a mixed number.  
(b) Convert 3 2/7 to an ordinary fraction.

<details>
<summary>Answer 2</summary>

(a) 3 2/5,  
(b) 23/7. (a) 17 ÷ 5 = 3 remainder 2. (b) (3 × 7 + 2)/7 = 23/7.

</details>

**3.** Compute:

(a) 2/9 + 5/9,  
(b) 7/10 - 3/10. Simplify if you can.

<details>
<summary>Answer 3</summary>

(a) 7/9,

(b) 2/5. (a) Same denominator: 2 + 5 = 7, so 7/9. (b) 7 - 3 = 4, so 4/10, which simplifies with the GCD 2 to 2/5.

</details>

**4.** (a) Convert 0.35 to a fraction in simplest form.  
(b) Convert 3/5 to a decimal.

<details>
<summary>Answer 4</summary>

(a) 7/20,  
(b) 0.6. (a) 0.35 = 35/100, which simplifies with the GCD 5 to 7/20. (b) 3/5 = 6/10 = 0.6.

</details>

### Medium

**5.** Simplify 3/4 + 1/6.

<details>
<summary>Answer 5</summary>

11/12. Common denominator 12: 9/12 + 2/12 = 11/12.

</details>

**6.** Compute 2 1/3 - 1 3/4.

<details>
<summary>Answer 6</summary>

7/12. Convert to ordinary fractions: 7/3 - 7/4. Common denominator 12: 28/12 - 21/12 = 7/12.

</details>

**7.** Compute 5/6 × 9/10, then simplify.

<details>
<summary>Answer 7</summary>

3/4. The product is 45/60, which simplifies with the GCD 15 to 3/4. Or cancel first: 5 with 10 becomes 1 and 2, then 9 with 6 becomes 3 and 2, so 1/2 × 3/2 = 3/4.

</details>

**8.** Compute 3/5 ÷ 9/10, then simplify.

<details>
<summary>Answer 8</summary>

2/3. Multiply by the reciprocal: 3/5 × 10/9 = 30/45. The GCD of 30 and 45 is 15, so 2/3.

</details>

### Challenging

**9.** Order from smallest to largest: 3/4, 0.7, 2/3, 0.72.

<details>
<summary>Answer 9</summary>

2/3, 0.7, 0.72, 3/4. Convert everything to decimals: 3/4 = 0.75 and 2/3 = 0.666... Then compare using two decimal places: 0.66..., 0.70, 0.72, 0.75.

</details>

**10.** A ribbon is 4 1/2 meters long. It is cut into pieces, each 3/4 of a meter long. How many pieces are there? Work it out twice: once with fractions, once with decimals (4.5 ÷ 0.75).

<details>
<summary>Answer 10</summary>

6 pieces. With fractions: 9/2 ÷ 3/4 = 9/2 × 4/3 = 36/6 = 6. With decimals: move the decimal point two steps, 4.5 ÷ 0.75 = 450 ÷ 75 = 6.

</details>

**11.** Mr. Budi buys 1.25 kg of meat at Rp120,000 per kg and 3.5 kg of potatoes at Rp16,000 per kg. What is his total? How much change does he get if he pays Rp250,000?

<details>
<summary>Answer 11</summary>

Total Rp206,000, change Rp44,000. Meat: 1.25 × 120,000 = 150,000. Potatoes: 3.5 × 16,000 = 56,000. The total is 150,000 + 56,000 = 206,000, and 250,000 - 206,000 = 44,000.

</details>

**12.** Three housemates share 10 liters of drinking water equally. How many liters does each person get? Write it as a mixed number, then as a decimal rounded to two decimal places.

<details>
<summary>Answer 12</summary>

3 1/3 liters, or about 3.33 liters. 10 ÷ 3 = 3 remainder 1, so 10/3 = 3 1/3. As a decimal, 3.333..., the third decimal digit is 3 (less than 5), so it rounds to 3.33.

</details>

### Mixed review

**13.** (Chapter 1) Compute -8 + 3 × (-4) - (-10).

<details>
<summary>Answer 13</summary>

-10. Multiply first: 3 × (-4) = -12. Then from the left: -8 + (-12) = -20, and -20 - (-10) = -20 + 10 = -10.

</details>

**14.** (Chapter 1) Find the GCD and LCM of 14 and 21.

<details>
<summary>Answer 14</summary>

GCD = 7, LCM = 42. 14 = 2 × 7 and 21 = 3 × 7. GCD = 7. LCM = 2 × 3 × 7 = 42. Check: 7 × 42 = 294 = 14 × 21.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Prealgebra 2e, 4.5 Add and Subtract Fractions with Different Denominators](https://openstax.org/books/prealgebra-2e/pages/4-5-add-and-subtract-fractions-with-different-denominators)
- [Prealgebra 2e, 5.1 Decimals](https://openstax.org/books/prealgebra-2e/pages/5-1-decimals)
- [Prealgebra 2e, 5.3 Decimals and Fractions](https://openstax.org/books/prealgebra-2e/pages/5-3-decimals-and-fractions)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 1](01-numbers-and-arithmetic.md) · [All chapters](README.md) · [Chapter 3 →](03-percentages-and-ratios.md)
