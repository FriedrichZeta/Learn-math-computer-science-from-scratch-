# Chapter 3. The terminal: managing files and folders

[← Chapter 2](02-the-terminal-moving-around-and-looking-inside-folders.md) · [All chapters](README.md) · [Chapter 4 →](04-the-terminal-combining-commands.md)

> [!NOTE]
> After this chapter, you will be able to create, fill, read, copy, move, rename, and delete files and folders directly from the terminal. You will also be able to use wildcards to handle many files at once safely, and to set up a tidy project folder.
>
> **Prerequisites:** Chapter 1 (files, folders, paths) and Chapter 2 (`pwd`, `ls`, `cd`, `echo`).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Creating folders with `mkdir`](#creating-folders-with-mkdir)
  - [Creating empty files with `touch`](#creating-empty-files-with-touch)
  - [Writing text to a file: `>` and `>>`](#writing-text-to-a-file--and-)
  - [Opening a file in an editor from the terminal](#opening-a-file-in-an-editor-from-the-terminal)
  - [Reading long files: `head`, `tail`, and `less`](#reading-long-files-head-tail-and-less)
  - [Copying with `cp`](#copying-with-cp)
  - [Moving and renaming with `mv`](#moving-and-renaming-with-mv)
  - [Deleting with `rm` and `rmdir`](#deleting-with-rm-and-rmdir)
  - [Wildcards: one pattern for many files](#wildcards-one-pattern-for-many-files)
  - [Setting up a project folder](#setting-up-a-project-folder)
- [Worked examples](#worked-examples)
  - [Example 1: The skeleton of a project folder](#example-1-the-skeleton-of-a-project-folder)
  - [Example 2: A daily expense log](#example-2-a-daily-expense-log)
  - [Example 3: Tidying up the downloads folder](#example-3-tidying-up-the-downloads-folder)
  - [Example 4: Deleting temporary files safely](#example-4-deleting-temporary-files-safely)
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

In Chapter 2 you learned to look around inside the computer.

Now you will learn to change things. A programmer's daily work is full of small steps like these: creating a project folder, copying an example file, renaming a file that was mistyped, and throwing away temporary files.

In the terminal, all of that is fast, precise, and can be repeated in exactly the same way tomorrow.

You will also use this skill when you later learn machine learning. Training data often consists of thousands of files, such as images grouped into one folder per category. With one command and a wildcard, a thousand files can be moved in an instant.

## Core concepts

This chapter starts from a home folder that is still empty. Open the terminal and type each command yourself. Remember that the `$` sign is the prompt, so you do not type it.

### Creating folders with `mkdir`

The `mkdir` command (from *make directory*) creates a new folder. Its argument is the name of the folder you want to create.

```console
$ pwd
/home/alex
$ mkdir practice
$ ls
practice
$ cd practice
$ mkdir notes photos
$ ls
notes  photos
```

Notice two things. First, `mkdir` prints nothing when it succeeds. In the terminal, silence usually means success. Second, you may give several names at once, and each name becomes one folder.

If the folder already exists, `mkdir` refuses and tells you why:

```console
$ mkdir photos
mkdir: cannot create directory ‘photos’: File exists
```

Read this message from the left. First comes the name of the command that is complaining (`mkdir`), then what failed (*cannot create directory*), then the reason (*File exists*, meaning something with that name is already there).

On a Mac the wording is slightly different, for example `mkdir: photos: File exists`, but the meaning is the same. The shape of the quotes around the name can also differ from computer to computer.

Now try to create a folder inside a folder that does not exist yet:

```console
$ mkdir projects/data/raw
mkdir: cannot create directory ‘projects/data/raw’: No such file or directory
$ mkdir -p projects/data/raw
$ ls -R projects
projects:
data

projects/data:
raw

projects/data/raw:
```

The first command fails because the folders `projects` and `projects/data` do not exist yet. The option `-p` (from *parents*) tells `mkdir` to create all the parent folders it needs at the same time. As a bonus, `mkdir -p` does not complain if the folder already exists.

To see the result, we use `ls -R` (from *recursive*, going deeper and deeper). This option shows the contents of the folder, then the contents of each subfolder, and so on.

A line that ends with a colon is the name of a folder, and the lines below it are its contents. The `raw` folder is still empty, so there is nothing below its name.

### Creating empty files with `touch`

The `touch` command creates an empty file if the file does not exist yet. If the file already exists, `touch` only updates its last-changed time, without changing its contents.

```console
$ touch notes/shopping.txt notes/ideas.txt
$ ls -l notes
total 0
-rw-r--r-- 1 alex alex 0 ... ideas.txt
-rw-r--r-- 1 alex alex 0 ... shopping.txt
```

Remember from Chapter 2 how to read `ls -l`. The number `0` before the date is the file size in bytes, and both files are indeed still empty.

In this module, three dots `...` in the output replace a part that is sure to be different on your computer, here the date and time.

### Writing text to a file: `>` and `>>`

You already know `echo`, which prints text to the screen. With the `>` sign, the text does not appear on the screen but is sent to a file. Sending output somewhere else like this is called **redirection**. Chapter 4 covers it in more depth.

To see what is in a file, use `cat` (from *concatenate*, to join together). This command prints the whole contents of a file to the screen.

```console
$ echo "rice 5 kg" > notes/shopping.txt
$ cat notes/shopping.txt
rice 5 kg
$ echo "cooking oil 2 liters" >> notes/shopping.txt
$ echo "eggs 1 kg" >> notes/shopping.txt
$ cat notes/shopping.txt
rice 5 kg
cooking oil 2 liters
eggs 1 kg
```

There are two signs that look alike, and the difference is very important:

- `>` writes the file from the start. If the file already contains something, the old contents are **deleted** without asking. If the file does not exist yet, it is created.
- `>>` adds text to the end of the file. The old contents are safe. If the file does not exist yet, it is also created.

See what happens if you accidentally use `>` when you meant to add a line:

```console
$ echo "sugar 1 kg" > notes/shopping.txt
$ cat notes/shopping.txt
sugar 1 kg
```

The three earlier lines are gone, and the terminal has no "undo" button. Let us write the list again correctly, then look at the size of the file.

```console
$ echo "rice 5 kg" > notes/shopping.txt
$ echo "cooking oil 2 liters" >> notes/shopping.txt
$ echo "eggs 1 kg" >> notes/shopping.txt
$ echo "sugar 1 kg" >> notes/shopping.txt
$ ls -l notes/shopping.txt
-rw-r--r-- 1 alex alex 52 ... notes/shopping.txt
```

Its size is 52 bytes. The text "rice 5 kg" has 9 characters, and `echo` adds one invisible character at the end, the **newline** marker. Each ordinary letter is stored as one byte (Chapter 1), so the four lines take 10 + 21 + 10 + 11 = 52 bytes.

`cat` can also take several files. Their contents are printed in order, joined into one. That is where the name *concatenate* comes from.

```console
$ echo "open a small coffee shop" > notes/ideas.txt
$ cat notes/shopping.txt notes/ideas.txt
rice 5 kg
cooking oil 2 liters
eggs 1 kg
sugar 1 kg
open a small coffee shop
```

### Opening a file in an editor from the terminal

`echo` is fine for one or two lines. For longer text, including the Python programs you will write later, use a text editor such as Visual Studio Code (Chapter 1). If VS Code is installed, you can open it straight from the terminal:

- `code .` opens the current folder in VS Code. Remember, the dot means "this folder".
- `code notes/ideas.txt` opens one file. If the file does not exist yet, VS Code opens an empty page, and the file is created when you save.

On Windows, the VS Code installer usually sets up the `code` command for you. On a Mac, open VS Code, press Cmd+Shift+P, then choose "Shell Command: Install 'code' command in PATH". If the terminal answers `command not found`, close the terminal, open it again, and try once more.

For practice, create the file `guests.txt` in the `practice` folder with your editor. It contains the names of fifteen guests at a savings club meeting, one name per line. Use these names: Ani, Budi, Citra, Dewi, Eko, Fajar, Gita, Hadi, Indah, Joko, Kartika, Lukman, Maya, Nanda, Oki.

### Reading long files: `head`, `tail`, and `less`

`cat` prints everything at once. With a long file, the screen fills up immediately and the beginning scrolls out of view. There are three commands that work better.

The `head` command shows the first 10 lines, and `tail` shows the last 10 lines. With the option `-n` followed by a number, you choose the number of lines yourself.

```console
$ head guests.txt
Ani
Budi
Citra
Dewi
Eko
Fajar
Gita
Hadi
Indah
Joko
$ head -n 3 guests.txt
Ani
Budi
Citra
$ tail -n 2 guests.txt
Nanda
Oki
```

`tail` is very useful for log files that keep growing at the bottom, because the newest line is always at the end.

The third command is `less`, which shows a file one screen at a time. Type `less guests.txt`, then use these keys:

- Space to go down one screen, and `b` to go up one screen.
- The up and down arrows to move one line.
- `/` followed by a word, then Enter, to search for that word.
- `q` (from *quit*) to return to the prompt.

If you are not sure how to get out of `less`, just remember one letter: `q`.

### Copying with `cp`

The `cp` command (from *copy*) makes a copy. Its form is `cp source destination`. The source file stays where it is, and a new file with the same contents appears at the destination.

```console
$ cp notes/shopping.txt notes/shopping-backup.txt
$ ls notes
ideas.txt  shopping-backup.txt  shopping.txt
```

If the destination is a folder that already exists, the copy is placed inside that folder with the same name. The slash at the end of `notes/` is not required, but it makes your intention clear: "into this folder".

```console
$ cp guests.txt notes/
$ ls notes
guests.txt  ideas.txt  shopping-backup.txt  shopping.txt
```

To copy a folder with everything in it, `cp` needs the option `-r` (*recursive*). Without that option, `cp` refuses:

```console
$ cp notes archive
cp: -r not specified; omitting directory 'notes'
$ cp -r notes archive
$ ls -1
archive
guests.txt
notes
photos
projects
$ ls archive
guests.txt  ideas.txt  shopping-backup.txt  shopping.txt
```

The first message means "the option -r was not given, so the folder 'notes' is skipped". Here we also use `ls -1` (the digit one, not the letter l), which shows one name per line.

Long listings are easier to read that way, and they look the same no matter how wide your terminal window is.

One thing to watch out for: if the destination file already exists, `cp` overwrites it without asking. Add the option `-i` (*interactive*) if you want to be asked first.

### Moving and renaming with `mv`

The `mv` command (from *move*) has two uses that are really one idea. Its form is the same as `cp`, namely `mv source destination`, but the source does not stay behind.

- If the destination is a new name, `mv` **renames**.
- If the destination is a folder that already exists, `mv` **moves** the file into that folder.

```console
$ mv notes/ideas.txt notes/business-ideas.txt
$ ls notes
business-ideas.txt  guests.txt  shopping-backup.txt  shopping.txt
$ mv guests.txt projects/
$ ls -1
archive
notes
photos
projects
$ ls projects
data  guests.txt
```

To the computer, renaming and moving really are the same job: changing the path of a file. Going from `notes/ideas.txt` to `notes/business-ideas.txt` is a rename. Going from `guests.txt` to `projects/guests.txt` is a move to another folder.

Unlike `cp`, the `mv` command can move a folder without the option `-r`. Let us rename the `photos` folder to `gallery`:

```console
$ mv photos gallery
$ ls -1
archive
gallery
notes
projects
```

Like `cp`, the `mv` command also overwrites an existing destination file without asking. The option `-i` works here too.

![Figure 3.1](images/ch03-cp-mv.png)

*Figure 3.1. After cp, the file is in two places; after mv, the file is only at the destination.*

### Deleting with `rm` and `rmdir`

The `rm` command (from *remove*) deletes files. Take this warning seriously: **files deleted with `rm` do not go to the trash**. They are gone immediately, and usually cannot be brought back.

```console
$ rm notes/shopping-backup.txt
$ ls notes
business-ideas.txt  guests.txt  shopping.txt
$ rm archive
rm: cannot remove 'archive': Is a directory
$ rm -r archive
$ ls -1
gallery
notes
projects
```

Plain `rm` refuses to delete a folder (*Is a directory*). The option `-r` deletes a folder with everything in it, including subfolders. Use it carefully: a single command can wipe out months of work.

There is a gentler way to delete a folder, namely `rmdir` (from *remove directory*). This command only deletes folders that are **empty**. That is exactly what protects you.

```console
$ rmdir gallery
$ rmdir projects
rmdir: failed to remove 'projects': Directory not empty
$ ls -1
notes
projects
```

The `gallery` folder is empty, so it is deleted. The `projects` folder still has something in it, so `rmdir` refuses (*Directory not empty*).

If you want to be asked before each deletion, add the option `-i`:

```console
$ rm -i notes/guests.txt
rm: remove regular file 'notes/guests.txt'?
$ ls notes
business-ideas.txt  shopping.txt
```

The terminal asks whether to remove the ordinary file `notes/guests.txt`, then waits. Type `y` (for *yes*) and Enter to delete it, or `n` to cancel.

In your terminal, the letter you type appears at the end of the question line (it is not shown in the block above). On a Mac, the question is shorter: `remove notes/guests.txt?`.

You may come across the command `rm -rf` on the internet. The option `-f` (*force*) makes `rm` never ask and never complain, so `-rf` deletes anything without mercy.

Do not run it before you are one hundred percent sure what will be deleted, and do not blindly copy it from any website.

### Wildcards: one pattern for many files

Typing the names of two hundred photos one by one clearly makes no sense. For that there are **wildcards**, special characters that stand for part of a file name.

- `*` (asterisk) matches any text, of any length, including empty text.
- `?` (question mark) matches exactly one character.

Let us set up a sample folder:

```console
$ mkdir camera
$ cd camera
$ touch photo-1.jpg photo-2.jpg photo-31.jpg video-1.mp4 notes.txt
$ ls
notes.txt  photo-1.jpg  photo-2.jpg  photo-31.jpg  video-1.mp4
```

The most important thing about wildcards: they are translated by the **shell** (Chapter 2), not by the command.

Before the command runs, the shell replaces the pattern with the list of file names that match. That is why the safest way to see what a pattern contains is `echo`, which only prints the result of that translation.

```console
$ echo *.jpg
photo-1.jpg photo-2.jpg photo-31.jpg
$ echo photo-?.jpg
photo-1.jpg photo-2.jpg
$ echo *-1.*
photo-1.jpg video-1.mp4
$ echo *
notes.txt photo-1.jpg photo-2.jpg photo-31.jpg video-1.mp4
```

The pattern `photo-?.jpg` does not match `photo-31.jpg`, because `31` is two characters. The pattern `*-1.*` means "anything, then `-1.`, then anything". The wildcard `*` also does not include hidden files, the ones whose names start with a dot (Chapter 1).

If no file matches, bash leaves the pattern as it is. As a result, the command receives the literal text `*.png` and looks for a file that is really called `*.png`:

```console
$ ls *.png
ls: cannot access '*.png': No such file or directory
$ echo *.png
*.png
```

A habit that will save you: **check a pattern with `echo` or `ls` before you use it with `rm` or `mv`**. When the list you see is right, replace `echo` with the real command.

```console
$ echo photo-?.jpg
photo-1.jpg photo-2.jpg
$ rm photo-?.jpg
$ ls
notes.txt  photo-31.jpg  video-1.mp4
$ cd ..
```

### Setting up a project folder

A tidy project separates files by their role. The following simple layout suits the small projects you will do later:

```text
coffee-shop/
├── code/         Python programs
│   └── cashier.py
├── data/         data files, such as sales
├── info.txt      a short description of the project
└── notes/        notes and work plans
```

Use folder names that are short, lowercase, and without spaces (Chapter 1). Keep one project in one parent folder, so that the whole project can be copied or moved with one command, and later put into Git (Chapter 15).

Here is a summary of the commands in this chapter:

| Command | Meaning | Example |
|---|---|---|
| `mkdir` | create a folder (`-p`: with its parents) | `mkdir -p a/b/c` |
| `touch` | create an empty file | `touch notes.txt` |
| `>` and `>>` | overwrite a file and add to a file | `echo "text" >> notes.txt` |
| `cat` | print the contents of a file | `cat notes.txt` |
| `head`, `tail` | first lines, last lines (`-n`: how many) | `tail -n 5 notes.txt` |
| `less` | read one screen at a time (`q`: quit) | `less notes.txt` |
| `cp` | copy (`-r`: a folder) | `cp -r projects backup` |
| `mv` | move or rename | `mv old.txt new.txt` |
| `rm` | delete (`-r`: a folder, `-i`: ask first) | `rm -i old.txt` |
| `rmdir` | delete an empty folder | `rmdir empty` |

## Worked examples

### Example 1: The skeleton of a project folder

**Problem.** You want to start a project for a coffee shop's cashier program, with the folder layout from the previous section.

**Plan.** Go back to the home folder. Create the parent folder and its three subfolders at once with a single `mkdir -p`. Create two files with `touch`, fill the description file with `echo`, then check the result with `ls -R` and `cat`.

```console
$ cd ~
$ mkdir -p coffee-shop/notes coffee-shop/data coffee-shop/code
$ touch coffee-shop/info.txt coffee-shop/code/cashier.py
$ echo "A simple cashier program for a coffee shop." > coffee-shop/info.txt
$ ls -R coffee-shop
coffee-shop:
code  data  info.txt  notes

coffee-shop/code:
cashier.py

coffee-shop/data:

coffee-shop/notes:
$ cat coffee-shop/info.txt
A simple cashier program for a coffee shop.
```

**Explanation.** `mkdir -p` receives three paths. The `coffee-shop` folder is created only once, when the first path is handled. `touch` creates an empty `cashier.py`, which will be filled with Python code starting in Chapter 5.

**Check.** `ls -R` shows every folder in the right place. Run the same `mkdir -p` command again: there is no error, and nothing changes.

### Example 2: A daily expense log

**Problem.** Every day you want to record one shop expense and its amount (Rp is the Indonesian rupiah) in a file, without deleting the entries from earlier days.

**Plan.** Use `>>`, because it adds to the end of the file and creates the file if it does not exist yet. To see the latest entry, use `tail -n 1`.

```console
$ cd ~/coffee-shop/notes
$ echo "monday: plastic cups Rp25,000" >> expenses.txt
$ echo "tuesday: sugar Rp18,000" >> expenses.txt
$ echo "wednesday: electricity bill Rp150,000" >> expenses.txt
$ cat expenses.txt
monday: plastic cups Rp25,000
tuesday: sugar Rp18,000
wednesday: electricity bill Rp150,000
$ tail -n 1 expenses.txt
wednesday: electricity bill Rp150,000
```

**Explanation.** The file `expenses.txt` does not exist before the first line. `>>` creates it, and the next two lines are added below.

**Check.** If one day you type `>` by mistake, all the old entries are gone. So make a backup every now and then with `cp expenses.txt expenses-backup.txt`.

### Example 3: Tidying up the downloads folder

**Problem.** Your downloads folder is a mess. It contains a mix of photos, documents, songs, and other files. You want to separate them into the subfolders `images`, `documents`, `music`, and `other`.

**Plan.** First look at what is in the folder. Create the four subfolders. For each group, check the pattern with `echo`, then move the files with `mv`. Finally, move what is left and check the result.

The sample folder below is made with `touch`, so you can try this without disturbing your real downloads folder.

```console
$ cd ~
$ mkdir downloads
$ cd downloads
$ touch beach-photo.jpg graduation-photo.jpg screenshot.png monthly-report.pdf electricity-bill.pdf cover-letter.docx folk-song.mp3 meeting-notes.txt cashier-app.zip
$ ls -1
beach-photo.jpg
cashier-app.zip
cover-letter.docx
electricity-bill.pdf
folk-song.mp3
graduation-photo.jpg
meeting-notes.txt
monthly-report.pdf
screenshot.png
$ mkdir images documents music other
$ echo *.jpg *.png
beach-photo.jpg graduation-photo.jpg screenshot.png
$ mv *.jpg *.png images/
$ echo *.pdf *.docx
electricity-bill.pdf monthly-report.pdf cover-letter.docx
$ mv *.pdf *.docx documents/
$ mv *.mp3 music/
$ ls -1
cashier-app.zip
documents
images
meeting-notes.txt
music
other
```

Only two loose files are left, and you may be tempted to type `mv * other/`. Do not, because `*` also matches the names of the folders `documents`, `images`, `music`, and even `other` itself.

As a result, both files and the three other folders would go into `other`, along with the complaint `mv: cannot move 'other' to a subdirectory of itself, 'other/other'` (a folder cannot be moved into itself).

It is safer to give the exact pattern:

```console
$ mv *.txt *.zip other/
$ ls
documents  images  music  other
$ ls images documents music other
documents:
cover-letter.docx  electricity-bill.pdf  monthly-report.pdf

images:
beach-photo.jpg  graduation-photo.jpg  screenshot.png

music:
folk-song.mp3

other:
cashier-app.zip  meeting-notes.txt
```

![Figure 3.2](images/ch03-tidy-downloads.png)

*Figure 3.2. The downloads folder before and after tidying up with wildcards and mv.*

**Explanation.** One `mv` command may take many sources, as long as its last argument is the destination folder. When `ls` is given several folders, the contents of each folder are shown below its name, in alphabetical order.

**Check.** Count the files: there were nine at first, and now there are 3 + 3 + 1 + 2 = 9, so nothing is missing. Also try `echo *.gif`: the pattern is printed as it is, a sign that no file matches.

### Example 4: Deleting temporary files safely

**Problem.** The `assignments` folder contains a report, an image, and a few temporary drafts ending in `.tmp`. You want to throw away all the drafts without risking the loss of other files.

**Plan.** Make a backup of the whole folder with `cp -r`. Check the pattern with `echo`. Delete with `rm`. Once you are sure the result is right, throw away the backup.

```console
$ cd ~
$ mkdir assignments
$ touch assignments/report.txt assignments/image.png assignments/draft-1.tmp assignments/draft-2.tmp
$ cp -r assignments assignments-backup
$ echo assignments/* .tmp
assignments/draft-1.tmp assignments/draft-2.tmp assignments/image.png assignments/report.txt .tmp
```

Look at that last line. Because of a typo, there is a space between `*` and `.tmp`, so the shell reads it as two patterns: `assignments/*` (all the files) and `.tmp`. If that command had been `rm`, your report and your image would have been deleted too.

Luckily we only used `echo`. Fix the pattern:

```console
$ echo assignments/*.tmp
assignments/draft-1.tmp assignments/draft-2.tmp
$ rm assignments/*.tmp
$ ls assignments
image.png  report.txt
$ rm -r assignments-backup
$ ls -1
assignments
coffee-shop
downloads
practice
```

**Explanation.** The pattern `assignments/*.tmp` only matches files in the `assignments` folder whose names end in `.tmp`. The backup is deleted last, after `ls assignments` has proved that the important files are still there.

**Check.** Run `echo assignments/*.tmp` again. Now the output is `assignments/*.tmp` itself, which means that no files match anymore.

## Partially worked examples

Fill in each `___`, run the commands in your terminal, then open the answer below the example.

### Example A

You want to create the folders `college/semester-1/math` and `college/semester-1/programming` with one command. Then you write one line to the file `notes.txt` in the programming folder, and show its contents.

```console
$ cd ~
$ mkdir ___ college/semester-1/math college/semester-1/programming
$ echo "Week 1: learning the terminal" ___ college/semester-1/programming/notes.txt
$ ___ college/semester-1/programming/notes.txt
Week 1: learning the terminal
$ ls college/semester-1
math  programming
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `-p`; `>` (or `>>`, because the file does not exist yet); `cat`.

```console
$ cd ~
$ mkdir -p college/semester-1/math college/semester-1/programming
$ echo "Week 1: learning the terminal" > college/semester-1/programming/notes.txt
$ cat college/semester-1/programming/notes.txt
Week 1: learning the terminal
$ ls college/semester-1
math  programming
```

</details>

### Example B

The `album` folder contains `beach-1.jpg`, `beach-2.jpg`, and `mountain-1.jpg`. You want to create a subfolder `beach` and move only the beach photos into it. Check the pattern first.

```console
$ cd ~/album
$ mkdir beach
$ echo ___.jpg
beach-1.jpg beach-2.jpg
$ ___ beach-*.jpg ___
$ ls
beach  mountain-1.jpg
$ ls beach
beach-1.jpg  beach-2.jpg
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: `beach-*` (or `beach-?`); `mv`; `beach/`.

```console
$ cd ~/album
$ mkdir beach
$ echo beach-*.jpg
beach-1.jpg beach-2.jpg
$ mv beach-*.jpg beach/
$ ls
beach  mountain-1.jpg
$ ls beach
beach-1.jpg  beach-2.jpg
```

</details>

## Common mistakes

**Using `>` when you meant to add.**

The command `echo "coffee 1 kg" > shopping.txt` deletes all the old contents without any warning. The shell is not wrong; you really did tell it to write the file from scratch. To add a line, use `echo "coffee 1 kg" >> shopping.txt`.

**Using `mv` with a folder that turns out not to exist.**

You type `mv report.txt archive`, meaning to move the file into the `archive` folder. Because that folder does not exist, `mv` silently **renames** the file to `archive`.

Get into the habit of writing a slash at the end of a folder name, for example `mv report.txt archive/`.

If the folder does not exist, you get the message `mv: cannot move 'report.txt' to 'archive/': Not a directory`, not a surprise.

**Copying or deleting a folder without `-r`.**

The messages `cp: -r not specified; omitting directory 'notes'` and `rm: cannot remove 'archive': Is a directory` both mean "that is a folder, not a file".

For `cp`, add `-r`. For `rm`, stop for a moment and make sure that everything in the folder may really be lost, and only then use `rm -r`.

**Running a wildcard without checking it.**

A stray space as in `rm * .tmp` (a space before the dot) splits the pattern into two: `*`, which is all the files, and `.tmp`. Always run `echo` with the same pattern first, as in Example 4.

**Mistyping a file name.**

A message like `cat: shopping.tx: No such file or directory` means that there is no file with that name at the path you gave. Check the spelling with `ls`, and use the Tab key (Chapter 2) so the shell completes the name for you.

**Spaces in a file name.**

You want to create one file called "shopping list.txt", so you type `touch shopping list.txt`. Look at the result:

```console
$ cd ~/practice
$ touch shopping list.txt
$ ls
camera  list.txt  notes  projects  shopping
```

The shell splits arguments at every space, so two files are created: `shopping` and `list.txt`.

If you really need a space, wrap the name in quotes: `touch "shopping list.txt"`. Better still, follow the rules from Chapter 1 and use a hyphen: `touch shopping-list.txt`. You can delete the two wrong files with `rm shopping list.txt`.

## Recall check

Write your answers without looking, and only then check them against the chapter above.

- What is the difference between `>` and `>>` when the file already contains text?
- What is the option `-p` of `mkdir` for, and the option `-r` of `cp` and `rm`?
- When does `mv` rename, and when does `mv` move?
- What is the difference between `rm -r` and `rmdir`? Why must `rm` be treated with care?
- What do `*` and `?` mean as wildcards, and who translates them?
- How do you get out of `less`?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Write the commands to create a folder called `recipes` in the current folder, go into it, and then create an empty file `fried-rice.txt` there.

<details>
<summary>Answer 1</summary>

The following three commands. The `ls` at the end is only a check.

```console
$ mkdir recipes
$ cd recipes
$ touch fried-rice.txt
$ ls
fried-rice.txt
```

</details>

**2.** Without running it, predict the output of the last command:

```bash
echo "one" > numbers.txt
echo "two" >> numbers.txt
echo "three" > numbers.txt
echo "four" >> numbers.txt
cat numbers.txt
```

<details>
<summary>Answer 2</summary>

The output is two lines: `three`, then `four`.

```console
$ echo "one" > numbers.txt
$ echo "two" >> numbers.txt
$ echo "three" > numbers.txt
$ echo "four" >> numbers.txt
$ cat numbers.txt
three
four
```

The third line uses `>`, so "one" and "two" are deleted. The fourth line adds "four" below "three".

</details>

**3.** Explain in your own words the difference between `cp report.txt archive/` and `mv report.txt archive/`. Where can `report.txt` be found after each command?

<details>
<summary>Answer 3</summary>

`cp report.txt archive/` makes a copy. Afterwards there are two files, `report.txt` and `archive/report.txt`, with the same contents. `mv report.txt archive/` moves the file, so there is only `archive/report.txt`. Both commands need an `archive` folder that already exists.

</details>

**4.** The file `guests.txt` contains fifteen names. Write the command to show the first 4 names, then the command to show only the last name.

<details>
<summary>Answer 4</summary>

`head -n 4 guests.txt` and `tail -n 1 guests.txt`.

```console
$ head -n 4 guests.txt
Ani
Budi
Citra
Dewi
$ tail -n 1 guests.txt
Oki
```

</details>

### Medium

**5.** Write one command that creates the folders `store/warehouse/shelf-a` and `store/warehouse/shelf-b` at once, even though the `store` folder does not exist yet.

<details>
<summary>Answer 5</summary>

`mkdir -p store/warehouse/shelf-a store/warehouse/shelf-b`. The option `-p` creates `store` and `store/warehouse` first.

```console
$ mkdir -p store/warehouse/shelf-a store/warehouse/shelf-b
$ ls store/warehouse
shelf-a  shelf-b
```

</details>

**6.** A folder contains `data-new.csv`, `data-old.csv`, `report-1.txt`, `report-2.txt`, and `report-12.txt`. Predict the output of these three commands: `echo report-?.txt`, `echo *.csv`, and `echo data*`.

<details>
<summary>Answer 6</summary>

See the output below. `report-12.txt` does not match `report-?.txt` because `?` stands for only one character. `data*` matches both CSV files, because `*` stands for the rest of the name, however long it is.

```console
$ echo report-?.txt
report-1.txt report-2.txt
$ echo *.csv
data-new.csv data-old.csv
$ echo data*
data-new.csv data-old.csv
```

Bash puts the results of a wildcard in alphabetical order, so `data-new.csv` comes first.

</details>

**7.** Someone runs these two commands and gets errors. Explain what each message means, then write the correct commands.

```bash
cp thesis thesis-backup
rmdir thesis-old
```

The messages: `cp: -r not specified; omitting directory 'thesis'` and `rmdir: failed to remove 'thesis-old': Directory not empty`. Assume that the `thesis-old` folder really is no longer needed.

<details>
<summary>Answer 7</summary>

The first message means that `thesis` is a folder, so `-r` is needed. The second message means that `rmdir` only deletes empty folders. The correct commands:

```console
$ cp -r thesis thesis-backup
$ rm -r thesis-old
$ ls
thesis  thesis-backup
```

Before `rm -r`, it is a good idea to look at the contents first with `ls thesis-old`.

</details>

**8.** In the current folder there is a file called `Meeting Notes.txt` (with uppercase letters and a space). Write the command to rename it to `meeting-notes.txt`.

<details>
<summary>Answer 8</summary>

`mv "Meeting Notes.txt" meeting-notes.txt`. The quotes make the shell read the name with a space as one argument. Typing part of the name and then pressing Tab also works, because the shell will write `Meeting\ Notes.txt` with a backslash in front of the space.

```console
$ mv "Meeting Notes.txt" meeting-notes.txt
$ ls
meeting-notes.txt
```

</details>

### Challenging

**9.** The `rent` folder contains `bill-electricity-january.pdf`, `bill-water-january.pdf`, `rental-contract.pdf`, `photo-room-1.jpg`, `photo-room-2.jpg`, and `floor-plan.png`.

Write a series of commands, run from inside the `rent` folder, to create the subfolders `bills`, `documents`, and `photos`. Then move both bills to `bills`, the contract to `documents`, and all the images (`.jpg` and `.png`) to `photos`. Use wildcards wherever you can.

<details>
<summary>Answer 9</summary>

One correct answer:

```console
$ cd rent
$ mkdir bills documents photos
$ echo bill-*.pdf
bill-electricity-january.pdf bill-water-january.pdf
$ mv bill-*.pdf bills/
$ mv rental-contract.pdf documents/
$ mv *.jpg *.png photos/
$ ls photos bills
bills:
bill-electricity-january.pdf  bill-water-january.pdf

photos:
floor-plan.png  photo-room-1.jpg  photo-room-2.jpg
```

Move the bills with the pattern `bill-*.pdf`. The pattern `*.pdf` would also take `rental-contract.pdf` along if the contract is still there. Other orders are also correct, as long as every file ends up in the right folder.

</details>

**10.** The `thesis` folder contains `ch-1.txt`, `ch-2.txt`, `ch-1.tmp`, and `ch-2.tmp`. Write a safe series of commands to throw away the two `.tmp` files. First make a backup of the whole folder called `thesis-backup`. Then check your pattern, delete the files, and make sure that the `.txt` files are still there.

<details>
<summary>Answer 10</summary>

Back up, check, delete, then make sure:

```console
$ cp -r thesis thesis-backup
$ echo thesis/*.tmp
thesis/ch-1.tmp thesis/ch-2.tmp
$ rm thesis/*.tmp
$ ls thesis
ch-1.txt  ch-2.txt
```

If the result is right, you may delete the backup with `rm -r thesis-backup`, or just keep it to be safe.

</details>

**11.** Find the bug. In the current folder there is a `report.txt` and no `archive` folder. Rina runs:

```bash
mv report.txt archive
ls
```

Rina expects to see a folder `archive` containing `report.txt`, but `ls` only shows `archive`, and `cat archive` prints the contents of the report. What happened? Write the commands to fix it, so that in the end there is a folder `archive` containing `report.txt`.

<details>
<summary>Answer 11</summary>

Because there is no `archive` folder, `mv` renamed `report.txt` to `archive`, an ordinary file. The fix: change the name back, create the folder, then move the file with a slash at the end.

```console
$ mv archive report.txt
$ mkdir archive
$ mv report.txt archive/
$ ls archive
report.txt
```

If Rina had written `mv report.txt archive/` from the start, the result would have been the error message `Not a directory`, not a silent rename.

</details>

**12.** You teach a course, and every class needs the same folder layout. Create a folder `template` with the subfolders `materials` and `assignments`, and a file `schedule.txt` containing the line `Session 1: introduction to the terminal`. Then, from that template, create the folders `class-1` and `class-2` with exactly the same contents.

Finish with a command that shows the contents of the `schedule.txt` that belongs to `class-2`.

<details>
<summary>Answer 12</summary>

One possible answer:

```console
$ mkdir -p template/materials template/assignments
$ echo "Session 1: introduction to the terminal" > template/schedule.txt
$ cp -r template class-1
$ cp -r template class-2
$ ls class-2
assignments  materials  schedule.txt
$ cat class-2/schedule.txt
Session 1: introduction to the terminal
```

`cp -r` copies a folder together with its empty subfolders and its files. Because `class-1` and `class-2` do not exist yet, both are created as copies of `template`.

</details>

### Mixed review

**13.** (Chapter 2) You are in `/home/alex/practice/notes`. What is the output of `pwd` after you run `cd ../..`? And what is its output after `cd -`?

<details>
<summary>Answer 13</summary>

`/home/alex`, then `/home/alex/practice/notes`.

```console
$ cd /home/alex/practice/notes
$ cd ../..
$ pwd
/home/alex
$ cd -
/home/alex/practice/notes
```

Each `..` goes up one level. `cd -` returns to the previous folder and prints its path.

</details>

**14.** (Chapter 1) There is a file `/home/alex/coffee-shop/data/sales.csv`, and your current folder is `/home/alex/coffee-shop/code`. Write the relative path to that file from the current folder, and also its absolute path.

<details>
<summary>Answer 14</summary>

Relative path: `../data/sales.csv`. Absolute path: `/home/alex/coffee-shop/data/sales.csv`. From `code`, `..` goes up to `coffee-shop`, and then the path goes down into `data`.

```console
$ cd ~/coffee-shop/code
$ ls ../data/sales.csv
../data/sales.csv
$ ls /home/alex/coffee-shop/data/sales.csv
/home/alex/coffee-shop/data/sales.csv
```

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [The Missing Semester 2026, Course Overview + Introduction to the Shell](https://missing.csail.mit.edu/2026/course-shell/)
- [The Missing Semester 2026, Command-line Environment](https://missing.csail.mit.edu/2026/command-line-environment/)

---

[← Chapter 2](02-the-terminal-moving-around-and-looking-inside-folders.md) · [All chapters](README.md) · [Chapter 4 →](04-the-terminal-combining-commands.md)
