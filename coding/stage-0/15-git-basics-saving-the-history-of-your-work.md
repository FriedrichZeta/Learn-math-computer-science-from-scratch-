# Chapter 15. Git basics: saving the history of your work

[← Chapter 14](14-files-and-modules.md) · [All chapters](README.md) · [Chapter 16 →](16-branches-merging-and-github.md)

> [!NOTE]
> After this chapter, you can save the history of a project with Git: create a repository, record changes as commits, and read the history.
>
> You will also be able to see what changed, undo changes you made by mistake, and tell Git to ignore files that do not need to be saved.
>
> **Prerequisites:** Chapters 2 to 4 (the terminal), plus Chapters 10 to 14, because the example projects use functions, dictionaries, and modules.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Version control systems and project snapshots](#version-control-systems-and-project-snapshots)
  - [Installing and checking Git](#installing-and-checking-git)
  - [Introducing yourself to Git](#introducing-yourself-to-git)
  - [Creating a repository: `git init`](#creating-a-repository-git-init)
  - [Three places: working folder, staging area, repository](#three-places-working-folder-staging-area-repository)
  - [Reading the current state with `git status`](#reading-the-current-state-with-git-status)
  - [Taking the photo: `git add`, then `git commit`](#taking-the-photo-git-add-then-git-commit)
  - [Good commit messages](#good-commit-messages)
  - [Reading the history: `git log`](#reading-the-history-git-log)
  - [Seeing what changed: `git diff`](#seeing-what-changed-git-diff)
  - [Ignoring files: `.gitignore`](#ignoring-files-gitignore)
  - [Undoing changes in the working folder: `git restore`](#undoing-changes-in-the-working-folder-git-restore)
  - [Removing a file from the staging area: `git restore --staged`](#removing-a-file-from-the-staging-area-git-restore---staged)
  - [Looking at old versions: `git show` and `git log -p`](#looking-at-old-versions-git-show-and-git-log--p)
  - [Good habits](#good-habits)
- [Worked examples](#worked-examples)
  - [Example 1: Putting an existing project into Git](#example-1-putting-an-existing-project-into-git)
  - [Example 2: Two changes, two commits](#example-2-two-changes-two-commits)
  - [Example 3: Rescuing a deleted file](#example-3-rescuing-a-deleted-file)
  - [Example 4: Finding out when a line changed](#example-4-finding-out-when-a-line-changed)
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

Almost everyone has had a folder containing `report.docx`, `report_final.docx`, `report_final_revision3.docx`, and `report_final_revision3_correct.docx`. This quickly turns into a mess: which one is the newest, and what is the difference between versions 2 and 3? Program code changes far more often than reports do, so the problem is even bigger.

With Git, you need only one file, `cashier.py`, and Git records every version of it along with the date, the author, and the reason. Almost all programmers use Git every day.

Many courses, including CS50P, use GitHub accounts (GitHub is a service built on Git) for handing in assignments. Machine learning projects are also kept in Git, so that the code that produced a model can be traced and run again.

## Core concepts

### Version control systems and project snapshots

A **version control system** is a program that records how files change over time, so you can look at any version and go back to it. **Git** is the most widely used version control system. It is free, runs in the terminal, and works without the internet.

The most helpful way to think about it: Git takes photos of your project.

Each time you tell it to, Git saves a **snapshot** (a complete photo of all the project's files at one moment). That photo is called a **commit**. All the commits together, in order from the oldest, are called the **history**.

A project folder whose history is recorded by Git is called a **repository** (often shortened to *repo*). One project is usually one repository.

### Installing and checking Git

- **Windows:** already installed as part of Git for Windows (Git Bash) from Chapter 2.
- **macOS:** type `git --version` in Terminal. If Git is not there yet, macOS offers to install the *Command Line Developer Tools*; accept.
- **Linux:** usually already there. If not, install it with your package manager, for example `sudo apt install git` on Ubuntu.

Check that Git is ready to use:

```console
$ git --version
git version ...
```

Your version number may be different, and that is fine. All Git commands follow the same pattern: the word `git`, then the name of a **subcommand** (a small command inside Git, such as `init` or `status`), then options and arguments as in Chapter 2.

### Introducing yourself to Git

Every commit records its author, so tell Git your name and email. You only need to do this **once** on each computer.

```console
$ git config --global user.name "Alex"
$ git config --global user.email "alex@example.com"
$ git config --global init.defaultBranch main
$ git config --global --list
user.name=Alex
user.email=alex@example.com
init.defaultbranch=main
```

Replace the name and email with your own; for GitHub (Chapter 16), use the email of your GitHub account. The `--global` option means the settings apply to all your repositories.

The third line sets the name of the first **branch** to `main`. Branches are covered in Chapter 16; for now, think of `main` as the name of the main line of history. Without this setting, Git uses the old name `master` and prints a long hint.

These settings are stored in the hidden file `.gitconfig` in your home folder (remember hidden files from Chapter 1):

```console
$ cat ~/.gitconfig
[user]
        name = Alex
        email = alex@example.com
[init]
        defaultBranch = main
```

### Creating a repository: `git init`

The example project for this chapter is a small cashier program for a shop. Create the folder, go into it, and turn it into a repository with `git init` (from *initialize*).

```console
$ mkdir shop-cashier
$ cd shop-cashier
$ git init
Initialized empty Git repository in /home/alex/shop-cashier/.git/
$ ls -a
.  ..  .git
```

The message tells you that an empty Git repository now exists in `.git`. The hidden folder `.git` stores the entire history, so do not change its contents by hand.

If `.git` is deleted, the history is gone, even though the project files are still there. Run `git init` **once** per project, inside that project's folder, and never in your home folder.

### Three places: working folder, staging area, repository

Before you make a commit, get to know the three places Git uses.

- **Working folder** (*working directory*): the files you see and change in your editor. This is the ordinary project folder.
- **Staging area** (sometimes called the *index*): the list of changes that will go into the next commit.
- **Repository**: all the commits already saved inside `.git`.

Imagine a group photo at a family party. The working folder is everyone in the room. The staging area is the people you have asked to stand in front of the camera.

The command `git add` calls someone to the front of the camera, and `git commit` presses the shutter button. The finished photo goes into the album, which is the repository.

![Figure 15.1](images/ch15-three-places.png)

*Figure 15.1. The three places in Git and the commands that move changes between them.*

Why do we need a staging area? You often change several things at once, but each commit should be about one thing. With the staging area, you choose which changes go into this commit.

### Reading the current state with `git status`

The command you will type most often is `git status`, which describes the state of those three places. Try it in the repository while it is still empty:

```console
$ git status
On branch main

No commits yet

nothing to commit (create/copy files and use "git add" to track)
```

Read it line by line. `On branch main` means you are on the branch `main`. `No commits yet` means there are no commits so far. The last line means there is nothing to commit; create or copy some files, then use `git add` so that Git tracks them.

Now create the file `cashier.py` in your editor (VS Code) and save it in the folder `shop-cashier`. Its contents (Rp is the Indonesian rupiah):

```python
# cashier.py: a simple cashier for a shop
prices = {"tea": 3000, "coffee": 4000, "bread": 5000}


def calculate_total(order):
    total = 0
    for item, quantity in order.items():
        total += prices[item] * quantity
    return total


order = {"tea": 2, "bread": 1}
print(f"Order total: Rp{calculate_total(order)}")

```

Run the program, then ask Git about the state again:

```console
$ python3 cashier.py
Order total: Rp11000
$ git status
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        cashier.py

nothing added to commit but untracked files present (use "git add" to track)
```

Git calls the new file **untracked**: it is in the working folder, but Git has never saved it. The line in parentheses is a **hint** about the next step, which is `git add`. Get into the habit of reading hints like this.

### Taking the photo: `git add`, then `git commit`

Put `cashier.py` into the staging area with `git add`, then look at the state again:

```console
$ git add cashier.py
$ git status
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   cashier.py

```

Now `cashier.py` is listed under `Changes to be committed` as a `new file`. The hint `git rm --cached` only appears before the first commit; after that, Git suggests `git restore --staged`, which is covered later.

Time to take the photo. The option `-m` (from *message*) is followed by the **commit message**, a short sentence that explains what the commit contains.

```console
$ git commit -m "Add first cashier program"
[main (root-commit) 0c73cba] Add first cashier program
 1 file changed, 13 insertions(+)
 create mode 100644 cashier.py
$ git status
On branch main
nothing to commit, working tree clean
```

The first line gives the branch, the note `root-commit` (the first commit, the root of the history), the short code of the commit, and its message. Then you see that one file changed with 13 added lines, and `create mode 100644` means a new regular file.

*Working tree clean* means the working folder is exactly the same as the last commit.

### Good commit messages

Commit messages will be read by you a few months from now, or by a coworker. Write a message that answers "what does this commit do?".

| Bad message | Good message |
|---|---|
| `update` | `Add discount function` |
| `asdf` | `Fix wrong total when the order is empty` |
| `change cashier.py` | `Move price list to prices.py` |
| `lots of fixes` | split into several small commits |

The practical rule: keep it short (about 50 characters), start with a verb (Add, Fix, Remove), and describe one thing. A file name alone is not enough, because Git already records that.

### Reading the history: `git log`

The command `git log` shows the commit history, with the newest commit at the top.

```console
$ git log
commit 0c73cba7565b3c0c7af5fa8a0d9283970fd5d86c (HEAD -> main)
Author: Alex <alex@example.com>
Date:   Mon Dec 21 10:00:00 2026 +0700

    Add first cashier program
```

Every commit has a **commit hash**: 40 characters (the digits 0 to 9 and the letters a to f) that serve as the commit's unique name.

Git computes it from the file contents, the message, the author, and the time, so your hashes will certainly be different from the ones in this book.

The text `(HEAD -> main)` means that this commit is the tip of the branch `main`, and that **HEAD** (the "you are here" marker) points to the branch `main`. `Author` and `Date` record who made the commit and when.

A long history is shown through `less` (Chapter 3); press `q` to exit. For a summary with one line per commit, use `--oneline`:

```console
$ git log --oneline
0c73cba (HEAD -> main) Add first cashier program
```

The code at the start is the first 7 characters of the hash, and that is usually enough to refer to a commit.

### Seeing what changed: `git diff`

Now add a discount feature. Change `cashier.py` in your editor so that it looks like this, then save it:

```python
# cashier.py: a simple cashier for a shop
prices = {"tea": 3000, "coffee": 4000, "bread": 5000}


def calculate_total(order):
    total = 0
    for item, quantity in order.items():
        total += prices[item] * quantity
    return total


def calculate_discount(total, percent):
    return total - total * percent // 100


order = {"tea": 2, "bread": 1}
total = calculate_total(order)
print(f"Order total: Rp{total}")
print(f"After 10% discount: Rp{calculate_discount(total, 10)}")

```

```console
$ python3 cashier.py
Order total: Rp11000
After 10% discount: Rp9900
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   cashier.py

no changes added to commit (use "git add" and/or "git commit -a")
```

This time the status is **modified**: the file is already tracked, but its contents differ from the last commit, and the change is not in the staging area yet (*not staged*). To see which lines changed, use `git diff` (from *difference*):

```console
$ git diff
diff --git a/cashier.py b/cashier.py
index 2b20900..705a12d 100644
--- a/cashier.py
+++ b/cashier.py
@@ -9,5 +9,11 @@ def calculate_total(order):
     return total
 
 
+def calculate_discount(total, percent):
+    return total - total * percent // 100
+
+
 order = {"tea": 2, "bread": 1}
-print(f"Order total: Rp{calculate_total(order)}")
+total = calculate_total(order)
+print(f"Order total: Rp{total}")
+print(f"After 10% discount: Rp{calculate_discount(total, 10)}")
```

How to read it:

- `a/cashier.py` is the old version (in the last commit) and `b/cashier.py` is the new version (in the working folder).
- The line `@@ -9,5 +9,11 @@` means this piece starts at line 9. In the old version the piece is 5 lines long, in the new version 11 lines.
- Lines starting with `+` were added, lines starting with `-` were removed, and lines starting with a space did not change (they are shown as context).

Git has no notion of a "changed line": the old `print` line is removed, then three new lines are added.

Put the change into the staging area, then compare again:

```console
$ git add cashier.py
$ git diff
$ git diff --staged
diff --git a/cashier.py b/cashier.py
...
$ git commit -m "Add discount function"
[main f694af4] Add discount function
 1 file changed, 7 insertions(+), 1 deletion(-)
```

After `git add`, `git diff` prints nothing, because it compares the working folder with the staging area, and the two are now the same.

`git diff --staged` compares the staging area with the last commit. Its output is the same as the diff above, so here it is cut short with `...`. Check `git diff --staged` before you commit.

### Ignoring files: `.gitignore`

Next, we will move the price list into its own module (Chapter 14). Create a new file `prices.py`:

```python
# prices.py: price list of the items in the shop
price_list = {"tea": 3000, "coffee": 4000, "bread": 5000, "noodles": 3500}

```

Then change `cashier.py` so that it imports the list:

```python
# cashier.py: a simple cashier for a shop
from prices import price_list


def calculate_total(order):
    total = 0
    for item, quantity in order.items():
        total += price_list[item] * quantity
    return total


def calculate_discount(total, percent):
    return total - total * percent // 100


order = {"tea": 2, "bread": 1, "noodles": 2}
total = calculate_total(order)
print(f"Order total: Rp{total}")
print(f"After 10% discount: Rp{calculate_discount(total, 10)}")

```

When you run a program that imports your own module, Python creates a folder `__pycache__` (Chapter 14). Suppose you also keep the shop's Wi-Fi password in `secret.txt`.

```console
$ python3 cashier.py
Order total: Rp18000
After 10% discount: Rp16200
$ echo "shop-wifi-password: coffee123" > secret.txt
$ ls
__pycache__  cashier.py  prices.py  secret.txt
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   cashier.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        __pycache__/
        prices.py
        secret.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

The folder `__pycache__` does not need to be saved, because Python can create it again. The file `secret.txt` **must not** be saved, because Git history is hard to erase and is often shared.

Create a **`.gitignore`**, a list of files and folders that Git ignores: one name per line, with `/` at the end for folders.

```console
$ echo "__pycache__/" > .gitignore
$ echo ".venv/" >> .gitignore
$ echo "secret.txt" >> .gitignore
$ cat .gitignore
__pycache__/
.venv/
secret.txt
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   cashier.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .gitignore
        prices.py

no changes added to commit (use "git add" and/or "git commit -a")
```

`__pycache__/` and `secret.txt` are gone from the list. The line `.venv/` is there in advance for a virtual environment (Chapter 14). The file `.gitignore` itself is committed too, so that the rules are saved. The wildcards from Chapter 3 also work here, for example `*.log`.

These three changes are all one thing, so add them together with `git add .`. The dot means the current folder (Chapter 2): every change here is included, except what `.gitignore` tells Git to ignore.

```console
$ git add .
$ git status
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        new file:   .gitignore
        modified:   cashier.py
        new file:   prices.py

$ git commit -m "Move price list to prices.py"
[main 3ead8be] Move price list to prices.py
 3 files changed, 8 insertions(+), 3 deletions(-)
 create mode 100644 .gitignore
 create mode 100644 prices.py
$ git log --oneline
3ead8be (HEAD -> main) Move price list to prices.py
f694af4 Add discount function
0c73cba Add first cashier program
```

![Figure 15.2](images/ch15-commit-chain.png)

*Figure 15.2. The history of the shop-cashier project: three commits in a row; HEAD points to main, and main points to the newest commit.*

Every commit remembers the commit before it, which is called its **parent**. That is why the history forms a chain, as in Figure 15.2. Each new commit moves `main` (and HEAD along with it) forward to that commit.

### Undoing changes in the working folder: `git restore`

Suppose you accidentally overwrite `cashier.py` with `>` (Chapter 3):

```console
$ echo "print('test')" > cashier.py
$ cat cashier.py
print('test')
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   cashier.py

no changes added to commit (use "git add" and/or "git commit -a")
$ git restore cashier.py
$ python3 cashier.py
Order total: Rp18000
After 10% discount: Rp16200
```

`git restore cashier.py` throws away the changes in the working folder and brings the file back to the last version Git saved: what is in the staging area, or the last commit if you have not added anything since. The hint is already there in `git status`.

> [!WARNING]
> Be careful: changes you discard are gone forever, just like with `rm` (Chapter 3).

### Removing a file from the staging area: `git restore --staged`

Sometimes `git add .` puts the wrong file into the staging area.

```console
$ echo "just testing" > test.txt
$ git add .
$ git status
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        new file:   test.txt

$ git restore --staged test.txt
$ git status
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        test.txt

nothing added to commit but untracked files present (use "git add" to track)
$ rm test.txt
$ git status
On branch main
nothing to commit, working tree clean
```

`git restore --staged test.txt` takes the file out of the staging area (this is called *unstaging*), while its contents stay untouched, so this command is safe. The file is untracked again, and then we delete it with `rm`.

### Looking at old versions: `git show` and `git log -p`

To see what is in one commit, give its code (from `git log --oneline`) to `git show`:

```console
$ git show f694af4
commit f694af49785eb7008eb4358b6a11212c3674dd70
Author: Alex <alex@example.com>
Date:   Mon Dec 21 10:00:00 2026 +0700

    Add discount function

diff --git a/cashier.py b/cashier.py
...
```

The output has the commit's details, then its diff (the same as the diff above, so it is cut short). `git log -p` (from *patch*) shows the history together with the diff of every commit.

### Good habits

- **Commit small and often**, one thing per commit, so that commits are easy to read and to undo.
- **Run `git status` as often as you can**, and run your program before you commit.
- **Never commit passwords, tokens (secret codes used in place of a password), or secret keys.** Put their file names in `.gitignore` from the start, because a file that was ever committed stays in the history.

Summary of this chapter's commands:

| Command | What it does |
|---|---|
| `git config --global user.name "..."` | sets your name (once per computer) |
| `git init` | turns the current folder into a repository |
| `git status` | shows the state of the working folder and the staging area |
| `git add file` / `git add .` | puts changes into the staging area |
| `git commit -m "message"` | saves the contents of the staging area as a commit |
| `git log` / `git log --oneline` | shows the history |
| `git diff` / `git diff --staged` | shows changes not yet added / already added |
| `git restore file` | discards changes in the working folder |
| `git restore --staged file` | takes a file out of the staging area |
| `git show code` | shows the contents of one commit |

## Worked examples

### Example 1: Putting an existing project into Git

**Problem.** You have the letter grade program from Chapter 8, which you have rewritten as a function `letter_grade(score)` (Chapter 10).

The rules: 85 and above is an A, 70 and above a B, 55 and above a C, 40 and above a D, and anything lower an E. You want to start recording its history.

**Plan.** Create a project folder, run `git init`, save the program, check with `git status`, then `git add` and `git commit`.

```console
$ cd ~
$ mkdir exam-grades
$ cd exam-grades
$ git init
Initialized empty Git repository in /home/alex/exam-grades/.git/
```

Save the following program as `grades.py`. It still contains one mistake on purpose, which we will fix in Example 2.

```python
# grades.py: turn exam scores into letter grades
def letter_grade(score):
    if score > 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 55:
        return "C"
    elif score >= 40:
        return "D"
    else:
        return "E"


for score in [95, 85, 72, 40]:
    print(score, letter_grade(score))

```

```console
$ python3 grades.py
95 A
85 B
72 B
40 D
$ git add grades.py
$ git commit -m "Add letter grade program"
[main (root-commit) 4f0b99d] Add letter grade program
 1 file changed, 16 insertions(+)
 create mode 100644 grades.py
$ git log --oneline
4f0b99d (HEAD -> main) Add letter grade program
```

**Check.** The history has one commit, and `git status` will now say *working tree clean*. We ran `git init` in `exam-grades`, not in the home folder.

### Example 2: Two changes, two commits

**Problem.** A score of 85 should get an A, but the program prints B. You also want to write a note about the grading rules. Those are two separate things, so they should be two commits.

**Plan.** Fix `grades.py`, create `notes.txt`, look at the differences, then `git add` and `git commit` them one at a time.

Change the line `if score > 85:` to `if score >= 85:` in your editor, save, then create the note:

```python
# grades.py: turn exam scores into letter grades
def letter_grade(score):
    if score >= 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 55:
        return "C"
    elif score >= 40:
        return "D"
    else:
        return "E"


for score in [95, 85, 72, 40]:
    print(score, letter_grade(score))

```

```console
$ echo "An A is for scores of 85 and above." > notes.txt
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   grades.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        notes.txt

no changes added to commit (use "git add" and/or "git commit -a")
$ git diff
diff --git a/grades.py b/grades.py
index 4772587..6a2377f 100644
--- a/grades.py
+++ b/grades.py
@@ -1,6 +1,6 @@
 # grades.py: turn exam scores into letter grades
 def letter_grade(score):
-    if score > 85:
+    if score >= 85:
         return "A"
     elif score >= 70:
         return "B"
```

The diff shows one line that was replaced. `notes.txt` does not appear, because an untracked file has no old version to compare with. Now make two commits:

```console
$ python3 grades.py
95 A
85 A
72 B
40 D
$ git add grades.py
$ git commit -m "Fix A cutoff so that a score of 85 gets an A"
[main f75b727] Fix A cutoff so that a score of 85 gets an A
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git add notes.txt
$ git commit -m "Add note about grading rules"
[main 9e070cc] Add note about grading rules
 1 file changed, 1 insertion(+)
 create mode 100644 notes.txt
$ git log --oneline
9e070cc (HEAD -> main) Add note about grading rules
f75b727 Fix A cutoff so that a score of 85 gets an A
4f0b99d Add letter grade program
```

**Check.** We ran the program again before committing, and a score of 85 now gets an A. Think about the edge case too: a score of 84 must still get a B.

### Example 3: Rescuing a deleted file

**Problem.** You meant to delete `notes.txt`, but you typed `rm grades.py` by accident.

**Plan.** Do not panic, and do not commit anything. Check `git status`, then bring the file back with `git restore`.

```console
$ rm grades.py
$ ls
notes.txt
$ git status
On branch main
Changes not staged for commit:
  (use "git add/rm <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        deleted:    grades.py

no changes added to commit (use "git add" and/or "git commit -a")
$ git restore grades.py
$ ls
grades.py  notes.txt
$ python3 grades.py
95 A
85 A
72 B
40 D
```

To Git, deleting a file is also a change, with the status **deleted**. Because `grades.py` is in the last commit, `git restore` brings it back in full.

**Check.** The program runs with the same output. Remember the limit: a file that was never committed or added cannot be rescued.

### Example 4: Finding out when a line changed

**Problem.** A friend asks, "When was the rule for an A changed, and what exactly was changed?"

**Plan.** Look at only the history that touches `grades.py`, then show the relevant commit with `git show`.

```console
$ git log --oneline grades.py
f75b727 Fix A cutoff so that a score of 85 gets an A
4f0b99d Add letter grade program
$ git show f75b727
commit f75b7277a1fbbcad30c866c825417b2e94307b02
Author: Alex <alex@example.com>
Date:   Mon Dec 21 10:00:00 2026 +0700

    Fix A cutoff so that a score of 85 gets an A

diff --git a/grades.py b/grades.py
index 4772587..6a2377f 100644
--- a/grades.py
+++ b/grades.py
@@ -1,6 +1,6 @@
 # grades.py: turn exam scores into letter grades
 def letter_grade(score):
-    if score > 85:
+    if score >= 85:
         return "A"
     elif score >= 70:
         return "B"
```

A file name after `git log` limits the history to commits that changed that file, so the commit with the note does not appear. `git show` answers who (`Author`), when (`Date`), and what (the diff).

**Check.** This diff is the same as the one you saw in Example 2 before committing, so the commit saved exactly the change you intended.

## Partially worked examples

Fill in each `___`, then open the answer below the example. Work in a new folder.

### Example A

Create a recipe repository, save the first recipe, then view the history in short form.

```console
$ mkdir recipes
$ cd recipes
$ git ___
$ echo "Fried rice: rice, eggs, soy sauce" > recipe.txt
$ git ___ recipe.txt
$ git commit ___ "Add fried rice recipe"
$ git log ___
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `init`; `add`; `-m`; `--oneline`. The full session:

```console
$ mkdir recipes
$ cd recipes
$ git init
Initialized empty Git repository in /home/alex/recipes/.git/
$ echo "Fried rice: rice, eggs, soy sauce" > recipe.txt
$ git add recipe.txt
$ git commit -m "Add fried rice recipe"
[main (root-commit) 44b5c02] Add fried rice recipe
 1 file changed, 1 insertion(+)
 create mode 100644 recipe.txt
$ git log --oneline
44b5c02 (HEAD -> main) Add fried rice recipe
```

</details>

### Example B

This continues Example A. You accidentally overwrite `recipe.txt`, and then you put a secret file into the staging area by mistake. Fix both, then make sure the secret file is ignored for good.

```console
$ echo "Fried noodles" > recipe.txt
$ git ___
$ git ___ recipe.txt
$ echo "atm-pin: 1234" > passwords.txt
$ git add .
$ git restore ___ passwords.txt
$ echo "passwords.txt" > ___
$ git add .gitignore
$ git commit -m "Ignore passwords.txt"
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `status`; `restore`; `--staged`; `.gitignore`. The full session, continuing Example A:

```console
$ echo "Fried noodles" > recipe.txt
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   recipe.txt

no changes added to commit (use "git add" and/or "git commit -a")
$ git restore recipe.txt
$ echo "atm-pin: 1234" > passwords.txt
$ git add .
$ git restore --staged passwords.txt
$ echo "passwords.txt" > .gitignore
$ git add .gitignore
$ git commit -m "Ignore passwords.txt"
[main 47105d5] Ignore passwords.txt
 1 file changed, 1 insertion(+)
 create mode 100644 .gitignore
$ git status
On branch main
nothing to commit, working tree clean
```

The last `git status` is clean because `passwords.txt` is now ignored, and `recipe.txt` is back to its original contents.

</details>

## Common mistakes

**Committing before `git add`.** You type `git commit -m "Add menu"` right after creating a file, and Git refuses:

```console
$ git commit -m "Add menu"
On branch main

Initial commit

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        menu.txt

nothing added to commit but untracked files present (use "git add" to track)
```

This means nothing was put into the commit, but there are files Git does not track yet. A commit only saves what is in the staging area, and the staging area is still empty. The right way: run `git add menu.txt` first, then commit.

**Changing a file again after `git add`.** `git add` copies the file's contents *at that moment*, so later changes are not included yet:

```console
$ git add menu.txt
$ echo "Coffee: 4000" >> menu.txt
$ git status
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   menu.txt

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   menu.txt

```

The same file appears twice: part of it is ready to be committed, part of it is not. The right way: run `git add menu.txt` again before you commit.

**Running Git outside a repository.** You forgot to go into the project folder:

```console
$ cd ~
$ git status
fatal: not a git repository (or any of the parent directories): .git
```

Git did not find a `.git` in the current folder or in any folder above it. The right way: go to the project folder (`cd ~/menu`), then try again. Check with `pwd` if you are not sure where you are.

**Not introducing yourself first.** On a new computer that has not been set up, the first commit is refused with a long message:

```console
$ git commit -m "Add menu"
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.

fatal: unable to auto-detect email address (got '...')
```

Git does not know who the author is. The message already contains the fix: run the two `git config --global` commands with your own name and email, then commit again.

**Forgetting `-m`.** If you type just `git commit`, Git opens a text editor in the terminal for you to write the message, often Vim, which is confusing at first.

To get out, press `Esc`, type `:q!`, then press Enter. Git prints `Aborting commit due to empty commit message.` and cancels the commit. Try again with `git commit -m "message"`.

**Committing a secret file.** Deleting `secret.txt` and committing again does *not* remove it from the history; the old commit still contains it, and anyone can read it with `git show`. The right way: put its name in `.gitignore` before you commit.

If it is too late, assume the secret has leaked and change it right away.

## Recall check

Write your answers without looking, and only then check them against the first part of this chapter.

- What is a commit, and what is a repository?
- Name the three places in Git and the commands that move changes from one place to the next.
- What do the statuses untracked, modified, and deleted mean?
- What is the difference between `git diff` and `git diff --staged`?
- What is the difference between `git restore file` and `git restore --staged file`? Which one can make you lose work?
- What is the file `.gitignore` for, and what are three examples of what goes in it?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** You create an empty folder `recipes`, go into it, and run `git init`. Without running it, write the output of the `git status` that follows.

<details>
<summary>Answer 1</summary>

The output:

```console
$ mkdir recipes
$ cd recipes
$ git init
Initialized empty Git repository in /home/alex/recipes/.git/
$ git status
On branch main

No commits yet

nothing to commit (create/copy files and use "git add" to track)
```

A new repository has no files and no commits yet, so there is nothing to commit.

</details>

**2.** Write three commands to set the name `Rina Putri`, the email `rina@example.com`, and the initial branch name `main` on a new computer. Then write the command that shows those settings.

<details>
<summary>Answer 2</summary>

The commands:

```console
$ git config --global user.name "Rina Putri"
$ git config --global user.email "rina@example.com"
$ git config --global init.defaultBranch main
$ git config --global --list
user.name=Rina Putri
user.email=rina@example.com
init.defaultbranch=main
```

The quotation marks are required because the name contains a space. Another way to see the settings: `cat ~/.gitconfig`.

</details>

**3.** Explain in your own words what the staging area is and why Git uses it. Write 2 to 3 sentences.

<details>
<summary>Answer 3</summary>

Sample answer: the staging area holds the changes that will go into the next commit. It lets us choose which changes are saved together, so that each commit is about one thing even when many files are being changed.

</details>

**4.** For each of the following lines of `git status` output, give the state of the file and the command you would usually run next.

```text
        new file:   menu.py        (under "Changes to be committed")
        modified:   cashier.py     (under "Changes not staged for commit")
        data.csv                   (under "Untracked files")
```

<details>
<summary>Answer 4</summary>

`menu.py`: a new file that is already in the staging area; next, `git commit -m "..."`. `cashier.py`: tracked and modified, not added yet; next, `git diff` and then `git add cashier.py`.

`data.csv`: not tracked yet; `git add data.csv` if you want to save it, or put it in `.gitignore` if you do not.

</details>

### Medium

**5.** Predict the output of the last two commands, then check by running them in a new folder.

```console
$ git init
$ echo "tea" > menu.txt
$ git add menu.txt
$ git commit -m "Add tea to menu"
$ echo "coffee" >> menu.txt
$ echo "Rp3000" > prices.txt
$ git add menu.txt
$ git commit -m "Add coffee to menu"
$ git log --oneline
$ git status
```

<details>
<summary>Answer 5</summary>

There are two commits, and `prices.txt` is still untracked because it was never added.

```console
$ git init
Initialized empty Git repository in /home/alex/exercise5/.git/
$ echo "tea" > menu.txt
$ git add menu.txt
$ git commit -m "Add tea to menu"
[main (root-commit) e0ea66e] Add tea to menu
 1 file changed, 1 insertion(+)
 create mode 100644 menu.txt
$ echo "coffee" >> menu.txt
$ echo "Rp3000" > prices.txt
$ git add menu.txt
$ git commit -m "Add coffee to menu"
[main 05e5970] Add coffee to menu
 1 file changed, 1 insertion(+)
$ git log --oneline
05e5970 (HEAD -> main) Add coffee to menu
e0ea66e Add tea to menu
$ git status
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        prices.txt

nothing added to commit but untracked files present (use "git add" to track)
```

The hashes on your computer will be different. What matters: two lines of history, and one untracked file.

</details>

**6.** Your project folder contains `notes.py`, `data.csv`, the folder `__pycache__/`, the folder `.venv/`, and a file `api-key.txt` that holds a secret key. Write the right contents for `.gitignore`. Which files still appear as untracked in `git status`?

<details>
<summary>Answer 6</summary>

The contents of `.gitignore`:

```console
$ echo "__pycache__/" > .gitignore
$ echo ".venv/" >> .gitignore
$ echo "api-key.txt" >> .gitignore
$ git status
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .gitignore
        data.csv
        notes.py

nothing added to commit but untracked files present (use "git add" to track)
```

These still appear: `.gitignore`, `data.csv`, and `notes.py`. All three really do need to be saved.

</details>

**7.** Someone runs the following commands and cannot understand why the commit did not happen. Explain what happened and write the correct commands.

```text
$ echo "Meatball soup: 15000" > menu.txt
$ git commit -m "Add meatball soup"
...
nothing added to commit but untracked files present (use "git add" to track)
```

<details>
<summary>Answer 7</summary>

The file `menu.txt` was never put into the staging area, so the commit had nothing in it. The fix:

```console
$ echo "Meatball soup: 15000" > menu.txt
$ git add menu.txt
$ git commit -m "Add meatball soup"
[main (root-commit) e1a8952] Add meatball soup
 1 file changed, 1 insertion(+)
 create mode 100644 menu.txt
```

Remember the order: change, `git add`, and only then `git commit`.

</details>

**8.** Rewrite the following bad commit messages as good ones. What each commit changes is given in parentheses.

(a) `update` (adds a function that calculates the shipping cost).  
(b) `fix` (fixes a division by zero when the list of scores is empty).  
(c) `change` (renames the variable `x` to `item_count`).  
(d) `many changes` (adds a discount feature and fixes a typo in the README).

<details>
<summary>Answer 8</summary>

Sample answers:

(a) `Add shipping cost function`.

(b) `Fix division by zero when the score list is empty`.

(c) `Rename variable x to item_count`.

(d) Split it into two commits: `Add discount feature` and `Fix typo in README`. Other sentences are also correct as long as they are short, start with a verb, and describe one thing.

</details>

### Challenging

**9.** The project `report` contains `report.py`, which is already committed. You want to add a line to `log.txt`, but you mistype and run `echo "done" > report.py`.

Write commands to (a) confirm what happened, (b) bring `report.py` back, and (c) check that the file has been recovered. What would happen if `report.py` had never been committed or added?

<details>
<summary>Answer 9</summary>

The commands:

```console
$ echo "done" > report.py
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   report.py

no changes added to commit (use "git add" and/or "git commit -a")
$ git restore report.py
$ git status
On branch main
nothing to commit, working tree clean
$ cat report.py
print("Monthly report")
```

`git status` confirms that `report.py` changed, `git restore` brings it back, and *working tree clean* proves that its contents have been recovered. If the file had never been committed or added, Git would have no copy of it, so its old contents would be lost.

</details>

**10.** Read the following diff. Explain in words what changed, how many lines were removed, and how many lines were added.

```text
diff --git a/shipping.py b/shipping.py
--- a/shipping.py
+++ b/shipping.py
@@ -1,4 +1,5 @@
 def shipping_cost(distance):
-    return distance * 2000
+    rate = 2500
+    return 5000 + distance * rate
 
 print(shipping_cost(4))
```

<details>
<summary>Answer 10</summary>

One line was removed (`return distance * 2000`) and two were added (`rate = 2500` and `return 5000 + distance * rate`).

The shipping cost changed from Rp2,000 per km to Rp5,000 plus Rp2,500 per km. The `def` line, the blank line, and the `print` line did not change, so the piece grew from 4 to 5 lines.

</details>

**11.** In the repository `shop`, you changed two files: you corrected a price in `menu.py` and a typo in `README.txt`. Both files have been committed before. Write the sequence of commands that saves the two changes as **two separate commits**, with good messages, then shows the history in short form.

<details>
<summary>Answer 11</summary>

The commands:

```console
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   README.txt
        modified:   menu.py

no changes added to commit (use "git add" and/or "git commit -a")
$ git add menu.py
$ git commit -m "Update tea price to 3500"
[main 9ac4bcf] Update tea price to 3500
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git add README.txt
$ git commit -m "Fix typo in README"
[main ce070aa] Fix typo in README
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git log --oneline
ce070aa (HEAD -> main) Fix typo in README
9ac4bcf Update tea price to 3500
69a7550 Add menu and README
```

The key is to `git add` one file, commit, then repeat for the next file. The two commits may also be made in the opposite order.

</details>

**12.** Find the three mistakes in the following session, explain what each error message means, then write the correct commands.

```text
$ git add.
git: 'add.' is not a git command. See 'git --help'.

The most similar command is
        add
$ git add menu.txt
$ git commit -m Add menu
error: pathspec 'menu' did not match any file(s) known to git
$ git commit -m "Add menu"
$ git log -oneline
fatal: unrecognized argument: -oneline
```

<details>
<summary>Answer 12</summary>

The correct session:

```console
$ git add .
$ git commit -m "Add menu"
[main (root-commit) ec97837] Add menu
 1 file changed, 1 insertion(+)
 create mode 100644 menu.txt
$ git log --oneline
ec97837 (HEAD -> main) Add menu
```

First, `git add.` without a space makes Git look for a subcommand `add.`, which does not exist; Git even suggests the similar subcommand, `add`.

Second, without quotation marks only `Add` becomes the message, and `menu` is taken as a file name (a *pathspec*) that Git does not know. Third, `-oneline` with a single hyphen is an *unrecognized argument*; the correct form is `--oneline`.

</details>

### Mixed review

**13.** (Chapter 4) The file `sales.csv` contains a header line `item,quantity` and lines such as `tea,3`, `coffee,2`, `tea,5`, `bread,1`, `tea,2`. Write one command that counts how many lines contain `tea`, and one pipeline that shows each item name together with how many times it appears.

<details>
<summary>Answer 13</summary>

The commands:

```console
$ grep -c tea sales.csv
3
$ cut -d, -f1 sales.csv | sort | uniq -c
      1 bread
      1 coffee
      1 item
      3 tea
```

`grep -c` counts the matching lines. `cut` takes the first column, `sort` puts identical lines next to each other, and `uniq -c` counts them. The header `item` is counted too; leave it out by inserting `grep -v item |` before `sort`.

</details>

**14.** (Chapter 12) Write a function `count_words(sentence)` that returns a dictionary with how many times each word appears. Uppercase and lowercase letters count as the same. Example: `count_words("Tea bag tea cup")` gives `{"tea": 2, "bag": 1, "cup": 1}`.

<details>
<summary>Answer 14</summary>

The function:

```python
def count_words(sentence):
    counts = {}
    for word in sentence.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


print(count_words("Tea bag tea cup"))
```

The output:

```text
{'tea': 2, 'bag': 1, 'cup': 1}
```

`lower()` makes all the letters lowercase, `split()` breaks the sentence into words, and `get(word, 0)` gives 0 for a word that has not appeared yet. Another way, with `if word in counts:`, is also correct.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [The Missing Semester 2026, Version Control and Git](https://missing.csail.mit.edu/2026/version-control/)
- [Pro Git, 2.2 Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)
- [Pro Git, 2.4 Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)

---

[← Chapter 14](14-files-and-modules.md) · [All chapters](README.md) · [Chapter 16 →](16-branches-merging-and-github.md)
