# Chapter 1. Numbers and arithmetic

[All chapters](README.md) · [Chapter 2 →](02-fractions-and-decimals.md)

> [!NOTE]
> After this chapter, you will know the different kinds of numbers and be able to calculate with negative numbers without hesitation.
>
> You will also know the order in which to work through a long calculation, and how to find factors, prime numbers, the GCD, the LCM, and remainders. We build all of it from very small examples.
>
> **Prerequisites:** none.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Kinds of numbers](#kinds-of-numbers)
  - [The number line](#the-number-line)
  - [Comparing numbers](#comparing-numbers)
  - [Adding and subtracting integers](#adding-and-subtracting-integers)
  - [Multiplying and dividing integers](#multiplying-and-dividing-integers)
  - [Order of operations](#order-of-operations)
  - [Commutative, associative, and distributive properties](#commutative-associative-and-distributive-properties)
  - [Factors and multiples](#factors-and-multiples)
  - [Prime numbers](#prime-numbers)
  - [Prime factorization and factor trees](#prime-factorization-and-factor-trees)
  - [GCD and LCM](#gcd-and-lcm)
  - [Division with a remainder](#division-with-a-remainder)
- [Worked examples](#worked-examples)
  - [Example 1: Adding and subtracting negative numbers](#example-1-adding-and-subtracting-negative-numbers)
  - [Example 2: Order of operations with negative signs](#example-2-order-of-operations-with-negative-signs)
  - [Example 3: GCD and LCM of 84 and 120](#example-3-gcd-and-lcm-of-84-and-120)
  - [Example 4: Division with a remainder in a word problem](#example-4-division-with-a-remainder-in-a-word-problem)
- [Partially worked examples](#partially-worked-examples)
  - [Example A: Compute (-4) × 5 - 18 ÷ (-3)](#example-a-compute--4--5---18---3)
  - [Example B: GCD and LCM of 30 and 45](#example-b-gcd-and-lcm-of-30-and-45)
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

You do arithmetic every day: change at the market, a balance that goes down, or a temperature that drops below zero. This chapter tidies up the way you calculate. The goal is that you no longer have to guess, especially when you meet a minus sign or a long problem.

In programming, computers follow exactly the same order of operations that you will learn here. If you get the order wrong, the program gives a result different from what you meant.

Remainders are also used often, for example to check whether a number is even. The link to machine learning is not directly visible in this chapter yet. This chapter prepares you for all the chapters that follow.

## Core concepts

### Kinds of numbers

Start with the most familiar kind. When you count chairs, you say 1, 2, 3, and so on. These are called **natural numbers** (the counting numbers: 1, 2, 3, 4, ...). The three dots "..." mean that the pattern goes on forever.

If we add zero, we get the **whole numbers**: 0, 1, 2, 3, ... Zero is useful for saying "nothing", for example when you have Rp0 left (Rp is the Indonesian rupiah).

There are also numbers below zero, such as a temperature of -3 degrees or a debt. A number with a minus sign in front of it is called a **negative number**. A number greater than zero is called a **positive number**. Zero itself is neither positive nor negative.

The whole numbers together with negative numbers such as -1, -2, -3 are called the **integers**: ..., -3, -2, -1, 0, 1, 2, 3, ... Integers have no "half" or any other fractional part.

Two more kinds need only a brief mention. A **rational number** is a number that can be written as one integer divided by another (where the divisor is not 0), for example one half, which is 1 divided by 2.

Every integer is also rational, because 5 is the same as 5 divided by 1. Fractions are covered fully in Chapter 2.

An **irrational number** is a number that cannot be written as one integer divided by another, for example π (read "pi", with a value slightly more than 3). For now, just recognize the name.

> [!TIP]
> Summary:
>
> - Natural numbers: 1, 2, 3, ...
> - Whole numbers: 0, 1, 2, 3, ...
> - Integers: ..., -2, -1, 0, 1, 2, ...
> - Every natural number is also a whole number. Every whole number is also an integer.

### The number line

Imagine a long ruler with no ends. In the middle is 0. To the right are 1, 2, 3, and so on, and to the left are -1, -2, -3, and so on. This imaginary ruler is called the **number line**.

| -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|
| left | | | | middle | | | | right |

The number -3 is 3 steps to the left of 0. The number 3 is 3 steps to the right of 0. Both are the same distance from 0, but on opposite sides.

The number that is the same distance from 0 but on the other side is called the **opposite**. The opposite of 5 is -5. The opposite of -2 is 2. The opposite of 0 is 0 itself.

![Figure 1.1](images/ch01-number-line.png)

*Figure 1.1. The number line. The number 3 and its opposite, -3, are the same distance from 0. The farther right, the greater the number.*

### Comparing numbers

There is only one rule: on the number line, the number farther to the right is always greater. We use the following three symbols.

- The symbol < means "less than". Example: 3 < 7.
- The symbol > means "greater than". Example: 7 > 3.
- The symbol = means "equal to". Example: 4 = 4.

A way to remember: the open side of the symbol always faces the greater number.

> [!WARNING]
> Be careful with negative numbers. Compare -2 and -5. On the number line, -2 is farther to the right, so -2 > -5. This makes sense: a debt of Rp2,000 is lighter than a debt of Rp5,000.

Summary: every positive number is greater than zero. Zero is greater than every negative number. Between two negative numbers, the one that looks smaller without its minus sign is actually the greater one, for example -1 > -100.

### Adding and subtracting integers

You can picture addition as walking along the number line. Adding a positive number means stepping to the right. Adding a negative number means stepping to the left.

- 3 + 4 = 7. Start at 3, take 4 steps to the right.
- -3 + 4 = 1. Start at -3, take 4 steps to the right.
- 3 + (-4) = -1. Start at 3, take 4 steps to the left.
- -3 + (-4) = -7. Start at -3, take 4 steps to the left.

![Figure 1.2](images/ch01-steps.png)

*Figure 1.2. Addition as steps on the number line: adding a positive number goes right, adding a negative number goes left.*

The parentheses around (-4) keep the plus sign and the minus sign from sitting right next to each other. Writing "3 + -4" is confusing, so we write 3 + (-4).

Stepping one at a time is slow when the numbers are large. There is a faster way. Let us call a number without its sign its "size". The size of -9 is 9.

- If the signs are the same, add the sizes, then keep that same sign. Example: -3 + (-4). Compute 3 + 4 = 7, the sign is minus, so the result is -7.
- If the signs are different, subtract the smaller size from the larger one. Use the sign of the number with the larger size. Example: -9 + 5 becomes 9 - 5 = 4, and because the 9 has a minus sign, the result is -4. If the sizes are equal, the result is 0, for example -5 + 5 = 0.

Now subtraction. The key idea: **subtracting is the same as adding the opposite**. So a - b is the same as a + (the opposite of b). The letters a and b here simply stand for any numbers.

- 5 - 8 = 5 + (-8) = -3.
- 5 - (-8) = 5 + 8 = 13. Subtracting a negative number is the same as adding.
- -6 - 2 = -6 + (-2) = -8.
- -6 - (-2) = -6 + 2 = -4.

An everyday example: a temperature of -2 degrees that then drops 5 degrees becomes -2 - 5 = -7 degrees. Another example: if your debt of Rp3,000 is canceled, you are Rp3,000 better off. Removing (subtracting) something negative makes the result go up.

### Multiplying and dividing integers

Multiplication is repeated addition. 3 × 4 means 4 + 4 + 4 = 12. In the same way, 3 × (-4) = (-4) + (-4) + (-4) = -12.

What about a negative times a negative? Look at the pattern below. In each row, the second number goes down by 1 and the result goes up by 3.

| Multiplication | Result |
|---|---|
| (-3) × 3 | -9 |
| (-3) × 2 | -6 |
| (-3) × 1 | -3 |
| (-3) × 0 | 0 |
| (-3) × (-1) | 3 |
| (-3) × (-2) | 6 |

For the pattern to continue, (-3) × (-1) has to be 3. So a negative times a negative is positive.

The sign rules for multiplication:

| Sign of the first number | Sign of the second number | Sign of the result |
|---|---|---|
| positive | positive | positive |
| positive | negative | negative |
| negative | positive | negative |
| negative | negative | positive |

> [!TIP]
> In short: same signs give a positive, different signs give a negative.

**Division** is the reverse of multiplication. 12 ÷ 3 = 4 because 3 × 4 = 12. The sign rules are exactly the same as for multiplication.

- (-12) ÷ 3 = -4, because 3 × (-4) = -12.
- 12 ÷ (-3) = -4, because (-3) × (-4) = 12.
- (-12) ÷ (-3) = 4, because (-3) × 4 = -12.

Two things about zero. First, 0 ÷ 5 = 0, because 5 × 0 = 0.

Second, 5 ÷ 0 is **undefined** (it has no answer), because no number multiplied by 0 gives 5. Python refuses it too, with the error message `ZeroDivisionError`. In general, dividing any number by 0 is undefined, including 0 ÷ 0.

If you multiply many numbers and several are negative (and none of them is 0), count the negative numbers. If the count is 2, 4, 6, and so on (an even number), the result is positive.

If the count is 1, 3, 5, and so on (an odd number), the result is negative. Example: (-2) × (-3) × (-1) contains three negative numbers, so the result is -6.

### Order of operations

Try to compute 2 + 3 × 4. If you work from the left, 2 + 3 = 5, then 5 × 4 = 20.

If you do the multiplication first, 3 × 4 = 12, then 2 + 12 = 14. So that everyone gets the same answer, people have agreed on this **order of operations**:

1. Do whatever is inside parentheses first.
2. Do multiplication and division, from left to right.
3. Do addition and subtraction, from left to right.

So 2 + 3 × 4 = 2 + 12 = 14. If you really mean 20, write (2 + 3) × 4 = 5 × 4 = 20. Exponents also have a place in this order, but they come later, in Chapter 4.

Notice the words "from left to right" in steps 2 and 3. Multiplication does not come before division. The two are equal in rank, so whichever is farther left is done first.

- 12 ÷ 3 × 2 = 4 × 2 = 8. Not 12 ÷ 6 = 2.
- 10 - 4 + 3 = 6 + 3 = 9. Not 10 - 7 = 3.

In Python, the multiplication sign is written `*`. The command `2 + 3 * 4` gives 14, following the rules above.

### Commutative, associative, and distributive properties

These properties are legal "shortcuts". They let you swap or regroup numbers to make a calculation easier.

**Commutative property** (swapping): in addition and multiplication, you may swap the order of two numbers.

- 3 + 5 = 5 + 3 = 8.
- 4 × 6 = 6 × 4 = 24.
- It does not hold for subtraction: 5 - 3 = 2, but 3 - 5 = -2. We write 5 - 3 ≠ 3 - 5 (the symbol ≠ means "not equal to").
- It does not hold for division: 8 ÷ 4 = 2, but 4 ÷ 8 is not an integer.

**Associative property** (grouping): when you only add, or only multiply, the way you group with parentheses does not change the result.

- (2 + 3) + 4 = 5 + 4 = 9, and 2 + (3 + 4) = 2 + 7 = 9.
- (2 × 3) × 4 = 6 × 4 = 24, and 2 × (3 × 4) = 2 × 12 = 24.
- It does not hold for subtraction: (10 - 4) - 3 = 3, but 10 - (4 - 3) = 9.

These two properties help you calculate quickly. Example: 25 × 7 × 4 = 25 × 4 × 7 = 100 × 7 = 700.

**Distributive property** (spreading): when you multiply the contents of parentheses, you may "spread" the multiplication to each number inside.

```math
3 \times (4 + 5) = 3 \times 4 + 3 \times 5
```

Check: the **left side** (the part to the left of the = sign) is 3 × 9 = 27. The **right side** (the part to the right of the = sign) is 12 + 15 = 27. The results are the same.

This property also holds for subtraction inside parentheses. Examples of quick calculation:

- 6 × 102 = 6 × (100 + 2) = 600 + 12 = 612.
- 7 × 98 = 7 × (100 - 2) = 700 - 14 = 686.

### Factors and multiples

A number is **divisible** by another number if the division leaves nothing over. Example: 12 is divisible by 3, because 12 ÷ 3 = 4 exactly.

A **factor** of a number is a natural number that divides it with nothing left over. The factors of 12 are 1, 2, 3, 4, 6, and 12. To find them, look for pairs whose product is 12: 1 × 12, 2 × 6, and 3 × 4.

A **multiple** of a number is the product of that number and 1, 2, 3, and so on. The multiples of 4 are 4, 8, 12, 16, 20, ... A number has a limited count of factors, but its multiples never end.

Some quick tests for divisibility:

- Divisible by 2 (an **even** number): the last digit is 0, 2, 4, 6, or 8. A number that is not divisible by 2 is called **odd**.
- Divisible by 3: the sum of its digits is divisible by 3. Example: 123, because 1 + 2 + 3 = 6.
- Divisible by 5: the last digit is 0 or 5.
- Divisible by 10: the last digit is 0.

### Prime numbers

A **prime number** is a natural number greater than 1 whose only factors are 1 and itself. The first ten prime numbers are 2, 3, 5, 7, 11, 13, 17, 19, 23, and 29.

A natural number greater than 1 that is not prime is called a **composite number**. A composite number has factors other than 1 and itself, for example 4, 6, 9, and 12. The number 1 is neither prime nor composite. The number 2 is the only even prime number.

To check whether a number is prime, divide it by the primes 2, 3, 5, 7, and so on. Stop when the prime you are trying, multiplied by itself, is already greater than the number you are checking.

- Check 91. It is not divisible by 2, 3, or 5. But 91 ÷ 7 = 13. So 91 = 7 × 13, not prime.
- Check 97. It is not divisible by 2, 3, 5, or 7. The next prime is 11, and 11 × 11 = 121 is already greater than 97. So 97 is prime.

### Prime factorization and factor trees

Every composite number can be written as a product of prime numbers. This form is called its **prime factorization**. The result is always the same; only the order can differ.

A helpful tool is the **factor tree**. Split the number into two factors, then split again every factor that is not yet prime. Stop when all the ends are prime. Here is a factor tree for 60:

- 60 = 6 × 10
  - 6 = 2 × 3 (both prime, stop)
  - 10 = 2 × 5 (both prime, stop)

Collect all the ends: 60 = 2 × 2 × 3 × 5.

If you start with 60 = 4 × 15 instead, the final result is still the same: 4 = 2 × 2 and 15 = 3 × 5. In Chapter 4, you will learn a shorter way to write 2 × 2.

Another way is to divide repeatedly by the smallest prime that works. For 60: 60 ÷ 2 = 30, 30 ÷ 2 = 15, 15 ÷ 3 = 5, and 5 ÷ 5 = 1.

The divisors are 2, 2, 3, and 5, the same as the result of the factor tree.

### GCD and LCM

The word **common** here means "shared". The **GCD** (greatest common divisor) is the largest factor that the numbers share. The **LCM** (least common multiple) is the smallest multiple that they share, not counting 0.

The listing method, for 12 and 18:

- Factors of 12: 1, 2, 3, 4, 6, 12. Factors of 18: 1, 2, 3, 6, 9, 18. The common factors are 1, 2, 3, 6. So the GCD = 6.
- Multiples of 12: 12, 24, 36, 48, ... Multiples of 18: 18, 36, 54, ... The first common multiple is 36. So the LCM = 36.

For large numbers, listing takes too long. Use prime factorization: 12 = 2 × 2 × 3 and 18 = 2 × 3 × 3.

- GCD: take the prime factors that appear in both numbers, each as many times as its lowest count. The 2 appears at least once (in 18). The 3 appears at least once (in 12). GCD = 2 × 3 = 6.
- LCM: take every prime factor that appears, each as many times as its highest count. The 2 appears at most twice (in 12). The 3 appears at most twice (in 18). LCM = 2 × 2 × 3 × 3 = 36.

A check for two numbers: GCD × LCM always equals the product of the two numbers. Here 6 × 36 = 216 and 12 × 18 = 216. They match.

When do you use which? Use the GCD when you divide things into as many equal groups as possible.

Use the LCM when you want to know when two repeating events happen together again. In Chapter 2, you will use the GCD to simplify fractions and the LCM to get a common denominator.

### Division with a remainder

There are 17 cakes to share equally among 5 people. Each person gets 3 cakes, and 2 cakes are left. We write 17 = 5 × 3 + 2.

The names of the parts: 17 is the **dividend**, 5 is the **divisor**, 3 is the **quotient**, and 2 is the **remainder**. The remainder is always 0 or more, and always smaller than the divisor. If the remainder is 0, the number is divisible by the divisor.

Python has two special operators for this:

- `17 // 5` gives 3 (the integer quotient).
- `17 % 5` gives 2 (the remainder). The operator `%` is called **modulo**.

Remainders are often useful:

- Checking for even numbers: a number n is even if `n % 2` gives 0.
- Days: today is Monday. What day is it ten days from now? 10 = 7 × 1 + 3, so the remainder is 3. Three days after Monday is Thursday.
- Clocks: 5 hours after 9 o'clock is hour 14 of the day, and 14 = 12 × 1 + 2. On a clock face with 12 numbers, the hand points to 2.

For negative numbers, `%` in Python has its own rule. In this module, we use it only with whole numbers.

## Worked examples

### Example 1: Adding and subtracting negative numbers

Compute -7 + 12 - (-5).

1. Turn the subtraction into adding the opposite: -7 + 12 + 5. Reason: subtracting -5 is the same as adding 5.
2. Work from the left: -7 + 12. The signs are different, so 12 - 7 = 5, and the sign follows the 12, which is positive. The result is 5.
3. Then 5 + 5 = 10.

Answer: 10. Check with the number line: start at -7, go 12 to the right to reach 5, then 5 more to the right to reach 10.

### Example 2: Order of operations with negative signs

Compute 20 - 3 × (4 - 6) ÷ 2.

1. Parentheses first: 4 - 6 = -2. The problem becomes 20 - 3 × (-2) ÷ 2.
2. Multiply and divide from the left: 3 × (-2) = -6 (different signs, negative result). Then (-6) ÷ 2 = -3.
3. The problem becomes 20 - (-3) = 20 + 3 = 23.

Answer: 23. A common mistake here is to do 20 - 3 first. The subtraction has to wait until the multiplication and division are finished.

### Example 3: GCD and LCM of 84 and 120

1. Prime factorization of 84: 84 = 2 × 42 = 2 × 2 × 21 = 2 × 2 × 3 × 7.
2. Prime factorization of 120: 120 = 2 × 60, then 60 = 2 × 30, then 30 = 2 × 15, and 15 = 3 × 5. So 120 = 2 × 2 × 2 × 3 × 5.
3. GCD: the factors that appear in both are 2 (at least twice, in 84) and 3 (once). GCD = 2 × 2 × 3 = 12.
4. LCM: 2 at most three times (in 120), 3 once, 5 once, 7 once. LCM = 2 × 2 × 2 × 3 × 5 × 7 = 840.

Check: GCD × LCM = 12 × 840 = 10,080, and 84 × 120 = 10,080. They match.

### Example 4: Division with a remainder in a word problem

A group of 100 people on a fun walk will be taken there by minibus. Each minibus holds 8 people. How many minibuses are needed?

1. Divide with a remainder: 100 = 8 × 12 + 4. In Python, `100 // 8` gives 12 and `100 % 8` gives 4.
2. This means: 12 minibuses are full, and 4 people still have no seat.
3. Those four people still need one more minibus. So 12 + 1 = 13 minibuses are needed.

Answer: 13 minibuses. The lesson: the quotient alone is not enough, you have to read its meaning in the story. Check: 13 minibuses hold 13 × 8 = 104 people, enough for 100. But 12 minibuses hold only 96 people, which is not enough.

## Partially worked examples

Fill in every \_\_\_ on your own first, and only then open the answer below the example.

### Example A: Compute (-4) × 5 - 18 ÷ (-3)

1. Multiply and divide first. (-4) × 5 = \_\_\_ (blank 1). Then 18 ÷ (-3) = \_\_\_ (blank 2).
2. The problem now has the form (answer to blank 1) - (answer to blank 2). Turn the subtraction into adding the opposite. The opposite of the answer to blank 2 is \_\_\_ (blank 3).
3. Add the answer to blank 1 and the answer to blank 3. The final result is \_\_\_ (blank 4).

<details>
<summary>Answer: the blanks in Example A</summary>

Blank 1: -20. Blank 2: -6. Blank 3: 6. Blank 4: -14. Because -20 - (-6) = -20 + 6 = -14.

</details>

### Example B: GCD and LCM of 30 and 45

1. Prime factorization: 30 = 2 × 3 × 5, and 45 = 3 × \_\_\_ × 5 (blank 1).
2. The prime factors that appear in both numbers are 3 and 5, each at least once. So the GCD = \_\_\_ (blank 2).
3. LCM: 2 once, 3 at most twice, 5 once. So the LCM = 2 × 3 × 3 × 5 = \_\_\_ (blank 3).
4. Check: GCD × LCM must equal 30 × 45 = \_\_\_ (blank 4).

<details>
<summary>Answer: the blanks in Example B</summary>

Blank 1: 3 (because 45 = 3 × 3 × 5). Blank 2: 15 (because 3 × 5). Blank 3: 90. Blank 4: 1,350, and indeed 15 × 90 = 1,350.

</details>

## Common mistakes

**Working from the left without looking at the order of operations.**

❌ **Wrong:** 2 + 3 × 4 = 5 × 4 = 20. Multiplication must come before addition.

✅ **Correct:** 2 + 3 × 4 = 2 + 12 = 14.

**Forgetting that subtracting a negative means adding.**

❌ **Wrong:** 5 - (-3) = 2. Subtracting -3 is the same as adding its opposite, which is 3.

✅ **Correct:** 5 - (-3) = 5 + 3 = 8.

**Using the multiplication sign rules for addition.**

❌ **Wrong:** -3 + (-4) = 7, because "a negative and a negative make a positive". That rule is only for multiplication and division.

✅ **Correct:** -3 + (-4) = -7, because you move left both times.

**Doing multiplication before division.**

❌ **Wrong:** 12 ÷ 3 × 2 = 12 ÷ 6 = 2. Multiplication and division are equal in rank, so work from the left.

✅ **Correct:** 12 ÷ 3 × 2 = 4 × 2 = 8.

**Treating 1 as a prime number.**

❌ **Wrong:** "the first five prime numbers are 1, 2, 3, 5, 7". A prime number must be greater than 1 and have exactly two factors. The number 1 has only one factor, namely 1.

✅ **Correct:** the first five prime numbers are 2, 3, 5, 7, 11.

**Mixing up the GCD and the LCM, or taking a common multiple that is not the smallest.**

❌ **Wrong:** the LCM of 4 and 6 is 24. The number 24 is indeed a common multiple, but not the smallest one.

✅ **Correct:** the LCM of 4 and 6 is 12, while their GCD is 2.

## Recall check

Write your answers without looking back up. When you are done, check them by rereading the Core concepts section.

- What is the difference between whole numbers and integers? Give one number that is an integer but not a whole number.
- How do you turn a subtraction into an addition?
- State the sign rules for multiplication and division.
- State the three steps of the order of operations, including the direction in which you work.
- What does prime number mean? Is 1 a prime number?
- What is the difference between the GCD and the LCM? What does `17 % 5` give in Python, and what does it mean?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Order from smallest to largest: 3, -5, 0, -1, 7, -8.

<details>
<summary>Answer 1</summary>

-8, -5, -1, 0, 3, 7. A number farther to the left on the number line is smaller. Among the negative numbers, -8 is the farthest left.

</details>

**2.** Compute:

(a) -6 + 9,  
(b) 4 - 11,  
(c) -3 - (-8).

<details>
<summary>Answer 2</summary>

(a) 3,

(b) -7,

(c) 5. (a) Different signs: 9 - 6 = 3, with the sign of 9, which is positive. (b) 4 + (-11): 11 - 4 = 7, with the sign of -11, so -7. (c) -3 + 8 = 5.

</details>

**3.** Compute:

(a) (-7) × 6,  
(b) (-56) ÷ (-8).

<details>
<summary>Answer 3</summary>

(a) -42,

(b) 7. (a) Different signs give a negative: 7 × 6 = 42, so -42. (b) Same signs give a positive: 56 ÷ 8 = 7.

</details>

**4.** Write down all the factors of 36.

<details>
<summary>Answer 4</summary>

1, 2, 3, 4, 6, 9, 12, 18, 36. The pairs are 1 × 36, 2 × 18, 3 × 12, 4 × 9, and 6 × 6.

</details>

### Medium

**5.** Compute 18 - 4 × 3 + 10 ÷ 2.

<details>
<summary>Answer 5</summary>

11\. Multiply and divide first: 4 × 3 = 12 and 10 ÷ 2 = 5. Then from the left: 18 - 12 + 5 = 6 + 5 = 11.

</details>

**6.** Compute (5 - 9) × (-3) - 2 × (6 - 8).

<details>
<summary>Answer 6</summary>

16\. Parentheses first: (5 - 9) = -4 and (6 - 8) = -2. Then (-4) × (-3) = 12 and 2 × (-2) = -4. Finally 12 - (-4) = 12 + 4 = 16.

</details>

**7.** Find the prime factorization of 180 with a factor tree.

<details>
<summary>Answer 7</summary>

180 = 2 × 2 × 3 × 3 × 5. For example 180 = 10 × 18, then 10 = 2 × 5 and 18 = 2 × 9 = 2 × 3 × 3.

</details>

**8.** Find the GCD and LCM of 24 and 40.

<details>
<summary>Answer 8</summary>

GCD = 8, LCM = 120. 24 = 2 × 2 × 2 × 3 and 40 = 2 × 2 × 2 × 5.

GCD = 2 × 2 × 2 = 8. LCM = 2 × 2 × 2 × 3 × 5 = 120. Check: 8 × 120 = 960 = 24 × 40.

</details>

### Challenging

**9.** The temperature on a mountaintop at 5:00 a.m. is -4 degrees Celsius. By midday it rises 15 degrees, and by night it falls 13 degrees. What is the temperature at night?

<details>
<summary>Answer 9</summary>

-2 degrees Celsius. Compute -4 + 15 - 13. From the left: -4 + 15 = 11, then 11 - 13 = -2.

</details>

**10.** Mrs. Sari has 48 pieces of tofu and 36 pieces of tempeh. She wants to divide them into bags with exactly the same contents, with nothing left over. What is the largest number of bags she can make, and what does each bag contain?

<details>
<summary>Answer 10</summary>

12 bags, each with 4 pieces of tofu and 3 pieces of tempeh. The largest number of bags is the GCD of 48 and 36, which is 12. Then 48 ÷ 12 = 4 and 36 ÷ 12 = 3.

</details>

**11.** Rudi has cleaning duty every 4 days, and Dewi every 6 days. Today, a Monday, they have duty together. In how many days will they have duty together again for the first time, and what day of the week is that?

<details>
<summary>Answer 11</summary>

In 12 days, on a Saturday. The LCM of 4 and 6 is 12. Then 12 = 7 × 1 + 5, so count 5 days on from Monday: Tuesday, Wednesday, Thursday, Friday, Saturday.

</details>

**12.** A total of 250 eggs are packed into boxes that hold 12 eggs each. How many boxes are full, and how many eggs are left over? Also write the Python commands that compute both.

<details>
<summary>Answer 12</summary>

20 full boxes and 10 eggs left over. 250 = 12 × 20 + 10. Python commands: `250 // 12` gives 20 and `250 % 12` gives 10.

</details>

### Mixed review

**13.** (Chapter 1, kinds of numbers) Look at the numbers -4, 0, 9, and -1. Which are natural numbers? Which are whole numbers? Which are integers?

<details>
<summary>Answer 13</summary>

Natural numbers: 9. Whole numbers: 0 and 9. Integers: all of them (-4, 0, 9, and -1). Natural numbers start at 1, whole numbers add 0, and integers add the negative numbers.

</details>

**14.** (Chapter 1, distributive property) Compute 8 × 97 using the distributive property.

<details>
<summary>Answer 14</summary>

776\. Write 97 = 100 - 3. Then 8 × 97 = 8 × 100 - 8 × 3 = 800 - 24 = 776.

</details>

## Further reading

This chapter matches the following sections of the free OpenStax books. Do some of their exercises too; answers to some of them are in each book's Answer Key.

- [Prealgebra 2e, 3.1 Introduction to Integers](https://openstax.org/books/prealgebra-2e/pages/3-1-introduction-to-integers)
- [Prealgebra 2e, 2.5 Prime Factorization and the Least Common Multiple](https://openstax.org/books/prealgebra-2e/pages/2-5-prime-factorization-and-the-least-common-multiple)

For extra practice, look up the same topic on [Khan Academy](https://www.khanacademy.org/).

---

[All chapters](README.md) · [Chapter 2 →](02-fractions-and-decimals.md)
