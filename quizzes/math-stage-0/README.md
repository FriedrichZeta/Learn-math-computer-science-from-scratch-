# Practice quiz: Math Stage 0

An interactive quiz with 145 questions on the 14 chapters of [Math Stage 0](../../math/stage-0/README.md), from easy to challenging. Every question has a worked explanation, and there is a mixed review that draws 20 questions from all chapters. Your best scores stay in your own browser.

## How to open it

Download [index.html](index.html) (open the file on GitHub, then use the download button) and open it in a browser. It needs an internet connection the first time, because the math font (KaTeX) loads from a CDN.

## Changing the questions

- `bank.py` holds the questions, each with a hand-written answer and a computed one.
- `build.py` checks every answer with SymPy, then writes `questions.json` and `index.html` from `template.html`.
- `test_page.py` runs the page's own script and answers every question once right and once wrong.

```bash
python3 -m pip install sympy mini-racer
python3 build.py
python3 test_page.py
```
