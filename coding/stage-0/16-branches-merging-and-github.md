# Chapter 16. Branches, merging, and GitHub

[← Chapter 15](15-git-basics-saving-the-history-of-your-work.md) · [All chapters](README.md) · [Chapter 17 →](17-final-projects-and-mixed-review.md)

> [!NOTE]
> After this chapter, you will be able to try new ideas on a separate branch without breaking the main version, then bring them back with a merge, including resolving conflicts.
>
> You will also be able to send and fetch history to and from another repository (a remote) with push, pull, and clone, and you will know the steps for connecting your project to GitHub.
>
> **Prerequisites:** Chapter 15 (Git basics). Some examples and exercises also use `echo` (Chapter 3), `grep` (Chapter 4), and reading files (Chapter 14).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Setting up a practice project](#setting-up-a-practice-project)
  - [Branches: separate lines of work](#branches-separate-lines-of-work)
  - [Creating and switching branches: `git switch`](#creating-and-switching-branches-git-switch)
  - [Merging: `git merge` and fast-forward](#merging-git-merge-and-fast-forward)
  - [Merge commits: two lines that both moved](#merge-commits-two-lines-that-both-moved)
  - [Merge conflicts](#merge-conflicts)
  - [Remotes: a repository somewhere else](#remotes-a-repository-somewhere-else)
  - [GitHub](#github)
- [Worked examples](#worked-examples)
  - [Example 1: Trying an idea, then throwing it away](#example-1-trying-an-idea-then-throwing-it-away)
  - [Example 2: Resolving a conflict by keeping both sides](#example-2-resolving-a-conflict-by-keeping-both-sides)
  - [Example 3: Push rejected because the remote has moved ahead](#example-3-push-rejected-because-the-remote-has-moved-ahead)
  - [Example 4: Sending a feature branch to the remote](#example-4-sending-a-feature-branch-to-the-remote)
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

In Chapter 15, your history was one straight line. In real work, you often try things that may not work out, while the version that already runs must stay safe.

Branches give you room for that. On a team, each person works on their own branch, and then the results are merged.

Remotes and GitHub give you a backup outside your laptop and a way to work with others. Most open source projects, including the machine learning libraries you will use, are developed on GitHub. A few small projects on GitHub also make a simple portfolio.

## Core concepts

### Setting up a practice project

You already set your name and email (`git config --global`) in Chapter 15, and once per computer is enough. Check that the settings are still there:

```console
$ git config --global --list
user.name=Alex
user.email=alex@example.com
init.defaultbranch=main
```

This chapter uses a new project, a program for the monthly bill of a boarding house, so that you can follow along from the start. The steps are the same as in Chapter 15:

```console
$ mkdir rent-bill
$ cd rent-bill
$ git init
Initialized empty Git repository in /home/alex/rent-bill/.git/
```

Save the following program as `bill.py` (Rp is the Indonesian rupiah):

```python
# bill.py: calculate the monthly boarding house bill
rent = 800000
electricity = 150000
water = 50000

total = rent + electricity + water
print("Melati House Bill")
print(f"Total this month: Rp{total}")

```

```console
$ python3 bill.py
Melati House Bill
Total this month: Rp1000000
$ git add bill.py
$ git commit -m "Add rent bill program"
[main (root-commit) 2174f34] Add rent bill program
 1 file changed, 8 insertions(+)
 create mode 100644 bill.py
```

### Branches: separate lines of work

A **branch** is its own line of history where you can make commits without disturbing other lines. Technically, a branch is just a **named label that points to a commit**, like the `main` label in Chapter 15, which moved forward with every new commit.

**HEAD** (Chapter 15) points to the branch you are currently on. New commits are always added to that branch, and only that branch's label moves forward.

The `git branch` command lists all branches. The `*` marks the current branch.

```console
$ git branch
* main
```

### Creating and switching branches: `git switch`

Suppose the owner of the boarding house wants to add a late fee, but the rules are not settled yet. Do the work on a new branch. The command `git switch -c feature-late-fee` creates a branch named `feature-late-fee` (the `-c` option stands for *create*) and switches to it right away.

```console
$ git switch -c feature-late-fee
Switched to a new branch 'feature-late-fee'
$ git branch
* feature-late-fee
  main
```

Now change `bill.py` in your editor:

```python
# bill.py: calculate the monthly boarding house bill
rent = 800000
electricity = 150000
water = 50000
days_late = 3
late_fee = days_late * 10000

total = rent + electricity + water + late_fee
print("Melati House Bill")
print(f"Late fee: Rp{late_fee}")
print(f"Total this month: Rp{total}")

```

```console
$ python3 bill.py
Melati House Bill
Late fee: Rp30000
Total this month: Rp1030000
$ git add bill.py
$ git commit -m "Add late fee"
[feature-late-fee 85cfd82] Add late fee
 1 file changed, 4 insertions(+), 1 deletion(-)
$ git log --oneline --graph --all
* 85cfd82 (HEAD -> feature-late-fee) Add late fee
* 2174f34 (main) Add rent bill program
```

The `--graph` option draws the lines of history with text characters, and `--all` shows all branches. Read from bottom to top: `main` is still at the first commit, while `feature-late-fee` and HEAD have moved forward one commit.

Now go back to `main` with `git switch main` (without `-c`, because the branch already exists), then run the program:

```console
$ git switch main
Switched to branch 'main'
$ python3 bill.py
Melati House Bill
Total this month: Rp1000000
```

The late fee is gone! Nothing is broken. When you switch branches, Git replaces the contents of your working folder with the contents of the commit on the branch you switch to, while your work stays safe on `feature-late-fee`. The main version stays intact until you decide to merge.

### Merging: `git merge` and fast-forward

The late fee rules have been approved. To bring the work on `feature-late-fee` into `main`, first be on `main`, then run **`git merge`** with the name of the branch you want to bring in:

```console
$ git merge feature-late-fee
Updating 2174f34..85cfd82
Fast-forward
 bill.py | 5 ++++-
 1 file changed, 4 insertions(+), 1 deletion(-)
$ git log --oneline --graph --all
* 85cfd82 (HEAD -> main, feature-late-fee) Add late fee
* 2174f34 Add rent bill program
```

**Fast-forward** means that `main` has had no new commits since `feature-late-fee` was created, so Git only needs to move the `main` label forward, without making a new commit. The line `bill.py | 5 ++++-` summarizes the changes: 4 lines added, 1 deleted.

You may delete a branch once it has been merged. Its commits are not lost, because they are now part of `main`; only the label is deleted.

```console
$ git branch -d feature-late-fee
Deleted branch feature-late-fee (was 85cfd82).
```

### Merge commits: two lines that both moved

A fast-forward is possible only when one of the lines has stood still.

Now for the more common situation. On the branch `new-readme`, you create a **README.md** file, which is a file that explains the project. The ending `.md` stands for **Markdown**, a simple text format; a line that starts with `#` becomes a heading.

```console
$ git switch -c new-readme
Switched to a new branch 'new-readme'
$ echo "# Rent Bill" > README.md
$ echo "A small program that calculates the monthly boarding house bill." >> README.md
$ git add README.md
$ git commit -m "Add README"
[new-readme bb540f3] Add README
 1 file changed, 2 insertions(+)
 create mode 100644 README.md
$ git switch main
Switched to branch 'main'
```

Meanwhile, on `main`, the title of the bill is made clearer. Change the title line in `bill.py`:

```python
# bill.py: calculate the monthly boarding house bill
rent = 800000
electricity = 150000
water = 50000
days_late = 3
late_fee = days_late * 10000

total = rent + electricity + water + late_fee
print("=== Melati House Bill ===")
print(f"Late fee: Rp{late_fee}")
print(f"Total this month: Rp{total}")

```

```console
$ git add bill.py
$ git commit -m "Make the bill title clearer"
[main 3071dc4] Make the bill title clearer
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git log --oneline --graph --all
* 3071dc4 (HEAD -> main) Make the bill title clearer
| * bb540f3 (new-readme) Add README
|/
* 85cfd82 Add late fee
* 2174f34 Add rent bill program
```

Now the history splits: `main` and `new-readme` each have one commit that the other does not have. Merge them:

```console
$ git merge new-readme -m "Merge branch new-readme"
Merge made by the 'ort' strategy.
 README.md | 2 ++
 1 file changed, 2 insertions(+)
 create mode 100644 README.md
$ git log --oneline --graph --all
*   79b967f (HEAD -> main) Merge branch new-readme
|\
| * bb540f3 (new-readme) Add README
* | 3071dc4 Make the bill title clearer
|/
* 85cfd82 Add late fee
* 2174f34 Add rent bill program
$ git branch -d new-readme
Deleted branch new-readme (was bb540f3).
```

This time Git made a **merge commit**, which is a commit with **two parents** that joins the two lines. `Merge made by the 'ort' strategy` only gives the name of Git's automatic merge method (*ort*).

Reading from the bottom, `|/` is where the history splits, and `|\` is where the two lines come together in the merge commit.

A merge commit needs a message, so we gave it `-m`. Without `-m`, Git opens an editor with the default message `Merge branch 'new-readme'`; save and close the editor (in Vim: `Esc`, `:wq`, Enter).

![Figure 16.1](images/ch16-branch-merge.png)

*Figure 16.1. Left: fast-forward, the main label simply moves forward. Right: a merge commit with two parents joins two lines.*

### Merge conflicts

Git can merge automatically as long as the two branches change different parts. If both change **the same line** in different ways, Git does not guess. It stops and asks you to decide. This situation is called a **merge conflict**.

Create a conflict on purpose. The owner has not decided on the new rent. On the branch `raise-rent`, the rent is changed to Rp850,000:

```console
$ git switch -c raise-rent
Switched to a new branch 'raise-rent'
```

```python
# bill.py: calculate the monthly boarding house bill
rent = 850000
electricity = 150000
water = 50000
days_late = 3
late_fee = days_late * 10000

total = rent + electricity + water + late_fee
print("=== Melati House Bill ===")
print(f"Late fee: Rp{late_fee}")
print(f"Total this month: Rp{total}")

```

```console
$ git add bill.py
$ git commit -m "Raise rent to 850 thousand"
[raise-rent cf2d38b] Raise rent to 850 thousand
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git switch main
Switched to branch 'main'
```

Meanwhile, on `main`, the same line is changed to `rent = 900000`:

```python
# bill.py: calculate the monthly boarding house bill
rent = 900000
electricity = 150000
water = 50000
days_late = 3
late_fee = days_late * 10000

total = rent + electricity + water + late_fee
print("=== Melati House Bill ===")
print(f"Late fee: Rp{late_fee}")
print(f"Total this month: Rp{total}")

```

```console
$ git add bill.py
$ git commit -m "Raise rent to 900 thousand"
[main e7f5601] Raise rent to 900 thousand
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git merge raise-rent
Auto-merging bill.py
CONFLICT (content): Merge conflict in bill.py
Automatic merge failed; fix conflicts and then commit the result.
$ git status
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
        both modified:   bill.py

no changes added to commit (use "git add" and/or "git commit -a")
```

`Auto-merging` means that Git tried to merge automatically. `CONFLICT (content)` means that there is a conflict in the contents of `bill.py`, and the last line tells you what to do: fix the conflicts, then commit.

`git status` lists the file as `both modified` (changed on both sides) and mentions `git merge --abort`, which cancels the merge.

Look at the contents of the file:

```console
$ cat bill.py
# bill.py: calculate the monthly boarding house bill
<<<<<<< HEAD
rent = 900000
=======
rent = 850000
>>>>>>> raise-rent
electricity = 150000
water = 50000
days_late = 3
late_fee = days_late * 10000

total = rent + electricity + water + late_fee
print("=== Melati House Bill ===")
print(f"Late fee: Rp{late_fee}")
print(f"Total this month: Rp{total}")
```

Git wrote both versions into the file, surrounded by **conflict markers**:

- Between `<<<<<<< HEAD` and `=======` is the version from the branch you are on (`main`).
- Between `=======` and `>>>>>>> raise-rent` is the version from the branch being merged.
- Lines outside the markers have no conflict and are already merged.

As long as the markers are there, the file is not a valid Python program (as usual, `...` marks output that has been cut):

```console
$ python3 bill.py
...
  File "...bill.py", line 2
    <<<<<<< HEAD
    ^^
SyntaxError: invalid syntax
```

Resolving a conflict means editing the file into the final version you want, then deleting the three marker lines. The owner finally chose Rp850,000, so delete the line `rent = 900000` and all the markers. The result:

```python
# bill.py: calculate the monthly boarding house bill
rent = 850000
electricity = 150000
water = 50000
days_late = 3
late_fee = days_late * 10000

total = rent + electricity + water + late_fee
print("=== Melati House Bill ===")
print(f"Late fee: Rp{late_fee}")
print(f"Total this month: Rp{total}")

```

Then tell Git that the conflict is resolved with `git add`, and finish the merge with a commit:

```console
$ python3 bill.py
=== Melati House Bill ===
Late fee: Rp30000
Total this month: Rp1080000
$ git add bill.py
$ git status
On branch main
All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
        modified:   bill.py

$ git commit -m "Merge raise-rent: rent is now 850 thousand"
[main f35b877] Merge raise-rent: rent is now 850 thousand
$ git branch -d raise-rent
Deleted branch raise-rent (was cf2d38b).
```

`All conflicts fixed but you are still merging` means that every conflict is taken care of, but the merge is not finished until you make a commit. In short, the steps for resolving a conflict are:

1. Run `git status` to see which files have conflicts.
2. Open the file, search for `<<<<<<<`, and decide on the final contents: the top version, the bottom version, a combination of both, or something new.
3. Delete all the marker lines, then run the program to make sure it still works.
4. Run `git add` on the file, then `git commit`.

A conflict is only a question from Git: "two sides changed this line; which one is right?" VS Code highlights it with colors and buttons to choose from, but the contents of the file are the same.

### Remotes: a repository somewhere else

So far the history exists in only one folder; if your laptop breaks, the history is lost with it. A **remote** is a copy of the repository stored somewhere else, usually on a server such as GitHub, and used for exchanging commits.

The three main commands:

- **`git push`**: sends commits from your local repository to the remote.
- **`git pull`**: fetches new commits from the remote and merges them into your branch.
- **`git clone`**: makes a complete copy of a remote, including its whole history, in a new folder.

A remote does not have to be on the internet; another folder on the same computer works too, so you can practice offline. Create a practice "server" with `git init --bare`.

A **bare** repository holds only what is normally inside `.git`, with no working folder, because its only job is to receive the commits people send.

```console
$ cd ~
$ git init --bare server/rent-bill.git
Initialized empty Git repository in /home/alex/server/rent-bill.git/
$ cd rent-bill
$ git remote add origin ~/server/rent-bill.git
$ git remote -v
origin  /home/alex/server/rent-bill.git (fetch)
origin  /home/alex/server/rent-bill.git (push)
```

`git remote add origin ...` registers a remote under the name **origin**, the usual name for the main remote, together with its address.

The `.git` ending on the folder name is only a convention for bare repositories. `git remote -v` lists the remotes: the same address is used both for getting commits (*fetch*) and for sending them (*push*).

Send the `main` branch to origin:

```console
$ git push -u origin main
To /home/alex/server/rent-bill.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

`* [new branch] main -> main` means that your local `main` was sent and became a new branch `main` on the remote.

The `-u` option (from *upstream*) connects your local `main` with `origin/main`, the copy of the remote's `main`, so that from now on `git push` or `git pull` is enough.

`git status` now compares with the remote: *up to date* means that nothing is behind. In your terminal, push may print extra progress lines such as `Enumerating objects`.

![Figure 16.2](images/ch16-remote.png)

*Figure 16.2. Two local copies exchange commits through one remote: push sends, pull fetches, clone makes a new copy.*

Now imagine that you have a second computer, for example one at work. There, get a copy of the project with `git clone`:

```console
$ cd ~
$ git clone server/rent-bill.git second-copy
Cloning into 'second-copy'...
done.
$ cd second-copy
$ ls
README.md  bill.py
$ git log --oneline
f35b877 (HEAD -> main, origin/main, origin/HEAD) Merge raise-rent: rent is now 850 thousand
e7f5601 Raise rent to 900 thousand
cf2d38b Raise rent to 850 thousand
79b967f Merge branch new-readme
3071dc4 Make the bill title clearer
bb540f3 Add README
85cfd82 Add late fee
2174f34 Add rent bill program
```

The whole history was copied too, and the connection to origin was set up automatically. Make a change in the second copy, then send it:

```console
$ echo "How to use: python3 bill.py" >> README.md
$ git add README.md
$ git commit -m "Add usage to README"
[main 936d36a] Add usage to README
 1 file changed, 1 insertion(+)
$ git push
To /home/alex/server/rent-bill.git
   f35b877..936d36a  main -> main
```

Go back to the first folder. The commit from the second copy is not here yet, so get it with `git pull`:

```console
$ cd ~/rent-bill
$ git pull
From /home/alex/server/rent-bill
   f35b877..936d36a  main       -> origin/main
Updating f35b877..936d36a
Fast-forward
 README.md | 1 +
 1 file changed, 1 insertion(+)
$ cat README.md
# Rent Bill
A small program that calculates the monthly boarding house bill.
How to use: python3 bill.py
```

`git pull` is really two steps: it fetches the new commits from origin, then merges them into `main`. Because `main` here has no new commits of its own, the result is a fast-forward.

### GitHub

**GitHub** is an internet service that stores Git repositories as remotes and adds features for working together. Git is the program; GitHub is one of the places to keep a remote.

The steps in this section need an internet connection and an account, and the look of the site may change a little over time.

**Creating an account and an empty repository.**

1. Sign up on the GitHub site with the same email as your `user.email`.
2. Once you are signed in, click the `+` sign at the top right, then choose **New repository**.
3. Fill in **Repository name**, for example `rent-bill`, then choose **Public** (everyone can see it) or **Private** (only you and the people you invite).
4. Do not check the option to add a README, because your local repository already has contents. Click **Create repository**.

**Connecting and sending.** GitHub then shows commands like these (`your-name` is your GitHub username):

```console
$ git remote add origin https://github.com/your-name/rent-bill.git
$ git branch -M main
$ git push -u origin main
```

`git branch -M main` makes sure that your branch is named `main`. For the practice repository, which already has an origin, change the address with `git remote set-url origin` followed by the GitHub address, then run `git push -u origin main`.

**Authentication.** When you push, GitHub needs to make sure that it is really you, but it does not accept your account password. There are two common ways:

- **Personal access token**: a long code that takes the place of your password. Create one on GitHub through your profile picture, **Settings**, **Developer settings**, **Personal access tokens**, **Fine-grained tokens**, **Generate new token**. Choose the repositories it may access, give the **Contents** permission **Read and write**, then copy the token (it is shown only once). When `git push` asks for `Username`, type your GitHub username; when it asks for `Password`, paste the token.
- **SSH key**: a pair of keys on your computer, so that you do not have to type a token.

On Windows, Git for Windows usually opens a browser window where you sign in to GitHub, so you do not need to paste a token. On macOS, the token is usually saved in Keychain after you use it once.

The steps for an SSH key, if you choose that way:

```console
$ ssh-keygen -t ed25519 -C "alex@example.com"
$ cat ~/.ssh/id_ed25519.pub
$ ssh -T git@github.com
```

`ssh-keygen` creates two files in `~/.ssh` (press Enter to accept the default location). `id_ed25519.pub` is the **public key**, which you may share: paste its contents into GitHub through **Settings**, **SSH and GPG keys**, **New SSH key**.

`id_ed25519` without `.pub` is the **private key**, which you must never share. `ssh -T git@github.com` tests the connection; on the first connection, answer `yes` when it asks whether you want to continue. An SSH remote address looks like `git@github.com:your-name/rent-bill.git`.

**Never upload secrets.** Passwords, tokens, and private keys must not go into a repository, especially a public one, because there are programs that constantly scan GitHub looking for them.

**Everyday workflow.**

1. `git pull` before you start working.
2. Change files, run them, then `git add` and `git commit`, as often as you need.
3. `git push` when you are done.

**Pull requests.** On a team, changes usually do not go straight into `main`. You push a feature branch to GitHub (Example 4), then open a **pull request** (PR): a request to merge that branch.

Your teammates read it and comment on it, then someone clicks the merge button on the site. After that, run `git switch main` and `git pull` on your computer.

A summary of the commands in this chapter:

| Command | What it does |
|---|---|
| `git branch` | list the branches |
| `git switch -c name` | create a new branch and switch to it |
| `git switch name` | switch to an existing branch |
| `git merge name` | merge the branch `name` into the current branch |
| `git branch -d name` | delete a branch that has been merged |
| `git log --oneline --graph --all` | show the graph of all branches |
| `git merge --abort` | cancel a merge that has conflicts |
| `git remote add origin address` | register a remote |
| `git push -u origin main` | first push, which also connects the branch |
| `git push` / `git pull` | send / fetch commits |
| `git clone address folder` | copy a remote into a new folder |

## Worked examples

### Example 1: Trying an idea, then throwing it away

**Problem.** You want to try a discount of Rp100,000 for long-term residents, but in the end the owner says no.

**Plan.** Work on the branch `try-discount`. If the idea is rejected, go back to `main` and delete the branch.

```console
$ git switch -c try-discount
Switched to a new branch 'try-discount'
```

```python
# bill.py: calculate the monthly boarding house bill
rent = 850000
electricity = 150000
water = 50000
days_late = 3
late_fee = days_late * 10000
discount = 100000

total = rent + electricity + water + late_fee - discount
print("=== Melati House Bill ===")
print(f"Late fee: Rp{late_fee}")
print(f"Long-term resident discount: Rp{discount}")
print(f"Total this month: Rp{total}")

```

```console
$ git add bill.py
$ git commit -m "Try long-term resident discount"
[try-discount 1b2239b] Try long-term resident discount
 1 file changed, 3 insertions(+), 1 deletion(-)
$ git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ git branch -d try-discount
error: the branch 'try-discount' is not fully merged.
If you are sure you want to delete it, run 'git branch -D try-discount'
$ git branch -D try-discount
Deleted branch try-discount (was 1b2239b).
$ git branch
* main
```

`git branch -d` refuses because `try-discount` contains a commit that has not been merged (*not fully merged*), so that you do not throw work away by accident. The capital `-D` forces the deletion; use it only when you are sure.

**Check.** `git branch` shows only `main`, and `bill.py` on `main` still has no discount.

### Example 2: Resolving a conflict by keeping both sides

**Problem.** On the branch `payment-rules` you added a payment deadline to the README, while on `main` you added a payment method in the same place. You need both.

**Plan.** Merge, then resolve the conflict by keeping both lines.

```console
$ git switch -c payment-rules
Switched to a new branch 'payment-rules'
$ echo "Payment is due by the 5th of the month." >> README.md
$ git add README.md
$ git commit -m "Add payment deadline"
[payment-rules 15ab1c9] Add payment deadline
 1 file changed, 1 insertion(+)
$ git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ echo "Pay by bank transfer." >> README.md
$ git add README.md
$ git commit -m "Add payment method"
[main 7374f59] Add payment method
 1 file changed, 1 insertion(+)
$ git merge payment-rules
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
$ cat README.md
# Rent Bill
A small program that calculates the monthly boarding house bill.
How to use: python3 bill.py
<<<<<<< HEAD
Pay by bank transfer.
=======
Payment is due by the 5th of the month.
>>>>>>> payment-rules
```

Both branches added a line at the same position, so Git does not know the order. In your editor, delete the three marker lines and keep both sentences. Here the file is rewritten with `echo` so that you can see the result:

```console
$ echo "# Rent Bill" > README.md
$ echo "A small program that calculates the monthly boarding house bill." >> README.md
$ echo "How to use: python3 bill.py" >> README.md
$ echo "Pay by bank transfer." >> README.md
$ echo "Payment is due by the 5th of the month." >> README.md
$ git add README.md
$ git commit -m "Merge payment-rules"
[main ba3b8dd] Merge payment-rules
$ git branch -d payment-rules
Deleted branch payment-rules (was 15ab1c9).
$ git log --oneline --graph -4
*   ba3b8dd (HEAD -> main) Merge payment-rules
|\
| * 15ab1c9 Add payment deadline
* | 7374f59 Add payment method
|/
* 936d36a (origin/main) Add usage to README
```

The `-4` option limits the graph to the last four commits.

**Check.** `cat README.md` no longer contains any conflict markers, and the graph shows a merge commit that joins the two lines.

### Example 3: Push rejected because the remote has moved ahead

**Problem.** In the second copy, you add a note and push. In the first folder, you change the README without pulling first, then push.

**Plan.** First send the result of Example 2, make a commit in both places, then see what happens and fix it.

```console
$ git push
To /home/alex/server/rent-bill.git
   936d36a..ba3b8dd  main -> main
$ cd ~/second-copy
$ git pull
From /home/alex/server/rent-bill
   936d36a..ba3b8dd  main       -> origin/main
Updating 936d36a..ba3b8dd
Fast-forward
 README.md | 2 ++
 1 file changed, 2 insertions(+)
$ echo "Electricity is prepaid and paid separately." > notes.txt
$ git add notes.txt
$ git commit -m "Add note about electricity"
[main d9d5224] Add note about electricity
 1 file changed, 1 insertion(+)
 create mode 100644 notes.txt
$ git push
To /home/alex/server/rent-bill.git
   ba3b8dd..d9d5224  main -> main
$ cd ~/rent-bill
$ echo "Water: Rp50,000 per month." >> README.md
$ git add README.md
$ git commit -m "Add water cost to README"
[main 8f8709e] Add water cost to README
 1 file changed, 1 insertion(+)
$ git push
To /home/alex/server/rent-bill.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to '/home/alex/server/rent-bill.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

The push was rejected because the remote has a commit that you do not have yet, and Git will not overwrite it. The hint tells you what to do: run `git pull` first.

```console
$ git pull
From /home/alex/server/rent-bill
   ba3b8dd..d9d5224  main       -> origin/main
hint: You have divergent branches and need to specify how to reconcile them.
hint: You can do so by running one of the following commands sometime before
hint: your next pull:
hint:
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
hint:
hint: You can replace "git config" with "git config --global" to set a default
hint: preference for all repositories. You can also pass --rebase, --no-rebase,
hint: or --ff-only on the command line to override the configured default per
hint: invocation.
fatal: Need to specify how to reconcile divergent branches.
```

The commit from the second copy has been fetched, but both sides have new commits, so the history has split (*divergent branches*).

Git asks you to choose how to bring them together, and the hint gives three choices. The simplest choice for beginners is a merge, which is `pull.rebase false`. Set it once, globally:

```console
$ git config --global pull.rebase false
$ git pull --no-edit
Merge made by the 'ort' strategy.
 notes.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 notes.txt
$ git log --oneline --graph -3
*   2eb58ad (HEAD -> main) Merge branch 'main' of /home/alex/server/rent-bill
|\
| * d9d5224 (origin/main) Add note about electricity
* | 8f8709e Add water cost to README
|/
$ git push
To /home/alex/server/rent-bill.git
   d9d5224..2eb58ad  main -> main
```

`git pull` made a merge commit with the default message `Merge branch 'main' of ...`. The `--no-edit` option uses that message without opening an editor; without the option, Git opens an editor, and you only need to save and close it.

**Check.** The push is now accepted. The lesson: make a habit of running `git pull` before you start working.

### Example 4: Sending a feature branch to the remote

**Problem.** A teammate needs to see the water jug price feature before it is merged.

**Plan.** Create a branch, commit, and push with `-u`; once it is approved, merge it into `main` and clean up.

```console
$ git switch -c feature-water-jug
Switched to a new branch 'feature-water-jug'
$ echo "Drinking water: Rp6,000 per jug." > water_jug.txt
$ git add water_jug.txt
$ git commit -m "Add water jug price"
[feature-water-jug ad76648] Add water jug price
 1 file changed, 1 insertion(+)
 create mode 100644 water_jug.txt
$ git push -u origin feature-water-jug
To /home/alex/server/rent-bill.git
 * [new branch]      feature-water-jug -> feature-water-jug
branch 'feature-water-jug' set up to track 'origin/feature-water-jug'.
$ git branch -a
* feature-water-jug
  main
  remotes/origin/feature-water-jug
  remotes/origin/main
```

`git branch -a` (from *all*) also shows the remote's branches (`remotes/origin/...`). On GitHub, this is the point where you open a pull request. Once it is approved:

```console
$ git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ git merge feature-water-jug
Updating 2eb58ad..ad76648
Fast-forward
 water_jug.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 water_jug.txt
$ git push
To /home/alex/server/rent-bill.git
   2eb58ad..ad76648  main -> main
$ git branch -d feature-water-jug
Deleted branch feature-water-jug (was ad76648).
$ git push origin --delete feature-water-jug
To /home/alex/server/rent-bill.git
 - [deleted]         feature-water-jug
```

`git push origin --delete feature-water-jug` deletes the branch on the remote.

**Check.** `git branch -a` now shows only `main` and `remotes/origin/main`.

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

The repository `shop` already has a file `menu.txt` committed on `main`. Add a new menu item on a separate branch, merge it into `main`, then delete the branch.

```console
$ git switch ___ feature-menu
$ echo "Iced orange juice: 5000" >> menu.txt
$ git add menu.txt
$ git commit -m "Add iced orange juice"
$ git switch ___
$ git ___ feature-menu
$ git branch ___ feature-menu
```

<details>
<summary>Answer: the blanks in Example A</summary>

In order: `-c`; `main`; `merge`; `-d`. The full session:

```console
$ git switch -c feature-menu
Switched to a new branch 'feature-menu'
$ echo "Iced orange juice: 5000" >> menu.txt
$ git add menu.txt
$ git commit -m "Add iced orange juice"
[feature-menu 95eaa47] Add iced orange juice
 1 file changed, 1 insertion(+)
$ git switch main
Switched to branch 'main'
$ git merge feature-menu
Updating 0e41309..95eaa47
Fast-forward
 menu.txt | 1 +
 1 file changed, 1 insertion(+)
$ git branch -d feature-menu
Deleted branch feature-menu (was 95eaa47).
```

</details>

### Example B

Merging the branch `swap-chores` into `main` gave a conflict. The contents of `schedule.txt` are now (the line numbers on the left are not part of the file):

```text
1  House chore schedule
2  <<<<<<< HEAD
3  Monday: Dika
4  =======
5  Monday: Rani
6  >>>>>>> swap-chores
7  Tuesday: Wulan
```

The residents agree that Monday is Rani's turn. Delete lines number \_\_\_, \_\_\_, \_\_\_, and \_\_\_, save, then run:

```console
$ git ___ schedule.txt
$ git ___ -m "Merge swap-chores"
```

<details>
<summary>Answer: the blanks in Example B</summary>

In order: 2; 3; 4; 6 (the marker `<<<<<<< HEAD`, the line `Monday: Dika`, the marker `=======`, and the marker `>>>>>>> swap-chores`); `add`; `commit`. The full session:

```console
$ cat schedule.txt
House chore schedule
<<<<<<< HEAD
Monday: Dika
=======
Monday: Rani
>>>>>>> swap-chores
Tuesday: Wulan
$ echo "House chore schedule" > schedule.txt
$ echo "Monday: Rani" >> schedule.txt
$ echo "Tuesday: Wulan" >> schedule.txt
$ git add schedule.txt
$ git commit -m "Merge swap-chores"
[main 75f0416] Merge swap-chores
$ cat schedule.txt
House chore schedule
Monday: Rani
Tuesday: Wulan
```

</details>

## Common mistakes

**Switching branches with uncommitted changes.** Suppose the branch `change-title` changes `README.md`, while you are editing `README.md` on `main`:

```console
$ echo "Temporary note" >> README.md
$ git switch change-title
error: Your local changes to the following files would be overwritten by checkout:
        README.md
Please commit your changes or stash them before you switch branches.
Aborting
```

In other words, switching would overwrite changes that you have not committed. Git refuses so that your work is not lost. The right way: commit the changes, or throw them away with `git restore README.md`, then switch. (*Stash* is not covered in this module.)

**Misspelling a branch name.** After throwing away that note with `git restore`, you want to switch branches but make a typo:

```console
$ git restore README.md
$ git switch change-titel
fatal: invalid reference: change-titel
```

*Invalid reference* means that there is no branch with that name. Check the spelling with `git branch`, or type part of the name and press Tab (Chapter 2).

**Leaving a conflict marker behind.** You forget to delete one `=======` line, then commit. A Python program fails right away with a `SyntaxError`, but a README gives no error at all.

Before `git add`, search for leftover markers with `grep` (Chapter 4), for example `grep -n "=======" README.md`; no output means that the file is clean.

**Pushing a new branch without `-u`.**

```console
$ git switch -c feature-wifi
Switched to a new branch 'feature-wifi'
$ git push
fatal: The current branch feature-wifi has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin feature-wifi

To have this happen automatically for branches without a tracking
upstream, see 'push.autoSetupRemote' in 'git help config'.

```

The branch `feature-wifi` has no matching branch (*upstream*) on the remote yet, so Git does not know where to send it. The fix is in the message: `git push --set-upstream origin feature-wifi`, which is the same as `git push -u origin feature-wifi`.

**Uploading secrets to GitHub.** You save a token in `notes.txt`, then push to a public repository. Deleting the file and pushing again is not enough, because the token is still in the history.

The right way: revoke the token immediately in your GitHub settings, create a new one, and from the start list secret files in `.gitignore` (Chapter 15).

## Recall check

Write your answers without looking, then check them against the sections above.

- What is a branch, and what does HEAD point to?
- What is the difference between `git switch -c name` and `git switch name`?
- When is a merge a fast-forward, and when does Git make a merge commit?
- What do the three conflict markers mean, and what are the four steps for resolving a conflict?
- What is the difference between `git push`, `git pull`, and `git clone`? What is `origin`?
- What do you use in place of your account password when you `git push` to GitHub over HTTPS?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** In a repository that has only the branch `main`, you run `git switch -c feature-a`, then `git switch -c feature-b`, then `git switch feature-a`. Predict the output of `git branch`.

<details>
<summary>Answer 1</summary>

The output:

```console
$ git switch -c feature-a
Switched to a new branch 'feature-a'
$ git switch -c feature-b
Switched to a new branch 'feature-b'
$ git switch feature-a
Switched to branch 'feature-a'
$ git branch
* feature-a
  feature-b
  main
```

Branches are listed in alphabetical order, and `*` marks the current branch.

</details>

**2.** Write the commands to create a branch `feature-wifi` and switch to it at the same time, then go back to `main`, then delete `feature-wifi`.

<details>
<summary>Answer 2</summary>

The commands:

```console
$ git switch -c feature-wifi
Switched to a new branch 'feature-wifi'
$ git switch main
Switched to branch 'main'
$ git branch -d feature-wifi
Deleted branch feature-wifi (was e01087b).
```

`-d` works because `feature-wifi` has no commits that are missing from `main`. You cannot delete the branch you are currently on, so switch to `main` first.

</details>

**3.** Explain in your own words the difference between a fast-forward merge and a merge commit. When does each one happen?

<details>
<summary>Answer 3</summary>

Sample answer: a fast-forward happens when the branch you merge into has had no new commits since the other branch was created; Git only moves the label forward, without a new commit.

A merge commit happens when both branches have new commits; Git makes a new commit with two parents that joins them.

</details>

**4.** Match each term with its meaning:

(a) remote,

(b) origin,

(c) push,

(d) pull,

(e) clone. Meanings: (1) sending commits to a remote; (2) the usual name for the main remote; (3) copying a whole remote repository into a new folder; (4) a copy of the repository somewhere else; (5) fetching commits from a remote and merging them.

<details>
<summary>Answer 4</summary>

(a) 4,  
(b) 2,  
(c) 1,  
(d) 5,  
(e) 3.

</details>

### Medium

**5.** In a repository with one commit on `main`, you run the following commands. Is the merge a fast-forward or a merge commit? How many commits appear in `git log --oneline`? Check with `git log --oneline --graph --all`.

```console
$ git switch -c add-coffee
$ echo "coffee" >> menu.txt
$ git add menu.txt
$ git commit -m "Add coffee"
$ git switch main
$ echo "Opens at 07:00" > hours.txt
$ git add hours.txt
$ git commit -m "Add opening hours"
$ git merge add-coffee -m "Merge add-coffee"
```

<details>
<summary>Answer 5</summary>

A merge commit, because `main` and `add-coffee` both have new commits. There are four commits: the first one, one on each of the two branches, and the merge commit.

```console
$ git merge add-coffee -m "Merge add-coffee"
Merge made by the 'ort' strategy.
 menu.txt | 1 +
 1 file changed, 1 insertion(+)
$ git log --oneline --graph --all
*   43fa640 (HEAD -> main) Merge add-coffee
|\
| * 36a716f (add-coffee) Add coffee
* | e8df65c Add opening hours
|/
* e01087b Add menu
```

</details>

**6.** A merge gives the following conflict in `prices.txt`. Both new prices are correct (tea and coffee). Write the final contents of the file, then the commands that finish the merge.

```text
Price list
<<<<<<< HEAD
Tea: 4000
=======
Coffee: 5000
>>>>>>> add-coffee
```

<details>
<summary>Answer 6</summary>

The final contents of `prices.txt`:

```text
Price list
Tea: 4000
Coffee: 5000
```

Then `git add prices.txt` and `git commit -m "Merge add-coffee"`. The full session, including how this conflict was created:

```console
$ git switch -c add-coffee
Switched to a new branch 'add-coffee'
$ echo "Coffee: 5000" >> prices.txt
$ git add prices.txt
$ git commit -m "Add coffee price"
[add-coffee d72f40e] Add coffee price
 1 file changed, 1 insertion(+)
$ git switch main
Switched to branch 'main'
$ echo "Tea: 4000" >> prices.txt
$ git add prices.txt
$ git commit -m "Add tea price"
[main cb28be9] Add tea price
 1 file changed, 1 insertion(+)
$ git merge add-coffee
Auto-merging prices.txt
CONFLICT (content): Merge conflict in prices.txt
Automatic merge failed; fix conflicts and then commit the result.
$ echo "Price list" > prices.txt
$ echo "Tea: 4000" >> prices.txt
$ echo "Coffee: 5000" >> prices.txt
$ git add prices.txt
$ git commit -m "Merge add-coffee"
[main c1ec299] Merge add-coffee
$ cat prices.txt
Price list
Tea: 4000
Coffee: 5000
```

</details>

**7.** Someone runs `git branch -d try-color` and gets the message `error: the branch 'try-color' is not fully merged.` What does it mean? Name two things they can do, depending on whether the work on that branch is still needed.

<details>
<summary>Answer 7</summary>

The branch `try-color` contains commits that have not been merged, so deleting it throws that work away. If the work is still needed, merge it first (`git switch main`, `git merge try-color`), then run `git branch -d try-color`. If not, force the deletion with `git branch -D try-color`.

</details>

**8.** Rina has a local repository `college-notes` (branch `main`, no remote yet) and has created an empty repository on GitHub with the address `https://github.com/rina-learns/college-notes.git`. Write the commands to connect and send it. What should Rina type when Git asks for `Password`?

<details>
<summary>Answer 8</summary>

The commands (run in the folder `college-notes`):

```console
$ git remote add origin https://github.com/rina-learns/college-notes.git
$ git push -u origin main
```

When asked for `Username`, type `rina-learns`. When asked for `Password`, paste a personal access token, not the GitHub account password. With SSH, the address is `git@github.com:rina-learns/college-notes.git` and Git does not ask for a password.

</details>

### Challenging

**9.** Simulate working from a laptop and an office computer without the internet.

Starting from your home folder: create a bare remote `server/recipe.git`, clone it as `laptop` and `office`, create `recipe.txt` and commit it in `laptop`, then push, then fetch it in `office` and show the contents of the file. Write all the commands.

<details>
<summary>Answer 9</summary>

One possible answer:

```console
$ git init --bare server/recipe.git
Initialized empty Git repository in /home/alex/server/recipe.git/
$ git clone server/recipe.git laptop
Cloning into 'laptop'...
warning: You appear to have cloned an empty repository.
done.
$ git clone server/recipe.git office
Cloning into 'office'...
warning: You appear to have cloned an empty repository.
done.
$ cd laptop
$ echo "Fried rice: rice, eggs, soy sauce" > recipe.txt
$ git add recipe.txt
$ git commit -m "Add fried rice recipe"
[main (root-commit) 44b5c02] Add fried rice recipe
 1 file changed, 1 insertion(+)
 create mode 100644 recipe.txt
$ git push
To /home/alex/server/recipe.git
 * [new branch]      main -> main
$ cd ~/office
$ git pull
From /home/alex/server/recipe
 * [new branch]      main       -> origin/main
$ cat recipe.txt
Fried rice: rice, eggs, soy sauce
```

The warning `You appear to have cloned an empty repository` means that the remote is still empty; that is normal. A clone is already connected to origin, so `git push` is enough.

</details>

**10.** After a conflict was resolved, the following program fails to run. Find the mistake, explain it using the error message, and write the correct version if the agreed rate is 2500.

```text
$ cat shipping.py
rate = 2500
=======
distance = 4
print(f"Shipping: Rp{rate * distance}")
$ python3 shipping.py
  File "/home/alex/shipping.py", line 2
    =======
    ^^
SyntaxError: invalid syntax
```

<details>
<summary>Answer 10</summary>

Line 2 contains a leftover `=======` marker, and the error message points to exactly that line (`line 2`). Most likely the `<<<<<<<` and `>>>>>>>` lines and the other version were deleted, but `=======` was forgotten. The correct version:

```python
rate = 2500
distance = 4
print(f"Shipping: Rp{rate * distance}")
```

The output:

```text
Shipping: Rp10000
```

</details>

**11.** Write a program `check_conflicts.py` that asks for a file name, then prints the number and contents of every line that starts with `<<<<<<<`, `=======`, or `>>>>>>>`.

If there are none, print `No conflict markers.` Example: for a `README.md` with the contents from Example 2 before the conflict was resolved, the output is:

```text
File name: README.md
Line 4: <<<<<<< HEAD
Line 6: =======
Line 8: >>>>>>> payment-rules
```

<details>
<summary>Answer 11</summary>

One possible answer:

```python
file_name = input("File name: ")
number = 0
found_marker = False
with open(file_name, encoding="utf-8") as file:
    for line in file:
        number += 1
        line = line.rstrip("\n")
        start = line[:7]
        if start in ["<<<<<<<", "=======", ">>>>>>>"]:
            print(f"Line {number}: {line}")
            found_marker = True
if not found_marker:
    print("No conflict markers.")
```

The output:

```text
File name: README.md
Line 4: <<<<<<< HEAD
Line 6: =======
Line 8: >>>>>>> payment-rules
```

Every marker is exactly 7 characters long, so it is enough to check the slice `line[:7]` (Chapter 7) with `in` (Chapter 11). `found_marker` is the flag pattern from Chapter 9. Also test it with a clean file, which should print `No conflict markers.` Another way, with `enumerate`, is also correct.

</details>

**12.** Andi (computer `a`) and Sari (computer `b`) use the same remote. Each of them makes a different commit. Andi pushes first.

When Sari runs `git pull`, the message `fatal: Need to specify how to reconcile divergent branches.` appears. Explain why, then write the commands Sari must run until the commit has been sent.

<details>
<summary>Answer 12</summary>

Sari's history and the remote's have split: each has a commit that the other does not have, so Git needs to know how to bring them together. Sari's commands:

```console
$ git config --global pull.rebase false
$ git pull --no-edit
From /home/alex/server
   3cbd857..2de26df  main       -> origin/main
Merge made by the 'ort' strategy.
 andi.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 andi.txt
$ git push
To /home/alex/server.git
   2de26df..92e4b12  main -> main
```

Once `pull.rebase false` is set, `git pull` joins the histories with a merge commit, and then the push is accepted. You need that setting only once per computer.

</details>

### Mixed review

**13.** (Chapter 15) You changed `menu.py` and `prices.py`, then ran `git add .`. It turns out that the change in `prices.py` is wrong and must be thrown away completely, while `menu.py` is ready to commit. Write the commands, including the commit of `menu.py`.

<details>
<summary>Answer 13</summary>

The commands:

```console
$ git restore --staged prices.py
$ git restore prices.py
$ git commit -m "Update menu"
[main b661cd8] Update menu
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git status
On branch main
nothing to commit, working tree clean
```

The order matters: `--staged` takes `prices.py` out of the staging area, then `git restore` throws the change away. Without the first step, `git restore prices.py` goes back to what is in the staging area, which is still wrong.

</details>

**14.** (Chapter 13) Write a function `average(scores)` that returns the average of a list of numbers and rejects an empty list with `raise ValueError("The score list is empty")`. Example: `average([80, 90, 70])` gives `80.0`.

<details>
<summary>Answer 14</summary>

The function:

```python
def average(scores):
    if len(scores) == 0:
        raise ValueError("The score list is empty")
    return sum(scores) / len(scores)


print(average([80, 90, 70]))
```

The output:

```text
80.0
```

Check for an empty list before dividing, because dividing by a `len` of zero causes a `ZeroDivisionError`. `if not scores:` is also correct.

</details>

## Further reading

These readings are free. Use them after you finish this chapter.

- [Pro Git, 3.2 Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)
- [Pro Git, 2.5 Working with Remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)
- [The Missing Semester 2026, Version Control and Git](https://missing.csail.mit.edu/2026/version-control/)

---

[← Chapter 15](15-git-basics-saving-the-history-of-your-work.md) · [All chapters](README.md) · [Chapter 17 →](17-final-projects-and-mixed-review.md)
