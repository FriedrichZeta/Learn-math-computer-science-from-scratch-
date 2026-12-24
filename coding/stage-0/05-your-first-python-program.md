# Chapter 5. Your first Python program

[← Chapter 4](04-the-terminal-combining-commands.md) · [All chapters](README.md) · [Chapter 6 →](06-variables-data-types-and-input.md)

> [!NOTE]
> After this chapter, you will be able to install Python, try out commands in interactive mode, and write your first program in a `.py` file.
>
> You will also be able to run that program from the terminal, print text and calculated results with `print()`, and read your first error messages calmly.
>
> **Prerequisites:** Chapters 1 to 4, especially moving between folders with `cd`, creating folders with `mkdir`, viewing files with `cat`, and redirecting output with `>`.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Programming languages and interpreters](#programming-languages-and-interpreters)
  - [Why Python](#why-python)
  - [Installing Python](#installing-python)
  - [Installing a code editor](#installing-a-code-editor)
  - [Interactive mode](#interactive-mode)
  - [Calculating in interactive mode](#calculating-in-interactive-mode)
  - [Printing with print()](#printing-with-print)
  - [Several arguments, sep, and end](#several-arguments-sep-and-end)
  - [Programs in files](#programs-in-files)
  - [Order of execution and comments](#order-of-execution-and-comments)
  - [Your first error and how to read a traceback](#your-first-error-and-how-to-read-a-traceback)
  - [The three most common types of errors](#the-three-most-common-types-of-errors)
  - [Good habits from the start](#good-habits-from-the-start)
- [Worked examples](#worked-examples)
  - [Example 1: A business card](#example-1-a-business-card)
  - [Example 2: A grocery receipt](#example-2-a-grocery-receipt)
  - [Example 3: Fixing a broken program](#example-3-fixing-a-broken-program)
  - [Example 4: A schedule saved to a file](#example-4-a-schedule-saved-to-a-file)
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

Until now you have given the terminal one command at a time. From this chapter on, you write a list of commands, save it, and run it whenever you like. That is a program.

Programmers spend most of their time in a simple cycle: write a little code, run it, read the result or the error message, then fix it.

Python is widely used for processing data, automating office work, building websites, and machine learning. Well-known machine learning libraries such as NumPy and PyTorch are used through Python. All of that is built from the small things you will learn from this chapter on, just like in the CS50P course.

## Core concepts

### Programming languages and interpreters

In Chapter 1 you learned that a processor only understands very exact instructions in the form of numbers. Writing instructions like that directly is exhausting. That is why people created **programming languages** (artificial languages with strict rules for writing instructions for a computer). Python is one of them.

The program text that you write is called **source code**, and it is stored in a plain text file with the extension `.py`. The computer cannot run that text directly. It needs another program that reads it and carries it out.

That reading program is called an **interpreter**. The Python interpreter reads your code, checks whether it follows the rules, and then carries out the instructions from the first line to the last.

The results that appear on the screen are called **output**. So when people say "install Python", what they actually install is this interpreter.

![Figure 5.1](images/ch05-python-flow.png)

*Figure 5.1. The Python interpreter reads the source code in a .py file, and the results appear as output in the terminal.*

### Why Python

There are hundreds of programming languages. Python suits beginners because it reads a lot like simple English, it can be tried out line by line, it is free, and it runs on Windows, macOS, and Linux. Its community is also large, so the answer to almost any problem is easy to find.

The downside is that Python programs are usually slower than programs in languages such as C, but for learning this is rarely a problem.

### Installing Python

This module uses Python 3.12 or newer. The steps are different for each operating system.

**Windows.** The steps:

1. Open the website python.org, choose the Downloads menu, and download the installer for the latest version of Python.
2. Run the installer. On the first screen, tick the box **Add python.exe to PATH** before you press Install Now. This box is important: without it, the terminal cannot find Python (remember `$PATH` from Chapter 4).
3. When it is done, close Git Bash if it is open, then open it again so that it reads the new settings.

On Windows, the command is usually `python` or `py`, not `python3`. Whenever this module writes `python3`, replace it with `python` or `py`. If `python` opens the Microsoft Store instead, Python is not installed correctly yet.

**macOS.** Download the macOS installer from python.org and run it like any other app. Then open Terminal. If macOS offers to install the *command line developer tools*, you may accept.

**Linux.** Python 3 is usually installed already. If it is not, on Ubuntu or Debian type `sudo apt install python3`. The `sudo` command asks for your computer's password.

Check the installation with the option `--version`. The version number on your computer may be different, so this module writes the part that differs as `...`.

```console
$ python3 --version
Python 3...
```

What matters is that the number starts with `Python 3.` and that the second number is 12 or higher. If you see `command not found`, go over the installation steps again.

### Installing a code editor

Install Visual Studio Code (VS Code), the code editor from Chapter 1, if you have not done so yet. Then add support for Python:

1. Open VS Code and click the Extensions icon in the left bar (it looks like four small squares).
2. Type `Python` in the search box.
3. Choose the extension named Python from Microsoft, then click Install.

This extension colors your code and marks mistakes in it. You still run your programs from the terminal.

### Interactive mode

You can use Python in two ways. The first is **interactive mode**, often called the **REPL** (*Read, Evaluate, Print, Loop*). Type `python3` with nothing after it, then press Enter. The terminal shows a few lines of information, something like this:

```text
Python 3.13.18 (main, Oct 26 2026, 15:28:15) [GCC 13.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

The `>>>` sign is Python's own prompt, similar to the shell's `$`. Type something, press Enter, and Python answers right away on the next line. Try typing the following lines yourself, without typing the `>>>`.

```python
>>> 2 + 3
5
>>> 10 - 4
6
```

To leave interactive mode, type `exit()` and press Enter. Another way is to press Ctrl+D on macOS and Linux, or Ctrl+Z and then Enter on Windows. After that you are back at the shell's `$` prompt.

A note for Git Bash: if you type `python` and the screen stays still without showing `>>>`, press Ctrl+C. Then try `winpty python`, or open interactive mode from the PowerShell app.

### Calculating in interactive mode

Interactive mode is an excellent calculator. Python knows the four basic operations: `+` (add), `-` (subtract), `*` (multiply), and `/` (divide). Notice that the multiplication sign is an asterisk, not the letter x.

```python
>>> 7 * 6
42
>>> 7 / 2
3.5
>>> 10 / 2
5.0
>>> 2 + 3 * 4
14
>>> (2 + 3) * 4
20
```

There are three things to notice:

- Decimal numbers are written with a **point**: `3.5` means three and a half. A comma never works as a decimal sign in Python. Chapter 6 says more about writing numbers in code.
- The result of `/` is always written with a decimal point, even when the division comes out even. That is why `10 / 2` gives `5.0`, not `5`.
- The order of operations is the same as in math: multiplication and division are done before addition and subtraction. Parentheses are done first.

Spaces around an operation sign are not required: `2+3` and `2 + 3` are the same. But one space on the left and one on the right make the code easier to read.

### Printing with print()

The most important command in this chapter is `print()`. It shows whatever you put inside its parentheses. Here `print` means "show on the screen", and the parentheses mean that we are **calling** a **function** (a named command that does a particular job).

What goes inside the parentheses is called an **argument**, much like the arguments of terminal commands in Chapter 2.

```python
>>> print("Hello, world!")
Hello, world!
>>> print(2 + 3)
5
>>> print("2 + 3")
2 + 3
```

Look at the last two commands. Without quotes, `2 + 3` is a calculation, so Python prints the result. With quotes, `"2 + 3"` is plain text, so Python prints it as it is.

Text between quotes is called a **string**. You may use double quotes `"..."` or single quotes `'...'`, as long as the opening and closing quotes are the same. Double quotes are handy when the text contains an apostrophe, as in the word "It's".

```python
>>> print('Good morning')
Good morning
>>> print("It's a holiday")
It's a holiday
```

In interactive mode, you can also type a value without `print()`. Python then shows the value, but a string is shown with its quotes. This is how Python tells you that the value is a string. Inside a program file, only `print()` shows anything.

```python
>>> "Hello"
'Hello'
>>> print("Hello")
Hello
```

### Several arguments, sep, and end

`print()` can take several arguments at once, separated by commas. Python prints them all on one line with one space in between. This is a practical way to combine text and numbers.

```python
>>> print("Price of noodles:", 15000)
Price of noodles: 15000
>>> print("Total for", 3, "bowls:", 3 * 15000)
Total for 3 bowls: 45000
```

You can replace the separating space with an argument named `sep` (from *separator*). Write `sep=` followed by the string to use as the separator. In the second example below, the text is a price in rupiah (Rp is the Indonesian rupiah).

```python
>>> print("21", "12", "2026", sep="-")
21-12-2026
>>> print("Rp", 15000, sep="")
Rp15000
```

Normally, every `print()` ends by moving to a new line. The argument `end` replaces what is printed at the end.

With `end=" "`, the output of the next `print()` continues on the same line. Calling `print()` without arguments prints an empty line. The effect of `end` is easiest to see in a program file, which you will learn about in a moment:

```python
print("One", end=" ")
print("Two", end=" ")
print("Three")
print()
print("A", "B", sep="+", end="!\n")
```

The output:

```text
One Two Three

A+B!
```

The `\n` in the last line of code means "new line". Chapter 7 explains it. For now, it is enough to know that `sep` and `end` exist and can be used.

### Programs in files

The second way is to write a program in a file. Interactive mode is great for trying things out, but everything you typed is gone when you leave. A program file is saved and can be run again and again.

Let's set up a working folder. You already know these commands from Chapter 2 and Chapter 3.

```console
$ cd ~
$ mkdir learn-python
$ cd learn-python
$ pwd
/home/alex/learn-python
```

Now open this folder in VS Code. Create a new file named `hello.py`, then type the two lines below. Save it with Ctrl+S (on a Mac, Cmd+S).

```python
print("Hello, world!")
print("I am learning Python.")
```

Go back to the terminal, make sure you are in the same folder, then run the program with `python3` followed by the file name.

```console
$ ls
hello.py
$ python3 hello.py
Hello, world!
I am learning Python.
```

That is your first Python program. The command `python3 hello.py` means "Python interpreter, carry out the contents of the file `hello.py`". There is no `>>>` in the file, because that sign belongs only to interactive mode.

The program runs from the terminal, so its output can be redirected like the output of any other command in Chapter 4.

```console
$ python3 hello.py > result.txt
$ cat result.txt
Hello, world!
I am learning Python.
```

### Order of execution and comments

The interpreter carries out a program **line by line from top to bottom**. The second line is only carried out after the first line is finished. This order is called the **order of execution** (to execute means to carry out).

In a program, you can write notes for humans called **comments**, which start with a hash sign `#`. Python ignores all text from the `#` to the end of the line, whether the comment is on its own line or after some code.

```python
# This program prints a morning schedule.
print("05:00 wake up")
print("05:30 exercise")   # 20 minutes is enough
# print("06:00 go back to sleep")
print("06:30 breakfast")
```

The output:

```text
05:00 wake up
05:30 exercise
06:30 breakfast
```

The fourth line is not printed because all of it is a comment. Programmers often use this to switch a line off for a while without deleting it. Write comments to explain *why*, not to repeat what the code already makes clear.

### Your first error and how to read a traceback

Sooner or later you will make a typo, just like experienced programmers do. When the interpreter cannot continue, it stops and prints an **error message**. The message contains clues about what is wrong and where.

Suppose the file `mistake.py` contains the three lines below. The second line has a typo: `prnt` instead of `print`.

```python
print("Good morning!")
prnt("How are you?")
print("See you later.")
```

When you run it with `python3 mistake.py`, the terminal shows:

```text
Good morning!
Traceback (most recent call last):
  File "/home/alex/learn-python/mistake.py", line 2, in <module>
    prnt("How are you?")
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

Line 1 is correct, so it was carried out and printed. The rest is called a **traceback**, a report about the place where the program stopped. Read a traceback **from bottom to top**:

1. The bottom line contains the **type of error** and its message. `NameError` means that the name `'prnt'` is not known. Python even makes a guess: "Did you mean: 'print'?"
2. Above it is a copy of the line with the problem, with `^^^^` under the part that is wrong.
3. Above that are the file name and the line number: `line 2`. The words `in <module>` mean that the error happened in the main part of the file.
4. The line `Traceback (most recent call last):` is only the title of the report.

Line 3 was never carried out, because the program stopped at line 2. Change `prnt` to `print`, save, and run it again.

![Figure 5.2](images/ch05-error-anatomy.png)

*Figure 5.2. The parts of an error message, read from bottom to top: the type of error and its message, the code that is wrong, then the file name and line number.*

The look of a traceback can differ a little between versions of Python, for example where the `^` signs are placed.

The most important parts are always the same: the type of error, the message, and the line number. In this module, unimportant parts of a traceback are sometimes replaced with a line of `...`.

### The three most common types of errors

A **SyntaxError** appears when your code breaks the rules of the Python language. The most common example is a parenthesis that is not closed. Suppose `parenthesis.py` contains:

```python
print("One")
print("Two"
print("Three")
```

The result of `python3 parenthesis.py`:

```text
  File "/home/alex/learn-python/parenthesis.py", line 2
    print("Two"
         ^
SyntaxError: '(' was never closed
```

The message says that the opening parenthesis `(` was never closed. Notice that even "One" was not printed. Python checks the syntax of the whole file **before** it carries out the first line, so no line was run at all.

A quote that is not closed is also a `SyntaxError`, as in the following file `quote.py`.

```python
print("Hello)
```

The result of `python3 quote.py`:

```text
  File "/home/alex/learn-python/quote.py", line 1
    print("Hello)
          ^
SyntaxError: unterminated string literal (detected at line 1)
```

*Unterminated string literal* means a string that does not end. The `^` sign points to the opening quote that has no partner.

You have already seen a **NameError**: a name that Python does not know, usually because of a typo. Remember that Python distinguishes uppercase and lowercase letters, like file names on Linux (Chapter 1). So `Print` also causes a `NameError`.

An **IndentationError** appears when a line starts with spaces that do not belong there. **Indentation** is the space at the start of a line. In Python, indentation has a special meaning that you will learn in Chapter 8. For now, every line must start at the far left.

```python
print("One")
    print("Two")
```

The result of `python3 space.py`:

```text
  File "/home/alex/learn-python/space.py", line 2
    print("Two")
IndentationError: unexpected indent
```

*Unexpected indent* means indentation that Python did not expect. Delete the spaces in front of line 2.

### Good habits from the start

These small habits will save you a lot of time:

- **Save before you run.** The interpreter reads the file that is saved on the drive, not the one shown in the editor. VS Code marks an unsaved file with a round dot on its name tab.
- **Run as often as you can.** Write two or three lines, run them, look at the result. Do not write fifty lines at once.
- **Change a little at a time.** If the program breaks after one small change, you know the cause right away.
- **Read error messages to the end.** Start with the bottom line, then look at the line number.

## Worked examples

### Example 1: A business card

**Problem.** Print a simple business card with a name, a job, and a phone number. There is a border line above and below it.

**Plan.** Each line of the card is one `print()`. A border line can simply be written as a string of `=` signs. For each label and its content, use two arguments so that the space is added automatically.

```python
# A simple business card
print("========================")
print("Name :", "Alex Putri")
print("Job  :", "Beginner programmer")
print("Phone:", "0812-0000-1111")
print("========================")
```

The output:

```text
========================
Name : Alex Putri
Job  : Beginner programmer
Phone: 0812-0000-1111
========================
```

**Explanation.** The spaces inside the string `"Job  :"` are printed too, so the colons line up. The phone number is written as a string, because the `-` signs in it are not subtractions.

**Check.** Change the name to your own, run it again, and make sure the top and bottom lines have the same length.

### Example 2: A grocery receipt

**Problem.** Mom buys 3 packs of instant noodles at Rp3,500 each, 2 eggs at Rp2,000 each, and 1 bag of sugar at Rp16,000. Print the cost of each item and the total.

**Plan.** You can put a calculation directly inside `print()`. Python calculates it first, then prints the result. Remember that in code, Rp3,500 is written `3500`, without a comma.

```python
print("Noodles:", 3 * 3500)
print("Eggs   :", 2 * 2000)
print("Sugar  :", 1 * 16000)
print("Total  :", 3 * 3500 + 2 * 2000 + 1 * 16000)
```

The output:

```text
Noodles: 10500
Eggs   : 4000
Sugar  : 16000
Total  : 30500
```

**Explanation.** In the total line, the multiplications are done first: 10,500 + 4,000 + 16,000 = 30,500. The weakness is that every price is written twice, so a price change has to be made in two places. Chapter 6 introduces variables to solve this.

**Check.** Calculate the total by hand or in interactive mode, then compare.

### Example 3: Fixing a broken program

**Problem.** A friend wrote the following `receipt.py`, but the program will not run.

```python
# A simple receipt
print("Mrs. Sri's Food Stall")
print("Fried rice:", 15000)
prin("Iced tea:", 4000)
print("Total:", 15000 + 4000
```

The result of `python3 receipt.py`:

```text
  File "/home/alex/learn-python/receipt.py", line 5
    print("Total:", 15000 + 4000
         ^
SyntaxError: '(' was never closed
```

**How to think about it.** Read from the bottom: a `SyntaxError`, an opening parenthesis that is not closed, on line 5. There is no output at all, because the syntax error was found before the program ran. Add `)` at the end of line 5, save, and run it again.

```python
# A simple receipt
print("Mrs. Sri's Food Stall")
print("Fried rice:", 15000)
prin("Iced tea:", 4000)
print("Total:", 15000 + 4000)
```

The result of `python3 receipt.py` is now:

```text
Mrs. Sri's Food Stall
Fried rice: 15000
Traceback (most recent call last):
  File "/home/alex/learn-python/receipt.py", line 4, in <module>
    prin("Iced tea:", 4000)
    ^^^^
NameError: name 'prin' is not defined. Did you mean: 'print'?
```

The first two lines were printed. The next error is a `NameError` on line 4: `prin` is missing a letter.

```python
# A simple receipt
print("Mrs. Sri's Food Stall")
print("Fried rice:", 15000)
print("Iced tea:", 4000)
print("Total:", 15000 + 4000)
```

The output:

```text
Mrs. Sri's Food Stall
Fried rice: 15000
Iced tea: 4000
Total: 19000
```

**Explanation.** Python reports only one mistake at a time. Fix one, run the program, then look at the next message.

**Check.** Once there are no more errors, check the total. 15,000 + 4,000 is indeed 19,000.

### Example 4: A schedule saved to a file

**Problem.** Write a program that prints the cleaning schedule of a boarding house for one week, one day per line. Save the output to the file `chores.txt`, then make sure it has seven lines and find Rina's turns.

**Plan.** Write seven `print()` calls with `sep` so that the format is the same everywhere. Run the program from the terminal with the `>` redirection, then check it with `wc -l` and `grep` from Chapter 4.

```python
# Boarding house cleaning schedule
print("Monday", "Andi", sep=": ")
print("Tuesday", "Rina", sep=": ")
print("Wednesday", "Dewi", sep=": ")
print("Thursday", "Bayu", sep=": ")
print("Friday", "Rina", sep=": ")
print("Saturday", "Andi", sep=": ")
print("Sunday", "Dewi", sep=": ")
```

Save it as `chores.py` in the `learn-python` folder, then run it:

```console
$ python3 chores.py > chores.txt
$ wc -l chores.txt
7 chores.txt
$ grep Rina chores.txt
Tuesday: Rina
Friday: Rina
```

**Explanation.** With `sep=": "`, every line uses a colon and a space as the separator. The output of a Python program can be redirected and processed like the output of any other terminal command.

**Check.** Run `cat chores.txt` and make sure all seven days are there, in order from Monday to Sunday.

## Partially worked examples

Fill in each `___`, run the program, then open the answer below the example.

### Example A

The program below should print a date (day, month, year) and a time in the form `22/12/2026 at 07:30`. Fill in the missing `sep` arguments.

```python
print("22", "12", "2026", sep=___, end=" ")
print("at", "07", sep=___, end="")
print(":", "30", sep=___)
```

The expected output:

```text
22/12/2026 at 07:30
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `"/"`, `" "`, `""`. The first line prints `22/12/2026` and a space, the second line `at 07`, the third line `:30`.

```python
print("22", "12", "2026", sep="/", end=" ")
print("at", "07", sep=" ", end="")
print(":", "30", sep="")
```

The output:

```text
22/12/2026 at 07:30
```

</details>

### Example B

The program below calculates the electricity bill of a boarding house. This month's usage is 120 kWh at a rate of Rp1,500 per kWh, plus a fixed monthly fee of Rp20,000. Complete the calculations.

```python
# Monthly electricity bill
print("Usage    :", 120, "kWh")
print("Energy   :", ___ * ___)
print("Fixed fee:", 20000)
print("Bill     :", ___)
```

The expected output:

```text
Usage    : 120 kWh
Energy   : 180000
Fixed fee: 20000
Bill     : 200000
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `120`, `1500`, `120 * 1500 + 20000`.

```python
# Monthly electricity bill
print("Usage    :", 120, "kWh")
print("Energy   :", 120 * 1500)
print("Fixed fee:", 20000)
print("Bill     :", 120 * 1500 + 20000)
```

The output:

```text
Usage    : 120 kWh
Energy   : 180000
Fixed fee: 20000
Bill     : 200000
```

</details>

## Common mistakes

**Writing `print` without parentheses.**

The program `print "Hello"` is in the style of Python 2, an old version that is no longer used. Python 3 rejects it with `SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?` The correct form: `print("Hello")`.

**Typing Python code at the shell prompt.**

If you type `print("Hello")` directly at the `$` prompt, it is bash that reads it, not Python. Bash gets confused and answers as shown below. Enter interactive mode with `python3` first, or write the code in a file.

```text
$ print("Hello")
bash: syntax error near unexpected token `"Hello"'
```

**Typing terminal commands in interactive mode.**

The opposite also happens often. At the `>>>` prompt, the command `python3 hello.py` is not Python code, so you get an error. Leave with `exit()` first, then run the file from the `$` prompt.

```python
>>> python3 hello.py
Traceback (most recent call last):
  ...
SyntaxError: invalid syntax
```

**Running a file from the wrong folder.**

The interpreter looks for `hello.py` in the current folder. If you are in another folder, you see the message `can't open file` with `No such file or directory`. Move there first with `cd`, or check the file name with `ls`.

```console
$ cd ~
$ python3 hello.py
python3: can't open file '/home/alex/hello.py': [Errno 2] No such file or directory
$ cd learn-python
$ python3 hello.py
Hello, world!
I am learning Python.
```

**Forgetting to save.**

You fix the code, but the result is still the old one and there is no error message. The cause: the file has not been saved. Press Ctrl+S first, then run it again.

## Recall check

Write your answers without looking, and only then check them against the sections above.

- What is the job of the Python interpreter?
- What is the difference between interactive mode and a program in a `.py` file? Name one advantage of each.
- What terminal command runs the file `practice.py`? How is it different on Windows?
- What do the arguments `sep` and `end` of `print()` do?
- In which direction should you read a traceback, and what information does it contain?
- Why does a program with a `SyntaxError` print nothing at all, even if the error is on the last line?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Predict the output of the program below before you run it. Write your prediction on paper, then run the program.

```python
print("5 + 5")
print(5 + 5)
print("5", "+", "5", "=", 5 + 5)
```

<details>
<summary>Answer 1</summary>

The output:

```text
5 + 5
10
5 + 5 = 10
```

The first line is a string, printed as it is. The second line is a calculation. The third line mixes four strings and one calculation, separated by spaces.

</details>

**2.** Write a program that prints the three lines below exactly as they are, including the periods, colons, and spaces.

```text
Simple Food Stall
Melati St. No. 7
Open from 07:00 to 21:00
```

<details>
<summary>Answer 2</summary>

One possible answer:

```python
print("Simple Food Stall")
print("Melati St. No. 7")
print("Open from 07:00 to 21:00")
```

The output:

```text
Simple Food Stall
Melati St. No. 7
Open from 07:00 to 21:00
```

Periods and colons inside a string have no special meaning to Python.

</details>

**3.** In interactive mode, calculate the cost of a rented room for 6 months if the rent is Rp750,000 per month. Then calculate the average food money per day if the food money for a month of 30 days is Rp900,000. Write down the expressions you typed and their results.

<details>
<summary>Answer 3</summary>

The expressions and their results:

```python
>>> 6 * 750000
4500000
>>> 900000 / 30
30000.0
```

The rent is Rp4,500,000 and the food money is Rp30,000 per day. The result is `30000.0` because `/` always gives a number with a decimal point.

</details>

**4.** Explain in your own words, in two or three sentences, why `print("10 / 4")` and `print(10 / 4)` give different output.

<details>
<summary>Answer 4</summary>

`print("10 / 4")` prints the text `10 / 4` as it is, because its content is a string. `print(10 / 4)` calculates first, then prints `2.5`. The quotes decide whether something is treated as text or as a calculation.

</details>

### Medium

**5.** Predict the output of the program below. Look closely at `sep` and `end`.

```python
print("a", "b", "c", sep="")
print("a", "b", sep=", ", end=" and ")
print("c")
print()
print("x", "y", sep="\n")
```

<details>
<summary>Answer 5</summary>

The output (the third line is empty):

```text
abc
a, b and c

x
y
```

`sep=""` removes the spaces. The second line ends with `" and "` instead of a new line, so `c` follows on the same line. An empty `print()` prints an empty line, and `sep="\n"` puts each argument on its own line.

</details>

**6.** The program below causes an error. Read the message, then write down what is wrong and how to fix it.

```python
print("Shopping list:")
print("- rice")
print("- cooking oil)
print("- salt")
```

The result of `python3 exercise6.py`:

```text
  File "/home/alex/learn-python/exercise6.py", line 3
    print("- cooking oil)
          ^
SyntaxError: unterminated string literal (detected at line 3)
```

<details>
<summary>Answer 6</summary>

The closing quote on line 3 is missing, as the message *unterminated string literal* says. The fix:

```python
print("Shopping list:")
print("- rice")
print("- cooking oil")
print("- salt")
```

The output:

```text
Shopping list:
- rice
- cooking oil
- salt
```

</details>

**7.** Write a program that prints the start and finish times of a workday as shown below. The condition is that the hours and minutes must be written as separate arguments (for example `"08"` and `"00"`) and joined with `sep`.

```text
Start  08:00
Finish 17:30
```

<details>
<summary>Answer 7</summary>

One possible answer:

```python
print("Start  ", "08", ":", "00", sep="")
print("Finish ", "17", ":", "30", sep="")
```

The output:

```text
Start  08:00
Finish 17:30
```

Because of `sep=""`, the spaces after `Start` (two) and `Finish` (one) must be written inside the strings, so that the times line up. Another way, `print("Start ", "08:00")`, gives the same result on the screen, but it does not meet the condition of the exercise.

</details>

**8.** The program below runs without errors. Without running it, decide which lines are printed and what total appears.

```python
# Buying vegetables
print("Spinach", 5000)
# print("Carrots", 7000)
print("Tomatoes", 8000)   # print("Chilies", 12000)
print("Total", 5000 + 8000)   # without the carrots
```

<details>
<summary>Answer 8</summary>

Three lines are printed:

```text
Spinach 5000
Tomatoes 8000
Total 13000
```

The carrot line is entirely a comment, and `print("Chilies", 12000)` comes after a `#`, so it is ignored too.

</details>

### Challenging

**9.** A motorcycle taxi in a certain city charges a base fare of Rp4,000 plus Rp2,500 per kilometer.

Write a program that prints the fare for trips of 3 km, 8 km, and 12 km, one per line, in the form `3 km: Rp11500`. Use `sep` so that there is no space between `Rp` and the number.

<details>
<summary>Answer 9</summary>

One possible answer:

```python
# Motorcycle taxi fare: Rp4,000 + Rp2,500 per km
print("3 km: Rp", 4000 + 2500 * 3, sep="")
print("8 km: Rp", 4000 + 2500 * 8, sep="")
print("12 km: Rp", 4000 + 2500 * 12, sep="")
```

The output:

```text
3 km: Rp11500
8 km: Rp24000
12 km: Rp34000
```

Multiplication is done first: 2,500 × 8 = 20,000, plus 4,000 makes 24,000.

</details>

**10.** The program below has three mistakes. It should print the area and perimeter of a garden that measures 12 meters by 8 meters.

Find all three by reading the error messages one at a time. Write down the error messages in the order you will meet them, and how to fix each one.

```python
print("Garden 12 m x 8 m")
 print("Area:", 12 * 8, "square meters")
Print("Perimeter:", 2 * (12 + 8), "meters")
print("Done"
```

<details>
<summary>Answer 10</summary>

The error messages appear in the following order, one after each fix:

- `IndentationError: unexpected indent` on line 2. Delete the space in front of `print`.
- `SyntaxError: '(' was never closed` on line 4. Add `)` at the end. Up to this point there is no output yet.
- `NameError: name 'Print' is not defined. Did you mean: 'print'?` on line 3, after lines 1 and 2 have been printed. Change `Print` to `print`.

The correct program:

```python
print("Garden 12 m x 8 m")
print("Area:", 12 * 8, "square meters")
print("Perimeter:", 2 * (12 + 8), "meters")
print("Done")
```

The output:

```text
Garden 12 m x 8 m
Area: 96 square meters
Perimeter: 40 meters
Done
```

Syntax errors are always reported before a `NameError`, because a `NameError` is only discovered while the program is running.

</details>

**11.** With only **one** call to `print()`, print the list below. Hint: each line is a separate argument, and the separator between arguments can be `"\n"` (a new line).

```text
Tasks for today:
1. Do the laundry
2. Pay the electricity bill
3. Study Python
```

<details>
<summary>Answer 11</summary>

One possible answer:

```python
print("Tasks for today:", "1. Do the laundry", "2. Pay the electricity bill", "3. Study Python", sep="\n")
```

The output:

```text
Tasks for today:
1. Do the laundry
2. Pay the electricity bill
3. Study Python
```

The separator `"\n"` puts each argument on a new line.

</details>

**12.** Write a program `grades.py` that prints the exam scores and names of five students, one per line in the form `score name` (for example `78 Andi`).

Use these scores: Andi 78, Bayu 92, Citra 85, Dewi 92, Eka 70. Then, in the terminal, save the output to `grades.txt` and show the three students with the highest scores using `sort` and `head` (Chapter 4).

<details>
<summary>Answer 12</summary>

The contents of `grades.py`:

```python
print(78, "Andi")
print(92, "Bayu")
print(85, "Citra")
print(92, "Dewi")
print(70, "Eka")
```

The commands in the terminal:

```console
$ python3 grades.py > grades.txt
$ sort -nr grades.txt | head -n 3
92 Dewi
92 Bayu
85 Citra
```

`sort -n` sorts by the number at the start of each line, `-r` reverses the order so that the largest is at the top, and `head -n 3` takes the first three lines. The score comes first so that `sort -n` can read it directly.

Bayu and Dewi both have a score of 92. When the numbers are equal, `sort` compares the rest of the line alphabetically, and `-r` reverses that order as well. That is why Dewi appears before Bayu. Both are still in the top three.

</details>

### Mixed review

**13.** (Chapter 3) You are in your home folder. Write commands that create the folder `projects/practice/ch5` all at once in one command, then create an empty file `notes.txt` inside the folder `ch5`, then show the contents of the folder `ch5`.

<details>
<summary>Answer 13</summary>

The commands:

```console
$ mkdir -p projects/practice/ch5
$ touch projects/practice/ch5/notes.txt
$ ls projects/practice/ch5
notes.txt
```

The option `-p` also creates any parent folders that do not exist yet.

</details>

**14.** (Chapter 4) The file `shopping.txt` contains one item per line: `sugar`, `coffee`, `sugar`, `tea`, `coffee`, `sugar`. Write one command line with a pipe that counts how many times each item appears.

<details>
<summary>Answer 14</summary>

The command:

```console
$ sort shopping.txt | uniq -c
      2 coffee
      3 sugar
      1 tea
```

`uniq -c` only counts identical lines that are next to each other, so the data is sorted with `sort` first.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [CS50P Week 0, Functions, Variables](https://cs50.harvard.edu/python/weeks/0/)

---

[← Chapter 4](04-the-terminal-combining-commands.md) · [All chapters](README.md) · [Chapter 6 →](06-variables-data-types-and-input.md)
