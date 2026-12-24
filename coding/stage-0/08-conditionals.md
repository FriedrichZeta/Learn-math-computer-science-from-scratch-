# Chapter 8. Conditionals

[← Chapter 7](07-text-strings.md) · [All chapters](README.md) · [Chapter 9 →](09-loops.md)

> [!NOTE]
> After this chapter, you will be able to write programs that make decisions: run one part of the code if a condition is met, and another part if it is not.
>
> You will master the values `True` and `False`, the comparison and logical operators, and the `if`, `elif`, and `else` statements. You will also learn to turn complicated conditions into tidy code.
>
> **Prerequisites:** Chapter 5 to Chapter 7 (running Python programs, variables, `input()`, type conversion, and string methods).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [True and false values](#true-and-false-values)
  - [Comparison operators](#comparison-operators)
  - [Comparing strings](#comparing-strings)
  - [Logical operators: and, or, not](#logical-operators-and-or-not)
  - [Chained comparisons](#chained-comparisons)
  - [The if statement](#the-if-statement)
  - [if and else](#if-and-else)
  - [elif: more than two possibilities](#elif-more-than-two-possibilities)
  - [Nested conditionals](#nested-conditionals)
  - [Values that count as true or false](#values-that-count-as-true-or-false)
  - [Summary](#summary)
- [Worked examples](#worked-examples)
  - [Example 1: A letter grade from an exam score](#example-1-a-letter-grade-from-an-exam-score)
  - [Example 2: Parking fees](#example-2-parking-fees)
  - [Example 3: Leap years](#example-3-leap-years)
  - [Example 4: Validating input](#example-4-validating-input)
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

Until Chapter 7, your programs always ran straight from the first line to the last. Real programs are rarely that simple. A cashier app gives a discount only when the purchase passes a certain amount.

A registration form rejects an age that makes no sense. Both use **conditionals** (also called *branching*), the parts of a program that choose a path based on a condition.

Conditionals also show up in machine learning. One commonly used model, the **decision tree**, is basically a set of nested "yes or no" questions. The computer works out the questions by itself from data, but the way it works is the same as the `if` in this chapter.

## Core concepts

### True and false values

In Chapter 6 you met the type `bool`, which has only two values: `True` and `False`. They are called **boolean values**. Note the capital letter at the start: `True`, not `true`.

Most often, you get a boolean value by comparing two values. Open Python's interactive mode (`python3`, or `python` or `py` on Windows), then type:

```python
>>> 5 > 3
True
>>> 2 > 7
False
>>> type(True)
<class 'bool'>
>>> passed = 75 >= 60
>>> passed
True
```

You can store the result of a comparison in a variable, like `passed` above. An expression whose result is `True` or `False` is called a **condition**. Later we will use conditions like this to choose a path.

### Comparison operators

Python has six **comparison operators**:

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | equal to | `4 == 4` | `True` |
| `!=` | not equal to | `4 != 4` | `False` |
| `<` | less than | `3 < 8` | `True` |
| `>` | greater than | `3 > 8` | `False` |
| `<=` | less than or equal to | `8 <= 8` | `True` |
| `>=` | greater than or equal to | `7 >= 8` | `False` |

The most important thing in this table: **one equals sign and two equals signs are different**. `x = 5` is an assignment. It means "put the label `x` on the value 5" (Chapter 6).

`x == 5` is a question, "is `x` equal to 5?", and the answer is `True` or `False`.

```python
>>> x = 5
>>> x == 5
True
>>> x == 6
False
>>> x != 6
True
>>> 5 == 5.0
True
```

The last example shows that you can compare an `int` and a `float` directly.

### Comparing strings

You can compare strings too. Two strings are equal if all their characters are exactly the same, including spaces and the difference between uppercase and lowercase.

```python
>>> "apple" == "apple"
True
>>> "Budi" == "budi"
False
>>> "Budi".lower() == "budi"
True
>>> "coffee " == "coffee"
False
```

Users often type capital letters or extra spaces, so make it a habit to tidy up the input first with `strip()` and `lower()` from Chapter 7.

With strings, the operators `<` and `>` compare the order, as in a dictionary: first the first character, then the second character if the first ones are the same, and so on.

Each character is compared by its number code (Chapter 1: the code of the letter A is 65). As a result, all uppercase letters count as "smaller" than lowercase letters.

```python
>>> "apple" < "orange"
True
>>> "Zucchini" < "apple"
True
>>> "10" < "9"
True
>>> 10 < 9
False
```

Look at `"10" < "9"`. The result is `True` because the character `"1"` is smaller than `"9"`; Python does not know that both are numbers. So you must convert number input with `int()` or `float()` before you compare it.

When you compare a string with a number, `==` always gives `False`, while `<` and `>` cause an error:

```python
>>> "5" == 5
False
>>> "5" < 7
Traceback (most recent call last):
  ...
TypeError: '<' not supported between instances of 'str' and 'int'
```

You will see this message if you forget to convert the result of `input()` to a number.

### Logical operators: and, or, not

Often one condition is not enough. For example, a promotion is for customers who spend at least Rp100,000 (Rp is the Indonesian rupiah) **and** have a membership card. For this, Python has three **logical operators**:

- `a and b` is `True` only if `a` and `b` are both `True`.
- `a or b` is `True` if at least one of `a` and `b` is `True`.
- `not a` flips the value: `not True` is `False`, and `not False` is `True`.

You can write all the possibilities in a **truth table**:

| `a` | `b` | `a and b` | `a or b` | `not a` |
|---|---|---|---|---|
| `True` | `True` | `True` | `True` | `False` |
| `True` | `False` | `False` | `True` | `False` |
| `False` | `True` | `False` | `True` | `True` |
| `False` | `False` | `False` | `False` | `True` |

Let's try it with real data:

```python
>>> total = 120000
>>> member = False
>>> total >= 100000 and member
False
>>> total >= 100000 or member
True
>>> not member
True
```

The order of evaluation is: comparisons first, then `not`, then `and`, then `or`, much like the order of arithmetic operations in Chapter 6. Instead of memorizing it, add parentheses to make your intention clear, for example `(a and b) or c`.

### Chained comparisons

To check whether a value lies between two limits, Python allows a short form that looks like math notation:

```python
>>> score = 87
>>> 0 <= score <= 100
True
>>> score = 120
>>> 0 <= score <= 100
False
```

The form `0 <= score <= 100` is called a **chained comparison**. It means exactly the same as `0 <= score and score <= 100`.

### The if statement

Now let's use a condition to choose a path. Create the file `temperature.py` and type:

```python
temperature = float(input("Body temperature (degrees Celsius): "))

if temperature >= 37.5:
    print("You have a fever.")
    print("Rest and drink plenty of water.")

print("Check finished.")
```

If the user types 36, the output is:

```text
Body temperature (degrees Celsius): 36
Check finished.
```

The two lines inside the `if` are skipped, because `36 >= 37.5` is `False`. Now run it again and type 38.2:

```python
temperature = float(input("Body temperature (degrees Celsius): "))

if temperature >= 37.5:
    print("You have a fever.")
    print("Rest and drink plenty of water.")

print("Check finished.")
```

Output:

```text
Body temperature (degrees Celsius): 38.2
You have a fever.
Rest and drink plenty of water.
Check finished.
```

Look at the parts of the `if` statement:

- The keyword `if`, followed by the condition, then a **colon** `:` at the end of the line.
- The lines below it, which are **indented** by 4 spaces. A group of lines with the same indentation is called a **block**. This block runs only if the condition is `True`.
- The first line that is back at the left edge, `print("Check finished.")`, is outside the block. It always runs, whatever the condition.

In Python, a block is marked **only** by indentation, so the spaces at the start of a line have a meaning. Use 4 spaces for each level. VS Code writes 4 spaces automatically when you press Tab in a `.py` file.

### if and else

To do something when the condition is false, use `else`:

```python
number = int(input("Type an integer: "))

if number % 2 == 0:
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")
```

Output:

```text
Type an integer: 7
7 is an odd number.
```

Remember from Chapter 6 that `%` gives the remainder of a division; an even number leaves remainder 0 when divided by 2.

The word `else` lines up with `if`, is followed by a colon, and has its own block. Of these two blocks, **exactly one** runs: never both, and never neither.

### elif: more than two possibilities

What if there are three paths or more? Use `elif`, short for *else if* ("otherwise, is it ..."). For example, a motorcycle taxi charges different fares by distance: up to 3 km Rp10,000, up to 10 km Rp20,000, and anything farther Rp35,000.

```python
distance = float(input("Distance (km): "))

if distance <= 3:
    fare = 10000
elif distance <= 10:
    fare = 20000
else:
    fare = 35000

print(f"Fare: Rp{fare:,}")
```

Output:

```text
Distance (km): 7
Fare: Rp20,000
```

Python checks the conditions from top to bottom. As soon as it finds the first condition that is `True`, it runs that block and **skips all the rest**.

If none of them is `True`, the `else` block runs. You may leave out the `else` at the end, and you may have any number of `elif` parts.

For a distance of 7 km, `7 <= 3` is false, so Python moves down to the `elif`. `7 <= 10` is true, so `fare = 20000`, and the `else` is skipped.

We do not need to write `distance > 3 and distance <= 10` in the `elif`, because if the program gets there, the distance must be more than 3.

That is why **the order of the checks matters**. What happens if you write each choice as a separate `if` instead of an `elif`? Each `if` is checked on its own, so several blocks can run:

```python
distance = float(input("Distance (km): "))

if distance <= 3:
    print("Fare Rp10,000")
if distance <= 10:
    print("Fare Rp20,000")
```

Output:

```text
Distance (km): 2
Fare Rp10,000
Fare Rp20,000
```

A distance of 2 km meets both conditions, so both messages are printed. Use `elif` when only one of the choices may happen.

### Nested conditionals

A block may contain another `if`. This is called a **nested if**. For example, a movie theater has a special price for students, but only on weekdays:

```python
student = input("Are you a student? (y/n): ").strip().lower()
day = input("What day is it? ").strip().lower()

if student == "y":
    if day != "saturday" and day != "sunday":
        print("Student price: Rp30,000")
    else:
        print("Regular price: Rp45,000")
else:
    print("Regular price: Rp45,000")
```

Output:

```text
Are you a student? (y/n): y
What day is it? tuesday
Student price: Rp30,000
```

The block of the inner `if` is indented by 8 spaces, because it is two levels deep. This program is correct, but the regular price message is written twice, and deeply nested conditionals are hard to read. We can **flatten** them by combining the conditions with `and`:

```python
student = input("Are you a student? (y/n): ").strip().lower()
day = input("What day is it? ").strip().lower()

if student == "y" and day != "saturday" and day != "sunday":
    print("Student price: Rp30,000")
else:
    print("Regular price: Rp45,000")
```

Output:

```text
Are you a student? (y/n): y
What day is it? sunday
Regular price: Rp45,000
```

A rule of thumb: if you write an `if` inside an `if` with no other code between them, try combining them with `and`. Nested conditionals are still useful when the inner check only makes sense after the outer condition is met, as in Example 4.

### Values that count as true or false

Python can also use values that are not booleans as conditions. The numbers `0` and `0.0` and the empty string `""` count as false; they are called **falsy**.

The empty list `[]` (you saw lists briefly in Chapter 7) is falsy too. Almost all other values count as true; they are called **truthy**. The function `bool()` shows how Python sees a value:

```python
>>> bool(0)
False
>>> bool("")
False
>>> bool(" ")
True
>>> bool("0")
True
>>> bool(-3)
True
```

`" "` (one space) and `"0"` are still truthy, because both are strings that are not empty. One use for this is to check whether the user typed anything:

```python
name = input("Your name: ").strip()

if name:
    print(f"Hello, {name}!")
else:
    print("The name cannot be empty.")
```

If the user just presses Enter, the output is:

```text
Your name: 
The name cannot be empty.
```

`if name:` means "if `name` is not empty", the same as `if name != "":`. Pick one of them and use it consistently.

### Summary

| Form | When to use it |
|---|---|
| `if condition:` | Do something only if the condition is true. |
| `if ... else:` | Two paths, exactly one runs. |
| `if ... elif ... else:` | Three paths or more; the first true condition wins. |
| `and`, `or`, `not` | Combine or flip conditions. |
| `a <= x <= b` | Check whether `x` lies between `a` and `b`. |

## Worked examples

As in Chapter 5, you write each program in VS Code, save it in the folder `learn-python`, and run it from the terminal. Move to that folder first:

```console
$ cd ~/learn-python
```

A program with several branches needs to be tested with several inputs, so that every branch runs at least once.

### Example 1: A letter grade from an exam score

**Problem.** A teacher wants to turn exam scores from 0 to 100 into letter grades. The rules: 85 and up is A, 70 to 84 is B, 55 to 69 is C, 40 to 54 is D, and below 40 is E.

**Plan.** Check from the highest limit to the lowest: is the score at least 85?

If not, is it at least 70? And so on. Because we check from the top, each `elif` only needs to mention its lower limit. Store the letter in `grade`, then print it once at the end.

```python
score = int(input("Enter a score (0-100): "))

if score >= 85:
    grade = "A"
elif score >= 70:
    grade = "B"
elif score >= 55:
    grade = "C"
elif score >= 40:
    grade = "D"
else:
    grade = "E"

print(f"Letter grade: {grade}")
```

Run it from the terminal and type 85:

```console
$ python3 grades.py
Enter a score (0-100): 85
Letter grade: A
```

![Figure 8.1](images/ch08-letter-grade-flow.png)

*Figure 8.1. Flowchart of the letter grade program: conditions are checked from the top, and the first true condition decides the result.*

**Explanation.** In Figure 8.1, each diamond is one condition. The "Yes" arrow leads to the assignment of the letter, then straight to `print`. The "No" arrow goes down to the next condition. So a score of 92 stops at the first check, even though 92 is also greater than 70.

**Check.** Test values exactly at a limit and just below it, because that is where mistakes happen most often. A score of 84 must give B:

```console
$ python3 grades.py
Enter a score (0-100): 84
Letter grade: B
```

Also try 0 (E), 39 (E), 40 (D), and 100 (A). This program does not reject a score like 150 yet; Example 4 shows how to do that.

### Example 2: Parking fees

**Problem.** A parking lot charges the following fees. Motorcycles: Rp2,000 for the first 2 hours, then Rp1,000 for each additional hour. Cars: Rp5,000 for the first hour, then Rp3,000 for each additional hour. Parking time is counted in whole hours, at least 1 hour. Other types of vehicles are rejected.

**Plan.** Tidy up the vehicle type with `strip().lower()` so that "Motorcycle " is still recognized, and read the parking time as an `int`. Motorcycle: start from 2000, and add to the fee if it is more than 2 hours. Car: 5000 plus `(hours - 1) * 3000`. Anything else: reject.

```python
vehicle = input("Vehicle type (motorcycle/car): ").strip().lower()
hours = int(input("Parking time (hours): "))

if vehicle == "motorcycle":
    fee = 2000
    if hours > 2:
        fee = fee + (hours - 2) * 1000
    print(f"Parking fee: Rp{fee:,}")
elif vehicle == "car":
    fee = 5000 + (hours - 1) * 3000
    print(f"Parking fee: Rp{fee:,}")
else:
    print("Unknown vehicle type.")
```

```console
$ python3 parking.py
Vehicle type (motorcycle/car): Motorcycle 
Parking time (hours): 5
Parking fee: Rp5,000
```

**Explanation.** A motorcycle for 5 hours: Rp2,000 plus 3 additional hours × Rp1,000, so Rp5,000. The pattern is "start with a value, then adjust it": put the base value in `fee`, then an `if` without an `else` adds to the fee only when needed.

**Check.** Test every branch: a motorcycle for 1 and 2 hours (Rp2,000), a car for 1 hour (Rp5,000), a car for 4 hours (Rp14,000), and an unknown type:

```console
$ python3 parking.py
Vehicle type (motorcycle/car): car
Parking time (hours): 4
Parking fee: Rp14,000
```

```console
$ python3 parking.py
Vehicle type (motorcycle/car): bicycle
Parking time (hours): 3
Unknown vehicle type.
```

The `print` line for the fee appears twice. Functions, in Chapter 10, will remove repetition like this.

### Example 3: Leap years

**Problem.** A leap year has 366 days. The rules: a year divisible by 4 is a leap year, **except** when it is divisible by 100. But a year divisible by 400 is still a leap year. So 2024 is a leap year, 2023 is not, 1900 is not, and 2000 is.

**Plan.** "Divisible by 4" means `year % 4 == 0`. You can write the rules in nested form, exactly as the sentences say: check 4, then inside that check 100, then inside that check 400.

```python
year = int(input("Year: "))

if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print(f"{year} is a leap year.")
        else:
            print(f"{year} is not a leap year.")
    else:
        print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
```

Output:

```text
Year: 1900
1900 is not a leap year.
```

This program is correct, but it is nested three levels deep and has four message lines. Let's flatten it. A year is a leap year if it is divisible by 4 but not divisible by 100, **or** if it is divisible by 400. That sentence translates directly into code:

```python
year = int(input("Year: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
```

Output:

```text
Year: 2000
2000 is a leap year.
```

**Check.** A quick way to try many years is to type the condition in interactive mode:

```python
>>> year = 2024
>>> (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
True
>>> year = 2023
>>> (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
False
>>> year = 1900
>>> (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
False
```

Together with 2000, these four years cover all four paths through the rules. The parentheses around the `and` part are not required, because `and` is evaluated before `or`, but they make the intention clear.

### Example 4: Validating input

**Problem.** A swimming class accepts children aged 5 to 12. Ages 5 to 8 go to the Junior Group, and 9 to 12 go to the Senior Group. The program must refuse politely if the user types something that is not a number, for example "eight".

**Plan.** If we simply write `int(input())` and the user types "eight", the program stops with a `ValueError` (Chapter 6). So read the input as text first and check it with `isdigit()` from Chapter 7, which is `True` if the string is not empty and contains only digits.

Once it passes, convert it to an `int` and check the limits. A nested conditional is the right choice here, because we can only check the age limits after we are sure that the input is a number.

```python
text = input("Child's age: ").strip()

if not text.isdigit():
    print("The age must be a whole number, for example 8.")
else:
    age = int(text)
    if age < 5 or age > 12:
        print("Sorry, this class is for ages 5 to 12.")
    elif age <= 8:
        print("Registered in the Junior Group.")
    else:
        print("Registered in the Senior Group.")
```

```console
$ python3 swimming.py
Child's age: eight
The age must be a whole number, for example 8.
```

```console
$ python3 swimming.py
Child's age:  7
Registered in the Junior Group.
```

**Explanation.** `not text.isdigit()` is true if the text is **not** a number. Then `age < 5 or age > 12` catches all ages outside the limits at once, so `elif age <= 8` only needs to check the upper limit of the Junior Group.

**Check.** Also try 15 and 4 (rejected), 5 and 12 (edge cases that are accepted), 9 (Senior Group), and empty input. Empty input and "-3" are rejected by `isdigit()`, because an empty string has no digits and a minus sign is not a digit.

## Partially worked examples

Fill in each `___`, save, then run the program and test it with several inputs. Then open the answer below the example.

### Example A

A stationery store gives a 10% discount on purchases of at least Rp50,000, and a 20% discount on purchases of at least Rp100,000. Complete the program below. Example: a purchase of 120000 gives "Amount due: Rp96,000".

```python
total = int(input("Total purchase: "))

if total ___ 100000:
    discount = 20
___ total >= 50000:
    discount = 10
___:
    discount = 0

due = total - total * discount // 100
print(f"Amount due: Rp{due:,}")
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `>=`; `elif`; `else`.

```python
total = int(input("Total purchase: "))

if total >= 100000:
    discount = 20
elif total >= 50000:
    discount = 10
else:
    discount = 0

due = total - total * discount // 100
print(f"Amount due: Rp{due:,}")
```

Sample run:

```text
Total purchase: 120000
Amount due: Rp96,000
```

</details>

### Example B

The program below decides whether a point in the coordinate plane lies inside a box. The box is bounded by x from 0 to 10 and y from 0 to 5, including the edges. Example: x = 4 and y = 6 give "Outside the box."

```python
x = float(input("x: "))
y = float(input("y: "))

if 0 <= x <= ___ ___ 0 <= y <= 5:
    print("Inside the box.")
___:
    print("Outside the box.")
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `10`; `and`; `else`.

```python
x = float(input("x: "))
y = float(input("y: "))

if 0 <= x <= 10 and 0 <= y <= 5:
    print("Inside the box.")
else:
    print("Outside the box.")
```

Sample run:

```text
x: 4
y: 6
Outside the box.
```

</details>

## Common mistakes

**Using `=` inside an `if`.**

This is the most common mistake. The writer means to ask a question but writes an assignment. Suppose the file `try_it.py` contains:

```python
score = 80
if score = 80:
    print("Exactly 80")
```

The result of `python3 try_it.py`:

```text
  File "/home/alex/learn-python/try_it.py", line 2
    if score = 80:
       ^^^^^^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

Read error messages from bottom to top (Chapter 5). The last line names the type of error and guesses what you meant: maybe `==` (`:=` is another feature that we do not cover here).

Above it are the line number and `^` marks under the part that is wrong. Correct version: `if score == 80:`.

**Forgetting the colon.**

Every `if`, `elif`, and `else` line must end with `:`.

```python
score = 80
if score > 70
    print("Passed")
```

The result of `python3 try_it.py`:

```text
  File "/home/alex/learn-python/try_it.py", line 2
    if score > 70
                 ^
SyntaxError: expected ':'
```

`expected ':'` means "there should be a colon here", and the `^` points to the end of line 2. Correct version: `if score > 70:`.

**Inconsistent indentation.**

The block under an `if` must be indented, and all lines in the same block must be indented by the same amount.

```python
score = 80
if score > 70:
    print("Passed")
  print("Congratulations")
```

The result of `python3 try_it.py`:

```text
  File "/home/alex/learn-python/try_it.py", line 4
    print("Congratulations")
                            ^
IndentationError: unindent does not match any outer indentation level
```

Line 4 is indented by 2 spaces, which matches neither the `if` block (4 spaces) nor the left edge. Python cannot tell which block the line belongs to.

If the line under the `if` is not indented at all, the message is `IndentationError: expected an indented block after 'if' statement on line 2`.

To fix it, use exactly 4 spaces per level, and do not mix spaces with Tab characters.

**`elif` in the wrong order.**

This program causes no error at all, but the result is wrong:

```python
score = int(input("Score: "))
if score >= 40:
    print("D")
elif score >= 85:
    print("A")
else:
    print("E")
```

With the input 92, the output is:

```text
Score: 92
D
```

A score of 92 meets `score >= 40`, so Python stops there. This is a **logic error**: the program runs, but it does not do what you meant.

The fix: if every condition has the form "at least this much", order them from the highest limit to the lowest, as in Example 1.

**Writing `x == 1 or 2`.**

In everyday language we say "if the answer is yes or y". But the code below does not mean that:

```python
>>> answer = "no"
>>> answer == "yes" or "y"
'y'
>>> bool(answer == "yes" or "y")
True
```

Python reads it as `(answer == "yes") or "y"`. The left part is `False`, so `or` takes the right part, the string `"y"`, which is truthy. As a result, `if answer == "yes" or "y":` is **always** true. Correct version: `if answer == "yes" or answer == "y":`.

**Comparing the result of `input()` with a number.**

`input()` always gives a string (Chapter 6).

```python
age = input("Age: ")
if age >= 17:
    print("You can apply for an ID card.")
```

The result of `python3 try_it.py` with the input `20`:

```text
Age: 20
Traceback (most recent call last):
  File "/home/alex/learn-python/try_it.py", line 2, in <module>
    if age >= 17:
       ^^^^^^^^^
TypeError: '>=' not supported between instances of 'str' and 'int'
```

Correct version: `age = int(input("Age: "))`. Even sneakier is `if age == 17:` without `int()`: there is no error, but the condition is always `False`, because `"17"` is never equal to `17`.

## Recall check

Write your answers without looking, then check them against the first part of this chapter.

- What is the difference between `x = 5` and `x == 5`? Which one gives `True` or `False`?
- Write the truth tables for `and` and `or`.
- How does Python mark the block of code that belongs to an `if`? How many spaces are recommended?
- In a chain of `if`, `elif`, `elif`, `else`, what is the largest number of blocks that can run? When does the `else` block run?
- Name three values that Python treats as false (falsy).
- Why does `"10" < "9"` give `True`?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Predict the result of each expression before you type it in interactive mode:

(a) `7 > 3`,  
(b) `5 == 5.0`,  
(c) `"a" != "A"`,  
(d) `3 >= 4`,  
(e) `"coffee" < "Coffee"`.

<details>
<summary>Answer 1</summary>

(a) `True`,  
(b) `True`,  
(c) `True`,  
(d) `False`,  
(e) `False`.

```python
>>> 7 > 3
True
>>> 5 == 5.0
True
>>> "a" != "A"
True
>>> 3 >= 4
False
>>> "coffee" < "Coffee"
False
```

The number code of `"c"` is greater than that of `"C"`, so `"coffee"` is not smaller than `"Coffee"`.

</details>

**2.** Predict the result of each expression:

(a) `True and False`,  
(b) `not (5 > 2)`,  
(c) `False or 3 < 4`,  
(d) `2 < 1 or not False`,  
(e) `1 < 5 < 3`.

<details>
<summary>Answer 2</summary>

(a) `False`,  
(b) `False`,  
(c) `True`,  
(d) `True`,  
(e) `False`.

```python
>>> True and False
False
>>> not (5 > 2)
False
>>> False or 3 < 4
True
>>> 2 < 1 or not False
True
>>> 1 < 5 < 3
False
```

In (d), `not False` is `True`, so the `or` is `True`. In (e), the chained comparison means `1 < 5 and 5 < 3`, and the second part is false.

</details>

**3.** Write a program that reads the room temperature (an integer). If it is more than 30, print "Turn on the fan." If not, print "The temperature is comfortable." Example: the input 32 gives "Turn on the fan."

<details>
<summary>Answer 3</summary>

One possible answer:

```python
temperature = int(input("Room temperature: "))

if temperature > 30:
    print("Turn on the fan.")
else:
    print("The temperature is comfortable.")
```

Sample run:

```text
Room temperature: 32
Turn on the fan.
```

With 30, the result is "The temperature is comfortable.", because 30 is not more than 30.

</details>

**4.** The program below contains two mistakes. Find them and fix them.

```python
stock = int(input("Items in stock: "))
if stock = 0
    print("Out of stock.")
else:
    print("In stock.")
```

<details>
<summary>Answer 4</summary>

The mistakes: `=` should be `==`, and the `if` line does not end with a colon.

```python
stock = int(input("Items in stock: "))
if stock == 0:
    print("Out of stock.")
else:
    print("In stock.")
```

Sample run:

```text
Items in stock: 0
Out of stock.
```

Python reports only the first syntax error, so after you fix one, run the program again.

</details>

### Medium

**5.** Predict the output of this program before you run it.

```python
score = 65
if score >= 50:
    print("fair")
elif score >= 60:
    print("good")
if score >= 60:
    print("passed")
else:
    print("retake")
print("done")
```

<details>
<summary>Answer 5</summary>

Output:

```text
fair
passed
done
```

The first chain stops at `score >= 50`, so "good" is not printed. The `if score >= 60:` after it is a new `if`, so it is checked separately.

</details>

**6.** Museum ticket prices: children under 12 pay Rp10,000, seniors aged 60 and over pay Rp15,000, everyone else pays Rp25,000. Write a program that reads an age and prints the price. Example: the input 65 gives "Ticket price: Rp15,000".

<details>
<summary>Answer 6</summary>

One possible answer:

```python
age = int(input("Age: "))

if age < 12:
    price = 10000
elif age >= 60:
    price = 15000
else:
    price = 25000

print(f"Ticket price: Rp{price:,}")
```

Sample run:

```text
Age: 65
Ticket price: Rp15,000
```

Also test the edge cases 11, 12, 59, and 60. You may swap the order of the `if` and the `elif` here, because the two conditions are never true at the same time.

</details>

**7.** Flatten the nested conditional below into one `if` and one `else` that give the same result for every input. Explain why the two versions are equivalent.

```python
if raining == "no":
    if temperature < 33:
        print("Let's go cycling.")
    else:
        print("Stay home.")
else:
    print("Stay home.")
```

<details>
<summary>Answer 7</summary>

The flat version:

```python
if raining == "no" and temperature < 33:
    print("Let's go cycling.")
else:
    print("Stay home.")
```

In the nested version, "Let's go cycling." is printed only if both conditions are true; in every other case "Stay home." is printed. That is exactly what `and` means.

</details>

**8.** A coffee shop has a coupon code `SAVE10` that takes 10% off. Write a program that reads the total purchase (an integer) and a coupon code. The coupon must be accepted even if it is typed in lowercase or with extra spaces.

If the coupon matches, print the price after the discount; if not, print "Coupon not valid." and then the full price. Example: the inputs 45000 and " save10" give "Amount due: Rp40,500".

<details>
<summary>Answer 8</summary>

One possible answer:

```python
total = int(input("Total purchase: "))
coupon = input("Coupon code: ").strip().upper()

if coupon == "SAVE10":
    due = total - total * 10 // 100
else:
    print("Coupon not valid.")
    due = total

print(f"Amount due: Rp{due:,}")
```

Sample run:

```text
Total purchase: 45000
Coupon code:  save10
Amount due: Rp40,500
```

`strip().upper()` turns " save10" into "SAVE10". The discount is calculated with `//` so that the result is an integer; `total * 0.9` is also correct, but its result is a `float` (40500.0).

</details>

### Challenging

**9.** A delivery company charges the following rates. Within the city: Rp10,000 for the first 1 kg and Rp4,000 for each additional kg.

Outside the city: Rp18,000 for the first 1 kg and Rp7,000 for each additional kg. The weight is given in whole kg, at least 1.

Write a program that reads the zone (`inside` or `outside`) and the weight, then prints the cost. Any other zone is rejected with the message "Unknown zone." Example: the inputs `outside` and 3 give "Shipping cost: Rp32,000".

<details>
<summary>Answer 9</summary>

One possible answer:

```python
zone = input("Zone (inside/outside): ").strip().lower()
weight = int(input("Weight (kg): "))

if zone == "inside":
    cost = 10000 + (weight - 1) * 4000
elif zone == "outside":
    cost = 18000 + (weight - 1) * 7000
else:
    cost = 0

if cost == 0:
    print("Unknown zone.")
else:
    print(f"Shipping cost: Rp{cost:,}")
```

Sample run:

```text
Zone (inside/outside): outside
Weight (kg): 3
Shipping cost: Rp32,000
```

Outside the city, 3 kg: Rp18,000 + 2 × Rp7,000 = Rp32,000. The value 0 serves as a sign that the zone is unknown, because a valid cost is never 0. Printing in each branch, as in Example 2, is also correct.

</details>

**10.** The program below should print a wind category: below 20 km/h "calm", 20 to 49 "moderate", 50 and up "strong". But for 70 the result is "moderate", and "Warning!" is always printed. Find both bugs, explain them, then fix them.

```python
speed = int(input("Wind speed (km/h): "))
answer = input("Show the warning? (yes/y/no): ")

if speed >= 20:
    print("moderate")
elif speed >= 50:
    print("strong")
else:
    print("calm")

if answer == "yes" or "y":
    print("Warning!")
```

<details>
<summary>Answer 10</summary>

First bug: the order of the conditions; 70 meets `speed >= 20`, so `>= 50` is never checked. Second bug: `answer == "yes" or "y"` is always truthy because the string `"y"` is not empty. Correct version:

```python
speed = int(input("Wind speed (km/h): "))
answer = input("Show the warning? (yes/y/no): ")

if speed >= 50:
    print("strong")
elif speed >= 20:
    print("moderate")
else:
    print("calm")

if answer == "yes" or answer == "y":
    print("Warning!")
```

Sample run:

```text
Wind speed (km/h): 70
Show the warning? (yes/y/no): no
strong
```

</details>

**11.** Three numbers can be the side lengths of a triangle only if the sum of any two sides is greater than the third side. Write a program that reads three positive integers.

If they cannot form a triangle, print "Not a triangle." If they can, print the type: "Equilateral triangle" (all three sides equal), "Isosceles triangle" (exactly two sides equal), or "Scalene triangle".

Example: 5, 5, 8 gives "Isosceles triangle"; 1, 2, 3 gives "Not a triangle."

<details>
<summary>Answer 11</summary>

One possible answer:

```python
a = int(input("Side a: "))
b = int(input("Side b: "))
c = int(input("Side c: "))

if a + b <= c or a + c <= b or b + c <= a:
    print("Not a triangle.")
elif a == b == c:
    print("Equilateral triangle")
elif a == b or b == c or a == c:
    print("Isosceles triangle")
else:
    print("Scalene triangle")
```

Sample run:

```text
Side a: 5
Side b: 5
Side c: 8
Isosceles triangle
```

The first condition is the opposite of the triangle rule: one pair whose sum is not greater than the third side is enough. You must check for equilateral before isosceles, because an equilateral triangle also meets `a == b`.

</details>

**12.** Write a simple calculator that reads a first number, an operator (`+`, `-`, `*`, or `/`), and a second number, then prints the result.

If the operator is `/` and the second number is 0, print "Cannot divide by zero." If the operator is unknown, print "Unknown operator." Example: the inputs 10, `/`, 4 give "Result: 2.5".

<details>
<summary>Answer 12</summary>

One possible answer:

```python
a = float(input("First number: "))
op = input("Operator (+ - * /): ").strip()
b = float(input("Second number: "))

if op == "+":
    print(f"Result: {a + b}")
elif op == "-":
    print(f"Result: {a - b}")
elif op == "*":
    print(f"Result: {a * b}")
elif op == "/":
    if b == 0:
        print("Cannot divide by zero.")
    else:
        print(f"Result: {a / b}")
else:
    print("Unknown operator.")
```

Sample run:

```text
First number: 10
Operator (+ - * /): /
Second number: 4
Result: 2.5
```

You must check `b == 0` before dividing; without it, the program stops with a `ZeroDivisionError`. A nested conditional makes sense here, because zero is only a problem for `/`.

</details>

### Mixed review

**13.** (Chapter 7) Predict the output of this program.

```python
city = "  yogyakarta "
c = city.strip()
print(c[:4].upper())
print(c[-5:])
print(len(c), c.count("a"))
```

<details>
<summary>Answer 13</summary>

Output:

```text
YOGY
karta
10 3
```

After `strip()`, `c` is `"yogyakarta"` (10 characters, three letters `a`). `c[-5:]` is the last five characters, `"karta"`.

</details>

**14.** (Chapter 4) The file `sales.csv` contains the sales records of a small shop, one transaction per line, in the format `date,item,quantity`. Write one terminal command that counts how many lines contain the word `coffee`, ignoring uppercase and lowercase.

```text
date,item,quantity
2026-12-01,coffee,3
2026-12-01,tea,2
2026-12-02,Milk Coffee,1
2026-12-02,bread,4
2026-12-03,COFFEE,2
```

<details>
<summary>Answer 14</summary>

The command is `grep -i -c coffee sales.csv`.

```console
$ grep -i -c coffee sales.csv
3
```

`-i` ignores the difference between uppercase and lowercase, and `-c` counts the matching lines. Another way: `grep -i coffee sales.csv | wc -l`.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [CS50P Week 1, Conditionals](https://cs50.harvard.edu/python/weeks/1/)
- [Official Python tutorial, 4.1 if Statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)

---

[← Chapter 7](07-text-strings.md) · [All chapters](README.md) · [Chapter 9 →](09-loops.md)
