# Chapter 4. The terminal: combining commands

[← Chapter 3](03-the-terminal-managing-files-and-folders.md) · [All chapters](README.md) · [Chapter 5 →](05-your-first-python-program.md)

> [!NOTE]
> After this chapter, you will be able to send a command's input and output to and from files, and then join several small commands with pipes into one powerful tool.
>
> You will be able to search, cut, sort, and count the contents of text files such as a small shop's sales data, use shell variables, and write your first shell script.
>
> **Prerequisites:** Chapters 1 to 3, especially paths, `cd`, `ls`, `echo`, `cat`, `head`, `tail`, and redirection with `>` and `>>`.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Three streams: input, output, and errors](#three-streams-input-output-and-errors)
  - [Redirection: `>`, `>>`, `2>`, and `<`](#redirection---2-and-)
  - [Sample data: a shop's sales in CSV](#sample-data-a-shops-sales-in-csv)
  - [Counting with `wc`](#counting-with-wc)
  - [Finding lines with `grep`](#finding-lines-with-grep)
  - [Cutting out columns with `cut`](#cutting-out-columns-with-cut)
  - [Pipes: output becomes input](#pipes-output-becomes-input)
  - [Sorting with `sort`](#sorting-with-sort)
  - [Removing repeats with `uniq`](#removing-repeats-with-uniq)
  - [Putting it all together: the best-selling item](#putting-it-all-together-the-best-selling-item)
  - [Finding files with `find`](#finding-files-with-find)
  - [Shell variables and environment variables](#shell-variables-and-environment-variables)
  - [Why commands can be found](#why-commands-can-be-found)
  - [Exit codes: success or failure](#exit-codes-success-or-failure)
  - [Your first shell script](#your-first-shell-script)
- [Worked examples](#worked-examples)
  - [Example 1: A summary of tea sales](#example-1-a-summary-of-tea-sales)
  - [Example 2: The largest transactions](#example-2-the-largest-transactions)
  - [Example 3: The most frequent word](#example-3-the-most-frequent-word)
  - [Example 4: A sales report script](#example-4-a-sales-report-script)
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

Each terminal command is usually good at only one thing. `sort` sorts, `wc` counts, `grep` searches. The power of the terminal appears when these small commands are connected: the output of one becomes the input of the next.

With a single line, you can answer a question like "which item was bought most often this month?" without writing a program.

Programmers work this way every day to check error logs, search for code across hundreds of files, or take a quick look at some data.

In machine learning, the first step before training a model is getting to know the data: how many rows it has, which columns there are, which values appear often.

The commands in this chapter are the fastest way to peek at data like that. Shell scripts are also the beginning of automation: work that you repeat every day only has to be written once.

## Core concepts

### Three streams: input, output, and errors

Every program that runs in the terminal has three channels for data, called **streams**:

- **Standard input** (stdin for short): where the program reads data. Usually the keyboard.
- **Standard output** (stdout): where the program writes its results. Usually the screen.
- **Standard error** (stderr): where the program writes error messages and warnings. Usually the screen as well.

![Figure 4.1](images/ch04-three-streams.png)

*Figure 4.1. Every program has one input stream and two output streams; without redirection, all three are connected to the keyboard and the screen.*

Because stdout and stderr both appear on the screen, they look mixed together. In fact they are separate channels. Let's prove it. Set up a working folder for this chapter:

```console
$ mkdir shop
$ cd shop
$ echo "hello" > greet.txt
$ ls greet.txt missing.txt
ls: cannot access 'missing.txt': No such file or directory
greet.txt
```

`ls` writes `greet.txt` to stdout and the error message to stderr. Now redirect stdout to a file with `>`:

```console
$ ls greet.txt missing.txt > result.txt
ls: cannot access 'missing.txt': No such file or directory
$ cat result.txt
greet.txt
```

The error message still appears on the screen, because `>` only diverts stdout. This is why stderr is useful: you still see problems, even when the normal results are saved to a file.

### Redirection: `>`, `>>`, `2>`, and `<`

In Chapter 3 you used `>` (overwrite) and `>>` (append). For stderr, the symbol is `2>`. The 2 is the number of the stderr channel. Stdin is number 0 and stdout is number 1, so `>` is really short for `1>`.

```console
$ ls greet.txt missing.txt > result.txt 2> errors.txt
$ cat result.txt
greet.txt
$ cat errors.txt
ls: cannot access 'missing.txt': No such file or directory
```

This time the screen stays empty, because each stream is diverted to its own file. Sometimes you want to throw error messages away completely.

For that there is a special file, `/dev/null`, a kind of black hole: anything written to it vanishes at once. For example, `ls greet.txt missing.txt 2> /dev/null` shows only `greet.txt`.

The opposite direction is `<`, which takes stdin from a file instead of from the keyboard. The command `wc` (from *word count*) with the option `-l` (*lines*) counts lines. Compare two ways of giving it data:

```console
$ wc -l greet.txt
1 greet.txt
$ wc -l < greet.txt
1
```

In the first way, `wc` opens the file itself, so it knows the name and prints it too. In the second way, the shell opens the file and feeds its contents through stdin. `wc` only sees a stream of text without a name.

What happens if you run `wc -l` with no file and no `<`? The command waits for you to type. Type a few lines, then press Ctrl+D on an empty line to mark the end of the input. Ctrl+C (Chapter 2) cancels the command altogether.

### Sample data: a shop's sales in CSV

For the rest of this chapter we will use the sales records of a small food shop. The file is in **CSV** format (*comma-separated values*). Each line is one transaction, and the columns are separated by commas. The first line is the **header**, which holds the column names.

Create the file `sales.csv` in the `shop` folder with your editor (Chapter 3), then copy the contents exactly as shown below. Notice that the numbers in the data are written without a thousands separator, as is usual in computing.

```console
$ cat sales.csv
date,item,quantity,total
2026-12-01,coffee,2,10000
2026-12-01,tea,1,4000
2026-12-01,fritters,5,5000
2026-12-02,coffee,3,15000
2026-12-02,noodles,1,12000
2026-12-02,tea,2,8000
2026-12-03,coffee,1,5000
2026-12-03,tea,3,12000
2026-12-03,fritters,10,10000
2026-12-04,coffee,4,20000
2026-12-04,tea,1,4000
2026-12-04,coffee,2,10000
```

The columns are the date, the name of the item, how many were sold, and the total price in rupiah. The second line means: on December 1, 2026, 2 coffees were sold for a total of Rp10,000 (Rp is the Indonesian rupiah).

### Counting with `wc`

Without options, `wc` prints three numbers: the number of lines, the number of words, and the number of bytes. The option `-l` picks only the lines, and `-w` (*words*) only the words.

```console
$ wc sales.csv
 13  13 326 sales.csv
$ wc -l sales.csv
13 sales.csv
```

This file has 13 lines: one header and 12 transactions. To `wc`, a "word" is a piece of text separated by spaces or newlines.

Because these CSV lines contain no spaces, each line counts as one word. On a Mac, the numbers printed by `wc` have extra spaces in front, but the values are the same.

### Finding lines with `grep`

The command `grep` shows the lines that contain a pattern. Its name comes from an old command, *global regular expression print*, but for now just think of the pattern as the word you are looking for.

```console
$ grep tea sales.csv
2026-12-01,tea,1,4000
2026-12-02,tea,2,8000
2026-12-03,tea,3,12000
2026-12-04,tea,1,4000
```

Some options that are used often:

- `-c` (*count*): only count the lines that match.
- `-n` (*number*): add the line number in front of each result.
- `-i` (*ignore case*): treat uppercase and lowercase letters as the same.
- `-v` (*invert*): the opposite, show the lines that do **not** match.
- `-r` (*recursive*): search every file in a folder and its subfolders.

```console
$ grep -c coffee sales.csv
5
$ grep -n noodles sales.csv
6:2026-12-02,noodles,1,12000
$ grep -c COFFEE sales.csv
0
$ grep -ci COFFEE sales.csv
5
$ grep -v 2026-12-0 sales.csv
date,item,quantity,total
```

Options can be combined, like `-ci` above. The last command looks for lines that do not contain `2026-12-0`, and the only one turns out to be the header.

### Cutting out columns with `cut`

The command `cut` takes certain columns from every line. The option `-d` (*delimiter*) names the character that separates the columns, and `-f` (*fields*) gives the column numbers. The first column is number 1.

```console
$ cut -d , -f 2 sales.csv
item
coffee
tea
fritters
coffee
noodles
tea
coffee
tea
fritters
coffee
tea
coffee
$ cut -d , -f 1,4 sales.csv | head -n 3
date,total
2026-12-01,10000
2026-12-01,4000
```

Several column numbers are separated by commas, as in `1,4`. But look at the `|` sign in the second command. That is the next topic.

### Pipes: output becomes input

The `|` sign is called a **pipe**. A pipe connects the stdout of the command on its left to the stdin of the command on its right.

In `cut -d , -f 1,4 sales.csv | head -n 3`, the result of `cut` does not appear on the screen. It flows into `head`, and only the first three lines are printed in the end.

Pipes save you from needing temporary files. Without a pipe, you would have to write `cut ... > temp.txt`, then `head -n 3 temp.txt`, and then delete `temp.txt`.

One more trick is useful for CSV files. The option `tail -n +2` means "start at line 2 and go to the end", so the header is thrown away:

```console
$ tail -n +2 sales.csv | wc -l
12
```

So there are 12 transactions. Notice the `+` sign: `tail -n 2` takes the last two lines, while `tail -n +2` takes everything from the second line on.

### Sorting with `sort`

The command `sort` sorts lines. By default, `sort` orders them like a dictionary, character by character. For numbers, that can be misleading. Create a small file with a few prices:

```console
$ cat prices.txt
12000
4000
25000
800
5000
$ sort prices.txt
12000
25000
4000
5000
800
$ sort -n prices.txt
800
4000
5000
12000
25000
$ sort -nr prices.txt
25000
12000
5000
4000
800
```

Without `-n`, `12000` is considered smaller than `4000`, because the first character `1` is smaller than `4`. The option `-n` (*numeric*) tells `sort` to read the numeric values. The option `-r` (*reverse*) reverses the order, from largest to smallest.

### Removing repeats with `uniq`

The command `uniq` removes identical lines that are **next to each other**, so that only one is left. With the option `-c` (*count*), `uniq` also prints how many times the line appeared.

The key words are "next to each other": `uniq` only compares a line with the line right above it. That is why the data is almost always sorted with `sort` first.

### Putting it all together: the best-selling item

Now let's answer the question from the start of the chapter: which item was bought most often? Build the pipeline step by step and look at the result of each step. This is a good way to work: add one command, check, and only then add the next.

```console
$ tail -n +2 sales.csv | cut -d , -f 2 | sort
coffee
coffee
coffee
coffee
coffee
fritters
fritters
noodles
tea
tea
tea
tea
$ tail -n +2 sales.csv | cut -d , -f 2 | sort | uniq -c
      5 coffee
      2 fritters
      1 noodles
      4 tea
$ tail -n +2 sales.csv | cut -d , -f 2 | sort | uniq -c | sort -nr
      5 coffee
      4 tea
      2 fritters
      1 noodles
```

Read the last pipeline from left to right. Drop the header, take the item column, sort it so that identical names sit together, count each group, then sort the counts from largest to smallest.

The answer: coffee, with 5 transactions. On a Mac, the number of spaces in front of the counts from `uniq -c` is slightly different.

![Figure 4.2](images/ch04-pipe.png)

*Figure 4.2. Data flows through the pipe from one command to the next, and each command changes it a little.*

### Finding files with `find`

The command `find` walks through a folder and all of its subfolders, then prints the paths of the files that match. Its basic form is `find folder -name "pattern"`. The pattern uses the wildcards from Chapter 3.

```console
$ mkdir -p archive/november archive/december
$ echo "2026-11-30,noodles,2,24000" > archive/november/month-end.csv
$ echo "2026-12-05,coffee,1,5000" > archive/december/month-start.csv
$ touch archive/december/notes.txt
$ find archive -name "*.csv" | sort
archive/december/month-start.csv
archive/november/month-end.csv
$ grep -r noodles archive
archive/november/month-end.csv:2026-11-30,noodles,2,24000
```

The quotes around `"*.csv"` are important. Without them, the shell may expand the wildcard first, when it is `find` that should do it.

We add `| sort` because `find` prints its results in the order they are stored on disk, which can differ from one computer to another.

Notice the result of `grep -r` too: each line starts with the name of the file where the pattern was found.

### Shell variables and environment variables

The shell can store a value in a **variable** (a name that refers to a value). Write the name, an `=` sign, and the value, with **no spaces** around the `=`. To use the value, write `$` in front of the name.

```console
$ name="Alex"
$ echo "Hello, $name"
Hello, Alex
$ echo 'Hello, $name'
Hello, $name
$ datafile="sales.csv"
$ wc -l "$datafile"
13 sales.csv
```

Notice the difference between the quotes. Inside double quotes, `$name` is replaced by its value. Inside single quotes, every character is left as it is. Make a habit of writing `"$datafile"` with double quotes, so that a value containing spaces is still read as one argument.

Variables that you create like this live only in that terminal window and disappear when the terminal is closed.

There are also **environment variables**, which the shell passes on to every program it runs. Some are available from the moment the terminal opens, and their names are written in capital letters:

```console
$ echo $HOME
/home/alex
$ echo $PATH
...:/usr/bin:/bin
```

`$HOME` is your home folder, which is also used by `cd` without an argument and by `~`. `$PATH` holds a list of folders separated by colons. Its contents differ on every computer, so here we replaced the first part with `...`.

You can turn a variable of your own into an environment variable with `export`, for example `export CITY="Bandung"`.

### Why commands can be found

When you type `ls`, how does the shell know where the program is? The shell checks the folders in `$PATH` one by one, from left to right. The first program named `ls` that it finds is the one that runs. The command `which` tells you the location:

```console
$ which ls
/usr/bin/ls
```

On a Mac the result may be `/bin/ls`. If you make a typo, for example `pyhton3`, the shell does not find that program in any of the folders and answers `bash: pyhton3: command not found`. On a Mac, the message reads `zsh: command not found: pyhton3`.

The same message appears when a program is installed but its folder is not listed in `$PATH`. You may run into this in Chapter 5, when you install Python.

### Exit codes: success or failure

Every command that finishes leaves behind a number called the **exit code**. The number 0 means success, and any other number means there was a problem.

The special variable `$?` holds the exit code of the command that has **just** finished. The `;` sign separates two commands on one line, so `echo $?` runs right after the first command.

```console
$ ls greet.txt; echo $?
greet.txt
0
$ ls missing.txt; echo $?
ls: cannot access 'missing.txt': No such file or directory
2
$ grep milk-tea sales.csv; echo $?
1
```

`grep` gives code 1 when it finds nothing. The number for a failure can differ between commands and between systems (on a Mac, a failed `ls` gives 1), but 0 always means success.

Exit codes can be used to make decisions. The `&&` sign runs the second command only if the first one succeeds:

```console
$ grep -c noodles sales.csv && echo "Noodles have been sold."
1
Noodles have been sold.
$ grep -c meatballs sales.csv && echo "Meatballs have been sold."
0
```

In the second example, `grep` prints 0 and then exits with code 1, so `echo` does not run.

### Your first shell script

If you use a series of commands often, save it in a file. A text file that contains shell commands is called a **shell script**, and its name usually ends in `.sh`. Create the file `hello.sh` in the `shop` folder with your editor, with these contents:

```bash
#!/bin/bash
# First script: greet and show the current folder
echo "Hello! This script is run by:"
whoami
echo "Current folder:"
pwd
```

The first line, `#!/bin/bash`, is called the **shebang**. It tells the operating system that this file must be run with the program `/bin/bash`.

The second line is a **comment**: the shell ignores all text after `#`, and its purpose is to explain the code to humans. The other lines run in order from top to bottom, exactly as if you had typed them yourself.

The first way to run it is to hand the file to `bash`:

```console
$ bash hello.sh
Hello! This script is run by:
alex
Current folder:
/home/alex/shop
$ ls -l hello.sh
-rw-r--r-- 1 alex alex 133 ... hello.sh
$ chmod +x hello.sh
$ ls -l hello.sh
-rwxr-xr-x 1 alex alex 133 ... hello.sh
$ ./hello.sh
Hello! This script is run by:
alex
Current folder:
/home/alex/shop
```

The second way takes two steps. The command `chmod +x` (from *change mode*, add *execute* permission) gives the file permission to be run. In the output of `ls -l`, the letter `x` appears in the permissions column. After that, you can run the file with `./hello.sh`.

Why do you need the `./`? Remember that the shell looks for commands only in the folders of `$PATH`, and the current folder is usually not one of them. `./hello.sh` is a relative path that points exactly to the file in this folder.

In Git Bash for Windows, file permissions work differently: `chmod +x` has almost no effect, and scripts that start with a shebang can usually be run with `./` right away. The `bash hello.sh` way works on every system.

Here is a summary of the tools in this chapter:

| Sign or command | Meaning |
|---|---|
| `>`, `>>`, `2>`, `<` | redirect stdout (overwrite, append), stderr, and stdin |
| pipe (a vertical bar between two commands) | stdout of the left command becomes stdin of the right command |
| `wc -l`, `wc -w` | count lines, count words |
| `grep pattern` | lines that contain the pattern (`-c -n -i -v -r`) |
| `cut -d , -f 2` | take column 2, with a comma as separator |
| `sort`, `sort -n`, `sort -r` | sort like a dictionary, as numbers, in reverse |
| `uniq`, `uniq -c` | remove identical neighboring lines, counting them as well |
| `find folder -name "pattern"` | find files by name |
| `name="value"`, `$name` | create and use a variable |
| `$?`, `;`, `&&` | exit code, two commands on one line, continue if successful |

## Worked examples

### Example 1: A summary of tea sales

**Problem.** The shop owner wants a file `summary.txt` that records the total number of transactions and the number of tea transactions.

**Plan.** Count the transactions with `tail -n +2` and `wc -l`. Count the tea transactions with `grep -c`. Write the headings and numbers to the file: the first line with `>`, the rest with `>>`.

```console
$ echo "Number of transactions:" > summary.txt
$ tail -n +2 sales.csv | wc -l >> summary.txt
$ echo "Tea transactions:" >> summary.txt
$ grep -c tea sales.csv >> summary.txt
$ cat summary.txt
Number of transactions:
12
Tea transactions:
4
```

**Explanation.** Pipes and redirection can be used together. In the second line, the final output of `wc` is appended to the file instead of going to the screen.

**Check.** Count by hand from the result of `grep tea sales.csv` above: there are indeed four lines.

Be careful, `grep -c tea` also counts other items whose names contain "tea", such as "milk tea". That does not happen with this data, but always look at the matching lines before you trust the count.

### Example 2: The largest transactions

**Problem.** What are the three largest transaction totals, and when did the largest transaction take place?

**Plan.** Take the total column (column 4) without the header, sort it as numbers from largest to smallest, and take the top three. Then use `grep` to find the line that contains the largest number.

```console
$ tail -n +2 sales.csv | cut -d , -f 4 | sort -nr | head -n 3
20000
15000
12000
$ grep ,20000 sales.csv
2026-12-04,coffee,4,20000
```

**Explanation.** Without `-n`, `sort` would treat `4000` as larger than `20000`, as you saw in the section on `sort`. In `grep`, we write `,20000` with a comma in front.

The comma makes sure that `20000` is at the start of a column, so that a number like `120000` does not match as well.

**Check.** There are two transactions worth 12000 (noodles and tea), but only one is shown because we limited the output to three lines. If you want equal values to appear as a single line, insert `uniq` after `sort -nr`.

### Example 3: The most frequent word

**Problem.** The shop collected five customer reviews in the file `reviews.txt`. Which word do customers use most often?

**Plan.** `sort` and `uniq` work line by line, so we need one word per line. The command `tr` (from *translate*) replaces every occurrence of one character with another character.

We replace every space with a newline, written `"\n"`. `tr` only reads from stdin, so we feed it the file with `<`.

```console
$ cat reviews.txt
coffee tasty and cheap
sweet tea needs ice
milk coffee very tasty
fritters tasty and warm
bitter coffee but tasty
$ wc -w reviews.txt
20 reviews.txt
$ tr " " "\n" < reviews.txt | head -n 5
coffee
tasty
and
cheap
sweet
$ tr " " "\n" < reviews.txt | sort | uniq -c | sort -nr | head -n 3
      4 tasty
      3 coffee
      2 and
```

**Explanation.** The third step proves that `tr` really does break the sentences into one word per line. The last step is the same pattern as for the best-selling item: sort, count, sort the counts, take the top.

**Check.** There are 20 words according to `wc -w`. Try replacing `head -n 3` with `wc -l`: the result is the number of different words.

Edge case: if the reviews contain capital letters or punctuation, `Tasty` and `tasty,` are counted as different words. Real data usually has to be cleaned first.

### Example 4: A sales report script

**Problem.** Every afternoon the shop owner wants a short report: the number of transactions and the three best-selling items. The owner does not want to type a long pipeline every day.

**Plan.** Put the commands we have already tested into a script, `report.sh`. Store the name of the data file in a variable so that it is easy to change. Give the script permission to run with `chmod +x`, then run it.

The contents of `report.sh`:

```bash
#!/bin/bash
# report.sh: summary of the shop's sales
datafile="sales.csv"

echo "Report from file $datafile"
echo "Number of transactions:"
tail -n +2 "$datafile" | wc -l
echo "Items bought most often:"
tail -n +2 "$datafile" | cut -d , -f 2 | sort | uniq -c | sort -nr | head -n 3
```

```console
$ chmod +x report.sh
$ ./report.sh
Report from file sales.csv
Number of transactions:
12
Items bought most often:
      5 coffee
      4 tea
      2 fritters
$ ./report.sh > report-today.txt
$ head -n 1 report-today.txt
Report from file sales.csv
```

**Explanation.** All of the script's output is stdout, so it can be redirected to a file like that of any other command. The variable `datafile` is used three times. If tomorrow's data is called `sales-january.csv`, you only have to change one line.

**Check.** Compare the script's result with the pipeline results in the earlier sections: they are the same.

For an edge case, create a CSV file that contains only the header line, change the variable `datafile`, and run the script again. It should report 0 transactions and an empty list of items.

## Partially worked examples

Fill in each `___`, run the commands in the `shop` folder, then open the answer below the example.

### Example A

You want to save a list of the names of the items that have been sold, each one once, to the file `items.txt`.

```console
$ tail -n +2 sales.csv | cut -d , -f ___ | ___ | uniq ___ items.txt
$ cat items.txt
coffee
fritters
noodles
tea
$ ___ -l items.txt
4 items.txt
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `2`; `sort`; `>`; `wc`.

```console
$ tail -n +2 sales.csv | cut -d , -f 2 | sort | uniq > items.txt
$ cat items.txt
coffee
fritters
noodles
tea
$ wc -l items.txt
4 items.txt
```

</details>

### Example B

The script `check-archive.sh` prints a list of the CSV files in the archive folder and how many there are.

```bash
#!/bin/bash
folder="archive"
echo "CSV files in $folder:"
find "___" -name ___ | sort
echo "Count:"
find "$folder" -name "*.csv" | ___
```

The expected output when you run it with `bash check-archive.sh`:

```text
CSV files in archive:
archive/december/month-start.csv
archive/november/month-end.csv
Count:
2
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `$folder`; `"*.csv"`; `wc -l`.

```bash
#!/bin/bash
folder="archive"
echo "CSV files in $folder:"
find "$folder" -name "*.csv" | sort
echo "Count:"
find "$folder" -name "*.csv" | wc -l
```

```console
$ bash check-archive.sh
CSV files in archive:
archive/december/month-start.csv
archive/november/month-end.csv
Count:
2
```

</details>

## Common mistakes

**Sorting numbers without `-n`.**

`sort prices.txt` puts `12000` above `4000`, because `sort` compares characters like a dictionary. For numbers, always use `sort -n`, or `sort -nr` for largest to smallest.

**Using `uniq` without `sort`.**

`cut -d , -f 2 sales.csv | uniq -c` prints `1 coffee`, `1 tea`, and so on, because identical names are not next to each other. `uniq` only compares neighboring lines. The correct form: `... | sort | uniq -c`.

**Spaces around `=` in a variable.**

`name = "Alex"` gives `bash: name: command not found`. With the spaces, the shell thinks `name` is a command with two arguments, `=` and `Alex`. The correct form: `name="Alex"`, without spaces.

**Forgetting the quotes around a `find` pattern.**

If the current folder contains one CSV file, the shell turns `find . -name *.csv` into `find . -name sales.csv`. The result is only files with exactly that name.

If there are two CSV files, you get an error that starts with `find: paths must precede expression`. The correct form: `find . -name "*.csv"`.

**Running a script without `./` or without permission.**

Typing just `hello.sh` gives `bash: hello.sh: command not found`, because the current folder is not in `$PATH`. Typing `./hello.sh` before `chmod +x` gives `bash: ./hello.sh: Permission denied`. Run `chmod +x hello.sh` first, or use `bash hello.sh`.

**Redirecting output to the file that is being read.**

Suppose you want to sort a file in place:

```console
$ sort prices.txt > prices.txt
$ cat prices.txt
$ wc -l prices.txt
0 prices.txt
```

The file is empty. The shell sets up `> prices.txt` first, which empties the file at once, and only then does `sort` read it. The correct way: write to another file, for example `sort -n prices.txt > prices-sorted.txt`, then rename it with `mv` if you need to.

## Recall check

Write your answers without looking, and only then check them against the sections above.

- Name the three standard streams and what each one is connected to by default.
- What is the difference between `>`, `>>`, `2>`, and `<`?
- What does the `|` sign do?
- Why does `sort` usually come before `uniq -c`?
- What does the variable `$PATH` contain, and what does it have to do with the message `command not found`?
- What does exit code 0 mean, and how do you see it?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Explain in your own words what happens to stdout and stderr when you run `ls greet.txt missing.txt > result.txt`. Which one goes into the file and which one appears on the screen?

<details>
<summary>Answer 1</summary>

Stdout (the list of files that exist, which is `greet.txt`) goes into `result.txt`. Stderr (the message `ls: cannot access 'missing.txt': No such file or directory`) still appears on the screen, because `>` only redirects stdout.

</details>

**2.** Without running it, predict the output of `echo "coffee tea milk coffee" | wc -w`.

<details>
<summary>Answer 2</summary>

`4`. The text contains four pieces separated by spaces, and `wc -w` reads stdin from the pipe.

```console
$ echo "coffee tea milk coffee" | wc -w
4
```

</details>

**3.** The file `guests.txt` contains fifteen names, one per line. Write a command that counts the names, and write down the output you expect.

<details>
<summary>Answer 3</summary>

`wc -l guests.txt`, with the output `15 guests.txt`. Another way, `wc -l < guests.txt`, prints only `15`.

```console
$ wc -l guests.txt
15 guests.txt
```

</details>

**4.** Write a command that shows all the lines of `sales.csv` that contain the word `fritters`, together with their line numbers.

<details>
<summary>Answer 4</summary>

`grep -n fritters sales.csv`.

```console
$ grep -n fritters sales.csv
4:2026-12-01,fritters,5,5000
10:2026-12-03,fritters,10,10000
```

</details>

### Medium

**5.** Write one pipeline that shows each date in `sales.csv` only once, without the header line. The expected output is four dates, 2026-12-01 to 2026-12-04.

<details>
<summary>Answer 5</summary>

Take column 1 without the header, then remove the repeats.

```console
$ tail -n +2 sales.csv | cut -d , -f 1 | sort | uniq
2026-12-01
2026-12-02
2026-12-03
2026-12-04
```

Because this data is already arranged by date, you could actually skip `sort`. Writing it anyway is a safe habit.

</details>

**6.** The file `grades.txt` contains four lines: `75`, `100`, `9`, and `80`. Predict the output of `sort grades.txt` and `sort -n grades.txt`.

<details>
<summary>Answer 6</summary>

`sort` gives `100`, `75`, `80`, `9`. `sort -n` gives `9`, `75`, `80`, `100`.

```console
$ sort grades.txt
100
75
80
9
$ sort -n grades.txt
9
75
80
100
```

Without `-n`, the lines are compared character by character: `1` is smaller than `7`, `8`, and `9`.

</details>

**7.** Find and fix the mistake. Someone wants to take the item column from `sales.csv` and types `cut -f 2 sales.csv`, but what gets printed is every whole line, unchanged. Why?

<details>
<summary>Answer 7</summary>

Without `-d`, `cut` assumes that the column separator is the tab character. Because the CSV lines contain no tabs, each line is treated as one whole column and printed as it is. The correct form: `cut -d , -f 2 sales.csv`.

</details>

**8.** Write one command that runs `ls sales.csv missing.csv` without showing anything on the screen. The list of files must go into `result.txt`, and the error message into `errors.txt`.

<details>
<summary>Answer 8</summary>

`ls sales.csv missing.csv > result.txt 2> errors.txt`.

```console
$ ls sales.csv missing.csv > result.txt 2> errors.txt
$ cat result.txt
sales.csv
$ cat errors.txt
ls: cannot access 'missing.csv': No such file or directory
```

</details>

### Challenging

**9.** The shop owner wants to know how many coffee transactions took place on 2026-12-04. Write one pipeline that answers with a single number. Hint: `grep` can be used twice in one pipeline. The answer is 2.

<details>
<summary>Answer 9</summary>

Filter by date, then filter by coffee, then count.

```console
$ grep 2026-12-04 sales.csv | grep -c coffee
2
```

Another correct way: `grep 2026-12-04 sales.csv | grep coffee | wc -l`.

</details>

**10.** The file `poem.txt` contains three lines: `sweet mango sweet guava`, `mango picked from the garden`, and `buy mango at a market`. Write a pipeline that shows the two most frequent words together with their counts. The expected output:

```text
      3 mango
      2 sweet
```

<details>
<summary>Answer 10</summary>

Split into words with `tr`, then use the usual counting pattern.

```console
$ tr " " "\n" < poem.txt | sort | uniq -c | sort -nr | head -n 2
      3 mango
      2 sweet
```

Check by counting yourself: `mango` is in all three lines, and `sweet` appears twice in the first line. The other words appear only once.

</details>

**11.** Write a script `summarize.sh` that stores the file name `reviews.txt` in a variable, then prints `File: reviews.txt`, the number of lines, and the number of words. When you run it with `bash summarize.sh`, the output is:

```text
File: reviews.txt
Lines:
5
Words:
20
```

<details>
<summary>Answer 11</summary>

One possible answer:

```bash
#!/bin/bash
datafile="reviews.txt"
echo "File: $datafile"
echo "Lines:"
wc -l < "$datafile"
echo "Words:"
wc -w < "$datafile"
```

```console
$ bash summarize.sh
File: reviews.txt
Lines:
5
Words:
20
```

We use the `<` redirection so that `wc` prints only the number, without the file name.

</details>

**12.** Find the bugs. The script `count.sh` below should print the number of lines in `sales.csv`, but it fails with two error messages: `count.sh: line 2: datafile: command not found` and `wc: datafile: No such file or directory`. Explain both mistakes and write a correct version.

```bash
#!/bin/bash
datafile = "sales.csv"
wc -l datafile
```

<details>
<summary>Answer 12</summary>

There are two mistakes. Line 2 has spaces around `=`, so the shell thinks `datafile` is a command. Line 3 is missing the `$` sign, so `wc` looks for a file that is literally named `datafile`.

```bash
#!/bin/bash
datafile="sales.csv"
wc -l "$datafile"
```

```console
$ bash count.sh
13 sales.csv
```

</details>

### Mixed review

**13.** (Chapter 3) Write the commands that make a backup of the folder `shop` called `shop-backup`, and then rename `summary.txt` inside `shop` to `summary-old.txt`. Assume you are in your home folder.

<details>
<summary>Answer 13</summary>

`cp -r` for the folder, `mv` for the renaming.

```console
$ cp -r shop shop-backup
$ mv shop/summary.txt shop/summary-old.txt
$ ls shop
sales.csv  summary-old.txt
$ ls shop-backup
sales.csv  summary.txt
```

The backup keeps the old name, because it was made before the `mv`.

</details>

**14.** (Chapter 2) In the command `ls -l /home/alex/shop`, which part is the command name, which is the option, and which is the argument? What changes if you remove the option `-l`?

<details>
<summary>Answer 14</summary>

`ls` is the command name, `-l` is the option, and `/home/alex/shop` is the argument, the folder you want to look at. Without `-l`, `ls` shows only the names of the files, without permissions, owner, size, and date.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [The Missing Semester 2026, Command-line Environment](https://missing.csail.mit.edu/2026/command-line-environment/)

---

[← Chapter 3](03-the-terminal-managing-files-and-folders.md) · [All chapters](README.md) · [Chapter 5 →](05-your-first-python-program.md)
