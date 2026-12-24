# Chapter 9. Loops

[← Chapter 8](08-conditionals.md) · [All chapters](README.md) · [Chapter 10 →](10-functions.md)

> [!NOTE]
> After this chapter, you will be able to make the computer repeat a job as many times as needed, whether ten times or a million times, with just a few lines of code.
>
> You will master `while` and `for` with `range()`, basic patterns such as adding up, counting, and finding the largest value, and also `break` and `continue`.
>
> You will also learn to follow a loop step by step with a trace table, so that you can find for yourself where a program goes wrong.
>
> **Prerequisites:** Chapters 5 to 8, especially variables, `input()`, strings, and conditionals.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [The while loop](#the-while-loop)
  - [Following a loop with a trace table](#following-a-loop-with-a-trace-table)
  - [Infinite loops](#infinite-loops)
  - [The for loop and range()](#the-for-loop-and-range)
  - [for over a string](#for-over-a-string)
  - [The accumulator pattern: adding up and counting](#the-accumulator-pattern-adding-up-and-counting)
  - [The largest value pattern](#the-largest-value-pattern)
  - [The flag pattern, break, and continue](#the-flag-pattern-break-and-continue)
  - [Asking for input until it is right](#asking-for-input-until-it-is-right)
  - [Nested loops](#nested-loops)
  - [while or for?](#while-or-for)
- [Worked examples](#worked-examples)
  - [Example 1: Adding 1 to 100](#example-1-adding-1-to-100)
  - [Example 2: Saving up to a target](#example-2-saving-up-to-a-target)
  - [Example 3: A number guessing game](#example-3-a-number-guessing-game)
  - [Example 4: Coffee Milk](#example-4-coffee-milk)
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

The real power of a computer is repeating things without getting bored and without miscounting. Printing receipts for 300 customers, adding up a year of sales, asking for input until it is valid: all of these use a **loop**.

A loop is a part of a program that runs many times. Without loops, you would have to write one line for every repetition, and that is impossible for large data.

In machine learning, loops are at the heart of the learning process. A model "learns" by looking at data, calculating how wrong its guess is, and then improving itself a little. That step is repeated thousands of times in a loop.

The libraries you will use later hide some of those loops, but the way of thinking is the same as what you learn here.

## Core concepts

### The while loop

Suppose you want to print the numbers 1 to 5. You could write five `print` lines. But for 1 to 1,000, that makes no sense. Python has another way:

```python
number = 1
while number <= 5:
    print(number)
    number = number + 1
print("Done")
```

Output:

```text
1
2
3
4
5
Done
```

The word `while` means "as long as". It looks a lot like `if`: a keyword, a condition, a colon, and then an indented block.

The difference is that after the block finishes, Python **goes back to the top** and checks the condition again. If it is still `True`, the block runs again. If it is now `False`, Python jumps to the line after the block, which is `print("Done")`.

Each run of the block is called one **iteration**. The variable `number` acts as a **counter** here, that is, a variable that keeps track of which iteration you are on. A `while` loop that uses a counter always has three parts:

- **the starting value**: `number = 1`, written before `while`;
- **the condition**: `number <= 5`, which decides when to stop;
- **the update**: `number = number + 1`, which moves the counter closer to the stopping condition.

The update can also be written as `number += 1` (Chapter 6). Figure 9.1 shows the flow: notice the arrow that goes back to the top.

![Figure 9.1](images/ch09-while-flow.png)

*Figure 9.1. Flowchart of a while loop: the condition is checked before every iteration, and the arrow goes back to the top after the block finishes.*

### Following a loop with a trace table

To understand a loop, do not just read the code. Follow it by hand with a **trace table**: one row for each iteration, holding the values of the variables and the result of the condition. This is the trace table of the program above:

| Iteration | `number` when checked | `number <= 5` | Printed | `number` afterward |
|---|---|---|---|---|
| 1 | 1 | `True` | 1 | 2 |
| 2 | 2 | `True` | 2 | 3 |
| 3 | 3 | `True` | 3 | 4 |
| 4 | 4 | `True` | 4 | 5 |
| 5 | 5 | `True` | 5 | 6 |
| (stops) | 6 | `False` | | |

This table answers a question that often confuses beginners. What is the value of `number` after the loop finishes? The answer is 6, not 5.

How many times is the condition checked? Six times, because the last check is the one that stops the loop. Make it a habit to draw a table like this whenever a loop does not behave the way you expect.

### Infinite loops

What happens if you forget to write the update line?

```python
number = 1
while number <= 5:
    print(number)
print("Done")
```

The value of `number` stays 1 forever, so the condition `number <= 5` is never false. The program prints `1` over and over without stopping. This is called an **infinite loop**.

To stop it, press **Ctrl+C** in the terminal (Chapter 2). If the program above is saved as `forever.py`, Python stops with a message like this (the line number may differ, depending on which line is running at the moment you press Ctrl+C):

```text
1
1
1
^CTraceback (most recent call last):
  File "/home/alex/learn-python/forever.py", line 3, in <module>
    print(number)
KeyboardInterrupt
```

`^C` shows that you pressed Ctrl+C, and `KeyboardInterrupt` means that the program was stopped from the keyboard. Do not panic when this happens. Check whether the counter is really updated inside the block, and whether the update moves toward the stopping condition.

### The for loop and range()

When you already know the number of iterations, a loop is neater with `for`. Python provides **`range()`**, a function that produces a sequence of integers. The first program above can be rewritten like this:

```python
for number in range(1, 6):
    print(number)
print("Done")
```

Output:

```text
1
2
3
4
5
Done
```

Read the first line as "for each `number` in the sequence from 1 up to, but not including, 6". In each iteration, Python puts the next number of the sequence into `number`, then runs the block.

The `for` loop takes care of the starting value, the condition, and the update, so you cannot forget to update the counter.

You can call `range()` with one, two, or three arguments:

| Form | Sequence | Notes |
|---|---|---|
| `range(5)` | 0, 1, 2, 3, 4 | starts at 0 and gives 5 numbers |
| `range(1, 6)` | 1, 2, 3, 4, 5 | from 1 up to, **but not including**, 6 |
| `range(0, 20, 5)` | 0, 5, 10, 15 | the third argument is the **step** |
| `range(10, 0, -3)` | 10, 7, 4, 1 | a negative step counts down |
| `range(5, 1)` | (empty) | the default step of +1 never reaches 1 |

The most important rule: **the upper limit is not included**. `range(1, 6)` stops at 5.

This rule is the same as for string slices in Chapter 7: `s[1:6]` does not take index 6 either. The benefit is that `range(n)` always produces exactly `n` numbers. Figure 9.2 shows this on a number line.

![Figure 9.2](images/ch09-range.png)

*Figure 9.2. The sequences produced by range(1, 6) and range(0, 20, 5): the upper limit is never included.*

Try it yourself in interactive mode. After typing the `for` line and its body, press Enter once more at the empty `...` prompt to run it:

```python
>>> for i in range(10, 0, -3):
...     print(i)
...
10
7
4
1
```

Sometimes you do not use the value of the counter at all, for example when you only want to repeat something three times. For that, programmers often use the variable name `_` (an underscore), which means "this value is not used": `for _ in range(3):`.

### for over a string

`for` does not only work with `range()`. It can also go through every character of a string, from left to right:

```python
for letter in "coffee":
    print(letter.upper())
```

Output:

```text
C
O
F
F
E
E
```

Something that `for` can go through one item at a time, such as a string or a `range()`, is called an **iterable**. In Chapter 11 you will meet another iterable, the list.

### The accumulator pattern: adding up and counting

Many loops follow the same few patterns. The most common one is the **accumulator**: a variable that gets a starting value before the loop and then grows a little in every iteration. For example, adding up the prices of three items (Rp is the Indonesian rupiah):

```python
total = 0
for item in range(1, 4):
    price = int(input(f"Price of item {item}: "))
    total = total + price
print(f"Shopping total: Rp{total:,}")
```

Output:

```text
Price of item 1: 12000
Price of item 2: 8500
Price of item 3: 15000
Shopping total: Rp35,500
```

Notice two things. First, `total = 0` is written **before** the `for`. If you wrote it inside, `total` would go back to 0 in every iteration. Second, the `print` of the final result is written **after** the loop, with no indentation, so it runs only once.

The **counting** pattern is the same, except that you always add 1, and usually only when some condition is met. For example, counting vowels:

```python
sentence = "Fried rice with egg"
vowel_count = 0
for letter in sentence.lower():
    if letter in "aeiou":
        vowel_count += 1
print(f"Number of vowels: {vowel_count}")
```

Output:

```text
Number of vowels: 6
```

The `in` operator from Chapter 7 checks whether `letter` is one of the characters in `"aeiou"`.

### The largest value pattern

To find the largest value, keep the "champion so far" in a variable. Compare every new value with it, and replace the champion if the new value is larger. The first value is read before the loop and becomes the first champion right away:

```python
largest = int(input("Sales on day 1: "))
for day in range(2, 6):
    number = int(input(f"Sales on day {day}: "))
    if number > largest:
        largest = number
print(f"Highest sales: Rp{largest:,}")
```

Output:

```text
Sales on day 1: 350000
Sales on day 2: 420000
Sales on day 3: 280000
Sales on day 4: 510000
Sales on day 5: 390000
Highest sales: Rp510,000
```

For the smallest value, do the same with the `<` sign.

### The flag pattern, break, and continue

Sometimes we only want to know whether something **ever** happens during the loop. For that we use a **flag**: a boolean variable that starts as `False` and changes to `True` as soon as the thing is found.

Once it is found, there is no need to run the remaining iterations. The **`break`** statement stops the loop immediately and jumps to the line after the loop block:

```python
name = "Sit1 Aminah"
has_digit = False
for letter in name:
    if letter.isdigit():
        has_digit = True
        break
if has_digit:
    print("A name must not contain digits.")
else:
    print("Name accepted.")
```

Output:

```text
A name must not contain digits.
```

The **`continue`** statement also jumps, but it does not leave the loop. It skips the rest of the block in this iteration and goes straight to the next iteration. For example, printing the numbers 1 to 10 except the multiples of 3:

```python
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i, end=" ")
print()
```

Output:

```text
1 2 4 5 7 8 10
```

The argument `end=" "` (Chapter 5) makes `print` finish with a space instead of a new line, so all the numbers appear side by side. The empty `print()` at the end closes that line.

### Asking for input until it is right

In Chapter 8, a program could only reject wrong input and then stop. With a loop, the program can keep asking until the answer is valid. The pattern uses `while True`, a loop whose condition is always true, and leaves it with `break` as soon as the input passes:

```python
while True:
    text = input("Number of portions (1-10): ").strip()
    if text.isdigit() and 1 <= int(text) <= 10:
        break
    print("Invalid input, try again.")

portions = int(text)
print(f"Portions ordered: {portions}.")
```

Output:

```text
Number of portions (1-10): two
Invalid input, try again.
Number of portions (1-10): 15
Invalid input, try again.
Number of portions (1-10): 3
Portions ordered: 3.
```

`while True` looks like an infinite loop, and it would be one without the `break`. Notice the condition `text.isdigit() and 1 <= int(text) <= 10` too.

If `text` is `"two"`, the left side of `and` is already `False`, so Python does not evaluate the right side at all. This is what keeps `int("two")` from running and causing a `ValueError`.

### Nested loops

The block of a loop may contain another loop. This is called a **nested loop**. The inner loop runs from start to finish in **every** iteration of the outer loop. The classic example is a multiplication table:

```python
for row in range(1, 5):
    for column in range(1, 6):
        print(f"{row * column:>4}", end="")
    print()
```

Output:

```text
   1   2   3   4   5
   2   4   6   8  10
   3   6   9  12  15
   4   8  12  16  20
```

The outer loop runs 4 times, and each time the inner loop runs 5 times, so there are 4 × 5 = 20 multiplications.

The format `{...:>4}` from Chapter 7 aligns each number to the right in a width of 4 characters, so the columns are straight. The empty `print()` at the end of the outer loop moves to the next line.

The inner loop can also depend on the variable of the outer loop. This is how to print a triangle of stars:

```python
for row in range(1, 5):
    for _ in range(row):
        print("*", end="")
    print()
```

Output:

```text
*
**
***
****
```

In row 1 the inner loop runs once, in row 2 twice, and so on. You can also write this pattern more briefly with `print("*" * row)` (Chapter 6), but the nested version is easier to turn into more complicated patterns.

### while or for?

| Situation | Choice |
|---|---|
| The number of iterations is known (10 times, from 1 to n) | `for` with `range()` |
| Going through every character of a string | `for` |
| Stop when something happens, number of iterations unknown | `while` |
| Asking for input until it is valid | `while True` with `break` |

## Worked examples

### Example 1: Adding 1 to 100

**Problem.** What is 1 + 2 + 3 + ... + 100?

**Plan.** Use an accumulator `total` that starts at 0. Go through the numbers 1 to 100 with `for`, and add each number to `total`. Because the upper limit of `range()` is not included, write `range(1, 101)`.

```python
total = 0
for i in range(1, 101):
    total += i
print(f"The sum of 1 to 100 is {total}")
```

Output:

```text
The sum of 1 to 100 is 5050
```

**Check.** Follow the first three iterations with a trace table. After the first iteration `total` is 1, then 3, then 6. Those are indeed 1, 1 + 2, and 1 + 2 + 3.

You can also check the final result with the formula for the sum of a series, n × (n + 1) / 2 = 100 × 101 / 2 = 5,050. Try changing 101 to 11: the result must be 55.

If you accidentally write `range(1, 100)`, the result is 4,950, because 100 is not added.

### Example 2: Saving up to a target

**Problem.** Dina has savings of Rp2,000,000. Every month Dina deposits Rp1,000,000, and the bank pays 1% interest on the balance at the start of the month (rounded down to a whole rupiah). How many months does it take until the savings reach at least Rp10,000,000?

**Plan.** The number of months is not known yet, so use `while` with the condition "as long as the balance has not reached the target".

In every iteration: increase the month counter, calculate the interest with `balance // 100`, then add the interest and the deposit to the balance. Print one line per month so that you can see the progress.

```python
balance = 2_000_000
deposit = 1_000_000
target = 10_000_000
month = 0

while balance < target:
    month += 1
    interest = balance // 100
    balance = balance + interest + deposit
    print(f"Month {month}: Rp{balance:,}")

print(f"Target reached after {month} months.")
```

Output:

```text
Month 1: Rp3,020,000
Month 2: Rp4,050,200
Month 3: Rp5,090,702
Month 4: Rp6,141,609
Month 5: Rp7,203,025
Month 6: Rp8,275,055
Month 7: Rp9,357,805
Month 8: Rp10,451,383
Target reached after 8 months.
```

**Explanation.** Month 1: 1% interest on Rp2,000,000 is Rp20,000, so the balance becomes 2,000,000 + 20,000 + 1,000,000 = Rp3,020,000.

After month 8, the balance has passed the target, the condition `balance < target` becomes `False`, and the loop stops. Writing `2_000_000` (Chapter 6) only makes the number easier to read; Python ignores the underscores.

**Check.** Try an edge case: if the starting balance is already Rp10,000,000 or more, the condition is `False` right away. The block never runs, and the program prints "Target reached after 0 months." That is indeed the right answer.

If you change `deposit` to 0 and the starting balance is also 0, the loop never finishes, because the balance never grows. A real program needs to reject input like that.

### Example 3: A number guessing game

**Problem.** The computer "is thinking of" the number 37. The user guesses, and the computer answers "Too low" or "Too high" until the guess is correct.

At the end, show how many times the user guessed. Input that is not a number does not count. (In Chapter 14 the secret number will be chosen at random.)

**Plan.** The number of guesses is unknown, so use `while True` and leave with `break` when the guess is correct. The counter `attempts` starts at 0. If the input is not a number, give a warning and then `continue`, so the counter does not increase.

```python
secret = 37
attempts = 0
print("I am thinking of a number from 1 to 100.")

while True:
    text = input("Your guess: ").strip()
    if not text.isdigit():
        print("Please type a number.")
        continue
    guess = int(text)
    attempts += 1
    if guess < secret:
        print("Too low.")
    elif guess > secret:
        print("Too high.")
    else:
        print(f"Correct! Number of guesses: {attempts}.")
        break
```

Output:

```text
I am thinking of a number from 1 to 100.
Your guess: 50
Too high.
Your guess: ten
Please type a number.
Your guess: 25
Too low.
Your guess: 37
Correct! Number of guesses: 3.
```

**Explanation.** This program combines almost everything in this chapter: `while True`, `continue` for invalid input, a counter, conditionals from Chapter 8, and `break`. The order of the lines matters. `attempts += 1` comes after the `isdigit()` check, so "ten" is not counted.

**Check.** Try guessing 37 on the very first guess: the message must be "Correct! Number of guesses: 1." Also try empty input (just press Enter); the program must answer that with "Please type a number." too.

### Example 4: Coffee Milk

**Problem.** This is our own version of a famous practice problem called FizzBuzz. Print the numbers 1 to 15. But for multiples of 3 print "Coffee", for multiples of 5 print "Milk", and for multiples of both 3 and 5 print "Coffee Milk".

**Plan.** Go through 1 to 15 with `for`. Check each number with `%`. The order of the checks matters: multiples of 15 must be checked **first**, because a number like 15 is also a multiple of 3.

If "multiple of 3" were checked first, 15 would be printed as just "Coffee" (remember the `elif` order mistake in Chapter 8).

```python
for i in range(1, 16):
    if i % 3 == 0 and i % 5 == 0:
        print("Coffee Milk")
    elif i % 3 == 0:
        print("Coffee")
    elif i % 5 == 0:
        print("Milk")
    else:
        print(i)
```

Output:

```text
1
2
Coffee
4
Milk
Coffee
7
8
Coffee
Milk
11
Coffee
13
14
Coffee Milk
```

**Check.** Check one number of each kind: 9 (a multiple of 3 only, "Coffee"), 10 (a multiple of 5 only, "Milk"), 15 (both), and 7 (neither).

The first condition can also be written as `i % 15 == 0`, because a number divisible by both 3 and 5 is always divisible by 15.

## Partially worked examples

Fill in every `___`, then run the program and open the answer below the example.

### Example A

This program reads the number of students, then the score of each student, and prints the average with two decimal places. Example: 3 students with scores 80, 75, 92 give "Average: 82.33".

```python
count = int(input("Number of students: "))
total = ___

for student in range(1, ___):
    score = int(input(f"Score of student {student}: "))
    total = ___

print(f"Average: {total / count:.2f}")
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `0`; `count + 1`; `total + score`.

```python
count = int(input("Number of students: "))
total = 0

for student in range(1, count + 1):
    score = int(input(f"Score of student {student}: "))
    total = total + score

print(f"Average: {total / count:.2f}")
```

Sample run:

```text
Number of students: 3
Score of student 1: 80
Score of student 2: 75
Score of student 3: 92
Average: 82.33
```

</details>

### Example B

This program prints an upside-down triangle of stars that is `height` rows tall. For `height = 4`, the first row has 4 stars and the last row has 1 star.

```python
height = 4
for row in range(height, ___, ___):
    print("*" * ___)
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `0`; `-1`; `row`.

```python
height = 4
for row in range(height, 0, -1):
    print("*" * row)
```

Output:

```text
****
***
**
*
```

</details>

## Common mistakes

**Being off by one.**

You want to add up 1 to 10, but you write the wrong upper limit:

```python
total = 0
for i in range(1, 10):
    total += i
print(total)
```

```text
45
```

The correct result is 55. Because the upper limit of `range()` is not included, 10 is never added. This mistake happens so often that it has its own name, the *off-by-one error*.

Correct version: `range(1, 11)`. How to check: try it with small numbers that you can add in your head, for example 1 to 3.

**Forgetting to update the counter of a `while`.**

The program shows no error, but it runs forever (see the section Infinite loops). If your program "hangs" and keeps printing the same thing, or prints nothing at all, press Ctrl+C. Make sure every `while` has a line that changes the variable in its condition.

**Changing the loop variable inside a `for`.**

Some people hope they can "jump" by changing the counter:

```python
for i in range(5):
    print(i)
    i = i + 2
```

```text
0
1
2
3
4
```

Nothing is skipped. At the start of every iteration, `for` fills `i` with the next number from `range()`, so your change is overwritten right away. If you want a step of 3, use the third argument: `range(0, 5, 3)`. If you want to control the counter yourself, use `while`.

**Resetting the accumulator to zero.**

The starting value is written inside the loop:

```python
for i in range(1, 4):
    total = 0
    total += i
print(total)
```

```text
3
```

Every iteration sets `total` back to 0, so only the last value remains. Correct version: move `total = 0` up, before the `for`.

**Wrong indentation of `print`.**

The `print` of the final result is indented too, so it is part of the block and runs in every iteration:

```python
total = 0
for i in range(1, 4):
    total += i
    print(f"Total: {total}")
```

```text
Total: 1
Total: 3
Total: 6
```

Sometimes this is exactly what you want, as in Example 2. If you only want the final result, remove the indentation so that `print` lines up with `for`.

**Counting down with `range()` but no negative step.**

`range(5, 0)` produces nothing, because its default step is +1 and 5 is already greater than 0. The loop runs zero times, without any error message. Correct version: `range(5, 0, -1)` for 5, 4, 3, 2, 1.

## Recall check

Write your answers without looking, and only then check them against the text above.

- Name the three parts of a `while` loop that uses a counter.
- Which numbers does `range(2, 8, 2)` produce? Why is 8 not one of them?
- What is the difference between `break` and `continue`?
- How do you stop a program that is stuck in an infinite loop?
- In the accumulator pattern, where must the starting value be written, and why?
- When do you choose `while` instead of `for`?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Predict the output of the following program, then run it to check.

```python
for i in range(2, 12, 3):
    print(i)
```

<details>
<summary>Answer 1</summary>

Output:

```text
2
5
8
11
```

It starts at 2 and goes up by 3 in every iteration. The next number, 14, is already past the limit of 12.

</details>

**2.** Write the `range()` that produces each of these sequences:

(a) 0, 1, ..., 9;  
(b) 1, 2, ..., 10;  
(c) 10, 8, 6, 4, 2;  
(d) 5, 10, 15, ..., 50.

<details>
<summary>Answer 2</summary>

(a) `range(10)`,  
(b) `range(1, 11)`,  
(c) `range(10, 0, -2)` (or `range(10, 1, -2)`),  
(d) `range(5, 51, 5)`. This program checks (c) and (d):

```python
for i in range(10, 0, -2):
    print(i, end=" ")
print()
for i in range(5, 51, 5):
    print(i, end=" ")
print()
```

Output:

```text
10 8 6 4 2
5 10 15 20 25 30 35 40 45 50
```

The limit must lie beyond the last number you want, but by no more than one step. For (d), any limit from 51 to 55 is correct.

</details>

**3.** Predict the output of the following program. Make a trace table if you need one.

```python
n = 20
while n > 1:
    print(n)
    n = n // 2
print("end", n)
```

<details>
<summary>Answer 3</summary>

Output:

```text
20
10
5
2
end 1
```

The trace table: `n` goes 20, 10, 5, 2, 1. Remember that `5 // 2` is 2 and `2 // 2` is 1. When `n` becomes 1, the condition `n > 1` is false, the loop stops, and the last line prints the value of `n` at that moment.

</details>

**4.** The following program should print the countdown 5, 4, 3, 2, 1, and then "Go!", but it never stops. Find the mistake and fix it.

```python
count = 5
while count > 0:
    print(count)
    count = count + 1
print("Go!")
```

<details>
<summary>Answer 4</summary>

The update goes in the wrong direction: `count = count + 1` makes `count` larger and larger, away from the stopping condition. Correct version:

```python
count = 5
while count > 0:
    print(count)
    count = count - 1
print("Go!")
```

Output:

```text
5
4
3
2
1
Go!
```

A version with `for` is also correct: `for count in range(5, 0, -1):`.

</details>

### Medium

**5.** Write a program that reads an integer `n`, then prints the sum of all even numbers from 1 to `n` (including `n`). Example: the input 10 gives "Sum of even numbers: 30", because 2 + 4 + 6 + 8 + 10 = 30.

<details>
<summary>Answer 5</summary>

One possible answer:

```python
n = int(input("n: "))
total = 0
for i in range(2, n + 1, 2):
    total += i
print(f"Sum of even numbers: {total}")
```

Sample run:

```text
n: 10
Sum of even numbers: 30
```

`range(2, n + 1, 2)` produces the even numbers directly, and `n + 1` makes sure `n` is included when it is even. Another way: go through `range(1, n + 1)` and add only when `i % 2 == 0`.

</details>

**6.** Complete the trace table for the following program, then write down its output.

```python
total = 0
for i in range(1, 5):
    total = total + i * i
print(total)
```

| Iteration | `i` | `total` after the iteration |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |

<details>
<summary>Answer 6</summary>

Trace table:

| Iteration | `i` | `total` after the iteration |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 2 | 5 |
| 3 | 3 | 14 |
| 4 | 4 | 30 |

Output:

```text
30
```

Every iteration adds the square of `i`: 1 + 4 + 9 + 16 = 30. The number 5 is not included because of the upper limit of `range()`.

</details>

**7.** Write a program that reads a sentence, then prints the number of vowels and the number of spaces in it. Capital letters count too. Example: the input "Alex Likes Fried Rice" gives "Vowels: 8" and "Spaces: 3".

<details>
<summary>Answer 7</summary>

One possible answer:

```python
sentence = input("Sentence: ")
vowels = 0
spaces = 0
for letter in sentence.lower():
    if letter in "aeiou":
        vowels += 1
    elif letter == " ":
        spaces += 1
print(f"Vowels: {vowels}")
print(f"Spaces: {spaces}")
```

Sample run:

```text
Sentence: Alex Likes Fried Rice
Vowels: 8
Spaces: 3
```

`lower()` makes sure capital letters are counted too. Two accumulators can work in the same loop. Another way to count the spaces: `sentence.count(" ")` from Chapter 7.

</details>

**8.** Write a program that reads an integer `n`, then prints the following number pattern (shown for `n = 4`). Use a nested loop.

```text
1
12
123
1234
```

<details>
<summary>Answer 8</summary>

One possible answer:

```python
n = int(input("n: "))
for row in range(1, n + 1):
    for number in range(1, row + 1):
        print(number, end="")
    print()
```

Sample run:

```text
n: 4
1
12
123
1234
```

The inner loop prints 1 up to the row number without starting a new line, and then `print()` closes the row.

</details>

### Challenging

**9.** Write a program that reads test scores one by one until the user types `done`. After that, print the number of scores, their average (two decimal places), and the highest score.

If there are no scores at all, print "No scores." Example: the input 70, 85, 90, `done` gives "Number of scores: 3", "Average: 81.67", "Highest: 90".

<details>
<summary>Answer 9</summary>

One possible answer:

```python
count = 0
total = 0
highest = 0

while True:
    text = input("Score (or 'done'): ").strip().lower()
    if text == "done":
        break
    score = int(text)
    count += 1
    total += score
    if count == 1 or score > highest:
        highest = score

if count == 0:
    print("No scores.")
else:
    print(f"Number of scores: {count}")
    print(f"Average: {total / count:.2f}")
    print(f"Highest: {highest}")
```

Sample run:

```text
Score (or 'done'): 70
Score (or 'done'): 85
Score (or 'done'): 90
Score (or 'done'): done
Number of scores: 3
Average: 81.67
Highest: 90
```

The word `done` here is called a **sentinel**: a special input that marks the end of the data. The condition `count == 1` makes the first score always become the champion so far. The check `count == 0` prevents a division by zero.

</details>

**10.** The following program should calculate the **factorial** of n, which is 1 × 2 × 3 × ... × n (for example, the factorial of 5 is 120). But the result is always 0. Find the two bugs, explain them, and then fix them.

```python
n = int(input("n: "))
result = 0
for i in range(1, n):
    result = result * i
print(f"{n}! = {result}")
```

<details>
<summary>Answer 10</summary>

First bug: `result = 0`. Anything multiplied by 0 stays 0; the starting value for multiplication must be 1. Second bug: `range(1, n)` does not include `n` (off by one). Correct version:

```python
n = int(input("n: "))
result = 1
for i in range(1, n + 1):
    result = result * i
print(f"{n}! = {result}")
```

Sample run:

```text
n: 5
5! = 120
```

If you fix only the first bug, the result is 24 (1 × 2 × 3 × 4). A test with a small number like this often reveals the second bug.

</details>

**11.** Rp1,000,000 is invested with a growth of 6% per year (every year its value is multiplied by 1.06).

Write a program that calculates how many years it takes until the value has doubled or more, then prints the number of years and the final value, rounded to a whole rupiah. Expected output: "Doubled after 12 years." and "Final value: Rp2,012,196".

<details>
<summary>Answer 11</summary>

One possible answer:

```python
value = 1_000_000
years = 0
while value < 2_000_000:
    value = value * 1.06
    years += 1
print(f"Doubled after {years} years.")
print(f"Final value: Rp{round(value):,}")
```

Output:

```text
Doubled after 12 years.
Final value: Rp2,012,196
```

The number of years is not known at the start, so `while` is the natural choice. `round()` (Chapter 6) rounds the `float` to the nearest integer before it is formatted.

</details>

**12.** An integer greater than 1 is called **prime** if it is not divisible by any number other than 1 and itself. Write a program that reads `n` and then prints whether `n` is prime. Use the flag pattern and `break`.

Example: 97 gives "97 is a prime number.", 91 gives "91 is not a prime number." (because 91 = 7 × 13). Remember that 1 is not prime.

<details>
<summary>Answer 12</summary>

One possible answer:

```python
n = int(input("n: "))
prime = n > 1
for divisor in range(2, n):
    if n % divisor == 0:
        prime = False
        break

if prime:
    print(f"{n} is a prime number.")
else:
    print(f"{n} is not a prime number.")
```

Sample run:

```text
n: 91
91 is not a prime number.
```

The flag `prime` starts as `n > 1`, which is `False` right away for 1 and smaller numbers. As soon as one divisor is found (for 91, the divisor 7), there is no need to check the rest, hence the `break`.

For 2, `range(2, 2)` is empty, so the flag stays `True`, and 2 is indeed prime. A faster way checks divisors only up to the square root of `n`, but you do not need that here yet.

</details>

### Mixed review

**13.** (Chapter 8) Predict the output of the following program.

```python
temperature = 31
raining = False
if temperature > 30 and not raining:
    print("hot")
elif raining or temperature < 20:
    print("cool")
if temperature > 35 or raining:
    print("stay home")
else:
    print("go out")
```

<details>
<summary>Answer 13</summary>

Output:

```text
hot
go out
```

`temperature > 30 and not raining` evaluates to `True and True`, so "hot" is printed and the `elif` is skipped. The second `if` starts a new chain: `31 > 35 or False` is `False`, so the `else` block is the one that prints.

</details>

**14.** (Chapter 6) Write a program that reads a number of seconds, then prints it in hours, minutes, and seconds using `//` and `%`. Example: the input 3725 gives "1 h 2 min 5 s".

<details>
<summary>Answer 14</summary>

One possible answer:

```python
total = int(input("Number of seconds: "))
hours = total // 3600
remainder = total % 3600
minutes = remainder // 60
seconds = remainder % 60
print(f"{hours} h {minutes} min {seconds} s")
```

Sample run:

```text
Number of seconds: 3725
1 h 2 min 5 s
```

One hour = 3,600 seconds. `//` gives the number of whole hours, and `%` gives the seconds that are left over. That remainder is then split into minutes and seconds in the same way.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [CS50P Week 2, Loops](https://cs50.harvard.edu/python/weeks/2/)
- [Official Python tutorial, 4.3 The range() Function](https://docs.python.org/3/tutorial/controlflow.html#the-range-function)

---

[← Chapter 8](08-conditionals.md) · [All chapters](README.md) · [Chapter 10 →](10-functions.md)
