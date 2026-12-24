# Chapter 1. How computers, files, and folders work

[All chapters](README.md) · [Chapter 2 →](02-the-terminal-moving-around-and-looking-inside-folders.md)

> [!NOTE]
> After this chapter, you will be able to explain the main parts of a computer, what a program is, and how data sizes and text are stored.
>
> You will also understand how files and folders are organized. The skills you will use most often later: writing absolute and relative paths to a file, and giving files names that are safe for programming.
>
> **Prerequisites:** none.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [The three main parts of a computer](#the-three-main-parts-of-a-computer)
  - [The operating system as the manager](#the-operating-system-as-the-manager)
  - [Programs: very exact instructions](#programs-very-exact-instructions)
  - [Bits and bytes: units of data size](#bits-and-bytes-units-of-data-size)
  - [Text is stored as numbers](#text-is-stored-as-numbers)
  - [Files: name, extension, and contents](#files-name-extension-and-contents)
  - [Plain text files and Word documents](#plain-text-files-and-word-documents)
  - [Folders and the tree structure](#folders-and-the-tree-structure)
  - [Absolute paths](#absolute-paths)
  - [Relative paths](#relative-paths)
  - [Paths on Windows and macOS](#paths-on-windows-and-macos)
  - [Uppercase and lowercase](#uppercase-and-lowercase)
  - [File names that are safe for programming](#file-names-that-are-safe-for-programming)
  - [Hidden files](#hidden-files)
  - [A text editor for writing code](#a-text-editor-for-writing-code)
- [Worked examples](#worked-examples)
  - [Example 1: Writing an absolute path](#example-1-writing-an-absolute-path)
  - [Example 2: Writing relative paths](#example-2-writing-relative-paths)
  - [Example 3: Calculating sizes](#example-3-calculating-sizes)
  - [Example 4: Naming and organizing folders](#example-4-naming-and-organizing-folders)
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

Every day, programmers tell the computer to open files, save results, and run programs from a particular folder.

If you do not know how to write the address of a file, even the simplest program fails with the message "file not found". This is one of the errors beginners meet most often.

This chapter also gives you a rough picture of what happens inside the computer while a program runs.

Later, in machine learning, you will meet data measured in gigabytes and the question "does this data fit in memory?". This chapter does not use the **terminal** yet, which is a window for typing commands to the computer (Chapter 2).

Think of it as the basic map for all the chapters that follow.

## Core concepts

### The three main parts of a computer

Laptops, phones, and **servers** (computers that serve many users over a network) all have the same three main parts. Picture the kitchen of a food stall.

- The **processor** or **CPU** (*central processing unit*) is the cook. It carries out instructions one by one, very fast: adding, comparing, moving data. A modern processor carries out billions of small instructions per second.
- **Working memory** or **RAM** (*random access memory*) is the kitchen counter. The ingredients being worked on are placed here so the cook can reach them easily. RAM is very fast, but its size is limited, and its contents disappear when the computer is turned off.
- **Storage**, which is an **SSD** or an **HDD** (hard disk), is the cupboard. Its contents stay there even when the power goes out. It is much larger than RAM, but slower to reach.

![Figure 1.1](images/ch01-computer.png)

*Figure 1.1. Data is loaded from storage into RAM and then processed by the CPU, like ingredients going from the cupboard to the counter and then to the cook's hands.*

When you open an app, its program is copied from storage into RAM, and then the CPU reads and carries out its instructions.

When you press "Save", the data in RAM is written to storage. That is why unsaved writing is lost when the power goes out: it was only on the counter, not yet in the cupboard.

### The operating system as the manager

Many programs run at the same time: a browser, a music player, a chat app. The thing that divides the CPU, RAM, and storage among them is the **operating system** (OS), for example Windows, macOS, or Linux. Android and iOS are operating systems for phones.

The operating system is like a head chef who decides which order gets cooked first. It also takes care of the files and folders in storage. Whenever there is an important difference between those three operating systems, this module will mention it.

### Programs: very exact instructions

A **program** is a list of instructions that the computer carries out, one by one, in order. The key word is "exact". The computer does not guess what you mean, and it has no common sense.

For a human, "boil some water" is clear enough. For a computer, you have to say which pot, how much water, and how to tell that the water is boiling.

If one letter is mistyped, the computer does not "just get it". It stops and gives an **error message** that explains what it could not do.

Because the computer is always exact, its results can be trusted: the same instructions always give the same result. Your job is to write instructions as clearly as you can, and then to read error messages calmly.

### Bits and bytes: units of data size

Inside the computer, all data is stored as a series of 0s and 1s. A single 0 or 1 is called a **bit** (from *binary digit*). Eight bits are grouped into one **byte**. One byte can store 256 different values, namely the numbers 0 to 255.

For larger sizes, we use prefixes, as with meters and kilometers:

| Unit | Abbreviation | Size |
|---|---|---|
| kilobyte | KB | 1,000 bytes |
| megabyte | MB | 1,000 KB = 1,000,000 bytes |
| gigabyte | GB | 1,000 MB |
| terabyte | TB | 1,000 GB |

To give you an idea, one page of text is roughly 2 to 3 KB, and one phone photo is around 2 to 5 MB. A laptop usually has 8 to 16 GB of RAM and 256 GB to 1 TB of storage.

You will also come across 1 KB = 1,024 bytes, because computers count in powers of two (2 to the power of 10 = 1,024). Windows counts this way. The difference is small, so this module uses 1,000 for rough calculations.

One more thing: internet speed is usually written in **megabits** per second (Mbps), with a lowercase b. One megabit is one eighth of a megabyte. So a 100 Mbps connection downloads at most about 12.5 MB per second.

### Text is stored as numbers

If all data is numbers, how are letters stored? Each letter is given a number code. Capital A has code 65, B has code 66, and so on. Lowercase a has code 97, and a space is a character too, with code 32.

You can see this with Python, the programming language you will learn starting in Chapter 5. The lines that start with `>>>` are what you type, and the line below each one is Python's answer. You do not need to run this yet. Just look at the results.

```python
>>> ord("A")
65
>>> ord("a")
97
>>> list("Hello".encode())
[72, 101, 108, 108, 111]
```

`ord` gives the number code of a letter. In the third command, `.encode()` turns the text into the series of bytes that the computer stores, and `list` shows that series as numbers. The result shows that "Hello" is stored as five numbers, one byte each.

The most widely used coding rule today is called **UTF-8**. In UTF-8, basic Latin letters, digits, and ordinary punctuation take 1 byte. Accented letters such as é take 2 bytes, and most emoji take 4 bytes.

```python
>>> len("hello".encode())
5
>>> len("é".encode())
2
```

`len` counts length, here the number of bytes. The Enter key is also stored as a character, the **newline**, with code 10. So a file that contains "hello" followed by Enter is 6 bytes, not 5.

### Files: name, extension, and contents

A **file** is a collection of data kept in storage under a name. Photos, songs, documents, and programs are all files. Every file has a name and contents.

A file name usually ends with an **extension**, the part after the last dot. The extension tells you what kind of contents the file has, and the operating system uses it to choose which app opens the file.

| Extension | Contents | Example |
|---|---|---|
| `.txt` | plain text | `notes.txt` |
| `.py` | Python program (text) | `hello.py` |
| `.csv` | table as text, columns separated by commas | `sales.csv` |
| `.jpg`, `.png` | image | `cat.jpg` |
| `.pdf` | print-ready document | `student-card.pdf` |
| `.docx` | Word document | `paper.docx` |

The extension is only part of the name. Renaming `photo.jpg` to `photo.txt` does not turn its contents into text.

Windows and macOS often hide extensions, so it is best to show them. In File Explorer on Windows, use the View menu, then "File name extensions". In Finder on macOS, use Settings, Advanced, then "Show all filename extensions".

### Plain text files and Word documents

A **plain text** file contains only letter codes like the ones above, with no bold, color, or font size. `.txt`, `.py`, and `.csv` files are of this kind.

A Word document (`.docx`) is different. It also contains information about appearance: fonts, colors, images, tables. Everything is packed and compressed, so if you open it as text, all you see is random symbols.

Programs must be written as plain text, because Python reads a `.py` file character by character.

### Folders and the tree structure

To keep things tidy, files are grouped into **folders**, which programmers also call **directories**. A folder can contain files and other folders. A folder inside another folder is called a **subfolder**.

This arrangement has the shape of an upside-down **tree**. At the top is one folder that contains everything, called the **root folder**. On Linux and macOS, the root folder is written as a single slash: `/`.

Every user has a **home folder**, where their personal files are kept. In this module, the sample user is named `alex`, and their home folder is `/home/alex`.

Here is an example of part of the folder tree on Alex's computer. A slash at the end of a name marks a folder.

```text
/
├── home/
│   └── alex/
│       ├── learning/
│       │   ├── notes/
│       │   │   └── shopping.txt
│       │   └── photos/
│       │       └── cat.jpg
│       └── downloads/
│           └── report.pdf
└── tmp/
```

![Figure 1.2](images/ch01-folder-tree.png)

*Figure 1.2. The folder tree on Alex's computer, with absolute paths next to some of the folders and files.*

### Absolute paths

A **path** is the address of a file or folder. You write a path by naming the folders from top to bottom, separated by slashes `/`.

An **absolute path** starts from the root folder, so it always begins with `/`. For the file `shopping.txt` in the tree above, the absolute path is:

```text
/home/alex/learning/notes/shopping.txt
```

Read it from the left: start at the root `/`, enter `home`, then `alex`, `learning`, `notes`, and there you find `shopping.txt`.

The first slash means the root, and the ones after it are only separators. An absolute path always points to the same place, like a full address that includes the name of the city.

### Relative paths

Writing absolute paths all the time is tiring. That is why there is a **current folder** (also called the **working directory**), the folder where you currently "are". Chapter 2 shows how to find out what it is and how to change it.

A **relative path** is written starting from the current folder, so it does not begin with `/`.

If your current folder is `/home/alex/learning`, the relative path to `shopping.txt` is just `notes/shopping.txt`. It is like the directions "from here, take the second alley", which are only right if you give them from the right spot.

There are two special names in paths:

- `.` (one dot) means this folder, that is, the current folder.
- `..` (two dots) means the parent folder, that is, one level up.

From the current folder `/home/alex/learning/photos`, the path to `shopping.txt` is `../notes/shopping.txt`: go up to `learning` with `..`, then down into `notes`. Writing `../..` means going up two levels.

> [!TIP]
> In short:
>
> - Begins with `/`: an absolute path, counted from the root.
> - Does not begin with `/`: a relative path, counted from the current folder.
> - `..` goes up one level, `.` stays in this folder.

### Paths on Windows and macOS

Windows uses the backslash `\` as the separator, and its paths begin with a **drive letter** such as `C:`. On Windows, Alex's home folder is written `C:\Users\Alex`.

Windows readers of this module use **Git Bash** (Chapter 2), which writes paths in the Linux style: the drive letter becomes a folder under the root. So `C:\Users\Alex\learning` is written `/c/Users/Alex/learning`.

On macOS, the home folder is `/Users/alex`. Your own home folder is different from the `/home/alex` in this module, but you read it the same way.

### Uppercase and lowercase

On Linux, `Notes.txt` and `notes.txt` are two different files. A system like this is called **case-sensitive**. Windows and macOS (with their default settings) treat the two names as the same.

Servers that run programs almost always use Linux. So get used to assuming that uppercase and lowercase are always different.

### File names that are safe for programming

A name like `Final Assignment (revision 2)!.docx` is no problem when you click it with a mouse. In the terminal, a name like that is a nuisance: spaces are treated as separators, and parentheses and exclamation marks have special meanings.

Safe rules:

- Use lowercase letters, digits, hyphens `-`, and underscores `_`.
- Do not use spaces. Replace them with `-` or `_`, for example `final-assignment.py` or `final_assignment.py`.
- Avoid other punctuation such as `( ) ! ? & #` and accented letters.
- Use only one dot, before the extension.
- Choose a name that describes the contents: `exam-grades-2026.csv` is better than `data1.csv`.
- For Python programs, use underscores: `calculate_fare.py`. The reason: the name of a Python file will later also be used as a name inside other programs (Chapter 13 and Chapter 14), and names inside Python may not contain hyphens.

### Hidden files

On Linux and macOS, a file or folder whose name starts with a dot, such as `.gitignore` or `.bashrc`, is a **hidden file**. These files do not appear in an ordinary listing. They usually contain program settings, so they are hidden to keep them from being deleted by accident.

In Chapter 2 you will learn how to show them.

### A text editor for writing code

Because programs are plain text, you write them with a **text editor**, not with a **word processor** such as Microsoft Word. A word processor adds information about appearance. It also often changes straight quotes `"` into curly quotes `“ ”`, which Python rejects.

Here is what happens when Python is given curly quotes. The `print` command is not covered until Chapter 5, so just look at the last line.

```python
>>> print(“Hello”)
Traceback (most recent call last):
  ...
SyntaxError: invalid character '“' (U+201C)
```

The last line tells you that a character is not allowed, and it shows the character that was rejected. With straight quotes, `print("Hello")` runs without a problem.

This module recommends **Visual Studio Code** (VS Code), a free text editor for Windows, macOS, and Linux. VS Code colors your code so it is easy to read, shows line numbers, and has a terminal built in.

Chapter 5 explains how to install it. Other editors are fine too, as long as they save files as plain text.

## Worked examples

All the examples in this section use the following folder tree.

```text
/
└── home/
    └── alex/
        ├── college/
        │   ├── statistics/
        │   │   ├── data.csv
        │   │   └── assignment1.py
        │   └── essay.txt
        ├── music/
        │   └── jazz.mp3
        └── downloads/
            └── schedule.pdf
```

### Example 1: Writing an absolute path

Write the absolute path to the file `assignment1.py`.

The plan: start at the root, follow the lines of the tree downward, and note each folder you pass through: `home`, `alex`, `college`, `statistics`. There you find `assignment1.py`.

```text
/home/alex/college/statistics/assignment1.py
```

How to check: the path must begin with `/`, and every folder name in it must appear in the tree, in order from top to bottom. Check the spelling too: `statistics` has no capital letters, and the extension is `.py`.

### Example 2: Writing relative paths

Your current folder is `/home/alex/college/statistics`. Write the relative path to (a) `data.csv`, (b) `essay.txt`, and (c) `jazz.mp3`.

The plan: for each file, find the folder that is the "junction" between the current folder and that file. Go up with `..` until you reach the junction, then go down to the file.

- (a) `data.csv` is in the current folder itself, so the path is simply `data.csv` (or `./data.csv`, which means the same thing).
- (b) `essay.txt` is in `college`, one level up. The path is `../essay.txt`.
- (c) `jazz.mp3` is in `music`. From `statistics` we go up to `college` (one `..`), then to `alex` (two `..`), then down into `music`. The path is `../../music/jazz.mp3`.

How to check: attach the relative path to the end of the current folder, then cross out each `..` together with the folder name just before it. For (c): `/home/alex/college/statistics/../../music/jazz.mp3`. Cross out `statistics/..`, then `college/..`, and what remains is `/home/alex/music/jazz.mp3`, the correct location of the file.

### Example 3: Calculating sizes

A USB flash drive holds 32 GB.

(a) How many 4 MB photos fit on it?

(b) The file `notes.txt` contains two lines, `sweet tea` and `iced tea`, and each line ends with Enter. How many bytes is it?

The plan for (a): convert to the same unit, then divide. 32 GB = 32,000 MB, so the number of photos = 32,000 ÷ 4 = 8,000 photos.

The plan for (b): count the characters, including spaces and newlines. "sweet tea" has 9 characters (the space counts), "iced tea" has 8 characters, and there are 2 newlines. Each ordinary Latin character is 1 byte, so the total is 9 + 8 + 2 = 19 bytes.

How to check: for (a), multiply back: 8,000 × 4 MB = 32,000 MB = 32 GB.

In reality the number is slightly smaller, because some of the space is taken up by the flash drive's own needs. For (b), Python can check it. `\n` is how Python writes the newline character (Chapter 7):

```python
>>> len("sweet tea\niced tea\n".encode())
19
```

### Example 4: Naming and organizing folders

A student keeps these files directly in their home folder: `Statistics Assignment 1.py`, `SHOP sales DATA.csv`, `college notes (important!).txt`. Suggest safe names and a tidier folder structure.

The plan: use lowercase, replace spaces with `_` or `-`, drop the punctuation, then group similar files together.

```text
/home/alex/
└── college/
    ├── statistics/
    │   ├── statistics_assignment_1.py
    │   └── shop-sales.csv
    └── college-notes.txt
```

The Python program uses underscores. The word "important!" is dropped because an exclamation mark is a nuisance in the terminal. Important things are better written inside the file, not in its name.

How to check: ask three things about each name. Does it contain spaces or uppercase letters? Does it contain punctuation other than `-`, `_`, and the dot before the extension?

Can someone else tell what is in it from the name alone? If the answers are no, no, yes, the name is good.

## Partially worked examples

Fill in each `___`, then open the answer below the example. Both examples use the folder tree at the start of the Worked examples section.

### Example A

Your current folder is `/home/alex/music`. Complete the relative paths to `schedule.pdf` and to `assignment1.py`, then check by crossing out `..`.

```text
To schedule.pdf   : ___/downloads/schedule.pdf
To assignment1.py : ../___/statistics/___

Checking assignment1.py:
/home/alex/music/../college/statistics/assignment1.py
cross out "music/.." -> /home/alex/___/statistics/assignment1.py
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `..`; `college`; `assignment1.py`; `college`. The complete result:

```text
To schedule.pdf   : ../downloads/schedule.pdf
To assignment1.py : ../college/statistics/assignment1.py

Checking assignment1.py:
/home/alex/music/../college/statistics/assignment1.py
cross out "music/.." -> /home/alex/college/statistics/assignment1.py
```

</details>

### Example B

Alex's laptop has 512 GB of storage, and 380 GB is already used. Alex wants to store lecture videos of 750 MB each. Complete the following calculation.

```text
Space left        : 512 GB - 380 GB = ___ GB
In MB             : ___ GB x 1,000 = ___ MB
Number of videos  : ___ MB / 750 MB = ___ (rounded down)
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: 132; 132; 132,000; 132,000; 176. Because 132,000 ÷ 750 is exactly 176, nothing needs to be rounded.

```text
Space left        : 512 GB - 380 GB = 132 GB
In MB             : 132 GB x 1,000 = 132,000 MB
Number of videos  : 132,000 MB / 750 MB = 176 (rounded down)
```

</details>

## Common mistakes

**Writing code in a word processor.**

Code typed in Word and then copied into Python often brings curly quotes with it, for example `print(“Hello”)`.

Python rejects it with the message `SyntaxError: invalid character '“' (U+201C)`, as in the text editor section above. The right way: write code in a text editor such as VS Code, with straight quotes: `print("Hello")`.

**Treating uppercase and lowercase as the same.**

A program that opens `Data.csv` will not find the file `data.csv` on Linux. The message usually contains `No such file or directory`. The right way: write the name exactly as it is, and get into the habit of using all lowercase.

**Double extensions.**

On a Windows computer that hides extensions, you rename a text file to `notes.txt`. The original extension is still there but hidden, so the real name is `notes.txt.txt`, and a program that looks for `notes.txt` fails. The right way: turn on the display of extensions in File Explorer or Finder.

**A relative path from the wrong folder.**

The path `notes/shopping.txt` is only right if your current folder is `/home/alex/learning`. From `/home/alex`, that path points to `/home/alex/notes/shopping.txt`, which does not exist. The right way: first ask "which folder am I in?", or use an absolute path.

**Using `\` in Git Bash.**

The path `C:\Users\Alex` copied from Windows does not work in Git Bash, because there `\` has a special meaning. The right way: write `/c/Users/Alex`.

## Recall check

Write your answers without looking, and only then check them against the chapter above.

- Name the three main parts of a computer and their roles in the kitchen analogy. Which one loses its contents when the computer is turned off?
- How many bits are in one byte? How many bytes are in 1 KB, according to the two ways of counting that people use?
- What is the difference between a plain text file and a Word document? Why must a program be plain text?
- What is the difference between an absolute path and a relative path, and how can you tell them apart from the first character?
- What do `.` and `..` mean in a path?
- Name four rules for file names that are safe for programming.

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

Exercises 3, 5, and 9 use the following folder tree.

```text
/
└── home/
    └── alex/
        ├── shop/
        │   ├── reports/
        │   │   ├── january.csv
        │   │   └── february.csv
        │   ├── menu.txt
        │   └── cashier.py
        └── rent/
            ├── bills/
            │   └── electricity.pdf
            └── rules.txt
```

### Easy

**1.** Work out the kind of contents of each file from its extension, and whether the file is plain text: `menu.txt`, `cashier.py`, `january.csv`, `electricity.pdf`, `logo.png`.

<details>
<summary>Answer 1</summary>

Plain text: `menu.txt` (text), `cashier.py` (Python program), `january.csv` (table as text). Not plain text: `electricity.pdf` (print-ready document) and `logo.png` (image). Only plain text files can be read directly in a text editor.

</details>

**2.** Convert the following sizes.

(a) 3 KB to bytes.  
(b) 2.5 MB to KB.  
(c) 4,500 MB to GB. Use 1 KB = 1,000 bytes.

<details>
<summary>Answer 2</summary>

(a) 3,000 bytes.  
(b) 2,500 KB.  
(c) 4.5 GB. Going up one unit means dividing by 1,000, and going down one unit means multiplying by 1,000.

</details>

**3.** Write the absolute path to `february.csv` and to the `bills` folder.

<details>
<summary>Answer 3</summary>

`/home/alex/shop/reports/february.csv` and `/home/alex/rent/bills`. The path of a folder is written the same way as the path of a file. You may add a slash at the end (`/home/alex/rent/bills/`), and it means the same thing.

</details>

**4.** Which of the following names is safe for a Python program file? Explain the problem with the others: `Calculate Salary.py`, `calculate_salary.py`, `calculate-salary!.py`, `CalculateSalary(2).py`.

<details>
<summary>Answer 4</summary>

Only `calculate_salary.py`. `Calculate Salary.py` uses uppercase letters and a space. `calculate-salary!.py` uses an exclamation mark, and hyphens are not a good fit for Python files. `CalculateSalary(2).py` uses uppercase letters and parentheses.

</details>

### Medium

**5.** Your current folder is `/home/alex/shop/reports`. Write the relative path to (a) `cashier.py`, (b) `rules.txt`, (c) `electricity.pdf`.

<details>
<summary>Answer 5</summary>

(a) `../cashier.py`.  
(b) `../../rent/rules.txt`.  
(c) `../../rent/bills/electricity.pdf`. From `reports`, `..` is `shop`, and `../..` is `alex`, where `shop` and `rent` meet.

</details>

**6.** Predict Python's answers below before looking at the answer. The code of the letter A is 65, lowercase a is 97, and the code of each next letter always goes up by one.

```text
>>> ord("C")
>>> ord("c")
>>> len("ride".encode())
>>> list("Ab".encode())
```

<details>
<summary>Answer 6</summary>

Python's answers:

```python
>>> ord("C")
67
>>> ord("c")
99
>>> len("ride".encode())
4
>>> list("Ab".encode())
[65, 98]
```

C is two letters after A, so 65 + 2 = 67. In the same way, c = 99 and b = 98. The word "ride" has four ordinary Latin letters, so it is 4 bytes.

</details>

**7.** A phone has 6 GB of free space. One song is 4 MB, and one video is 300 MB. The owner wants to store 5 videos. How many songs still fit after that?

<details>
<summary>Answer 7</summary>

1,125 songs. The free space is 6 GB = 6,000 MB. Five videos use 5 × 300 = 1,500 MB, which leaves 4,500 MB. The number of songs = 4,500 ÷ 4 = 1,125.

</details>

**8.** Write the Windows path `C:\Users\Alex\Documents\rent\rules.txt` the way Git Bash writes it. Then write the matching path for the user `alex` on macOS, if the `rent` folder is directly in their home folder.

<details>
<summary>Answer 8</summary>

Git Bash: `/c/Users/Alex/Documents/rent/rules.txt`. macOS: `/Users/alex/rent/rules.txt`. The drive letter `C:` becomes `/c`, and each `\` becomes `/`.

</details>

### Challenging

**9.** A friend wrote the following paths. Their current folder is `/home/alex/rent`. Which ones are wrong? Explain and fix them.

```text
(a) bills/electricity.pdf
(b) /bills/electricity.pdf
(c) ../shop/menu.txt
(d) ../../shop/cashier.py
(e) home/alex/rent/rules.txt
```

<details>
<summary>Answer 9</summary>

(a) Correct.

(b) Wrong: it begins with `/`, so it is looked up from the root, but `/bills` does not exist. Fix: `bills/electricity.pdf`.

(c) Correct: `..` from `rent` is `alex`.

(d) Wrong: `../..` from `rent` is `/home`, and `/home/shop` does not exist. Fix: `../shop/cashier.py`.

(e) Wrong: without a `/` in front, this path is read as a relative path and becomes `/home/alex/rent/home/alex/rent/rules.txt`. Fix: `/home/alex/rent/rules.txt` or simply `rules.txt`.

</details>

**10.** The file `shopping.txt` contains the following three lines, and each line ends with Enter. How many bytes is it in UTF-8? Show your calculation.

```text
sugar 1 kg
coffee
dish soap
```

<details>
<summary>Answer 10</summary>

28 bytes. "sugar 1 kg" has 10 characters, "coffee" has 6, "dish soap" has 9, plus 3 newlines: 10 + 6 + 9 + 3 = 28. Latin letters, digits, and spaces are 1 byte each. Checking with Python:

```python
>>> len("sugar 1 kg\ncoffee\ndish soap\n".encode())
28
```

</details>

**11.** Your downloads folder contains `IMG 2026 01 05.JPG`, `Thesis FINAL really done.docx`, `cashier program (new).py`, `sales data March.csv`, and `sales data April.csv`. Give them safe names, then arrange them into the folders `photos/`, `college/`, and `shop/` under `/home/alex`. Draw the tree.

<details>
<summary>Answer 11</summary>

One good answer:

```text
/home/alex/
├── photos/
│   └── img-2026-01-05.jpg
├── college/
│   └── thesis.docx
└── shop/
    ├── cashier_program.py
    ├── sales-2026-03.csv
    └── sales-2026-04.csv
```

All the names are lowercase with no spaces or punctuation marks that cause trouble. The months are written as numbers so the files sort in the right order.

The words "FINAL really done" and "(new)" are dropped, because versions are better tracked with Git (Chapter 15). Other names are also correct as long as they follow the same rules.

</details>

**12.** Alex works on Linux and has two files in one folder: `Report.txt` (the January report) and `report.txt` (the February report). Alex copies the folder to a Windows laptop. What will probably happen, and why? How can it be prevented?

<details>
<summary>Answer 12</summary>

Windows treats `Report.txt` and `report.txt` as the same name, because it is not case-sensitive. While copying, Windows will ask whether one file may overwrite the other, or one of the reports gets overwritten without anyone noticing.

Prevent this with names that are clearly different and all lowercase, for example `report-january.txt` and `report-february.txt`.

</details>

### Mixed review

**13.** (Chapter 1, the part about computers) Decide whether each statement is true or false, then correct the false ones.

(a) The CPU reads the instructions of a running program from RAM.  
(b) A laptop with 8 GB of RAM and a 512 GB SSD can store at most 8 GB of files.  
(c) An operating system is just another app, like a browser.  
(d) Writing that has been saved is still there after the computer is turned off.

<details>
<summary>Answer 13</summary>

(a) True.  
(b) False: files are kept in storage, so up to about 512 GB is possible; RAM is only a temporary workspace.  
(c) False: the operating system is the manager that divides the CPU, RAM, and storage among all the apps.  
(d) True, because the writing is already in storage.

</details>

**14.** (Chapter 1, the part about programs) The instructions for a kitchen robot read: "Take the noodles. Heat water. Put in the noodles when it is hot. Wait a moment. Serve." Name at least three parts that are too vague for a computer, then rewrite the instructions more exactly.

<details>
<summary>Answer 14</summary>

The vague parts include: which noodles and how many packs, how much water, what "hot" means, and how long "a moment" is.

A more exact version: "Take 1 pack of noodles from the second shelf. Fill the small pot with 400 ml of water. Turn on the stove. Wait until the water boils. Put in the noodles. Wait 3 minutes. Turn off the stove. Pour into a bowl."

Other answers are correct as long as every step can be carried out without guessing.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [The Missing Semester 2026, Course Overview + Introduction to the Shell (the parts about paths and files)](https://missing.csail.mit.edu/2026/course-shell/)

---

[All chapters](README.md) · [Chapter 2 →](02-the-terminal-moving-around-and-looking-inside-folders.md)
