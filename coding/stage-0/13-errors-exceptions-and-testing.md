# Chapter 13. Errors, exceptions, and testing

[← Chapter 12](12-dictionaries-and-sets.md) · [All chapters](README.md) · [Chapter 14 →](14-files-and-modules.md)

> [!NOTE]
> After this chapter, you can tell three kinds of errors apart, read a long traceback, and hunt for bugs in an orderly way. You can also catch exceptions with `try` and `except`, reject invalid input with `raise`, and write automated tests with `assert` and `pytest`.
>
> **Prerequisites:** Chapters 2 to 4 (the terminal) and Chapters 5 to 12, especially Chapter 8 (conditionals), Chapter 9 (loops), and Chapter 10 (functions).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Three kinds of errors](#three-kinds-of-errors)
  - [Exceptions you have already met](#exceptions-you-have-already-met)
  - [Reading a long traceback](#reading-a-long-traceback)
  - [Catching exceptions with try and except](#catching-exceptions-with-try-and-except)
  - [Several excepts, else, and finally](#several-excepts-else-and-finally)
  - [Raising your own exceptions with raise](#raising-your-own-exceptions-with-raise)
  - [Hunting for bugs in an orderly way](#hunting-for-bugs-in-an-orderly-way)
  - [Testing with assert](#testing-with-assert)
  - [Normal cases and edge cases](#normal-cases-and-edge-cases)
  - [pytest: running many tests at once](#pytest-running-many-tests-at-once)
  - [Reading the report of a failed test](#reading-the-report-of-a-failed-test)
  - [Write the tests first](#write-the-tests-first)
- [Worked examples](#worked-examples)
  - [Example 1: Asking for an age until it is valid](#example-1-asking-for-an-age-until-it-is-valid)
  - [Example 2: A discount function that rejects invalid percentages](#example-2-a-discount-function-that-rejects-invalid-percentages)
  - [Example 3: Testing the letter grade function with pytest](#example-3-testing-the-letter-grade-function-with-pytest)
  - [Example 4: Reading a three-level traceback at a food stall](#example-4-reading-a-three-level-traceback-at-a-food-stall)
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

The programs you write will often be wrong, and that is normal. Even experienced programmers spend a lot of time reading error messages and hunting for **bugs** (mistakes in a program). The difference is that they work in an orderly way. This chapter teaches you that way of working.

Users also often type things you did not expect, such as "twenty" when you asked for a number. A good program does not simply crash. It politely asks again.

Then there is **automated testing**: small pieces of code that check your code every time you run them.

Almost every real project, including the machine learning libraries you will use later, has many tests like this. Tests give you the courage to change code, because new mistakes show up right away.

## Core concepts

First, prepare a working folder for this chapter.

```console
$ mkdir ch13
$ cd ch13
$ pwd
/home/alex/ch13
```

### Three kinds of errors

A **syntax error** happens when the code breaks Python's writing rules, for example when a parenthesis is not closed. Python checks the whole file before it runs the first line.

As a result, a program with a syntax error does not run at all. Save the following program as `syntax.py`, then run it.

```python
print("Start")
print("Done"
```

The result:

```text
  File "/home/alex/ch13/syntax.py", line 2
    print("Done"
         ^
SyntaxError: '(' was never closed
```

Notice that the word "Start" is not printed, even though the first line is correct. The message means that an opening parenthesis has no matching closing parenthesis.

An **exception** is an error that appears while the program is running. The code is valid, but one step cannot be done, such as dividing by zero. The lines before that step have already run.

```python
print("Start")
print(10 / 0)
print("Done")
```

The result:

```text
Start
Traceback (most recent call last):
  File "/home/alex/ch13/exception.py", line 2, in <module>
    print(10 / 0)
          ~~~^~~
ZeroDivisionError: division by zero
```

This time "Start" is printed, and then the program stops at line 2. Line 3 never runs.

A **logic error** is the sneakiest kind. The program runs to the end without any message, but the result is wrong. Python cannot tell you about it, because Python does not know what you meant.

```python
score_1 = 80
score_2 = 90
average = score_1 + score_2 / 2
print(average)
```

The output:

```text
125.0
```

The average of 80 and 90 should be 85. Remember the order of operations from Chapter 6: division is done before addition, so the program computed 80 + 45. The fix is to use parentheses: `average = (score_1 + score_2) / 2`.

![Figure 13.1](images/ch13-three-kinds-of-errors.png)

*Figure 13.1. Three kinds of errors and when each one is discovered.*

| Kind | When you find out | The sign |
|---|---|---|
| Syntax error | before the program runs | `SyntaxError`, no line is run |
| Exception | when a certain line is run | a traceback, the program stops at that line |
| Logic error | only if you check the result | no message, the result is wrong |

### Exceptions you have already met

Every exception has a type name, and you have already met many of them. Type the following examples in Python's interactive mode. The `...` line in the middle of each traceback stands for lines we left out. On your screen, you will see `File` lines there.

```python
>>> int("twenty")
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: 'twenty'
>>> "Age: " + 25
Traceback (most recent call last):
  ...
TypeError: can only concatenate str (not "int") to str
>>> [10, 20, 30][3]
Traceback (most recent call last):
  ...
IndexError: list index out of range
>>> {"tea": 3000}["coffee"]
Traceback (most recent call last):
  ...
KeyError: 'coffee'
>>> 15000 / 0
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

| Exception | Meaning | Example cause |
|---|---|---|
| `ValueError` | the value has the right type, but its content does not fit | `int("twenty")` |
| `TypeError` | the value has the wrong type for that operation | `"Age: " + 25` |
| `NameError` | the name has not been created or is misspelled | `prnt("hello")` |
| `IndexError` | the index is outside the length of the list or string | `[10, 20, 30][3]` |
| `KeyError` | the key is not in the dictionary | `{"tea": 3000}["coffee"]` |
| `ZeroDivisionError` | division or remainder by zero | `15000 / 0` |
| `FileNotFoundError` | the file you tried to open does not exist | covered in Chapter 14 |

### Reading a long traceback

In Chapter 5 you read a short traceback. When a function calls another function, the traceback gets longer. Save this program as `average.py`.

```python
def add_up(numbers):
    total = 0
    for x in numbers:
        total += x
    return total


def average(numbers):
    return add_up(numbers) / len(numbers)


scores = []
print("Computing the average...")
print(average(scores))
```

The result:

```text
Computing the average...
Traceback (most recent call last):
  File "/home/alex/ch13/average.py", line 14, in <module>
    print(average(scores))
          ~~~~~~~^^^^^^^^
  File "/home/alex/ch13/average.py", line 9, in average
    return add_up(numbers) / len(numbers)
           ~~~~~~~~~~~~~~~~^~~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

The phrase *most recent call last* tells you that the latest call is at the very bottom. So read from the bottom up:

1. The last line gives the type and the message: `ZeroDivisionError`, there was a division by zero.
2. The lowest `File` block shows where it happened: line 9, inside the function `average`.
3. The block above it shows who called that function: line 14, in the main part of the program (`<module>`).

The `~` and `^` marks under the code point to the part that caused trouble. Here the `^` is under the `/`. From this you can conclude that `len(numbers)` is 0, because the list `scores` is empty.

### Catching exceptions with try and except

The following program asks for an age. Save it as `age.py`, run it, then type `twenty`. The program crashes at once.

```python
age = int(input("Your age: "))
print(f"Next year you will be {age + 1} years old.")
```

The result:

```text
Your age: twenty
Traceback (most recent call last):
  File "/home/alex/ch13/age.py", line 1, in <module>
    age = int(input("Your age: "))
ValueError: invalid literal for int() with base 10: 'twenty'
```

In Python terms, the function `int()` **raises** a `ValueError` exception. We can **catch** that exception with the pair `try` and `except`.

```python
text = input("Your age: ")
try:
    age = int(text)
    print(f"Next year you will be {age + 1} years old.")
except ValueError:
    print("That is not a whole number.")
print("Thank you.")
```

The output:

```text
Your age: twenty
That is not a whole number.
Thank you.
```

If the user types `25`, the output looks like this.

```python
text = input("Your age: ")
try:
    age = int(text)
    print(f"Next year you will be {age + 1} years old.")
except ValueError:
    print("That is not a whole number.")
print("Thank you.")
```

The output:

```text
Your age: 25
Next year you will be 26 years old.
Thank you.
```

Here is how it works:

- Python tries to run the `try` block line by line. The block is marked by indentation, just like `if` in Chapter 8.
- If a line raises an exception whose type matches the `except`, the rest of the `try` block is skipped. Python jumps to the `except` block.
- If there is no exception, the `except` block is skipped.
- After that, the program continues with the line after the whole `try`. That is why "Thank you." is always printed.
- If the exception is of another type, `except ValueError` does not catch it. The program still stops with a traceback.

![Figure 13.2](images/ch13-try-except-flow.png)

*Figure 13.2. The flow of try, except, else, and finally.*

Put only the lines that can actually fail inside `try`. The smaller the `try` block, the clearer it is which exception you are catching.

### Several excepts, else, and finally

One `try` may have several `except` blocks for different types. The following function splits the bill for a shared meal, as in Chapter 6, but its input is text (Rp is the Indonesian rupiah).

```python
def split_bill(total_text, people_text):
    try:
        total = int(total_text)
        people = int(people_text)
        share = total // people
    except ValueError:
        return "The input must be whole numbers."
    except ZeroDivisionError:
        return "The number of people cannot be zero."
    else:
        return f"Each person pays Rp{share:,}."


print(split_bill("150000", "3"))
print(split_bill("150k", "3"))
print(split_bill("150000", "0"))
```

The output:

```text
Each person pays Rp50,000.
The input must be whole numbers.
The number of people cannot be zero.
```

The `else` block runs only if the `try` block finishes without an exception. Here, `else` holds the step that should happen only after all the numbers have been computed successfully.

There is also a `finally` block, which **always** runs, whether there was an exception or not. `finally` is usually used to clean something up, such as closing a file (Chapter 14).

The next example also shows two new things. First, you may list several exception types at once as a tuple (Chapter 11). Second, `as error` stores the exception in the variable `error`, so you can print its message.

```python
for text in ["4", "zero", "0"]:
    try:
        print(12 / int(text))
    except (ValueError, ZeroDivisionError) as error:
        print("Cannot compute:", error)
    finally:
        print("Finished trying", text)
```

The output:

```text
3.0
Finished trying 4
Cannot compute: invalid literal for int() with base 10: 'zero'
Finished trying zero
Cannot compute: division by zero
Finished trying 0
```

One important warning: do not write `except:` without a type name. That form catches **every** exception, including a misspelled variable name. Your bug then stays hidden. The Common mistakes section shows an example.

### Raising your own exceptions with raise

Your own functions may also reject input that makes no sense. You do this with the `raise` statement, followed by the exception type and its message.

```python
>>> def ride_fare(distance_km):
...     if distance_km < 0:
...         raise ValueError("distance cannot be negative")
...     return 5000 + 2500 * distance_km
...
>>> ride_fare(4)
15000
>>> ride_fare(-2)
Traceback (most recent call last):
  ...
ValueError: distance cannot be negative
```

Why not just use `print("wrong distance")`? With `print`, the function still returns something (`None`, Chapter 10), and the program keeps running with a wrong value. With `raise`, the function stops right there, and its caller can catch the exception with `try`.

Use `ValueError` when the value has the right type but its content is not valid. That is the case here: the distance is indeed a number, but a negative number makes no sense for a distance.

### Hunting for bugs in an orderly way

Looking for bugs is called **debugging**. Do not guess while changing the code at random. Follow these steps:

1. Read the error message from the bottom. Note the type, the message, and the line number.
2. Look at the values of variables by putting `print()` at the places you suspect.
3. Simplify the case. Try the smallest input that still triggers the bug.
4. Explain your code out loud, line by line, as if to a rubber duck on your desk. This is known as *rubber duck debugging*. While explaining, you will often suddenly see the mistake yourself.

Here is an example of a logic error. This function should add up shopping prices.

```python
def shopping_total(prices):
    for price in prices:
        total = 0
        total += price
    return total


print(shopping_total([12000, 5000, 3000]))
```

The output:

```text
3000
```

The correct result is 20000. There is no error message, so we use step 2: print the values inside the loop.

```python
def shopping_total(prices):
    for price in prices:
        total = 0
        total += price
        print("price:", price, "total:", total)
    return total


print(shopping_total([12000, 5000, 3000]))
```

The output:

```text
price: 12000 total: 12000
price: 5000 total: 5000
price: 3000 total: 3000
3000
```

Now it is clear: `total` goes back to 0 in every round. The line `total = 0` must move up, before the `for`. This is the accumulator pattern from Chapter 9. Once you have found the bug, delete the helper `print` again.

### Testing with assert

The `assert` statement checks a condition. If the condition is `True`, nothing happens. If it is `False`, Python raises an `AssertionError`. You may add a message after a comma.

```python
>>> assert 2 + 2 == 4
>>> assert 2 + 2 == 5
Traceback (most recent call last):
  ...
AssertionError
>>> assert 2 + 2 == 5, "wrong arithmetic"
Traceback (most recent call last):
  ...
AssertionError: wrong arithmetic
```

With `assert`, you can write a **test function**: a function that calls another function with certain input and checks the result.

```python
def ride_fare(distance_km):
    if distance_km < 0:
        raise ValueError("distance cannot be negative")
    return 5000 + 2500 * distance_km


def test_ride_fare():
    assert ride_fare(4) == 15000
    assert ride_fare(10) == 30000
    assert ride_fare(0) == 5000
    print("All tests passed.")


test_ride_fare()
```

The output:

```text
All tests passed.
```

Every time you change `ride_fare`, run its tests again. If something breaks, the `AssertionError` points straight to the test line that failed.

### Normal cases and edge cases

Good tests do not try just one input. Think about three groups of input:

- **Normal cases**: reasonable input, such as a distance of 4 km.
- **Edge cases**: input right at a boundary, such as a distance of 0, an empty list, or a score of exactly 85 when grade A starts at 85. Bugs hide here most often, for example a `>` that should be `>=`.
- **Invalid cases**: input that must be rejected, such as a negative distance. Test that the function really raises an exception.

### pytest: running many tests at once

Calling test functions one by one soon becomes a chore. **pytest** is a program that finds all your test functions, runs them, and then gives you a report.

pytest does not come with Python, so you need to install it once over the internet with **pip** (Python's own package installer). Chapter 14 covers pip in more detail. On Windows, replace `python3` with `python` or `py`.

```console
$ python3 -m pip install pytest
$ python3 -m pytest --version
```

The first command prints a few lines about the download. The second command prints the pytest version, a sign that the installation worked.

On some Linux and Mac computers, the first command is refused with the message `error: externally-managed-environment`. It means the system does not allow packages to be installed into its own copy of Python.

The way out is a **virtual environment**, a folder that holds Python and the packages for one project only. The steps are in Chapter 14, in the section "Third-party packages, pip, and virtual environments". That section is short, and you may read it now.

pytest has two naming rules. The name of a test file must start with `test_` (pytest also accepts names that end in `_test.py`), and the name of a test function must start with `test_` too. Inside a test function, `assert` is all you need. Let's create a small project folder.

```console
$ mkdir ride
$ cd ride
```

Save the function in the file `ride.py`:

```python
def ride_fare(distance_km):
    if distance_km < 0:
        raise ValueError("distance cannot be negative")
    return 5000 + 2500 * distance_km
```

Then save its tests in the file `test_ride.py` in the same folder:

```python
import pytest
from ride import ride_fare


def test_normal_distance():
    assert ride_fare(4) == 15000


def test_zero_distance():
    assert ride_fare(0) == 5000


def test_negative_distance_rejected():
    with pytest.raises(ValueError):
        ride_fare(-1)
```

Three lines in this file use new words. Chapter 14 explains fully how they work. For now, it is enough to know what they mean:

- `import pytest` makes pytest available in this file. You call its contents with the prefix `pytest.`, as in `pytest.raises`.
- `from ride import ride_fare` takes the function `ride_fare` from the file `ride.py` in the same folder. After that, you can call the function as if it were written in this file.
- `with pytest.raises(ValueError):` means "the indented block below must raise a `ValueError`". If the block does not raise a `ValueError`, the test fails. The word `with` is always followed by a colon and an indented block, like `if`.

Run pytest from the project folder:

```console
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/ch13/ride
...
collected 3 items

test_ride.py ...                                                         [100%]

============================== 3 passed in ...s ===============================
```

Lines that contain only `...`, and the `...` parts inside a line, stand for things that differ on each computer, such as versions and running time.

What matters: pytest found 3 tests (*collected 3 items*). Each dot next to `test_ride.py` is one test that passed. The last line sums it up: 3 tests passed.

### Reading the report of a failed test

Suppose someone changes the base fare in `ride.py` to 6000 without updating the tests.

```python
def ride_fare(distance_km):
    if distance_km < 0:
        raise ValueError("distance cannot be negative")
    return 6000 + 2500 * distance_km
```

```console
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/ch13/ride
...
collected 3 items

test_ride.py FF.                                                         [100%]

=================================== FAILURES ===================================
_____________________________ test_normal_distance _____________________________

    def test_normal_distance():
>       assert ride_fare(4) == 15000
E       assert 16000 == 15000
E        +  where 16000 = ride_fare(4)

test_ride.py:6: AssertionError
______________________________ test_zero_distance ______________________________

    def test_zero_distance():
>       assert ride_fare(0) == 5000
E       assert 6000 == 5000
E        +  where 6000 = ride_fare(0)

test_ride.py:10: AssertionError
=========================== short test summary info ============================
FAILED test_ride.py::test_normal_distance - assert 16000 == 15000
FAILED test_ride.py::test_zero_distance - assert 6000 == 5000
========================= 2 failed, 1 passed in ...s ==========================
```

How to read it:

- `FF.` means that the first two tests failed and the third one passed.
- In the *FAILURES* part, the `>` mark points to the `assert` line that failed.
- The lines that start with `E` explain why: `ride_fare(4)` returned 16000, but the test expected 15000.
- `test_ride.py:6` means the file `test_ride.py`, line 6.
- The *short test summary info* part at the bottom is the summary.

Now the decision is yours. If the fare really went up, update the tests. If the change was an accident, change the code back. We will put the fare back to 5000.

```python
def ride_fare(distance_km):
    if distance_km < 0:
        raise ValueError("distance cannot be negative")
    return 5000 + 2500 * distance_km
```

pytest also creates a hidden folder `.pytest_cache` and perhaps a folder `__pycache__`. Both are created automatically, and you can ignore them.

### Write the tests first

There is a good habit called **test-driven development** (TDD for short). You write the tests first, then write the function until all the tests pass. This forces you to think about normal cases and edge cases from the start. You will try it in Example 3.

## Worked examples

### Example 1: Asking for an age until it is valid

**Problem.** Ask for the user's age. If they type something that is not a whole number, or a number outside 0 to 130, ask again until it is right.

**Plan.** Use `while True` from Chapter 9. In every round, try to turn the text into an `int`. If that fails, show a message and repeat with `continue`.

If the number is out of range, show another message. If it is right, give the age back with `return`, which also ends the loop.

```python
def ask_age():
    while True:
        text = input("Your age (years): ")
        try:
            age = int(text)
        except ValueError:
            print("Type a whole number, for example 25.")
            continue
        if 0 <= age <= 130:
            return age
        print("The age must be between 0 and 130.")


age = ask_age()
print(f"Recorded: {age} years.")
```

The output:

```text
Your age (years): twenty
Type a whole number, for example 25.
Your age (years): -5
The age must be between 0 and 130.
Your age (years): 25
Recorded: 25 years.
```

**Explanation.** The `try` block contains only `age = int(text)`, the one line that can raise a `ValueError`.

Notice that `-5` gets past `int()`, because "-5" really is a whole number in Python's eyes (an integer). It is rejected by the range check. The chained comparison `0 <= age <= 130` comes from Chapter 8.

**Check.** Also try empty input (just press Enter), `25.5`, and `131`. All three must be rejected. Try the boundaries, `0` and `130`, which must be accepted.

### Example 2: A discount function that rejects invalid percentages

**Problem.** Write `calculate_discount(price, percent)`, which returns the price after the discount. A percentage outside 0 to 100 makes no sense, so it must be rejected with a `ValueError`.

**Plan.** Check the input first. If it is not valid, `raise`. If it is valid, compute the new price: the price times (100 minus the percentage), divided by 100. The part of the program that uses the function catches the `ValueError` and prints its message.

```python
def calculate_discount(price, percent):
    """Return the price after a discount of percent (0 to 100)."""
    if not 0 <= percent <= 100:
        raise ValueError(f"percent must be 0 to 100, not {percent}")
    return price * (100 - percent) // 100


for percent in [25, 0, 100, 150]:
    try:
        result = calculate_discount(80000, percent)
        print(f"Discount {percent}%: Rp{result}")
    except ValueError as error:
        print("Rejected:", error)
```

The output:

```text
Discount 25%: Rp60000
Discount 0%: Rp80000
Discount 100%: Rp0
Rejected: percent must be 0 to 100, not 150
```

**Explanation.** The exception message uses an f-string, so the user knows which value was rejected. The division `//` keeps the result a whole number of rupiah. The check happens inside the function, so every part of the program that uses `calculate_discount` is protected too.

**Check.** The edge cases are 0 and 100, and we have tried both. Also try `-10`, which must be rejected.

### Example 3: Testing the letter grade function with pytest

**Problem.** In Chapter 8 (Example 1) you worked out a letter grade from an exam score, and in Chapter 10 (problem 5) you wrote it as a function `letter_grade(score)`.

The boundaries stay the same: A starts at 85, B at 70, C at 55, D at 40, and E is below 40. The difference is that this time a score outside 0 to 100 is rejected with a `ValueError`. We write the tests first.

**Plan.** Test every boundary from both sides, for example 85 (A) and 84 (B). Also test 0 and 100, and invalid scores.

```console
$ cd ~/ch13
$ mkdir grades
$ cd grades
```

```python
import pytest
from grades import letter_grade


def test_a_boundary():
    assert letter_grade(100) == "A"
    assert letter_grade(85) == "A"
    assert letter_grade(84) == "B"


def test_middle_boundaries():
    assert letter_grade(70) == "B"
    assert letter_grade(69) == "C"
    assert letter_grade(55) == "C"
    assert letter_grade(40) == "D"


def test_lower_boundaries():
    assert letter_grade(39) == "E"
    assert letter_grade(0) == "E"


def test_invalid_score():
    with pytest.raises(ValueError):
        letter_grade(101)
    with pytest.raises(ValueError):
        letter_grade(-1)
```

If you run `python3 -m pytest` now, pytest stops with `ModuleNotFoundError: No module named 'grades'`, because the file `grades.py` does not exist yet. That is normal in TDD: the tests are ready, the function is not.

Then write the function in `grades.py`. This first version contains a very common bug on purpose.

```python
def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError("score must be 0 to 100")
    if score > 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 55:
        return "C"
    elif score >= 40:
        return "D"
    else:
        return "E"
```

The option `-v` (*verbose*) makes pytest print the name of every test.

```console
$ python3 -m pytest -v
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-... -- ...
cachedir: .pytest_cache
rootdir: /home/alex/ch13/grades
...
collecting ... collected 4 items

test_grades.py::test_a_boundary FAILED                                   [ 25%]
test_grades.py::test_middle_boundaries PASSED                            [ 50%]
test_grades.py::test_lower_boundaries PASSED                             [ 75%]
test_grades.py::test_invalid_score PASSED                                [100%]

=================================== FAILURES ===================================
_______________________________ test_a_boundary ________________________________

    def test_a_boundary():
        assert letter_grade(100) == "A"
>       assert letter_grade(85) == "A"
E       AssertionError: assert 'B' == 'A'
E         
E         - A
E         + B

test_grades.py:7: AssertionError
=========================== short test summary info ============================
FAILED test_grades.py::test_a_boundary - AssertionError: assert 'B' == 'A'
========================= 1 failed, 3 passed in ...s ==========================
```

**Reading the report.** The test `test_a_boundary` fails at line 7: `letter_grade(85)` returns `'B'`, but it should be `'A'`. Below that, pytest shows the difference: the `-` line is what was expected, the `+` line is what it got.

The score 100 passes, so the problem is exactly at the boundary. The cause is `score > 85`, which must become `score >= 85`.

```python
def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError("score must be 0 to 100")
    if score >= 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 55:
        return "C"
    elif score >= 40:
        return "D"
    else:
        return "E"
```

```console
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/ch13/grades
...
collected 4 items

test_grades.py ....                                                      [100%]

============================== 4 passed in ...s ===============================
```

**Check.** All the tests pass. Notice that we would not have found this bug by testing only the scores 90 or 100. It was the test at the boundary that caught it.

### Example 4: Reading a three-level traceback at a food stall

**Problem.** The following cashier program computes the total of an order. Its price list is a dictionary, as in Chapter 12. Save it as `cashier.py` and run it. The program stops with an error.

```python
prices = {"rice": 5000, "egg": 4000, "tea": 3000}


def subtotal(item, quantity):
    return prices[item] * quantity


def order_total(order):
    total = 0
    for item, quantity in order:
        total += subtotal(item, quantity)
    return total


order = [("rice", 2), ("egg", 1), ("Tea", 2)]
print("Total:", order_total(order))
```

The result:

```text
Traceback (most recent call last):
  File "/home/alex/ch13/cashier.py", line 16, in <module>
    print("Total:", order_total(order))
                    ~~~~~~~~~~~^^^^^^^
  File "/home/alex/ch13/cashier.py", line 11, in order_total
    total += subtotal(item, quantity)
             ~~~~~~~~^^^^^^^^^^^^^^^^
  File "/home/alex/ch13/cashier.py", line 5, in subtotal
    return prices[item] * quantity
           ~~~~~~^^^^^^
KeyError: 'Tea'
```

**How to think about it.** Read from the bottom. `KeyError: 'Tea'` means that the key `'Tea'` is not in the dictionary. It happened at line 5, in the function `subtotal`, which was called from line 11 in `order_total`, which was called from line 16.

So the chain of calls is: the main part, then `order_total`, then `subtotal`. The key was written with a capital `T`, while the dictionary has `tea`.

**The fix.** Tidy up the item name with `strip()` and `lower()` from Chapter 7. If the item is still not there, raise a `ValueError` with a message the cashier can understand. The main part catches it.

```python
prices = {"rice": 5000, "egg": 4000, "tea": 3000}


def subtotal(item, quantity):
    key = item.strip().lower()
    if key not in prices:
        raise ValueError(f"item is not on the menu: {item}")
    return prices[key] * quantity


def order_total(order):
    total = 0
    for item, quantity in order:
        total += subtotal(item, quantity)
    return total


for order in [[("rice", 2), ("egg", 1), ("Tea", 2)], [("coffee", 1)]]:
    try:
        print("Total:", order_total(order))
    except ValueError as error:
        print("Order rejected:", error)
```

The output:

```text
Total: 20000
Order rejected: item is not on the menu: coffee
```

**Check.** Compute it by hand: 2 × 5,000 + 4,000 + 2 × 3,000 = 20,000. Also try `" Rice "` with spaces, which must still be recognized.

## Partially worked examples

Fill in every `___`, then open the answer below the example.

### Example A

The function `ask_quantity` asks for a number of items until the user types an integer that is not negative.

```python
def ask_quantity(question):
    while True:
        text = input(question)
        ___:
            quantity = int(text)
        except ___:
            print("It must be a whole number.")
            continue
        if quantity ___ 0:
            print("It cannot be negative.")
        else:
            ___ quantity


count = ask_quantity("How many packs? ")
print("Recorded", count, "packs.")
```

If the user types `three`, then `-3`, then `3`, the output must look like this.

```text
How many packs? three
It must be a whole number.
How many packs? -3
It cannot be negative.
How many packs? 3
Recorded 3 packs.
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `try`; `ValueError`; `<`; `return`. The complete code:

```python
def ask_quantity(question):
    while True:
        text = input(question)
        try:
            quantity = int(text)
        except ValueError:
            print("It must be a whole number.")
            continue
        if quantity < 0:
            print("It cannot be negative.")
        else:
            return quantity


count = ask_quantity("How many packs? ")
print("Recorded", count, "packs.")
```

The output:

```text
How many packs? three
It must be a whole number.
How many packs? -3
It cannot be negative.
How many packs? 3
Recorded 3 packs.
```

</details>

### Example B

Complete the test file for the function `is_leap_year` from Chapter 10.

Remember the rule: a leap year is divisible by 4, except for years that are divisible by 100 but not by 400. The version here also rejects years below 1 with a `ValueError` (the contents of `leap_year.py` are in the answer).

```python
import pytest
from leap_year import is_leap_year


def test_multiple_of_4():
    assert is_leap_year(2024) == ___


def test_multiple_of_100_not_400():
    assert is_leap_year(1900) == ___


def test_multiple_of_400():
    assert is_leap_year(___) == True


def test_year_zero_rejected():
    with pytest.___(ValueError):
        is_leap_year(0)
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `True`; `False`; a year that is a multiple of 400, such as `2000`; `raises`. Here are the function `is_leap_year` used here, the complete test file, and the pytest result.

```console
$ cd ~/ch13
$ mkdir leap-year
$ cd leap-year
```

```python
def is_leap_year(year):
    if year < 1:
        raise ValueError("the year must be at least 1")
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```

```python
import pytest
from leap_year import is_leap_year


def test_multiple_of_4():
    assert is_leap_year(2024) == True


def test_multiple_of_100_not_400():
    assert is_leap_year(1900) == False


def test_multiple_of_400():
    assert is_leap_year(2000) == True


def test_year_zero_rejected():
    with pytest.raises(ValueError):
        is_leap_year(0)
```

```console
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/ch13/leap-year
...
collected 4 items

test_leap_year.py ....                                                   [100%]

============================== 4 passed in ...s ===============================
```

</details>

## Common mistakes

**Using a bare `except:`.** This program always says "The input must be a number", even when the user types `25`.

```python
try:
    age = int(input("Age: "))
    print(f"Next year: {ag + 1}")
except:
    print("The input must be a number.")
```

The output:

```text
Age: 25
The input must be a number.
```

What really happened is a `NameError`, because of the typo `ag`. But `except:` catches everything, so the original message is lost. Always name the type, for example `except ValueError:`. That way, a typo still shows up clearly and is easy to fix.

Here is the same program with `except ValueError:`, saved as `age2.py`.

```python
try:
    age = int(input("Age: "))
    print(f"Next year: {ag + 1}")
except ValueError:
    print("The input must be a number.")
```

The result:

```text
Age: 25
Traceback (most recent call last):
  File "/home/alex/ch13/age2.py", line 3, in <module>
    print(f"Next year: {ag + 1}")
                        ^^
NameError: name 'ag' is not defined. Did you mean: 'age'?
```

**Catching the wrong exception type.** This program, `divide.py`, catches only `ValueError`, but the input `0` causes a `ZeroDivisionError`. An exception that does not match still stops the program.

```python
try:
    people = int(input("Number of people: "))
    print("Share per person:", 90000 // people)
except ValueError:
    print("The input must be a number.")
```

The result:

```text
Number of people: 0
Traceback (most recent call last):
  File "/home/alex/ch13/divide.py", line 3, in <module>
    print("Share per person:", 90000 // people)
                               ~~~~~~^^~~~~~~~
ZeroDivisionError: integer division or modulo by zero
```

The fix: add `except ZeroDivisionError:` with its own message, or check `if people == 0` before dividing. Look at the message too: integer division `//` gives the message *integer division or modulo by zero*, slightly different from `/`. The exception type is the same.

**Raising text instead of an exception.** After `raise` there must be an exception, not an ordinary string.

```python
>>> raise "invalid percentage"
Traceback (most recent call last):
  ...
TypeError: exceptions must derive from BaseException
```

`BaseException` in this message is the parent of all exception types. In short, what you raise must be an exception such as `ValueError`. Write `raise ValueError("invalid percentage")`.

**A test file name that does not start with `test_`.** pytest only looks for files named `test_*.py` (or `*_test.py`). If you save your tests as `check_ride.py`, pytest finds nothing.

```console
$ cd ~/ch13
$ mkdir trial
$ cd trial
$ cp ../ride/ride.py .
$ cp ../ride/test_ride.py check_ride.py
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/ch13/trial
...
collected 0 items

============================ no tests ran in ...s =============================
```

The words *no tests ran* mean exactly that. Rename the file to `test_ride.py`. The same rule applies to function names: a function `check_distance()` inside a test file is skipped, while `test_distance()` is run.

**Comparing floats with `==` in a test.** Remember from Chapter 6 that floats are not exact. `assert 0.1 + 0.2 == 0.3` fails with an `AssertionError`, because the result is `0.30000000000000004`.

Round first: `assert round(0.1 + 0.2, 2) == 0.3`. pytest also offers `pytest.approx`, as in `assert 0.1 + 0.2 == pytest.approx(0.3)`, which means "approximately equal".

```python
>>> 0.1 + 0.2 == 0.3
False
>>> round(0.1 + 0.2, 2) == 0.3
True
```

## Recall check

Write your answers without looking, then check them against the chapter above.

- Name the three kinds of errors, and when each one is discovered.
- In a long traceback, where do you start reading, and why?
- What happens to the rest of a `try` block when one of its lines raises an exception? When do the `else` and `finally` blocks run?
- Why should you avoid `except:` without a type name?
- What is an edge case? Give two examples.
- What are the two naming rules that pytest uses to find tests?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Decide which kind of error each of these snippets has: a syntax error, an exception, or a logic error.

(a) `print("Hello)`.  
(b) `area = 2 * (5 + 3)` for the area of a 5 by 3 rectangle.  
(c) `int("3.5")`.

<details>
<summary>Answer 1</summary>

(a) A syntax error: the quotation mark is not closed, so the program does not run at all.

(b) A logic error: the area of the rectangle is 5 × 3 = 15, but the code computes the perimeter, 16, without any message.

(c) A `ValueError` exception, because `int()` does not accept text with a decimal point.

</details>

**2.** Predict the output of the following program before you run it.

```python
for text in ["12", "12a", "-3"]:
    try:
        print(int(text) * 2)
    except ValueError:
        print("not a number")
```

<details>
<summary>Answer 2</summary>

The output:

```text
24
not a number
-6
```

`"12a"` raises a `ValueError`, so the `print` inside the `try` is skipped. `"-3"` is a valid integer.

</details>

**3.** Name the exception that each expression raises:

(a) `[1, 2, 3][5]`,  
(b) `{"a": 1}["b"]`,  
(c) `"5" * "2"`,  
(d) `7 % 0`.

<details>
<summary>Answer 3</summary>

(a) `IndexError`,  
(b) `KeyError`,  
(c) `TypeError`,  
(d) `ZeroDivisionError`.

```python
>>> [1, 2, 3][5]
Traceback (most recent call last):
  ...
IndexError: list index out of range
>>> {"a": 1}["b"]
Traceback (most recent call last):
  ...
KeyError: 'b'
>>> "5" * "2"
Traceback (most recent call last):
  ...
TypeError: can't multiply sequence by non-int of type 'str'
>>> 7 % 0
Traceback (most recent call last):
  ...
ZeroDivisionError: integer modulo by zero
```

A string may be multiplied by an integer (Chapter 6), but not by another string.

</details>

**4.** The function `square(x)` returns `x ** 2`. Write this function together with three `assert` lines that test it. One of them must be an edge case, and another must use a negative number.

<details>
<summary>Answer 4</summary>

One correct answer:

```python
def square(x):
    return x ** 2


assert square(4) == 16
assert square(0) == 0
assert square(-3) == 9
```

The number 0 is the edge case, and -3 checks that the square of a negative number is positive. This program prints nothing if every test passes.

</details>

### Medium

**5.** Predict the output of the following program.

```python
def attempt(text):
    try:
        number = int(text)
    except ValueError:
        print("A")
    else:
        print("B", number)
    finally:
        print("C")


attempt("7")
attempt("seven")
```

<details>
<summary>Answer 5</summary>

The output:

```text
B 7
C
A
C
```

For `"7"`, the `else` block runs because there is no exception. For `"seven"`, the `except` block runs. The `finally` block always runs.

</details>

**6.** Write a function `to_number(text)` that returns the `int` from a text, or `None` if the text is not a whole number. Examples: `to_number("42")` returns `42`, `to_number(" 7 ")` returns `7`, and `to_number("four")` returns `None`.

<details>
<summary>Answer 6</summary>

The function:

```python
def to_number(text):
    try:
        return int(text)
    except ValueError:
        return None
```

`int()` itself already ignores spaces at the start and the end, so `" 7 "` works. Empty text and `"2.5"` give `None`.

</details>

**7.** Write a function `price_per_person(total, people)` that returns `total // people`. The function must raise a `ValueError` if `people` is less than 1 or `total` is negative. Example: `price_per_person(90000, 3)` returns `30000`.

<details>
<summary>Answer 7</summary>

The function:

```python
def price_per_person(total, people):
    if people < 1:
        raise ValueError("there must be at least 1 person")
    if total < 0:
        raise ValueError("total cannot be negative")
    return total // people
```

The check `people < 1` happens before the division, so a `ZeroDivisionError` never occurs. Combining both conditions with `or` in a single `if` is also correct.

</details>

**8.** Below are the file `shipping.py`, its test file, and the pytest report. Explain which test fails, what result was expected and what it got, where the bug is, and how to fix it. Shipping should be free for orders of Rp100,000 or more, and Rp10,000 for orders below that.

```console
$ cd ~/ch13
$ mkdir shipping
$ cd shipping
```

```python
def shipping_cost(order_total):
    if order_total > 100000:
        return 0
    return 10000
```

```python
from shipping import shipping_cost


def test_small_order():
    assert shipping_cost(50000) == 10000


def test_large_order():
    assert shipping_cost(150000) == 0


def test_exact_limit():
    assert shipping_cost(100000) == 0
```

```console
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/ch13/shipping
...
collected 3 items

test_shipping.py ..F                                                     [100%]

=================================== FAILURES ===================================
_______________________________ test_exact_limit _______________________________

    def test_exact_limit():
>       assert shipping_cost(100000) == 0
E       assert 10000 == 0
E        +  where 10000 = shipping_cost(100000)

test_shipping.py:13: AssertionError
=========================== short test summary info ============================
FAILED test_shipping.py::test_exact_limit - assert 10000 == 0
========================= 1 failed, 2 passed in ...s ==========================
```

<details>
<summary>Answer 8</summary>

The test `test_exact_limit` fails at line 13. The test expects `0`, but `shipping_cost(100000)` returns `10000`. The bug is in `if order_total > 100000:`.

An order of exactly Rp100,000 should ship for free, so change it to `if order_total >= 100000:`. A bug in an edge case like this is caught only by a test at the boundary.

</details>

### Challenging

**9.** Write a program that asks for exam scores again and again until the user types `done`. Input that is not a whole number is ignored with the message `Ignored: ...` (replace the dots with the text the user typed).

At the end, print the number of scores and their average. For example, the input `80`, `eight`, `90`, `70`, `done` gives:

```text
Score (or done): 80
Score (or done): eight
Ignored: eight
Score (or done): 90
Score (or done): 70
Score (or done): done
Number of scores: 3
Average: 80.0
```

If there are no scores at all, print `No scores yet.` instead of the last two lines.

<details>
<summary>Answer 9</summary>

One correct answer:

```python
scores = []
while True:
    text = input("Score (or done): ")
    if text == "done":
        break
    try:
        scores.append(int(text))
    except ValueError:
        print("Ignored:", text)

if scores:
    print("Number of scores:", len(scores))
    print("Average:", sum(scores) / len(scores))
else:
    print("No scores yet.")
```

The output:

```text
Score (or done): 80
Score (or done): eight
Ignored: eight
Score (or done): 90
Score (or done): 70
Score (or done): done
Number of scores: 3
Average: 80.0
```

`if scores:` uses the truthy and falsy rules from Chapter 8: an empty list counts as false, just like an empty string. That is why division by zero never happens.

Writing `if len(scores) > 0:` is also correct. The check for `done` must come before `int()`, otherwise that word is ignored too.

</details>

**10.** The following function finds the highest temperature in a list. It works for `[28, 31, 30]`, but it hides a bug. Write one `assert` that proves the bug, then fix the function. An empty list must be rejected with a `ValueError`.

```python
def highest_temperature(temperatures):
    highest = 0
    for temperature in temperatures:
        if temperature > highest:
            highest = temperature
    return highest
```

<details>
<summary>Answer 10</summary>

The bug appears when all the temperatures are negative, for example in a cold storage room: `assert highest_temperature([-5, -2, -8]) == -2` fails because the function returns 0. The fix: start from the first element, and reject an empty list.

```python
def highest_temperature(temperatures):
    if len(temperatures) == 0:
        raise ValueError("the temperature list is empty")
    highest = temperatures[0]
    for temperature in temperatures:
        if temperature > highest:
            highest = temperature
    return highest
```

The starting value 0 is a guess that is silently wrong. Using `max(temperatures)` is also correct, and `max([])` already raises a `ValueError` by itself.

</details>

**11.** Motorcycle parking at a market costs Rp3,000 for the first hour and Rp2,000 for every hour after that. Fewer than 1 hour is rejected with a `ValueError`.

Write `parking.py` with the function `parking_fee(hours)`, then `test_parking.py` with at least four pytest tests, including one that uses `pytest.raises`. Examples: `parking_fee(1)` returns `3000`, and `parking_fee(3)` returns `7000`.

<details>
<summary>Answer 11</summary>

One correct answer. The file `parking.py`:

```console
$ cd ~/ch13
$ mkdir parking
$ cd parking
```

```python
def parking_fee(hours):
    if hours < 1:
        raise ValueError("parking time must be at least 1 hour")
    return 3000 + 2000 * (hours - 1)
```

The file `test_parking.py`:

```python
import pytest
from parking import parking_fee


def test_one_hour():
    assert parking_fee(1) == 3000


def test_two_hours():
    assert parking_fee(2) == 5000


def test_three_hours():
    assert parking_fee(3) == 7000


def test_zero_hours_rejected():
    with pytest.raises(ValueError):
        parking_fee(0)
```

```console
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/ch13/parking
...
collected 4 items

test_parking.py ....                                                     [100%]

============================== 4 passed in ...s ===============================
```

One hour is the lower edge case. A test for negative hours is a good addition too.

</details>

**12.** Write a function `clean_phone(text)` that tidies up an Indonesian mobile phone number. The function removes spaces and `-` signs, then checks the result. The number must start with `08`, contain only digits, and be 10 to 13 digits long.

If not, raise a `ValueError`. Examples: `clean_phone("0812-3456-7890")` returns `"081234567890"`, while `clean_phone("12345")` raises a `ValueError`.

<details>
<summary>Answer 12</summary>

One correct answer:

```python
def clean_phone(text):
    number = text.replace(" ", "").replace("-", "")
    if not number.startswith("08"):
        raise ValueError("the number must start with 08")
    if not number.isdigit():
        raise ValueError("the number may contain only digits")
    if not 10 <= len(number) <= 13:
        raise ValueError("the number must be 10 to 13 digits long")
    return number
```

Each condition has its own message, so the user knows what is wrong. The order of the checks may differ, as long as all three conditions are checked.

</details>

### Mixed review

**13.** (Chapter 12) Write a function `count_votes(names)` that takes a list of candidate names and returns a dictionary with the number of votes for each candidate. Example: `count_votes(["Ani", "Budi", "Ani"])` returns `{"Ani": 2, "Budi": 1}`.

<details>
<summary>Answer 13</summary>

The function:

```python
def count_votes(names):
    votes = {}
    for name in names:
        votes[name] = votes.get(name, 0) + 1
    return votes
```

This is the frequency counting pattern from Chapter 12. `get(name, 0)` returns 0 for a name that has not appeared yet.

</details>

**14.** (Chapter 11) Predict the output of the following program.

```python
a = [1, 2]
b = a
b.append(3)
c = a.copy()
c.append(4)
print(a, len(b), len(c))
```

<details>
<summary>Answer 14</summary>

The output:

```text
[1, 2, 3] 3 4
```

`b = a` does not make a copy, so `b.append(3)` changes `a` too. In contrast, `c` is a copy, so `c.append(4)` does not change `a`.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [CS50P Week 3, Exceptions](https://cs50.harvard.edu/python/weeks/3/)
- [CS50P Week 5, Unit Tests](https://cs50.harvard.edu/python/weeks/5/)
- [Official Python tutorial, 8 Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)

---

[← Chapter 12](12-dictionaries-and-sets.md) · [All chapters](README.md) · [Chapter 14 →](14-files-and-modules.md)
