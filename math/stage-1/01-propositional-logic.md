# Chapter 1. Propositional logic

[All chapters](README.md) · [Chapter 2 →](02-quantifiers-and-predicate-logic.md)

> [!NOTE]
> After this chapter, you can recognize statements, combine them with five logical operators, and find their truth values with truth tables.
>
> You will also understand implications in depth, tell a converse from a contrapositive, use the laws of equivalence, and check whether an argument is valid. All of this is the grammar for the proofs in later chapters.
>
> **Prerequisites:** The Math Stage 0 module, especially integers, prime numbers, and inequalities. Some experience reading simple Python code helps, but it is not required.

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Statements](#statements)
  - [Negation, conjunction, and disjunction](#negation-conjunction-and-disjunction)
  - [Implication](#implication)
  - [Biconditional](#biconditional)
  - [Truth tables of compound statements](#truth-tables-of-compound-statements)
  - [Logical equivalence, tautologies, and contradictions](#logical-equivalence-tautologies-and-contradictions)
  - [Converse, inverse, and contrapositive](#converse-inverse-and-contrapositive)
  - [Laws of equivalence](#laws-of-equivalence)
  - [Valid arguments](#valid-arguments)
  - [Logic in Python](#logic-in-python)
- [Worked examples](#worked-examples)
  - [Example 1: Finding truth values](#example-1-finding-truth-values)
  - [Example 2: A truth table with three variables](#example-2-a-truth-table-with-three-variables)
  - [Example 3: Proving an equivalence with the laws](#example-3-proving-an-equivalence-with-the-laws)
  - [Example 4: Checking two arguments](#example-4-checking-two-arguments)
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

In Stage 0 you did a lot of calculating. In Stage 1 you start proving, which means convincing other people that a statement must be true.

Every proof is built from logical steps such as "if this is true, then that is true". If the logic is wrong, even a neat-looking proof falls apart.

The promotion "free shipping if you spend at least Rp100,000 or use a member card" is a logical statement (Rp is the Indonesian rupiah). So is every `if` condition in Python.

In machine learning (ML), you will filter data with conditions such as `(age >= 17) & (city == "Bandung")` and read theorems of the form "if ... then ...".

Propositional logic is not the core of most ML models, but it is the language for explaining and proving their properties.

## Core concepts

### Statements

Look at the following sentences.

- "7 is a prime number." True.
- "2 + 2 = 5." False.
- "Every even number greater than 2 is the sum of two prime numbers."
- "How old are you?"
- "Close the door!"
- "x > 3."

The third sentence is known as Goldbach's conjecture. At the time this module was written, nobody had managed to prove or disprove it, but the sentence is definitely either true or false. The fourth sentence (a question) and the fifth (a command) cannot be judged true or false.

The last sentence is called an **open sentence**: it is true for x = 5 and false for x = 1. Sentences like this are covered in Chapter 2.

> **Definition (statement).** A **statement** or **proposition** is a sentence that is either true or false, but not both.

The **truth value** of a statement is T (true) or F (false). For statements whose content is not specified, we use the letters P, Q, R, which are called **propositional variables**.

### Negation, conjunction, and disjunction

Suppose P is "it is raining today" and Q is "I am carrying an umbrella". The sentence "it is not raining today" is written ¬P.

The sentence "it is raining today and I am carrying an umbrella" is written P ∧ Q, while "it is raining today or I am carrying an umbrella" is written P ∨ Q.

The **negation** ¬P has the opposite value of P. The **conjunction** P ∧ Q is true only if P and Q are both true.

The **disjunction** P ∨ Q is true if at least one of P, Q is true. A statement built from other statements is called a **compound statement**.

The clearest way to define an operator is with a **truth table**. Each row holds one possible combination of values of P and Q.

| P | Q | ¬P | P ∧ Q | P ∨ Q |
|---|---|---|---|---|
| T | T | F | T | T |
| T | F | F | F | T |
| F | T | T | F | T |
| F | F | T | F | F |

Look at the first row: P ∨ Q is T when both are true. In mathematics, "or" is always **inclusive**: one of them is fine, and so are both.

This is different from a menu that says "the value meal comes with tea or coffee", which means only one of them. An "or" that does not allow both is called an **exclusive or** (XOR). In Python, XOR for `True` and `False` is written `^` (powers are written `**`).

### Implication

Your friend promises: "If it rains, I carry an umbrella." This promise is broken only when it rains and your friend does not carry an umbrella. If it does not rain, the promise is not broken, whether or not your friend carries an umbrella.

> **Definition (implication).** The **implication** P ⇒ Q is read "if P then Q". It is false only if P is true and Q is false; in all other cases, the implication is true.

P is called the **hypothesis** and Q is called the **conclusion**. Some books write the implication with → or ⟹.

| P | Q | P ⇒ Q |
|---|---|---|
| T | T | T |
| T | F | F |
| F | T | T |
| F | F | T |

![Figure 1.1](images/ch01-implication.png)

*Figure 1.1. The truth table of the implication, using the umbrella promise as an example: only the second row breaks the promise.*

When the hypothesis is false, the implication is T no matter what the conclusion is. Such an implication is called **vacuously true**.

For example, "If 2 + 2 = 5, then the moon is made of cheese" is T. An implication in mathematics also does not require any cause and effect between P and Q.

All of the following sentences mean P ⇒ Q.

- If P, then Q.
- Q if P.
- P only if Q.
- P is a sufficient condition for Q.
- Q is a necessary condition for P.

The "only if" form is the one most often misread. "You pass only if you take the final exam" means "if you pass, then you took the final exam". Taking the exam is necessary, but not sufficient, for passing.

### Biconditional

> **Definition (biconditional).** The **biconditional** P ⇔ Q is read "P if and only if Q". It is true if P and Q have the same value, and false if their values differ.

| P | Q | P ⇔ Q |
|---|---|---|
| T | T | T |
| T | F | F |
| F | T | F |
| F | F | T |

P ⇔ Q means P ⇒ Q and Q ⇒ P at the same time, or "P is a necessary and sufficient condition for Q". Many books shorten "if and only if" to *iff*.

For example, "An integer is divisible by 10 if and only if its last digit is 0" is T.

### Truth tables of compound statements

To find the value of (P ∨ Q) ∧ ¬(P ∧ Q), make a column for each part, from the inside out.

| P | Q | P ∨ Q | P ∧ Q | ¬(P ∧ Q) | (P ∨ Q) ∧ ¬(P ∧ Q) |
|---|---|---|---|---|---|
| T | T | T | T | F | F |
| T | F | T | F | T | T |
| F | T | T | F | T | T |
| F | F | F | F | T | F |

The last column is true exactly when one of P, Q is true but not both. So XOR can be built from ∧, ∨, and ¬.

With two variables there are 4 rows, with three variables there are 8 rows, and in general n variables need 2ⁿ rows. To make sure you miss nothing, fill the P column with the pattern TTTTFFFF, the Q column with TTFFTTFF, and the R column with TFTFTFTF.

**Order of operations.** Just as multiplication comes before addition, logical operators have an order: ¬ comes first, then ∧, ∨, ⇒, and finally ⇔. So ¬P ∨ Q ∧ R means (¬P) ∨ (Q ∧ R), and P ⇒ Q ∨ R means P ⇒ (Q ∨ R).

Not all books use the same order, so use parentheses whenever there is any doubt.

### Logical equivalence, tautologies, and contradictions

Compare some of the columns in the following table.

| P | Q | ¬P | ¬Q | P ⇒ Q | ¬P ∨ Q | ¬(P ⇒ Q) | P ∧ ¬Q |
|---|---|---|---|---|---|---|---|
| T | T | F | F | T | T | F | F |
| T | F | F | T | F | F | T | T |
| F | T | T | F | T | T | F | F |
| F | F | T | T | T | T | F | F |

The columns P ⇒ Q and ¬P ∨ Q are identical in every row. The columns ¬(P ⇒ Q) and P ∧ ¬Q are also the same.

> **Definition (logically equivalent).** Two compound statements are **logically equivalent** if their truth values are the same in every row of the truth table. We write P ⇒ Q ≡ ¬P ∨ Q.

The symbol ⇔ is an operator that forms a new statement. The symbol ≡ is a claim we make about two statements, namely that they always have the same value. The connection is this: X ≡ Y exactly when X ⇔ Y is T in every row.

> **Definition (tautology and contradiction).** A **tautology** is a compound statement that is T in every row, for example P ∨ ¬P. A **contradiction** is a compound statement that is F in every row, for example P ∧ ¬P.

### Converse, inverse, and contrapositive

The statement "If an integer is divisible by 4, then it is even" is true. From the form P ⇒ Q we can make three other statements.

- The **converse** Q ⇒ P: "If an integer is even, then it is divisible by 4." False, because 6 is even but not divisible by 4.
- The **inverse** ¬P ⇒ ¬Q: "If an integer is not divisible by 4, then it is not even." False, again because of 6.
- The **contrapositive** ¬Q ⇒ ¬P: "If an integer is not even, then it is not divisible by 4." True.

| P | Q | P ⇒ Q | Q ⇒ P | ¬P ⇒ ¬Q | ¬Q ⇒ ¬P |
|---|---|---|---|---|---|
| T | T | T | T | T | T |
| T | F | F | T | T | F |
| F | T | T | F | F | T |
| F | F | T | T | T | T |

The table shows that P ⇒ Q ≡ ¬Q ⇒ ¬P: an implication is always equivalent to its contrapositive. An implication is not equivalent to its converse, because their columns differ in the second and third rows.

The converse and the inverse are equivalent to each other, since the inverse is the contrapositive of the converse. This fact is the basis of proof by contrapositive in Chapter 5.

![Figure 1.2](images/ch01-four-forms.png)

*Figure 1.2. The four forms of an implication; pairs joined by a green line are logically equivalent.*

### Laws of equivalence

Each of the following equivalences can be checked with a truth table. Memorize their names, because you will keep using them.

| Name | Equivalence |
|---|---|
| Double negation | ¬¬P ≡ P |
| De Morgan | ¬(P ∧ Q) ≡ ¬P ∨ ¬Q and ¬(P ∨ Q) ≡ ¬P ∧ ¬Q |
| Commutative | P ∧ Q ≡ Q ∧ P and P ∨ Q ≡ Q ∨ P |
| Associative | (P ∧ Q) ∧ R ≡ P ∧ (Q ∧ R) and (P ∨ Q) ∨ R ≡ P ∨ (Q ∨ R) |
| Distributive | P ∧ (Q ∨ R) ≡ (P ∧ Q) ∨ (P ∧ R) and P ∨ (Q ∧ R) ≡ (P ∨ Q) ∧ (P ∨ R) |
| Implication | P ⇒ Q ≡ ¬P ∨ Q |
| Negated implication | ¬(P ⇒ Q) ≡ P ∧ ¬Q |
| Contrapositive | P ⇒ Q ≡ ¬Q ⇒ ¬P |
| Biconditional | P ⇔ Q ≡ (P ⇒ Q) ∧ (Q ⇒ P) |

Let t be a tautology and c a contradiction. The **identity laws** say that P ∧ t ≡ P and P ∨ c ≡ P. Their partners, P ∨ t ≡ t and P ∧ c ≡ c, are called the **domination laws**.

By the commutative law, the order may be reversed, for example t ∧ P ≡ P.

De Morgan's laws feel natural: "it is not true that I am hungry and thirsty" means the same as "I am not hungry or I am not thirsty".

By the law of negated implication, the opposite of the promise "if it rains, I carry an umbrella" is "it rains and I do not carry an umbrella".

Two rules make these laws useful. First, each letter may be replaced by any statement, as long as you replace it the same way everywhere. Second, a part of a statement may be replaced by an equivalent part without changing the value of the whole.

**Template for an equivalence proof.** "We start from the left side. By the ... law, the left side is equivalent to .... By the ... law, this is equivalent to .... (Repeat until you reach the right side.) Because each step is equivalent to the step before it, the left side is equivalent to the right side."

### Valid arguments

An **argument** consists of some **premises** and one conclusion. An argument is called **valid** if, in every row of the truth table that makes all the premises true, the conclusion is also true.

- **Modus ponens**: from P ⇒ Q and P, conclude Q. Valid.
- **Modus tollens**: from P ⇒ Q and ¬Q, conclude ¬P. Valid.
- **Affirming the consequent** (that is, affirming the conclusion): from P ⇒ Q and Q, conclude P. Not valid.
- **Denying the antecedent** (that is, denying the hypothesis): from P ⇒ Q and ¬P, conclude ¬Q. Not valid.

An argument with premises X₁, X₂ and conclusion Y is valid exactly when (X₁ ∧ X₂) ⇒ Y is a tautology. The following table checks modus ponens and affirming the consequent.

| P | Q | P ⇒ Q | ((P ⇒ Q) ∧ P) ⇒ Q | ((P ⇒ Q) ∧ Q) ⇒ P |
|---|---|---|---|---|
| T | T | T | T | T |
| T | F | F | T | T |
| F | T | T | T | F |
| F | F | T | T | T |

The modus ponens column is always T. The column for affirming the consequent is F in the third row, because its premises are true but P is false. Remember, a valid argument only guarantees a true conclusion if all its premises are true.

### Logic in Python

Python uses `not`, `and`, and `or` for ¬, ∧, and ∨. Python has no implication operator, but P ⇒ Q can be written `(not p) or q` thanks to the implication law. The following program prints the truth table of the implication.

```python
from itertools import product

def implies(p, q):
    return (not p) or q

for p, q in product([True, False], repeat=2):
    letters = ["T" if v else "F" for v in (p, q, implies(p, q))]
    print(" ".join(letters))
```

The output has four lines, `T T T`, `T F F`, `F T T`, and `F F T`, the same as the implication table.

Python evaluates `and` and `or` with **short-circuit** evaluation. In `a and b`, if `a` is `False`, the result is `False` right away, without computing `b`. In `a or b`, if `a` is `True`, `b` is not computed.

```python
x = 0
print(x != 0 and 10 / x > 2)       # False, the division is not run
print(True ^ True, True ^ False)   # False True
```

The first `print` does not cause a division by zero error, because `x != 0` is already `False`. The laws of logic also simplify conditions. By De Morgan, `if not (age >= 17 and has_id_card):` is the same as `if age < 17 or not has_id_card:`.

## Worked examples

### Example 1: Finding truth values

Let P be "7 is a prime number", Q be "10 is divisible by 4", and R be "2³ = 8". Find the value of (a) P ∧ ¬Q, (b) Q ⇒ ¬R, (c) (P ∨ Q) ⇒ (Q ⇔ R), and (d) ¬(P ∧ R) ∨ Q.

First, find the value of each letter. P is T, Q is F (10 divided by 4 leaves a remainder of 2), and R is T.

(a) ¬Q is T, so P ∧ ¬Q is T ∧ T, which is T.

(b) ¬R is F, so Q ⇒ ¬R is F ⇒ F, which is T. The hypothesis is false, so this implication is vacuously true.

(c) P ∨ Q is T ∨ F, which is T. Q ⇔ R is F ⇔ T, which is F. So the whole statement is T ⇒ F, which is F.

(d) P ∧ R is T, so ¬(P ∧ R) is F. Then F ∨ Q is F ∨ F, which is F.

### Example 2: A truth table with three variables

Show that (P ∨ Q) ⇒ R ≡ (P ⇒ R) ∧ (Q ⇒ R).

There are three variables, so we need 8 rows. Make a column for each part, then compare the columns of the two sides.

| P | Q | R | P ∨ Q | (P ∨ Q) ⇒ R | P ⇒ R | Q ⇒ R | (P ⇒ R) ∧ (Q ⇒ R) |
|---|---|---|---|---|---|---|---|
| T | T | T | T | T | T | T | T |
| T | T | F | T | F | F | F | F |
| T | F | T | T | T | T | T | T |
| T | F | F | T | F | F | T | F |
| F | T | T | T | T | T | T | T |
| F | T | F | T | F | T | F | F |
| F | F | T | F | T | T | T | T |
| F | F | F | F | T | T | T | T |

The columns of the two sides agree in all eight rows, namely T, F, T, F, T, F, T, T, so the two statements are logically equivalent.

In everyday language, "if I am hungry or thirsty, I go to the cafeteria" means the same as "if I am hungry I go to the cafeteria, and if I am thirsty I go to the cafeteria". This equivalence is the logical basis of proof by cases in Chapter 5.

**Self-explanation.**

(1) Why does this table need exactly 8 rows?  
(2) Why is having equal columns in every row enough to conclude equivalence, without thinking about what P, Q, and R mean?

<details>
<summary>Answer: the self-explanation question</summary>

(1) Each variable has 2 possible values, so three variables give 2 × 2 × 2 = 8 combinations. The two sides could differ in exactly the row you missed.

(2) The value of a compound statement depends only on the T or F values of its letters, not on their meaning, and the table already contains every possible combination of those values.

</details>

### Example 3: Proving an equivalence with the laws

Prove without a truth table that ¬(P ∨ ¬Q) ∨ (¬P ∧ ¬Q) ≡ ¬P.

The plan: remove the negation in front of the parentheses with De Morgan, then factor out the common part with the distributive law.

**Proof.** We start from the left side and change it step by step.

```math
\begin{aligned}
\neg(P \lor \neg Q) \lor (\neg P \land \neg Q) &\equiv (\neg P \land \neg\neg Q) \lor (\neg P \land \neg Q) \\
&\equiv (\neg P \land Q) \lor (\neg P \land \neg Q) \\
&\equiv \neg P \land (Q \lor \neg Q) \\
&\equiv \neg P
\end{aligned}
```

The first line uses De Morgan's law on ¬(P ∨ ¬Q), and the second line uses double negation, ¬¬Q ≡ Q. The third line uses the distributive law P ∧ (Q ∨ R) ≡ (P ∧ Q) ∨ (P ∧ R) from right to left.

Here P is replaced by ¬P and R is replaced by ¬Q. In the last line, Q ∨ ¬Q is a tautology, so the identity law gives ¬P.

Because each step is equivalent to the step before it, the left side is equivalent to ¬P. ■

**Self-explanation.**

(1) Why may we use the distributive law with P replaced by ¬P?

(2) In the second line, only the small part ¬¬Q is replaced by Q. Why does the value of the whole statement not change?

(3) Why can Q disappear completely from the final result?

<details>
<summary>Answer: the self-explanation question</summary>

(1) The distributive law holds for every combination of T and F values, and ¬P is also only ever T or F.  
(2) In every row, ¬¬Q and Q have the same value, and the operators only look at the values of their parts.  
(3) Q ∨ ¬Q is T in every row, so ¬P ∧ (Q ∨ ¬Q) always has the same value as ¬P.

</details>

### Example 4: Checking two arguments

Two admins both start from the premise "If the server is down, then the site is not accessible". The first admin adds: "The site is accessible. So the server is not down." The second admin adds: "The site is not accessible. So the server is down." Which argument is valid?

Let D be "the server is down" and A be "the site is accessible". Both arguments have the premise D ⇒ ¬A. The first argument adds the premise A and concludes ¬D. The second argument adds the premise ¬A and concludes D.

| D | A | ¬A | D ⇒ ¬A | ¬D |
|---|---|---|---|---|
| T | T | F | F | F |
| T | F | T | T | F |
| F | T | F | T | T |
| F | F | T | T | T |

**Proof.** For the first argument, we look for rows that make D ⇒ ¬A and A both true.

The first row is out because D ⇒ ¬A is F, while the second and fourth rows are out because A is F. In the only remaining row, the third row, the conclusion ¬D is T. So the first argument is valid; its form is modus tollens, because A ≡ ¬¬A.

For the second argument, the fourth row makes D ⇒ ¬A and ¬A both true, but the conclusion D is F. One row like this is enough to show that the second argument is not valid; its form is affirming the consequent. ■

In real life, the site may fail to open because your network is disconnected, even though the server is up. That is the fourth row.

**Self-explanation.**

(1) Why may we ignore rows that make one of the premises F?

(2) Why is one row enough to declare the second argument not valid, while for the first argument all rows must be checked?

(3) Since the first argument is valid, is it certain that the server is not down in reality?

<details>
<summary>Answer: the self-explanation question</summary>

(1) A valid argument only promises something when all the premises are true.

(2) Valid means the conclusion is true in every row where the premises are true, so all of those rows must be checked. To show that an argument is not valid, one row with true premises and a false conclusion is enough.

(3) Not necessarily. If the first premise is false in reality, for example because the site stays up on a backup server while the main server is down, the conclusion can be false.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

Show in two ways that ¬P ∨ (P ∧ Q) ≡ P ⇒ Q.

The first way, with a truth table:

| P | Q | ¬P | P ∧ Q | ¬P ∨ (P ∧ Q) |
|---|---|---|---|---|
| T | T | F | T | T |
| T | F | F | F | \_\_\_ |
| F | T | T | \_\_\_ | T |
| F | F | T | F | \_\_\_ |

The last column is the same as the P ⇒ Q column in the implication table.

The second way, with the laws: ¬P ∨ (P ∧ Q) ≡ (¬P ∨ P) ∧ (¬P ∨ Q) by the \_\_\_ law. Because ¬P ∨ P is a \_\_\_, the identity law gives ¬P ∨ Q, and by the implication law this is equivalent to P ⇒ Q.

<details>
<summary>Answer: the blanks in Example A</summary>

In order: F; F; T; distributive; tautology. In the second row F ∨ F = F, in the third row F ∧ T = F, and in the fourth row T ∨ F = T.

</details>

### Example B

Prove that ¬(P ⇒ Q) ∨ Q ≡ P ∨ Q.

**Proof.** By the law of negated implication, ¬(P ⇒ Q) ∨ Q ≡ (\_\_\_) ∨ Q. By the commutative law, this is equivalent to Q ∨ (P ∧ ¬Q).

By the distributive law, Q ∨ (P ∧ ¬Q) ≡ (Q ∨ P) ∧ (Q ∨ \_\_\_). Because Q ∨ ¬Q is a \_\_\_, the identity law gives Q ∨ P, which by the commutative law is the same as \_\_\_. ■

<details>
<summary>Answer: the blanks in Example B</summary>

In order: P ∧ ¬Q; ¬Q; tautology; P ∨ Q.

</details>

## Common mistakes

**Reading "or" as exclusive.**

❌ **Wrong:** "P ∨ Q is false because P and Q are both true." In mathematics, ∨ is inclusive.

✅ **Right:** if P and Q are both T, then P ∨ Q is T.

**Thinking that an implication with a false hypothesis is F.**

❌ **Wrong:** "If 3 > 5, then 2 + 2 = 4" is F because 3 > 5 is false. An implication is false only when the hypothesis is T and the conclusion is F.

✅ **Right:** that implication is T, vacuously true.

**Treating an implication as the same as its converse.**

❌ **Wrong:** "If it is divisible by 4 then it is even, so if it is even then it is divisible by 4." The number 6 refutes that converse.

✅ **Right:** what is equivalent is the contrapositive, "if it is not even then it is not divisible by 4".

**Misusing De Morgan.**

❌ **Wrong:** ¬(P ∧ Q) ≡ ¬P ∧ ¬Q, or in Python, `not (a and b)` replaced by `not a and not b`. In the row P = T, Q = F, the left side is T but the right side is F.

✅ **Right:** ¬(P ∧ Q) ≡ ¬P ∨ ¬Q, so `not a or not b`.

**Negating an implication incorrectly.**

❌ **Wrong:** the negation of "if it rains, I carry an umbrella" is "if it rains, I do not carry an umbrella". The negation of an implication is no longer an implication.

✅ **Right:** ¬(P ⇒ Q) ≡ P ∧ ¬Q, that is, "it rains and I do not carry an umbrella".

**A "proof" by affirming the consequent.**

❌ **Wrong:** "If n is divisible by 6, then n is even. The number 14 is even. So 14 is divisible by 6." The error is in the last step: from P ⇒ Q and Q you may not conclude P.

✅ **Right:** the premises say nothing about whether 14 is divisible by 6, and in fact 14 is not divisible by 6.

## Recall check

Answer without looking, then check against the earlier parts of this chapter.

- What must be true of a sentence for it to be called a statement? Name three kinds of sentences that are not statements.
- In which row does P ⇒ Q have the value F? What does "vacuously true" mean?
- Write the converse, inverse, and contrapositive of P ⇒ Q. Which one is equivalent to P ⇒ Q?
- Write both of De Morgan's laws and the law of negated implication.
- What is the order of operations for ¬, ∧, ∨, ⇒, ⇔?
- What is the difference between modus ponens, modus tollens, and affirming the consequent?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** Which of these are statements? For each one that is a statement, find its truth value.

(a) "13 is a prime number."  
(b) "Do this problem!"  
(c) "x + 1 = 5."  
(d) "3 > 7."

<details>
<summary>Answer 1</summary>

(a) A statement, with value T.  
(b) Not a statement (a command).  
(c) Not a statement (an open sentence; true only for x = 4).  
(d) A statement, with value F.

</details>

**2.** Suppose P is T, Q is F, and R is T. Find the value of (a) P ∧ ¬Q, (b) ¬P ∨ R, (c) (P ∨ Q) ⇒ ¬R, (d) Q ⇔ ¬R.

<details>
<summary>Answer 2</summary>

(a) T,

(b) T,

(c) F,

(d) T. (a) T ∧ T = T. (b) ¬P = F, so F ∨ T = T. (c) P ∨ Q = T and ¬R = F, so T ⇒ F = F. (d) ¬R = F, so F ⇔ F = T.

</details>

**3.** Make a truth table for ¬(P ∧ ¬Q). Which operator has the same column as the last column?

<details>
<summary>Answer 3</summary>

The last column is T, F, T, T, the same as P ⇒ Q.

| P | Q | ¬Q | P ∧ ¬Q | ¬(P ∧ ¬Q) |
|---|---|---|---|---|
| T | T | F | F | T |
| T | F | T | T | F |
| F | T | F | F | T |
| F | F | T | F | T |

</details>

**4.** Write the converse, inverse, and contrapositive of "If I pass the exam, then I treat my friends." Which one is equivalent to the original statement?

<details>
<summary>Answer 4</summary>

The contrapositive is the equivalent one.

Converse: "If I treat my friends, then I pass the exam." Inverse: "If I do not pass the exam, then I do not treat my friends." Contrapositive: "If I do not treat my friends, then I do not pass the exam."

</details>

### Medium

**5.** Prove the distributive law P ∧ (Q ∨ R) ≡ (P ∧ Q) ∨ (P ∧ R) with a truth table.

<details>
<summary>Answer 5</summary>

Both sides have the values T, T, T, F, F, F, F, F.

**Proof.** We build a truth table with 8 rows for all possible values of P, Q, and R.

| P | Q | R | Q ∨ R | P ∧ (Q ∨ R) | P ∧ Q | P ∧ R | (P ∧ Q) ∨ (P ∧ R) |
|---|---|---|---|---|---|---|---|
| T | T | T | T | T | T | T | T |
| T | T | F | T | T | T | F | T |
| T | F | T | T | T | F | T | T |
| T | F | F | F | F | F | F | F |
| F | T | T | T | F | F | F | F |
| F | T | F | T | F | F | F | F |
| F | F | T | T | F | F | F | F |
| F | F | F | F | F | F | F | F |

The column P ∧ (Q ∨ R) and the column (P ∧ Q) ∨ (P ∧ R) are the same in every row, so the two statements are logically equivalent. ■

</details>

**6.** Prove with the laws, without a table, that ¬(P ∨ (¬P ∧ Q)) ≡ ¬P ∧ ¬Q.

<details>
<summary>Answer 6</summary>

The left side is equivalent to ¬P ∧ ¬Q.

**Proof.** By De Morgan's law, ¬(P ∨ (¬P ∧ Q)) ≡ ¬P ∧ ¬(¬P ∧ Q). By De Morgan once more and double negation, ¬(¬P ∧ Q) ≡ ¬¬P ∨ ¬Q ≡ P ∨ ¬Q. So our statement is equivalent to ¬P ∧ (P ∨ ¬Q).

By the distributive law, this is equivalent to (¬P ∧ P) ∨ (¬P ∧ ¬Q). Because ¬P ∧ P is a contradiction, the identity law (with the order reversed) gives ¬P ∧ ¬Q. ■

</details>

**7.** Decide whether each of the following statements is a tautology, a contradiction, or neither.

(a) (P ∧ (P ⇒ Q)) ⇒ Q.  
(b) (P ⇒ Q) ∧ (P ∧ ¬Q).  
(c) (P ⇒ Q) ⇒ (Q ⇒ P).

<details>
<summary>Answer 7</summary>

(a) A tautology.  
(b) A contradiction.  
(c) Neither.

In (a), the implication can be F only if Q = F and P ∧ (P ⇒ Q) = T. But if P = T and Q = F, then P ⇒ Q has the value F, so this is impossible (this is modus ponens).

In (b), P ∧ ¬Q ≡ ¬(P ⇒ Q), so the statement has the form X ∧ ¬X. In (c), the row P = F, Q = T gives T ⇒ F = F, and the row P = T, Q = T gives T.

</details>

**8.** Write the negation of each of the following so that the word "not" is attached only to the simplest statements.

(a) "I study and I do not play games."  
(b) "If it rains, then the match is postponed."  
(c) The Python condition `x > 0 or y == 3`.

<details>
<summary>Answer 8</summary>

(a) "I do not study or I play games" (De Morgan and double negation).  
(b) "It rains and the match is not postponed" (negated implication).  
(c) `x <= 0 and y != 3` (De Morgan, and the negation of x > 0 is x ≤ 0).

</details>

### Challenging

**9.** Prove that P ⇔ Q ≡ (P ∧ Q) ∨ (¬P ∧ ¬Q).

<details>
<summary>Answer 9</summary>

Both sides are T exactly when P and Q have the same value.

**Proof.** We check all four rows. In the row P = T, Q = T, the part P ∧ Q is T, so the right side is T, the same as the left side.

In the row P = F, Q = F, the part ¬P ∧ ¬Q is T, so the right side is T, the same as the left side.

In the other two rows, P and Q have different values, so P ∧ Q and ¬P ∧ ¬Q are both F. As a result the right side is F, the same as the left side, so the two sides are logically equivalent. ■

Another correct proof: a complete truth table with columns for P ∧ Q, ¬P ∧ ¬Q, the right side, and P ⇔ Q.

</details>

**10.** Find the mistake in the following "proof" that every implication is equivalent to its converse.

"By the implication law, P ⇒ Q ≡ ¬P ∨ Q. By the commutative law, ¬P ∨ Q ≡ Q ∨ ¬P. By the implication law, Q ∨ ¬P ≡ Q ⇒ P. So P ⇒ Q ≡ Q ⇒ P. ■"

<details>
<summary>Answer 10</summary>

The mistake is in the third step. The implication law says X ⇒ Y ≡ ¬X ∨ Y. For Q ∨ ¬P to have the form ¬X ∨ Y, we need X = ¬Q and Y = ¬P. So Q ∨ ¬P ≡ ¬Q ⇒ ¬P, which is the contrapositive.

The converse Q ⇒ P is instead equivalent to ¬Q ∨ P. The row P = F, Q = T shows that P ⇒ Q (with value T) and Q ⇒ P (with value F) are indeed not equivalent.

</details>

**11.** A program contains the condition `if (not hungry or has_money) and (not hungry or not has_money):`. Simplify this condition with the laws of logic, then write a short program that checks your result for all four combinations of values of `hungry` and `has_money`.

<details>
<summary>Answer 11</summary>

The condition is the same as `if not hungry:`. Let H be "hungry" and M be "has money".

By the distributive law, (¬H ∨ M) ∧ (¬H ∨ ¬M) ≡ ¬H ∨ (M ∧ ¬M). Because M ∧ ¬M is a contradiction, the identity law gives ¬H. The program that checks this:

```python
for hungry in [True, False]:
    for has_money in [True, False]:
        old = (not hungry or has_money) and (not hungry or not has_money)
        new = not hungry
        print(hungry, has_money, old == new)
```

All four lines of the output end in `True`, so the two conditions always have the same value.

</details>

**12.** On a certain island, every inhabitant is either a knight, who always tells the truth, or a liar, who always says something false. Ani says: "Both of us, Budi and I, are liars." Prove that Ani is a liar and Budi is a knight.

<details>
<summary>Answer 12</summary>

Ani is a liar and Budi is a knight.

**Proof.** Let P be "Ani is a knight" and Q be "Budi is a knight", so that what Ani says is ¬P ∧ ¬Q. We check two cases.

If Ani is a knight, then what Ani says is true, so ¬P is true and Ani is a liar; this is contradictory, so this case is impossible. So Ani is a liar, and what Ani says is false, that is, ¬P ∧ ¬Q is F.

Because ¬P is T, that conjunction can be false only if ¬Q is F, which means Budi is a knight. This situation does fit: the claim "both of us are liars" is false, which agrees with Ani always lying. ■

Another correct proof: the condition of the puzzle is P ⇔ (¬P ∧ ¬Q). Its truth table is T only in the row P = F, Q = T.

</details>

### Mixed review

**13.** (Stage 0) Solve the inequality -2x + 3 ≤ 11.

<details>
<summary>Answer 13</summary>

x ≥ -4. Subtract 3 from both sides: -2x ≤ 8. Divide by -2 and reverse the inequality sign: x ≥ -4.

</details>

**14.** (Stage 0) Find the sum of the series 3 + 7 + 11 + ... + 39.

<details>
<summary>Answer 14</summary>

210\. This is an arithmetic series with first term 3 and common difference 4. The number of terms is (39 - 3)/4 + 1 = 10, so the sum is 10 × (3 + 39)/2 = 210.

</details>

## Further reading

- [Book of Proof, 3rd edition, Hammack](https://www.people.vcu.edu/~rhammack/BookOfProof/indexRED.html): Chapter 2 (Logic), the sections on statements, operators, truth tables, and logical equivalence.
- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Sections 3.1 to 3.4 (Logical Formulas).
- [MIT 6.1200J, readings for each lecture](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/): lecture 1.
- Extra practice: do the exercises of the matching chapter in Book of Proof. Answers to some of them are at the back of the book.

---

[All chapters](README.md) · [Chapter 2 →](02-quantifiers-and-predicate-logic.md)
