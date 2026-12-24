# Chapter 3. Percentages and ratios

[← Chapter 2](02-fractions-and-decimals.md) · [All chapters](README.md) · [Chapter 4 →](04-exponents-roots-and-scientific-notation.md)

> [!NOTE]
> After this chapter, you can move smoothly between percentages, fractions, and decimals. You can also calculate discounts, price increases, and savings interest without falling into the common traps. Finally, you can use ratios and proportions for shopping prices, working time, and map scales.
>
> **Prerequisites:** Chapter 1 (GCD, LCM, order of operations) and Chapter 2 (fractions and decimals).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Percent means per hundred](#percent-means-per-hundred)
  - [Three basic questions about percentages](#three-basic-questions-about-percentages)
  - [Discounts and multipliers](#discounts-and-multipliers)
  - [Percent change](#percent-change)
  - [Successive percentages](#successive-percentages)
  - [Percent and percentage points](#percent-and-percentage-points)
  - [Simple interest](#simple-interest)
  - [Ratios](#ratios)
  - [Direct proportion](#direct-proportion)
  - [Inverse proportion](#inverse-proportion)
  - [Map scale](#map-scale)
- [Worked examples](#worked-examples)
  - [Example 1: A 20% discount on Rp50,000](#example-1-a-20-discount-on-rp50000)
  - [Example 2: Finding the original price](#example-2-finding-the-original-price)
  - [Example 3: Successive discounts](#example-3-successive-discounts)
  - [Example 4: Inverse proportion](#example-4-inverse-proportion)
- [Partially worked examples](#partially-worked-examples)
  - [Example A: Simple interest](#example-a-simple-interest)
  - [Example B: Map scale](#example-b-map-scale)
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

Percentages are everywhere: store discounts, loan interest, rising fuel prices, and economic news. Many people miscalculate stacked discounts or misread a sentence like "up 2%". Small mistakes like these can make you pay more than you think.

In machine learning, percentages and ratios appear in reports all the time. Examples are "the model's accuracy is 92%", "the data is split 80 : 20 for training and testing", or "examples labeled yes and labeled no are in the ratio 1 : 9".

The ideas themselves are simple, so do not expect complicated new formulas. What you need is the habit of reading these numbers correctly. Direct proportion also prepares you for linear functions in Chapter 10.

## Core concepts

### Percent means per hundred

The word **percent** means "per hundred", and its symbol is %. So 20% means 20 parts out of 100 parts. Imagine a box with 100 marbles: 20% is 20 of those marbles.

![Figure 3.1](images/ch03-percent.png)

*Figure 3.1. 20% means 20 out of every 100 parts.*

Because percent means per hundred, every percentage can be written as a fraction with denominator 100. From there we can simplify it (Chapter 2) or turn it into a decimal.

```math
20\% = \frac{20}{100} = \frac{1}{5} = 0.2
```

There are four conversions you need to master.

- Percent to fraction: write the number over 100, then simplify with the GCD. Example: 35% = 35/100 = 7/20.
- Percent to decimal: divide by 100, which means moving the decimal point two places to the left. Examples: 7% = 0.07 and 125% = 1.25.
- Decimal to percent: multiply by 100, which means moving the decimal point two places to the right. Example: 0.375 = 37.5%.
- Fraction to percent: convert to a decimal first, then multiply by 100. Example: 3/8 = 3 ÷ 8 = 0.375 = 37.5%.

Remember that 100% is the same as 1, the whole thing. A percentage can be more than 100%: a price that has doubled is 200% of the original price. A percentage can also be less than 1%, for example 0.5% = 0.005.

The following pairs come up often, so they are worth memorizing.

| Fraction | Decimal | Percent |
|---|---|---|
| 1/2 | 0.5 | 50% |
| 1/4 | 0.25 | 25% |
| 3/4 | 0.75 | 75% |
| 1/5 | 0.2 | 20% |
| 1/10 | 0.1 | 10% |
| 1/3 | 0.333... | about 33.3% |

### Three basic questions about percentages

Almost every percentage problem is one of three questions. All three use the same three numbers: the **whole** (the value that counts as 100%), the **part** (some portion of that whole), and the **percent**.

**Question 1: what is a given percentage of a number?** The word "of" here means multiply. Convert the percentage to a decimal or a fraction, then multiply by the whole.

```math
20\% \text{ of } 50{,}000 = 0.2 \times 50{,}000 = 10{,}000
```

There is a shortcut for quick calculation. You get 10% by moving the decimal point one place to the left, so 10% of 50,000 is 5,000. Then 20% is twice that, which is 10,000, and 5% is half of it, which is 2,500.

**Question 2: what percentage of the whole is this part?** Divide the part by the whole, then multiply by 100%. For example, 12 out of 48 students ride a bicycle to school. Then 12/48 = 1/4 = 0.25, which is 25%.

**Question 3: what is the whole, if you know the part?** For example, 30% of a number is 45. The safest way is to find the value of 1% first.

If 30% is worth 45, then 1% is worth 45 ÷ 30 = 1.5. So 100% is worth 1.5 × 100 = 150.

A shorter way: divide the part by the percentage in decimal form. Here 45 ÷ 0.3 = 150. Check: 30% of 150 = 0.3 × 150 = 45, which matches.

> [!TIP]
> Summary:
>
> - Part = percent × whole.
> - Percent = part ÷ whole × 100%.
> - Whole = part ÷ percent (with the percent written as a decimal).

### Discounts and multipliers

A **discount** is a price reduction, usually stated as a percentage of the original price. For example, a shirt that costs Rp50,000 (Rp is the Indonesian rupiah) has a 20% discount. The reduction is 20% of Rp50,000 = Rp10,000, so the final price is Rp40,000.

A faster way: if 20% is taken off, you pay 100% - 20% = 80% of the original price. So the final price = 0.8 × Rp50,000 = Rp40,000. The number 0.8 is called the **multiplier**, the number that turns the original price directly into the final price.

Increases work the same way. If a price rises 15%, the new price is 115% of the old price, so the multiplier is 1.15. Example: Rp20,000 raised by 15% becomes 1.15 × Rp20,000 = Rp23,000.

- For a decrease, subtract the percentage from 100%. Down 20% means multiply by 0.8.
- For an increase, add the percentage to 100%. Up 15% means multiply by 1.15.

Multipliers also help you find the original price. If the price after a 20% discount is Rp40,000, the original price is Rp40,000 ÷ 0.8 = Rp50,000. This is the same as Question 3, because Rp40,000 is 80% of the original price.

### Percent change

To measure how much a value has changed, we use **percent change**. The method: divide the difference by the original value, then multiply by 100%.

```math
\text{percent change} = \frac{\text{new value} - \text{original value}}{\text{original value}} \times 100\%
```

If the result is positive, the value went up. If it is negative, the value went down. The most important point: you always divide by the original value, not the new value.

Look at the consequence. From Rp40,000 to Rp50,000 is an increase of 10,000/40,000 = 25%. From Rp50,000 to Rp40,000 is a decrease of 10,000/50,000 = 20%. The difference is Rp10,000 both times, but the percentages differ because the original values differ.

### Successive percentages

Sometimes a store gives a 20% discount, then an extra 10% discount. Many people simply add them to get 30%. That is wrong, because the second discount is calculated from the price that has already come down.

Calculate with multipliers. A 20% discount means multiply by 0.8, then a 10% discount means multiply by 0.9. A price of Rp50,000 becomes 0.8 × 50,000 = 40,000, then 0.9 × 40,000 = 36,000. The total reduction is Rp14,000, which is 28% of Rp50,000, not 30%.

The shortcut: multiply the multipliers. Because 0.8 × 0.9 = 0.72, you pay 72%, and the total discount is 100% - 72% = 28%.

The same is true for going up and then down. A price that rises 10% and then falls 10% does not return to where it started. The multipliers give 1.1 × 0.9 = 0.99, so the end result is actually a 1% decrease.

### Percent and percentage points

Suppose a loan's interest rate rises from 5% to 6%. There are two correct ways to state this, and they mean different things.

- Up 1 **percentage point**: the direct difference between two percentages, 6% - 5% = 1 percentage point.
- Up 20%: the **relative** percent change, compared with the original value: (6 - 5) ÷ 5 × 100% = 20%.

So the sentence "interest rose 1%" is confusing, because it could mean either one. The same goes for machine learning reports. Accuracy that rises from 80% to 84% is up 4 percentage points, which equals a relative increase of 5%.

### Simple interest

When you save or borrow money, there are a few terms to know. The **principal** is the starting amount that is saved or borrowed. **Interest** is the extra money that a saver receives or a borrower pays. The **interest rate** is the percentage of interest for one year.

With **simple interest**, each year's interest is always calculated from the starting principal only. So the amount of interest is the same every year.

```math
\text{interest} = \text{principal} \times \text{interest rate per year} \times \text{time (years)}
```

Example: savings of Rp2,000,000 at 6% simple interest per year for 3 years. The interest is 2,000,000 × 0.06 × 3 = Rp360,000. The final balance is Rp2,000,000 + Rp360,000 = Rp2,360,000.

If the time is given in months, convert it to years first. For example, 6 months = 6/12 year = 0.5 year. Interest that itself earns more interest (compound interest) is covered in Chapter 11.

### Ratios

A **ratio** compares two quantities by division. A ratio is written with a colon, for example 12 : 18, read "12 to 18". The order matters: the ratio of girls to boys is different from the ratio of boys to girls.

You simplify a ratio like a fraction, by dividing both numbers by their GCD. In a class with 12 girls and 18 boys, gcd(12, 18) = 6. So the ratio is 12 : 18 = 2 : 3. This means that for every 2 girls there are 3 boys.

A few things to watch:

- Use the same units first. The ratio 50 cm : 2 m becomes 50 cm : 200 cm = 1 : 4.
- Remove decimals by multiplying both numbers. The ratio 1.5 : 2 multiplied by 2 becomes 3 : 4.
- Remove fractions by multiplying by the LCM of the denominators. The ratio 1/2 : 1/3 multiplied by 6 becomes 3 : 2.

The ratio 2 : 3 also tells you the fraction of the whole. There are 2 + 3 = 5 parts, so girls are 2/5 of the class, which is 40%.

You use this to share something according to a ratio. For example, Rp120,000 is shared between two people in the ratio 3 : 5.

The number of parts is 3 + 5 = 8, so one part is worth 120,000 ÷ 8 = Rp15,000. The first person gets 3 × 15,000 = Rp45,000, and the second 5 × 15,000 = Rp75,000.

### Direct proportion

Two quantities are in **direct proportion** if, when one goes up, the other goes up by the same factor. An example is an amount of rice and its price. If you buy twice as much rice, the price also doubles.

The safest way is to find the value for one unit first. For example, 3 kg of rice costs Rp42,000. Then 1 kg costs 42,000 ÷ 3 = Rp14,000. So 5 kg costs 5 × 14,000 = Rp70,000.

### Inverse proportion

Two quantities are in **inverse proportion** if, when one goes up, the other goes down by the same factor. An example is speed and travel time. If the speed doubles, the time is cut in half.

In an inverse proportion, the product of the two quantities always stays the same. For example, 6 workers finish a fence in 10 days. The total work is 6 × 10 = 60 "worker days". If there are only 4 workers, the time is 60 ÷ 4 = 15 days.

To tell the two apart, ask: "If the first quantity increases, does the second increase or decrease?" An increase means it may be a direct proportion. A decrease means it may be an inverse proportion.

Make sure with one check: in a direct proportion, the quotient of the two quantities always stays the same (like the price per kg), while in an inverse proportion, it is the product that stays the same.

### Map scale

A **scale** is the ratio between a distance on a map and the real distance. A scale of 1 : 250,000 means that 1 cm on the map stands for 250,000 cm on the ground.

Because 1 m = 100 cm and 1 km = 1,000 m, we have 1 km = 100,000 cm. So 250,000 cm = 2.5 km.

- From the map to the real distance: multiply by the scale number. A distance of 4 cm on the map becomes 4 × 250,000 = 1,000,000 cm = 10 km.
- From the real distance to the map: convert to cm, then divide by the scale number. A distance of 15 km = 1,500,000 cm, divided by 250,000, becomes 6 cm.

## Worked examples

### Example 1: A 20% discount on Rp50,000

A T-shirt costs Rp50,000 and has a 20% discount. What are the reduction and the final price?

1. Convert the percentage to a decimal: 20% = 20/100 = 1/5 = 0.2.
2. Calculate the reduction: 0.2 × 50,000 = 10,000. So the reduction is Rp10,000.
3. Calculate the final price: 50,000 - 10,000 = 40,000. The final price is Rp40,000.

With a multiplier, you pay 80%, so 0.8 × 50,000 = 40,000. The result is the same. Check: 40,000 ÷ 50,000 = 0.8 = 80%, which matches 100% - 20%.

![Figure 3.2](images/ch03-discount.png)

*Figure 3.2. A 20% discount on Rp50,000: the reduction is Rp10,000, and you pay 80%, which is Rp40,000.*

### Example 2: Finding the original price

After a 25% discount, Rina pays Rp67,500 for a pair of shoes. What was the original price?

1. A 25% discount means the amount paid is 100% - 25% = 75% of the original price. So Rp67,500 is 75% of the original price.
2. Find the whole by dividing: 67,500 ÷ 0.75 = 90,000. The original price was Rp90,000.

Check: 25% of 90,000 = 22,500, and 90,000 - 22,500 = 67,500. It matches. Notice that 67,500 × 1.25 = 84,375 is a wrong answer. The 25% discount is calculated from the original price, not from the final price.

### Example 3: Successive discounts

A jacket that costs Rp300,000 has a 20% discount, then gets an extra 10% discount at the cash register. What is the final price, and what is the total discount as a percentage?

1. First discount, multiplier 0.8: 0.8 × 300,000 = 240,000.
2. The second discount is calculated from 240,000, multiplier 0.9: 0.9 × 240,000 = 216,000.
3. Total reduction: 300,000 - 216,000 = 84,000.
4. Total discount as a percentage: 84,000 ÷ 300,000 = 0.28 = 28%.

The final price is Rp216,000. Check with the shortcut: 0.8 × 0.9 = 0.72. Paying 72% means the total discount is 28%, not 30%.

### Example 4: Inverse proportion

A supply of feed is enough for 30 chickens for 12 days. If there are 40 chickens instead, how many days will the feed last?

1. Decide which type it is. With more chickens, the feed runs out sooner, so the number of days goes down. This is an inverse proportion.
2. Calculate the total feed in units of "one chicken's ration for one day": 30 × 12 = 360 rations.
3. Divide by the new number of chickens: 360 ÷ 40 = 9. The feed lasts 9 days.

Check: 40 × 9 = 360, the same as 30 × 12. It also makes sense: more chickens, fewer days.

## Partially worked examples

### Example A: Simple interest

Mr. Darto puts Rp5,000,000 in a savings cooperative at 4% simple interest per year. The money stays there for 2 years and 6 months. What are the interest and the final balance?

1. Convert the time to years: 6 months = 6/12 = 0.5 year, so the time is \_\_\_ years.
2. Convert the interest rate to a decimal: 4% = \_\_\_.
3. Interest = 5,000,000 × \_\_\_ × \_\_\_ = Rp\_\_\_.
4. Final balance = 5,000,000 + interest = Rp\_\_\_.

<details>
<summary>Answer: the blanks in Example A</summary>

Step 1: 2.5. Step 2: 0.04. Step 3: 0.04, then 2.5, then 500,000. Step 4: 5,500,000. So the interest is 5,000,000 × 0.04 × 2.5 = Rp500,000 and the final balance is Rp5,500,000.

</details>

### Example B: Map scale

On a map with a scale of 1 : 500,000, the distance from city A to city B is 7 cm. What is the real distance in km?

1. Multiply the map distance by the scale number: 7 × 500,000 = \_\_\_ cm.
2. Convert to km by dividing by 100,000: \_\_\_ km.
3. Check backward: convert that distance to cm, then divide by 500,000. The result must be \_\_\_ cm.

<details>
<summary>Answer: the blanks in Example B</summary>

Step 1: 3,500,000. Step 2: 35. Step 3: 7. Check: 35 km = 3,500,000 cm, and 3,500,000 ÷ 500,000 = 7 cm.

</details>

## Common mistakes

**Adding stacked discounts.**

❌ **Wrong:** treating a 20% discount followed by 10% as a 30% discount. The second discount is calculated from the price that has already come down.

✅ **Correct:** 0.8 × 0.9 = 0.72, so the total discount is 28%.

**Thinking that going up and then down by the same percentage returns to the start.**

❌ **Wrong:** Rp100,000 raised by 10% and then lowered by 10% is Rp100,000 again. The decrease is calculated from Rp110,000.

✅ **Correct:** 110,000 × 0.9 = Rp99,000.

**Finding the original price by adding the percentage to the final price.**

❌ **Wrong:** the price after a 20% discount is Rp40,000, so the original price is 40,000 × 1.2 = Rp48,000. The discount is calculated from the original price, not from the final price.

✅ **Correct:** 40,000 ÷ 0.8 = Rp50,000.

**Dividing by the new value when calculating percent change.**

❌ **Wrong:** the increase from 40 to 50 is 10/50 = 20%. You must divide by the original value.

✅ **Correct:** 10/40 = 25%.

**Mixing up percent and percentage points.**

❌ **Wrong:** saying that interest going from 5% to 6% is "up 1%" with no explanation. It is up 1 percentage point, while the relative increase is 20%.

✅ **Correct:** state clearly which one you mean.

**Forgetting to use the same units in a ratio.**

❌ **Wrong:** 50 cm : 2 m = 25 : 1. The 2 is in meters, not cm.

✅ **Correct:** 50 cm : 200 cm = 1 : 4.

## Recall check

Write your answers without looking at the sections above. When you are done, go back and check them against Core concepts.

- What does the word "percent" mean? How do you convert 45% to a decimal?
- State the three basic questions about percentages and how to calculate each one.
- What is the multiplier for a 30% discount? For a 30% increase?
- When you calculate percent change, which value do you divide by?
- What is the difference between "up 2 percentage points" and "up 2%"?
- How do you tell direct proportion from inverse proportion?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Convert 35% to a fraction in simplest form and to a decimal.

<details>
<summary>Answer 1</summary>

7/20 and 0.35. Write 35/100, then divide by gcd(35, 100) = 5 to get 7/20. For the decimal, move the decimal point two places to the left: 0.35.

</details>

**2.** Convert 3/8 to a percentage.

<details>
<summary>Answer 2</summary>

37.5%. 3 ÷ 8 = 0.375, then multiply by 100 to get 37.5%.

</details>

**3.** Calculate 15% of Rp80,000.

<details>
<summary>Answer 3</summary>

Rp12,000. 0.15 × 80,000 = 12,000. The quick way: 10% = 8,000 and 5% = 4,000, which add up to 12,000.

</details>

**4.** Simplify the ratio 45 minutes : 2 hours.

<details>
<summary>Answer 4</summary>

3 : 8. Use the same units: 2 hours = 120 minutes. The ratio 45 : 120, divided by the GCD, 15, becomes 3 : 8.

</details>

### Medium

**5.** On a test with 40 questions, Dika answers 34 correctly. What percentage of the answers are correct?

<details>
<summary>Answer 5</summary>

85%. 34 ÷ 40 = 0.85 = 85%.

</details>

**6.** 35% of a number is 84. What is the number?

<details>
<summary>Answer 6</summary>

240\. 84 ÷ 0.35 = 240. Check: 0.35 × 240 = 84.

</details>

**7.** The price of sugar rises from Rp16,000 to Rp18,000 per kg. What is the percent increase?

<details>
<summary>Answer 7</summary>

12.5%. The difference is 2,000, and 2,000 ÷ 16,000 = 0.125 = 12.5%.

</details>

**8.** The price of 4 kg of rice is Rp58,000. What is the price of 7 kg of the same rice?

<details>
<summary>Answer 8</summary>

Rp101,500. The price of 1 kg = 58,000 ÷ 4 = 14,500. The price of 7 kg = 7 × 14,500 = 101,500.

</details>

### Challenging

**9.** A shirt that costs Rp240,000 has a 25% discount, then gets an extra 20% discount. What is the final price, and what is the total discount as a percentage?

<details>
<summary>Answer 9</summary>

Rp144,000, with a total discount of 40%. 0.75 × 240,000 = 180,000, then 0.8 × 180,000 = 144,000. The total multiplier is 0.75 × 0.8 = 0.6, so the discount is 40% (not 45%).

</details>

**10.** At a speed of 45 km/h, a motorcycle taxi driver finishes a trip in 40 minutes. How many minutes does the trip take at 60 km/h?

<details>
<summary>Answer 10</summary>

30 minutes. This is an inverse proportion: 45 × 40 = 1,800, then 1,800 ÷ 60 = 30.

</details>

**11.** Mrs. Wati borrows Rp3,000,000 from a cooperative at 9% simple interest per year for 8 months. How much is the interest, and how much money must she pay back in total?

<details>
<summary>Answer 11</summary>

Interest Rp180,000, total repayment Rp3,180,000. The time is 8/12 year, so interest = 3,000,000 × 0.09 × 8/12 = 180,000. Total = 3,000,000 + 180,000.

</details>

**12.** The unemployment rate in a region falls from 8% to 6%.

(a) By how many percentage points does it fall?  
(b) By what percentage does it fall relative to the original number?

<details>
<summary>Answer 12</summary>

(a) 2 percentage points.

(b) 25%. The direct difference is 8% - 6% = 2 percentage points. The relative change is 2 ÷ 8 = 0.25 = 25%.

</details>

### Mixed review

**13.** (Chapter 1) Compute 18 - 4 × (7 - 9) ÷ 2.

<details>
<summary>Answer 13</summary>

22\. Parentheses first: 7 - 9 = -2. Multiply and divide from the left: 4 × (-2) = -8, then -8 ÷ 2 = -4. Finally, 18 - (-4) = 18 + 4 = 22.

</details>

**14.** (Chapter 2) Compute 2 1/3 ÷ 7/9. Write the result in simplest form.

<details>
<summary>Answer 14</summary>

3\. Convert 2 1/3 to 7/3. Multiply by the reciprocal: 7/3 × 9/7 = 63/21 = 3.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Prealgebra 2e, 6.1 Understand Percent](https://openstax.org/books/prealgebra-2e/pages/6-1-understand-percent)
- [Prealgebra 2e, 6.4 Solve Simple Interest Applications](https://openstax.org/books/prealgebra-2e/pages/6-4-solve-simple-interest-applications)
- [Prealgebra 2e, 5.6 Ratios and Rate](https://openstax.org/books/prealgebra-2e/pages/5-6-ratios-and-rate)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[← Chapter 2](02-fractions-and-decimals.md) · [All chapters](README.md) · [Chapter 4 →](04-exponents-roots-and-scientific-notation.md)
