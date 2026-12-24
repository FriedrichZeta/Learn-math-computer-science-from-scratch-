# Chapter 10. Functions

[← Chapter 9](09-loops.md) · [All chapters](README.md) · [Chapter 11 →](11-lists-and-tuples.md)

> [!NOTE]
> After this chapter, you will be able to write your own functions: give a name to a group of steps, pass input to it through parameters, and take its result with `return`.
>
> You will understand the important difference between `return` and `print`, and use keyword arguments and default values. You will also learn about variable scope and build programs out of several small functions with the `main()` pattern.
>
> **Prerequisites:** Chapters 5 to 9, especially conditionals and loops.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Functions you already know](#functions-you-already-know)
  - [Making your own function with def](#making-your-own-function-with-def)
  - [Parameters and arguments](#parameters-and-arguments)
  - [return: giving back a result](#return-giving-back-a-result)
  - [return is not the same as print](#return-is-not-the-same-as-print)
  - [Several parameters, keyword arguments, and default values](#several-parameters-keyword-arguments-and-default-values)
  - [Scope: local and global variables](#scope-local-and-global-variables)
  - [Docstrings](#docstrings)
  - [Functions that call other functions](#functions-that-call-other-functions)
  - [The main pattern and `if __name__ == "__main__":`](#the-main-pattern-and-if-__name__--__main__)
- [Worked examples](#worked-examples)
  - [Example 1: Shopping total with a discount](#example-1-shopping-total-with-a-discount)
  - [Example 2: Converting temperatures both ways](#example-2-converting-temperatures-both-ways)
  - [Example 3: The number of days in a year](#example-3-the-number-of-days-in-a-year)
  - [Example 4: A cashier program built from several functions](#example-4-a-cashier-program-built-from-several-functions)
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

In Chapter 8, the parking fee program had the same `print` line twice. In Chapter 9, the "ask for input until it is valid" pattern was written out in full every time it was needed.

As programs grow, repetition like this becomes a source of trouble. When something has to change, you must change it in many places, and sooner or later you will miss one.

**Functions** solve that problem. A function is a group of steps with a name, which you can call at any time by that name.

A function also gives a name to an idea, for example `is_leap_year(year)`, so the program reads like a sentence. Small functions are also easy to test one at a time.

The machine learning libraries you will use later are basically collections of functions written by other people. Once you understand how functions work, you can use, read, and write libraries like that.

## Core concepts

### Functions you already know

You have actually been using many functions already: `print`, `input`, `len`, `int`, `float`, `round`, and `range`. Python has a few more that are useful:

```python
>>> abs(-7)
7
>>> max(3, 9, 4)
9
>>> min(3, 9, 4)
3
>>> round(3.14159, 2)
3.14
>>> len("coffee")
6
```

`abs` (short for *absolute*) gives the absolute value, and `max` and `min` pick the largest and the smallest value. All functions are used in the same way: the function name, then parentheses containing the **arguments**, which are the values given to the function.

Writing `abs(-7)` is known as **calling** the function. The function then gives back a **return value**, for example 7, which you can print, store in a variable, or use in a calculation.

Functions in Python are similar to functions in mathematics (Chapter 10 of the math module). The formula f(x) = 2x + 3 is a rule that takes an input x and produces an output. For x = 4, the result is 11. Figure 10.1 shows this idea as a machine.

![Figure 10.1](images/ch10-function-machine.png)

*Figure 10.1. A function as a machine: arguments go in through the parameters, the steps inside are carried out, and return sends the result out.*

### Making your own function with def

Create a file `greet.py` and type:

```python
def greet():
    print("Hello!")
    print("Welcome to Mrs. Tini's food stall.")

greet()
print("---")
greet()
```

Output:

```text
Hello!
Welcome to Mrs. Tini's food stall.
---
Hello!
Welcome to Mrs. Tini's food stall.
```

The part from `def greet():` to the end of the block below it is called the **function definition**. The keyword `def` (short for *define*) is followed by the function name, parentheses, and a colon.

The body of the function is indented by 4 spaces, just like the block of an `if` or a `for`.

Function names follow the same rules as variable names from Chapter 6: lowercase letters, with words separated by underscores. Choose a name that explains what the function does or produces.

> [!IMPORTANT]
> Important: **defining a function does not run it**. When Python reads `def`, it only notes "there is a function called `greet` with this body". The body runs only when the function is called with `greet()`. In the program above, the function is called twice, so the message appears twice.

### Parameters and arguments

The `greet` function always prints the same thing. To let it greet different people, we give the function a **parameter**, which is a variable inside the parentheses of the definition that gets its value when the function is called:

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Rina")
greet("Mr. Darto")
```

Output:

```text
Hello, Rina!
Hello, Mr. Darto!
```

In the first call, the parameter `name` receives the argument `"Rina"`. In the second call, `name` receives `"Mr. Darto"`. These two terms are often mixed up, so remember: a **parameter** is the name inside the `def`, while an **argument** is the value you give when you call the function.

### return: giving back a result

The `greet` function only prints. More useful functions usually **calculate something and hand the result** to the caller. For that we use the `return` statement:

```python
def square_area(side):
    return side * side

result = square_area(5)
print(result)
print(square_area(3) + square_area(4))
```

Output:

```text
25
25
```

`return side * side` means "calculate `side * side`, then hand the result to the place where this function was called".

Once `square_area(5)` finishes, it is as if the text `square_area(5)` were replaced by 25. That is why you can store the result in a variable or add it to something, as in the last line (9 + 16 = 25).

`return` also **ends the function immediately**. Lines inside the function that come after that `return` no longer run. This is useful for leaving early:

```python
def age_category(age):
    if age < 13:
        return "child"
    if age < 18:
        return "teenager"
    return "adult"

print(age_category(8))
print(age_category(15))
print(age_category(40))
```

Output:

```text
child
teenager
adult
```

For age 8, `return "child"` ends the function right away, so the next check does not run. That is why the second `if` does not need to be an `elif`.

A function can also return `True` or `False`. Functions like that are pleasant to read when their name starts with "is":

```python
>>> def is_even(n):
...     return n % 2 == 0
...
>>> is_even(10)
True
>>> is_even(7)
False
```

### return is not the same as print

This is the most important part of this chapter, and the most common source of confusion. `print` **displays** a value on the screen for a human to read. `return` **hands** a value to the program so that it can be used again. Look at these two functions, which seem alike:

```python
def double_print(x):
    print(x * 2)

def double_return(x):
    return x * 2

a = double_print(4)
b = double_return(4)
print("a =", a)
print("b =", b)
```

Output:

```text
8
a = None
b = 8
```

The number 8 on the first line is printed by the `print` inside `double_print`. But that function has no `return`, so it does not hand anything back.

A function without `return` always returns **`None`**, a special value in Python that means "no value". As a result, `a` contains `None`. If you try to calculate with it, for example `a + 1`, Python stops with an error:

```text
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

This message means that the `+` operator cannot be used between a `NoneType` (the type of `None`) and an `int`. If you see `None` or `NoneType` where you do not expect it, there is almost certainly a function that is missing its `return`.

A practical rule: a function that **calculates** should use `return` and print nothing. Let another part of the program decide when and how to display the result.

### Several parameters, keyword arguments, and default values

A function may have several parameters, separated by commas. The arguments are filled in by position:

```python
def total_price(price, quantity, discount_percent=0):
    subtotal = price * quantity
    return subtotal - subtotal * discount_percent // 100

print(total_price(5000, 3))
print(total_price(5000, 3, 10))
print(total_price(quantity=4, price=2500))
```

Output:

```text
15000
13500
10000
```

Three new things appear here:

- **Positional arguments**: `total_price(5000, 3)` gives 5000 to `price` and 3 to `quantity`, in that order.
- **Default value**: `discount_percent=0` means that you may leave this parameter out. If you do, its value is 0. In the second call, the default value is replaced by 10.
- **Keyword arguments**: `total_price(quantity=4, price=2500)` mentions the parameter names, so the order is free. This makes a call clearer when there are many parameters.

You have actually been using keyword arguments since Chapter 5: `sep` and `end` in `print` are parameters with default values.

One rule: parameters that have a default value must come **after** the parameters that do not. Writing `def f(a=1, b):` causes `SyntaxError: parameter without a default follows parameter with a default`.

### Scope: local and global variables

A variable created inside a function, including its parameters, is called a **local variable**. A local variable exists only while the function is running and cannot be seen from outside:

```python
def calculate_area(length, width):
    area = length * width
    return area

print(calculate_area(4, 3))
print(area)
```

Result of `python3 area.py`:

```text
12
Traceback (most recent call last):
  File "/home/alex/learn-python/area.py", line 6, in <module>
    print(area)
          ^^^^
NameError: name 'area' is not defined
```

The variable `area` is born when `calculate_area` is called and disappears as soon as the function finishes. Outside the function, that name is unknown. The part of a program where a name can be used is called its **scope**.

A variable created outside all functions is called a **global variable**. A function can **read** a global variable, but if the function **assigns** a value to the same name, Python treats it as a new local variable. This causes a confusing error:

```python
balance = 100000

def add_to_balance():
    balance = balance + 50000

add_to_balance()
```

Result of `python3 balance.py`:

```text
Traceback (most recent call last):
  File "/home/alex/learn-python/balance.py", line 6, in <module>
    add_to_balance()
    ~~~~~~~~~~~~~~^^
  File "/home/alex/learn-python/balance.py", line 4, in add_to_balance
    balance = balance + 50000
              ^^^^^^^
UnboundLocalError: cannot access local variable 'balance' where it is not associated with a value
```

Because there is an assignment `balance = ...` inside the function, `balance` is considered local.

Python then tries to read the local `balance` on the right side, although it has not been given a value yet. This traceback also shows how to read an error that passes through a function.

The bottom part is where the error happened (line 4, inside `add_to_balance`). The part above it shows where the function was called from (line 6).

Python has a keyword `global` for changing a global variable from inside a function, but it is best avoided.

A function that quietly changes variables outside itself is hard to test and hard to trace when something goes wrong. A better way: pass the value in through a parameter, and take the result out with `return`:

```python
def add_to_balance(balance, deposit):
    return balance + deposit

balance = 100000
balance = add_to_balance(balance, 50000)
print(balance)
```

Output:

```text
150000
```

Figure 10.2 pictures scope as boxes: a function can see outside its own box, but the main program cannot see inside it.

![Figure 10.2](images/ch10-scope.png)

*Figure 10.2. Variable scope: local variables live only inside the function's box, while data goes in through parameters and comes out through return.*

### Docstrings

A good function has a short explanation of what it does. This explanation is written as a triple-quoted string (Chapter 7) on the first line of the function body, and it is called a **docstring**:

```python
def triangle_area(base, height):
    """Return the area of a triangle from its base and height."""
    return base * height / 2

print(triangle_area(6, 4))
```

Output:

```text
12.0
```

A docstring is different from a `#` comment. Python stores it together with the function, so you can read it with `help(triangle_area)` in interactive mode (press `q` to leave, as with `less` in Chapter 3). VS Code also shows it when you point the mouse at the function name.

### Functions that call other functions

A function may call another function. This is how you break up a big problem: write a small function for each step, then combine them. For example, to find the number of days in February, we need to know whether the year is a leap year (Chapter 8):

```python
def is_leap_year(year):
    """Return True if year is a leap year."""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

def days_in_month(month, year):
    """Return the number of days in month (1-12) of the given year."""
    if month == 2:
        if is_leap_year(year):
            return 29
        return 28
    if month == 4 or month == 6 or month == 9 or month == 11:
        return 30
    return 31

print(days_in_month(2, 2024))
print(days_in_month(2, 1900))
print(days_in_month(9, 2026))
```

Output:

```text
29
28
30
```

`days_in_month` does not need to know how leap years are worked out; it simply asks `is_leap_year`. If the leap year rule ever needs fixing, you change just one function.

### The main pattern and `if __name__ == "__main__":`

A program made of several functions is usually laid out like this:

```python
def greet(name):
    return f"Hello, {name}!"

def main():
    print(greet("Rina"))
    print(greet("Dimas"))

if __name__ == "__main__":
    main()
```

Output:

```text
Hello, Rina!
Hello, Dimas!
```

The main steps of the program are gathered in a function called `main`. The last two lines mean roughly: "if this file is run directly, call `main()`".

`__name__` (two underscores on the left and on the right) is a special variable that Python fills in. Its value is `"__main__"` when the file is run with `python3 file_name.py`.

In Chapter 14 you will see when its value is different, namely when the file is reused by another program. For now, just get used to this pattern.

This pattern has another benefit: all functions are already defined before `main()` is called on the last line. So the order of the function definitions in the file no longer matters.

## Worked examples

### Example 1: Shopping total with a discount

**Problem.** A small shop wants to calculate a shopping total from the unit price, the number of items, and the discount percentage (if any), and then show it in rupiah format (Rp is the Indonesian rupiah).

**Plan.** Split the work into two functions with different jobs. `calculate_total` only calculates and returns an integer. `format_rupiah` only turns a number into text such as "Rp40,500", using the format from Chapter 7. Then test both with a few calls.

```python
def calculate_total(price, quantity, discount_percent=0):
    """Return the shopping total after the discount, in rupiah."""
    subtotal = price * quantity
    discount = subtotal * discount_percent // 100
    return subtotal - discount

def format_rupiah(amount):
    """Turn 40500 into the text 'Rp40,500'."""
    return f"Rp{amount:,}"

print(format_rupiah(calculate_total(15000, 3, 10)))
print(format_rupiah(calculate_total(15000, 3)))
print(format_rupiah(calculate_total(2500, 0)))
```

Output:

```text
Rp40,500
Rp45,000
Rp0
```

**Explanation.** The line `format_rupiah(calculate_total(15000, 3, 10))` runs from the inside out. First `calculate_total` produces 40500, and then 40500 becomes the argument of `format_rupiah`. Figure 10.1 shows the journey of the same values.

**Check.** Work out one case by hand: 3 × Rp15,000 = Rp45,000, a 10% discount = Rp4,500, so Rp40,500. It matches. The edge cases are tested too: no discount (using the default value) and a quantity of 0.

Because `calculate_total` returns a number, not text, its result can still be used in other calculations, for example added to the total for other items.

### Example 2: Converting temperatures both ways

**Problem.** Write functions that convert Celsius to Fahrenheit and back. The formulas (Chapter 5 of the math module) are F = 9/5 × C + 32 and C = 5/9 × (F - 32).

**Plan.** One function for each direction, each with a single `return`. The result is rounded to one decimal place with `round()`. To check, convert a temperature one way and then back again; the result must equal the original temperature.

```python
def celsius_to_fahrenheit(c):
    """Convert a temperature from Celsius to Fahrenheit."""
    return round(c * 9 / 5 + 32, 1)

def fahrenheit_to_celsius(f):
    """Convert a temperature from Fahrenheit to Celsius."""
    return round((f - 32) * 5 / 9, 1)

print(celsius_to_fahrenheit(100))
print(celsius_to_fahrenheit(30))
print(fahrenheit_to_celsius(98.6))
print(fahrenheit_to_celsius(celsius_to_fahrenheit(25)))
```

Output:

```text
212.0
86.0
37.0
25.0
```

**Explanation.** Notice the parentheses in `(f - 32) * 5 / 9`. Without them, Python would do `32 * 5 / 9` first, and the result would be wrong.

The nested call on the last line is a **round-trip test**: 25 degrees Celsius is converted to Fahrenheit (77.0), then back to Celsius.

**Check.** Water boils at 100 °C = 212 °F, and normal body temperature is about 37 °C = 98.6 °F. These two well-known points match. The round-trip test gives 25.0 again, so the two formulas undo each other correctly.

### Example 3: The number of days in a year

**Problem.** Calculate the number of days in a year by adding up the days of every month, using `days_in_month` from the Core concepts section.

**Plan.** A new function `days_in_year(year)` goes through months 1 to 12 with `for` (Chapter 9), calls `days_in_month` for each month, and adds up the results with the accumulator pattern. This function calls `days_in_month`, which calls `is_leap_year`: three levels of functions.

```python
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

def days_in_month(month, year):
    if month == 2:
        if is_leap_year(year):
            return 29
        return 28
    if month == 4 or month == 6 or month == 9 or month == 11:
        return 30
    return 31

def days_in_year(year):
    total = 0
    for month in range(1, 13):
        total += days_in_month(month, year)
    return total

for year in range(2023, 2027):
    print(year, days_in_year(year))
```

Output:

```text
2023 365
2024 366
2025 365
2026 365
```

**Explanation.** Each function is small and can be read at a glance. Notice that the variable `year` in the loop at the bottom and the parameter `year` inside the functions are different variables. A parameter is a local variable that just happens to have the same name.

**Check.** We know that an ordinary year has 365 days and a leap year has 366. The results above match, and 2024 is indeed a leap year. Also try 1900 (365) and 2000 (366), two edge cases of the leap year rule.

### Example 4: A cashier program built from several functions

**Problem.** Write a small cashier program. The program asks for the unit price and the number of items; input that is not a number is rejected and asked for again. Buying 10 items or more gets a 5% discount. Show the discount and the total.

**Plan.** Split it into functions: `ask_number` (the pattern from Chapter 9, asking until the input is valid), `calculate_total` and `format_rupiah` (from Example 1), and `main`, which puts the steps in order.

```python
def ask_number(prompt):
    """Ask for a non-negative integer until the input is valid."""
    while True:
        text = input(prompt).strip()
        if text.isdigit():
            return int(text)
        print("Type a whole number, for example 3.")

def calculate_total(price, quantity, discount_percent=0):
    subtotal = price * quantity
    return subtotal - subtotal * discount_percent // 100

def format_rupiah(amount):
    return f"Rp{amount:,}"

def main():
    price = ask_number("Unit price: ")
    quantity = ask_number("Number of items: ")
    percent = 0
    if quantity >= 10:
        percent = 5
    total = calculate_total(price, quantity, percent)
    print(f"Discount: {percent}%")
    print(f"Total: {format_rupiah(total)}")

if __name__ == "__main__":
    main()
```

Output:

```text
Unit price: 12000
Number of items: ten
Type a whole number, for example 3.
Number of items: 12
Discount: 5%
Total: Rp136,800
```

**Explanation.** In `ask_number`, `return int(text)` ends both the `while True` loop and the function, so no `break` is needed.

The `main` function now reads like a list of steps: ask for the price, ask for the quantity, decide the discount, calculate, display. The details of each step are kept in its own function.

**Check.** 12 × Rp12,000 = Rp144,000, a 5% discount = Rp7,200, total Rp136,800. It matches. Also test a quantity of 9 (0% discount) and 10 (an edge case, 5% discount). Because `ask_number` is a function, the input check is written only once, even though it is used twice.

## Partially worked examples

Fill in every `___`, then run the program and open the answer below the example.

### Example A

Complete the following two functions. `average` returns the average of three scores. `pass_status` returns `"Pass"` if the score is at least equal to the passing score, and `"Not yet passed"` if it is not. The default passing score is 60.

```python
def average(a, b, c):
    ___ (a + b + c) / 3

def pass_status(score, passing_score___):
    if score >= passing_score:
        return "Pass"
    return ___

r = average(70, 55, 64)
print(round(r, 1), pass_status(r))
print(pass_status(r, passing_score=65))
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `return`; `=60`; `"Not yet passed"`.

```python
def average(a, b, c):
    return (a + b + c) / 3

def pass_status(score, passing_score=60):
    if score >= passing_score:
        return "Pass"
    return "Not yet passed"

r = average(70, 55, 64)
print(round(r, 1), pass_status(r))
print(pass_status(r, passing_score=65))
```

Output:

```text
63.0 Pass
Not yet passed
```

</details>

### Example B

Complete the function that counts how many times a letter appears in a text, ignoring the difference between uppercase and lowercase. Example: `count_letter("Eleven", "e")` returns 3.

```python
def count_letter(text, letter):
    count = 0
    for char in text.___():
        if char == letter.lower():
            count ___ 1
    ___ count

print(count_letter("Eleven", "e"))
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `lower`; `+=`; `return`.

```python
def count_letter(text, letter):
    count = 0
    for char in text.lower():
        if char == letter.lower():
            count += 1
    return count

print(count_letter("Eleven", "e"))
```

Output:

```text
3
```

</details>

## Common mistakes

**Forgetting `return`.**

The function calculates correctly, but its result is lost:

```python
def add_shipping(price):
    total = price + 10000

payment = add_shipping(50000)
print(payment + 2000)
```

Result of `python3 shipping.py`:

```text
Traceback (most recent call last):
  File "/home/alex/learn-python/shipping.py", line 5, in <module>
    print(payment + 2000)
          ~~~~~~~~^~~~~~
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

`add_shipping` has no `return`, so `payment` contains `None`. Correct version: add `return total` at the end of the function. If you write `print(total)` inside the function instead of `return total`, the number does appear on the screen, but the problem is still the same.

**Calling a function before it is defined.**

Python reads a file from top to bottom, so when line 1 runs, `greet` does not exist yet:

```python
greet("Rina")

def greet(name):
    print(f"Hello, {name}!")
```

Result of `python3 greet.py`:

```text
Traceback (most recent call last):
  File "/home/alex/learn-python/greet.py", line 1, in <module>
    greet("Rina")
    ^^^^^
NameError: name 'greet' is not defined
```

Correct version: move the call below the definition, or use the `main()` pattern so that all calls happen on the last line.

**The wrong number of arguments.**

A function with two parameters and no default values must be given two arguments:

```python
def rectangle_area(length, width):
    return length * width

print(rectangle_area(5))
```

Result of `python3 rectangle.py`:

```text
Traceback (most recent call last):
  File "/home/alex/learn-python/rectangle.py", line 4, in <module>
    print(rectangle_area(5))
          ~~~~~~~~~~~~~~^^^
TypeError: rectangle_area() missing 1 required positional argument: 'width'
```

The message is very clear if you read it slowly: 1 positional argument that must be there, `width`, is missing. If there are too many arguments, the message says `takes 2 positional arguments but 3 were given`. Correct version: `rectangle_area(5, 3)`.

**Forgetting the parentheses in a call.**

Without parentheses, the function is not called:

```python
>>> def greet():
...     return "Hello!"
...
>>> greet
<function greet at 0x...>
>>> greet()
'Hello!'
```

`greet` without parentheses only mentions the function, like talking about a person without calling them over. Python shows the information "this is a function" together with its memory address, which is different on every computer.

In a `.py` file, a line with just `greet` does not even display anything. Correct version: always write the parentheses, `greet()`, even when there are no arguments.

**Using a local variable outside its function.**

A variable created inside a function disappears as soon as the function finishes, so using it outside causes a `NameError` (see the section on scope). Correct version: give the value back with `return`, then store it in a variable outside: `area = calculate_area(4, 3)`.

## Recall check

Write your answers without looking, and only then check them against the text above.

- What is the difference between a parameter and an argument? Show it with an example.
- What does a function without `return` give back?
- What is the difference between `print` and `return` inside a function? When do you use each of them?
- What is a default value, and where must parameters with a default value be written?
- Why can a variable created inside a function not be used outside it?
- What does the line `if __name__ == "__main__":` mean?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Predict the output of the following program before you run it.

```python
def square(x):
    print(x * x)

result = square(3)
print(result)
```

<details>
<summary>Answer 1</summary>

Output:

```text
9
None
```

The number 9 is printed by the `print` inside the function. The function has no `return`, so `result` contains `None`.

</details>

**2.** Write a function `rectangle_area(length, width)` that returns the area of a rectangle, and a function `rectangle_perimeter(length, width)` that returns its perimeter. Example: for length 5 and width 3, the area is 15 and the perimeter is 16.

<details>
<summary>Answer 2</summary>

One possible answer:

```python
def rectangle_area(length, width):
    """Return the area of a rectangle."""
    return length * width

def rectangle_perimeter(length, width):
    """Return the perimeter of a rectangle."""
    return 2 * (length + width)

print(rectangle_area(5, 3), rectangle_perimeter(5, 3))
```

Output:

```text
15 16
```

The perimeter can also be written as `2 * length + 2 * width`. Both functions use `return`, not `print`, so their results can be used again.

</details>

**3.** Predict the output of the following program.

```python
def order(item, quantity=1, spicy=False):
    text = f"{quantity} {item}"
    if spicy:
        text = text + ", spicy"
    return text

print(order("meatball soup"))
print(order("chicken noodles", 2))
print(order("fried rice", spicy=True))
print(order(quantity=3, item="iced tea"))
```

<details>
<summary>Answer 3</summary>

Output:

```text
1 meatball soup
2 chicken noodles
1 fried rice, spicy
3 iced tea
```

Parameters that are not filled in use their default values (`quantity=1`, `spicy=False`). In the last call, the keyword arguments make the order free.

</details>

**4.** The following function should return the price after an 11% tax, but the `print` on the last line causes a `TypeError`. Find the mistake and fix the function.

```python
def add_tax(price):
    total = price + price * 11 // 100
    print(total)

final_price = add_tax(20000)
print(final_price * 2)
```

<details>
<summary>Answer 4</summary>

The function prints `total` but does not return it, so `final_price` contains `None`. Replace `print(total)` with `return total`:

```python
def add_tax(price):
    total = price + price * 11 // 100
    return total

final_price = add_tax(20000)
print(final_price * 2)
```

Output:

```text
44400
```

The price after tax is 20,000 + 2,200 = 22,200, and multiplied by 2 it becomes 44,400.

</details>

### Medium

**5.** Remember the letter grade rules from Chapter 8: 85 and above A, 70 to 84 B, 55 to 69 C, 40 to 54 D, below 40 E. Write a function `letter_grade(score)` that **returns** the letter, with no `input` and no `print` inside it. Example: `letter_grade(84)` returns `"B"`.

<details>
<summary>Answer 5</summary>

One possible answer:

```python
def letter_grade(score):
    """Turn a score of 0-100 into a letter grade from A to E."""
    if score >= 85:
        return "A"
    if score >= 70:
        return "B"
    if score >= 55:
        return "C"
    if score >= 40:
        return "D"
    return "E"
```

Because `return` ends the function immediately, `elif` is not needed. An `if`, `elif`, `else` chain that fills a variable, followed by a single `return` at the end, is also correct.

</details>

**6.** Write a function `shipping_cost(weight, express=False)`. The base cost is Rp9,000 for a weight of up to 1 kg, plus Rp3,000 for every kg after that (the weight is in whole kg, at least 1).

If `express` is `True`, the cost goes up by Rp15,000. Example: `shipping_cost(3)` returns 15000, and `shipping_cost(3, express=True)` returns 30000.

<details>
<summary>Answer 6</summary>

One possible answer:

```python
def shipping_cost(weight, express=False):
    """Return the shipping cost in rupiah."""
    cost = 9000 + (weight - 1) * 3000
    if express:
        cost += 15000
    return cost
```

For 3 kg: 9,000 + 2 × 3,000 = 15,000, plus 15,000 for express. `if express:` does the same here as `if express == True:`, but it is shorter.

</details>

**7.** Predict the output of the following program. Pay attention to which variables are local and which are global.

```python
x = 10

def change(x):
    x = x + 5
    return x

y = change(x)
print(x, y)
print(change(y), x)
```

<details>
<summary>Answer 7</summary>

Output:

```text
10 15
20 10
```

The parameter `x` inside `change` is a local variable that just happens to have the same name as the global `x`. Assigning a new value to it does not change the global `x`, which stays 10. The second call is `change(15)`, which returns 20.

</details>

**8.** Write a function `mask_number(number)` that takes a phone number as a string. The function returns a new string: the first 4 characters and the last 4 characters stay the same, while all characters in between are replaced by `*`. Example: `mask_number("081234567890")` returns `"0812****7890"`, and `mask_number("0812345678901")` returns `"0812*****8901"`.

<details>
<summary>Answer 8</summary>

One possible answer:

```python
def mask_number(number):
    """Replace all characters except the first 4 and last 4 with *."""
    middle = len(number) - 8
    return number[:4] + "*" * middle + number[-4:]

print(mask_number("081234567890"))
```

Output:

```text
0812****7890
```

The number of stars is the length of the phone number minus the 8 characters that stay. The slices `number[:4]` and `number[-4:]` come from Chapter 7, and `"*" * middle` repeats the star (Chapter 6).

</details>

### Challenging

**9.** Write a function `digit_sum(n)` that returns the sum of all digits of a non-negative integer `n`, **without** turning it into a string. Hint: `n % 10` gives the last digit, and `n // 10` removes the last digit. Example: `digit_sum(2026)` returns 10, and `digit_sum(0)` returns 0.

<details>
<summary>Answer 9</summary>

One possible answer:

```python
def digit_sum(n):
    """Return the sum of the digits of a non-negative integer n."""
    total = 0
    while n > 0:
        total += n % 10
        n = n // 10
    return total

print(digit_sum(2026))
```

Output:

```text
10
```

The trace table for 2026: the digits taken are 6, 2, 0, 2, and `n` becomes 202, 20, 2, 0. For `n = 0`, the loop never runs and the function returns 0. Changing `n` inside the function is safe, because `n` is a local variable.

</details>

**10.** Write a report card program built from functions. The function `ask_score(prompt)` asks for a score until the user types an integer from 0 to 100. The function `letter_grade(score)` comes from problem 5.

The function `main()` asks for the scores of three subjects, then prints the average (one decimal place) and its letter grade. Sample input: 80, 120 (rejected), 75, 91. The expected output ends with "Average: 82.0" and "Letter grade: B".

<details>
<summary>Answer 10</summary>

One possible answer:

```python
def ask_score(prompt):
    """Ask for an integer from 0 to 100 until the input is valid."""
    while True:
        text = input(prompt).strip()
        if text.isdigit() and int(text) <= 100:
            return int(text)
        print("The score must be a whole number from 0 to 100.")

def letter_grade(score):
    if score >= 85:
        return "A"
    if score >= 70:
        return "B"
    if score >= 55:
        return "C"
    if score >= 40:
        return "D"
    return "E"

def main():
    total = 0
    for subject in range(1, 4):
        total += ask_score(f"Score for subject {subject}: ")
    average = total / 3
    print(f"Average: {average:.1f}")
    print(f"Letter grade: {letter_grade(average)}")

if __name__ == "__main__":
    main()
```

Sample run:

```text
Score for subject 1: 80
Score for subject 2: 120
The score must be a whole number from 0 to 100.
Score for subject 2: 75
Score for subject 3: 91
Average: 82.0
Letter grade: B
```

`isdigit()` already rejects negative numbers, so there is no need to check the lower limit of 0. `letter_grade` also works for an average of type `float` such as 82.0. The function from problem 5 is reused without any change: that is what functions are for.

</details>

**11.** The following program should keep track of the shopping total of several items and print 12000, but it stops with an `UnboundLocalError`. Explain the cause, then rewrite it without a global variable that is changed inside a function.

```python
total = 0

def add_purchase(price):
    total = total + price

add_purchase(5000)
add_purchase(7000)
print(total)
```

<details>
<summary>Answer 11</summary>

Because there is an assignment `total = ...` inside the function, Python treats `total` as a local variable.

The right side, `total + price`, tries to read the local `total`, which has no value yet. The correct version passes the total in through a parameter and takes the result out with `return`:

```python
def add_purchase(total, price):
    return total + price

total = 0
total = add_purchase(total, 5000)
total = add_purchase(total, 7000)
print(total)
```

Output:

```text
12000
```

Writing `global total` inside the function also removes the error, but it is best avoided, because the function would then quietly change things outside itself.

</details>

**12.** Write a function `is_prime(n)` that returns `True` if `n` is a prime number (see Chapter 9, problem 12) and `False` if it is not. Then write a function `next_prime(n)` that **uses** `is_prime` to return the smallest prime number greater than `n`.

Example: `next_prime(10)` returns 11, `next_prime(13)` returns 17, and `next_prime(1)` returns 2.

<details>
<summary>Answer 12</summary>

One possible answer:

```python
def is_prime(n):
    """Return True if n is a prime number."""
    if n < 2:
        return False
    for divisor in range(2, n):
        if n % divisor == 0:
            return False
    return True

def next_prime(n):
    """Return the smallest prime number greater than n."""
    candidate = n + 1
    while not is_prime(candidate):
        candidate += 1
    return candidate

print(next_prime(10), next_prime(13), next_prime(1))
```

Output:

```text
11 17 2
```

Inside a function, `return False` replaces both the flag and the `break` from Chapter 9: as soon as one divisor is found, the function is finished. `next_prime` tries candidates one by one and does not need to know how to check for a prime.

</details>

### Mixed review

**13.** (Chapter 9) Predict the output of the following program.

```python
for i in range(1, 4):
    for j in range(i, 4):
        if j == 2:
            continue
        print(i, j)
```

<details>
<summary>Answer 13</summary>

Output:

```text
1 1
1 3
2 3
3 3
```

The inner loop starts at `i`, so it gets shorter and shorter. For `i = 1`, `j` runs through 1, 2, 3; for `i = 2`, `j` runs through 2, 3; for `i = 3`, only 3.

Every time `j` is 2, `continue` skips the `print`, so the pairs (1, 2) and (2, 2) are not printed.

</details>

**14.** (Chapter 3) You are in your home folder, which is still empty, and you run the following commands one by one. Predict the output of the two `ls` commands at the end.

```bash
mkdir -p projects/data
touch projects/notes.txt
cp projects/notes.txt projects/data/copy.txt
mv projects/notes.txt projects/plan.txt
ls projects
ls projects/data
```

<details>
<summary>Answer 14</summary>

Output of the two `ls` commands:

```console
$ mkdir -p projects/data
$ touch projects/notes.txt
$ cp projects/notes.txt projects/data/copy.txt
$ mv projects/notes.txt projects/plan.txt
$ ls projects
data  plan.txt
$ ls projects/data
copy.txt
```

`cp` makes a copy in `data/`, while `mv` renames the original file, so `notes.txt` no longer exists. The copy is still called `copy.txt`.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [CS50P Week 0, Functions, Variables (the part on functions)](https://cs50.harvard.edu/python/weeks/0/)
- [Official Python tutorial, 4.8 Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)

---

[← Chapter 9](09-loops.md) · [All chapters](README.md) · [Chapter 11 →](11-lists-and-tuples.md)
