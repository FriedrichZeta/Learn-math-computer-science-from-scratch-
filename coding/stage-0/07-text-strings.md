# Chapter 7. Text (strings)

[← Chapter 6](06-variables-data-types-and-input.md) · [All chapters](README.md) · [Chapter 8 →](08-conditionals.md)

> [!NOTE]
> After this chapter, you will be able to take single letters or whole pieces out of a text with indexes and slices. You will also be able to use string methods to tidy up, search, and replace text.
>
> Finally, you will be able to build neat output with f-strings, including amounts of money such as Rp1,250,000 (Rp is the Indonesian rupiah).
>
> **Prerequisites:** Chapter 5 and Chapter 6 (`print()`, variables, `input()`, type conversion).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [A string is a sequence of characters](#a-string-is-a-sequence-of-characters)
  - [Indexes: taking one character](#indexes-taking-one-character)
  - [Slices: taking a piece](#slices-taking-a-piece)
  - [Strings cannot be changed](#strings-cannot-be-changed)
  - [Methods: functions attached to a string](#methods-functions-attached-to-a-string)
  - [Splitting and joining: split() and join()](#splitting-and-joining-split-and-join)
  - [The in operator](#the-in-operator)
  - [Special characters](#special-characters)
  - [f-strings: putting values into text](#f-strings-putting-values-into-text)
  - [Formatting numbers in f-strings](#formatting-numbers-in-f-strings)
- [Worked examples](#worked-examples)
  - [Example 1: Tidying up a carelessly typed name](#example-1-tidying-up-a-carelessly-typed-name)
  - [Example 2: Making initials](#example-2-making-initials)
  - [Example 3: Masking a phone number](#example-3-masking-a-phone-number)
  - [Example 4: Checking for a palindrome](#example-4-checking-for-a-palindrome)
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

Most of the data that programs work with is text: customer names, addresses, phone numbers, messages, lines in a file. This data is rarely tidy.

People type names with random capital letters, add extra spaces, or write phone numbers with hyphens. Programmers spend a lot of time cleaning up text like this before they process it.

In machine learning, the field of natural language processing works with huge amounts of text. Even there, the first steps are often simple: make all letters lowercase, remove the punctuation, split sentences into words. All of these use the tools you will learn in this chapter.

## Core concepts

### A string is a sequence of characters

In Chapter 5 and Chapter 6 you used strings as whole pieces of text. A string is really a **sequence of characters**. One **character** is one letter, digit, space, or punctuation mark. The word `"market"` consists of six characters in a row: m, a, r, k, e, t.

The function `len()` (short for *length*) counts the characters. Spaces and punctuation marks count too. A string with nothing in it, `""`, is called an **empty string**, and its length is 0.

```python
>>> len("market")
6
>>> len("fried rice")
10
>>> len("")
0
```

### Indexes: taking one character

Every character has a position number called its **index**. Python starts counting at **0**, not at 1. To take a character, write its index in square brackets after the string or the variable name.

```python
>>> word = "UNLOCKED"
>>> word[0]
'U'
>>> word[1]
'N'
>>> word[7]
'D'
```

The word `"UNLOCKED"` has 8 characters, so its indexes run from 0 to 7. The last index is always one less than the length. Counting from 0 feels strange at first. Think of the index as "how many steps from the start": the first letter is 0 steps away.

Python also has **negative indexes**, which count from the back. `word[-1]` is the last character, `word[-2]` is the second to last, and so on. This is handy because you do not need to know the length of the string.

```python
>>> word[-1]
'D'
>>> word[-3]
'K'
>>> word[-8]
'U'
```

![Figure 7.1](images/ch07-indexes.png)

*Figure 7.1. Positive indexes (from the front, starting at 0) and negative indexes (from the back, starting at -1) for the string "UNLOCKED".*

If the index goes past the limit, Python stops with an `IndexError`. The message means that the string index is outside the allowed range.

```python
>>> word[8]
Traceback (most recent call last):
  ...
IndexError: string index out of range
```

### Slices: taking a piece

To take several characters at once, use a **slice**, written `s[start:end]`. The result begins at index `start` and stops **before** index `end`. The character at index `end` is not included.

```python
>>> word = "UNLOCKED"
>>> word[0:3]
'UNL'
>>> word[2:6]
'LOCK'
```

Here is an easy way to remember it: picture the indexes as dividers **between** the characters, like cutting lines.

The slice `word[2:6]` cuts at divider 2 and divider 6, then takes what is between them. The number of characters in a slice is `end - start`, here 6 - 2 = 4.

![Figure 7.2](images/ch07-slices.png)

*Figure 7.2. The slice word[2:6] cuts at divider 2 and divider 6, so the result is 'LOCK'.*

You may leave out the start or the end. If `start` is empty, the slice begins at the front. If `end` is empty, the slice continues to the very end.

```python
>>> word[:3]
'UNL'
>>> word[3:]
'OCKED'
>>> word[-3:]
'KED'
>>> word[:]
'UNLOCKED'
```

`word[:3]` is the first three characters, and `word[-3:]` is the last three. These two patterns are used very often. Unlike a single index, a slice that goes past the limit does not cause an error. Python takes as much as there is.

```python
>>> word[5:100]
'KED'
>>> word[20:]
''
```

A slice can also take a third number, the **step**: `s[start:end:step]`. A step of 2 means take one, skip one. A step of -1 means walk backward, so `s[::-1]` reverses a string.

```python
>>> word[::2]
'ULCE'
>>> word[::-1]
'DEKCOLNU'
```

### Strings cannot be changed

You can **read** a character with an index, but you cannot **replace** it. Strings in Python are **immutable**, which means they cannot be changed after they are created.

```python
>>> city = "jakarta"
>>> city[0] = "J"
Traceback (most recent call last):
  ...
TypeError: 'str' object does not support item assignment
```

The message says that a `str` object does not support assigning to one of its items. The solution is to create a **new** string and then put the old label on it.

```python
>>> city = "J" + city[1:]
>>> city
'Jakarta'
```

### Methods: functions attached to a string

Strings come with many built-in tools called **methods**. A method is like a function, but you call it with a **dot** after the value: `name.upper()`, not `upper(name)`. The parentheses are still required.

```python
>>> name = "siti AMINAH"
>>> name.upper()
'SITI AMINAH'
>>> name.lower()
'siti aminah'
>>> name.title()
'Siti Aminah'
>>> name
'siti AMINAH'
```

Look at the last line: `name` has not changed. Because strings cannot be changed, a string method always **produces a new string**. If you want to keep the result, assign it to a variable: `name = name.title()`.

Here are the methods you will use most often.

| Method | What it does | Example | Result |
|---|---|---|---|
| `upper()` | all uppercase | `"coffee".upper()` | `'COFFEE'` |
| `lower()` | all lowercase | `"COFFEE".lower()` | `'coffee'` |
| `title()` | uppercase at the start of each word | `"sweet iced tea".title()` | `'Sweet Iced Tea'` |
| `strip()` | remove spaces at the start and end | `"  coffee  ".strip()` | `'coffee'` |
| `replace(a, b)` | replace every `a` with `b` | `"08-12".replace("-", "")` | `'0812'` |
| `find(x)` | first index of `x`, or -1 | `"hello".find("l")` | `2` |
| `count(x)` | how many times `x` appears | `"banana".count("a")` | `3` |
| `startswith(x)` | does it start with `x`? | `"0812".startswith("08")` | `True` |
| `endswith(x)` | does it end with `x`? | `"photo.jpg".endswith(".jpg")` | `True` |
| `isdigit()` | is every character a digit? | `"2026".isdigit()` | `True` |

A few things to watch out for. `find()` returns -1 when it finds nothing; it does not cause an error.

> [!WARNING]
> Be careful, because -1 is also a valid index (the last character). `isdigit()` is `True` only if every character is a digit, such as 0 to 9, so `"-5"`, `"3.5"`, and the empty string all give `False`.

```python
>>> "iced coffee".find("coffee")
5
>>> "iced coffee".find("tea")
-1
>>> "3.5".isdigit()
False
```

`replace()` also solves a problem from Chapter 6: a number typed with a thousands separator, such as `"50,000"`, cannot be converted with `int()` directly. Remove the comma first. Also, you can give `strip()` an argument with the characters you want to remove from both ends, instead of spaces.

```python
>>> int("50,000".replace(",", ""))
50000
>>> "!!hello!!".strip("!")
'hello'
```

Methods can be **chained**, because the result of the first method is a string, and that string has methods too. Python works from left to right.

```python
>>> "  bUDI santoso  ".strip().title()
'Budi Santoso'
```

### Splitting and joining: split() and join()

The `split()` method breaks a string into parts. Without an argument, it splits at spaces (no matter how many there are). With an argument, it splits at the text you give it.

```python
>>> "special fried rice".split()
['special', 'fried', 'rice']
>>> "22/12/2026".split("/")
['22', '12', '2026']
```

The result is written in square brackets. A value like this is called a **list** (several values in order). Chapter 11 covers lists in full. For now, it is enough to know that you can take items out of a list with an index, exactly like characters in a string.

```python
>>> parts = "22/12/2026".split("/")
>>> parts[0]
'22'
>>> parts[-1]
'2026'
```

The opposite of `split()` is `join()`. It is written a little backward: the **separator** string comes first, then the list you want to join goes inside the parentheses.

```python
>>> "-".join(["2026", "12", "22"])
'2026-12-22'
>>> " ".join("  many    spaces  in here ".split())
'many spaces in here'
```

The last line is a useful trick. `split()` throws away all the extra spaces, then `join()` puts the words back together with exactly one space between them.

### The in operator

The `in` operator checks whether one text appears inside another. The result is `True` or `False`. Uppercase and lowercase letters count as different.

```python
>>> "coffee" in "iced milk coffee"
True
>>> "tea" in "iced milk coffee"
False
>>> "Coffee" in "iced milk coffee"
False
```

### Special characters

Some characters are hard to type directly inside a string. Python uses a **backslash** `\` to write them. A pair like this is called an **escape character**.

| Written as | Meaning |
|---|---|
| `\n` | start a new line (*newline*) |
| `\t` | tab, a wide gap like the one from the Tab key |
| `\\` | one backslash |
| `\"` and `\'` | a quotation mark inside a string |

Although you type two symbols, `\n` counts as one character.

```python
>>> print("First line\nSecond line")
First line
Second line
>>> len("a\nb")
3
>>> print("Folder: C:\\Users\\alex")
Folder: C:\Users\alex
>>> print('It\'s a holiday')
It's a holiday
```

Another way to write text that contains a quotation mark is to use the other kind of quotation mark on the outside, as in Chapter 5: `"It's a holiday"`.

For text that runs over several lines, use a **triple-quoted string**: `"""..."""` or `'''...'''`. The line breaks inside it are kept.

```python
message = """Thank you for shopping with us.
Items that have been bought
cannot be returned."""
print(message)
```

Output:

```text
Thank you for shopping with us.
Items that have been bought
cannot be returned.
```

### f-strings: putting values into text

In Chapter 6 you built output with commas in `print()`, or with `+` and `str()`. The way Python programmers like best is the **f-string**. Write the letter `f` right before the opening quotation mark. Inside the string, anything between curly braces `{}` is replaced by its value.

```python
>>> name = "Alex"
>>> age = 25
>>> f"Hello, {name}! You are {age} years old."
'Hello, Alex! You are 25 years old.'
```

You can put any expression inside the curly braces, including calculations and methods. You no longer need `str()`.

```python
>>> price = 12500
>>> f"3 servings: Rp{price * 3}"
'3 servings: Rp37500'
>>> f"Name: {name.upper()}, {len(name)} letters"
'Name: ALEX, 4 letters'
```

### Formatting numbers in f-strings

After the value inside `{}`, you may add a colon and a **format specifier**. These three are the most useful:

- `{x:.2f}` shows `x` with exactly 2 digits after the decimal point (the letter `f` here means *fixed-point*, a fixed number of decimals).
- `{x:,}` adds commas as thousands separators.
- `{s:>10}` aligns to the right in a width of 10 characters. `<` aligns to the left, and `^` centers.

```python
>>> pi = 3.14159
>>> f"{pi:.2f}"
'3.14'
>>> f"{1250000:,}"
'1,250,000'
>>> f"[{'rice':>8}]"
'[    rice]'
>>> f"[{'rice':<8}]"
'[rice    ]'
```

Without `:,`, Python prints a number with no thousands separator at all. For an amount in rupiah, write `Rp` right before the curly braces and use `:,` inside them.

```python
>>> total = 1250000
>>> f"Rp{total:,}"
'Rp1,250,000'
```

Alignment is useful for making tables with straight columns. You can combine several format specifiers. For example, `{price:>8,}` means aligned right in a width of 8, with thousands separators.

```python
print(f"{'Menu':<12}{'Price':>8}")
print(f"{'Fried rice':<12}{15000:>8,}")
print(f"{'Iced tea':<12}{4000:>8,}")
```

Output:

```text
Menu           Price
Fried rice    15,000
Iced tea       4,000
```

## Worked examples

### Example 1: Tidying up a carelessly typed name

**Problem.** Users often type names with extra spaces and messy capital letters, for example `  bUDI   santoso `. Store the name in a tidy form: `Budi Santoso`.

**Plan.** `split()` without an argument breaks up the name and throws away all extra spaces at the same time. `" ".join()` puts it back together with single spaces. Finally, `title()` makes the first letter of each word uppercase.

```python
raw = input("Your name? ")
tidy = " ".join(raw.split()).title()
print(f"Tidy name: {tidy} ({len(tidy)} characters)")
```

Output:

```text
Your name?   bUDI   santoso
Tidy name: Budi Santoso (12 characters)
```

**Explanation.** `raw.split()` gives `['bUDI', 'santoso']`. `" ".join(...)` turns it into `'bUDI santoso'`, and then `title()` changes that to `'Budi Santoso'`. The length of 12 characters includes the one space in the middle.

**Check.** Try a one-word name such as `alex`, and a three-word name in all capitals. Edge case: if the user types only spaces, the result is an empty string with length 0.

The program does not stop with an error, but the result is clearly useless. Chapter 8 shows how to reject input like that.

### Example 2: Making initials

**Problem.** From a full name, make initials from the first letter of the first name and the first letter of the last name, in uppercase. For example, `siti nur aminah` becomes `SA`.

**Plan.** Break up the name with `split()`. The first word is `parts[0]` and the last word is `parts[-1]`, no matter how many words there are. The first letter of a word is index `[0]` of that word.

```python
name = input("Full name? ")
parts = name.split()
first = parts[0]
last = parts[-1]
initials = first[0] + last[0]
print("Initials:", initials.upper())
```

Output:

```text
Full name? siti nur aminah
Initials: SA
```

**Explanation.** `parts` contains `['siti', 'nur', 'aminah']`. Index `-1` points straight at the last word, so you do not need to know how many words there are. `first[0]` is `'s'` and `last[0]` is `'a'`. You can also write it in a shorter way: `parts[0][0]`, which is letter 0 of word 0.

**Check.** The two-word name `Budi Santoso` gives `BS`. Edge case: the one-word name `Alex` gives `AA`, because the first and last words are the same. Maybe that is acceptable, maybe not. Deciding how a program behaves in edge cases is part of a programmer's job.

### Example 3: Masking a phone number

**Problem.** An online shopping receipt should not show the customer's full phone number. Show the first four digits and the last four digits, and replace the rest with asterisks. The customer may type the number with hyphens or spaces.

**Plan.** First clean the number with two calls to `replace()`. Take `number[:4]` and `number[-4:]`. The number of asterisks is the length of the phone number minus 8, and you can make the string of asterisks with the `*` operator from Chapter 6.

```python
number = input("Phone number? ")
number = number.replace("-", "").replace(" ", "")
stars = "*" * (len(number) - 8)
masked = number[:4] + stars + number[-4:]
print("Number:", masked)
```

Output:

```text
Phone number? 0812-1234-5678
Number: 0812****5678
```

**Explanation.** After cleaning, the number is `081212345678`, with length 12. So there are 12 - 8 = 4 asterisks. Because the number of asterisks is calculated from the length, the program also works for a number with 13 digits.

**Check.** The number `0857 1234 56789` (13 digits) becomes `0857*****6789`. Edge case: a number with 8 digits gets no asterisks at all, because `"*" * 0` is an empty string.

If the number is shorter than 8 digits, `"*"` times a negative number also gives an empty string, and the front part and the back part overlap. For Indonesian mobile numbers, which have 10 to 13 digits, this program is safe.

### Example 4: Checking for a palindrome

**Problem.** A **palindrome** is a word or sentence that reads the same forward and backward, such as "level" or "Never odd or even". Write a program that checks whether a sentence is a palindrome, ignoring spaces and the difference between uppercase and lowercase.

**Plan.** Change the sentence to lowercase, remove its spaces, then compare it with its reverse, `clean[::-1]`. To compare, use the `==` operator (equal to). The result is `True` if both sides are exactly the same, and `False` if they are not. Chapter 8 covers the comparison operators in full.

```python
sentence = input("Sentence? ")
clean = sentence.lower().replace(" ", "")
backward = clean[::-1]
print("Cleaned :", clean)
print("Reversed:", backward)
print("Palindrome?", clean == backward)
```

Output:

```text
Sentence? Never odd or even
Cleaned : neveroddoreven
Reversed: neveroddoreven
Palindrome? True
```

**Explanation.** `lower()` runs first, then `replace(" ", "")` removes all the spaces. The reverse turns out to be exactly the same, so `clean == backward` is `True`. Printing the in-between results (`clean` and `backward`) helps you see what is really being compared.

**Check.** `level` and `radar` are palindromes, `market` is not. A single letter is always a palindrome. Also try a sentence with punctuation, such as `Madam, I'm Adam!`

The result is `False`, because the comma, the apostrophe, and the exclamation mark have not been removed. Can you fix it with more calls to `replace()`?

## Partially worked examples

Fill in each `___`, run the program, then open the answer below the example.

### Example A

This program splits an email address into the username (before the `@`) and the domain (after the `@`).

```python
email = input("Email? ")
position = email.___("@")
username = email[___]
domain = email[___]
print("Username:", username)
print("Domain  :", domain)
```

```text
Email? alex.putri@example.com
Username: alex.putri
Domain  : example.com
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `find`, `:position`, `position + 1:`. The slice `email[:position]` stops right before the `@`, and `email[position + 1:]` starts right after it.

```python
email = input("Email? ")
position = email.find("@")
username = email[:position]
domain = email[position + 1:]
print("Username:", username)
print("Domain  :", domain)
```

Output:

```text
Email? alex.putri@example.com
Username: alex.putri
Domain  : example.com
```

</details>

### Example B

This program prints one line of a receipt with the total in rupiah. The unit price and the quantity are already given. The price was typed with a thousands separator.

```python
item = "brown sugar"
price = int("16,500".replace(___, ___))
quantity = 3
total = price * quantity
total_text = f"Rp{total:___}"
print(f"{quantity} x {item.___()} = {total_text}")
```

```text
3 x Brown Sugar = Rp49,500
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `","`, `""`, `,`, `title`. `replace(",", "")` changes `"16,500"` to `"16500"`, which `int()` can convert. The specifier `:,` then shows the total as `49,500`.

```python
item = "brown sugar"
price = int("16,500".replace(",", ""))
quantity = 3
total = price * quantity
total_text = f"Rp{total:,}"
print(f"{quantity} x {item.title()} = {total_text}")
```

Output:

```text
3 x Brown Sugar = Rp49,500
```

</details>

## Common mistakes

**Going past the last index.**

A string of length 6 has indexes 0 to 5, so `word[6]` is already outside. Suppose the file `index.py` contains:

```python
word = "market"
print(word[6])
```

The result of `python3 index.py`:

```text
Traceback (most recent call last):
  File "/home/alex/learn-python/index.py", line 2, in <module>
    print(word[6])
          ~~~~^^^
IndexError: string index out of range
```

For the last character, use `word[-1]` or `word[len(word) - 1]`, not `word[len(word)]`.

**Trying to change one character.**

`city[0] = "J"` causes `TypeError: 'str' object does not support item assignment`. Strings cannot be changed. Create a new string: `city = "J" + city[1:]`.

**Forgetting to store the result of a method.**

The line `name.strip()` on its own does not change `name`. The result is created and then thrown away at once. Write `name = name.strip()`.

```python
>>> name = "  Alex  "
>>> name.strip()
'Alex'
>>> name
'  Alex  '
>>> name = name.strip()
>>> name
'Alex'
```

**Forgetting the parentheses after a method.**

Without parentheses, the method does not run. Python only shows that the method exists. The number at the end is a memory address, which is different on every computer.

```python
>>> name = "alex"
>>> name.upper
<built-in method upper of str object at 0x...>
>>> name.upper()
'ALEX'
```

**Quotation marks inside a string.**

In `print('It's a holiday')`, the single quote in the middle is taken as the end of the string. The last quote, in `')`, then opens a new string that is never closed.

```python
print('It's a holiday')
```

The result of `python3 holiday.py`:

```text
  File "/home/alex/learn-python/holiday.py", line 1
    print('It's a holiday')
                         ^
SyntaxError: unterminated string literal (detected at line 1)
```

To fix it, use double quotes on the outside, `"It's a holiday"`, or write `\'` inside the string.

**Forgetting the letter f.**

Without the `f` in front, the curly braces are printed exactly as you typed them. There is no error message, so check your output.

```python
>>> name = "Alex"
>>> print("Hello, {name}!")
Hello, {name}!
>>> print(f"Hello, {name}!")
Hello, Alex!
```

## Recall check

Write your answers without looking, then check them against the first part of this chapter.

- If `s = "rice"`, what are the indexes of the first and last letters, in positive and in negative form?
- In the slice `s[a:b]`, which indexes are included? How many characters is that?
- What does "strings cannot be changed" mean, and what follows from it for methods such as `upper()`?
- What does `find()` return if the text you are looking for is not there?
- What is the difference between `split()` and `join()`? Write an example of each.
- How do you show 1250000 as `Rp1,250,000` with an f-string?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Predict the output of this program before you run it.

```python
s = "lemon cake"
print(s[0], s[-1], s[2:5], len(s))
```

<details>
<summary>Answer 1</summary>

Output:

```text
l e mon 10
```

Index 0 is `l`, index -1 is `e`. The slice `[2:5]` takes indexes 2, 3, and 4: `mon`. The length is 10, because the space counts too.

</details>

**2.** Predict the result of each expression, then check it in interactive mode: `"  Iced Tea  ".strip().upper()`, `"sweet iced tea".title()`, `"taxi".replace("t", "T")`, and `"banana".count("an")`.

<details>
<summary>Answer 2</summary>

The results:

```python
>>> "  Iced Tea  ".strip().upper()
'ICED TEA'
>>> "sweet iced tea".title()
'Sweet Iced Tea'
>>> "taxi".replace("t", "T")
'Taxi'
>>> "banana".count("an")
2
```

Chained methods run from the left: first the spaces are removed, then the text becomes uppercase. `count()` counts occurrences that do not overlap.

</details>

**3.** For `city = "Surabaya"`, write expressions that give the first three letters, the last three letters, and the city in all uppercase.

<details>
<summary>Answer 3</summary>

The expressions:

```python
>>> city = "Surabaya"
>>> city[:3]
'Sur'
>>> city[-3:]
'aya'
>>> city.upper()
'SURABAYA'
```

`city[0:3]` and `city[5:]` are also correct, but `[-3:]` does not depend on the length of the word.

</details>

**4.** Explain in your own words why, after `city.upper()`, `city` still contains `"Surabaya"`. What do you have to write to make `city` contain uppercase letters?

<details>
<summary>Answer 4</summary>

Strings cannot be changed, so `upper()` does not touch the old string. The method creates a new string, and because that string is not assigned to a variable, it is thrown away at once. Write `city = city.upper()`.

</details>

### Medium

**5.** Write a program that asks for a full name, then prints the name in uppercase and the number of letters without counting spaces. Example with the input `Siti Aminah`:

```text
Full name? Siti Aminah
SITI AMINAH
Number of letters: 10
```

<details>
<summary>Answer 5</summary>

One possible answer:

```python
name = input("Full name? ")
print(name.upper())
no_spaces = name.replace(" ", "")
print("Number of letters:", len(no_spaces))
```

Output:

```text
Full name? Siti Aminah
SITI AMINAH
Number of letters: 10
```

The spaces are removed with `replace(" ", "")` before counting. Another way: `len(name) - name.count(" ")`.

</details>

**6.** Predict the output of this program. Write the index above each letter if it helps.

```python
word = "PROGRAMMING"
print(word[3:7])
print(word[-4:])
print(word[::3])
print(word[::-1][:4])
```

<details>
<summary>Answer 6</summary>

Output:

```text
GRAM
MING
PGMN
GNIM
```

`[3:7]` takes indexes 3 to 6. `[-4:]` is the last four letters. `[::3]` takes indexes 0, 3, 6, 9: P, G, M, N. The last line reverses the word into `GNIMMARGORP`, then takes the first four letters.

</details>

**7.** This program should print `Jakarta`, but it stops with an error. Read the message, explain the cause, then fix it in two different ways.

```python
city = "jakarta"
city[0] = "J"
print(city)
```

The result of `python3 city.py`:

```text
Traceback (most recent call last):
  File "/home/alex/learn-python/city.py", line 2, in <module>
    city[0] = "J"
    ~~~~^^^
TypeError: 'str' object does not support item assignment
```

<details>
<summary>Answer 7</summary>

You cannot change a single character of a string. Create a new string. The first way uses a slice:

```python
city = "jakarta"
city = "J" + city[1:]
print(city)
```

Output:

```text
Jakarta
```

The second way uses a method: `city = city.title()`. Both put the label `city` on a new string.

</details>

**8.** You are given `item = "Cooking oil"`, `price = 38500`, and `quantity = 2`. With one f-string, print the line `2 x Cooking oil = Rp77,000`.

<details>
<summary>Answer 8</summary>

One possible answer:

```python
item = "Cooking oil"
price = 38500
quantity = 2
print(f"{quantity} x {item} = Rp{price * quantity:,}")
```

Output:

```text
2 x Cooking oil = Rp77,000
```

You can use a format specifier on the result of a calculation: `{price * quantity:,}`.

</details>

### Challenging

**9.** An old form records dates as `day/month/year`, for example `22/12/2026`. A new system uses `year-month-day`. Write a program that asks for a date in the old form and prints it in the new form. Example:

```text
Date (dd/mm/yyyy)? 22/12/2026
New format: 2026-12-22
```

<details>
<summary>Answer 9</summary>

One possible answer:

```python
old = input("Date (dd/mm/yyyy)? ")
parts = old.strip().split("/")
new = "-".join([parts[2], parts[1], parts[0]])
print("New format:", new)
```

Output:

```text
Date (dd/mm/yyyy)? 22/12/2026
New format: 2026-12-22
```

`split("/")` gives `['22', '12', '2026']`. The order is then reversed and the parts are joined with `-`. Other ways: `f"{parts[2]}-{parts[1]}-{parts[0]}"`, or directly `old[6:] + "-" + old[3:5] + "-" + old[:2]` if the day and the month always have two digits.

</details>

**10.** Write a program that prints the receipt below exactly as shown. Use f-strings with alignment: item names aligned left in a width of 14, prices aligned right in a width of 10 with commas as thousands separators. The program must calculate the total from the three prices.

```text
Milk coffee       18,000
Toast             22,500
Mineral water      5,000
------------------------
Total             45,500
```

<details>
<summary>Answer 10</summary>

One possible answer:

```python
coffee = 18000
toast = 22500
water = 5000
total = coffee + toast + water

print(f"{'Milk coffee':<14}{coffee:>10,}")
print(f"{'Toast':<14}{toast:>10,}")
print(f"{'Mineral water':<14}{water:>10,}")
print("-" * 24)
print(f"{'Total':<14}{total:>10,}")
```

Output:

```text
Milk coffee       18,000
Toast             22,500
Mineral water      5,000
------------------------
Total             45,500
```

Each line is 14 + 10 = 24 characters wide, the same as the line `"-" * 24`. The specifier `:>10,` combines right alignment and thousands separators.

</details>

**11.** The program below makes initials from a name, but it fails for some inputs. With the input `Alex`, you get the error shown. Explain the cause, then fix the program so that the initials use the first word and the last word. The result for `Alex` may be `AA`.

```python
name = input("Full name? ")
parts = name.split()
initials = parts[0][0] + parts[1][0]
print("Initials:", initials.upper())
```

The result of `python3 initials.py` with the input `Alex`:

```text
Full name? Alex
Traceback (most recent call last):
  File "/home/alex/learn-python/initials.py", line 3, in <module>
    initials = parts[0][0] + parts[1][0]
                             ~~~~~^^^
IndexError: list index out of range
```

<details>
<summary>Answer 11</summary>

The name `Alex` has only one word, so `parts` has only index 0. `parts[1]` goes past the limit, and you get `IndexError: list index out of range`, much like the index error for strings. Use index -1 for the last word:

```python
name = input("Full name? ")
parts = name.split()
initials = parts[0][0] + parts[-1][0]
print("Initials:", initials.upper())
```

Output:

```text
Full name? Alex
Initials: AA
```

With this fix, a three-word name also uses its last word instead of its second word. Empty input still causes an error. Chapter 8 shows how to check for that first.

</details>

**12.** A registration form needs to check a phone number. Write a program that asks for a phone number, then removes the spaces and hyphens.

After that, print the results of three checks: whether it is all digits, whether it starts with `08`, and how long it is. Example with the input `0812-3456-789`:

```text
Phone number? 0812-3456-789
Clean number: 08123456789
All digits: True
Starts with 08: True
Length: 11
```

<details>
<summary>Answer 12</summary>

One possible answer:

```python
number = input("Phone number? ")
clean = number.replace(" ", "").replace("-", "")
print("Clean number:", clean)
print("All digits:", clean.isdigit())
print("Starts with 08:", clean.startswith("08"))
print("Length:", len(clean))
```

Output:

```text
Phone number? 0812-3456-789
Clean number: 08123456789
All digits: True
Starts with 08: True
Length: 11
```

A number that starts with `+62` fails two of the checks, because `+` is not a digit and the number does not start with `08`. To combine the three checks into one decision, "valid" or "not valid", you need `and` and `if` from Chapter 8.

</details>

### Mixed review

**13.** (Chapter 6) Predict the output of this program, including the type of each result.

```python
x = 7
y = 2
print(x // y, x % y, x / y, x ** y)
print(type(x / y), type(x // y))
```

<details>
<summary>Answer 13</summary>

Output:

```text
3 1 3.5 49
<class 'float'> <class 'int'>
```

7 = 3 × 2 + 1, so `//` gives 3 and `%` gives 1. Division with `/` always gives a float, while `//` with two ints gives an int.

</details>

**14.** (Chapter 3) The current folder contains the file `notes.txt` and an empty folder `backup`. Write commands that rename `notes.txt` to `old-notes.txt`, copy it to the folder `backup`, and then show what is inside `backup`.

<details>
<summary>Answer 14</summary>

The commands:

```console
$ mv notes.txt old-notes.txt
$ cp old-notes.txt backup/
$ ls backup
old-notes.txt
```

`mv` renames the file because the destination is a new file name in the same folder. `cp` copies it into the folder `backup`, so the file is now in two places.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [CS50P Week 0, Functions, Variables (the part about str)](https://cs50.harvard.edu/python/weeks/0/)
- [Official Python tutorial, 3.1.2 Text](https://docs.python.org/3/tutorial/introduction.html#text)

---

[← Chapter 6](06-variables-data-types-and-input.md) · [All chapters](README.md) · [Chapter 8 →](08-conditionals.md)
