# Chapter 14. Files and modules

[← Chapter 13](13-errors-exceptions-and-testing.md) · [All chapters](README.md) · [Chapter 15 →](15-git-basics-saving-the-history-of-your-work.md)

> [!NOTE]
> After this chapter, you can read and write text files and CSV files from a Python program, so your data stays saved after the program ends.
>
> You can also use built-in modules such as `math`, `random`, and `csv`, and split a program into several files. Finally, you will see how to install third-party packages with `pip`.
>
> **Prerequisites:** Chapters 2 to 4 (folders, paths, and the terminal) and Chapters 5 to 13, especially Chapter 12 (dictionaries) and Chapter 13 (exceptions).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Opening and reading a file](#opening-and-reading-a-file)
  - [Closing files automatically with with](#closing-files-automatically-with-with)
  - [Reading line by line](#reading-line-by-line)
  - [Writing and appending](#writing-and-appending)
  - [Relative paths and FileNotFoundError](#relative-paths-and-filenotfounderror)
  - [Modules and import](#modules-and-import)
  - [Reading CSV files with the csv module](#reading-csv-files-with-the-csv-module)
  - [Making your own module](#making-your-own-module)
  - [Command-line arguments with sys.argv](#command-line-arguments-with-sysargv)
  - [Third-party packages, pip, and virtual environments](#third-party-packages-pip-and-virtual-environments)
- [Worked examples](#worked-examples)
  - [Example 1: Recording daily expenses](#example-1-recording-daily-expenses)
  - [Example 2: Summarizing a shop's sales per item](#example-2-summarizing-a-shops-sales-per-item)
  - [Example 3: A small quiz from a question file](#example-3-a-small-quiz-from-a-question-file)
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

Until now, all the data in your programs disappeared as soon as the program ended. Variables live in working memory (RAM), and that memory is given back when the program stops (Chapter 1).

If you want your expense notes, to-do list, or student scores to still be there tomorrow, the program must save them to a **file** in storage.

Almost all data work starts with files. In machine learning, training data often comes as CSV files with thousands of rows.

Large programs are not written in a single file either. The code is split into **modules**, and programmers use many modules made by other people. This chapter is the bridge from practice programs to programs that are truly useful.

## Core concepts

Prepare a working folder and a small text file with the commands from Chapter 3.

```console
$ mkdir ch14
$ cd ch14
$ echo "rice" > shopping.txt
$ echo "eggs" >> shopping.txt
$ echo "cooking oil" >> shopping.txt
$ cat shopping.txt
rice
eggs
cooking oil
```

### Opening and reading a file

Save the following program as `read.py` in the folder `ch14`, then run it from the same folder.

```python
file = open("shopping.txt", "r", encoding="utf-8")
content = file.read()
file.close()
print(content)
print(repr(content))
print(len(content), "characters")
```

```console
$ python3 read.py
rice
eggs
cooking oil

'rice\neggs\ncooking oil\n'
22 characters
```

Let's take it apart:

- `open()` opens a file and returns a **file object**, a kind of handle for reading or writing that file.
- The first argument is the file name. The second argument is the **mode**: `"r"` (*read*) is for reading. If you leave the mode out, Python uses `"r"`.
- `encoding="utf-8"` says how to turn bytes into letters (remember Chapter 1: text is stored as numbers). Without this argument, Windows sometimes uses other rules, and letters such as "é" can get garbled. Make it a habit to always write it.
- `read()` reads the whole content of the file into one string.
- `close()` closes the file. If you forget to close a file, the data you wrote may not really be saved yet.

The function `repr()` shows a string exactly as it is, including the quotation marks and special characters. You can see that every line ends with `\n` (Chapter 7). That is why `print(content)` leaves one empty line at the end.

### Closing files automatically with with

Having to remember `close()` is a nuisance, especially if an exception happens before the `close()` line. Python offers the `with` statement:

```python
with open("shopping.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content.upper())
```

The output:

```text
RICE
EGGS
COOKING OIL
```

It means: open the file, name it `file`, and run the indented block. As soon as the block ends, the file is closed automatically, even if an exception happened inside. This is similar to `finally` in Chapter 13. From now on, always use `with` to open files.

### Reading line by line

You can loop over a file object with `for`, one line per round. This saves memory, even for very large files.

```python
with open("shopping.txt", encoding="utf-8") as file:
    for line in file:
        print(repr(line))
```

The output:

```text
'rice\n'
'eggs\n'
'cooking oil\n'
```

Every line still carries its `\n`. We usually remove it with `strip()` from Chapter 7. The next example also uses `enumerate` from Chapter 11 to number the lines.

```python
with open("shopping.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}. {line.strip()}")
```

The output:

```text
1. rice
2. eggs
3. cooking oil
```

There is also the method `readlines()`, which returns a list of all the lines (still with `\n`). Use it when you need all the lines at once, for example to count them with `len()`.

| Way | Result |
|---|---|
| `file.read()` | one string with the whole content |
| `for line in file:` | one line per round, including `\n` |
| `file.readlines()` | a list of all the lines, including `\n` |

### Writing and appending

To write, use the mode `"w"` (*write*). If the file does not exist yet, Python creates it. Save this as `write.py`:

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Day 1: learn files\n")
    file.write("Day 2: learn modules\n")
```

```console
$ python3 write.py
$ cat notes.txt
Day 1: learn files
Day 2: learn modules
```

Two important things:

- Unlike `print()`, `write()` does not add `\n` by itself. You have to write it.
- The mode `"w"` **empties** an existing file before writing. The old content is lost without warning and does not go to the trash, just like `>` in Chapter 3.

To add to the end of a file without deleting the old content, use the mode `"a"` (*append*), the counterpart of `>>` in the terminal.

```python
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Day 3: practice CSV\n")
```

```console
$ python3 append.py
$ cat notes.txt
Day 1: learn files
Day 2: learn modules
Day 3: practice CSV
```

![Figure 14.1](images/ch14-file-modes.png)

*Figure 14.1. The content of a file before and after it is opened in mode r, w, and a.*

| Mode | Meaning | If the file does not exist | If the file already exists |
|---|---|---|---|
| `"r"` | read | `FileNotFoundError` | read from the start |
| `"w"` | write | created | its content is emptied first |
| `"a"` | append | created | written at the end |

### Relative paths and FileNotFoundError

The name `"shopping.txt"` is a relative path (Chapter 1 and Chapter 2). Python looks for it in the **current folder**, which is the folder you are in when you type `python3`, not the folder where the `.py` file is stored. If the file is not found, `open()` raises a `FileNotFoundError`.

```python
>>> open("missing.txt", encoding="utf-8")
Traceback (most recent call last):
  ...
FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
```

A good program catches this exception in the way you learned in Chapter 13. Save this as `count_shopping.py`:

```python
try:
    with open("shopping.txt", encoding="utf-8") as file:
        count = len(file.readlines())
    print(f"There are {count} items on the shopping list.")
except FileNotFoundError:
    print("The file shopping.txt was not found in the current folder.")
```

Now run it from two different folders:

```console
$ cd ~
$ python3 ch14/count_shopping.py
The file shopping.txt was not found in the current folder.
$ cd ch14
$ python3 count_shopping.py
There are 3 items on the shopping list.
```

In the first run, the current folder is `/home/alex`, so Python looks for `/home/alex/shopping.txt`, which does not exist. So make it a habit to run a program from its project folder. Inside Python strings, keep writing `/` as the folder separator, on Windows too.

### Modules and import

A **module** is a Python file with functions and values that other programs can use. Python comes with hundreds of ready-made modules called the **standard library**. To use one, write `import` followed by the module name, then call its contents with a dot.

```python
>>> import math
>>> math.sqrt(16)
4.0
>>> math.pi
3.141592653589793
>>> math.ceil(2.1)
3
```

`math.sqrt` computes a square root, `math.pi` is the value of pi, and `math.ceil` rounds up. The module `random` makes random numbers:

```python
import random

print(random.randint(1, 6))
print(random.choice(["fried rice", "chicken noodles", "soup"]))
```

`random.randint(1, 6)` picks an integer from 1 to 6, **including both ends**. This is different from `range()` in Chapter 9. `random.choice` picks one item from a list. The result can be different on every run, so we do not show the output.

How do you test a program with random results? Use `random.seed()` with a number. Random numbers on a computer are really computed from a starting point called a **seed**. The same seed gives the same sequence.

```python
>>> import random
>>> random.seed(42)
>>> random.randint(1, 6), random.randint(1, 6), random.randint(1, 6)
(6, 1, 1)
>>> random.seed(42)
>>> random.randint(1, 6), random.randint(1, 6), random.randint(1, 6)
(6, 1, 1)
```

There are two other forms of `import`:

- `from math import sqrt` takes only `sqrt`, so you can simply write `sqrt(16)` without `math.`. You already used this form in Chapter 13: `from ride import ride_fare`.
- `import random as rnd` gives the module a short name, so you write `rnd.randint(1, 6)`. Later you will often see `import numpy as np` in machine learning.

```python
>>> from math import sqrt, pi
>>> sqrt(81)
9.0
>>> import math as m
>>> round(m.pi, 2)
3.14
```

To read the explanation of a function, use `help()`. In interactive mode, a long explanation opens in a viewer like `less` (Chapter 3). Press `q` to leave it.

```python
import math

help(math.sqrt)
```

The output:

```text
Help on built-in function sqrt in module math:

sqrt(x, /)
    Return the square root of x.
```

### Reading CSV files with the csv module

**CSV** (*comma-separated values*) is a text file in the form of a table. Each line is one record, and its columns are separated by commas.

The first line usually holds the column names and is called the **header**. Create the file `sales.csv` in VS Code with the following content, then check it with `cat`.

```console
$ cat sales.csv
date,item,quantity,price
2026-12-01,coffee,3,4000
2026-12-01,tea,2,3000
2026-12-01,fritters,10,1000
2026-12-02,coffee,5,4000
2026-12-02,fritters,8,1000
2026-12-03,tea,4,3000
2026-12-03,coffee,2,4000
```

You could cut each line with `split(",")`. But CSV has extra rules. For example, a field that contains a comma is written inside quotation marks: `"fried rice, spicy"`. The module `csv` already handles all of those rules. `csv.reader` gives you each row as a list of strings.

```python
import csv

with open("sales.csv", encoding="utf-8", newline="") as file:
    for row in csv.reader(file):
        print(row)
```

```console
$ python3 view_csv.py
['date', 'item', 'quantity', 'price']
['2026-12-01', 'coffee', '3', '4000']
['2026-12-01', 'tea', '2', '3000']
['2026-12-01', 'fritters', '10', '1000']
['2026-12-02', 'coffee', '5', '4000']
['2026-12-02', 'fritters', '8', '1000']
['2026-12-03', 'tea', '4', '3000']
['2026-12-03', 'coffee', '2', '4000']
```

Notice that even the numbers are read as strings, such as `'3'`. You must convert them with `int()` before you calculate. The documentation of the `csv` module recommends the argument `newline=""`, so that the module itself takes care of the line endings.

Even more convenient, `csv.DictReader` uses the header as keys, so each row becomes a dictionary (Chapter 12). The header is not treated as data.

```python
import csv

with open("sales.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        revenue = int(row["quantity"]) * int(row["price"])
        print(row["date"], row["item"], revenue)
```

```console
$ python3 revenue.py
2026-12-01 coffee 12000
2026-12-01 tea 6000
2026-12-01 fritters 10000
2026-12-02 coffee 20000
2026-12-02 fritters 8000
2026-12-03 tea 12000
2026-12-03 coffee 8000
```

To write CSV, use `csv.writer` and its method `writerow`, which takes one list per row. You will see it in Example 2.

### Making your own module

Every `.py` file is a module. So you can put functions you use often into one file, then import them from other files. Save this function as `rupiah.py` (Rp is the Indonesian rupiah):

```python
def format_rupiah(number):
    """Turn 25000 into 'Rp25,000'."""
    return f"Rp{number:,}"


if __name__ == "__main__":
    print(format_rupiah(25000))
    print(format_rupiah(1500000))
```

Then save `cashier.py` in the same folder:

```python
from rupiah import format_rupiah

prices = [12000, 5000, 3000]
print("Total:", format_rupiah(sum(prices)))
```

```console
$ python3 rupiah.py
Rp25,000
Rp1,500,000
$ python3 cashier.py
Total: Rp20,000
```

When `cashier.py` runs, the line `from rupiah import format_rupiah` looks for the file `rupiah.py` in the program's folder, runs it, then takes the function from it. Python looks in the program's folder first, and only then in the standard library.

The name you write after `import` is the file name without `.py`, and it must follow the rules for variable names from Chapter 6. That is why a module file should have a name like `format_money.py`, not `format-money.py`: Python would read the line `import format-money` as a subtraction and give a `SyntaxError`.

Notice that the two `print` lines at the bottom of `rupiah.py` do not print anything when the file is imported. That is the job of `if __name__ == "__main__":`, which you met in Chapter 10.

The variable `__name__` is `"__main__"` if the file is run directly, and it is the module name (`"rupiah"`) if the file is imported. So the part under the `if` runs only when you run `python3 rupiah.py`. It is a good place to try out the functions in the file.

When you import a module of your own, Python may create a folder `__pycache__` with a translated copy of the module. That folder is created automatically, and you can ignore it.

![Figure 14.2](images/ch14-importing-modules.png)

*Figure 14.2. A program takes functions from its own modules, the standard library, and third-party packages.*

### Command-line arguments with sys.argv

A terminal command such as `cat shopping.txt` takes arguments (Chapter 2). Python programs can do that too. The module `sys` provides the list `sys.argv`: its first item is the program name, and the rest are the words you type after it. All of them are strings.

```python
import sys

print(sys.argv)
if len(sys.argv) < 2:
    print("Usage: python3 greet.py NAME")
else:
    print(f"Hello, {sys.argv[1]}!")
```

```console
$ python3 greet.py Alex
['greet.py', 'Alex']
Hello, Alex!
$ python3 greet.py
['greet.py']
Usage: python3 greet.py NAME
```

### Third-party packages, pip, and virtual environments

Besides the standard library, there are hundreds of thousands of **third-party packages** made by other people. Examples are `pytest` from Chapter 13, and `numpy` and `pandas` for working with data. You download these packages from the internet with **pip**, the Python package installer.

To keep the packages of one project from mixing with those of another, programmers use a **virtual environment**: a folder with its own copy of Python for one project only. The steps, inside the project folder:

1. Create a virtual environment named `.venv` (only once per project).
2. Activate the environment (every time you open a new terminal).
3. Install packages with pip.
4. When you finish working, type `deactivate`.

```console
$ python3 -m venv .venv
$ source .venv/bin/activate
(.venv) $ python -m pip install pytest
(.venv) $ deactivate
```

In Git Bash (Windows), the second step becomes `source .venv/Scripts/activate`, and the first step uses `python` or `py`. After activation, the terminal prompt starts with `(.venv)`, and the command `python` points to the Python of that project.

You do not need to copy or share the folder `.venv`. Chapter 15 explains how to make Git ignore it.

## Worked examples

### Example 1: Recording daily expenses

**Problem.** Write a program that asks for the name of an item and its price, then adds them to the file `expenses.txt`. After that, the program prints the number of records and their total. Old records must not be lost.

**Plan.** Ask for the price until it is a whole number (the pattern from Chapter 13). Add one line `item;price` with the mode `"a"`.

We use a semicolon as the separator, because an item name might contain a comma. Then read the whole file again, split each line with `split(";")`, and add up the prices.

```python
FILE_NAME = "expenses.txt"

item = input("Item: ").strip()
while True:
    try:
        price = int(input("Price (Rp): "))
        break
    except ValueError:
        print("Type a whole number without commas, for example 15000.")

with open(FILE_NAME, "a", encoding="utf-8") as file:
    file.write(f"{item};{price}\n")

total = 0
count = 0
with open(FILE_NAME, encoding="utf-8") as file:
    for line in file:
        name, amount = line.strip().split(";")
        total += int(amount)
        count += 1
print(f"Records: {count}, total: Rp{total}")
```

The output of the first run:

```text
Item: lunch box
Price (Rp): 12,000
Type a whole number without commas, for example 15000.
Price (Rp): 12000
Records: 1, total: Rp12000
```

Run it once more with another item, then look at the content of the file:

```console
$ python3 record.py
Item: gasoline
Price (Rp): 20000
Records: 2, total: Rp32000
$ cat expenses.txt
lunch box;12000
gasoline;20000
```

**Explanation.** Remember from Chapter 6: `int("12,000")` fails, because Python does not accept a thousands separator in a number. The line `name, amount = ...split(";")` is the tuple unpacking from Chapter 11. `name` is not used, but you still have to write it so that the unpacking matches.

**Check.** Delete `expenses.txt` with `rm` (Chapter 3), then run the program again: it must start again from `Records: 1`. Also try the price `0`, which is accepted. If you want to reject it, add a range check like the one in Example 1 of Chapter 13.

### Example 2: Summarizing a shop's sales per item

**Problem.** From `sales.csv`, compute the total revenue of each item. Print the result and save it to `summary.csv`.

**Plan.** Read with `csv.DictReader`. Prepare an empty dictionary `revenue`. For each row, add the quantity times the price to `revenue[item]`, using the `get` pattern from Chapter 12. After that, write the dictionary to a new file with `csv.writer`, starting with a header row.

```python
import csv

revenue = {}
with open("sales.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        item = row["item"]
        amount = int(row["quantity"]) * int(row["price"])
        revenue[item] = revenue.get(item, 0) + amount

with open("summary.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["item", "revenue"])
    for item in sorted(revenue):
        writer.writerow([item, revenue[item]])
        print(f"{item:<10}{revenue[item]:>8}")
```

```console
$ python3 summarize.py
coffee       40000
fritters     18000
tea          18000
$ cat summary.csv
item,revenue
coffee,40000
fritters,18000
tea,18000
```

**Explanation.** `sorted(revenue)` sorts the dictionary keys alphabetically, so the order of the output is always the same.

`{item:<10}` aligns text to the left in a width of 10 characters, and `{...:>8}` aligns numbers to the right in a width of 8 (Chapter 7). `writerow` turns numbers into text by itself, so we do not need `str()`.

**Check.** Compute coffee by hand: 3 × 4,000 + 5 × 4,000 + 2 × 4,000 = 40,000. It matches. Try adding a new sales row to `sales.csv`, then run the program again.

### Example 3: A small quiz from a question file

**Problem.** Quiz questions are stored in `questions.txt`, one question per line, in the format `question|answer`. The program asks each question, accepts answers without caring about upper or lower case and extra spaces, then prints the score. This way, you can change the questions without changing the program.

**Plan.** Split the work into two functions (Chapter 10). `read_questions` reads the file and returns a list of tuples `(question, answer)`, skipping empty lines. `run_quiz` asks each question and counts the score.

The content of `questions.txt` used here (notice that the third line is empty):

```text
What is the capital of West Java?|Bandung
What is 7 x 8?|56

Which terminal command moves you to another folder?|cd
```

The program:

```python
def read_questions(file_name):
    questions = []
    with open(file_name, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            question, answer = line.split("|")
            questions.append((question, answer))
    return questions


def run_quiz(questions):
    score = 0
    for question, answer in questions:
        guess = input(question + " ")
        if guess.strip().lower() == answer.lower():
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. The answer is: {answer}")
    return score


questions = read_questions("questions.txt")
score = run_quiz(questions)
print(f"Your score: {score} out of {len(questions)}")
```

If the user answers `bandung`, `54`, and then ` cd ` with spaces, the output is:

```text
What is the capital of West Java? bandung
Correct!
What is 7 x 8? 54
Wrong. The answer is: 56
Which terminal command moves you to another folder?  cd 
Correct!
Your score: 2 out of 3
```

**Explanation.** Empty lines are skipped with `continue` (Chapter 9). Without that, `"".split("|")` gives a list with one item, and the unpacking fails with a `ValueError`. The answers are compared after `strip()` and `lower()`, so `bandung` and ` cd ` are accepted.

**Check.** Add a new question to `questions.txt` without changing the program. Also try a line without the `|` sign, and look at the error that appears. That is a good idea to build on: catch the `ValueError` and skip the broken line with a message.

## Partially worked examples

Fill in every `___`, then open the answer below the example.

### Example A

This program counts the lines and the words in `story.txt`, like `wc -l` and `wc -w` in Chapter 4.

```python
line_count = 0
word_count = 0
with ___("story.txt", "___", encoding="utf-8") as file:
    for line in ___:
        line_count += 1
        word_count += len(line.___())
print("Lines:", line_count)
print("Words:", word_count)
```

If `story.txt` contains three lines, `It was raining.`, `Alex went for coffee.`, and `Everything closed.`, the output is `Lines: 3` and `Words: 9`.

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `open`; `r`; `file`; `split`. The complete code:

```python
line_count = 0
word_count = 0
with open("story.txt", "r", encoding="utf-8") as file:
    for line in file:
        line_count += 1
        word_count += len(line.split())
print("Lines:", line_count)
print("Words:", word_count)
```

The output:

```text
Lines: 3
Words: 9
```

</details>

### Example B

The module `convert.py` contains the temperature function from Chapter 10, and the program `weather.py` uses it.

```python
# file convert.py
def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


if __name__ == "___":
    print(celsius_to_fahrenheit(100))
```

```python
# file weather.py
___ convert import ___

for temperature in [25, 30, 35]:
    print(temperature, "C =", celsius_to_fahrenheit(temperature), "F")
```

When you run `python3 weather.py`, the number `212.0` from the test part of `convert.py` must not be printed.

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `__main__`; `from`; `celsius_to_fahrenheit`. Both complete files:

```console
$ mkdir ~/weather
$ cd ~/weather
```

```python
def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


if __name__ == "__main__":
    print(celsius_to_fahrenheit(100))
```

```python
from convert import celsius_to_fahrenheit

for temperature in [25, 30, 35]:
    print(temperature, "C =", celsius_to_fahrenheit(temperature), "F")
```

```console
$ python3 convert.py
212.0
$ python3 weather.py
25 C = 77.0 F
30 C = 86.0 F
35 C = 95.0 F
```

</details>

## Common mistakes

**Wrong name or wrong folder.** Linux treats upper and lower case as different, while Windows and macOS usually do not (Chapter 1). So on Linux, `Shopping.txt` is not `shopping.txt`. The following program, `wrong_name.py`, opens the wrong name:

```python
with open("Shopping.txt", encoding="utf-8") as file:
    print(file.read())
```

The result:

```text
Traceback (most recent call last):
  File "/home/alex/ch14/wrong_name.py", line 1, in <module>
    with open("Shopping.txt", encoding="utf-8") as file:
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'Shopping.txt'
```

Check with `ls` and `pwd` (Chapter 2): is the file name exactly the same, and is the current folder the right one?

**Using `"w"` when you want to append.** Every time a file is opened with `"w"`, its content is emptied. If you run this program twice, only one line remains.

```python
with open("log.txt", "w", encoding="utf-8") as file:
    file.write("program was run\n")
```

```console
$ python3 wrong_log.py
$ python3 wrong_log.py
$ cat log.txt
program was run
```

To keep a running record, use the mode `"a"`.

**Forgetting `\n` when writing.** `write()` does not add a line break, so all the text sticks together.

```python
with open("list.txt", "w", encoding="utf-8") as file:
    for item in ["rice", "eggs", "sugar"]:
        file.write(item)
```

```console
$ python3 glued.py
$ cat list.txt
riceeggssugar
```

In your terminal, even the prompt sticks to the end of `sugar`, because the file does not end with a line break. The fix: `file.write(item + "\n")`.

**Forgetting to turn CSV fields into numbers.** All fields from `csv.reader` and `csv.DictReader` are strings. Try this program, `multiply_csv.py`:

```python
import csv

with open("sales.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        print(row["quantity"] * row["price"])
```

The result:

```text
Traceback (most recent call last):
  File "/home/alex/ch14/multiply_csv.py", line 5, in <module>
    print(row["quantity"] * row["price"])
          ~~~~~~~~~~~~~~~~^~~~~~~~~~~~~~
TypeError: can't multiply sequence by non-int of type 'str'
```

This is the same message as for `"5" * "2"` in Chapter 13. The fix: `int(row["quantity"]) * int(row["price"])`. Sneakier still, `row["quantity"] + row["price"]` gives no error at all, but its result is `'34000'`, a logic error.

**Giving your own file the same name as a built-in module.** Python looks for modules in the program's folder first. If you have your own file `random.py`, `import random` takes your file, not the built-in module.

```console
$ mkdir ~/name_test
$ cd ~/name_test
```

```python
print("this is my own random.py")
```

```python
import random

print(random.randint(1, 6))
```

The result:

```text
this is my own random.py
Traceback (most recent call last):
  File "/home/alex/name_test/dice.py", line 3, in <module>
    print(random.randint(1, 6))
          ^^^^^^^^^^^^^^
AttributeError: module 'random' has no attribute 'randint'
```

`AttributeError` means that the name after the dot does not exist in that module.

In Python 3.13 and later, the last line has an extra part in parentheses that starts with `(consider renaming '/home/alex/name_test/random.py'`. Python is suggesting that you rename your file. Do not name a file `random.py`, `math.py`, `csv.py`, or after any other built-in module.

## Recall check

Write your answers without looking, then check them against the chapter above.

- What do the modes `"r"`, `"w"`, and `"a"` mean? Which mode can erase the content of a file?
- Why is it better to open files with `with`?
- In which folder does Python look for a file named `"data.txt"`?
- What is the difference between `csv.reader` and `csv.DictReader`? What data type are the fields that both of them give?
- Name the three forms of `import`, with an example of each.
- What is `if __name__ == "__main__":` for in a module?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Name the mode you would use for each of these three tasks.

(a) Reading a list of names.  
(b) Creating a new report from scratch every day.  
(c) Adding one entry to a diary. What happens if you use `"w"` on a file that already has content?

<details>
<summary>Answer 1</summary>

(a) `"r"`,  
(b) `"w"`,  
(c) `"a"`. The mode `"w"` empties a file that already has content before writing, so the old content is lost without warning.

</details>

**2.** The file `numbers.txt` has three lines: `10`, `20`, and `30`. Predict the output of the following program.

```python
with open("numbers.txt", encoding="utf-8") as file:
    lines = file.readlines()
print(len(lines))
print(lines[0] + lines[1])
print(int(lines[0]) + int(lines[1]))
```

<details>
<summary>Answer 2</summary>

The output:

```text
3
10
20

30
```

`readlines()` returns a list of three strings, and each of them still ends with `\n`. Adding two strings joins them into `"10\n20\n"`, which is why an empty line appears. `int()` ignores the `\n` and spaces, so the third result is 30.

</details>

**3.** The file `names.txt` has one name per line. Write a program that prints each name in capital letters after its line number, then prints the number of names. For the content `ani`, `budi`, `citra`, the output is:

```text
1. ANI
2. BUDI
3. CITRA
There are 3 names.
```

<details>
<summary>Answer 3</summary>

One correct answer:

```python
count = 0
with open("names.txt", encoding="utf-8") as file:
    for line in file:
        count += 1
        print(f"{count}. {line.strip().upper()}")
print(f"There are {count} names.")
```

The output:

```text
1. ANI
2. BUDI
3. CITRA
There are 3 names.
```

Using `enumerate(file, start=1)` is also correct.

</details>

**4.** Write one `import` line that makes the code `print(sqrt(81), floor(pi))` run and print `9.0 3`.

<details>
<summary>Answer 4</summary>

`from math import sqrt, floor, pi`.

```python
>>> from math import sqrt, floor, pi
>>> print(sqrt(81), floor(pi))
9.0 3
```

`floor` rounds down. The form `import math` alone is not enough, because the code does not use the prefix `math.`.

</details>

### Medium

**5.** Predict the content of the file `notes.txt` and the output of the following program.

```python
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("one\n")
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("two\n")
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("three\n")
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("four")
with open("notes.txt", encoding="utf-8") as f:
    print(f.read().split())
```

<details>
<summary>Answer 5</summary>

The file contains `three` and then `four` (without a line break at the end), and the output is:

```text
['three', 'four']
```

Opening the file for the third time, with `"w"`, erases `one` and `two`. `split()` without an argument splits at every space and line break.

</details>

**6.** Write a function `read_numbers(file_name)` that reads a file with one integer per line and returns a list of those integers. Empty lines are skipped. Example: a file with `5`, an empty line, then `-2` gives `[5, -2]`.

<details>
<summary>Answer 6</summary>

The function:

```python
def read_numbers(file_name):
    result = []
    with open(file_name, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line != "":
                result.append(int(line))
    return result
```

`strip()` comes first, so that a line with only spaces also counts as empty. An empty file gives an empty list.

</details>

**7.** Write a function `draw_name(members, seed)` for the draw of a savings club, where one member's name is picked at random. The function calls `random.seed(seed)`, then returns one name from the list `members` with `random.choice`. Explain why `draw_name(members, 2026)` always gives the same name.

<details>
<summary>Answer 7</summary>

The function:

```python
import random


def draw_name(members, seed):
    random.seed(seed)
    return random.choice(members)
```

The same seed makes the sequence of random numbers start from the same point, so `random.choice` makes the same choice too. This is useful for testing, but do not use a fixed seed for a real savings club. An empty list makes `random.choice` raise an `IndexError`.

</details>

**8.** The following program, `sum_scores.py`, should add up the scores in `grades.csv`, but it stops with an error. There are two problems. Find both of them, then fix the program.

```python
import csv

total = 0
with open("grades.csv", encoding="utf-8", newline="") as file:
    for row in csv.reader(file):
        total += row[1]
print("Total:", total)
```

The result:

```text
Traceback (most recent call last):
  File "/home/alex/ch14/sum_scores.py", line 6, in <module>
    total += row[1]
TypeError: unsupported operand type(s) for +=: 'int' and 'str'
```

<details>
<summary>Answer 8</summary>

The first problem: `csv.reader` also reads the header, so `row[1]` in the first round is `"score"`. The second problem: the fields are strings, so an `int` cannot be added to a `str`. The fix:

```python
import csv

total = 0
with open("grades.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        total += int(row["score"])
print("Total:", total)
```

The output:

```text
Total: 245
```

`DictReader` skips the header by itself. Another correct way: keep `csv.reader`, but skip the first row.

</details>

### Challenging

**9.** The file `grades.csv` has the columns `name,math,science`. Write a program that creates `report.csv` with the columns `name,average,result`. Round the average to 1 decimal place. The result is `PASS` if the average is 70 or higher, and `RETAKE` otherwise. For the input below, `report.csv` must look like the second block.

```text
name,math,science
Ani,80,90
Budi,60,75
Citra,70,70
```

```text
name,average,result
Ani,85.0,PASS
Budi,67.5,RETAKE
Citra,70.0,PASS
```

<details>
<summary>Answer 9</summary>

One correct answer. The last lines are only there to check the content of `report.csv`.

```python
import csv

with open("grades.csv", encoding="utf-8", newline="") as infile:
    data = list(csv.DictReader(infile))

with open("report.csv", "w", encoding="utf-8", newline="") as outfile:
    writer = csv.writer(outfile)
    writer.writerow(["name", "average", "result"])
    for student in data:
        average = round((int(student["math"]) + int(student["science"])) / 2, 1)
        if average >= 70:
            result = "PASS"
        else:
            result = "RETAKE"
        writer.writerow([student["name"], average, result])

with open("report.csv", encoding="utf-8") as file:
    print(file.read(), end="")
```

The output:

```text
name,average,result
Ani,85.0,PASS
Budi,67.5,RETAKE
Citra,70.0,PASS
```

`list(csv.DictReader(...))` keeps all the rows in memory, so the input file is already closed when we write. Citra is exactly at the limit of 70 and passes, because the condition is `>=`.

</details>

**10.** Write `find.py`, a small version of `grep -n` (Chapter 4). You use it like this: `python3 find.py WORD FILE`. The program prints every line that contains WORD, after the line number and a colon.

If there are too few arguments, print `Usage: python3 find.py WORD FILE`. If the file does not exist, print `File not found: ...` with the name of the file.

<details>
<summary>Answer 10</summary>

One correct answer:

```console
$ cd ~/ch14
```

```python
import sys

if len(sys.argv) < 3:
    print("Usage: python3 find.py WORD FILE")
else:
    word = sys.argv[1]
    file_name = sys.argv[2]
    try:
        with open(file_name, encoding="utf-8") as file:
            for number, line in enumerate(file, start=1):
                if word in line:
                    print(f"{number}:{line.rstrip()}")
    except FileNotFoundError:
        print("File not found:", file_name)
```

```console
$ python3 find.py coffee sales.csv
2:2026-12-01,coffee,3,4000
5:2026-12-02,coffee,5,4000
8:2026-12-03,coffee,2,4000
$ python3 find.py coffee
Usage: python3 find.py WORD FILE
$ python3 find.py coffee orders.csv
File not found: orders.csv
```

`rstrip()` removes the `\n` at the right end only. Remember that the line numbers count from the header, just like `grep -n`.

</details>

**11.** Create a module `stats.py` with the functions `average(numbers)` and `value_range(numbers)` (the largest value minus the smallest). Both raise a `ValueError` if the list is empty.

Add an `if __name__ == "__main__":` part that tries both functions with `assert`. Then write `report.py`, which imports the module and prints the average and the range of `[70, 85, 90, 65]`.

<details>
<summary>Answer 11</summary>

The file `stats.py`:

```python
def average(numbers):
    if len(numbers) == 0:
        raise ValueError("the list is empty")
    return sum(numbers) / len(numbers)


def value_range(numbers):
    if len(numbers) == 0:
        raise ValueError("the list is empty")
    return max(numbers) - min(numbers)


if __name__ == "__main__":
    assert average([80, 90]) == 85
    assert value_range([3, 10, 7]) == 7
    assert value_range([5]) == 0
    print("All stats tests passed.")
```

The file `report.py`:

```python
import stats

scores = [70, 85, 90, 65]
print("Average:", stats.average(scores))
print("Range:", stats.value_range(scores))
```

```console
$ python3 stats.py
All stats tests passed.
$ python3 report.py
Average: 77.5
Range: 25
```

The message "All stats tests passed." does not appear when `report.py` runs, because `__name__` is `"stats"` when the file is imported.

</details>

**12.** Write a function `frequent_words(file_name, minimum)` that reads a text file and returns a list of the words that appear at least `minimum` times, in alphabetical order.

Ignore upper and lower case, and remove the punctuation marks `.`, `,`, `!`, and `?` from the ends of words.

Example: a file with `Coffee tastes good. Tea is good too!` and `Coffee, tea, or coffee?` with `minimum` 2 gives `['coffee', 'good', 'tea']`.

<details>
<summary>Answer 12</summary>

One correct answer:

```python
def frequent_words(file_name, minimum):
    frequency = {}
    with open(file_name, encoding="utf-8") as file:
        for line in file:
            for word in line.lower().split():
                word = word.strip(".,!?")
                if word != "":
                    frequency[word] = frequency.get(word, 0) + 1
    result = []
    for word in sorted(frequency):
        if frequency[word] >= minimum:
            result.append(word)
    return result
```

`strip(".,!?")` removes all the listed characters from both ends of a word. The frequency pattern is the same as in Chapter 12. You can also use a list comprehension from Chapter 11 to build `result`.

</details>

### Mixed review

**13.** (Chapter 13) Predict the output of the following program.

```python
def check(percent):
    if not 0 <= percent <= 100:
        raise ValueError("out of range")
    return percent / 100


for p in [50, 120, 0]:
    try:
        print(check(p))
    except ValueError as error:
        print("Error:", error)
    finally:
        print("--")
```

<details>
<summary>Answer 13</summary>

The output:

```text
0.5
--
Error: out of range
--
0.0
--
```

The `finally` block runs in every round. The number 0 is still within the range, and `0 / 100` is the float `0.0`.

</details>

**14.** (Chapter 7) Predict the result of each expression:

(a) `f"{1234567:,}"`,  
(b) `f"{2/3:.2f}"`,  
(c) `"Rp" + str(15000)`,  
(d) `"market"[::-1]`.

<details>
<summary>Answer 14</summary>

The answers:

```python
>>> f"{1234567:,}"
'1,234,567'
>>> f"{2/3:.2f}"
'0.67'
>>> "Rp" + str(15000)
'Rp15000'
>>> "market"[::-1]
'tekram'
```

The format `:.2f` rounds to two decimal places, and `[::-1]` reverses a string.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [CS50P Week 4, Libraries](https://cs50.harvard.edu/python/weeks/4/)
- [CS50P Week 6, File I/O](https://cs50.harvard.edu/python/weeks/6/)
- [Official Python tutorial, 7.2 Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Official Python tutorial, 6 Modules](https://docs.python.org/3/tutorial/modules.html)

---

[← Chapter 13](13-errors-exceptions-and-testing.md) · [All chapters](README.md) · [Chapter 15 →](15-git-basics-saving-the-history-of-your-work.md)
