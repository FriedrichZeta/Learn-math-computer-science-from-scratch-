# Chapter 13. State machines and invariants

[← Chapter 12](12-graphs.md) · [All chapters](README.md) · [Chapter 14 →](14-mixed-review-chapters-1-to-13.md)

> [!NOTE]
> After this chapter, you will be able to model a process as a state machine and work out which states can be reached.
>
> You will use the invariant principle to prove that a state is impossible to reach, and to prove that an algorithm gives the right answer and is sure to stop. Finally, you will meet deterministic finite automata, state machines that read input.
>
> **Prerequisites:** Chapter 2 (predicates), Chapter 7 (induction, the well-ordering principle), Chapter 8 (gcd, the Euclidean algorithm), Chapter 9 (congruence), Chapter 10 (relations), Chapter 11 (functions), Chapter 12 (directed graphs, BFS).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [State machines](#state-machines)
  - [Executions and reachable states](#executions-and-reachable-states)
  - [The invariant principle](#the-invariant-principle)
  - [Partial correctness and termination](#partial-correctness-and-termination)
  - [Deterministic finite automata](#deterministic-finite-automata)
  - [Summary of the rules](#summary-of-the-rules)
- [Worked examples](#worked-examples)
  - [Example 1: A 3-liter and a 5-liter bucket](#example-1-a-3-liter-and-a-5-liter-bucket)
  - [Example 2: A 3-liter and a 6-liter bucket never hold 4 liters](#example-2-a-3-liter-and-a-6-liter-bucket-never-hold-4-liters)
  - [Example 3: The Euclidean algorithm is totally correct](#example-3-the-euclidean-algorithm-is-totally-correct)
  - [Example 4: The "even number of 1s" DFA is correct](#example-4-the-even-number-of-1s-dfa-is-correct)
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

Many things around us move from one condition to another according to fixed rules: traffic lights, drink machines, elevator buttons. Computer programs do too.

The values of all the variables at one moment are the "condition" of the program, and every line that runs moves it to a new condition. The question "can this program ever reach a broken state?" is a question about state machines.

The main tool of this chapter is the invariant, a property that never changes while a process runs. Programmers use loop invariants to hunt for bugs, and designers of network protocols use them to check that a protocol never enters a forbidden state.

In reinforcement learning, the environment is often modeled as a **Markov decision process**: there are states, actions, and transitions.

The difference is that there the transitions are random and each step is given a *reward*, and probability has not been covered in this module; this chapter only gives you the basic framework.

## Core concepts

### State machines

A traffic light is always in one of three conditions: red, green, or yellow. After a few seconds, the light changes from red to green, from green to yellow, then from yellow back to red. We call such a condition a state, and we call the change a transition.

![Figure 13.1](images/ch13-traffic-light.png)

*Figure 13.1. The state machine of a traffic light; the short arrow that comes from nowhere points to the start state.*

> **Definition (state machine).** A **state machine** consists of three parts. There is a set Q of **states**, one **start state** q₀ ∈ Q, and a relation on Q called the **transition** relation.
>
> If the pair (q, r) belongs to the transition relation, we write q → r and say that there is a transition from q to r.

Recall from Chapter 10 that a relation on Q is a subset of Q × Q. So a state machine can be drawn as a directed graph (Chapter 12): states become vertices, transitions become directed edges.

Here the arrow q → r means a transition, not a function. In Figure 13.1, Q = {red, green, yellow}, q₀ = red, and the transitions are red → green, green → yellow, yellow → red.

A second example is a bounded counter. Let Q = {0, 1, 2, ..., 99, overflow} and q₀ = 0.

The transitions are n → n + 1 for 0 ≤ n ≤ 98, then 99 → overflow and overflow → overflow. The state "overflow" records that the count has gone past the limit.

A machine is called **deterministic** if every state has at most one outgoing transition, that is, out-degree at most 1. A state with no outgoing transition is called a **final state**.

A `while` loop is a deterministic machine that is run over and over: its state is the values of all the variables, and one pass through the loop is one transition.

### Executions and reachable states

A robot stands at the point (0, 0) on the integer grid. At each step, the robot moves diagonally: one unit right or left, and at the same time one unit up or down. Can the robot get to (1, 0)?

As a state machine, Q = ℤ × ℤ, q₀ = (0, 0), and (x, y) → (x + s, y + t) for every s, t ∈ {1, -1}. Every state has four outgoing transitions, so this machine is not deterministic. Its set of states is also infinite.

> **Definition (execution, reachable).** An **execution** is a sequence of states q₀, q₁, q₂, ... that begins at the start state and satisfies qᵢ → qᵢ₊₁ for every i. The sequence may be finite or infinite. A state q is **reachable** if q appears in some execution.

The sequence (0, 0), (1, 1), (2, 0), (3, 1) is an execution of the robot, so (3, 1) is reachable. In the language of graphs, q is reachable if and only if there is a walk from q₀ to q.

If Q is finite, BFS from Chapter 12 can list all the reachable states. For the robot, BFS never finishes, and trying things out never proves "impossible". We need another tool.

### The invariant principle

Look at the sum x + y. At the start it is 0. At each step, x changes by 1 or -1, and so does y, so x + y changes by -2, 0, or 2.

The sum stays even forever, but at (1, 0) the sum is 1, which is odd.

> **Definition (preserved invariant).** A predicate P on the set of states is called a **preserved invariant** if the following holds for every transition q → r: if P(q) is true, then P(r) is true.

This condition must hold for every transition, including those that leave from states that might not be reachable. The advantage is that we do not need to know in advance which states are reachable.

> **Theorem (invariant principle).** If P is a preserved invariant and P(q₀) is true, then P(q) is true for every reachable state q.

**Proof.** Let q be reachable. Then q appears in some execution q₀, q₁, q₂, ..., say q = qₖ.

We prove by induction that P(qₙ) is true for every index n in that execution, with base case n = 0 (Chapter 7 already used base cases other than 1).

Base case: P(q₀) is true by the hypothesis of the theorem. Inductive step: suppose P(qₙ) is true and qₙ₊₁ is in the execution.

Since qₙ → qₙ₊₁ is a transition and P is preserved, P(qₙ₊₁) is true. By the principle of induction, P(qₙ) is true for all indices n, in particular P(qₖ), which is P(q). ■

> **Proposition.** The diagonal robot cannot reach (1, 0).

**Proof.** Define P(x, y): "x + y is even". The start state satisfies P because 0 + 0 = 0 = 2 × 0.

Suppose P(x, y) is true, so x + y = 2k for some k ∈ ℤ. Suppose also that (x, y) → (x + s, y + t) with s, t ∈ {1, -1}.

The value of s + t is -2, 0, or 2, so s + t = 2j for some j ∈ {-1, 0, 1}. Then (x + s) + (y + t) = 2k + 2j = 2(k + j), which is even.

So P is preserved, and by the invariant principle P is true in every reachable state. Since 1 + 0 = 1 is odd, the state (1, 0) is not reachable. ■

![Figure 13.2](images/ch13-robot.png)

*Figure 13.2. The blue dots have x + y even; orange shows one execution of the robot; (1, 0) is not reachable.*

**Template for an invariant proof.** "Define the predicate P(q): ... . The start state satisfies P because ... . Suppose P(q) is true and q → r. [Check every kind of transition.] ... So P(r) is true, and hence P is preserved. By the invariant principle, P is true in every reachable state. Since the state s does not satisfy P, s is not reachable. ■"

The same idea explains the famous 15 puzzle, with its sliding tiles. From the ordered arrangement, the same arrangement with tiles 14 and 15 swapped can never be reached, and the proof uses a cleverer invariant. A small version, the 2 × 2 puzzle, is in Exercise 8.

### Partial correctness and termination

The Euclidean algorithm from Chapter 8 repeats (x, y) ← (y, x mod y) as long as y > 0. As a state machine, Q is the set of pairs (x, y) of nonnegative integers that are not both 0.

The start state is (a, b) with a, b ∈ ℕ, and the transitions are (x, y) → (y, x mod y) when y > 0. The result stays in Q because y > 0.

This machine is deterministic, and its final states are the states with y = 0. For example (252, 198) → (198, 54) → (54, 36) → (36, 18) → (18, 0).

There are two separate questions. If the machine stops, is its answer correct? And is the machine sure to stop?

> **Definition (partial correctness, termination).** An algorithm is **partially correct** if whenever it stops in a final state, its answer is correct. The algorithm satisfies **termination** if there is no infinite execution. An algorithm that is partially correct and satisfies termination is called **totally correct**.

Partial correctness is usually proved with an invariant. Termination is usually proved with a **derived variable**, which is a function v from the set of states to numbers.

For Euclid, choose v(x, y) = y. A derived variable is called **strictly decreasing** (a term already used in Chapter 8) if v(r) < v(q) for every transition q → r.

> **Lemma (termination).** If v takes nonnegative integer values and is strictly decreasing, then every execution is finite.

**Proof.** Suppose, for contradiction, that there is an infinite execution q₀, q₁, q₂, ....

The set {v(q₀), v(q₁), v(q₂), ...} is a nonempty set of nonnegative integers, so by the well-ordering principle it has a smallest element, say v(qₖ). But qₖ → qₖ₊₁, so v(qₖ₊₁) < v(qₖ), and yet v(qₖ₊₁) is also an element of that set. This is a contradiction, so every execution is finite. ■

The well-ordering principle in Chapter 7 was stated for ℕ, but it also holds for the nonnegative integers. Add 1 to every element, take the smallest element in ℕ, then subtract 1 again. The condition "nonnegative" matters: in ℤ, the sequence 0, -1, -2, ... strictly decreases forever.

Programmers use invariants as a debugging tool: write the invariant as an `assert` inside the loop. If a bug breaks the invariant, the program stops at once and points to the pass that went wrong.

```python
from math import gcd

def gcd_euclid(a, b):
    x, y = a, b
    while y > 0:
        assert gcd(x, y) == gcd(a, b)   # invariant
        x, y = y, x % y
    return x

print(gcd_euclid(252, 198))
```

The output is `18`.

### Deterministic finite automata

Imagine a machine that reads a binary string one symbol at a time. This machine remembers only one thing: whether the number of 1s read so far is even (state E) or odd (state D, since the letter O looks too much like a zero).

Reading 0 does not change the state, and reading 1 swaps E and D. For the string 1011, the states are E → D → D → E → D, so the string contains an odd number of 1s.

> **Definition (DFA).** A **deterministic finite automaton** (DFA) consists of five parts:

- a finite set of states Q;
- an **alphabet** Σ, which is a finite set of symbols;
- a **transition function** δ : Q × Σ → Q;
- a start state q₀ ∈ Q;
- a set of **accepting states** F ⊆ Q.

In this chapter Σ = {0, 1}. A **string** is a finite sequence of symbols from Σ, including the **empty string** ε, whose length is 0 (MCS writes it λ).

Write q(w) for the state after reading all of w from the left, that is, q(ε) = q₀ and q(wc) = δ(q(w), c) for every string w and symbol c.

The DFA **accepts** w if q(w) ∈ F, and rejects it otherwise. The set of all strings that are accepted is called the **language** of the DFA.

Because δ is a function (Chapter 11), each symbol gives exactly one next state. So a DFA is a state machine whose transitions are chosen by the input symbols, and once the input is fixed, every step is determined. Figure 13.3 shows two DFAs. A double circle marks an accepting state.

![Figure 13.3](images/ch13-dfa.png)

*Figure 13.3. Left: a DFA that accepts the strings ending in 0. Right: a DFA that accepts the strings with an even number of 1s.*

- Left DFA: Q = {A, B}, q₀ = A, F = {B}. From either state, the symbol 0 leads to B and the symbol 1 leads to A. So q(w) = B exactly when w is not empty and its last symbol is 0.
- Right DFA: Q = {E, D}, q₀ = E, F = {E}. δ(E, 0) = E, δ(D, 0) = D, δ(E, 1) = D, δ(D, 1) = E. The empty string is accepted because it contains zero 1s, and zero is even.

```python
delta = {("E", "0"): "E", ("E", "1"): "D",
         ("D", "0"): "D", ("D", "1"): "E"}

def accepts(w):
    q = "E"
    for c in w:
        q = delta[(q, c)]
    return q == "E"

print(accepts("1011"), accepts("1001"))
```

The output is `False True`.

The language of the left DFA can also be written as a **regular expression**, `(0|1)*0`. Here `|` means "or", `*` means "repeated zero or more times", and parentheses group things. The language of the right DFA is written `0*(10*10*)*`.

Kleene's theorem states that a language is accepted by some DFA if and only if it can be written as a regular expression. The proof is beyond this module. The `re` module in Python uses this notation, plus some features that go beyond regular expressions in the theoretical sense.

### Summary of the rules

- State machine: a set of states, a start state, a transition relation. It is the same thing as a directed graph with one start vertex.
- A state is reachable if it appears in some execution from the start state.
- Invariant principle: if P is true at the start and preserved by every transition, then P is true in all reachable states. A state that violates P is not reachable.
- Partial correctness: if it stops, the answer is correct (usually by an invariant). Termination: it is sure to stop (usually by a strictly decreasing derived variable with nonnegative integer values).
- DFA: a finite state machine that reads symbols; it accepts w if q(w) ∈ F.

## Worked examples

### Example 1: A 3-liter and a 5-liter bucket

You have a 3-liter bucket, a 5-liter bucket with no measuring marks, and a tap with unlimited water. Can you get exactly 4 liters?

The states are (a, b), with a liters in the 3-liter bucket and b liters in the 5-liter bucket. So 0 ≤ a ≤ 3 and 0 ≤ b ≤ 5. The start state is (0, 0). There are six kinds of transitions from (a, b):

- fill the 3-liter bucket: (3, b); fill the 5-liter bucket: (a, 5);
- empty the 3-liter bucket: (0, b); empty the 5-liter bucket: (a, 0);
- pour the 3-liter bucket into the 5-liter bucket until one is empty or the other is full: with t = min(a, 5 - b), the result is (a - t, b + t);
- pour the 5-liter bucket into the 3-liter bucket: with u = min(b, 3 - a), the result is (a + u, b - u).

Here is one execution, with the reason for each step.

1. Fill the 5-liter bucket: (0, 0) → (0, 5).
2. Pour into the 3-liter bucket, u = min(5, 3) = 3: (0, 5) → (3, 2).
3. Empty the 3-liter bucket: (3, 2) → (0, 2).
4. Pour the 5-liter bucket into the 3-liter bucket, u = min(2, 3) = 2: (0, 2) → (2, 0).
5. Fill the 5-liter bucket: (2, 0) → (2, 5).
6. Pour into the 3-liter bucket, u = min(5, 1) = 1: (2, 5) → (3, 4).

The 5-liter bucket now holds 4 liters. Since there are only 4 × 6 = 24 states, BFS can check them all. The following program lists the reachable states for 3-liter and 5-liter buckets, and also for 3-liter and 6-liter buckets.

```python
from collections import deque
def reachable(A, B):
    seen, queue = {(0, 0)}, deque([(0, 0)])
    while queue:
        a, b = queue.popleft()
        t, u = min(a, B - b), min(b, A - a)
        for r in [(A, b), (a, B), (0, b), (a, 0), (a - t, b + t), (a + u, b - u)]:
            if r not in seen:
                seen.add(r); queue.append(r)
    return seen
for A, B in [(3, 5), (3, 6)]:
    print(A, B, len(reachable(A, B)), any(4 in s for s in reachable(A, B)))
```

The output is `3 5 16 True` and then `3 6 6 False`. A BFS that also records distances shows that 6 steps is the shortest execution that gives 4 liters.

### Example 2: A 3-liter and a 6-liter bucket never hold 4 liters

The program above only checks particular bucket sizes. The following proof explains why the answer is "no", and its idea works for other bucket sizes.

> **Proposition.** With a 3-liter and a 6-liter bucket, there is no reachable state in which one of the buckets holds exactly 4 liters.

**Proof.** The states are (a, b) with 0 ≤ a ≤ 3 and 0 ≤ b ≤ 6. The transitions are the six kinds in Example 1, with 5 replaced by 6.

Define P(a, b): "3 | a and 3 | b". The start state (0, 0) satisfies P because 0 = 3 × 0. Suppose P(a, b) is true.

The fill and empty transitions produce states whose coordinates are each one of 0, 3, 6, a, or b, all multiples of 3. For pouring the 3-liter bucket into the 6-liter bucket, t = min(a, 6 - b).

The number a is a multiple of 3, and 6 - b is also a multiple of 3 because 3 | 6 and 3 | b. So t, which equals one of the two, is a multiple of 3. Hence a - t and b + t are multiples of 3.

In the same way, u = min(b, 3 - a) is a multiple of 3, so a + u and b - u are multiples of 3.

So every transition from a state that satisfies P leads to a state that satisfies P, and hence P is preserved.

By the invariant principle, the contents of both buckets are multiples of 3 in every reachable state. Since 3 ∤ 4, there is no reachable state with a = 4 or b = 4. ■

The key is that 3 = gcd(3, 6). Exercise 6 asks you to prove the general version.

In the other direction, one can prove that every multiple of the gcd that fits in the larger bucket is in fact reachable. For 3 and 5, the gcd is 1, and that is why 4 liters is possible.

**Self-explanation.**

(a) Why must t be a multiple of 3?  
(b) Why must the proof check all six kinds of transitions, and not just the transitions that appear in some execution?  
(c) Why does the conclusion hold for both buckets at once?

<details>
<summary>Answer: the self-explanation question</summary>

(a) The value of min(a, 6 - b) always equals one of a or 6 - b, and both are multiples of 3.

(b) The invariant principle requires P to be preserved by every transition; if even one kind of transition is left unchecked, that may be the very transition that breaks P.

(c) The invariant P contains conditions on a and b at the same time, and 4 is not a multiple of 3.

</details>

### Example 3: The Euclidean algorithm is totally correct

> **Theorem.** For a, b ∈ ℕ, the Euclid machine with start state (a, b) always stops, and in the final state (x, 0) we have x = gcd(a, b).

**Proof.** First, partial correctness. Define P(x, y): "gcd(x, y) = gcd(a, b)". The start state clearly satisfies P. Suppose P(x, y) is true and (x, y) → (y, x mod y), so y > 0.

By the key lemma in Chapter 8, gcd(y, x mod y) = gcd(x, y), and this equals gcd(a, b). So P is preserved, and by the invariant principle P is true in every reachable state.

If a final state (x, 0) is reachable, then x > 0 because x and 0 are not both 0, so gcd(a, b) = gcd(x, 0) = x.

Second, termination. Take the derived variable v(x, y) = y, whose values are nonnegative integers. In every transition we have y > 0.

By the division algorithm (Chapter 8), the new value x mod y satisfies 0 ≤ x mod y < y, so v is strictly decreasing. By the termination lemma, every execution is finite.

Every state with y > 0 has a transition, so an execution that cannot be extended any further ends in a state with y = 0. By the first part, x = gcd(a, b) there. ■

Since y drops by at least 1 at each step, the machine stops after at most b transitions.

**Self-explanation.**

(a) Why does the invariant alone not prove that the algorithm gives an answer?  
(b) Why do we need to know that x > 0 in the final state?  
(c) Why may we use the well-ordering principle even though y can be 0?

<details>
<summary>Answer: the self-explanation question</summary>

(a) The invariant only guarantees that the gcd stays the same; if the machine never stopped, we would never get to a state (x, 0) that gives the answer.

(b) We use gcd(x, 0) = |x| = x. For that, x must not be 0, because every integer divides 0 and so the "greatest common divisor" of 0 and 0 does not exist, and |x| = x needs x ≥ 0.

(c) The well-ordering principle also holds for the nonnegative integers, by the trick of adding 1 to every element.

</details>

### Example 4: The "even number of 1s" DFA is correct

Write k(w) for the number of 1s in the string w.

> **Theorem.** The right DFA in Figure 13.3 accepts a binary string w if and only if k(w) is even.

**Proof.** We prove a stronger statement S(n) by induction on n ≥ 0. The statement S(n): for every string w of length n, q(w) = E if k(w) is even, and q(w) = D if k(w) is odd.

Base case: the only string of length 0 is ε, and q(ε) = E while k(ε) = 0 is even.

Inductive step: suppose S(n) is true, and take a string w' of length n + 1. Write w' = wc, where w is a string of length n and c is the last symbol. Then q(w') = δ(q(w), c).

If c = 0, then k(w') = k(w) and δ(q, 0) = q, so q(w') = q(w) and the parity is the same; S(n + 1) holds for w'.

If c = 1, then k(w') = k(w) + 1, so the parity changes. When k(w) is even, the inductive hypothesis gives q(w) = E, so q(w') = δ(E, 1) = D, and indeed k(w') is odd.

When k(w) is odd, q(w) = D, so q(w') = E, and indeed k(w') is even. So S(n + 1) is true, and by induction S(n) is true for all n ≥ 0. Since F = {E}, the DFA accepts w exactly when k(w) is even. ■

**Self-explanation.**

(a) Why is the induction done on the length of the string?  
(b) Why does S(n) have two parts, when the theorem only talks about E?  
(c) Why is w' split as wc, and not as cw?

<details>
<summary>Answer: the self-explanation question</summary>

(a) Every finite string has a length n ≥ 0, and a string of length n + 1 is always formed from a string of length n plus one symbol.

(b) In the case c = 1 with k(w) odd, we need the fact that q(w) = D; the statement "E if even" alone does not give it.

(c) The DFA reads from left to right, so the definition q(wc) = δ(q(w), c) is about the last symbol.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

A machine has states ℤ, start state 7, and transitions n → n + 6 and n → n - 9. Prove that the state 0 is not reachable.

**Proof.** Define P(n): "n ≡ \_\_\_ (mod 3)". The start state satisfies P because 7 = 3 × \_\_\_ + 1.

Suppose P(n) is true. Since 6 ≡ \_\_\_ (mod 3), we get n + 6 ≡ n ≡ 1 (mod 3).

Since 9 = 3 × \_\_\_, we get n - 9 ≡ n ≡ 1 (mod 3). So P is preserved, and by the \_\_\_, P is true in every reachable state. Since 0 ≡ \_\_\_ (mod 3), the state 0 is not reachable. ■

<details>
<summary>Answer: the blanks in Example A</summary>

In order: 1; 2; 0; 3; invariant principle; 0. So 7 = 3 × 2 + 1, 6 ≡ 0 (mod 3), 9 = 3 × 3, and 0 ≢ 1 (mod 3).

</details>

### Example B

Use the left DFA in Figure 13.3 (ending in 0).

1. Complete the table: δ(A, 0) = \_\_\_, δ(A, 1) = \_\_\_, δ(B, 0) = \_\_\_, δ(B, 1) = \_\_\_.
2. Read 1010: A → \_\_\_ → \_\_\_ → \_\_\_ → \_\_\_. This string is \_\_\_ (accepted or rejected).
3. Read 0101: A → \_\_\_ → \_\_\_ → \_\_\_ → \_\_\_. This string is \_\_\_.
4. The empty string ε is \_\_\_, because the start state A \_\_\_ an accepting state.

<details>
<summary>Answer: the blanks in Example B</summary>

(1) B, A, B, A.  
(2) A → A → B → A → B; accepted.  
(3) A → B → A → B → A; rejected.  
(4) rejected; is not.

</details>

## Common mistakes

**Forgetting to check the start state.**

Wrong "proof": "The diagonal robot starts at (0, 1). The property that x + y is even is preserved, so the robot never gets to (1, 0)."

The property is indeed preserved, but the start state (0, 1) does not satisfy it, so the invariant principle does not apply.

In fact (0, 1) → (1, 0) in a single step. Correct version: check P(q₀) first; here the invariant that fits is "x + y is odd".

**Treating experiments as a proof.**

❌ **Wrong:** "For the 3-liter and 5-liter buckets, I tried many executions of 5 steps. There were never 4 liters, so 4 liters is impossible."

Example 1 got 4 liters at step 6. Correct version: for "impossible", give a proof with an invariant; for a finite machine, a BFS that checks all the states is also valid.

**Reversing the invariant principle.**

❌ **Wrong:** "A robot that can only move (x, y) → (x + 1, y + 1) satisfies the invariant that x + y is even. The point (2, 0) satisfies that invariant, so it is reachable."

The invariant principle only says that reachable states satisfy P, not the converse. This robot only reaches (k, k) for k ≥ 0. Correct version: to show that a state is reachable, show an execution that reaches it.

**Thinking that an invariant guarantees stopping.**

❌ **Wrong:** "The loop `x, y = y, x` while y > 0, started from two natural numbers, does not change gcd(x, y). So this algorithm is correct."

The invariant is right, but the machine goes back and forth (x, y) → (y, x) → (x, y) forever. Its partial correctness is vacuously true because the machine never stops. Correct version: also prove termination, with a strictly decreasing derived variable.

**Using `re.match` to match a whole string.**

❌ **Wrong:** thinking that `re.match("(0|1)*0", "01")` checks whether "01" ends in 0. That function only needs to match the beginning of the string, so it finds "0" and returns a `Match` object, not `None`. Correct version: `re.fullmatch("(0|1)*0", "01")` returns `None`, in agreement with the DFA, which rejects "01".

## Recall check

Answer without looking, then check against the earlier part of this chapter.

- Name the three components of a state machine.
- What does "the state q is reachable" mean?
- State the invariant principle. Which two things must be checked?
- What is the difference between partial correctness and termination?
- Name the five components of a DFA. When does a DFA accept a string?
- Why must the derived variable in a termination proof take nonnegative integer values?

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** A machine has Q = {1, 2, 3, 4, 5, 6}, start state 1, and transitions q → (2q mod 7). Write the first six states of its execution and the set of reachable states.

<details>
<summary>Answer 1</summary>

The execution is 1, 2, 4, 1, 2, 4, and the set of reachable states is {1, 2, 4}.

Compute: 2 × 1 = 2, 2 × 2 = 4, 2 × 4 = 8 ≡ 1 (mod 7), and then it repeats. This machine is deterministic, so there is only one execution, which keeps being extended.

</details>

**2.** For the diagonal robot, which of (3, 5), (-2, 7), (4, -4), and (0, 9) are certainly not reachable, according to the invariant? For the others, show one execution that reaches them.

<details>
<summary>Answer 2</summary>

(-2, 7) and (0, 9) are not reachable, because their sums are 5 and 9, which are odd.

For (3, 5): four steps (1, 1) to get to (4, 4), then one step (-1, 1) to (3, 5). For (4, -4): four steps (1, -1), namely (1, -1), (2, -2), (3, -3), (4, -4).

</details>

**3.** For each DFA in Figure 13.3, decide whether the strings 0110, 111, ε, and 1000 are accepted.

<details>
<summary>Answer 3</summary>

Left DFA: 0110 is accepted, 111 is rejected, ε is rejected, 1000 is accepted. Right DFA: 0110 is accepted (two 1s), 111 is rejected (three), ε is accepted (zero), 1000 is rejected (one).

</details>

**4.** In the problem of the 3-liter and 5-liter buckets, write the states that result from the six kinds of transitions from the state (2, 5).

<details>
<summary>Answer 4</summary>

Fill the 3-liter bucket: (3, 5). Fill the 5-liter bucket: (2, 5), no change. Empty the 3-liter bucket: (0, 5). Empty the 5-liter bucket: (2, 0).

Pour 3 into 5: t = min(2, 0) = 0, so (2, 5), no change. Pour 5 into 3: u = min(5, 1) = 1, so (3, 4).

</details>

### Medium

**5.** A machine has states ℤ × ℤ and start state (0, 0). Its transitions are (x, y) → (x + 2, y + 1) and (x, y) → (x - 1, y + 1).

(a) Prove that (1, 1) is not reachable.  
(b) Show that (1, 2) is reachable.

<details>
<summary>Answer 5</summary>

(a) **Proof.** Define P(x, y): "3 | (x + y)". The start state satisfies P because 0 = 3 × 0.

Suppose x + y = 3k for some k ∈ ℤ. The first transition gives (x + 2) + (y + 1) = 3k + 3 = 3(k + 1).

The second transition gives (x - 1) + (y + 1) = x + y = 3k. So P is preserved, and by the invariant principle P is true in every reachable state. Since 3 ∤ 2, (1, 1) is not reachable. ■

(b) (0, 0) → (2, 1) → (1, 2).

</details>

**6.** Let the buckets hold A and B liters, with A, B ∈ ℕ, and let the transitions be as in Example 1.

Prove that in every reachable state (a, b) we have d | a and d | b, where d = gcd(A, B). Conclude that a 4-liter and a 6-liter bucket never hold 3 liters.

<details>
<summary>Answer 6</summary>

**Proof.** Define P(a, b): "d | a and d | b". The start state satisfies P because d | 0.

Suppose P(a, b) is true. Recall that d | A and d | B, and from Chapter 4, if d divides two numbers then d divides every integer linear combination of them.

The fill and empty transitions produce coordinates from {0, A, B, a, b}, all multiples of d.

For pouring from bucket A into bucket B, t = min(a, B - b) equals a or B - b. Both are multiples of d, the second because d | B and d | b. So d | t, and hence d | (a - t) and d | (b + t).

The case of pouring from bucket B into bucket A is the same, with u = min(b, A - a). So P is preserved, and by the invariant principle P is true in every reachable state.

For A = 4 and B = 6, d = 2, and 2 ∤ 3, so a measure of 3 liters never appears in either bucket. ■

</details>

**7.** Write the execution of the Euclid machine from (89, 55). How many transitions are there until it stops, and what is gcd(89, 55)?

<details>
<summary>Answer 7</summary>

9 transitions, and gcd(89, 55) = 1. The execution is (89, 55) → (55, 34) → (34, 21) → (21, 13) → (13, 8) → (8, 5) → (5, 3) → (3, 2) → (2, 1) → (1, 0).

Pairs of consecutive Fibonacci numbers make Euclid run slowly, because all the quotients are 1 except the last one.

</details>

**8.** The 2 × 2 sliding puzzle has tiles 1, 2, 3 and one empty square. One step slides a tile that is next to the empty square (left, right, above, or below) into that empty square.

At first the top row holds 1, 2 and the bottom row holds 3, empty. Prove that the arrangement with top row 2, 1 and bottom row 3, empty is not reachable.

<details>
<summary>Answer 8</summary>

**Proof.** List the squares top left, top right, bottom right, bottom left, in clockwise order. For a given arrangement, read the tiles clockwise starting from tile 1 and skip the empty square; define P(arrangement): "the order read is 1, 2, 3".

The start arrangement is read 1, 2, 3, so it satisfies P. In a 2 × 2 grid, two squares are next to each other exactly when they are consecutive on that clockwise circle. So every step swaps the empty square with one of its neighbors on the circle.

The tile that slides moves to the empty square beside it without passing any other tile, so the circular order of the three tiles does not change.

Hence P is preserved, and by the invariant principle all reachable arrangements satisfy P. The target arrangement is read 2, 1, 3, which starting from 1 becomes 1, 3, 2. So the target arrangement does not satisfy P and is not reachable. ■ BFS shows that exactly 12 of the 24 arrangements are reachable.

</details>

### Challenging

**9.** Prove that the diagonal robot can reach every point (x, y) ∈ ℤ × ℤ with x + y even.

<details>
<summary>Answer 9</summary>

**Proof.** Take (x, y) with x + y even. Then x - y = (x + y) - 2y is also even.

Define p = (x + y)/2 and m = (x - y)/2; both are integers, and p + m = x and p - m = y.

Starting from (0, 0), take |p| steps (1, 1) if p ≥ 0, or (-1, -1) if p < 0; the robot arrives at (p, p). Then take |m| steps (1, -1) if m ≥ 0, or (-1, 1) if m < 0; the robot arrives at (p + m, p - m) = (x, y).

Each of these steps is a valid transition, so the sequence of states is an execution that contains (x, y). ■ Together with the proposition in Core concepts, this shows that the reachable states are exactly the points with x + y even.

</details>

**10.** Find the error in the following proof. A machine has states ℤ, transitions n → n - 2 when n ≠ 0, and final state 0.

"Theorem: this machine always stops. Proof: every transition decreases n by 2, so n is strictly decreasing. By the well-ordering principle, a strictly decreasing sequence cannot be infinite. So the machine stops. ■" For which start states n₀ does the machine really stop? Prove it.

<details>
<summary>Answer 10</summary>

The error: the well-ordering principle holds only for sets of nonnegative integers (or sets of integers that are bounded below), while here n can be negative.

For n₀ = 3, the execution is 3, 1, -1, -3, ... and it never stops. Answer: the machine stops exactly when n₀ is even and n₀ ≥ 0.

**Proof.** Let n₀ be even and n₀ ≥ 0. Define P(n): "n is even and n ≥ 0", which is true at the start.

If P(n) is true and there is a transition, then n ≠ 0, so n ≥ 2, and hence n - 2 is even and n - 2 ≥ 0. So P is preserved, and all reachable states are nonnegative integers.

The derived variable v(n) = n is nonnegative on the reachable states and strictly decreasing. The argument in the termination lemma uses only states in the execution, so the execution is finite and the machine stops at 0.

Conversely, if n₀ is odd, the invariant "n is odd" is preserved; if n₀ < 0, the invariant "n < 0" is preserved. Both are violated by 0, so 0 is never reached. Every n ≠ 0 has a transition, so the machine never stops. ■

</details>

**11.** (Application) Design a DFA with three states that accepts a binary string w exactly when value(w) is divisible by 3. Here value(w) is the number that w represents in base 2, with value(ε) = 0 and value(wc) = 2 × value(w) + c. Prove that your DFA is correct.

<details>
<summary>Answer 11</summary>

Q = {0, 1, 2}, q₀ = 0, F = {0}, and δ(r, c) = (2r + c) mod 3. The table: δ(0, 0) = 0, δ(0, 1) = 1, δ(1, 0) = 2, δ(1, 1) = 0, δ(2, 0) = 1, δ(2, 1) = 2.

**Proof.** We prove by induction on the length of w that q(w) = value(w) mod 3. Base case: q(ε) = 0 = value(ε) mod 3.

Inductive step: suppose q(w) = value(w) mod 3, so q(w) ≡ value(w) (mod 3). For a symbol c, the properties of congruence from Chapter 9 give 2q(w) + c ≡ 2 value(w) + c = value(wc) (mod 3).

Two numbers that are congruent modulo 3 have the same remainder when divided by 3, so q(wc) = (2q(w) + c) mod 3 = value(wc) mod 3.

By induction, the statement is true for all strings, so the DFA accepts w (q(w) = 0) exactly when 3 | value(w). ■

</details>

**12.** Let a ∈ ℕ and let b be a nonnegative integer. The fast exponentiation machine has start state (x, y, z) = (a, b, 1).

If y > 0 and y is even, the transition is (x, y, z) → (x², y/2, z).

If y is odd, the transition is (x, y, z) → (x, y - 1, xz). Prove that the machine always stops with z = aᵇ.

<details>
<summary>Answer 12</summary>

**Proof.** Let Q be the set of integer triples (x, y, z) with y ≥ 0. Both transitions stay in Q: the first happens only when y is even, so y/2 is an integer, and the second only when y is odd, so y - 1 ≥ 0.

Define P(x, y, z): "z × xʸ = aᵇ". The start state satisfies P because 1 × aᵇ = aᵇ. Both transitions preserve P because

```math
(x^2)^{y/2} \cdot z = x^y \cdot z, \qquad (xz) \cdot x^{y-1} = z \cdot x^y .
```

So P is true in every reachable state. The derived variable v = y takes nonnegative integer values and is strictly decreasing, because y/2 < y for y > 0 and y - 1 < y. By the termination lemma, every execution is finite.

Every state with y > 0 has a transition, so the machine stops in a state with y = 0, and there aᵇ = z × x⁰ = z. ■ This machine is the basis of the repeated squaring in Chapter 9.

</details>

### Mixed review

**13.** (Chapter 8) Compute gcd(1071, 462) with the Euclidean algorithm.

<details>
<summary>Answer 13</summary>

21\. The steps are 1071 = 2 × 462 + 147, then 462 = 3 × 147 + 21, then 147 = 7 × 21 + 0. As a state machine: (1071, 462) → (462, 147) → (147, 21) → (21, 0).

</details>

**14.** (Chapter 7) Prove by induction that 5 | (6ⁿ - 1) for every n ∈ ℕ.

<details>
<summary>Answer 14</summary>

**Proof.** Base case n = 1: 6¹ - 1 = 5, and 5 | 5.

Inductive step: suppose 5 | (6ᵏ - 1) for some k ∈ ℕ, so 6ᵏ - 1 = 5m for some m ∈ ℤ. Then 6ᵏ⁺¹ - 1 = 6 × 6ᵏ - 1 = 6(5m + 1) - 1 = 30m + 5 = 5(6m + 1).

Since 6m + 1 ∈ ℤ, 5 | (6ᵏ⁺¹ - 1). By the principle of induction, 5 | (6ⁿ - 1) for every n ∈ ℕ. ■

Another correct proof: 6 ≡ 1 (mod 5), so 6ⁿ ≡ 1ⁿ = 1 (mod 5).

</details>

## Further reading

- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Chapter 6 (State Machines).
- [MIT 6.1200J, readings for each lecture](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/): lecture 4.
- Extra practice: the problems at the end of each MCS section named above.

---

[← Chapter 12](12-graphs.md) · [All chapters](README.md) · [Chapter 14 →](14-mixed-review-chapters-1-to-13.md)
