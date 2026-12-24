# Practice quiz: Math Stage 0

[← Math Stage 0](../../math/stage-0/README.md) · [Home](../../README.md)

145 questions on the 14 chapters of [Math Stage 0](../../math/stage-0/README.md), from easy to challenging. Every question has a worked explanation, and a mixed review draws 20 questions from all chapters.

## How to open the quiz

The quiz is a web page, and GitHub shows the code of a web page instead of running it. So download it first:

1. Open [index.html](index.html).
2. Tap the **download** button (an arrow pointing down into a tray). On a phone it may be inside the **⋯** menu.
3. Open the downloaded file in your browser, for example Chrome.

You need an internet connection when you open it, because the math font (KaTeX) loads from the web. Your best scores stay in your own browser.

> [!TIP]
> Prefer to stay on GitHub? Chapters 1 to 14 of Math Stage 0 each have 14 exercises with answers you can tap open, and [Chapter 15](../../math/stage-0/15-mixed-review-chapters-1-to-14.md) mixes problems from all chapters.

<details>
<summary>For contributors: changing the questions</summary>

- `bank.py` holds the questions, each with a hand-written answer and a computed one.
- `build.py` checks every answer with SymPy, then writes `questions.json` and `index.html` from `template.html`.
- `test_page.py` runs the page's own script and answers every question once right and once wrong.

```bash
python3 -m pip install sympy mini-racer
python3 build.py
python3 test_page.py
```

</details>
