# Chapter 2. The terminal: moving around and looking inside folders

[← Chapter 1](01-how-computers-files-and-folders-work.md) · [All chapters](README.md) · [Chapter 3 →](03-the-terminal-managing-files-and-folders.md)

> [!NOTE]
> After this chapter, you will be able to open the terminal on your computer and type your first commands.
>
> You will be able to find out which folder you are in, see what a folder contains and how big its files are, and move to another folder with relative or absolute paths.
>
> You will also learn to read error messages and to ask for help from the terminal itself.
>
> **Prerequisites:** Chapter 1, especially folders, the home folder, and absolute and relative paths.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Terminal, shell, and prompt](#terminal-shell-and-prompt)
  - [Opening the terminal](#opening-the-terminal)
  - [How to read the terminal blocks in this module](#how-to-read-the-terminal-blocks-in-this-module)
  - [Your first commands](#your-first-commands)
  - [The shape of a command](#the-shape-of-a-command)
  - [Setting up practice folders](#setting-up-practice-folders)
  - [Looking inside a folder with `ls`](#looking-inside-a-folder-with-ls)
  - [The long listing: `ls -l`](#the-long-listing-ls--l)
  - [Moving to another folder with `cd`](#moving-to-another-folder-with-cd)
  - [Relative and absolute paths in practice](#relative-and-absolute-paths-in-practice)
  - [Names that contain spaces](#names-that-contain-spaces)
  - [Reading error messages](#reading-error-messages)
  - [Typing faster and more safely](#typing-faster-and-more-safely)
  - [Asking for help](#asking-for-help)
  - [Command summary](#command-summary)
- [Worked examples](#worked-examples)
  - [Example 1: Finding your way to a file](#example-1-finding-your-way-to-a-file)
  - [Example 2: Looking for hidden files](#example-2-looking-for-hidden-files)
  - [Example 3: Going to a distant folder and back](#example-3-going-to-a-distant-folder-and-back)
  - [Example 4: Finding a file without changing folders](#example-4-finding-a-file-without-changing-folders)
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

Almost all programming tools are run from the terminal: Python, Git, testing tools, and machine learning tools. The terminal is also the only way to work on a **server**, a computer in a data center that has no screen or mouse.

If you later train a machine learning model on a rented computer, you will control it through the terminal.

The terminal is also fast and repeatable. The same command gives the same result, can be copied into your notes, and can be run automatically.

Apart from one command that creates practice folders, this chapter only uses commands that look and move around, without changing or deleting anything. So you can experiment without worry.

## Core concepts

### Terminal, shell, and prompt

The **terminal** is a window where you type commands and read the answers as text. Inside the terminal runs a program called the **shell**, which reads your command, runs it, and then shows the result.

The shell used in this module is called **bash**. On a Mac, the default shell is **zsh**, but the basic commands are the same.

When the shell is ready for a command, it shows a **prompt**, a short piece of text at the start of the line. On Linux, the prompt usually looks like this:

```text
alex@laptop:~$
```

It means: user `alex`, on the computer named `laptop`, is currently in the folder `~`. The `~` sign (tilde) is short for the home folder. The `$` sign shows that the shell is ready. You type your command after it, then press Enter.

![Figure 2.1](images/ch02-command-anatomy.png)

*Figure 2.1. The parts of the prompt and of a command: command name, option, and argument.*

### Opening the terminal

- **Windows.** Install **Git for Windows** from its official site (git-scm.com). The default choices during installation are good enough. Then open the Start menu, type "Git Bash", and open it. Git Bash gives you bash on Windows. A more advanced way is **WSL** (*Windows Subsystem for Linux*), which runs Linux inside Windows. This module uses Git Bash, because you will also need Git in Chapter 15.
- **macOS.** Press Cmd+Space, type "Terminal", then press Enter. The prompt ends with `%`, not `$`.
- **Linux.** On Ubuntu, press Ctrl+Alt+T. On other versions of Linux, look for the "Terminal" app in the menu.

The prompt in Git Bash takes up two lines, roughly `alex@LAPTOP MINGW64 ~`, then `$` on the next line. It is fine if yours looks different. What matters is that there is a place to type.

### How to read the terminal blocks in this module

Terminal sessions in this module are written like the example below. A line that starts with `$ ` is a command that you type. The `$` sign and the space after it are the prompt, so **do not type them**. Lines without `$` are output, which is the computer's answer.

Three dots `...` in the output stand for a part that is different on every computer (such as the date and time), or a part that was cut on purpose.

One more thing: in this module the home folder is `/home/alex`. On your computer the path is different, for example `/Users/name` on a Mac or `/c/Users/Name` in Git Bash, and the user name is your own.

### Your first commands

Type these four commands one at a time. Press Enter after each command.

```console
$ pwd
/home/alex
$ whoami
alex
$ echo Happy learning
Happy learning
$ date
...
```

- `pwd` (*print working directory*) prints the **current folder**, the folder you are in right now. When you have just opened the terminal, the current folder is your home folder.
- `whoami` (*who am I*) prints your user name.
- `echo` prints back the text you write after it.
- `date` prints the current date and time, for example `Tue Dec 22 21:36:16 UTC 2026`.

When the screen gets full, type `clear` or press Ctrl+L. The screen becomes clean, but nothing is deleted from your computer.

### The shape of a command

Most commands have the same shape: the command name, then options, then arguments, separated by spaces.

- The **command name**, for example `ls`. This is always the first word.
- An **option** changes how the command works. A short option starts with one minus sign, for example `-l`. A long option starts with two minus signs, for example `--help`. Several short options can be combined: `-l -a` is the same as `-la`.
- An **argument** is what the command acts on, often the name of a file or folder, for example `photos`.

So in `ls -l photos`, the command name is `ls`, the option is `-l`, and the argument is `photos`. The spaces between the parts matter. The shell uses spaces to cut a command into its parts.

### Setting up practice folders

To have something to explore, first create a practice folder called `learning` in your home folder. Copy the long command below exactly, as one line, then press Enter.

The `mkdir` and `touch` commands in it are explained in Chapter 3. The `&&` sign joins two commands: the second one runs only if the first one succeeds. The quotes are explained in the section about names with spaces. This command shows nothing when it succeeds.

```console
$ mkdir -p learning/notes learning/photos/vacation learning/projects "learning/documents/college work" && touch learning/list.txt learning/.secret.txt learning/notes/shopping.txt learning/notes/schedule.txt learning/photos/cat.jpg learning/photos/beach.jpg learning/photos/vacation/bali.jpg learning/projects/hello.py "learning/documents/college work/paper.txt"
$ ls
learning
```

The result is the following folder tree. All the files are still empty. Keep this picture in mind, because the whole chapter uses it.

```text
/home/alex/
└── learning/
    ├── .secret.txt
    ├── documents/
    │   └── college work/
    │       └── paper.txt
    ├── list.txt
    ├── notes/
    │   ├── schedule.txt
    │   └── shopping.txt
    ├── photos/
    │   ├── beach.jpg
    │   ├── cat.jpg
    │   └── vacation/
    │       └── bali.jpg
    └── projects/
        └── hello.py
```

### Looking inside a folder with `ls`

`ls` (short for *list*) shows what is in a folder. Without an argument, it shows the contents of the current folder, as you just saw. With an argument, it shows the contents of the folder you name, without having to move there.

```console
$ ls learning
documents  list.txt  notes  photos  projects
$ ls learning/photos
beach.jpg  cat.jpg  vacation
$ ls learning/notes learning/projects
learning/notes:
schedule.txt  shopping.txt

learning/projects:
hello.py
```

The argument `learning/photos` is a relative path, as in Chapter 1. Because the current folder is `/home/alex`, the path means `/home/alex/learning/photos`. With two arguments, `ls` shows the contents of both, each with its own heading.

Names are sorted alphabetically. In your terminal, folders may appear in a different color.

Notice that `.secret.txt` does not appear. Its name starts with a dot, so it is a hidden file (Chapter 1). The option `-a` (*all*) shows it:

```console
$ ls -a learning
.  ..  .secret.txt  documents  list.txt  notes  photos  projects
```

You also see `.` and `..`. These are not real folders but the special names from Chapter 1: this folder and the parent folder. They exist in every folder.

### The long listing: `ls -l`

The option `-l` (*long*) shows one name per line, together with its details.

```console
$ ls -l learning
total 16
drwxr-xr-x 3 alex alex 4096 ... documents
-rw-r--r-- 1 alex alex    0 ... list.txt
drwxr-xr-x 2 alex alex 4096 ... notes
drwxr-xr-x 3 alex alex 4096 ... photos
drwxr-xr-x 2 alex alex 4096 ... projects
```

The `...` part is the date and time of the last change, for example `Dec 22 21:36`. Here is how to read one line, from left to right:

| Part | Example | Meaning |
|---|---|---|
| type and permissions | `drwxr-xr-x` | the first letter `d` means folder, `-` means file; the rest is permissions |
| number of links | `2` | you can ignore this for now |
| owner | `alex` | the user who owns it |
| group | `alex` | a group of users; on your computer this may be another name |
| size | `4096` | in bytes |
| time | `Dec 22 21:36` | last changed |
| name | `notes` | name of the file or folder |

**Permissions** decide who may read (`r`), write (`w`), and execute, that is, run (`x`). For now it is enough to know that this column exists. The size of `list.txt` is 0 bytes because the file is still empty.

The number 4096 for a folder is the size of the folder's own record of its contents, not the total size of what is in it.

On Mac and Windows this number may be different. The `total` line is an estimate of the space used, and you can ignore it.

![Figure 2.2](images/ch02-ls-l.png)

*Figure 2.2. The meaning of each column in one line of ls -l output.*

Options can be combined. `ls -la` means a long listing that includes hidden files:

```console
$ ls -la learning/notes
total 8
drwxr-xr-x 2 alex alex 4096 ... .
drwxr-xr-x 6 alex alex 4096 ... ..
-rw-r--r-- 1 alex alex    0 ... schedule.txt
-rw-r--r-- 1 alex alex    0 ... shopping.txt
```

### Moving to another folder with `cd`

`cd` (*change directory*) changes the current folder. It shows nothing when it succeeds, so check with `pwd`.

```console
$ cd learning
$ pwd
/home/alex/learning
$ cd photos
$ pwd
/home/alex/learning/photos
$ cd vacation
$ ls
bali.jpg
$ cd ..
$ pwd
/home/alex/learning/photos
$ cd ../..
$ pwd
/home/alex
```

Each time you go into a folder, the path shown by `pwd` gets one name longer. `cd ..` goes up to the parent folder, and `cd ../..` goes up two levels at once. Notice the space between `cd` and `..`.

There are a few special destinations that are used often:

```console
$ cd /
$ pwd
/
$ cd ~
$ pwd
/home/alex
$ cd learning/notes
$ cd
$ pwd
/home/alex
$ cd -
/home/alex/learning/notes
$ cd -
/home/alex
```

- `cd /` goes to the root folder.
- `cd ~` goes to the home folder. `cd` without an argument does the same thing.
- `cd -` goes back to the previous folder, and prints its path. Using it twice takes you back and forth between two folders.
- `cd .` stays in the same folder, because `.` means this folder.

### Relative and absolute paths in practice

Everything you learned about paths in Chapter 1 applies here. You can also use `~` at the start of a path, so `~/learning` means `/home/alex/learning`.

```console
$ cd ~/learning/photos/vacation
$ ls ../../notes
schedule.txt  shopping.txt
$ cd ../../notes
$ pwd
/home/alex/learning/notes
$ cd /home/alex/learning/projects
$ ls
hello.py
```

From `vacation`, `../..` is `learning`, so `../../notes` points to `learning/notes`. The commands `ls` and `cd` accept the same paths: `ls` only looks, while `cd` moves there. An absolute path such as `/home/alex/learning/projects` works from any folder.

![Figure 2.3](images/ch02-cd-steps.png)

*Figure 2.3. Moving from the vacation folder to notes with cd ../../notes, then going home with cd ~.*

### Names that contain spaces

The `documents` folder contains a folder called `college work`, with a space. See what happens:

```console
$ cd ~/learning/documents
$ ls
'college work'
$ cd college work
...cd: too many arguments
$ cd "college work"
$ pwd
/home/alex/learning/documents/college work
$ cd ..
$ cd college\ work
$ ls
paper.txt
```

On Linux and in Git Bash, `ls` shows a name with spaces between single quotes, so you know that it is one name. The quotes are not part of the name. On a Mac, the quotes are not shown.

Without quotes, the shell cuts `cd college work` into two arguments, `college` and `work`. The `cd` command accepts only one folder, so it complains: *too many arguments*.

There are two ways to fix this: wrap the name in quotes, or write `\` right before the space. This is why Chapter 1 recommended names without spaces.

### Reading error messages

When a command fails, the terminal gives an error message. Read it slowly. The message almost always says what went wrong.

```console
$ cd ~/learning
$ ls photoss
ls: cannot access 'photoss': No such file or directory
$ cd photoss
...cd: photoss: No such file or directory
$ cd list.txt
...cd: list.txt: Not a directory
$ pdw
...pdw: command not found
$ ls -z
ls: invalid option -- 'z'
Try 'ls --help' for more information.
```

- `No such file or directory`: there is no file or folder with that name. Check the spelling, uppercase and lowercase, and your current folder.
- `Not a directory`: you named a file, not a folder, so you cannot go into it.
- `command not found`: there is no command with that name. It is usually a typo, here `pdw` instead of `pwd`.
- `invalid option`: the option is not recognized. The message suggests `ls --help`.

On Linux and in Git Bash, error messages from `cd` and from unknown commands start with `bash:`, for example `bash: cd: photoss: No such file or directory`.

On a Mac, zsh writes them a little differently, for example `cd: no such file or directory: photoss`. That is why the start of those lines is written as `...` here.

You read them the same way: look for the command name, the name that caused the problem, and the kind of problem.

### Typing faster and more safely

- **Tab** completes names. From the home folder, type `cd lea`, then press Tab, and the shell completes it to `cd learning/`. If there are several possibilities, press Tab twice to see them all. Tab also handles spaces in names correctly.
- The **up arrow** shows the previous command. Press it several times to go further back, then edit the command and press Enter. The down arrow goes forward again.
- **Ctrl+C** cancels a running command or a half-typed line. In the terminal, Ctrl+C does not mean "copy".
- **Copying and pasting** in the terminal uses other keys: Ctrl+Shift+C and Ctrl+Shift+V on Linux, Cmd+C and Cmd+V on a Mac. In Git Bash, select text with the mouse to copy it, then right-click and choose Paste to paste.

### Asking for help

Almost every command has a `--help` option that explains how to use it. The output for `ls` is very long, so only the beginning is shown here:

```console
$ ls --help
Usage: ls [OPTION]... [FILE]...
List information about the FILEs (the current directory by default).
...
```

The first line means: write `ls`, then options, then files. In this line, the `...` really is part of the original text, and it means that there may be more than one. Square brackets mean that the part may be left out.

Below it is a list of all the options, for example `-a, --all` with the explanation *do not ignore entries starting with .* (that is, also show names that start with a dot).

On Linux and Mac there is also a complete manual: `man ls` (from *manual*). Scroll with the arrow keys, and leave by pressing `q`. Git Bash has no `man`, so use `--help`. On a Mac it is the other way around: some commands do not know `--help`, so use `man`.

### Command summary

| Command | Meaning | Example |
|---|---|---|
| `pwd` | print the current folder | `pwd` |
| `ls` | look inside a folder | `ls`, `ls photos` |
| `ls -a` | include hidden files | `ls -a learning` |
| `ls -l` | long listing with sizes | `ls -la notes` |
| `cd folder` | move to a folder | `cd learning/photos` |
| `cd ..` | go up one level | `cd ../..` |
| `cd`, `cd ~` | go home to the home folder | `cd` |
| `cd -` | go back to the previous folder | `cd -` |
| `echo` | print text | `echo Hello` |
| `whoami`, `date` | user name, current time | `date` |
| `clear` | clear the screen | `clear` |
| `--help`, `man` | ask for help | `ls --help` |

## Worked examples

All the examples use the `learning` folder you created.

### Example 1: Finding your way to a file

The problem: how big is the file `hello.py`, and what is its absolute path?

The plan: the file is in `learning/projects`. Move there, look at it with a long listing, then check the path with `pwd`.

```console
$ cd ~/learning/projects
$ ls -l
total 0
-rw-r--r-- 1 alex alex 0 ... hello.py
$ pwd
/home/alex/learning/projects
```

Its size is 0 bytes, because the file is empty. Its absolute path is the output of `pwd` plus the file name: `/home/alex/learning/projects/hello.py`.

Using `~/learning/projects` makes `cd` work from any folder. How to check: the `-` at the start of the line proves that `hello.py` is a file, not a folder.

### Example 2: Looking for hidden files

The problem: are there any hidden files in the `learning` folder and in the `notes` folder?

The plan: hidden files only appear with `-a`. Compare plain `ls` with `ls -a`.

```console
$ cd ~/learning
$ ls
documents  list.txt  notes  photos  projects
$ ls -a
.  ..  .secret.txt  documents  list.txt  notes  photos  projects
$ ls -a notes
.  ..  schedule.txt  shopping.txt
```

In `learning` there is one hidden file, `.secret.txt`. In `notes` there are none, because `.` and `..` are not hidden files but special names that exist in every folder. How to check: count the names that start with a dot, other than `.` and `..`.

### Example 3: Going to a distant folder and back

The problem: you are in `vacation` and need to look inside `college work`, then return to `vacation`.

The plan: from `vacation`, go up two levels to `learning` (`../..`), then down to `documents/college work`. Because there is a space, wrap the path in quotes. To return, use `cd -`.

```console
$ cd ~/learning/photos/vacation
$ cd "../../documents/college work"
$ pwd
/home/alex/learning/documents/college work
$ ls
paper.txt
$ cd -
/home/alex/learning/photos/vacation
```

The quotes wrap the whole path, including the part without spaces. That is fine. How to check: the output of `pwd` after moving must end with `college work`, and `cd -` prints the path you came from.

### Example 4: Finding a file without changing folders

The problem: from the home folder, find out where `bali.jpg` is, without using `cd`.

The plan: `ls` accepts paths, so we can "peek" into one folder after another. Start with `learning`, then go on to the most likely folder.

```console
$ cd
$ ls learning
documents  list.txt  notes  photos  projects
$ ls learning/photos
beach.jpg  cat.jpg  vacation
$ ls learning/photos/vacation
bali.jpg
$ ls /home/alex/learning/photos/vacation/bali.jpg
/home/alex/learning/photos/vacation/bali.jpg
```

If the argument is a file, `ls` simply prints that name back. So the last command proves that the absolute path `/home/alex/learning/photos/vacation/bali.jpg` is correct. If the path were wrong, you would see `No such file or directory`.

## Partially worked examples

Fill in each `___`, run the commands in your terminal, then open the answer below the example.

### Example A

From the home folder, go into the `vacation` folder with one command, look inside it, then go up to `learning` with one command.

```console
$ cd
$ cd ___
$ pwd
/home/alex/learning/photos/vacation
$ ls
bali.jpg
$ cd ___
$ pwd
/home/alex/learning
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `learning/photos/vacation` (or `~/learning/photos/vacation`); `../..`. The complete code:

```console
$ cd
$ cd learning/photos/vacation
$ pwd
/home/alex/learning/photos/vacation
$ ls
bali.jpg
$ cd ../..
$ pwd
/home/alex/learning
```

</details>

### Example B

From the `learning` folder, show everything including hidden files, then a long listing of `notes`, then go into `college work`.

```console
$ cd ~/learning
$ ls ___
.  ..  .secret.txt  documents  list.txt  notes  photos  projects
$ ls ___ notes
total 0
-rw-r--r-- 1 alex alex 0 ... schedule.txt
-rw-r--r-- 1 alex alex 0 ... shopping.txt
$ cd ___
$ pwd
/home/alex/learning/documents/college work
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `-a`; `-l`; `"documents/college work"` (or `documents/college\ work`). The complete code:

```console
$ cd ~/learning
$ ls -a
.  ..  .secret.txt  documents  list.txt  notes  photos  projects
$ ls -l notes
total 0
-rw-r--r-- 1 alex alex 0 ... schedule.txt
-rw-r--r-- 1 alex alex 0 ... shopping.txt
$ cd "documents/college work"
$ pwd
/home/alex/learning/documents/college work
```

</details>

## Common mistakes

**Typing the `$` sign too.**

The shell treats `$` as a command name, and in Git Bash or on Linux you get `bash: $: command not found`. The right way: type only the part after `$ `, for example `pwd`.

**Forgetting the space after `cd`.**

The shell reads `cd..` as one word, the name of a command that does not exist: `bash: cd..: command not found`. The right way: `cd ..`.

**Mixing up uppercase and lowercase.**

Linux tells `Photos` and `photos` apart, so `ls Photos` fails with `ls: cannot access 'Photos': No such file or directory`. The right way: `ls photos`. Press Tab to complete names, so the spelling is always right.

**Forgetting the minus sign of an option.**

In `ls l`, the letter `l` is treated as an argument, the name of a folder, so you get `ls: cannot access 'l': No such file or directory`. The right way: `ls -l`.

**A space in a name without quotes.**

`cd documents/college work` gives `too many arguments`. The right way: `cd "documents/college work"` or `cd documents/college\ work`.

**Pasting a Windows-style path into Git Bash.**

Without quotes, bash throws away the backslashes, so `cd C:\Users\Alex` looks for a folder called `C:UsersAlex`. The right way: `cd /c/Users/Alex`, with forward slashes and a lowercase drive letter.

Here are some of the mistakes above, tried out for real. As before, the start of bash error lines is written as `...`.

```console
$ cd ~/learning
$ $ pwd
...$: command not found
$ cd..
...cd..: command not found
$ ls l
ls: cannot access 'l': No such file or directory
$ cd C:\Users\Alex
...cd: C:UsersAlex: No such file or directory
```

## Recall check

Write your answers without looking, and only then check them against the chapter above.

- What is the difference between the terminal, the shell, and the prompt?
- What do `pwd`, `ls`, and `cd` stand for, and what is each one used for?
- Name the three parts of the command `ls -l photos`.
- What do `cd ..`, `cd ~`, `cd` without an argument, and `cd -` do?
- How do you go into a folder whose name contains a space? Name two ways.
- What do the messages `No such file or directory` and `command not found` mean?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

All the exercises use the `learning` folder from this chapter. Run your answers in the terminal to check them.

### Easy

**1.** Write the command to:

(a) show the current folder,  
(b) show the user name,  
(c) show the contents of the current folder including hidden files,  
(d) go home to the home folder.

<details>
<summary>Answer 1</summary>

(a) `pwd`.  
(b) `whoami`.  
(c) `ls -a`.  
(d) `cd` or `cd ~`.

</details>

**2.** Your current folder is `/home/alex/learning`. Predict what appears on the screen if you type `cd photos`, then `ls`, then `pwd`.

<details>
<summary>Answer 2</summary>

Only `ls` and `pwd` print something:

```console
$ cd ~/learning
$ cd photos
$ ls
beach.jpg  cat.jpg  vacation
$ pwd
/home/alex/learning/photos
```

`cd` prints nothing when it succeeds.

</details>

**3.** Break down the command `ls -la documents notes`: what is the command name, what are the options (and what does each letter mean), and what are the arguments?

<details>
<summary>Answer 3</summary>

The command name is `ls`. The option is `-la`, a combination of `-l` (long listing) and `-a` (include hidden files). There are two arguments: `documents` and `notes`. The result is a long listing of both folders, each with its own heading.

</details>

**4.** Write what `pwd`, `ls`, `cd`, `whoami`, and `echo` stand for or mean.

<details>
<summary>Answer 4</summary>

`pwd`: *print working directory*, prints the current folder. `ls`: *list*, lists the contents. `cd`: *change directory*, changes the current folder. `whoami`: *who am I*, prints your user name. `echo`: like an echo, it repeats the text back.

</details>

### Medium

**5.** Your current folder is `/home/alex/learning/photos/vacation`. Write the `cd` command to move to `/home/alex/learning/notes` in three ways:

(a) with a relative path,  
(b) with an absolute path,  
(c) with a path that starts with `~`.

<details>
<summary>Answer 5</summary>

(a) `cd ../../notes`.  
(b) `cd /home/alex/learning/notes`.  
(c) `cd ~/learning/notes`. All three lead to the same folder:

```console
$ cd ~/learning/photos/vacation
$ cd ../../notes
$ pwd
/home/alex/learning/notes
$ cd ~/learning/photos/vacation
$ cd /home/alex/learning/notes
$ pwd
/home/alex/learning/notes
$ cd ~/learning/photos/vacation
$ cd ~/learning/notes
$ pwd
/home/alex/learning/notes
```

</details>

**6.** In Alex's `shop` folder, `ls -l` shows the following output. Answer:

(a) which one is a folder?  
(b) which file is the largest?  
(c) which file has gone the longest without being changed?

```text
total 28
-rw-r--r-- 1 alex alex  2350 Dec 21 09:20 cashier.py
-rw-r--r-- 1 alex alex   812 Dec 20 17:02 menu.txt
drwxr-xr-x 2 alex alex  4096 Dec 21 09:15 reports
-rw-r--r-- 1 alex alex 15872 Dec 19 08:40 stock.csv
```

<details>
<summary>Answer 6</summary>

(a) Only `reports`, because its line starts with `d`.

(b) `stock.csv`, 15,872 bytes.

(c) `stock.csv`, last changed on December 19 at 08:40. The size 4096 of `reports` is the size of the folder's own record, not of its contents, so it is not compared.

</details>

**7.** From the `learning` folder, someone types `cd documents/college work` and gets the message `too many arguments`. Write two correct commands.

<details>
<summary>Answer 7</summary>

Wrap it in quotes, or write `\` before the space:

```console
$ cd ~/learning
$ cd "documents/college work"
$ pwd
/home/alex/learning/documents/college work
$ cd ~/learning
$ cd documents/college\ work
$ pwd
/home/alex/learning/documents/college work
```

</details>

**8.** Predict everything that appears on the screen after this series of commands. Be careful: besides `pwd`, one other command prints something.

```text
$ cd ~/learning
$ cd photos/vacation
$ cd ../../notes
$ cd -
$ cd ..
$ pwd
```

<details>
<summary>Answer 8</summary>

Only two lines appear: the path from `cd -` and the path from `pwd`.

```console
$ cd ~/learning
$ cd photos/vacation
$ cd ../../notes
$ cd -
/home/alex/learning/photos/vacation
$ cd ..
$ pwd
/home/alex/learning/photos
```

`cd -` goes back to `vacation` and prints its path. Then `cd ..` goes up to `photos`.

</details>

### Challenging

**9.** You are in the home folder. Without using `cd`, find where `paper.txt` is with a few `ls` commands. Write the commands and the absolute path of the file.

<details>
<summary>Answer 9</summary>

One possible search order:

```console
$ cd
$ ls learning
documents  list.txt  notes  photos  projects
$ ls learning/documents
'college work'
$ ls "learning/documents/college work"
paper.txt
```

The absolute path is `/home/alex/learning/documents/college work/paper.txt`. Other orders are also correct, for example peeking into `notes` and `photos` first.

</details>

**10.** A friend types the following commands and gets error messages. Their current folder is `/home/alex/learning/projects`. Explain what each message means, then write the correct commands.

```text
$ cd..
bash: cd..: command not found
$ ls -l-a
ls: invalid option -- '-'
Try 'ls --help' for more information.
$ LS photos
bash: LS: command not found
$ ls Photos
ls: cannot access 'Photos': No such file or directory
```

<details>
<summary>Answer 10</summary>

`cd..`: without a space, the shell looks for a command called `cd..`, which does not exist. `ls -l-a`: the second minus sign is treated as an option letter, and `-` is not a valid option.

`LS`: command names are case-sensitive. `Photos`: there is no folder with that name, only `photos`. The correct commands:

```console
$ cd ~/learning/projects
$ cd ..
$ ls -l -a
total 24
drwxr-xr-x 6 alex alex 4096 ... .
drwxr-xr-x 3 alex alex 4096 ... ..
-rw-r--r-- 1 alex alex    0 ... .secret.txt
drwxr-xr-x 3 alex alex 4096 ... documents
-rw-r--r-- 1 alex alex    0 ... list.txt
drwxr-xr-x 2 alex alex 4096 ... notes
drwxr-xr-x 3 alex alex 4096 ... photos
drwxr-xr-x 2 alex alex 4096 ... projects
$ ls photos
beach.jpg  cat.jpg  vacation
```

The first command only sets up your friend's current folder. `ls -la` is just as correct as `ls -l -a`. Both `LS photos` and `ls Photos` are corrected to `ls photos`.

</details>

**11.** Use `ls --help` (on a Mac: `man ls`) to find the option that (a) shows one name per line, and (b) reverses the order of the names. Try both on the `photos` folder from inside `learning`.

<details>
<summary>Answer 11</summary>

(a) `-1` (the digit one).  
(b) `-r` (*reverse*).

```console
$ cd ~/learning
$ ls -1 photos
beach.jpg
cat.jpg
vacation
$ ls -r photos
vacation  cat.jpg  beach.jpg
```

In `ls --help`, they are listed as `-1  list one file per line` and `-r, --reverse  reverse order while sorting`.

</details>

**12.** An assignment says: "From the home folder, go into the college work folder with one command. Look at its contents including the sizes. Then go home to the home folder with the shortest possible command, and prove that you are home." Write the series of commands.

<details>
<summary>Answer 12</summary>

One possible answer:

```console
$ cd
$ cd "learning/documents/college work"
$ ls -l
total 0
-rw-r--r-- 1 alex alex 0 ... paper.txt
$ cd
$ pwd
/home/alex
```

`cd` without an argument is the shortest way to go home. `cd ~` is also correct. The first command makes sure that you start from the home folder.

</details>

### Mixed review

**13.** (Chapter 1) A Windows reader creates the `learning` folder at `C:\Users\Alex\learning`. Write the absolute path of `paper.txt` the way Git Bash writes it. Why does that path have to be wrapped in quotes when you type it in the terminal?

<details>
<summary>Answer 13</summary>

`/c/Users/Alex/learning/documents/college work/paper.txt`. The path contains a space in `college work`. Without quotes, the shell cuts it into two arguments.

</details>

**14.** (Chapter 1) In the output in exercise 6, convert the sizes of `cashier.py` and `stock.csv` to KB, then add the two together in KB. Use 1 KB = 1,000 bytes.

<details>
<summary>Answer 14</summary>

`cashier.py` is 2.35 KB and `stock.csv` is 15.872 KB. The total is 2.35 + 15.872 = 18.222 KB, or about 18.2 KB. Dividing by 1,000 is the same as moving the decimal point three places to the left.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [The Missing Semester 2026, Course Overview + Introduction to the Shell](https://missing.csail.mit.edu/2026/course-shell/)

---

[← Chapter 1](01-how-computers-files-and-folders-work.md) · [All chapters](README.md) · [Chapter 3 →](03-the-terminal-managing-files-and-folders.md)
