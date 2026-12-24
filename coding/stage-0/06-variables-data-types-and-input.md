# Chapter 6. Variables, data types, and input

[← Chapter 5](05-your-first-python-program.md) · [All chapters](README.md) · [Chapter 7 →](07-text-strings.md)

> [!NOTE]
> After this chapter, you will be able to store values in variables, recognize Python's four basic data types, and use all of the arithmetic operators.
>
> You will also be able to ask the user for input, turn it into numbers, and calculate something useful, such as a motorcycle taxi fare or how to split a restaurant bill.
>
> **Prerequisites:** Chapter 5 (running Python, `print()`, reading error messages).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Variables: names for values](#variables-names-for-values)
  - [The = sign does not mean "equals"](#the--sign-does-not-mean-equals)
  - [Rules for names](#rules-for-names)
  - [The four basic data types](#the-four-basic-data-types)
  - [Numbers in text and numbers in code](#numbers-in-text-and-numbers-in-code)
  - [All the arithmetic operators](#all-the-arithmetic-operators)
  - [Order of operations](#order-of-operations)
  - [Decimal numbers that are not exact](#decimal-numbers-that-are-not-exact)
  - [Operations on strings](#operations-on-strings)
  - [Input from the user: input()](#input-from-the-user-input)
  - [Changing types: int(), float(), str()](#changing-types-int-float-str)
  - [Augmented assignment](#augmented-assignment)
  - [Swapping the contents of two variables](#swapping-the-contents-of-two-variables)
- [Worked examples](#worked-examples)
  - [Example 1: A motorcycle taxi fare calculator](#example-1-a-motorcycle-taxi-fare-calculator)
  - [Example 2: Converting temperatures](#example-2-converting-temperatures)
  - [Example 3: Splitting a restaurant bill](#example-3-splitting-a-restaurant-bill)
  - [Example 4: Turning seconds into hours, minutes, and seconds](#example-4-turning-seconds-into-hours-minutes-and-seconds)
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

The programs in Chapter 5 always print the same thing. The grocery receipt there even writes every price twice.

A useful program has to be able to remember values, give them names, and work with different data each time it runs. Those three things are what this chapter is about: variables, data types, and input.

Almost every line of a real program uses variables. Later, in machine learning, you will store data, results of calculations, and model settings in variables too.

You will also often meet the problem of decimal numbers that are not exact, which this chapter covers. Knowing about it from the start prevents a lot of confusion.

## Core concepts

### Variables: names for values

Open interactive mode and type the following lines.

```python
>>> price = 15000
>>> price
15000
>>> price * 3
45000
```

The first line shows nothing, but Python remembers something. From then on, the name `price` refers to the value `15000`. A name like this is called a **variable** (a name that refers to a value). Wherever you write `price`, Python uses the value it refers to.

Think of a variable as a **label** that is stuck onto a value. The `=` sign means "stick the label on the left onto the value on the right". This action is called **assignment**. Python always works out the right side first, and only then attaches the label.

```python
>>> quantity = 4
>>> total = price * quantity
>>> total
60000
```

Now change the price, then look at `total` again.

```python
>>> price = 17000
>>> price
17000
>>> total
60000
```

`total` is still `60000`. When `total = price * quantity` was carried out, Python calculated `15000 * 4` and stuck the label `total` onto the result, without remembering any connection to `price`. So when the label `price` moves to `17000`, `total` does not change with it.

To get the new total, calculate `total = price * quantity` again.

![Figure 6.1](images/ch06-variable-labels.png)

*Figure 6.1. Variables as labels: after price = 17000, the label price moves to the new value, while total still refers to 60000.*

### The = sign does not mean "equals"

In math, x = x + 1 is an impossible equation. In Python, `x = x + 1` is perfectly normal. Read it from the right: take the current value of `x`, add 1, then stick the label `x` onto the result.

```python
>>> score = 10
>>> score = score + 5
>>> score
15
```

Because the left side must be a name, writing it the other way around is rejected. The error message even guesses that you may have meant `==`, the sign for comparing, which is covered in Chapter 8.

```python
>>> 15000 = price
Traceback (most recent call last):
  ...
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
```

The word *literal* means a value that is written out directly, such as `15000` or `"Hello"`.

### Rules for names

Variable names must follow these rules:

- They may contain only letters, digits, and the underscore `_`. Spaces and the `-` sign are not allowed.
- They may not start with a digit. `price2` is allowed, `2price` is not.
- Uppercase and lowercase letters are different. `Price` and `price` are two different variables.
- They may not be a Python **keyword** (a word with a special meaning), such as `if`, `for`, `class`, `True`.

```python
>>> 2price = 5000
Traceback (most recent call last):
  ...
SyntaxError: invalid decimal literal
>>> item price = 5000
Traceback (most recent call last):
  ...
SyntaxError: invalid syntax
```

Besides these strict rules, there are conventions that Python programmers agree on. Names are written in lowercase, with words separated by underscores: `unit_price`, `student_count`. This style is called **snake_case**. Choose names that explain what they hold: `price_per_km` is much clearer than `p` or `x1`.

One important warning: do not use Python's built-in names, such as `print`, `input`, `type`, `int`, or `str`, as variable names. Python allows it, but the original function becomes hidden. The Common mistakes section shows what happens then.

### The four basic data types

Every value in Python has a **data type** (the kind of value, which determines what you can do with it). The function `type()` tells you the type of a value.

```python
>>> type(15000)
<class 'int'>
>>> type(3.5)
<class 'float'>
>>> type("Hello")
<class 'str'>
>>> type(True)
<class 'bool'>
```

You can simply read `<class 'int'>` as "its type is int". The four types are:

| Type | Full name | What it holds | Examples |
|---|---|---|---|
| `int` | *integer*, whole number | numbers without a decimal point | `15000`, `-7`, `0` |
| `float` | *floating point* number | numbers with a decimal point | `3.5`, `2.0`, `-0.25` |
| `str` | *string*, text | text between quotes | `"Hello"`, `"15000"` |
| `bool` | *boolean*, truth value | only `True` or `False` | `True`, `False` |

Notice that `"15000"` with quotes is a `str`, not an `int`. To Python, it is a row of five characters, not a number. This difference will be very important when we read input.

A `bool` value (true or false) usually comes from a comparison. For example, `5 > 3` has the value `True`. Chapter 8 covers this in full. For now, just recognize that `True` and `False` are written with a capital first letter and without quotes.

```python
>>> 5 > 3
True
>>> type(5 > 3)
<class 'bool'>
```

### Numbers in text and numbers in code

In ordinary text, we write Rp50,000 with a comma as the thousands separator (Rp is the Indonesian rupiah), and 3.5 hours with a decimal point. In code, Python uses the same decimal point, but no thousands separator. This module writes commas in its sentences, but never inside numbers in code.

```python
>>> 3.5
3.5
>>> 50,000
(50, 0)
>>> 1_000_000
1000000
```

The second example is a real trap. To Python, `50,000` is not fifty thousand. Python reads it as two values, 50 and 000 (which is just 0), grouped in parentheses.

A group like that is called a tuple and is covered in Chapter 11. In some countries people write a point as the thousands separator instead, but that does not work either: `50.000` is simply the decimal number `50.0`.

So in code, write fifty thousand as `50000` and three and a half as `3.5`. For large numbers, Python allows underscores as separators to make them easy to read: `1_000_000` is the same as `1000000`.

### All the arithmetic operators

In Chapter 5 you used `+`, `-`, `*`, and `/`. Python has three more operators.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | add | `7 + 2` | `9` |
| `-` | subtract | `7 - 2` | `5` |
| `*` | multiply | `7 * 2` | `14` |
| `/` | divide | `7 / 2` | `3.5` |
| `//` | floor division | `7 // 2` | `3` |
| `%` | remainder (modulo) | `7 % 2` | `1` |
| `**` | power | `7 ** 2` | `49` |

**Floor division** `//` divides and then rounds the result down. For positive numbers, this means that the part after the decimal point is thrown away. The **remainder** operator `%` gives what is left over. The two are often used as a pair.

For example, suppose 17 cookies are put into boxes that hold 5: there are `17 // 5` full boxes and `17 % 5` cookies left over.

```python
>>> 17 // 5
3
>>> 17 % 5
2
>>> 135 // 60
2
>>> 135 % 60
15
```

The second pair turns 135 minutes into 2 hours 15 minutes. Another use of `%`: an even number always has remainder 0 when divided by 2.

![Figure 6.2](images/ch06-division-remainder.png)

*Figure 6.2. Seventeen cookies are put into boxes that hold five: 17 // 5 = 3 full boxes, and 17 % 5 = 2 cookies left over.*

The operator `/` **always** gives a `float`, even when the division comes out even. If one of the numbers in a calculation is a `float`, the result is a `float` too.

```python
>>> 6 / 3
2.0
>>> 2 + 1.5
3.5
>>> 4 * 2.0
8.0
```

### Order of operations

The order in which operators are carried out is the same as what you learned in Chapter 1 of the math module:

1. Parentheses are done first of all.
2. Powers `**`.
3. Multiplication and division: `*`, `/`, `//`, `%`, from left to right.
4. Addition and subtraction: `+`, `-`, from left to right.

```python
>>> 2 + 3 * 4 ** 2
50
>>> (2 + 3) * 4
20
>>> -3 ** 2
-9
>>> (-3) ** 2
9
```

The first line: 4² = 16, then 3 × 16 = 48, then 2 + 48 = 50. Look at `-3 ** 2` as well.

The power is done before the minus sign, so the result is -(3²) = -9, the same as -3² in Chapter 4 of the math module.

When in doubt, use parentheses. Extra parentheses never hurt, and they make your intention clear.

### Decimal numbers that are not exact

Try this simple calculation.

```python
>>> 0.1 + 0.2
0.30000000000000004
```

This is not a mistake in Python. The computer stores decimal numbers in binary form (Chapter 1), and 0.1 cannot be written exactly in binary. It is like 1/3 in decimal: 0.333... never ends. The difference is tiny, but sometimes it shows.

To display a neat result, use the function `round()`. The second argument is the number of digits after the decimal point. Without a second argument, the result is a whole number.

```python
>>> round(0.1 + 0.2, 2)
0.3
>>> round(3.14159, 2)
3.14
>>> round(7.6)
8
>>> round(2.5)
2
>>> round(3.5)
4
```

The last two results may surprise you. When a number is exactly in the middle, Python rounds to the nearest even number. This reduces bias when many numbers are rounded. For money, the safest way is to calculate in whole rupiah with `int`.

### Operations on strings

The operators `+` and `*` also work on strings, but their meaning is different. `+` joins two strings, and `*` repeats a string a whole number of times.

```python
>>> "Hello, " + "Alex"
'Hello, Alex'
>>> "=" * 20
'===================='
>>> "5" + "3"
'53'
```

The last example is important: `"5" + "3"` gives `'53'`, not `8`. Both values are strings, so Python joins them as text.

### Input from the user: input()

The function `input()` asks the user to type something. The program pauses and waits for the user to type and press Enter. The text inside the parentheses is the **prompt**, the question that is shown. What the user types becomes a value that you can assign to a variable.

Save the program below as `greet.py`, then run it with `python3 greet.py`. In this example the user types `Alex` and `25`.

```python
name = input("What is your name? ")
age = input("How old are you? ")
print("Hello,", name)
print("Type of age:", type(age))
```

The output:

```text
What is your name? Alex
How old are you? 25
Hello, Alex
Type of age: <class 'str'>
```

The space at the end of the prompt `"What is your name? "` keeps what the user types from sticking to the question mark. The most important part is the last line: **`input()` always gives a string**, even when the user types a number.

### Changing types: int(), float(), str()

To calculate with what the user types, first turn the string into a number. This is called **type conversion**. The function `int()` converts to an integer, `float()` to a decimal number, and `str()` to a string.

```python
>>> int("25")
25
>>> float("3.5")
3.5
>>> str(25)
'25'
>>> int(3.9)
3
```

`int(3.9)` throws the decimal part away, it does not round. If the text is not a valid number, you get a `ValueError`.

```python
>>> int("3.5")
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: '3.5'
>>> int("two")
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: 'two'
```

The message means that the text `'3.5'` cannot be read as a whole number in base 10. For text with a decimal point, use `float()`.

The conversion is usually written directly around `input()`. Python works from the inside out: `input()` first, then its result is given to `int()`.

```python
birth_year = int(input("What year were you born? "))
age = 2026 - birth_year
print("This year you turn", age, "years old.")
```

The output:

```text
What year were you born? 2001
This year you turn 25 years old.
```

In the other direction, `str()` is used when you want to join a number to text with `+`. Joining a string directly to a number causes a `TypeError`.

```python
>>> "Age: " + 25
Traceback (most recent call last):
  ...
TypeError: can only concatenate str (not "int") to str
>>> "Age: " + str(25)
'Age: 25'
```

The message means that a string can only be joined (concatenated) to another string, not to an int. Another way is `print("Age:", 25)` with a comma, as in Chapter 5.

### Augmented assignment

The pattern `x = x + something` appears so often that there is a short form for it. `savings += 20000` is the same as `savings = savings + 20000`. There are similar forms for the other operators: `-=`, `*=`, `/=`, `//=`, `%=`.

```python
>>> savings = 50000
>>> savings += 20000
>>> savings -= 15000
>>> savings
55000
>>> savings *= 2
>>> savings
110000
```

### Swapping the contents of two variables

Suppose `a` holds `"coffee"` and `b` holds `"tea"`, and you want to swap them.

Writing `a = b` and then `b = a` does not work, because after the first line the value `"coffee"` no longer has a label. The solution is like swapping the contents of two glasses: use a third glass.

```python
>>> a = "coffee"
>>> b = "tea"
>>> temp = a
>>> a = b
>>> b = temp
>>> print(a, b)
tea coffee
```

Python also has a short way: `a, b = b, a`. The right side is worked out first and becomes a pair of values, which is then handed out to the two labels on the left. Chapter 11 explains how this works.

```python
>>> a, b = b, a
>>> print(a, b)
coffee tea
```

## Worked examples

### Example 1: A motorcycle taxi fare calculator

**Problem.** A motorcycle taxi service charges Rp5,000 plus Rp2,500 per kilometer. Write a program that asks for the distance and prints the fare in whole rupiah.

**Plan.** Store both rates in variables so that they are easy to change. Read the distance with `input()` and convert it with `float()`, because the distance can be a decimal number.

Calculate the fare, round it with `round()`, and print it with `str()` so that it can be joined to `"Rp"`.

```python
base_fare = 5000
fare_per_km = 2500

distance = float(input("Trip distance (km)? "))
fare = base_fare + fare_per_km * distance
print("Fare: Rp" + str(round(fare)))
```

The output:

```text
Trip distance (km)? 6.4
Fare: Rp21000
```

**Explanation.** The calculation is 5,000 + 2,500 × 6.4 = 5,000 + 16,000 = 21,000. Because `distance` is a `float`, `fare` is a `float` too (`21000.0`).

The function `round()` turns it into `21000`, and then `str()` turns it into text. The empty line in the middle of the program has no effect, but it separates the settings from the calculation.

**Check.** Try the distance `0`: the result must be Rp5000, just the base fare. Try `10`: 5,000 + 25,000 = Rp30000. Then try typing `6,4` with a comma. The program stops with `ValueError: could not convert string to float: '6,4'`, because Python only knows the decimal point.

### Example 2: Converting temperatures

**Problem.** Convert a temperature from degrees Celsius to Fahrenheit, then back again as a check.

**Plan.** The formula is F = C × 9/5 + 32, and the other way around C = (F - 32) × 5/9. Notice the parentheses in the second formula. Round the results to one decimal place.

```python
celsius = float(input("Temperature in Celsius? "))
fahrenheit = celsius * 9 / 5 + 32
print("Fahrenheit:", round(fahrenheit, 1))

back = (fahrenheit - 32) * 5 / 9
print("Back to Celsius:", round(back, 1))
```

The output:

```text
Temperature in Celsius? 37
Fahrenheit: 98.6
Back to Celsius: 37.0
```

**Explanation.** For 37 degrees: 37 × 9 / 5 = 66.6, plus 32 makes 98.6. Without the parentheses, `fahrenheit - 32 * 5 / 9` would multiply 32 by 5/9 first, and the result would be wrong.

**Check.** Test it with temperatures you know by heart. Water boils at 100 °C or 212 °F, and freezes at 0 °C or 32 °F. The temperature -40 °C happens to be the same as -40 °F.

### Example 3: Splitting a restaurant bill

**Problem.** Three friends eat together, and the bill is Rp287,000. How much is each share if they split it equally? Because small change is a hassle, each person pays a multiple of Rp1,000, rounded down, and the friend whose birthday it is (the host) covers what is missing.

**Plan.** The equal share is calculated with `//`, and the remainder that cannot be divided with `%`. To round down to the thousands, do a floor division by 1000 and then multiply by 1000 again. The missing amount is the bill minus everything that has been paid.

```python
bill = int(input("Total bill (Rp)? "))
people = int(input("Number of people? "))

share = bill // people
remainder = bill % people
print("Equal share:", share, "remainder", remainder)

payment = share // 1000 * 1000
missing = bill - payment * people
print("Each person pays:", payment)
print("Covered by the host:", missing)
```

The output:

```text
Total bill (Rp)? 287000
Number of people? 3
Equal share: 95666 remainder 2
Each person pays: 95000
Covered by the host: 2000
```

**Explanation.** 287,000 divided by 3 is 95,666 with remainder 2, because 95,666 × 3 = 286,998. Then `95666 // 1000` gives `95`, and multiplying by 1000 makes `95000`. This "floor divide, then multiply again" technique throws away the part below the thousands. Three people pay 285,000, so 2,000 is missing.

**Check.** Try a bill of `100000` for `4` people. The share is exactly 25,000, the remainder is 0, and the host covers nothing.

If the number of people is `0`, the program stops with a `ZeroDivisionError`, because division by zero has no result. Chapter 8 and Chapter 13 teach you how to prevent that.

### Example 4: Turning seconds into hours, minutes, and seconds

**Problem.** A video is 7,384 seconds long. Show its length in hours, minutes, and seconds.

**Plan.** One hour = 3,600 seconds and one minute = 60 seconds. The number of full hours is `seconds // 3600`. The remainder, `seconds % 3600`, is processed further: the number of full minutes is that remainder `// 60`, and the final number of seconds is that remainder `% 60`.

```python
total_seconds = int(input("Length (seconds)? "))

hours = total_seconds // 3600
remainder = total_seconds % 3600
minutes = remainder // 60
seconds = remainder % 60

print(hours, "hours", minutes, "minutes", seconds, "seconds")
```

The output:

```text
Length (seconds)? 7384
2 hours 3 minutes 4 seconds
```

**Explanation.** 7,384 // 3,600 = 2 hours, with a remainder of 184 seconds. Then 184 // 60 = 3 minutes, with a remainder of 4 seconds.

**Check.** Calculate backward: 2 × 3,600 + 3 × 60 + 4 = 7,384. Try the edge cases too: 59 seconds (0 hours 0 minutes 59 seconds) and 3,600 seconds (exactly 1 hour).

## Partially worked examples

Fill in each `___`, run the program, then open the answer below the example.

### Example A

This program calculates the area and perimeter of a rectangular piece of land. The measurements are whole numbers in meters. Sample input and output are shown below the code.

```python
length = ___(input("Length (m)? "))
width = ___(input("Width (m)? "))
area = ___
perimeter = ___
print("Area:", area, "square meters")
print("Perimeter:", perimeter, "meters")
```

```text
Length (m)? 12
Width (m)? 8
Area: 96 square meters
Perimeter: 40 meters
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `int`, `int`, `length * width`, `2 * (length + width)`.

```python
length = int(input("Length (m)? "))
width = int(input("Width (m)? "))
area = length * width
perimeter = 2 * (length + width)
print("Area:", area, "square meters")
print("Perimeter:", perimeter, "meters")
```

The output:

```text
Length (m)? 12
Width (m)? 8
Area: 96 square meters
Perimeter: 40 meters
```

</details>

### Example B

This program calculates a price after a discount. The user types the price and the discount percentage, and the final result is in whole rupiah.

```python
price = int(input("Original price (Rp)? "))
percent = int(input("Discount (%)? "))
discount = price * ___ / 100
price ___ discount
print("Discount: Rp" + str(round(discount)))
print("Final price: Rp" + ___)
```

```text
Original price (Rp)? 85000
Discount (%)? 15
Discount: Rp12750
Final price: Rp72250
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `percent`, `-=`, `str(round(price))`. The line `price -= discount` subtracts the discount from the price. Because the discount is a float, the price becomes a float too, so it needs `round()` before it is printed.

```python
price = int(input("Original price (Rp)? "))
percent = int(input("Discount (%)? "))
discount = price * percent / 100
price -= discount
print("Discount: Rp" + str(round(discount)))
print("Final price: Rp" + str(round(price)))
```

The output:

```text
Original price (Rp)? 85000
Discount (%)? 15
Discount: Rp12750
Final price: Rp72250
```

</details>

## Common mistakes

**Forgetting to turn input into a number.**

The result of `input()` is a string. Adding a number to it causes a `TypeError`. The program below is saved as `shipping.py`, and the user types `15000`.

```python
price = input("Unit price? ")
total = price + 2000
print("Total:", total)
```

The result of `python3 shipping.py`:

```text
Unit price? 15000
Traceback (most recent call last):
  File "/home/alex/learn-python/shipping.py", line 2, in <module>
    total = price + 2000
            ~~~~~~^~~~~~
TypeError: can only concatenate str (not "int") to str
```

The fix: `price = int(input("Unit price? "))`. It is even more dangerous when there is no error. With `price * 2`, the string `"15000"` is repeated twice and becomes `1500015000`, and the program keeps running with a wrong result.

**Writing numbers with commas.**

A user who types a price with a thousands separator, such as `50,000` for `int()`, gets a `ValueError`. So does a user who types a decimal comma, as is common in many countries, such as `6,4` for `float()`.

In code, `50,000` even means the two values 50 and 0, not fifty thousand.

```python
>>> float("6,4")
Traceback (most recent call last):
  ...
ValueError: could not convert string to float: '6,4'
>>> float("6.4")
6.4
>>> int("50,000")
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: '50,000'
>>> int("50000")
50000
```

When a program asks for a number, tell the user in the prompt, for example `"Price (without commas)? "`. Chapter 7 teaches you how to remove those commas with `replace()`.

**Misspelling a variable name.**

Python does not guess what you mean. A name that differs by one letter is a completely different name. Suppose `shopping.py` contains:

```python
unit_price = 12000
quantity = 3
total = unit_price * quantty
print(total)
```

The result of `python3 shopping.py`:

```text
Traceback (most recent call last):
  File "/home/alex/learn-python/shopping.py", line 3, in <module>
    total = unit_price * quantty
                         ^^^^^^^
NameError: name 'quantty' is not defined. Did you mean: 'quantity'?
```

A `NameError` also appears if you use a variable before you give it a value. Remember the order of execution: the assignment must happen on an earlier line.

**Using a built-in name as a variable.**

After `print = "Hello"`, the name `print` refers to a string, no longer to the print function. The next call to `print()` fails. The message *object is not callable* means that the value cannot be called like a function.

```python
>>> print = "Hello"
>>> print("How are you?")
Traceback (most recent call last):
  ...
TypeError: 'str' object is not callable
```

In interactive mode, fix it with `del print` (delete the label you made) or leave and start again. In a file, change the name of the variable, for example to `message`.

**Expecting a variable to change by itself.**

After `total = price * quantity`, changing `price` does not change `total`. Calculate `total` again every time one of the values it was calculated from changes.

**Forgetting parentheses in the order of operations.**

The average of three values is not `a + b + c / 3`, because only `c` is divided by 3.

The correct form is `(a + b + c) / 3`. This mistake does not cause an error message, so check your result with an example that is easy to calculate.

## Recall check

Write your answers without looking, and only then check them against the sections above.

- What happens, step by step, when Python carries out `x = x + 1`?
- List the strict rules for variable names and describe the snake_case naming convention.
- Name the four basic data types with one example value for each.
- What is the difference between `/`, `//`, and `%`? What are the results of `17 / 5`, `17 // 5`, and `17 % 5`?
- What is the type of the result of `input()`, and how do you turn it into an integer?
- How do you swap the contents of two variables with a temporary variable?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Predict the output of the program below before you run it.

```python
x = 5
y = x
x = x + 3
x *= 2
print(x, y)
```

<details>
<summary>Answer 1</summary>

The output:

```text
16 5
```

`y = x` sticks the label `y` onto the value 5. After that, `x` moves to 8 and then to 16, while `y` still refers to 5.

</details>

**2.** Decide the data type of each of these values without a computer, then check with `type()` in interactive mode: `7`, `7.0`, `"7"`, `False`, `10 / 2`.

<details>
<summary>Answer 2</summary>

The results:

```python
>>> type(7)
<class 'int'>
>>> type(7.0)
<class 'float'>
>>> type("7")
<class 'str'>
>>> type(False)
<class 'bool'>
>>> type(10 / 2)
<class 'float'>
```

`7.0` is a float because it has a decimal point. `10 / 2` gives `5.0`, because `/` always gives a float.

</details>

**3.** Calculate in your head, then check in interactive mode: `23 // 4`, `23 % 4`, `3 ** 4`, `-2 ** 2`, and `2 + 10 / 5`.

<details>
<summary>Answer 3</summary>

The results:

```python
>>> 23 // 4
5
>>> 23 % 4
3
>>> 3 ** 4
81
>>> -2 ** 2
-4
>>> 2 + 10 / 5
4.0
```

23 = 5 × 4 + 3. In `-2 ** 2`, the power is done first, so -(2²) = -4. In the last line, the division is done first (2.0), and the result is a float.

</details>

**4.** Which of these are valid variable names, and which are valid but better avoided? Explain briefly: `total_price`, `2years`, `first-name`, `_secret`, `Total`, `print`, `student count`.

<details>
<summary>Answer 4</summary>

Valid and good: `total_price`. Valid but better avoided: `_secret` (by convention, an underscore at the front marks a name for internal use), `Total` (the convention is lowercase), and `print` (it hides the built-in function).

Not valid: `2years` (starts with a digit), `first-name` (the `-` sign is read as minus), and `student count` (contains a space).

</details>

### Medium

**5.** Write a program that asks for the unit price and the number of items (both whole numbers), then prints the total. For the sample input `12500` and `4`:

```text
Unit price? 12500
How many items? 4
Total to pay: 50000
```

<details>
<summary>Answer 5</summary>

One possible answer:

```python
unit_price = int(input("Unit price? "))
quantity = int(input("How many items? "))
total = unit_price * quantity
print("Total to pay:", total)
```

The output:

```text
Unit price? 12500
How many items? 4
Total to pay: 50000
```

Both inputs must be converted with `int()` before they are multiplied.

</details>

**6.** Predict the result of each expression, then check: `"3" + "4"`, `"3" * 4`, `int("3") + 4`, `str(3) + str(4)`, and `3 * 4.0`.

<details>
<summary>Answer 6</summary>

The results:

```python
>>> "3" + "4"
'34'
>>> "3" * 4
'3333'
>>> int("3") + 4
7
>>> str(3) + str(4)
'34'
>>> 3 * 4.0
12.0
```

With strings, `+` joins and `*` repeats. The last result is a float because one of the numbers is a float.

</details>

**7.** The program below should print the user's age next year, but it stops with an error. Read the message, explain the cause, then fix it.

```python
age = input("Your age? ")
next_age = age + 1
print("Next year your age will be", next_age)
```

The result of `python3 age.py` with the input `19`:

```text
Your age? 19
Traceback (most recent call last):
  File "/home/alex/learn-python/age.py", line 2, in <module>
    next_age = age + 1
               ~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

<details>
<summary>Answer 7</summary>

`age` holds the string `"19"`, and a string cannot be added to the int 1. Convert the input with `int()`:

```python
age = int(input("Your age? "))
next_age = age + 1
print("Next year your age will be", next_age)
```

The output:

```text
Your age? 19
Next year your age will be 20
```

Another correct way: leave the first line as it is, and write `next_age = int(age) + 1`.

</details>

**8.** Write a program that turns minutes into hours and minutes. For the sample input `135`:

```text
How many minutes? 135
2 hours 15 minutes
```

<details>
<summary>Answer 8</summary>

One possible answer:

```python
total_minutes = int(input("How many minutes? "))
hours = total_minutes // 60
minutes = total_minutes % 60
print(hours, "hours", minutes, "minutes")
```

The output:

```text
How many minutes? 135
2 hours 15 minutes
```

Check the edge cases: 59 minutes becomes 0 hours 59 minutes, and 60 minutes becomes exactly 1 hour 0 minutes.

</details>

### Challenging

**9.** A cashier wants to know how to make up the change from banknotes of Rp50,000, Rp20,000, Rp10,000, Rp5,000, Rp2,000, and Rp1,000, using as few notes as possible.

Assume that all prices are multiples of Rp1,000. Write a program that asks for the price and the amount paid, then prints how many notes of each value to give.

Hint: use `//` for the number of notes and `%` for the change that still has to be given. For the sample input `63000` and `150000`:

```text
Price? 63000
Paid? 150000
Change: 87000
50000: 1
20000: 1
10000: 1
5000: 1
2000: 1
1000: 0
```

<details>
<summary>Answer 9</summary>

One possible answer:

```python
price = int(input("Price? "))
paid = int(input("Paid? "))
remaining = paid - price
print("Change:", remaining)

print("50000:", remaining // 50000)
remaining = remaining % 50000
print("20000:", remaining // 20000)
remaining = remaining % 20000
print("10000:", remaining // 10000)
remaining = remaining % 10000
print("5000:", remaining // 5000)
remaining = remaining % 5000
print("2000:", remaining // 2000)
remaining = remaining % 2000
print("1000:", remaining // 1000)
```

The output:

```text
Price? 63000
Paid? 150000
Change: 87000
50000: 1
20000: 1
10000: 1
5000: 1
2000: 1
1000: 0
```

Each step takes as many of the largest note as possible with `//`, then keeps the remainder with `%`. For 87,000: one 50,000 note (37,000 left), one 20,000 (17,000 left), one 10,000 (7,000 left), one 5,000 (2,000 left), one 2,000 (0 left). The form `remaining %= 50000` is correct too.

</details>

**10.** A room in a boarding house costs Rp850,000 per month, paid in full each month. Write a program that asks for the amount of savings, then prints how many months of rent it can pay for and how much money is left. For the sample input `3000000`:

```text
Savings (Rp)? 3000000
Enough for 3 months, leaving Rp450000
```

<details>
<summary>Answer 10</summary>

One possible answer:

```python
rent = 850000
savings = int(input("Savings (Rp)? "))
months = savings // rent
left = savings % rent
print("Enough for", months, "months, leaving Rp" + str(left))
```

The output:

```text
Savings (Rp)? 3000000
Enough for 3 months, leaving Rp450000
```

3 × 850,000 = 2,550,000, so 450,000 is left. To keep `Rp` right next to the number, the last part is joined with `+` and `str()`.

</details>

**11.** The program below runs without errors, but its result is wrong. For the scores 80, 90, and 70, the average should be 80. Find the mistake and fix it. Why does Python not give an error message?

```python
a = int(input("Score 1? "))
b = int(input("Score 2? "))
c = int(input("Score 3? "))
average = a + b + c / 3
print("Average:", average)
```

```text
Score 1? 80
Score 2? 90
Score 3? 70
Average: 193.33333333333334
```

<details>
<summary>Answer 11</summary>

Only `c` is divided by 3, because division is done before addition: 80 + 90 + 70/3 = 193.33. Add parentheses:

```python
a = int(input("Score 1? "))
b = int(input("Score 2? "))
c = int(input("Score 3? "))
average = (a + b + c) / 3
print("Average:", average)
```

The output:

```text
Score 1? 80
Score 2? 90
Score 3? 70
Average: 80.0
```

Python gives no error because the old code is valid according to the rules of the language. Python does not know what you intended. A mistake like this is called a logic error, and you only discover it if you check the result.

</details>

**12.** A shop sells phones on credit: the down payment is 20% of the price, and the rest is paid in 6 equal installments without interest.

Write a program that asks for the price of the phone, then prints the down payment and the monthly installment in whole rupiah (rounded down with `//`). For the sample input `2400000`:

```text
Phone price? 2400000
Down payment: 480000
Monthly installment: 320000
```

<details>
<summary>Answer 12</summary>

One possible answer:

```python
price = int(input("Phone price? "))
down_payment = price * 20 // 100
installment = (price - down_payment) // 6
print("Down payment:", down_payment)
print("Monthly installment:", installment)
```

The output:

```text
Phone price? 2400000
Down payment: 480000
Monthly installment: 320000
```

20% of 2,400,000 is 480,000, and the remaining 1,920,000 divided by 6 is 320,000. Multiplying first and dividing afterward (`price * 20 // 100`) keeps the result a whole number.

For a price of Rp1,000,000, the installment is 133,333 and Rp2 is left unpaid, something the shop owner has to decide about.

</details>

### Mixed review

**13.** (Chapter 5) Python rejects the program `print("Total:" 5000)` with `SyntaxError: invalid syntax. Perhaps you forgot a comma?` Explain what the message means and write the correct version.

<details>
<summary>Answer 13</summary>

Python suspects that you forgot a comma between two arguments. Without the comma, the string `"Total:"` and the number `5000` stand side by side and do not form valid code. The correct version:

```python
print("Total:", 5000)
```

The output:

```text
Total: 5000
```

</details>

**14.** (Chapter 4) The file `sold.csv` contains the sales data of a small shop without a header line, with the columns date, item, and quantity, for example `2026-12-01,coffee,12`. Write one command line that shows the list of item names without duplicates, in alphabetical order.

<details>
<summary>Answer 14</summary>

The command:

```console
$ cut -d , -f 2 sold.csv | sort | uniq
coffee
sugar
tea
```

`cut -d , -f 2` takes the second column, with a comma as the separator. `sort` sorts the lines so that identical ones are next to each other, then `uniq` removes the duplicates.

Another way: `cut -d , -f 2 sold.csv | sort -u`. The option `-u` (from *unique*) makes `sort` remove identical lines at the same time.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [CS50P Week 0, Functions, Variables](https://cs50.harvard.edu/python/weeks/0/)

---

[← Chapter 5](05-your-first-python-program.md) · [All chapters](README.md) · [Chapter 7 →](07-text-strings.md)
