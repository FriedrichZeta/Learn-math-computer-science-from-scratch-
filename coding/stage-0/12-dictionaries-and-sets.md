# Chapter 12. Dictionaries and sets

[← Chapter 11](11-lists-and-tuples.md) · [All chapters](README.md) · [Chapter 13 →](13-errors-exceptions-and-testing.md)

> [!NOTE]
> After this chapter, you can store data as pairs of keys and values, for example menu items and their prices, then look them up, change them, and loop over them.
>
> You will also master two patterns that are used all the time: counting frequencies and grouping. Finally, you will use sets to remove duplicates and to compare two collections of data.
>
> **Prerequisites:** Chapters 5 to 11, especially lists, tuples, and tuple unpacking (Chapter 11).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [From two lists to one dictionary](#from-two-lists-to-one-dictionary)
  - [Creating a dictionary and looking up values](#creating-a-dictionary-and-looking-up-values)
  - [get: looking up with a default value](#get-looking-up-with-a-default-value)
  - [Adding, changing, and deleting](#adding-changing-and-deleting)
  - [Checking for a key with in](#checking-for-a-key-with-in)
  - [keys, values, items, and loops](#keys-values-items-and-loops)
  - [What can be used as a key?](#what-can-be-used-as-a-key)
  - [The frequency counting pattern](#the-frequency-counting-pattern)
  - [The grouping pattern](#the-grouping-pattern)
  - [Nested data](#nested-data)
  - [Sets: collections of unique values](#sets-collections-of-unique-values)
  - [Set operations](#set-operations)
  - [Choosing a data structure](#choosing-a-data-structure)
- [Worked examples](#worked-examples)
  - [Example 1: A food stall cash register](#example-1-a-food-stall-cash-register)
  - [Example 2: Counting the words in a sentence](#example-2-counting-the-words-in-a-sentence)
  - [Example 3: Customers who came two days in a row](#example-3-customers-who-came-two-days-in-a-row)
  - [Example 4: Grouping students by class](#example-4-grouping-students-by-class)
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

A list stores data by position. To find the price of "chicken noodles" in a list, you have to go through it from the front until you find it. But in the real world we often look things up by name: a price by menu item, a phone number by customer name, a score by student name.

Dictionaries are made for exactly that, and looking something up is fast even with thousands of entries.

Dictionaries are everywhere in a programmer's work. Data from the internet in JSON format (a common text format for exchanging data), program settings, and counts per category almost always take the form of a dictionary.

In machine learning, you will use them to count how many times each word appears in a text, or to store the settings of a model.

Sets are used less often, but they are very handy for questions such as "who is on both of these lists?".

## Core concepts

### From two lists to one dictionary

Imagine that you store a food stall's menu in two parallel lists:

```python
>>> menu_names = ["fried rice", "chicken noodles", "iced tea"]
>>> menu_prices = [18000, 15000, 5000]
>>> i = menu_names.index("chicken noodles")
>>> menu_prices[i]
15000
```

This works, but it is fragile. If you change one list and forget to change the other, the pairs shift and the prices are wrong. It is more natural to store each name together with its price. That is what a dictionary does.

### Creating a dictionary and looking up values

A **dictionary** (called `dict` in Python) is a collection of pairs, each with a **key** and a **value**. It works like a language dictionary: you look up a word (the key) to get its meaning (the value).

A dictionary is written with curly braces. Each pair is written `key: value`, and the pairs are separated by commas.

```python
>>> menu = {"fried rice": 18000, "chicken noodles": 15000, "iced tea": 5000}
>>> menu["chicken noodles"]
15000
>>> len(menu)
3
>>> type(menu)
<class 'dict'>
>>> menu["soup"]
Traceback (most recent call last):
  ...
KeyError: 'soup'
```

To get a value, write its key inside square brackets. This looks like a list index, but you write a key, not a position number. `len()` counts the pairs. If the key does not exist, Python stops with a `KeyError`, and the message names the key you asked for.

![Figure 12.1](images/ch12-dictionary-table.png)

*Figure 12.1. The menu dictionary as a two-column table, with keys on the left and values on the right, and the pair for the key "chicken noodles" highlighted.*

### get: looking up with a default value

The `get` method looks up a value without the risk of a `KeyError`. If the key does not exist, `get` returns `None`, or a default value that you give as the second argument.

```python
>>> menu = {"fried rice": 18000, "chicken noodles": 15000, "iced tea": 5000}
>>> menu.get("iced tea")
5000
>>> print(menu.get("soup"))
None
>>> menu.get("soup", 0)
0
```

Use `menu[k]` when the key is certain to exist, and when a missing key really is a sign of a mistake. Use `menu.get(k, default)` when it is fine for the key to be missing.

### Adding, changing, and deleting

Dictionaries can be changed (they are mutable), like lists. Assigning to a key that does not exist yet adds a new pair. Assigning to a key that already exists replaces its value. The keys inside one dictionary are always unique.

```python
>>> menu = {"fried rice": 18000, "chicken noodles": 15000, "iced tea": 5000}
>>> menu["crackers"] = 2000
>>> menu["iced tea"] = 6000
>>> menu
{'fried rice': 18000, 'chicken noodles': 15000, 'iced tea': 6000, 'crackers': 2000}
>>> del menu["crackers"]
>>> price = menu.pop("chicken noodles")
>>> price
15000
>>> menu
{'fried rice': 18000, 'iced tea': 6000}
```

- `d[k] = v` adds a new pair, or replaces the value if `k` already exists.
- `del d[k]` (short for *delete*) removes the pair with key `k`.
- `d.pop(k)` removes the pair and returns its value, just like `pop` on a list.

Both `del` and `pop` give a `KeyError` if the key does not exist. As with lists, `b = a` on a dictionary makes two names for one dictionary. Use `a.copy()` when you need a copy.

### Checking for a key with in

On a dictionary, the `in` operator checks the **keys**, not the values.

```python
>>> menu = {"fried rice": 18000, "iced tea": 5000}
>>> "iced tea" in menu
True
>>> "soup" not in menu
True
>>> 5000 in menu
False
>>> 5000 in menu.values()
True
```

A safe pattern is to check with `in` first, and only then look up with square brackets: `if name in menu: print(menu[name])`.

### keys, values, items, and loops

The `keys()` method gives all the keys, `values()` all the values, and `items()` all the pairs as tuples. They look a little strange when displayed, but you can turn them into lists with `list()`.

```python
>>> menu = {"fried rice": 18000, "chicken noodles": 15000, "iced tea": 5000}
>>> menu.keys()
dict_keys(['fried rice', 'chicken noodles', 'iced tea'])
>>> list(menu.values())
[18000, 15000, 5000]
>>> sum(menu.values())
38000
>>> list(menu.items())
[('fried rice', 18000), ('chicken noodles', 15000), ('iced tea', 5000)]
```

A `for` loop directly over a dictionary goes over its keys. To get the key and the value together, use `items()` and unpack each tuple, as you did with `enumerate` in Chapter 11.

```python
>>> for name in menu:
...     print(name)
...
fried rice
chicken noodles
iced tea
>>> for name, price in menu.items():
...     print(f"{name}: Rp{price:,}")
...
fried rice: Rp18,000
chicken noodles: Rp15,000
iced tea: Rp5,000
```

(Rp is the Indonesian rupiah.) Notice the order. Since Python 3.7, a dictionary keeps **insertion** order: pairs that were put in first come out first. So the output above is always the same on your computer.

### What can be used as a key?

The values in a dictionary can be anything: numbers, strings, lists, even other dictionaries. Keys are more limited. A key must be **hashable**.

Put simply, Python turns the key into a number that tells it where to look, so that lookups are fast. That is why a key must be a value that cannot change, such as a `str`, an `int`, a `float`, or a tuple.

```python
>>> distances = {("Bandung", "Jakarta"): 150, ("Bandung", "Garut"): 63}
>>> distances[("Bandung", "Garut")]
63
>>> shelf = {}
>>> shelf[["rice", "sugar"]] = 2
Traceback (most recent call last):
  ...
TypeError: unhashable type: 'list'
```

A list cannot be a key because its contents can change. The message may be slightly longer in newer versions of Python, but the word `unhashable` is still there. If you need a key made of several values, use a tuple. Notice also that `{}` is an empty dictionary.

### The frequency counting pattern

**Frequency** means how many times something appears. Suppose the votes in a class president election are stored in a list. We want to know how many votes each candidate got.

```python
>>> votes = ["Ani", "Budi", "Ani", "Cici", "Ani", "Budi"]
>>> counts = {}
>>> for name in votes:
...     if name in counts:
...         counts[name] += 1
...     else:
...         counts[name] = 1
...
>>> counts
{'Ani': 3, 'Budi': 2, 'Cici': 1}
```

The first time a name appears, it is not a key yet, so its value starts at 1. When it appears again, its value goes up by 1. With `get`, the four lines of `if` and `else` shrink to one:

```python
>>> counts = {}
>>> for name in votes:
...     counts[name] = counts.get(name, 0) + 1
...
>>> counts
{'Ani': 3, 'Budi': 2, 'Cici': 1}
```

Read that line from the right: take the old count (0 if there is none yet), add 1, then store it back. Memorize this pattern. You will use it again and again.

### The grouping pattern

Sometimes we do not want to count, but to collect. For example, group names by their first letter. The dictionary's keys are letters, and its values are lists of names.

```python
>>> names = ["Ani", "Budi", "Asih", "Bayu", "Cici"]
>>> groups = {}
>>> for name in names:
...     letter = name[0]
...     if letter not in groups:
...         groups[letter] = []
...     groups[letter].append(name)
...
>>> groups
{'A': ['Ani', 'Asih'], 'B': ['Budi', 'Bayu'], 'C': ['Cici']}
```

The steps are always the same. Decide on the group's key. If that key does not exist yet, create an empty list for it. Then `append` to the list that belongs to that key. The expression `groups[letter]` points to the list inside the dictionary, so `append` changes that list directly.

### Nested data

The values of a dictionary may themselves be dictionaries. An example is a menu that records both the price and the stock. To reach the inner contents, write square brackets twice, just as with the nested lists in Chapter 11.

```python
>>> menu = {
...     "fried rice": {"price": 18000, "stock": 12},
...     "chicken noodles": {"price": 15000, "stock": 0},
... }
>>> menu["fried rice"]["stock"]
12
>>> menu["chicken noodles"]["stock"] += 5
>>> menu["chicken noodles"]
{'price': 15000, 'stock': 5}
```

Another very common form is a **list of dictionaries**. Each dictionary represents one row of data, for example one student. This form is easier to read than a nested list, because every column has a name.

```python
>>> students = [
...     {"name": "Ani", "class": "7A", "score": 85},
...     {"name": "Budi", "class": "7B", "score": 72},
... ]
>>> for s in students:
...     print(s["name"], "scored", s["score"])
...
Ani scored 85
Budi scored 72
```

### Sets: collections of unique values

A **set** is a collection of values with no duplicates and no order. A set is written with curly braces but without colons. Equal values are stored only once.

```python
>>> cities = {"Bandung", "Medan", "Bandung", "Makassar"}
>>> len(cities)
3
>>> "Medan" in cities
True
>>> cities.add("Ambon")
>>> cities.add("Medan")
>>> sorted(cities)
['Ambon', 'Bandung', 'Makassar', 'Medan']
```

The `add` method adds one value. Adding a value that is already there changes nothing. Checking with `in` on a set is very fast, much faster than on a long list.

A set has **no fixed order**. If you print a set of strings, the order can differ each time the program runs. That is why sets have no indexes: `cities[0]` gives `TypeError: 'set' object is not subscriptable`.

When the order matters, for example for printing, convert the set with `sorted()` first, which always produces a sorted list. All the examples in this chapter do this so that their output is predictable.

There are two more small things. An empty set is written `set()`, because `{}` is already taken by the empty dictionary. The `set()` function also turns a list into a set, so duplicates disappear at once:

```python
>>> customers = ["Ani", "Budi", "Ani", "Cici", "Budi"]
>>> sorted(set(customers))
['Ani', 'Budi', 'Cici']
>>> len(set(customers))
3
```

### Set operations

Sets support the set operations that you may know from mathematics. Suppose `monday` and `tuesday` are the sets of customers who came on those days.

- `monday | tuesday` is the **union**: everyone who came on Monday or Tuesday.
- `monday & tuesday` is the **intersection**: those who came on both days.
- `monday - tuesday` is the **difference**: those who came on Monday but not on Tuesday.

![Figure 12.2](images/ch12-set-operations.png)

*Figure 12.2. Three set operations: the union, intersection, and difference of the sets monday and tuesday.*

```python
>>> monday = {"Ani", "Budi", "Cici"}
>>> tuesday = {"Budi", "Cici", "Dodi"}
>>> sorted(monday | tuesday)
['Ani', 'Budi', 'Cici', 'Dodi']
>>> sorted(monday & tuesday)
['Budi', 'Cici']
>>> sorted(monday - tuesday)
['Ani']
>>> sorted(tuesday - monday)
['Dodi']
```

Notice that the difference depends on the order: `monday - tuesday` is not the same as `tuesday - monday`.

### Choosing a data structure

You now have four containers. These questions help you choose: does the order matter, may the contents change, and do you look things up by name?

| Container | Example | Choose it when |
|---|---|---|
| list `[...]` | a queue of customers | order matters, contents grow or shrink, duplicates are allowed |
| tuple `(...)` | a coordinate `(x, y)` | a fixed package of values |
| dict `{k: v}` | prices by menu item | you look up values by key |
| set `{...}` | customers' home cities | you only care whether something is there, without duplicates |

## Worked examples

### Example 1: A food stall cash register

**Problem.** Write a cash register program. The program shows the menu, then takes orders, each with a menu item and a number of portions.

A name that is not on the menu is politely refused. An item that is ordered twice is combined. At the end, print a receipt and the total.

**Plan.** Store the menu in a dictionary `name: price`. Store the orders in a second dictionary `name: quantity`. Use `while True` and `break` when the input is empty. Clean up the input with `strip().lower()` (Chapter 7). Check with `in`. Combine orders with the pattern `get(name, 0) + quantity`.

```python
menu = {"fried rice": 18000, "chicken noodles": 15000, "iced tea": 5000}

print("Today's menu:")
for name, price in menu.items():
    print(f"- {name}: Rp{price:,}")
print("Press Enter without typing anything to finish.")

orders = {}
while True:
    name = input("Order: ").strip().lower()
    if name == "":
        break
    if name not in menu:
        print(f"Sorry, {name} is not on the menu.")
        continue
    quantity = int(input("How many portions? "))
    orders[name] = orders.get(name, 0) + quantity

total = 0
print("--- Receipt ---")
for name, quantity in orders.items():
    subtotal = menu[name] * quantity
    total += subtotal
    print(f"{quantity} x {name} = Rp{subtotal:,}")
print(f"Total: Rp{total:,}")
```

The output:

```text
Today's menu:
- fried rice: Rp18,000
- chicken noodles: Rp15,000
- iced tea: Rp5,000
Press Enter without typing anything to finish.
Order: Fried Rice
How many portions? 2
Order: soup
Sorry, soup is not on the menu.
Order: iced tea
How many portions? 3
Order: fried rice
How many portions? 1
Order: 
--- Receipt ---
3 x fried rice = Rp54,000
3 x iced tea = Rp15,000
Total: Rp69,000
```

**Explanation.** The order `Fried Rice` with capital letters is still recognized because of `lower()`. Fried rice is ordered twice (2 portions and 1 portion), and the dictionary `orders` combines them into 3. `continue` (Chapter 9) skips the question about portions for an item that is not on the menu.

**Checking.** Work it out by hand: 3 × 18,000 + 3 × 5,000 = 69,000. Also try pressing Enter right away: the receipt is empty and you get `Total: Rp0`.

If the user types letters when asked for the number of portions, the program stops with a `ValueError`. Chapter 13 will teach you how to handle that.

### Example 2: Counting the words in a sentence

**Problem.** Read some text from the user. Count how many times each word appears, treating uppercase and lowercase as the same and leaving out periods and commas. Print the results, then name the word that appears most often.

**Plan.** Convert the text to lowercase, remove periods and commas with `replace`, then `split()`. Use the frequency pattern. To find the most common word, loop over the keys and remember the key with the largest count (the largest-value pattern from Chapter 9).

```python
sentence = input("Text: ")
clean = sentence.lower().replace(".", "").replace(",", "")

counts = {}
for word in clean.split():
    counts[word] = counts.get(word, 0) + 1

for word, count in counts.items():
    print(f"{word}: {count}")

most_common = ""
for word in counts:
    if most_common == "" or counts[word] > counts[most_common]:
        most_common = word
print(f"Most common: {most_common} ({counts[most_common]} times)")
```

The output:

```text
Text: We love coffee. Coffee today, coffee tomorrow, and tea tonight. We love today.
we: 2
love: 2
coffee: 3
today: 2
tomorrow: 1
and: 1
tea: 1
tonight: 1
Most common: coffee (3 times)
```

**Explanation.** `Coffee` and `coffee` are counted as the same word because of `lower()`. Without `replace`, `coffee.` with a period would count as a different word from `coffee`. The words are printed in the order of their first appearance, because a dictionary keeps insertion order.

**Checking.** The sum of all the counts must equal the number of words, which is 13. If two words tie for the most common, this program picks the one that appeared first, because `>` does not replace it when the counts are equal.

### Example 3: Customers who came two days in a row

**Problem.** The owner of a small shop writes down a customer's name every time someone buys something, so one name can be recorded many times in a day.

The owner wants to know who came on both Monday and Tuesday, who came only on Monday, and how many different customers there were over the two days.

**Plan.** Turn each day's record into a set, so that duplicates disappear. Then use intersection, difference, and union. Sort with `sorted()` before printing so that the output is neat and predictable.

```python
monday_log = ["Ani", "Budi", "Ani", "Cici", "Dodi", "Budi", "Eko"]
tuesday_log = ["Budi", "Fajar", "Dodi", "Gita", "Fajar"]

monday = set(monday_log)
tuesday = set(tuesday_log)

print("Came both days:", ", ".join(sorted(monday & tuesday)))
print("Only Monday   :", ", ".join(sorted(monday - tuesday)))
print("Only Tuesday  :", ", ".join(sorted(tuesday - monday)))
print("Different customers:", len(monday | tuesday))
```

The output:

```text
Came both days: Budi, Dodi
Only Monday   : Ani, Cici, Eko
Only Tuesday  : Fajar, Gita
Different customers: 7
```

**Explanation.** Because both are sets now, Ani and Budi, who were recorded twice on Monday, count only once. `sorted` turns each result into a sorted list, and then `join` from Chapter 7 connects it into one string.

**Checking.** Work it out by hand. Monday has 5 different names, Tuesday has 4, and 2 of them are the same. So the number of different customers is 5 + 4 - 2 = 7. This matches the output.

### Example 4: Grouping students by class

**Problem.** Student data is stored as a list of dictionaries. For each class, print the names of its students, the average score, and the highest score.

**Plan.** Use the grouping pattern with the class as the key. Write it as a function `group_by` that returns a dictionary `class: list of students` (Chapter 10). Then, for each class, collect the names and scores with list comprehensions, and compute the summary as in Chapter 11.

```python
def group_by(data, key):
    """Group a list of dictionaries by the value stored under key."""
    result = {}
    for row in data:
        k = row[key]
        if k not in result:
            result[k] = []
        result[k].append(row)
    return result


students = [
    {"name": "Ani", "class": "7A", "score": 85},
    {"name": "Budi", "class": "7B", "score": 72},
    {"name": "Cici", "class": "7A", "score": 90},
    {"name": "Dodi", "class": "7B", "score": 64},
    {"name": "Eko", "class": "7A", "score": 78},
]

for class_name, members in group_by(students, "class").items():
    names = [s["name"] for s in members]
    scores = [s["score"] for s in members]
    average = sum(scores) / len(scores)
    print(f"Class {class_name}: {', '.join(names)}")
    print(f"  average {average:.1f}, highest {max(scores)}")
```

The output:

```text
Class 7A: Ani, Cici, Eko
  average 84.3, highest 90
Class 7B: Budi, Dodi
  average 68.0, highest 72
```

**Explanation.** The parameter `key` makes this function versatile. You could also call `group_by(students, "score")`, although the result is less useful.

**Checking.** The average for 7A is (85 + 90 + 78) / 3 = 253 / 3 = 84.33..., and for 7B it is (72 + 64) / 2 = 68.

Add one student in class `7C`. The program should print a third group without any other change to the code.

## Partially worked examples

Fill in each `___`, run the program, then open the answer below the example.

### Example A

This program counts the votes in a class president election with the frequency pattern, then prints the result for each candidate. Expected output: `Votes for Ani: 3`, `Votes for Budi: 2`, `Votes for Cici: 1`, then `Total votes: 6`.

```python
votes = ["Ani", "Budi", "Ani", "Cici", "Ani", "Budi"]

counts = {}
for name in votes:
    counts[name] = counts.___(name, ___) + 1

for name, count in counts.___():
    print(f"Votes for {name}: {count}")
print("Total votes:", sum(counts.___()))
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `get`; `0`; `items`; `values`. The complete program:

```python
votes = ["Ani", "Budi", "Ani", "Cici", "Ani", "Budi"]

counts = {}
for name in votes:
    counts[name] = counts.get(name, 0) + 1

for name, count in counts.items():
    print(f"Votes for {name}: {count}")
print("Total votes:", sum(counts.values()))
```

```text
Votes for Ani: 3
Votes for Budi: 2
Votes for Cici: 1
Total votes: 6
```

</details>

### Example B

Two sets hold the students who joined two after-school activities, the scouts and the flag team. Expected output: `In both: ['Dewi', 'Rudi']`, `Only scouts: ['Ani', 'Tono']`, and `All members: 6`.

```python
scouts = {"Ani", "Rudi", "Dewi", "Tono"}
flag_team = {"Rudi", "Sari", "Dewi", "Yanti"}

print("In both:", ___(scouts ___ flag_team))
print("Only scouts:", sorted(scouts ___ flag_team))
print("All members:", ___(scouts | flag_team))
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `sorted`; `&`; `-`; `len`. The complete program:

```python
scouts = {"Ani", "Rudi", "Dewi", "Tono"}
flag_team = {"Rudi", "Sari", "Dewi", "Yanti"}

print("In both:", sorted(scouts & flag_team))
print("Only scouts:", sorted(scouts - flag_team))
print("All members:", len(scouts | flag_team))
```

```text
In both: ['Dewi', 'Rudi']
Only scouts: ['Ani', 'Tono']
All members: 6
```

</details>

## Common mistakes

**Reading or increasing a count for a key that does not exist yet.**

The code `counts[word] += 1` means `counts[word] = counts[word] + 1`. Python has to read `counts[word]` first, but that key does not exist yet:

```python
counts = {}
for word in ["coffee", "tea", "coffee"]:
    counts[word] += 1
```

```text
Traceback (most recent call last):
  ...
KeyError: 'coffee'
```

`KeyError: 'coffee'` means "the key `'coffee'` was not found". The correct way: `counts[word] = counts.get(word, 0) + 1`, or check with `in` first, as in the frequency pattern.

**Thinking that `{}` is an empty set.**

`{}` is an empty dictionary, and dictionaries have no `add` method:

```python
>>> customers = {}
>>> customers.add("Ani")
Traceback (most recent call last):
  ...
AttributeError: 'dict' object has no attribute 'add'
```

The correct way: `customers = set()`.

**Checking for a value with `in`.**

`5000 in menu` gives `False` even if some menu item costs 5000, because `in` on a dictionary only looks at the keys. The correct way: `5000 in menu.values()`.

**Using a list as a key.**

`d[["rice", "sugar"]] = 2` gives `TypeError: unhashable type: 'list'`. A key must be a value that cannot change. The correct way: use a tuple, `d[("rice", "sugar")] = 2`.

**Relying on the order of a set.**

`print({"Medan", "Ambon", "Bandung"})` can print a different order each time the program runs. A program whose output keeps changing is hard to check. The correct way: `print(sorted(...))` whenever the order matters.

**Deleting keys while looping over the same dictionary.**

This code is meant to remove the menu items that are out of stock:

```python
stock = {"fried rice": 12, "chicken noodles": 0, "iced tea": 30}
for name in stock:
    if stock[name] == 0:
        del stock[name]
```

```text
Traceback (most recent call last):
  ...
RuntimeError: dictionary changed size during iteration
```

The message means "the size of the dictionary changed during the loop". Python refuses because it is in the middle of going through that dictionary.

The correct way: loop over a copy of the list of keys, `for name in list(stock):`, or build a new dictionary that contains only the menu items with a stock above 0.

## Recall check

Write your answers without looking, and only then check them against the earlier parts of this chapter.

- What are the key and the value in a dictionary? Why must keys be unique?
- What is the difference between `d[k]` and `d.get(k, 0)` when the key `k` does not exist?
- What does `x in d` check on a dictionary? How do you check whether a value is there?
- Write the frequency counting pattern in one line using `get`.
- What do `a | b`, `a & b`, and `a - b` mean for sets? Why should a set be sorted before you print it?
- When do you choose a list, a tuple, a dictionary, or a set?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Predict the output of the following program before you run it.

```python
prices = {"tofu": 1000, "tempeh": 1500, "fritter": 2000}
prices["tempeh"] = 2000
prices["cracker"] = 1500
print(len(prices))
print(prices["tempeh"] + prices["cracker"])
del prices["tofu"]
print(list(prices.keys()))
```

<details>
<summary>Answer 1</summary>

The output:

```text
4
3500
['tempeh', 'fritter', 'cracker']
```

Changing `tempeh` does not add a pair, but `cracker` is a new key, so there are 4 pairs. After `tofu` is deleted, the rest stay in insertion order.

</details>

**2.** Write code to:

(a) create a dictionary `stock` containing `"rice": 20` and `"sugar": 15`,  
(b) add `"eggs": 30`,  
(c) reduce the sugar stock by 5,  
(d) delete the rice, and then (e) show the contents of `stock`. The final result should be `{'sugar': 10, 'eggs': 30}`.

<details>
<summary>Answer 2</summary>

One possible answer:

```python
>>> stock = {"rice": 20, "sugar": 15}
>>> stock["eggs"] = 30
>>> stock["sugar"] -= 5
>>> del stock["rice"]
>>> stock
{'sugar': 10, 'eggs': 30}
```

For (d), `stock.pop("rice")` is also correct.

</details>

**3.** Predict the output of the following program.

```python
scores = {"Ani": 85, "Budi": 70}
print(scores.get("Cici", 0))
print("Ani" in scores, 85 in scores)
print(scores.get("Budi", 0) + 5)
```

<details>
<summary>Answer 3</summary>

The output:

```text
0
True False
75
```

`"Cici"` is not there, so `get` returns the default value 0. `85 in scores` is `False` because `in` only checks the keys.

</details>

**4.** Predict the output of the following program.

```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(sorted(a | b))
print(sorted(a & b))
print(sorted(b - a))
print(len(set([1, 1, 2, 2, 2])))
```

<details>
<summary>Answer 4</summary>

The output:

```text
[1, 2, 3, 4, 5]
[3, 4]
[5]
2
```

`b - a` contains the members of `b` that are not in `a`, which is 5. `set([1, 1, 2, 2, 2])` contains only 1 and 2.

</details>

### Medium

**5.** Write a function `count_letters(text)` that returns a dictionary with the number of times each letter appears. Ignore spaces, and treat uppercase letters the same as lowercase letters. Example: `count_letters("Aba")` gives `{'a': 2, 'b': 1}`.

<details>
<summary>Answer 5</summary>

One possible answer:

```python
def count_letters(text):
    """Count each letter, ignoring spaces and uppercase/lowercase."""
    counts = {}
    for letter in text.lower():
        if letter != " ":
            counts[letter] = counts.get(letter, 0) + 1
    return counts
```

Another way: remove the spaces first with `text.lower().replace(" ", "")`, then count without the `if`.

</details>

**6.** Write a function `most_expensive(menu)` that takes a non-empty dictionary `name: price` and returns the **name** of the most expensive menu item. Example: `most_expensive({"iced tea": 5000, "satay": 25000, "soup": 17000})` gives `'satay'`.

<details>
<summary>Answer 6</summary>

One possible answer:

```python
def most_expensive(menu):
    """Return the name of the menu item with the highest price."""
    best = ""
    for name, price in menu.items():
        if best == "" or price > menu[best]:
            best = name
    return best
```

This function uses the largest-value pattern from Chapter 9, but what it remembers is the key. If two menu items are equally expensive, it returns the first one.

</details>

**7.** For each of the following needs, choose a list, tuple, dictionary, or set, and give a short reason.

(a) A queue of customers in order of arrival.  
(b) The location of a shop as a pair of latitude and longitude.  
(c) Each customer's phone number, looked up by name.  
(d) The list of different cities that customers come from.

<details>
<summary>Answer 7</summary>

(a) A list, because the order matters and the queue grows and shrinks.

(b) A tuple, because latitude and longitude are one fixed package.

(c) A dictionary with the name as the key and the phone number as the value, because you look it up by name.

(d) A set, because all that matters is which cities are there, without duplicates.

</details>

**8.** Write a function `common_words(sentence1, sentence2)` that returns a list of the words that appear in both sentences, in lowercase and sorted. Example: `common_words("We like coffee", "coffee is what we like")` gives `['coffee', 'like', 'we']`.

<details>
<summary>Answer 8</summary>

One possible answer:

```python
def common_words(sentence1, sentence2):
    """Words found in both sentences, in lowercase, sorted."""
    a = set(sentence1.lower().split())
    b = set(sentence2.lower().split())
    return sorted(a & b)
```

`set` also removes words that are repeated within one sentence, and `sorted` makes the result predictable.

</details>

### Challenging

**9.** Write a small English-Spanish dictionary program. Store a few words in a dictionary. The program keeps asking for words until the user types `done`. A word that is not there gets a message as the answer. Example with a dictionary containing `eat`, `drink`, and `sleep`:

```text
Word: eat
eat = comer
Word: run
Sorry, "run" is not in the dictionary yet.
Word: Sleep
sleep = dormir
Word: done
Goodbye!
```

<details>
<summary>Answer 9</summary>

One possible answer:

```python
translations = {"eat": "comer", "drink": "beber", "sleep": "dormir"}

while True:
    word = input("Word: ").strip().lower()
    if word == "done":
        break
    if word in translations:
        print(f"{word} = {translations[word]}")
    else:
        print(f'Sorry, "{word}" is not in the dictionary yet.')
print("Goodbye!")
```

```text
Word: eat
eat = comer
Word: run
Sorry, "run" is not in the dictionary yet.
Word: Sleep
sleep = dormir
Word: done
Goodbye!
```

The message for a missing word uses single quotes on the outside, so that double quotes can be used inside the string (Chapter 7). Another way: `print(f"{word} = {translations.get(word, '(not there yet)')}")`.

</details>

**10.** A small shop records its stock in a dictionary and today's sales as a list of tuples `(item, quantity)`. Write a function `remaining_stock(stock, sales)` that returns a **new** dictionary with the remaining stock.

Items that are not in the stock are ignored, and the original `stock` dictionary must not change. Example: `remaining_stock({"bread": 10, "milk": 5}, [("bread", 3), ("milk", 5), ("bread", 2)])` gives `{'bread': 5, 'milk': 0}`.

<details>
<summary>Answer 10</summary>

One possible answer:

```python
def remaining_stock(stock, sales):
    """Return a new dictionary with the stock after the sales."""
    remaining = stock.copy()
    for item, quantity in sales:
        if item in remaining:
            remaining[item] -= quantity
    return remaining
```

`stock.copy()` is important. Without a copy, `remaining = stock` only creates a second name, and the original stock would go down too (aliasing, Chapter 11).

</details>

**11.** Report cards are stored as a dictionary `name: list of scores`. Write a function `report_averages(reports)` that returns a new dictionary `name: average`, rounded to one digit after the decimal point with `round(x, 1)`. A student without scores gets `0`.

Example: `report_averages({"Ani": [80, 90, 85], "Budi": [70, 75]})` gives `{'Ani': 85.0, 'Budi': 72.5}`.

<details>
<summary>Answer 11</summary>

One possible answer:

```python
def report_averages(reports):
    """Return a dictionary name: average score (1 decimal place)."""
    result = {}
    for name, scores in reports.items():
        if len(scores) == 0:
            result[name] = 0
        else:
            result[name] = round(sum(scores) / len(scores), 1)
    return result
```

Checking for an empty list prevents a `ZeroDivisionError`.

</details>

**12.** The following program is supposed to group fruits by their first letter, giving `{'a': ['apple', 'apricot', 'avocado'], 'b': ['blueberry', 'banana']}`. Run it, explain why the result is wrong, then fix it.

```python
words = ["apple", "apricot", "blueberry", "avocado", "banana"]
groups = {}
for word in words:
    letter = word[0]
    groups[letter] = [word]
print(groups)
```

<details>
<summary>Answer 12</summary>

The original program prints `{'a': ['avocado'], 'b': ['banana']}`. The line `groups[letter] = [word]` creates a new list on every pass and overwrites the old one, so only the last word for each letter is left. The fix uses the grouping pattern:

```python
words = ["apple", "apricot", "blueberry", "avocado", "banana"]
groups = {}
for word in words:
    letter = word[0]
    if letter not in groups:
        groups[letter] = []
    groups[letter].append(word)
print(groups)
```

```text
{'a': ['apple', 'apricot', 'avocado'], 'b': ['blueberry', 'banana']}
```

</details>

### Mixed review

**13.** (Chapter 11) Predict the output of the following program.

```python
data = [5, 3, 8, 1]
in_order = sorted(data)
data.append(2)
x, y = in_order[0], in_order[-1]
print(in_order)
print(data[-2:])
print(x + y)
```

<details>
<summary>Answer 13</summary>

The output:

```text
[1, 3, 5, 8]
[1, 2]
9
```

`sorted` creates a new list, so `append(2)` only changes `data`, to `[5, 3, 8, 1, 2]`. `x` is 1 and `y` is 8.

</details>

**14.** (Chapter 9) Write a function `months_to_target(savings, deposit, target)` that returns how many months of saving it takes until the savings reach or pass the target. Every month the savings grow by `deposit`. Use `while`.

Example: `months_to_target(100000, 50000, 300000)` gives `4`, and if the savings have already reached the target, the result is `0`.

<details>
<summary>Answer 14</summary>

One possible answer:

```python
def months_to_target(savings, deposit, target):
    """Number of months until the savings reach the target."""
    months = 0
    while savings < target:
        savings += deposit
        months += 1
    return months
```

The condition `savings < target` makes the loop stop exactly when the target is reached or passed. If the starting savings are already enough, the body of the loop never runs and the result is 0.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [CS50P Week 2, Loops (the part about dictionaries)](https://cs50.harvard.edu/python/weeks/2/)
- [Official Python tutorial, 5.5 Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)

---

[← Chapter 11](11-lists-and-tuples.md) · [All chapters](README.md) · [Chapter 13 →](13-errors-exceptions-and-testing.md)
