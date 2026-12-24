# Roadmap: math and programming, from zero to early master's level

[← Home](README.md)

This roadmap takes you from the very basics to the first year of a master's degree in **machine learning**, along two tracks that run side by side: math and programming.

- **Stages 0 to 2** are a common foundation. **Stages 3 to 5** are shaped for machine learning.
- **Time:** roughly 4 to 7.5 years, at 15 to 20 study hours per week and about 46 productive weeks per year.
- **A head start:** if your high school math is already strong, you can skip Stage 0 and save about half a year.

This repository already holds full written lessons for [Math Stage 0](math/stage-0/README.md), [Math Stage 1](math/stage-1/README.md), and [Coding Stage 0](coding/stage-0/README.md). For every other stage, use the books and courses below.

## On this page

- [Overview and time estimates](#overview-and-time-estimates)
- [How to use this roadmap](#how-to-use-this-roadmap)
- [Study methods that work](#study-methods-that-work)
- [Stage 0: Foundations](#stage-0-foundations)
- [Stage 1: Entry to a bachelor's degree](#stage-1-entry-to-a-bachelors-degree)
- [Stage 2: Early core](#stage-2-early-core)
- [Stage 3: Middle core, ML track](#stage-3-middle-core-ml-track)
- [Stage 4: Advanced core, ML track](#stage-4-advanced-core-ml-track)
- [Stage 5: Late bachelor's and early master's, machine learning](#stage-5-late-bachelors-and-early-masters-machine-learning)
- [Where math and programming meet](#where-math-and-programming-meet)
- [Reading list on one page](#reading-list-on-one-page)

## Overview and time estimates

**Stage 0. Foundations** (middle and high school)

- **Math:** Algebra, functions, trigonometry, precalculus
- **Coding:** Basic Python, terminal, basic Git
- **Time:** 250 to 450 hours, 3 to 8 months

**Stage 1. Entry to a bachelor's degree** (semester 1)

- **Math:** Logic and proofs, basic discrete math
- **Coding:** CS50x, computational thinking (CS61A)
- **Time:** 450 to 600 hours, 6 to 10 months

**Stage 2. Early core** (semesters 2 to 3)

- **Math:** Calculus 1 and 2, multivariable calculus, combinatorics and asymptotics, linear algebra
- **Coding:** Data structures and algorithms, C
- **Time:** 800 to 950 hours, 11 to 17 months

**Stage 3. Middle core (ML track)** (semesters 4 to 5)

- **Math:** Probability, statistics, numerical linear algebra, matrix calculus, introductory optimization and statistical learning
- **Coding:** Scientific Python, computer systems, conceptual databases, software engineering, basic PyTorch
- **Time:** 950 to 1,250 hours, 12 to 22 months

**Stage 4. Advanced core (ML track)** (semesters 6 to 7)

- **Math:** Real analysis, convex optimization
- **Coding:** Operating systems and concurrency, networking, basic security, complexity theory, ML ethics
- **Time:** 480 to 620 hours, 6 to 11 months

**Stage 5. Late bachelor's, early master's: machine learning** (semester 8 and the start of a master's)

- **Math:** Learning theory or probabilistic ML (choose one)
- **Coding:** CS229, deep learning, computer vision or NLP, reproducing a paper
- **Time:** 800 to 1,150 hours, 11 to 20 months

The hours are estimates based on typical course loads (a one-semester course is about 120 to 170 hours of total work), not measured data. Treat them as a guide, not a target. The lower end needs 20 hours every week without long breaks. Falling behind it is normal.

## How to use this roadmap

- **Run both tracks in parallel.** Give about half of each week to math and half to programming. They strengthen each other; "Where math and programming meet" below shows how.
- **Use one main source per topic.** A star (★) marks the main source, and the order is written out. Use an alternative only when the main source feels too hard or too easy.
- **Put exercises first.** As a rule of thumb, spend a third of your time reading or watching, and two thirds solving problems and writing code.
- **Move on when you can explain the material.** The test: you can solve most end-of-chapter problems without looking at the answers, and you can explain the ideas to someone else. For books without answers, ask for feedback in a forum or study group.
- **Keep your notes and projects.** Store your code on GitHub from Stage 0 on. The small projects in each stage become your portfolio.

The label **[free]** marks sources that are legally free, and **[paid]** marks books or services you have to buy.

## Study methods that work

This section sums up findings from learning research that a self-learner can apply. The strength of the evidence differs, so each point comes with its limits.

A suggested study session: about 10 minutes recalling earlier material without notes, then new material, then problems (including a few mixed ones from earlier chapters), and about 5 minutes at the end writing down the main points with the book closed.

Open a method to see how to use it and what the research says.

<details>
<summary><b>Retrieval practice</b></summary>

At the end of each session, close the book and write down the definitions, theorem statements, and steps you just learned. A meta-analysis found a medium effect compared with rereading (g = 0.51, [Adesope et al., 2017](https://education.wsu.edu/documents/2018/01/rethinking-use-tests.pdf/)), and [Dunlosky et al. (2013)](https://www.unb.ca/fredericton/cetl/_assets/documents/teaching-tips/instructional-methods/effectivelearningtechniquescogedpsychology.pdf) rate rereading as a low-utility technique. The limit: almost all studies measure memory for facts and texts. For proving and programming the evidence is still weak ([Huang et al., 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9987560/)), so this technique supports solving new problems and does not replace it.

</details>

<details>
<summary><b>Spaced repetition</b></summary>

Review old material on a schedule, for example about one hour of cumulative review per week and a review of the previous stage every month. Cepeda et al. ([2006](https://pubmed.ncbi.nlm.nih.gov/16719566/), [2008](https://pubmed.ncbi.nlm.nih.gov/19076480/)) show that the best gap grows with how long you want to remember. Anki is optional: at most about 10 minutes a day, only for definitions and theorem statements, and only after you understand them.

</details>

<details>
<summary><b>Interleaving</b></summary>

Learn a new technique on its own first, then work through mixed problem sets from earlier chapters, so that you have to choose the right method yourself. A randomized trial by [Rohrer et al. (2020)](https://ies.ed.gov/ncee/wwc/Study/88770) recorded 61% versus 38% on a delayed test. Practice scores usually drop at first, and that is normal.

</details>

<details>
<summary><b>Worked examples, then fade them out</b></summary>

In Stages 0 and 1, study worked examples, then partially worked ones, then solve problems alone. From Stage 3 on, try the problem first and read the solution only after a serious attempt. The basis is the expertise reversal effect ([Kalyuga, 2007](https://www.uky.edu/~gmswan3/EDC608/Kalyuga2007_Article_ExpertiseReversalEffectAndItsI.pdf)): worked examples help beginners, but the benefit shrinks as you gain skill.

</details>

<details>
<summary><b>Self-explanation when reading proofs</b></summary>

For each line of a proof, write down why it follows from the lines before it. A short training of about 15 minutes improved students' proof comprehension, and the effect was still visible 20 days later ([Hodds, Alcock & Inglis, 2014](https://mjinglis.github.io/files/JRME_SelfExpl_Paper.pdf)).

</details>

<details>
<summary><b>Feedback on the proofs you write</b></summary>

A self-learner has no grader. Post your proofs on Math StackExchange or in a study group, and prefer books that include answers.

</details>

<details>
<summary><b>Rules for using AI</b></summary>

Try it yourself first, then use AI only for a hint or to check an answer. In a study by [Bastani et al. (2025)](https://ideas.repec.org/a/nas/journl/v122y2025pe2422633122.html), students who used GPT-4 without limits scored higher in practice, but 17% lower on an exam without help.

</details>

<details>
<summary><b>Popular claims without support</b></summary>

Learning styles (visual, auditory, kinesthetic) have no adequate evidence base ([Pashler et al., 2008](https://pubmed.ncbi.nlm.nih.gov/26162104/)). "10,000 hours" is an average, not a magic threshold, and deliberate practice explains only a small part of the differences in educational achievement ([Macnamara et al., 2014](https://pubmed.ncbi.nlm.nih.gov/24986855/)).

</details>

## Stage 0: Foundations

The goal is fluency in algebra and a solid idea of what a function is, because every later stage rests on them. If your high school math is good, take the mastery checks on Khan Academy and go on to Stage 1.

**Prerequisites:** none. **Estimate:** 250 to 450 hours (3 to 8 months).

**Math topics**

- Arithmetic, fractions, percentages, powers and roots
- Algebra: linear and quadratic equations and inequalities, systems of equations, polynomials
- Functions and graphs, exponential and logarithmic functions
- Trigonometry, sequences and series, basic vectors

**Math sources, in order**

- In this repository: [Math Stage 0](math/stage-0/README.md), then the [practice quiz](quizzes/math-stage-0/README.md).
- First step: take the mastery checks on [Khan Academy](https://www.khanacademy.org/) **[free]** to find your weak spots.
- ★ OpenStax, [Precalculus 2e](https://openstax.org/books/precalculus-2e/pages/preface) **[free]**: the main book, with problems and answers. OpenStax also has *Prealgebra 2e* and *Algebra and Trigonometry 2e* if you need to go further back.
- Printed alternatives: Gelfand & Shen, *Algebra*; Lang, *Basic Mathematics* (both short but deep).

**Programming topics**

- How a computer works in broad terms, files and folders, the terminal
- Python basics: variables, data types, conditionals, loops, functions, lists and dictionaries, simple tests, reading and writing files
- Git basics: commits, branches, and pushing code to GitHub

**Programming sources, in order**

- In this repository: [Coding Stage 0](coding/stage-0/README.md).
- ★ [Harvard CS50P: Introduction to Programming with Python](https://cs50.harvard.edu/python/) **[free]**: functions, conditionals, loops, exceptions, libraries, unit tests, files, regular expressions, and basic object-oriented programming.
- ★ The lectures on the shell and Git from [The Missing Semester of Your CS Education](https://missing.csail.mit.edu) **[free]**, alongside CS50P.
- Alternatives: Python Essentials 1 from the Python Institute **[free]**, or the freeCodeCamp Python curriculum **[free]**.

**Practice and small projects**

- The first problems of [Project Euler](https://projecteuler.net/) (a mix of math and programming)
- A simple calculator, a number guessing game, and a to-do list manager in the terminal, all stored on GitHub

## Stage 1: Entry to a bachelor's degree

*Proofs, basic discrete math, first real programming*

Your way of thinking changes here: from calculating to proving, and from writing code to designing programs. This is the most important stage, so give it care.

**Prerequisites:** Stage 0 (fluent high school algebra and basic Python). **Estimate:** 450 to 600 hours (6 to 10 months).

**Math topics**

- Propositional and predicate logic, sets, functions and relations
- Proof techniques: direct, contrapositive, contradiction, induction
- Discrete structures: basic number theory, graphs, relations, state machines
- Combinatorics, sums and asymptotics, and discrete probability wait until Stage 2 on purpose, because part of that material uses integrals.

**Math sources, in order**

- In this repository: [Math Stage 1](math/stage-1/README.md).
- ★ First, Hammack, [Book of Proof](https://www.people.vcu.edu/~rhammack/BookOfProof/indexRED.html), 3rd edition **[free]**: the most approachable introduction to proofs, with answers to some of the problems.
- ★ Second, Lehman, Leighton & Meyer, *Mathematics for Computer Science*, **only Part I (Proofs) and Part II (Structures)**, with the course [MIT 6.1200J](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/) **[free]**. MIT lists single-variable calculus as a prerequisite, so the later parts belong to Stage 2.
- Alternatives: Velleman, *How to Prove It*; Rosen, *Discrete Mathematics and Its Applications* (thick, with many problems).
- Optional: the Natural Number Game (Lean) after the induction chapter, as proof practice checked by a computer.

**Programming topics**

- Abstraction, higher-order functions, recursion
- Basic C and memory management, then Python, SQL, and basic web development (from CS50)
- Reading error messages, debugging, and writing simple tests

**Programming sources, in order**

- ★ First, [Harvard CS50x](https://cs50.harvard.edu/x/) **[free]**: the best introduction to computer science for beginners.
- ★ Second, [Composing Programs](https://composingprograms.com/) **[free]**, the textbook of Berkeley's CS61A: a Python version of the classic *Structure and Interpretation of Computer Programs* (SICP).
- Alternative: Felleisen et al., *How to Design Programs* (very systematic).

**Practice and small projects**

- All the CS50 problem sets and the final project
- Written proofs for the problems in Book of Proof, checked against the available answers
- Small programs that use discrete math: a prime number generator, a checker for properties of relations, and path finding in a simple graph

## Stage 2: Early core

*Calculus, linear algebra, data structures and algorithms, C*

These subjects are used in almost every field of science and engineering. After this stage you are on a level with a strong second-year student.

**Prerequisites:** precalculus (Stage 0), reading and writing simple proofs (Stage 1), and fluency in one programming language. **Estimate:** 800 to 950 hours (11 to 17 months).

**Math topics**

- Single-variable calculus: limits, derivatives, integrals, series
- *Mathematics for Computer Science* Parts III to V: sums and asymptotics (big-O notation), combinatorics, discrete probability, recurrences
- Multivariable calculus: partial derivatives, gradients, multiple integrals, vector calculus
- Computational linear algebra: matrices, elimination, vector spaces, determinants, eigenvalues and eigenvectors, orthogonality, SVD
- Theoretical linear algebra: abstract vector spaces, linear maps, structural proofs

**Math sources, in order**

- Early intuition: the 3Blue1Brown videos [Essence of Calculus](https://3blue1brown.com/topics/calculus) and Essence of Linear Algebra **[free]**.
- ★ First, single-variable calculus: MIT 18.01SC on MIT OpenCourseWare **[free]**, with OpenStax *Calculus* Volumes 1 and 2 **[free]**. After the unit on integrals, go on with *Mathematics for Computer Science* Parts III to V and MIT 6.1200J.
- ★ Second, multivariable calculus: MIT 18.02SC **[free]** with OpenStax *Calculus* Volume 3 **[free]**. For practice and summaries, use [Paul's Online Math Notes](https://tutorial.math.lamar.edu/) **[free]**.
- ★ Third, computational linear algebra: Gilbert Strang, [MIT 18.06SC Linear Algebra](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/) **[free]**, with Strang, *Introduction to Linear Algebra* (6th edition, 2023) **[paid]**. Free alternative: Hefferon, *Linear Algebra*.
- ★ Fourth, theoretical linear algebra (required, at the end of Stage 2 or the start of Stage 3): Axler, [Linear Algebra Done Right](https://linear.axler.net/), 4th edition **[free, open access]**, with videos by the author. It is a prerequisite for Stages 4 and 5.
- A stricter alternative for calculus: Spivak, *Calculus* (an excellent bridge to real analysis).

**Programming topics**

- Data structures: arrays, linked lists, stacks, queues, hash tables, heaps, trees, graphs
- Algorithms: sorting, binary search, BFS and DFS, shortest paths, greedy, divide and conquer, dynamic programming
- Time and memory complexity analysis
- C in depth: pointers, memory management, structs, compilation, debugging tools (gdb, valgrind)
- Better tooling: editor, debugger, automation with scripts

**Programming sources, in order**

- ★ [MIT 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes) **[free]**: videos, lecture notes, and problems.
- ★ C: Gustedt, *Modern C* **[free online]**, or Kernighan & Ritchie, *The C Programming Language* **[paid]**. You need C for CS:APP in Stage 3.
- The remaining lectures of [The Missing Semester](https://missing.csail.mit.edu) **[free]**: editors, debugging, profiling, and packaging.
- Algorithm books: Skiena, *The Algorithm Design Manual*, 3rd edition **[paid]** (practical), or Cormen et al. (CLRS), *Introduction to Algorithms*, 4th edition **[paid]** (complete reference). Free alternative: Jeff Erickson, *Algorithms*.
- Alternative: Sedgewick & Wayne, *Algorithms*, 4th edition (uses Java, very clear).

**Practice and small projects**

- The [Competitive Programmer's Handbook](https://cses.fi/book/) **[free]** with the CSES Problem Set
- LeetCode or Codeforces for regular practice, including mixed sets from earlier topics
- Your own data structures in C (hash table, heap, graph)
- The MIT 18.06 problems also in NumPy with Jupyter, and matrix transformations drawn with Matplotlib, using the first chapters of the [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/) by VanderPlas **[free]**

## Stage 3: Middle core, ML track

*Probability, statistics, math for ML, scientific Python, systems*

You learn to reason under uncertainty, master the math that machine learning uses directly, and start building software professionally. This is the densest stage.

**Prerequisites:** single-variable and multivariable calculus, computational linear algebra (MIT 18.06), data structures and algorithms, and fluent C (Stage 2). You may finish Axler early in this stage. **Estimate:** 950 to 1,250 hours (12 to 22 months).

**Math topics**

- Probability: conditional probability, Bayes' theorem, random variables, expectation, the law of large numbers, the central limit theorem, multivariate Gaussians (marginal and conditional)
- Mathematical statistics: maximum likelihood (MLE) and MAP estimation, confidence intervals, hypothesis tests, linear regression
- Numerical linear algebra: floating point numbers, conditioning, least squares with QR and SVD
- Matrix calculus: the Jacobian as a linear map, gradients with respect to matrices, the Hessian, reverse-mode automatic differentiation (the basis of backpropagation)
- Introductory optimization: gradient descent, constrained optimization and Lagrange multipliers, basic convexity
- Basic information theory: entropy, KL divergence, cross-entropy
- Statistical learning: bias and variance, regularization, cross-validation

**Math sources, in order**

- ★ First, [Harvard Stat 110](https://stat110.hsites.harvard.edu/) (Joe Blitzstein) **[free]**: lecture videos and problems, with Blitzstein & Hwang, *Introduction to Probability* (2nd edition, free online version available).
- ★ Second, statistics: [MIT 18.650 Statistics for Applications](https://ocw.mit.edu/courses/18-650-statistics-for-applications-fall-2016) **[free]**, with Wasserman, *All of Statistics* **[paid]**. A slower alternative: DeGroot & Schervish, *Probability and Statistics* **[paid]**.
- ★ Third, numerical linear algebra: Driscoll & Braun, [Fundamentals of Numerical Computation](https://fncbook.com/) **[free online]**, chapters 1 to 4, Python version.
- ★ Fourth, matrix calculus: [MIT 18.S096 Matrix Calculus for Machine Learning and Beyond](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/) (Edelman & Johnson) **[free]**; it needs 18.02 and 18.06.
- ★ Fifth, the bridge to ML: Deisenroth, Faisal & Ong, [Mathematics for Machine Learning](https://textbooks.aimath.org/textbooks/approved-textbooks/deisenroth-faisal-ong/) **[free]**, chapters 5 to 7 (vector calculus, probability and distributions, continuous optimization), plus the "Convex Optimization Overview" notes from Stanford CS229.
- ★ Sixth, [An Introduction to Statistical Learning](https://statlearning.com), Python edition **[free]**, the whole book, as an accessible introduction to machine learning.
- Information theory: the chapter in Murphy, *Probabilistic Machine Learning: An Introduction* **[free draft]**.
- Optional: ordinary differential equations through MIT 18.03SC **[free]**, useful for gradient flows and diffusion models.

**Programming topics**

- Scientific Python: NumPy, pandas, Matplotlib, Jupyter, scikit-learn
- Basic PyTorch and automatic differentiation (at the end of the stage)
- Computer systems from a programmer's view: data representation, the memory hierarchy and caches, linking, processes
- Databases conceptually: the ER model, relational schemas, normalization, SQL
- Software engineering: module design, testing, code review, Git in a team
- Reproducible experiments: random seeds, pinned environments, and experiment logs

**Programming sources, in order**

- ★ Scientific Python: VanderPlas, [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/) **[free]**, and McKinney, [Python for Data Analysis](https://wesmckinney.com/book/), 3rd edition **[free online]**.
- ★ Bryant & O'Hallaron, *Computer Systems: A Programmer's Perspective* (CS:APP) **[paid]**, selected chapters: data representation, memory hierarchy, linking, processes, and concurrency, with the labs.
- ★ Databases: CS50 SQL **[free]**, plus the chapters on the ER model and normalization in Silberschatz et al., *Database System Concepts* **[paid]**, and normalization exercises by hand. The [CMU 15-445](https://15445.courses.cs.cmu.edu/fall2025/) lectures **[free]** on the relational model and indexes go deeper.
- ★ Software engineering: MIT 6.031 Software Construction **[free]**, with Ousterhout, *A Philosophy of Software Design* **[paid]**.
- ★ At the end of the stage: Andrej Karpathy, [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) **[free]**, starting with micrograd (automatic differentiation built from scratch).
- Optional, beyond what ML needs: [Nand2Tetris](https://www.nand2tetris.org/), C++ through [learncpp.com](https://www.learncpp.com/), and the BusTub project from CMU 15-445.

**Practice and small projects**

- Monte Carlo simulations in Python (coin flips, queues, an estimate of pi)
- A complete analysis of one public dataset with pandas, including regression and statistical tests, with written conclusions
- A small automatic differentiation engine and a simple neural network in NumPy, then the same in PyTorch, with a comparison
- A complete machine learning application: data pipeline, a model behind an API, automated tests, continuous integration, and deployment; record seeds and library versions as described in the [PyTorch notes on reproducibility](https://docs.pytorch.org/docs/stable/notes/randomness.html)
- The short [Kaggle Learn](https://www.kaggle.com/learn) courses **[free]** and one beginner Kaggle competition

## Stage 4: Advanced core, ML track

*Real analysis, convex optimization, operating systems, networking, complexity*

You build the mathematical maturity needed to read machine learning theory, and you round out the systems knowledge expected of a computer science graduate. The official prerequisites of Stanford CS229 are only multivariable calculus, linear algebra, probability, and Python, so you can start CS229 (Stage 5a) during this stage. Finish real analysis and convex optimization before the theory in Stage 5b, though.

**Prerequisites:** Stage 3, including Axler, *Linear Algebra Done Right*, as proof practice before real analysis. **Estimate:** 480 to 620 hours (6 to 11 months).

**Math topics**

- Real analysis: real numbers, sequences and series, continuity, rigorous derivatives and integrals, uniform convergence, metric spaces and their basic topology, Taylor series with remainder
- Convex optimization: convex sets and functions, Lagrange duality, the KKT conditions, gradient methods and Newton's method, convergence analysis

**Math sources**

- ★ [MIT 18.100A Real Analysis](https://ocw.mit.edu/courses/18-100a-real-analysis-fall-2020) (Casey Rodriguez) **[free]**: complete videos and lecture notes. Companion book: Abbott, *Understanding Analysis* **[paid]**; free alternative: Lebl, *Basic Analysis*.
- ★ Boyd & Vandenberghe, [Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/) **[free]**, chapters 2 to 5 and 9, with the [Stanford EE364A](https://see.stanford.edu/Course/EE364A) lecture videos **[free]**.
- Optional, beyond what ML needs: Judson, *Abstract Algebra: Theory and Applications* **[free]**; chapters 5 and 6 of *Fundamentals of Numerical Computation* (interpolation, numerical integration, numerical ODEs).

**Programming topics**

- Operating systems: processes, threads, scheduling, virtual memory, file systems
- Concurrency: locks, race conditions, deadlock (relevant for data loaders and distributed training)
- Core computer networking: protocol layers, TCP/IP, HTTP, DNS
- Basic security: memory vulnerabilities, injection, authentication
- Complexity theory: reductions, the classes P and NP, NP-complete problems
- Ethics and fairness in machine learning: biased data, fairness metrics, privacy

**Programming sources**

- ★ Arpaci-Dusseau, [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/) **[free]**, the parts on virtualization and concurrency.
- ★ Kurose & Ross, *Computer Networking: A Top-Down Approach* **[paid]**, chapters 1 to 4. Free alternative: Peterson & Davie, *Computer Networks: A Systems Approach*.
- ★ Complexity: the chapter on NP-hardness in Jeff Erickson, *Algorithms* **[free online]**. The full course [MIT 18.404J Theory of Computation](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/pages/syllabus) is optional.
- ★ Barocas, Hardt & Narayanan, [Fairness and Machine Learning](https://fairmlbook.org/) **[free]**.
- Basic security: the attack lab of CS:APP; extra practice at pwn.college **[free]** is optional.
- Optional, beyond what ML needs: Robert Nystrom, *Crafting Interpreters* **[free online]**, especially if machine learning compilers interest you.

**Practice and small projects**

- SGD, momentum, and Adam from scratch, compared on a few test functions
- After the SVM material in CS229 (or the classification chapter in Boyd & Vandenberghe), the dual form of the SVM solved as a convex optimization problem and compared with scikit-learn
- A simple inference server for the model from your Stage 3 project that handles many requests at once
- One contribution to an open source project in the machine learning ecosystem, such as a small bug fix or documentation

## Stage 5: Late bachelor's and early master's, machine learning

Work through package 5a (late bachelor's level), then 5b (early master's level), and get used to reading research papers from the start. Other directions are listed briefly at the end.

**Prerequisites:** Stage 3 for package 5a; real analysis and convex optimization (Stage 4) for the theory in package 5b. **Estimate:** 800 to 1,150 hours (11 to 20 months).

### 5a. The core of machine learning

- ★ First, [Stanford CS229 Machine Learning](https://cs229.stanford.edu/) (videos from earlier years are public), with its lecture notes and problem sets.
- ★ Second, Murphy, [Probabilistic Machine Learning: An Introduction](https://probml.github.io/pml-book/book1.html) (MIT Press, 2022) **[free draft]**, selected chapters, with Colab notebooks by the author.
- ★ Third, deep learning: Prince, *Understanding Deep Learning* (MIT Press, 2023) **[free PDF from the author]**, which has chapters on transformers and diffusion models. For PyTorch practice, use [Dive into Deep Learning](https://d2l.ai/) **[free]** and the official PyTorch tutorials. Alternative main book: Bishop & Bishop, *Deep Learning: Foundations and Concepts* (Springer, 2024), with a [free online version](https://www.bishopbook.com/).
- Evaluation methodology: data leakage, fair baselines, variation between seeds, and significance tests.
- Reading papers: use the three-pass method from S. Keshav, *How to Read a Paper*, and read one paper per week from arXiv or OpenReview.
- Compute: free GPUs with weekly quotas on Google Colab and Kaggle Notebooks are enough for this stage.
- Optional: [fast.ai](https://course.fast.ai/) **[free]** for a practice-first approach; Kaggle competitions as applied practice.

### 5b. Going deeper

- ★ One application area: [Stanford CS231n](https://cs231n.stanford.edu/) (computer vision) or [Stanford CS224n](https://web.stanford.edu/class/cs224n/) (natural language processing; the 2024 videos are free on YouTube).
- ★ One theory track or advanced option:
  - Learning theory: Shalev-Shwartz & Ben-David, [Understanding Machine Learning](https://cs.huji.ac.il/~shais/UnderstandingMachineLearning/) **[free for personal use]**. Its preface names analysis as a prerequisite.
  - Reinforcement learning: Sutton & Barto, [Reinforcement Learning: An Introduction](http://incompleteideas.net/book/the-book-2nd.html), 2nd edition **[free]**.
  - Advanced probabilistic ML: Murphy, [Probabilistic Machine Learning: Advanced Topics](https://probml.github.io/pml-book/book2) **[free draft]**.
- Further options: Bubeck, [Convex Optimization: Algorithms and Complexity](https://arxiv.org/abs/1405.4980v1) **[free]** for first-order methods; [Stanford CS336 Language Modeling from Scratch](https://cs336.stanford.edu/spring2025), which needs paid compute; CMU 10-414 Deep Learning Systems.
- References rather than main books: Goodfellow, Bengio & Courville, *Deep Learning* (2016, before transformers and diffusion models); Bishop, *Pattern Recognition and Machine Learning* (2006); Hastie et al., *The Elements of Statistical Learning*.

### Other directions (optional)

- **Systems:** MIT 6.5840 (the Raft labs); Kleppmann & Riccomini, *Designing Data-Intensive Applications*, 2nd edition (2026); Cooper & Torczon, *Engineering a Compiler*; Kleinberg & Tardos, *Algorithm Design*; Pierce et al., *Software Foundations*.
- **Pure mathematics:** Axler, *Measure, Integration & Real Analysis* **[free, open access]**; Stein & Shakarchi, *Complex Analysis*; Munkres, *Topology*; Rosenthal or Williams before Durrett, *Probability: Theory and Examples*; Kreyszig, *Introductory Functional Analysis with Applications*.
- **Scientific computing, cryptography, and information theory:** Trefethen & Bau, *Numerical Linear Algebra*; Boneh & Shoup, *A Graduate Course in Applied Cryptography*; MacKay, *Information Theory, Inference, and Learning Algorithms*.

**Practice and projects**

- One machine learning paper reproduced from scratch, with a written report that compares your results with the originals over several seeds
- One project in your application area (vision or language) on a free GPU
- A technical article or short paper on a topic you studied in depth
- Contributions to an open source machine learning library

## Where math and programming meet

Every math topic in this roadmap has a direct counterpart in computer science and machine learning. Learn the math in bold before, or at the latest together with, what it is used in.

- **Logic and proofs (Stage 1):** correctness of algorithms, loop invariants, learning theory. *Example: proving that binary search always stops with the right answer.*
- **Discrete math (Stages 1 and 2):** algorithms, data structures, complexity analysis. *Example: graphs for road maps, recurrences for the running time of merge sort.*
- **Linear algebra (Stage 2):** almost every machine learning model, graphics, search engines. *Example: data as matrices, PageRank.*
- **Numerical linear algebra (Stage 3):** numerically stable training, dimensionality reduction. *Example: least squares with QR, PCA with SVD.*
- **Multivariable and matrix calculus (Stages 2 and 3):** backpropagation, automatic differentiation. *Example: deriving the gradient of a neural network layer, building micrograd.*
- **Probability and statistics (Stage 3):** probabilistic models, model evaluation, A/B testing. *Example: Naive Bayes, logistic regression as MLE.*
- **Information theory (Stage 3):** loss functions, generative models. *Example: cross-entropy in classification, KL divergence in VAEs.*
- **Optimization (Stages 3 and 4):** training models. *Example: SGD, momentum, Adam, the dual form of the SVM.*
- **Real analysis (Stage 4):** learning theory, convergence proofs. *Example: convergence analysis of gradient descent.*
- **Complexity theory (Stage 4):** the limits of computation. *Example: recognizing an NP-complete problem.*
- **Number theory and abstract algebra (optional):** cryptography, error-correcting codes. *Example: RSA, Reed-Solomon codes.*

The minimum order toward a serious machine learning course is linear algebra, multivariable and matrix calculus, probability and statistics, then introductory optimization. Chapters 5 to 7 of *Mathematics for Machine Learning* in Stage 3 form the bridge between that material and CS229.

## Reading list on one page

**Stage 0**

- **Math:** OpenStax, *Precalculus 2e*
- **Coding and ML:** Harvard CS50P; The Missing Semester (shell and Git)

**Stage 1**

- **Math:** Hammack, *Book of Proof*; Lehman, Leighton & Meyer, *Mathematics for Computer Science* Parts I and II
- **Coding and ML:** CS50x; DeNero, *Composing Programs*

**Stage 2**

- **Math:** MIT 18.01 and 18.02 with OpenStax *Calculus* Vol. 1 to 3; MCS Parts III to V; Strang, *Introduction to Linear Algebra*; Axler, *Linear Algebra Done Right*
- **Coding and ML:** MIT 6.006 with Skiena (or CLRS); Gustedt, *Modern C*

**Stage 3**

- **Math:** Blitzstein & Hwang, *Introduction to Probability*; MIT 18.650 with Wasserman; Driscoll & Braun, *Fundamentals of Numerical Computation* ch. 1 to 4; MIT 18.S096 Matrix Calculus; *Mathematics for Machine Learning* ch. 5 to 7; *ISL*
- **Coding and ML:** VanderPlas, *Python Data Science Handbook*; McKinney, *Python for Data Analysis*; selected chapters of *CS:APP*; CS50 SQL; MIT 6.031 with Ousterhout; Karpathy, *Zero to Hero*

**Stage 4**

- **Math:** MIT 18.100A with Abbott; Boyd & Vandenberghe, *Convex Optimization* with EE364A
- **Coding and ML:** *OSTEP*; Kurose & Ross ch. 1 to 4; Erickson, *Algorithms* (NP-hardness); Barocas, Hardt & Narayanan, *Fairness and Machine Learning*

**Stage 5**

- **Math:** Shalev-Shwartz & Ben-David, *Understanding Machine Learning* (theory track)
- **Coding and ML:** Stanford CS229; Murphy, *Probabilistic Machine Learning*; Prince, *Understanding Deep Learning*; *Dive into Deep Learning*; CS231n or CS224n; Sutton & Barto (optional)

For comparison, [Teach Yourself Computer Science](https://teachyourselfcs.com/) lists nine core subjects with one book and one video course each, and the Open Source Society University (OSSU) keeps a more detailed computer science curriculum on GitHub. For more resources per coding topic, see the [resource lists](resources/README.md) in this repository.
