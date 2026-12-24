# Chapter 17. Final projects and mixed review

[← Chapter 16](16-branches-merging-and-github.md) · [All chapters](README.md)

> [!NOTE]
> In this chapter you build three complete programs from scratch: a number guessing game, a terminal calculator, and a to-do list manager that saves its data to a file.
>
> You work on each project the way real programmers do: write a specification, make a plan, build a simple version, improve it, test it with pytest, and save its history with Git. The chapter ends with a mixed review of the whole module.
>
> **Prerequisites:** Chapter 1 through Chapter 16.

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Setup](#setup)
- [Project 1: Guess the number](#project-1-guess-the-number)
  - [Specification](#specification)
  - [Plan](#plan)
  - [Step 1: folder, repository, and .gitignore](#step-1-folder-repository-and-gitignore)
  - [Step 2: the first version](#step-2-the-first-version)
  - [Step 3: separating the rules and rejecting bad input](#step-3-separating-the-rules-and-rejecting-bad-input)
  - [Step 4: testing with pytest](#step-4-testing-with-pytest)
  - [Step 5: README and history](#step-5-readme-and-history)
  - [Uploading to GitHub](#uploading-to-github)
  - [Ideas for going further](#ideas-for-going-further)
- [Project 2: Terminal calculator](#project-2-terminal-calculator)
  - [Specification](#specification-1)
  - [Plan](#plan-1)
  - [Step 1: folder and first version](#step-1-folder-and-first-version)
  - [Step 2: write the tests first](#step-2-write-the-tests-first)
  - [Step 3: fixing format_result](#step-3-fixing-format_result)
  - [Step 4: committing and looking at the changes](#step-4-committing-and-looking-at-the-changes)
  - [Uploading to GitHub](#uploading-to-github-1)
  - [Ideas for going further](#ideas-for-going-further-1)
- [Project 3: To-do list manager](#project-3-to-do-list-manager)
  - [Specification](#specification-2)
  - [Plan](#plan-2)
  - [Step 1: a first version that does not save yet](#step-1-a-first-version-that-does-not-save-yet)
  - [Step 2: saving to a CSV file](#step-2-saving-to-a-csv-file)
  - [Step 3: testing](#step-3-testing)
  - [Uploading to GitHub](#uploading-to-github-2)
  - [Ideas for going further](#ideas-for-going-further-2)
- [Mixed review](#mixed-review)
- [Next steps](#next-steps)
- [Further reading](#further-reading)

</details>

## Why this matters

By now you have learned many separate pieces: terminal commands, variables, conditionals, functions, files, testing, and Git. A programmer's real job is to put those pieces together into a useful program. The hardest part is usually not the syntax. It is deciding what to build, and in what order.

These three projects are small on purpose, so you can finish each one in an afternoon or two. They also share one pattern: the program's logic goes into functions that do not use `input()` or `print()`, which makes it easy to test.

Large projects use this pattern too, including machine learning projects, because code that can be tested is code that can be trusted.

The best way to use this chapter: type every file yourself, and do not copy and paste. Run the program after every step. If your result differs from the book, read the error message first, before you read the next explanation.

## Setup

All the projects will live in one parent folder named `projects` in your home folder. Each project has its own folder and its own Git repository.

![Figure 17.1](images/ch17-project-structure.png)

*Figure 17.1. The folder structure of the three projects at the end of the chapter, including the Git files and the test files.*

First, make sure Git already knows your name and email (Chapter 15). The command `git config` with only the name of a setting, and no value, shows the stored value:

```console
$ git config --global user.name
Alex
$ git config --global user.email
alex@example.com
$ git config --global init.defaultBranch
main
```

If one of these commands prints nothing, set it first as in Chapter 15, for example `git config --global user.name "Your Name"`. Also remember: on Windows, the `python3` command in this chapter is usually written `python` or `py`. Then create the parent folder:

```console
$ mkdir -p ~/projects
$ cd ~/projects
$ pwd
/home/alex/projects
```

## Project 1: Guess the number

### Specification

A **specification** is a description of what the program must be able to do, written before you write any code. A clear specification tells you when the program is finished. For this game:

- The computer picks a random whole number from 1 to 100.
- The user guesses again and again, and the program answers "Too low" or "Too high".
- Input that is not a whole number, or a number outside 1 to 100, is rejected with a friendly message. It does not count as a guess.
- When the guess is correct, the program says how many guesses the user made, then stops.
- For testing purposes, `python3 guess.py 42` uses 42 as the secret number.

An example of the session we want (here the secret number is 42):

```text
$ python3 guess.py 42
I'm thinking of a number from 1 to 100.
Your guess: 50
Too high.
Your guess: five
Type a whole number, for example 50.
Your guess: 25
Too low.
Your guess: 150
The number must be from 1 to 100.
Your guess: 42
Correct!
Number of guesses: 3
```

### Plan

Before you type any code, write the steps in plain words:

1. Pick a secret number with `random.randint(1, 100)`.
2. Start the counter of attempts at 0.
3. Repeat: ask for a guess, turn it into a number, then compare it with the secret number.
4. If the input is not valid, show a message and ask again without increasing the counter.
5. If the guess equals the secret number, announce the number of attempts and stop the loop.

Steps 3 and 4 are the easiest ones to get wrong. That is why we will put them into separate functions that can be tested.

### Step 1: folder, repository, and .gitignore

Create the project folder, go into it, and turn it into a Git repository. We also create `.gitignore` right away (Chapter 15). Python creates a `__pycache__` folder when a program imports files you wrote yourself, and pytest creates `.pytest_cache`. Neither needs to be stored in the history.

```console
$ mkdir guess-number
$ cd guess-number
$ git init
Initialized empty Git repository in /home/alex/projects/guess-number/.git/
$ echo "__pycache__/" > .gitignore
$ echo ".pytest_cache/" >> .gitignore
$ cat .gitignore
__pycache__/
.pytest_cache/
```

Notice the difference: `>` creates a new file (or overwrites an old one), while `>>` adds to the end of the file (Chapter 3).

### Step 2: the first version

The first version simply follows the plan as it is, without worrying about bad input. Open your editor, create the file `guess.py` in the `guess-number` folder, and type:

```python
import random

secret = random.randint(1, 100)
attempts = 0
print("I'm thinking of a number from 1 to 100.")

while True:
    guess = int(input("Your guess: "))
    attempts += 1
    if guess < secret:
        print("Too low.")
    elif guess > secret:
        print("Too high.")
    else:
        print(f"Correct! Number of guesses: {attempts}")
        break
```

You already know every part of it: `random.randint` from Chapter 14, `while True` and `break` from Chapter 9, `if`/`elif`/`else` from Chapter 8. Run it and play a few times. The secret number is different every time, so your session will not match your friend's.

Now try typing something that is not a number:

```console
$ python3 guess.py
I'm thinking of a number from 1 to 100.
Your guess: five
Traceback (most recent call last):
...
  File "...guess.py", line 8, in <module>
    guess = int(input("Your guess: "))
ValueError: invalid literal for int() with base 10: 'five'
```

Read the traceback from the bottom (Chapter 5). The last line names the type of error, `ValueError`: `int()` cannot turn the text `'five'` into a number. The two lines above it point to line 8 of `guess.py` and show the code on that line.

(Here, `...` replaces the parts that differ from computer to computer, such as the full path of the file.) A program that crashes over one typo is no fun, so this is what we will fix next.

Even though it is not perfect yet, this version runs. Save it to Git first. A good habit: commit every time the program reaches a working state.

```console
$ git add .gitignore guess.py
$ git commit -m "First version of the guessing game"
[main (root-commit) 6748293] First version of the guessing game
 2 files changed, 18 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 guess.py
```

### Step 3: separating the rules and rejecting bad input

The first version has two problems. First, bad input crashes the program. Second, the program is hard to test, because the secret number is random and everything is mixed with `input()` and `print()`.

The way out: move the rules of the game into a file of their own, `rules.py`, with two functions that only take values and return values. Functions like this are easy to test, because we just call them and check the result.

```python
"""Rules of the guessing game. There is no input() or print() here."""


def check_guess(guess, secret):
    """Compare the guess with the secret number, return the message."""
    if guess < secret:
        return "Too low."
    if guess > secret:
        return "Too high."
    return "Correct!"


def parse_guess(text, low=1, high=100):
    """Turn the typed text into a number. Reject text that is not valid."""
    text = text.strip()
    if not text.isdigit():
        raise ValueError("Type a whole number, for example 50.")
    number = int(text)
    if not low <= number <= high:
        raise ValueError(f"The number must be from {low} to {high}.")
    return number
```

The function `check_guess` does not use `elif`, because every `return` ends the function immediately. As soon as one `return` runs, the lines after it are skipped.

The function `parse_guess` uses `isdigit()` (Chapter 7) to check that the text contains only digits, then a chained comparison (Chapter 8) to check the range. If something is wrong, the function refuses with `raise ValueError(...)` (Chapter 13).

Now rewrite `guess.py` so that it uses those two functions:

```python
import random
import sys

from rules import check_guess, parse_guess


def main(secret):
    print("I'm thinking of a number from 1 to 100.")
    attempts = 0
    while True:
        try:
            guess = parse_guess(input("Your guess: "))
        except ValueError as error:
            print(error)
            continue
        attempts += 1
        print(check_guess(guess, secret))
        if guess == secret:
            print(f"Number of guesses: {attempts}")
            break


if __name__ == "__main__":
    if len(sys.argv) > 1:
        secret = int(sys.argv[1])  # test mode: secret number from the argument
    else:
        secret = random.randint(1, 100)
    main(secret)
```

Three things deserve your attention.

- `except ValueError as error:` (Chapter 13) catches the exception and gives it the name `error`. With `print(error)`, the message we wrote in `raise` appears on the screen. Then `continue` (Chapter 9) jumps straight back to the start of the loop, so the counter does not go up.
- The secret number is now a **parameter** of the function `main`. The function does not care where the number comes from. This is what makes the program testable.
- `sys.argv` (Chapter 14) is a list of the words typed in the terminal. For `python3 guess.py 42`, it holds `['guess.py', '42']`. If there is a second word, the program uses it as the secret number. If not, the number is random.

Because we can choose the secret number, we can repeat the session from the specification exactly:

```console
$ python3 guess.py 42
I'm thinking of a number from 1 to 100.
Your guess: 50
Too high.
Your guess: five
Type a whole number, for example 50.
Your guess: 25
Too low.
Your guess: 150
The number must be from 1 to 100.
Your guess: 42
Correct!
Number of guesses: 3
```

There is another way to make random numbers repeatable: `random.seed` (Chapter 14). After `random.seed` with the same number, `random` produces the same sequence of numbers:

```python
>>> import random
>>> random.seed(7)
>>> a = random.randint(1, 100)
>>> random.seed(7)
>>> b = random.randint(1, 100)
>>> a == b
True
```

This is useful when you cannot change the function itself. But making the secret number a parameter is clearer: anyone who reads the test knows the secret number right away.

Save this version. `git status` shows one changed file and one new file:

```console
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   guess.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        rules.py

no changes added to commit (use "git add" and/or "git commit -a")
$ git add rules.py guess.py
$ git commit -m "Separate the game rules and reject invalid input"
[main 0ae7ecd] Separate the game rules and reject invalid input
 2 files changed, 45 insertions(+), 12 deletions(-)
 create mode 100644 rules.py
```

### Step 4: testing with pytest

Trying a program by hand is necessary, but it gets tiring if you repeat it after every code change. Automated tests (Chapter 13) do it for you in an instant. Create the file `test_rules.py`:

```python
import pytest

from rules import check_guess, parse_guess


def test_check_guess():
    assert check_guess(10, 42) == "Too low."
    assert check_guess(90, 42) == "Too high."
    assert check_guess(42, 42) == "Correct!"


def test_parse_valid_guess():
    assert parse_guess("50") == 50
    assert parse_guess("  7 ") == 7
    assert parse_guess("1") == 1
    assert parse_guess("100") == 100


def test_reject_non_numbers():
    for text in ["five", "", "3.5", "-4"]:
        with pytest.raises(ValueError):
            parse_guess(text)


def test_reject_out_of_range():
    for text in ["0", "101"]:
        with pytest.raises(ValueError):
            parse_guess(text)
```

Look at the edge cases: `"1"` and `"100"` (the limits that are still valid), `"0"` and `"101"` (just outside the limits), empty text, and a decimal number.

Bugs hide most often at edges like these, for example a `<` that should have been `<=`. Inside `test_reject_non_numbers`, the `for` loop tries the four texts one by one, and each of them must raise a `ValueError`.

Run pytest from the project folder:

```console
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/projects/guess-number
...
collected 4 items

test_rules.py ....                                                       [100%]

============================== 4 passed in ...s ===============================
```

Four dots mean that four test functions passed. The `platform` line shows the operating system and the versions of Python and pytest, and the last line shows how long the tests took.

The parts that differ from computer to computer are written as `...` here. A `...` on a line of its own marks extra lines that may appear on your computer, such as a list of pytest *plugins*.

### Step 5: README and history

Add a `README.md` file (Chapter 16) that explains how to use the program, then commit it together with the test file:

```console
$ echo "# Guess the Number" > README.md
$ echo "Run: python3 guess.py (or python3 guess.py 42 for test mode)." >> README.md
$ echo "Test: python3 -m pytest" >> README.md
$ git add README.md test_rules.py
$ git commit -m "Add README and pytest tests"
[main 663bd2c] Add README and pytest tests
 2 files changed, 31 insertions(+)
 create mode 100644 README.md
 create mode 100644 test_rules.py
$ git log --oneline
663bd2c (HEAD -> main) Add README and pytest tests
0ae7ecd Separate the game rules and reject invalid input
6748293 First version of the guessing game
```

The hashes on your computer will certainly differ from the ones in this book, as in Chapter 15. The history tells a story: a first version, then an improvement, then tests. If you break something one day, you can look at any version and go back to it (Chapter 15).

### Uploading to GitHub

If you want to keep this project on GitHub, follow the steps in Chapter 16. Create an empty repository named `guess-number` on the GitHub website (without a README, because you already have one). Then connect to it and push. Replace `YOUR-NAME` with your GitHub username:

```console
$ git remote add origin https://github.com/YOUR-NAME/guess-number.git
$ git push -u origin main
```

When you are asked for a password, GitHub wants a personal access token, not your account password (Chapter 16). Never write that token in a project file.

### Ideas for going further

- Limit the number of guesses, for example to 7. When they run out, reveal the secret number. Add a function `remaining_guesses(attempts, limit)` together with its test.
- Let the user choose a difficulty level at the start: easy (1 to 10), medium (1 to 100), hard (1 to 1000). The parameters `low` and `high` in `parse_guess` are ready for this.
- Save the record for the fewest guesses in a file `record.txt` (Chapter 14), then show the record at the start of the game. Do not forget to add `record.txt` to `.gitignore`.

## Project 2: Terminal calculator

### Specification

- The program shows the prompt `calc> ` and waits for one line with a calculation, for example `12 * 3`.
- The form is always number, space, operator, space, number. The known operators are `+`, `-`, `*`, `/`. Numbers may be decimals written with a point, as in Python.
- Results are shown neatly: `36`, not `36.0`, and `0.3`, not `0.30000000000000004`.
- Mistakes do not crash the program. Division by zero, invalid numbers, unknown operators, and a wrong format each get an error message.
- The program stops when the user types `quit`.
- Its functions are tested with pytest in the file `test_calculator.py`.

Example session:

```text
$ python3 main.py
Simple calculator. Type 'quit' to stop.
calc> 12 * 3
= 36
calc> 7 / 2
= 3.5
calc> 0.1 + 0.2
= 0.3
calc> 5 / 0
Error: cannot divide by zero.
calc> two + 3
Error: Both sides must be numbers.
calc> 4 x 2
Error: Unknown operator x. Use + - * /.
calc> 10-3
Error: Use spaces, for example 12 * 3.
calc> quit
Goodbye.
```

### Plan

Having learned from Project 1, we separate things from the start: the file `calculator.py` contains pure functions, and the file `main.py` contains the loop that talks to the user.

1. `parse_line(line)`: split the text with `split()` (Chapter 7). There must be exactly three parts. Turn the first and third parts into `float`. Return all three as a tuple (Chapter 11).
2. `calculate(a, operator, b)`: choose the operation with `if`. Unknown operators are rejected with a `ValueError`. Division by zero is left to raise Python's built-in `ZeroDivisionError`.
3. `format_result(x)`: turn the result into neat text.
4. `main()` in `main.py`: keep asking for a line and stop at `quit`. Call `parse_line` and `calculate` inside `try`, catch each type of error with its own message, then print the result with `format_result`.

![Figure 17.2](images/ch17-project-pattern.png)

*Figure 17.2. The pattern used by all three projects: the logic sits in its own file, tested by pytest and used by the program file.*

### Step 1: folder and first version

Go back to the parent folder, then set up a new project folder in the same way as in Project 1:

```console
$ cd ~/projects
$ mkdir calculator
$ cd calculator
$ git init
Initialized empty Git repository in /home/alex/projects/calculator/.git/
$ echo "__pycache__/" > .gitignore
$ echo ".pytest_cache/" >> .gitignore
```

Write `calculator.py`. In this first version, `format_result` is still very simple:

```python
def parse_line(line):
    """Split '12 * 3' into (12.0, '*', 3.0)."""
    parts = line.split()
    if len(parts) != 3:
        raise ValueError("Use spaces, for example 12 * 3.")
    try:
        a = float(parts[0])
        b = float(parts[2])
    except ValueError:
        raise ValueError("Both sides must be numbers.")
    return a, parts[1], b


def format_result(x):
    return str(x)


def calculate(a, operator, b):
    """Calculate a (operator) b. Dividing by zero raises ZeroDivisionError."""
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return a / b
    raise ValueError(f"Unknown operator {operator}. Use + - * /.")
```

In `parse_line`, the built-in `float()` raises a `ValueError` with a technical message. We catch it with `except`, then raise a new `ValueError` with a message that is clearer for the user.

In `calculate`, the `raise` line at the bottom is reached only if no `return` has run, which means that the operator is unknown.

Then write `main.py`:

```python
from calculator import calculate, format_result, parse_line


def main():
    print("Simple calculator. Type 'quit' to stop.")
    while True:
        line = input("calc> ").strip()
        if line == "quit":
            print("Goodbye.")
            break
        try:
            a, operator, b = parse_line(line)
            result = calculate(a, operator, b)
        except ZeroDivisionError:
            print("Error: cannot divide by zero.")
        except ValueError as error:
            print("Error:", error)
        else:
            print("=", format_result(result))


if __name__ == "__main__":
    main()
```

The line `a, operator, b = parse_line(line)` unpacks the tuple into three variables (Chapter 11). The `else` block after `except` (Chapter 13) runs only if there was no error, so a result is printed only when the calculation succeeded. Try running it:

```console
$ python3 main.py
Simple calculator. Type 'quit' to stop.
calc> 12 * 3
= 36.0
calc> 0.1 + 0.2
= 0.30000000000000004
calc> 5 / 0
Error: cannot divide by zero.
calc> quit
Goodbye.
```

The error handling already works, but the way results are shown does not meet the specification yet. The result `36.0` appears because `float()` always produces a decimal number. The result `0.30000000000000004` appears because floats are not exact (Chapter 6). Save this version first:

```console
$ git add .gitignore calculator.py main.py
$ git commit -m "First version of the terminal calculator"
[main (root-commit) 18d7f1e] First version of the terminal calculator
 3 files changed, 53 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 calculator.py
 create mode 100644 main.py
```

### Step 2: write the tests first

This time we try the habit from Chapter 13: write the tests first, including tests for behavior that does not exist yet. A failing test becomes a clear to-do item. Create `test_calculator.py`:

```python
import pytest

from calculator import calculate, format_result, parse_line


def test_four_operations():
    assert calculate(12, "*", 3) == 36
    assert calculate(7, "/", 2) == 3.5
    assert calculate(5, "-", 8) == -3
    assert calculate(2.5, "+", 2.5) == 5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculate(5, "/", 0)


def test_unknown_operator():
    with pytest.raises(ValueError):
        calculate(4, "x", 2)


def test_parse_line():
    assert parse_line(" 12 * 3 ") == (12.0, "*", 3.0)
    for wrong in ["10-3", "two + 3", "", "1 + 2 + 3"]:
        with pytest.raises(ValueError):
            parse_line(wrong)


def test_format_result():
    assert format_result(36.0) == "36"
    assert format_result(3.5) == "3.5"
    assert format_result(0.1 + 0.2) == "0.3"
```

Run the tests, and read the failure report slowly:

```console
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/projects/calculator
...
collected 5 items

test_calculator.py ....F                                                 [100%]

=================================== FAILURES ===================================
______________________________ test_format_result ______________________________

    def test_format_result():
>       assert format_result(36.0) == "36"
E       AssertionError: assert '36.0' == '36'
E
E         - 36
E         + 36.0

test_calculator.py:31: AssertionError
=========================== short test summary info ============================
FAILED test_calculator.py::test_format_result - AssertionError: assert '36.0'...
========================= 1 failed, 4 passed in ...s ==========================
```

The letter `F` marks a test that failed. In the FAILURES section, the `>` sign points to the line that failed, and the `E` lines explain why: the function returned `'36.0'`, but the test expected `'36'`.

The two `E` lines below that compare the two: `-` for what was expected, `+` for what we got. The line `test_calculator.py:31` gives the line number in the test file. The other four tests passed, so we know exactly which part to fix.

### Step 3: fixing format_result

We need two things. First, `round(x, 10)` (Chapter 6) rounds to 10 decimal places, so the tail `...00000000004` disappears. Second, if the result is a whole number, show it without `.0`. To check for that, floats have a method `is_integer()`:

```python
>>> (36.0).is_integer()
True
>>> (3.5).is_integer()
False
>>> round(0.1 + 0.2, 10)
0.3
```

Replace the function `format_result` in `calculator.py` with this version. The rest of the file stays the same:

```python
def parse_line(line):
    """Split '12 * 3' into (12.0, '*', 3.0)."""
    parts = line.split()
    if len(parts) != 3:
        raise ValueError("Use spaces, for example 12 * 3.")
    try:
        a = float(parts[0])
        b = float(parts[2])
    except ValueError:
        raise ValueError("Both sides must be numbers.")
    return a, parts[1], b


def format_result(x):
    """Show 36.0 as 36 and drop tails like 0.30000000000000004."""
    x = round(x, 10)
    if x.is_integer():
        return str(int(x))
    return str(x)


def calculate(a, operator, b):
    """Calculate a (operator) b. Dividing by zero raises ZeroDivisionError."""
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return a / b
    raise ValueError(f"Unknown operator {operator}. Use + - * /.")
```

Run the tests again:

```console
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/projects/calculator
...
collected 5 items

test_calculator.py .....                                                 [100%]

============================== 5 passed in ...s ===============================
```

All of them pass. Now try the whole session from the specification:

```console
$ python3 main.py
Simple calculator. Type 'quit' to stop.
calc> 12 * 3
= 36
calc> 7 / 2
= 3.5
calc> 0.1 + 0.2
= 0.3
calc> 5 / 0
Error: cannot divide by zero.
calc> two + 3
Error: Both sides must be numbers.
calc> 4 x 2
Error: Unknown operator x. Use + - * /.
calc> 10-3
Error: Use spaces, for example 12 * 3.
calc> quit
Goodbye.
```

Automated tests and trying things by hand complement each other. Pytest checks the functions with many cases in an instant. Trying the program by hand checks that all the parts are connected correctly, including the messages on the screen.

### Step 4: committing and looking at the changes

Before the commit, `git diff` (Chapter 15) shows what changed in `calculator.py`:

```console
$ git diff calculator.py
diff --git a/calculator.py b/calculator.py
index d62e1d5..e3f5d89 100644
--- a/calculator.py
+++ b/calculator.py
@@ -12,6 +12,10 @@ def parse_line(line):
 
 
 def format_result(x):
+    """Show 36.0 as 36 and drop tails like 0.30000000000000004."""
+    x = round(x, 10)
+    if x.is_integer():
+        return str(int(x))
     return str(x)
 
 
$ git add calculator.py test_calculator.py
$ git commit -m "Tidy the result format and add pytest tests"
[main e33276f] Tidy the result format and add pytest tests
 2 files changed, 37 insertions(+)
 create mode 100644 test_calculator.py
$ git log --oneline
e33276f (HEAD -> main) Tidy the result format and add pytest tests
18d7f1e First version of the terminal calculator
```

Lines that start with `+` were added, and lines without a sign are unchanged context. Deleted lines would start with `-`, but there are none here: the old line `return str(x)` is still used as the last line of the function.

Reading the diff before a commit is a good habit: you make sure that what goes into the history really is the change you intended.

### Uploading to GitHub

The steps are the same as in Project 1. Create an empty repository `calculator` on GitHub, then run `git remote add origin` with the address of that repository, and `git push -u origin main`.

### Ideas for going further

- Accept numbers written with thousands commas, for example `1,250 * 4`. Hint: `text.replace(",", "")` before `float()`. Add a test for it first.
- Add the operators `//`, `%`, and `**`. Note that `10 ** 400` with floats raises an `OverflowError`, which you also need to catch.
- Keep the last result in a variable, so that the user can type `result * 2`. Think first about which functions need to change, then write the tests.

## Project 3: To-do list manager

### Specification

You use this program like a terminal command, similar to `git`: one command, one run.

- `python3 tasks.py add TITLE` adds a new task that is not done yet.
- `python3 tasks.py list` shows all tasks with numbers, with `[x]` for the ones that are done and `[ ]` for the ones that are not.
- `python3 tasks.py done NUMBER` marks a task as done.
- `python3 tasks.py delete NUMBER` deletes a task.
- Tasks are stored in the file `tasks.csv`, so they are still there after the program ends and the computer is turned off.
- An empty title, a number that does not exist, and an unknown command are rejected with an error message. Error messages are printed to standard error (Chapter 4), and the program exits with code 1.

Example session:

```text
$ python3 tasks.py add Buy rice, eggs
Added: Buy rice, eggs
$ python3 tasks.py add Pay rent
Added: Pay rent
$ python3 tasks.py add Deposit savings
Added: Deposit savings
$ python3 tasks.py done 2
Done: Pay rent
$ python3 tasks.py list
1. [ ] Buy rice, eggs
2. [x] Pay rent
3. [ ] Deposit savings
$ python3 tasks.py delete 1
Deleted: Buy rice, eggs
$ python3 tasks.py done 5
Error: There is no task number 5.
```

### Plan

1. Store each task as a dictionary (Chapter 12) with two keys: `"title"` (text) and `"done"` (`True` or `False`). The whole to-do list is a list of dictionaries.
2. Every time the program runs: load the list from `tasks.csv`, carry out one command, then save it again if the list changed.
3. The user sees numbers that start at 1, while list indexes start at 0 (Chapter 11). One dedicated function takes care of this conversion and its checks.
4. Split the program into three files: `todo.py` (changes the list), `storage.py` (reads and writes the file), and `tasks.py` (reads the command and prints messages).

### Step 1: a first version that does not save yet

Set up the project folder. This time `.gitignore` also contains `tasks.csv`, because that file holds your personal data, not program code.

```console
$ cd ~/projects
$ mkdir todo-list
$ cd todo-list
$ git init
Initialized empty Git repository in /home/alex/projects/todo-list/.git/
$ echo "__pycache__/" > .gitignore
$ echo ".pytest_cache/" >> .gitignore
$ echo "tasks.csv" >> .gitignore
```

The first version keeps the tasks in an ordinary list. Write `tasks.py`:

```python
import sys

tasks = []

if len(sys.argv) < 2:
    print("Usage: python3 tasks.py add TITLE, or python3 tasks.py list")
elif sys.argv[1] == "add":
    title = " ".join(sys.argv[2:])
    tasks.append(title)
    print("Added:", title)
elif sys.argv[1] == "list":
    if not tasks:
        print("No tasks yet.")
    for number, title in enumerate(tasks, start=1):
        print(f"{number}. {title}")
```

For `python3 tasks.py add Pay rent`, `sys.argv` holds `['tasks.py', 'add', 'Pay', 'rent']`. The terminal splits what you type at every space (Chapter 2), so `" ".join(sys.argv[2:])` (Chapter 11) joins the words of the title back together. The argument `start=1` makes `enumerate` (Chapter 11) start counting from 1. Now try it:

```console
$ python3 tasks.py add Pay rent
Added: Pay rent
$ python3 tasks.py list
No tasks yet.
```

The task is gone. This is not a typo. It is an important lesson from Chapter 1. The list `tasks` lives in working memory (RAM).

Every `python3 tasks.py` command starts a new program with an empty list, then the program ends and its memory is thrown away. For data to last, it must be written to storage, that is, to a file.

This version is still worth committing, because we will compare it with the next one:

```console
$ git add .gitignore tasks.py
$ git commit -m "First version of the to-do list (does not save yet)"
[main (root-commit) 1df2460] First version of the to-do list (does not save yet)
 2 files changed, 18 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 tasks.py
```

### Step 2: saving to a CSV file

Why CSV with the `csv` module (Chapter 14), and not a text file that we split at the commas ourselves? Because a task title can contain a comma, like `Buy rice, eggs`.

The `csv` module knows how to wrap a title like that in quotation marks and how to read it back correctly. Write `storage.py`:

```python
import csv


def load(filename):
    """Read the tasks from a CSV file. If there is no file yet, the list is empty."""
    tasks = []
    try:
        with open(filename, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                done = row["done"] == "yes"
                tasks.append({"title": row["title"], "done": done})
    except FileNotFoundError:
        return []
    return tasks


def save(tasks, filename):
    """Write the whole list to a CSV file. The old contents are overwritten."""
    with open(filename, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["title", "done"])
        for task in tasks:
            status = "yes" if task["done"] else "no"
            writer.writerow([task["title"], status])
```

A few things to notice:

- `newline=""` (Chapter 14) is recommended by the documentation of the `csv` module whenever you open a CSV file. Without it, blank lines can appear between the data rows on Windows.
- The first time you use the program, `tasks.csv` does not exist yet. The `FileNotFoundError` (Chapter 14) is caught and treated as an empty list.
- `status = "yes" if task["done"] else "no"` is a **conditional expression**, a way to write a simple `if`/`else` on one line. If the condition in the middle is `True`, the result is the value on the left. If not, the result is the value on the right.

Try a conditional expression in interactive mode:

```python
>>> done = True
>>> "yes" if done else "no"
'yes'
>>> done = False
>>> "yes" if done else "no"
'no'
```

The result is the same as a four-line `if`/`else` that sets `status` to `"yes"` or `"no"`. Use this form only for choices as simple as this one.

Then write `todo.py`, with the functions that change the list. The functions `add`, `mark_done`, and `delete` return the task they changed, so that the message can mention its title.

```python
def add(tasks, title):
    title = title.strip()
    if not title:
        raise ValueError("The task title cannot be empty.")
    task = {"title": title, "done": False}
    tasks.append(task)
    return task


def to_index(tasks, number):
    """Turn a displayed number (text, from 1) into a list index (from 0)."""
    if not number.isdigit():
        raise ValueError("Give a task number, for example: done 2")
    if not 1 <= int(number) <= len(tasks):
        raise ValueError(f"There is no task number {number}.")
    return int(number) - 1


def mark_done(tasks, number):
    task = tasks[to_index(tasks, number)]
    task["done"] = True
    return task


def delete(tasks, number):
    return tasks.pop(to_index(tasks, number))


def format_tasks(tasks):
    if not tasks:
        return "No tasks yet."
    lines = []
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        lines.append(f"{number}. [{mark}] {task['title']}")
    return "\n".join(lines)
```

The function `to_index` is the gatekeeper. The functions `mark_done` and `delete` never touch the list before the number has been checked, so an `IndexError` cannot happen. Notice also that `format_tasks` returns text, one task per line, instead of printing it. That way, a test can check the result.

Finally, rewrite `tasks.py`:

```python
import sys

import storage
import todo

HELP = "Commands: list, add TITLE, done NUMBER, delete NUMBER"


def run(arguments, filename="tasks.csv"):
    """Carry out one command, then return a message for the user."""
    if not arguments:
        return HELP
    command = arguments[0]
    rest = " ".join(arguments[1:])
    data = storage.load(filename)
    if command == "list":
        return todo.format_tasks(data)
    elif command == "add":
        message = "Added: " + todo.add(data, rest)["title"]
    elif command == "done":
        message = "Done: " + todo.mark_done(data, rest)["title"]
    elif command == "delete":
        message = "Deleted: " + todo.delete(data, rest)["title"]
    else:
        raise ValueError(f"Unknown command '{command}'. {HELP}")
    storage.save(data, filename)
    return message


if __name__ == "__main__":
    try:
        print(run(sys.argv[1:]))
    except ValueError as error:
        print("Error:", error, file=sys.stderr)
        sys.exit(1)
```

The function `run` takes the list of arguments and the file name as parameters. Like the secret number in Project 1, this means it can be tested with a temporary file, without touching your real `tasks.csv`. The `list` command returns right away without saving, because the list has not changed.

At the bottom, `print(..., file=sys.stderr)` sends the message to standard error, not to standard output (Chapter 4).

On the screen the two look the same, but you notice the difference when the output is redirected to a file. Then `sys.exit(1)` ends the program with exit code 1, a sign to the terminal that something failed.

![Figure 17.3](images/ch17-todo-flow.png)

*Figure 17.3. What happens during a single run of python3 tasks.py done 2.*

Now repeat the earlier experiment:

```console
$ python3 tasks.py add Buy rice, eggs
Added: Buy rice, eggs
$ python3 tasks.py add Pay rent
Added: Pay rent
$ python3 tasks.py add Deposit savings
Added: Deposit savings
$ python3 tasks.py done 2
Done: Pay rent
$ python3 tasks.py list
1. [ ] Buy rice, eggs
2. [x] Pay rent
3. [ ] Deposit savings
$ cat tasks.csv
title,done
"Buy rice, eggs",no
Pay rent,yes
Deposit savings,no
```

The tasks survive from one command to the next. Look at the second line of `tasks.csv` too: the `csv` module wraps a title that contains a comma in quotation marks.

Now try some wrong commands, then check the exit code with `echo $?` (Chapter 4).

Remember from Chapter 4: a semicolon (`;`) separates two commands on one line, so `echo $?` immediately shows the exit code of the command before it:

```console
$ python3 tasks.py delete 1
Deleted: Buy rice, eggs
$ python3 tasks.py done 5; echo $?
Error: There is no task number 5.
1
$ python3 tasks.py delete
Error: Give a task number, for example: done 2
$ python3 tasks.py add
Error: The task title cannot be empty.
$ python3 tasks.py
Commands: list, add TITLE, done NUMBER, delete NUMBER
```

One warning about the terminal: a title that contains characters with a special meaning in the shell, such as `&`, `'`, or `(`, must be wrapped in quotation marks, for example `python3 tasks.py add "Wash & iron"`.

Without the quotes, the shell interprets those characters before your program ever receives them.

Save this version. Notice that `tasks.csv` does not appear in `git status`, because `.gitignore` already tells Git to ignore it:

```console
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   tasks.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        storage.py
        todo.py

no changes added to commit (use "git add" and/or "git commit -a")
$ git add todo.py storage.py tasks.py
$ git commit -m "Save tasks to CSV, add done and delete commands"
[main 5f5d7a5] Save tasks to CSV, add done and delete commands
 3 files changed, 93 insertions(+), 13 deletions(-)
 create mode 100644 storage.py
 create mode 100644 todo.py
```

### Step 3: testing

There are two groups of things to test: the functions in `todo.py`, and saving to a file. For saving, we do not want a test to overwrite your own `tasks.csv`.

Pytest provides **`tmp_path`**: if a test function has a parameter named `tmp_path`, pytest gives it a new, empty temporary folder. The expression `tmp_path / "try_it.csv"` means the path of the file `try_it.csv` inside that folder.

Write `test_todo.py`:

```python
import pytest

import todo


def test_add_done_format():
    data = []
    todo.add(data, "  Buy rice ")
    todo.add(data, "Pay rent")
    todo.mark_done(data, "2")
    assert todo.format_tasks(data) == "1. [ ] Buy rice\n2. [x] Pay rent"


def test_empty_list():
    assert todo.format_tasks([]) == "No tasks yet."


def test_empty_title_rejected():
    with pytest.raises(ValueError):
        todo.add([], "   ")


def test_invalid_number():
    data = [{"title": "Wash the motorcycle", "done": False}]
    for number in ["0", "2", "two", "", "-1"]:
        with pytest.raises(ValueError):
            todo.delete(data, number)
    assert len(data) == 1
```

The last line makes sure that a wrong number does not delete anything. Then write `test_storage.py`:

```python
import storage
from tasks import run


def test_save_then_load(tmp_path):
    path = tmp_path / "try_it.csv"
    data = [{"title": "Buy rice, eggs", "done": False},
            {"title": "Pay rent", "done": True}]
    storage.save(data, path)
    assert storage.load(path) == data


def test_file_does_not_exist_yet(tmp_path):
    assert storage.load(tmp_path / "missing.csv") == []


def test_run_several_commands(tmp_path):
    path = tmp_path / "tasks.csv"
    run(["add", "Deposit", "savings"], path)
    assert run(["done", "1"], path) == "Done: Deposit savings"
    assert run(["list"], path) == "1. [x] Deposit savings"
```

The first test is called a **round trip** test: save, load again, and the result must be exactly the same. The last test runs several commands in a row on one file, just as you do in the terminal. Run all the tests. Pytest finds both `test_*.py` files by itself:

```console
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/projects/todo-list
...
collected 7 items

test_storage.py ...                                                      [ 42%]
test_todo.py ....                                                        [100%]

============================== 7 passed in ...s ===============================
$ git add test_todo.py test_storage.py
$ git commit -m "Add tests for the to-do list and storage"
[main ba73579] Add tests for the to-do list and storage
 2 files changed, 49 insertions(+)
 create mode 100644 test_storage.py
 create mode 100644 test_todo.py
$ git log --oneline
ba73579 (HEAD -> main) Add tests for the to-do list and storage
5f5d7a5 Save tasks to CSV, add done and delete commands
1df2460 First version of the to-do list (does not save yet)
```

### Uploading to GitHub

This works the same as in the previous two projects: create an empty repository `todo-list`, then run `git remote add origin` and `git push -u origin main`.

Because `tasks.csv` is in `.gitignore`, your personal to-do list is not uploaded. Always check with `git status` before you push: only files that you really mean to share should go into the history.

### Ideas for going further

- Add a `clear` command that deletes all tasks that are done. Hint: build a new list with only the tasks that are not done yet (Chapter 11).
- Add a due date: `add Pay rent --due 2027-01-05`. Store it as a third column in the CSV, then sort the display by due date.
- Combine it with Projects 1 and 2 in one folder with one menu, or turn this version into an interactive one with a `tasks> ` prompt like the calculator. The functions in `todo.py` and `storage.py` can be reused without any changes.

## Mixed review

Do these problems without opening the other chapters. The chapter each problem comes from is given in parentheses, so you know what to review if you get it wrong.

For problems where you predict the output, write your prediction on paper first, and only then run the code. Some problems use the folders from the three projects above, so do the projects first.

**1.** (Chapter 1 and Chapter 2)

(a) Which of these four names is best for a Python program file, and why: `Final Project.py`, `final_project.py`, `FINAL_PROJECT.PY`, `final project.txt`?  
(b) In the folder `~/projects/calculator`, the command `ls` does not show `.gitignore`. Why not, and which command does show it?

<details>
<summary>Answer 1</summary>

(a) `final_project.py`. The name is lowercase, has no spaces, uses an underscore, and has the extension `.py`. Names with spaces are a nuisance in the terminal (they must be quoted).

Names with capital letters are easy to mistype, because Linux distinguishes between uppercase and lowercase. The extension `.txt` does not mark a Python program.

(b) A name that starts with a dot is a hidden file (Chapter 1). The option `-a` (*all*) shows it. Notice also `.git` (the repository), `.pytest_cache` (made by pytest), and `__pycache__` (made by Python when `main.py` imports `calculator.py`):

```console
$ cd ~/projects/calculator
$ ls
__pycache__  calculator.py  main.py  test_calculator.py
$ ls -a
.   .git        .pytest_cache  calculator.py  test_calculator.py
..  .gitignore  __pycache__    main.py
```

</details>

**2.** (Chapter 1 and Chapter 2) You are in `/home/alex/projects/calculator`.

(a) Write the relative path to the file `guess.py` from Project 1.

(b) You then run `cd ..`, `cd guess-number`, `cd -`, and `pwd`, in that order. What does `cd -` print, and what does `pwd` print?

<details>
<summary>Answer 2</summary>

(a) `../guess-number/guess.py`.

(b) `cd -` goes back to the previous folder, which is `/home/alex/projects`, and prints the name of that folder. That is why `pwd` also prints `/home/alex/projects`.

```console
$ cd ~/projects/calculator
$ ls ../guess-number/guess.py
../guess-number/guess.py
$ cd ..
$ cd guess-number
$ cd -
/home/alex/projects
$ pwd
/home/alex/projects
```

</details>

**3.** (Chapter 5 and Chapter 6) Predict the output before you run it:

```python
print(7 / 2, 7 // 2, 7 % 2)
print("7" + "2", "7" * 2, int("7") * 2)
print(1 + 2 * 3 ** 2)
```

<details>
<summary>Answer 3</summary>

`/` always produces a float, `//` throws away the remainder, and `%` gives the remainder. On strings, `+` and `*` join and repeat text. The power is calculated first: 1 + 2 × 9 = 19.

```text
3.5 3 1
72 77 14
19
```

</details>

**4.** (Chapter 3) The folder `~/downloads` contains `photo1.jpg`, `photo2.jpg`, `notes.txt`, and `recipe.txt`. Write the commands that go into that folder, create a folder `text`, move all the `.txt` files into `text` with one command, and then check the contents of both folders.

<details>
<summary>Answer 4</summary>

If you are not sure, try the wildcard pattern with `echo *.txt` first, so that you know which files will be affected.

```console
$ cd ~/downloads
$ mkdir text
$ mv *.txt text/
$ ls
photo1.jpg  photo2.jpg  text
$ ls text
notes.txt  recipe.txt
```

</details>

**5.** (Chapter 6) The following program stops with an error when the user types `20`. Which error, why, and how do you fix it?

```python
age = input("Your age: ")
print("Next year you will be", age + 1)
```

<details>
<summary>Answer 5</summary>

`TypeError: can only concatenate str (not "int") to str`. `input()` always returns a str, so `age` holds the text `"20"`, and text cannot be added to a number. Convert it with `int()` first:

```python
age = int(input("Your age: "))
print("Next year you will be", age + 1)
```

The output:

```text
Your age: 20
Next year you will be 21
```

</details>

**6.** (Chapter 7) Predict the output:

```python
word = "Programming"
print(word[0], word[-1], word[3:7])
print(word.lower().count("m"), len(word))
print(word[::-1][:4])
```

<details>
<summary>Answer 6</summary>

Indexes start at 0, and `[3:7]` takes indexes 3 through 6. `count("m")` counts in `"programming"`. The reversed word is `"gnimmargorP"`, and its first four letters are `"gnim"`.

```text
P g gram
2 11
gnim
```

</details>

**7.** (Chapter 15) In the folder `~/projects/guess-number`, you add a line to `README.md`, then immediately run `git commit -m "Update README"` without `git add`. What happens? Write the correct commands.

<details>
<summary>Answer 7</summary>

Git refuses to make a commit, because there is nothing in the staging area. A change goes into a commit only after `git add`.

```console
$ cd ~/projects/guess-number
$ echo "Built as a final project for Coding Stage 0." >> README.md
$ git commit -m "Update README"
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   README.md

no changes added to commit (use "git add" and/or "git commit -a")
$ git add README.md
$ git commit -m "Update README"
[main 038506b] Update README
 1 file changed, 1 insertion(+)
```

</details>

**8.** (Chapter 8 and Chapter 10) Predict the output, then explain the mistake.

Fix it in the form of a function `letter_grade(score)` with the rules from Chapter 8: `"A"` for a score of 85 or more, `"B"` for 70 or more, `"C"` for 55 or more, `"D"` for 40 or more, and `"E"` for anything else.

```python
score = 90
if score >= 40:
    print("D")
elif score >= 55:
    print("C")
elif score >= 70:
    print("B")
elif score >= 85:
    print("A")
else:
    print("E")
```

<details>
<summary>Answer 8</summary>

The output is `D`, although a score of 90 should give `A`. The condition `score >= 40` is already true for 90, so the first branch is chosen and the other branches are never checked. Check the highest limit first:

```text
D
```

```python
def letter_grade(score):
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

</details>

**9.** (Chapter 9) Predict the output. Make a trace table of the values of `i` and `total` if you need one.

```python
total = 0
for i in range(1, 10):
    if i % 3 == 0:
        continue
    if i > 7:
        break
    total += i
print(total)
```

<details>
<summary>Answer 9</summary>

`19`. The numbers 3 and 6 are skipped by `continue`. The total grows by 1, 2, 4, 5, and 7. When `i` is 8, `break` stops the loop before 8 is added.

```text
19
```

</details>

**10.** (Chapter 4) The file `~/practice/sales.csv` contains the data below.

(a) Write a command that counts how many lines contain `coffee`.

(b) Write a one-line pipeline that shows how many times each item appears, starting with the most frequent one. The header line must not be counted.

```text
date,item,quantity,price
2026-12-01,coffee,3,5000
2026-12-01,tea,2,4000
2026-12-02,coffee,1,5000
2026-12-02,bread,4,3500
2026-12-03,coffee,2,5000
2026-12-03,tea,1,4000
```

<details>
<summary>Answer 10</summary>

(a) `grep -c coffee sales.csv`.

(b) `grep -v` drops the header line, `cut` takes the second column, `sort` groups equal names together, `uniq -c` counts them, and `sort -nr` sorts the numbers from largest to smallest.

```console
$ cd ~/practice
$ grep -c coffee sales.csv
3
$ grep -v date sales.csv | cut -d, -f2 | sort | uniq -c | sort -nr
      3 coffee
      2 tea
      1 bread
```

</details>

**11.** (Chapter 10 and Chapter 13) Write a function `ride_fare(distance_km)`. The fare is Rp10,000 for the first 2 km (a distance of 1 or 2 km still costs Rp10,000), plus Rp2,500 for every km after that (Rp is the Indonesian rupiah). The distance is a whole number.

If the distance is 0 or negative, the function raises a `ValueError`. Example: `ride_fare(5)` returns `17500`.

<details>
<summary>Answer 11</summary>

Work out the extra distance first. Another correct way: `10000 + max(0, distance_km - 2) * 2500`.

```python
def ride_fare(distance_km):
    if distance_km <= 0:
        raise ValueError("The distance must be more than 0 km.")
    if distance_km <= 2:
        return 10000
    return 10000 + (distance_km - 2) * 2500
```

</details>

**12.** (Chapter 10) Predict what happens when this program runs, then fix it:

```python
def square(x):
    print(x * x)


result = square(4) + 1
print(result)
```

<details>
<summary>Answer 12</summary>

The program prints `16`, then stops with a `TypeError`. The function `square` only prints and has no `return`, so its result is `None`, and `None + 1` cannot be calculated. The last line of the error message:

```text
16
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

The fix: replace `print(x * x)` with `return x * x`. The program then prints `17`.

</details>

**13.** (Chapter 11) Predict the output:

```python
a = [3, 1, 2]
b = a
b.append(5)
c = sorted(a)
a.sort(reverse=True)
print(a)
print(b)
print(c)
```

<details>
<summary>Answer 13</summary>

`b = a` does not make a copy. Both names point to the same list, so `append` through `b` and `sort` through `a` change the same list. In contrast, `sorted` makes a new list, and that list was made before `a.sort` ran.

```text
[5, 3, 2, 1]
[5, 3, 2, 1]
[1, 2, 3, 5]
```

</details>

**14.** (Chapter 4 and Project 3) In the folder `~/projects/todo-list`, you run `python3 tasks.py list > summary.txt`, then `python3 tasks.py delete 9 > result.txt`.

(a) What appears on the screen for each command?  
(b) What do `summary.txt` and `result.txt` contain?  
(c) What does `echo $?` print right after the second command?

<details>
<summary>Answer 14</summary>

(a) The first command shows nothing, because its output is redirected to a file. The second command still shows the error message, because that message is sent to standard error and `>` redirects only standard output.

(b) `summary.txt` contains the to-do list, while `result.txt` is empty (0 bytes).

(c) `1`.

```console
$ cd ~/projects/todo-list
$ python3 tasks.py list > summary.txt
$ python3 tasks.py delete 9 > result.txt; echo $?
Error: There is no task number 9.
1
$ cat summary.txt
1. [x] Pay rent
2. [ ] Deposit savings
$ wc -c result.txt
0 result.txt
```

</details>

**15.** (Chapter 11 and Chapter 12) Write a function `sales_summary(records)` that takes a list of tuples `(item, quantity)` and returns a dictionary with the total quantity per item. Example: `sales_summary([("coffee", 2), ("tea", 1), ("coffee", 3)])` returns `{"coffee": 5, "tea": 1}`. An empty list gives an empty dictionary.

<details>
<summary>Answer 15</summary>

This is the counting pattern with `get` and a default value of 0 (Chapter 12). Another way: check `if item in result` first.

```python
def sales_summary(records):
    result = {}
    for item, quantity in records:
        result[item] = result.get(item, 0) + quantity
    return result
```

</details>

**16.** (Chapter 12) Predict the output:

```python
monday = {"Ani", "Budi", "Citra", "Dodi"}
tuesday = {"Citra", "Eka", "Ani"}
print(sorted(monday & tuesday))
print(sorted(monday - tuesday))
print(len(monday | tuesday))
```

<details>
<summary>Answer 16</summary>

`&` takes what is in both sets, `-` takes what is only in the first set, and `|` combines them without duplicates. We use `sorted` because a set has no fixed order.

```text
['Ani', 'Citra']
['Budi', 'Dodi']
5
```

</details>

**17.** (Chapter 13) Predict the output:

```python
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "undefined"


for x, y in [(6, 3), (1, 0), ("6", 2)]:
    try:
        print(divide(x, y))
    except TypeError:
        print("wrong type")
```

<details>
<summary>Answer 17</summary>

The error in the second division is caught inside `divide`. The third division raises a `TypeError` (text divided by a number), which is not caught inside `divide`, so it travels up to the caller and is caught there.

```text
2.0
undefined
wrong type
```

</details>

**18.** (Chapter 3 and Chapter 15) You want to add a line to the `README.md` of Project 1, but by mistake you type `echo "Made for learning." > README.md` with a single `>`.

What happens to the file? How do you get its contents back with Git, and then add the line correctly?

<details>
<summary>Answer 18</summary>

A single `>` overwrites the whole file, so `README.md` contains only that one new line.

Because the old contents were already committed, `git restore` brings them back from the last commit. Then add the line with `>>`. Your `README.md` may look slightly different, depending on what you added in problem 7.

```console
$ cd ~/projects/guess-number
$ echo "Made for learning." > README.md
$ cat README.md
Made for learning.
$ git restore README.md
$ cat README.md
# Guess the Number
Run: python3 guess.py (or python3 guess.py 42 for test mode).
Test: python3 -m pytest
Built as a final project for Coding Stage 0.
$ echo "Made for learning." >> README.md
$ git diff
diff --git a/README.md b/README.md
index 915a499..dfba0d0 100644
--- a/README.md
+++ b/README.md
@@ -2,3 +2,4 @@
 Run: python3 guess.py (or python3 guess.py 42 for test mode).
 Test: python3 -m pytest
 Built as a final project for Coding Stage 0.
+Made for learning.
```

</details>

**19.** (Chapter 13) In the folder `~/practice` from problem 10, save the function `letter_grade` from problem 8 in the file `grades.py`. Write a file `test_grades.py` with at least three test functions for pytest.

Test ordinary scores, scores exactly at the boundaries (85, 70, 55, 40) together with the numbers just below them, and scores outside 0 to 100.

A score out of range must raise a `ValueError`. Change `letter_grade` as needed so that the last test passes, then run pytest.

<details>
<summary>Answer 19</summary>

Go to the practice folder first:

```console
$ cd ~/practice
```

Add the range check at the start of `letter_grade`. The file `grades.py`:

```python
def letter_grade(score):
    if not 0 <= score <= 100:
        raise ValueError("The score must be from 0 to 100.")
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

The file `test_grades.py`:

```python
import pytest

from grades import letter_grade


def test_ordinary_scores():
    assert letter_grade(95) == "A"
    assert letter_grade(75) == "B"
    assert letter_grade(30) == "E"


def test_exactly_at_boundaries():
    assert letter_grade(85) == "A"
    assert letter_grade(84) == "B"
    assert letter_grade(70) == "B"
    assert letter_grade(69) == "C"
    assert letter_grade(55) == "C"
    assert letter_grade(54) == "D"
    assert letter_grade(40) == "D"
    assert letter_grade(39) == "E"


def test_out_of_range():
    for score in [-1, 101]:
        with pytest.raises(ValueError):
            letter_grade(score)
```

```console
$ python3 -m pytest
============================= test session starts ==============================
platform linux -- Python 3..., pytest-..., pluggy-...
rootdir: /home/alex/practice
...
collected 3 items

test_grades.py ...                                                       [100%]

============================== 3 passed in ...s ===============================
```

</details>

**20.** (Chapter 14) Write a function `average_from_file(filename)` that reads a text file with one number per line, ignores blank lines, and returns the average.

If there are no numbers at all, the function raises a `ValueError`. For a file that contains `80`, `90`, a blank line, and `70`, the result is `80.0`.

<details>
<summary>Answer 20</summary>

Collect the numbers in a list, then calculate `sum` divided by `len`. Another way: add up and count directly inside the loop.

```python
def average_from_file(filename):
    numbers = []
    with open(filename, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                numbers.append(float(line))
    if not numbers:
        raise ValueError("The file contains no numbers.")
    return sum(numbers) / len(numbers)
```

</details>

**21.** (Chapter 15) Turn the folder `~/practice` from problem 19 into a Git repository. Ignore `__pycache__/` and `.pytest_cache/`. Commit only `.gitignore`, `grades.py`, and `test_grades.py` (without `sales.csv`), then show the history with one line per commit.

<details>
<summary>Answer 21</summary>

Name the files one by one in `git add`, so that `sales.csv` is not included.

```console
$ git init
Initialized empty Git repository in /home/alex/practice/.git/
$ echo "__pycache__/" > .gitignore
$ echo ".pytest_cache/" >> .gitignore
$ git add .gitignore grades.py test_grades.py
$ git commit -m "Add the letter grade function and its tests"
[main (root-commit) e28effd] Add the letter grade function and its tests
 3 files changed, 41 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 grades.py
 create mode 100644 test_grades.py
$ git log --oneline
e28effd (HEAD -> main) Add the letter grade function and its tests
```

</details>

**22.** (Chapter 16) Still in `~/practice`, create a branch `add-readme`, create a `README.md` with a single title line, and commit it on that branch. Then go back to `main` and merge the branch. What kind of merge happens, and why? Delete the branch afterwards.

<details>
<summary>Answer 22</summary>

It is a *fast-forward*. Since the branch was created, `main` has had no new commits, so Git only needs to move `main` forward to the last commit of the branch, without making a merge commit.

```console
$ git switch -c add-readme
Switched to a new branch 'add-readme'
$ echo "# Letter grade practice" > README.md
$ git add README.md
$ git commit -m "Add README"
[add-readme 157bec3] Add README
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
$ git switch main
Switched to branch 'main'
$ git merge add-readme
Updating e28effd..157bec3
Fast-forward
 README.md | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
$ git branch -d add-readme
Deleted branch add-readme (was 157bec3).
```

</details>

**23.** (Chapter 16) When you merge the branch `raise-price` into `main`, Git reports a conflict and the file `menu.txt` looks like the one below. Explain what each marker means.

If the price from the branch `raise-price` is the correct one, write the final contents of the file and the commands that complete the merge.

```text
<<<<<<< HEAD
Coffee price: Rp5,500
=======
Coffee price: Rp6,000
>>>>>>> raise-price
```

<details>
<summary>Answer 23</summary>

The part between `<<<<<<< HEAD` and `=======` is the content from the branch you are on (`main`). The part between `=======` and `>>>>>>> raise-price` is the content from the branch being merged.

Open the file in your editor and delete the three marker lines together with the version you do not want, so that only this is left:

```text
Coffee price: Rp6,000
```

Then mark the conflict as resolved with `git add menu.txt`. Finally, make the merge commit with `git commit -m "Merge raise-price"`. You can also run just `git commit`, which opens an editor with a ready-made message.

</details>

**24.** (Chapter 4, Chapter 11, Chapter 12, and Chapter 14) Write a program `recap.py` in the folder `~/practice` that reads `sales.csv` from problem 10.

The program prints the revenue (quantity times price) per item, from largest to smallest, in the format `coffee: Rp30,000`. Then write a terminal command that shows only the item with the largest revenue.

<details>
<summary>Answer 24</summary>

Collect the revenue per item in a dictionary, then sort it. The sorting trick: tuples are compared starting with their first element, so a list of `(revenue, item)` tuples sorted in reverse ends up ordered from the largest revenue.

```python
import csv

revenue = {}
with open("sales.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        amount = int(row["quantity"]) * int(row["price"])
        revenue[row["item"]] = revenue.get(row["item"], 0) + amount

ranking = [(total, item) for item, total in revenue.items()]
ranking.sort(reverse=True)
for total, item in ranking:
    print(f"{item}: Rp{total:,}")
```

```console
$ python3 recap.py
coffee: Rp30,000
bread: Rp14,000
tea: Rp12,000
$ python3 recap.py | head -n 1
coffee: Rp30,000
```

</details>

## Next steps

Congratulations. You have written three programs that run, are tested, and are stored in Git. That is no small thing: many people stop before they get this far.

The next steps on the roadmap:

- Finish CS50P all the way to the end, including every *problem set* and the final project. The material will feel familiar, and the exercises strengthen what you have learned here.
- Finish The Missing Semester lectures on the shell, editors, and Git. You will find many terminal tricks that speed up your work.
- After that, move on to Stage 1 of the roadmap, which is CS50x. There you learn C, data structures, algorithms, and how memory works in more depth.

Most important of all: make projects of your own. Pick a small problem from your own life, for example tracking your boarding house expenses, working out the schedule of a savings club, or summarizing exam scores from a CSV file.

Write the specification, build a simple version, test it, commit it, then improve it little by little. The pattern from this chapter works for a project of any size.

## Further reading

These readings are free. Use them after you finish this chapter.

- [CS50P (the whole course, including the Final Project)](https://cs50.harvard.edu/python/)
- [The Missing Semester 2026 (all lectures)](https://missing.csail.mit.edu)

---

[← Chapter 16](16-branches-merging-and-github.md) · [All chapters](README.md)
