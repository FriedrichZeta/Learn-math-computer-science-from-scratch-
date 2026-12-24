# Chapter 11. Lists and tuples

[← Chapter 10](10-functions.md) · [All chapters](README.md) · [Chapter 12 →](12-dictionaries-and-sets.md)

> [!NOTE]
> After this chapter, you can store many values at once in a single variable, then add to them, remove from them, search them, and sort them.
>
> You will also be able to process a whole list with a loop and build a new, filtered list in one line of code. Finally, you will use tuples for data that must not change.
>
> **Prerequisites:** Chapters 5 to 10, especially string indexes and slices (Chapter 7), the `for` loop (Chapter 9), and functions with `return` (Chapter 10).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Creating a list](#creating-a-list)
  - [Indexes and slices](#indexes-and-slices)
  - [Lists can be changed](#lists-can-be-changed)
  - [Adding and removing elements](#adding-and-removing-elements)
  - [Searching and counting](#searching-and-counting)
  - [Sorting: sort and sorted](#sorting-sort-and-sorted)
  - [Built-in functions for lists of numbers](#built-in-functions-for-lists-of-numbers)
  - [Looping over a list](#looping-over-a-list)
  - [Building a new list: filtering and mapping](#building-a-new-list-filtering-and-mapping)
  - [List comprehensions](#list-comprehensions)
  - [Nested lists](#nested-lists)
  - [Aliasing: two names, one list](#aliasing-two-names-one-list)
  - [Tuples: sequences that cannot be changed](#tuples-sequences-that-cannot-be-changed)
  - [Unpacking a tuple](#unpacking-a-tuple)
  - [Functions that return two values](#functions-that-return-two-values)
  - [split and join: from string to list and back](#split-and-join-from-string-to-list-and-back)
  - [Summary](#summary)
- [Worked examples](#worked-examples)
  - [Example 1: A shopping list](#example-1-a-shopping-list)
  - [Example 2: Average and highest test score](#example-2-average-and-highest-test-score)
  - [Example 3: Filtering and sorting cheap menu items](#example-3-filtering-and-sorting-cheap-menu-items)
  - [Example 4: A data summary function with the median](#example-4-a-data-summary-function-with-the-median)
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

So far, each of your variables has held just one value: one price, one name, one test score. But real data almost always comes in collections.

A class has 30 test scores, a food stall has dozens of menu items, and a month has 30 expense records. Creating the variables `score1`, `score2`, all the way to `score30` is clearly not practical.

Lists solve that problem. Programmers use them every day to hold rows of data, file names, or the results of calculations. Later, in machine learning, data is also often a row of numbers, for example the height, weight, and age of one person.

In mathematics, a row of numbers like that is called a vector (Chapter 14 of the math module). Special libraries such as NumPy process them faster, but the idea is the same as the lists you learn here.

## Core concepts

### Creating a list

A **list** is a single value that contains a sequence of other values. Each value inside it is called an **element** (or *item*). A list is written with square brackets, and its elements are separated by commas. Type the following example in Python's interactive mode:

```python
>>> shopping = ["rice", "eggs", "oil"]
>>> shopping
['rice', 'eggs', 'oil']
>>> scores = [80, 75, 92, 68]
>>> type(scores)
<class 'list'>
>>> len(scores)
4
>>> empty = []
>>> len(empty)
0
```

Notice that Python shows the strings inside a list with single quotes, even though you typed double quotes. That is only how they are displayed; the contents are the same.

The `len()` function from Chapter 7 also works on lists: it gives the number of elements. The empty list `[]` is valid and is often used as a starting point.

One list may hold a mix of types, for example `["Ani", 17, True]`. Still, it is a good habit to fill a list with data of the same kind, for example all prices or all names. The `list()` function can also turn a string or a `range` into a list:

```python
>>> list("hello")
['h', 'e', 'l', 'l', 'o']
>>> list(range(1, 6))
[1, 2, 3, 4, 5]
```

### Indexes and slices

List indexes work exactly like string indexes in Chapter 7. The first element has index 0, and the last element has index -1.

![Figure 11.1](images/ch11-list-indexes.png)

*Figure 11.1. The shopping list with positive indexes above, negative indexes below, and the slice from index 1 up to but not including index 3.*

```python
>>> shopping = ["rice", "eggs", "oil", "sugar", "coffee"]
>>> shopping[0]
'rice'
>>> shopping[-1]
'coffee'
>>> shopping[1:3]
['eggs', 'oil']
>>> shopping[:2]
['rice', 'eggs']
>>> shopping[::-1]
['coffee', 'sugar', 'oil', 'eggs', 'rice']
>>> shopping[5]
Traceback (most recent call last):
  ...
IndexError: list index out of range
```

A **slice** produces a new list, and its right-hand limit is not included, just as with strings. This list has 5 elements, so its largest index is 4. Asking for `shopping[5]` gives an `IndexError`, which means that the index is beyond the end of the list.

### Lists can be changed

This is the big difference between lists and strings. In Chapter 7 you saw that `s[0] = "x"` on a string gives a `TypeError`, because strings cannot be changed. Lists are the opposite: you may replace their elements. This property is called **mutable** (able to be changed).

```python
>>> shopping = ["rice", "eggs", "oil"]
>>> shopping[1] = "sugar"
>>> shopping
['rice', 'sugar', 'oil']
```

No new list is created. The same list now has different contents.

### Adding and removing elements

Lists have many methods, which are functions attached to a value and called with a dot, like `upper()` on strings in Chapter 7. The difference is that list methods usually change the list itself, directly **in place**, and do not create a new list.

```python
>>> queue = ["Ani", "Budi"]
>>> queue.append("Cici")
>>> queue
['Ani', 'Budi', 'Cici']
>>> queue.insert(0, "Dodi")
>>> queue
['Dodi', 'Ani', 'Budi', 'Cici']
>>> queue.remove("Budi")
>>> queue
['Dodi', 'Ani', 'Cici']
>>> queue.pop()
'Cici'
>>> queue.pop(0)
'Dodi'
>>> queue
['Ani']
```

- `append(x)` puts `x` at the end of the list.
- `insert(i, x)` puts `x` at index `i` and shifts the elements after it to the right.
- `remove(x)` deletes the first element that is equal to `x`.
- `pop()` takes out the last element and returns it. `pop(i)` does the same for index `i`.

Of these four, only `pop` returns a value, so you can store it: `removed = queue.pop(0)`. If the element you want to remove is not there, Python stops with an error:

```python
>>> queue.remove("Eko")
Traceback (most recent call last):
  ...
ValueError: list.remove(x): x not in list
```

### Searching and counting

The `in` operator from Chapter 7 also works on lists. It answers `True` if a value is in the list. The `index` method gives the position of the first occurrence, and `count` counts how many times a value appears.

```python
>>> scores = [80, 75, 92, 75, 68]
>>> 92 in scores
True
>>> 100 not in scores
True
>>> scores.index(75)
1
>>> scores.count(75)
2
>>> scores.index(100)
Traceback (most recent call last):
  ...
ValueError: 100 is not in list
```

Because `index` can fail with an error, check with `in` first if you are not sure the value is there.

### Sorting: sort and sorted

There are two ways to sort. The `sort()` method sorts the list itself in place. The built-in function `sorted()` leaves the original list alone and returns a new, sorted list.

```python
>>> scores = [80, 75, 92, 68]
>>> in_order = sorted(scores)
>>> in_order
[68, 75, 80, 92]
>>> scores
[80, 75, 92, 68]
>>> scores.sort(reverse=True)
>>> scores
[92, 80, 75, 68]
>>> scores.reverse()
>>> scores
[68, 75, 80, 92]
```

The keyword argument `reverse=True` (Chapter 10) flips the order, so it goes from largest to smallest. `sorted()` accepts this argument too, for example `sorted(scores, reverse=True)`.

The `reverse()` method only reverses the elements as they are, without sorting. Strings are sorted by their character codes (Chapter 1), so all uppercase letters come before lowercase letters:

```python
>>> sorted(["budi", "Andi", "cici", "Dodi"])
['Andi', 'Dodi', 'budi', 'cici']
```

There is one trap that people fall into very often. Methods that change a list in place, such as `sort`, `append`, and `reverse`, return `None`. So the following code loses your list:

```python
>>> scores = [80, 75, 92]
>>> scores = scores.sort()
>>> print(scores)
None
```

Pick one: write just `scores.sort()`, or `scores = sorted(scores)`.

### Built-in functions for lists of numbers

The `min()` and `max()` functions from Chapter 10 also accept a list. A new function, `sum()`, adds up all the elements. With these three and `len()`, you can summarize data in one or two lines.

```python
>>> scores = [80, 75, 92, 68]
>>> sum(scores)
315
>>> max(scores), min(scores)
(92, 68)
>>> sum(scores) / len(scores)
78.75
```

The average is the sum divided by the number of values.

> [!WARNING]
> Be careful with an empty list: `max([])` gives a `ValueError`, and `sum([]) / len([])` gives a `ZeroDivisionError` because it divides by zero. The line `max(scores), min(scores)` shows two values in round parentheses. That is a tuple, which we will discuss shortly.

### Looping over a list

In Chapter 9, `for` went over a `range()` and over the letters of a string. `for` also goes over the elements of a list, one by one from the front.

```python
>>> shopping = ["rice", "eggs", "oil"]
>>> for item in shopping:
...     print("Buy", item)
...
Buy rice
Buy eggs
Buy oil
```

Often you need a running number as well. The **`enumerate`** function (to enumerate means to number things one by one) gives a pair, a number and an element, on every pass. The argument `start=1` makes the numbering start at 1 instead of 0.

```python
>>> for number, item in enumerate(shopping, start=1):
...     print(f"{number}. {item}")
...
1. rice
2. eggs
3. oil
```

There are two names between `for` and `in`: `number` and `item`. Python unpacks each pair into those two names. How this works is explained in the section on tuples below. The **`zip`** function works like a zipper: it pairs up the elements of two lists that run side by side.

```python
>>> names = ["Ani", "Budi", "Cici"]
>>> scores = [85, 70, 92]
>>> for n, s in zip(names, scores):
...     print(f"{n}: {s}")
...
Ani: 85
Budi: 70
Cici: 92
```

### Building a new list: filtering and mapping

The accumulator pattern from Chapter 9 works for lists too. Start with an empty list, then `append` inside the loop. The two most common forms are filtering and mapping.

**Filtering** means taking only the elements that meet a condition. Example: taking the prices below Rp20,000 (Rp is the Indonesian rupiah).

```python
>>> prices = [18000, 25000, 5000, 32000, 15000]
>>> cheap = []
>>> for p in prices:
...     if p < 20000:
...         cheap.append(p)
...
>>> cheap
[18000, 5000, 15000]
```

**Mapping** means turning each element into a new value. Example: raising every price by Rp2,000.

```python
>>> new_prices = []
>>> for p in prices:
...     new_prices.append(p + 2000)
...
>>> new_prices
[20000, 27000, 7000, 34000, 17000]
```

Neither pattern changes the `prices` list. The result is a new list with a new name.

### List comprehensions

The filtering and mapping patterns are used so often that Python offers a short form for them. This form is called a **list comprehension**. Each of the two examples above can be written in one line:

```python
>>> prices = [18000, 25000, 5000, 32000, 15000]
>>> [p for p in prices if p < 20000]
[18000, 5000, 15000]
>>> [p + 2000 for p in prices]
[20000, 27000, 7000, 34000, 17000]
>>> [p + 2000 for p in prices if p < 20000]
[20000, 7000, 17000]
```

Read it from the middle: "for each `p` in `prices`, if `p < 20000`, take `p`". The leftmost part says which value goes into the new list. The `if` part is optional. Use a comprehension for short, simple loops.

When the contents start to get complicated, an ordinary loop is easier to read.

### Nested lists

The elements of a list may themselves be lists. The result is like a table: the outer list contains rows, and each row contains columns. The following example stores the scores of three students in three subjects.

```python
>>> table = [
...     [80, 75, 90],
...     [65, 88, 70],
...     [92, 81, 77],
... ]
>>> table[1]
[65, 88, 70]
>>> table[1][2]
70
>>> for row in table:
...     print(sum(row))
...
245
223
250
```

Read `table[1][2]` from the left: take the row with index 1, then from that row take the element with index 2. For more complex data, Chapter 12 will give you a clearer way.

### Aliasing: two names, one list

In Chapter 6, a variable was described as a label that points to a value. That picture now becomes very important.

The statement `b = a` does not copy the list. It only attaches a second label to the same list. This situation is called **aliasing** (one thing with two names).

```python
>>> a = [1, 2, 3]
>>> b = a
>>> b.append(4)
>>> a
[1, 2, 3, 4]
```

You made the change through `b`, but `a` changed too, because both point to the same list. When you really need a copy, use `a.copy()` or the full slice `a[:]`.

![Figure 11.2](images/ch11-aliasing.png)

*Figure 11.2. Left: b = a makes two names point to one list. Right: b = a.copy() makes a second, separate list.*

```python
>>> a = [1, 2, 3]
>>> c = a.copy()
>>> d = a[:]
>>> c.append(4)
>>> a, c, d
([1, 2, 3], [1, 2, 3, 4], [1, 2, 3])
```

The same thing happens when you pass a list to a function. The function's parameter points to the same list as its argument. So a function that calls `append` on its parameter also changes the caller's list.

```python
>>> def add_tax(items):
...     items.append("tax")
...
>>> bill = ["rice", "iced tea"]
>>> add_tax(bill)
>>> bill
['rice', 'iced tea', 'tax']
```

Sometimes this is exactly what you want. Often, though, it is a surprise. A function whose only job is to calculate something should not change the list it receives.

### Tuples: sequences that cannot be changed

A **tuple** is a sequence of values like a list, but it cannot be changed (it is *immutable*). A tuple is written with round parentheses. Indexes, slices, `len`, `in`, and `for` work the same way as for lists.

```python
>>> point = (3, 5)
>>> point[0]
3
>>> type(point)
<class 'tuple'>
>>> point[0] = 10
Traceback (most recent call last):
  ...
TypeError: 'tuple' object does not support item assignment
```

The error message means that you cannot assign a new value to an element of a tuple. Tuples also have no `append` or `remove`. So what are they for?

Tuples suit data that belongs together as one package and should not change, for example a coordinate `(x, y)` or the pair `("Iced tea", 5000)`.

One small note: a tuple with a single element is written with a comma, `(5,)`, because `(5)` is just the number 5 inside parentheses.

### Unpacking a tuple

**Unpacking** means splitting the contents of a tuple into several variables at once. The number of names on the left must equal the number of elements.

```python
>>> point = (3, 5)
>>> x, y = point
>>> x
3
>>> y
5
>>> menu = ("Chicken noodles", 15000)
>>> name, price = menu
>>> print(f"{name} costs {price}")
Chicken noodles costs 15000
```

This is what happens in `for number, item in enumerate(...)`. On every pass, `enumerate` gives a tuple `(number, element)`, and `for` unpacks it. Python also creates a tuple when you write several values separated by commas without parentheses.

Now you can understand the short way to swap two variables that Chapter 6 promised, namely `a, b = b, a`.

The right side `b, a` is evaluated first into the tuple `(2, 1)`, and then that tuple is unpacked into `a` and `b`. You no longer need a temporary variable.

```python
>>> a = 1
>>> b = 2
>>> a, b = b, a
>>> a, b
(2, 1)
```

### Functions that return two values

Every `return` hands back just one value. But that value may be a tuple, so it feels like returning two values. The caller then unpacks it.

```python
>>> def smallest_largest(numbers):
...     return min(numbers), max(numbers)
...
>>> result = smallest_largest([7, 2, 9, 4])
>>> result
(2, 9)
>>> smallest, largest = smallest_largest([7, 2, 9, 4])
>>> largest - smallest
7
```

### split and join: from string to list and back

In Chapter 7 you already used `split()` and `join()`. Now you know the name of the result: `split()` cuts a string into a **list** of strings. `join()` is the reverse: it connects a list of strings into one string with a separator of your choice.

```python
>>> text = "rice eggs oil"
>>> text.split()
['rice', 'eggs', 'oil']
>>> "08:30".split(":")
['08', '30']
>>> ", ".join(["rice", "eggs", "oil"])
'rice, eggs, oil'
```

Combining `split()` with a list comprehension is very useful for reading many numbers from one line of `input()`. Remember, `split()` produces strings, so each piece must be converted with `int()`:

```python
>>> text = "80 75 92"
>>> [int(x) for x in text.split()]
[80, 75, 92]
```

### Summary

| Operation | Meaning | Changes the list? |
|---|---|---|
| `a.append(x)` | add `x` at the end | yes |
| `a.insert(i, x)` | insert `x` at index `i` | yes |
| `a.remove(x)` | remove the first `x` | yes |
| `a.pop()`, `a.pop(i)` | take out an element | yes, and returns the element |
| `a.sort()`, `a.reverse()` | sort, reverse | yes, returns `None` |
| `a.index(x)`, `a.count(x)` | position, number of occurrences | no |
| `sorted(a)` | a new, sorted list | no |
| `len`, `sum`, `min`, `max` | count, sum, smallest, largest | no |
| `a.copy()`, `a[:]` | a copy | no |

## Worked examples

### Example 1: A shopping list

**Problem.** Write a program that asks for item names one at a time. The user presses Enter without typing anything to finish. An item that is already there must not go in twice. At the end, print a numbered list.

**Plan.** Start with an empty list. Repeat with `while True` (Chapter 9). Read an item, then `break` if it is empty. If the item is already `in` the list, tell the user. If not, `append` it. After the loop, print with `enumerate`.

```python
shopping = []
print("Type the items one at a time. Just press Enter to finish.")

while True:
    item = input("Item: ").strip()
    if item == "":
        break
    if item in shopping:
        print(f"{item} is already on the list.")
    else:
        shopping.append(item)

print()
print(f"Shopping list ({len(shopping)} items):")
for number, item in enumerate(shopping, start=1):
    print(f"{number}. {item}")
```

The output:

```text
Type the items one at a time. Just press Enter to finish.
Item: rice
Item: eggs
Item: rice
rice is already on the list.
Item: cooking oil
Item: 

Shopping list (3 items):
1. rice
2. eggs
3. cooking oil
```

**Explanation.** `strip()` removes spaces at the start and end, so input that contains only spaces also counts as empty. The line `print()` with no argument prints a blank line as a separator.

**Checking.** Try pressing Enter right at the start. The program should print `Shopping list (0 items):` without an error. Also try typing `Rice` with a capital letter. The program treats it as different from `rice`. Think about how to fix this with `lower()` from Chapter 7.

### Example 2: Average and highest test score

**Problem.** A teacher types all the test scores on one line, separated by spaces. The program prints the number of students, the average, the highest score, the lowest score, and the scores that are above average.

**Plan.** Read one line, `split()` it, then convert each piece with `int()` in a comprehension. Compute the average as `sum` divided by `len`. Filter the scores that are greater than the average.

```python
text = input("Test scores (separate them with spaces): ")
scores = [int(x) for x in text.split()]

average = sum(scores) / len(scores)
print(f"Students : {len(scores)}")
print(f"Average  : {average:.1f}")
print(f"Highest  : {max(scores)}")
print(f"Lowest   : {min(scores)}")

above = [s for s in scores if s > average]
print(f"Above average: {len(above)} students, with scores {above}")
```

The output:

```text
Test scores (separate them with spaces): 78 92 65 88 70 85
Students : 6
Average  : 79.7
Highest  : 92
Lowest   : 65
Above average: 3 students, with scores [92, 88, 85]
```

**Explanation.** The sum is 478, and 478 divided by 6 is 79.666..., which `:.1f` rounds to 79.7.

**Checking.** Work out the average with a calculator for other input, for example `50 100` (average 75.0, one student above average).

Edge case: if the teacher presses Enter without any numbers, the list is empty and the program stops with a `ZeroDivisionError`. You can prevent this with `if len(scores) == 0:` before the calculation.

### Example 3: Filtering and sorting cheap menu items

**Problem.** A food stall stores its menu as a list of tuples `(name, price)`. Print the menu items that cost less than Rp20,000, sorted from the cheapest, with prices in rupiah format.

**Plan.** Go through the menu with `for name, price in menu`. Store the cheap ones as tuples `(price, name)`. The price goes first on purpose, because `sort()` sorts tuples by their first element first. Format the numbers with `{price:,}`, as in Chapter 7.

```python
menu = [
    ("Fried rice", 18000),
    ("Chicken noodles", 15000),
    ("Chicken satay", 25000),
    ("Iced tea", 5000),
    ("Grilled chicken", 27000),
    ("Vegetable salad", 16000),
]
limit = 20000

cheap = []
for name, price in menu:
    if price < limit:
        cheap.append((price, name))
cheap.sort()

print(f"Menu items under Rp{limit:,}:")
for price, name in cheap:
    print(f"- {name}: Rp{price:,}")
```

The output:

```text
Menu items under Rp20,000:
- Iced tea: Rp5,000
- Chicken noodles: Rp15,000
- Vegetable salad: Rp16,000
- Fried rice: Rp18,000
```

**Explanation.** Notice the double parentheses in `cheap.append((price, name))`. The outer pair belongs to `append`, and the inner pair creates a tuple. If two menu items have the same price, `sort()` compares the second element, the name, so the order is still neat.

**Checking.** Change `limit` to `5000`. No menu item is cheaper than Rp5,000, so only the heading is printed. Change it to `30000`, and all six menu items should appear.

### Example 4: A data summary function with the median

**Problem.** Write a function that takes a list of numbers and returns the smallest value, the largest value, the average, and the median. The **median** is the middle value after the data is sorted.

If the number of values is even, the median is the average of the two middle values. The original list must not change.

**Plan.** Split the task into two functions (Chapter 10). The function `median` uses `sorted()`, not `sort()`, so that the original list is safe. The middle index is `n // 2`. The function `summary` returns four values as one tuple.

```python
def median(numbers):
    """Return the middle value of a non-empty list of numbers."""
    in_order = sorted(numbers)
    n = len(in_order)
    middle = n // 2
    if n % 2 == 1:
        return in_order[middle]
    return (in_order[middle - 1] + in_order[middle]) / 2


def summary(numbers):
    """Return (smallest, largest, average, median)."""
    average = sum(numbers) / len(numbers)
    return min(numbers), max(numbers), average, median(numbers)


study_hours = [2, 5, 1, 3, 4, 3, 2]
smallest, largest, average, middle = summary(study_hours)
print(f"Smallest {smallest}, largest {largest}")
print(f"Average {average:.2f}, median {middle}")
print(study_hours)
print(median([4, 1, 3, 2]))
```

The output:

```text
Smallest 1, largest 5
Average 2.86, median 3
[2, 5, 1, 3, 4, 3, 2]
2.5
```

**Explanation.** For seven values, `sorted` gives `[1, 2, 2, 3, 3, 4, 5]`, and the middle index is `7 // 2 = 3`, which holds the number 3.

For four values, the order is `[1, 2, 3, 4]`. The two middle values have indexes 1 and 2, so the median is `(2 + 3) / 2 = 2.5`.

**Checking.** The third line of output proves that the original list was not reordered. A list with one number, for example `[7]`, should give a median of 7. Also test a list whose values are all the same.

## Partially worked examples

Fill in each `___`, run the program, then open the answer below the example.

### Example A

This program filters the passing scores (75 and up), then does the same thing with a list comprehension. Expected output: `Passed: 4 of 6 students`, then `[82, 75, 90, 77]` twice.

```python
scores = [82, 64, 75, 90, 58, 77]

passed = []
for s in scores:
    if s ___ 75:
        passed.___(s)
print(f"Passed: {len(passed)} of {___} students")
print(passed)

passed_short = [s for s in scores ___ s >= 75]
print(passed_short)
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `>=`; `append`; `len(scores)`; `if`. The complete program:

```python
scores = [82, 64, 75, 90, 58, 77]

passed = []
for s in scores:
    if s >= 75:
        passed.append(s)
print(f"Passed: {len(passed)} of {len(scores)} students")
print(passed)

passed_short = [s for s in scores if s >= 75]
print(passed_short)
```

```text
Passed: 4 of 6 students
[82, 75, 90, 77]
[82, 75, 90, 77]
```

</details>

### Example B

This function counts how many numbers are even and how many are odd, then returns both counts as a tuple. Expected output: `Even: 3, odd: 4`.

```python
def count_even_odd(numbers):
    even = 0
    odd = 0
    for x in numbers:
        if x % 2 == 0:
            even += 1
        else:
            odd += 1
    return ___, ___


even_count, ___ = count_even_odd([3, 8, 10, 7, 5, 6, 1])
print(f"Even: {even_count}, odd: {odd_count}")
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `even`; `odd`; `odd_count`. The complete program:

```python
def count_even_odd(numbers):
    even = 0
    odd = 0
    for x in numbers:
        if x % 2 == 0:
            even += 1
        else:
            odd += 1
    return even, odd


even_count, odd_count = count_even_odd([3, 8, 10, 7, 5, 6, 1])
print(f"Even: {even_count}, odd: {odd_count}")
```

```text
Even: 3, odd: 4
```

</details>

## Common mistakes

**Storing the result of `sort()`.**

The code `scores = scores.sort()` makes `scores` equal to `None`, because `sort()` changes the list in place and returns `None`. The error only shows up on the next line, which makes it confusing:

```python
scores = [80, 75, 92]
scores = scores.sort()
scores.append(60)
```

```text
Traceback (most recent call last):
  ...
AttributeError: 'NoneType' object has no attribute 'append'
```

The last line means "the object `None` has no `append` method". When you see `'NoneType'` in an error message, look for a variable that received `None` by accident. The correct way: write just `scores.sort()`, or `scores = sorted(scores)`.

**An index one past the end.**

A list with 3 elements has indexes 0, 1, and 2. Writing `items[len(items)]` for the last element gives `IndexError: list index out of range`. The correct way: `items[-1]` or `items[len(items) - 1]`. This mistake is a close relative of the off-by-one error in Chapter 9.

**Thinking that `b = a` makes a copy.**

After `b = a`, changing `b` also changes `a`, because both are one list. If you need a separate copy, write `b = a.copy()` or `b = a[:]`.

**Removing an element that is not there.**

`shopping.remove("coffee")` when there is no coffee in the list gives `ValueError: list.remove(x): x not in list`. Check first: `if "coffee" in shopping: shopping.remove("coffee")`.

**Joining numbers with `join`.**

`join` only accepts a list of strings:

```python
>>> " + ".join([5000, 3000])
Traceback (most recent call last):
  ...
TypeError: sequence item 0: expected str instance, int found
```

The message means "element 0 should have been a str, but an int was found". Convert each number to a string first:

```python
>>> " + ".join([str(p) for p in [5000, 3000]])
'5000 + 3000'
```

**Removing elements while looping over the same list.**

This code is meant to remove every price above Rp20,000, but one price slips through with no error message at all:

```python
>>> prices = [5000, 25000, 30000, 15000]
>>> for p in prices:
...     if p > 20000:
...         prices.remove(p)
...
>>> prices
[5000, 30000, 15000]
```

When 25000 is removed, 30000 shifts into the position that the loop has just passed, so it is never checked. This is a **logic error**: the program runs, but the result is wrong.

The correct way: build a new list by filtering, `prices = [p for p in prices if p <= 20000]`.

## Recall check

Write your answers without looking, and only then check them against the earlier parts of this chapter.

- What does "lists are mutable" mean, and how does this differ from strings and tuples?
- What is the difference between `append`, `insert`, `remove`, and `pop`? Which one returns the element it removes?
- What is the difference between `scores.sort()` and `sorted(scores)`? What do you get if you store the result of `scores.sort()` in a variable?
- After `b = a`, why does changing `b` also change `a`? Name two ways to make a copy.
- Write the general form of a list comprehension that filters, then read it aloud as a sentence.
- What is tuple unpacking? Give an example of a function that returns two values.

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Predict the output of the following program before you run it.

```python
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
print(days[1])
print(days[-2])
print(days[1:3])
print(len(days[::2]))
```

<details>
<summary>Answer 1</summary>

The output:

```text
Tuesday
Thursday
['Tuesday', 'Wednesday']
3
```

Index -2 is the second element from the end. The slice `[1:3]` takes indexes 1 and 2. The slice `[::2]` takes Monday, Wednesday, and Friday, so its length is 3.

</details>

**2.** Given `numbers = [4, 8, 15, 16, 23, 42]`, write one expression for each of these:

(a) the last element, using a negative index,  
(b) the first three elements,  
(c) the sum of all elements,  
(d) a list in reverse order, without changing `numbers`.

<details>
<summary>Answer 2</summary>

The answers:

```python
>>> numbers = [4, 8, 15, 16, 23, 42]
>>> numbers[-1]
42
>>> numbers[:3]
[4, 8, 15]
>>> sum(numbers)
108
>>> numbers[::-1]
[42, 23, 16, 15, 8, 4]
>>> numbers
[4, 8, 15, 16, 23, 42]
```

For (d), `sorted(numbers, reverse=True)` gives the same result here, because `numbers` happens to be sorted already. But `numbers.reverse()` is wrong, because it changes `numbers`.

</details>

**3.** Predict the output of the following program. Trace the contents of `queue` after each line.

```python
queue = ["Ani", "Budi"]
queue.append("Cici")
queue.insert(0, "Dodi")
removed = queue.pop(1)
print(removed)
print(queue)
queue.remove("Cici")
print(queue, len(queue))
```

<details>
<summary>Answer 3</summary>

The output:

```text
Ani
['Dodi', 'Budi', 'Cici']
['Dodi', 'Budi'] 2
```

After `insert`, the contents are `['Dodi', 'Ani', 'Budi', 'Cici']`. `pop(1)` takes out `'Ani'` at index 1.

</details>

**4.** Explain in your own words the difference between `scores.sort()` and `sorted(scores)`. Then explain why, after `in_order = scores.sort()`, the variable `in_order` contains `None`.

<details>
<summary>Answer 4</summary>

`scores.sort()` sorts the list `scores` itself and returns `None`. `sorted(scores)` does not change `scores`, but returns a new, sorted list. Because `sort()` always returns `None`, `in_order = scores.sort()` stores `None` in `in_order`, even though `scores` is now sorted.

```python
>>> scores = [3, 1, 2]
>>> in_order = scores.sort()
>>> print(in_order)
None
>>> scores
[1, 2, 3]
```

</details>

### Medium

**5.** Write a function `sum_even(numbers)` that returns the sum of all the even numbers in a list. Example: `sum_even([1, 2, 3, 4])` gives `6`, and `sum_even([])` gives `0`.

<details>
<summary>Answer 5</summary>

One possible answer:

```python
def sum_even(numbers):
    """Return the sum of the even numbers in the list numbers."""
    total = 0
    for x in numbers:
        if x % 2 == 0:
            total += x
    return total
```

Another correct way: `return sum([x for x in numbers if x % 2 == 0])`.

</details>

**6.** Rewrite the two loops below as list comprehensions, one line each.

```python
numbers = [1, 2, 3]
words = ["milk", "tea", "soda", "chocolate"]

squares = []
for x in numbers:
    squares.append(x * x)

long_words = []
for w in words:
    if len(w) > 4:
        long_words.append(w)
```

<details>
<summary>Answer 6</summary>

`squares = [x * x for x in numbers]` and `long_words = [w for w in words if len(w) > 4]`. Check them with the data from the problem:

```python
>>> numbers = [1, 2, 3]
>>> words = ["milk", "tea", "soda", "chocolate"]
>>> [x * x for x in numbers]
[1, 4, 9]
>>> [w for w in words if len(w) > 4]
['chocolate']
```

</details>

**7.** Predict the output of the following program. First draw the labels and lists on paper, as in Figure 11.2.

```python
a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
c.append(5)
print(a)
print(b)
print(c)
```

<details>
<summary>Answer 7</summary>

The output:

```text
[1, 2, 3, 4]
[1, 2, 3, 4]
[1, 2, 3, 5]
```

`a` and `b` are one list, so the `4` is visible through both. `c` is a copy, so only `c` gets the `5`.

</details>

**8.** Write a function `find_range(numbers)` that returns the tuple `(smallest, largest)` for a non-empty list, **without** using `min` and `max`. Use the accumulator pattern from Chapter 9. Example: `find_range([7, 2, 9, 4])` gives `(2, 9)`.

<details>
<summary>Answer 8</summary>

One possible answer:

```python
def find_range(numbers):
    """Return (smallest, largest) for a non-empty list."""
    smallest = numbers[0]
    largest = numbers[0]
    for x in numbers:
        if x < smallest:
            smallest = x
        if x > largest:
            largest = x
    return smallest, largest
```

The starting values come from the first element, not from 0. With a starting value of 0, a list of only negative numbers would give a wrong result.

</details>

### Challenging

**9.** Write a program that reads daily running distances (km) on one line, separated by spaces. Print the total, the average, and the number of the day with the longest run. Example input and output:

```text
Running distances (km): 3.5 5 2.5 6 4
Total   : 21.0 km
Average : 4.2 km
Longest : day 4 (6.0 km)
```

<details>
<summary>Answer 9</summary>

One possible answer:

```python
text = input("Running distances (km): ")
distances = [float(x) for x in text.split()]

total = sum(distances)
longest = max(distances)
day = distances.index(longest) + 1

print(f"Total   : {total} km")
print(f"Average : {total / len(distances)} km")
print(f"Longest : day {day} ({longest} km)")
```

```text
Running distances (km): 3.5 5 2.5 6 4
Total   : 21.0 km
Average : 4.2 km
Longest : day 4 (6.0 km)
```

Indexes start at 0, so the day number is the index plus 1. If two days tie for the longest distance, `index` gives the first one. For other input, the average can have many decimal digits, so `{total / len(distances):.1f}` is a neater choice.

</details>

**10.** The following program is supposed to print every item, numbered 1 to 4, and then `Total: 48500`. Its output turns out to be wrong. Run it, find the two bugs, then fix them.

```python
shopping = [12000, 8500, 23000, 5000]
for i in range(1, len(shopping)):
    total = 0
    total += shopping[i]
    print(f"Item {i}: {shopping[i]}")
print("Total:", total)
```

<details>
<summary>Answer 10</summary>

First bug: `range(1, len(shopping))` starts at index 1, so the first item is skipped. Second bug: `total = 0` is inside the loop, so the total is reset on every pass. The correct program:

```python
shopping = [12000, 8500, 23000, 5000]
total = 0
for number, price in enumerate(shopping, start=1):
    total += price
    print(f"Item {number}: {price}")
print("Total:", total)
```

```text
Item 1: 12000
Item 2: 8500
Item 3: 23000
Item 4: 5000
Total: 48500
```

The faulty program prints three items and `Total: 5000`, because only the last pass is left in `total`.

</details>

**11.** A small shop stores a shopping cart as a list of tuples `(name, price, quantity)`. Write a function `shopping_total(cart)` that returns the amount to pay.

If the total before the discount is Rp100,000 or more, give a 10% discount, computed as `total // 10`. Example: `shopping_total([("rice", 60000, 2)])` gives `108000`, and an empty cart gives `0`.

<details>
<summary>Answer 11</summary>

One possible answer:

```python
def shopping_total(cart):
    """Amount to pay; 10% off if the total is Rp100,000 or more."""
    total = 0
    for name, price, quantity in cart:
        total += price * quantity
    if total >= 100000:
        total -= total // 10
    return total
```

Each tuple is unpacked right in the `for` line. Notice the `>=`: exactly Rp100,000 also gets the discount.

</details>

**12.** Write a function `remove_duplicates(items)` that returns a **new** list without repeated elements, keeping the order of first appearance. The original list must not change. Example: `remove_duplicates([3, 1, 3, 2, 1])` gives `[3, 1, 2]`.

<details>
<summary>Answer 12</summary>

One possible answer:

```python
def remove_duplicates(items):
    """Return a new list without repeated elements, in the same order."""
    result = []
    for x in items:
        if x not in result:
            result.append(x)
    return result
```

This function only reads `items` and writes to `result`, so the original list is safe. Chapter 12 will introduce sets, which can remove duplicates faster but do not keep the order.

</details>

### Mixed review

**13.** (Chapter 7) Predict the output of the following program.

```python
word = "Programmer"
print(word[0:4].upper())
print(word.count("r"))
print(word[::-1][:3])
```

<details>
<summary>Answer 13</summary>

The output:

```text
PROG
3
rem
```

`word[0:4]` is `"Prog"`. The letter `r` appears three times. The word reversed is `"remmargorP"`, and its first three letters are `"rem"`.

</details>

**14.** (Chapter 10) Write a function `discounted_price(price, percent=10)` that returns the price after a discount, computed as `price - price * percent // 100`. The default discount is 10 percent. Example: `discounted_price(50000)` gives `45000`, and `discounted_price(50000, percent=25)` gives `37500`.

<details>
<summary>Answer 14</summary>

One possible answer:

```python
def discounted_price(price, percent=10):
    """Return the price after a discount of percent (default 10)."""
    return price - price * percent // 100
```

Because `percent` has a default value, the caller may leave it out. The order of operations: `price * percent` is computed first, and the result is then integer-divided by 100.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [CS50P Week 2, Loops (the part about lists)](https://cs50.harvard.edu/python/weeks/2/)
- [Official Python tutorial, 5.1 More on Lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)

---

[← Chapter 10](10-functions.md) · [All chapters](README.md) · [Chapter 12 →](12-dictionaries-and-sets.md)
