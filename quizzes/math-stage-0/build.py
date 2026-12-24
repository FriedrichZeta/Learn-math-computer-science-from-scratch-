# Checks every answer in bank.py against a value computed by the program,
# then writes questions.json and index.html (from template.html).
# Run: python3 -I build.py   (from any folder)
import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

import sympy as sp

DIR = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(DIR))
import bank  # noqa: E402

TITLES = {
    1: 'Numbers and arithmetic', 2: 'Fractions and decimals',
    3: 'Percentages and ratios', 4: 'Exponents, roots, and scientific notation',
    5: 'Basic algebra and linear equations', 6: 'Linear inequalities and absolute value',
    7: 'Quadratic equations and inequalities', 8: 'Systems of linear equations',
    9: 'Polynomials', 10: 'Functions and graphs', 11: 'Exponential and logarithmic functions',
    12: 'Trigonometry', 13: 'Sequences and series', 14: 'Introduction to vectors',
}
ORDER = {'easy': 0, 'medium': 1, 'challenging': 2}
# Units a reader may type after the number. template.html uses the same list.
UNITS = ('%|percent|km|kilometers?|cm|centimeters?|m|meters?|kg|kilograms?|g|grams?|'
         's|seconds?|days?|years?|bus|buses|books?|bags?')


def to_sympy(v):
    if isinstance(v, Fraction):
        return sp.Rational(v.numerator, v.denominator)
    return sp.sympify(v)


def same(p, q):
    p = tuple(p) if isinstance(p, sp.Tuple) else p
    q = tuple(q) if isinstance(q, sp.Tuple) else q
    if isinstance(p, (tuple, list)) or isinstance(q, (tuple, list)):
        return (isinstance(p, (tuple, list)) and isinstance(q, (tuple, list))
                and len(p) == len(q) and all(same(i, j) for i, j in zip(p, q)))
    if isinstance(p, (bool, str)) or isinstance(q, (bool, str)):
        return type(p) is type(q) and p == q
    p, q = to_sympy(p), to_sympy(q)
    if isinstance(p, sp.Set) or isinstance(q, sp.Set):
        return (isinstance(p, sp.Set) and isinstance(q, sp.Set)
                and p.symmetric_difference(q) == sp.EmptySet)
    return sp.simplify(p - q) == 0


def read_number(s):
    """Reads one number: 19000, 19,000, 2.5, .5, -3. Returns None if it is not a number.

    English style comes first. A comma or point that cannot be English style
    (2,5 or 6.050.000 or 1.234,5) is read as a decimal comma or thousands point.
    The function readNumber in template.html follows the same rules.
    """
    s = re.sub(r'\s', '', s)
    if re.fullmatch(r'[-+]?[1-9][0-9]{0,2}(,[0-9]{3})+(\.[0-9]*)?', s):
        s = s.replace(',', '')
    elif re.fullmatch(r'[-+]?[1-9][0-9]{0,2}(\.[0-9]{3})+,[0-9]*', s):
        s = s.replace('.', '').replace(',', '.')
    elif re.fullmatch(r'[-+]?[1-9][0-9]{0,2}(\.[0-9]{3}){2,}', s):
        s = s.replace('.', '')
    elif re.fullmatch(r'[-+]?([0-9]+,([0-9]{0,2}|[0-9]{4,})|0*,[0-9]+)', s):
        s = s.replace(',', '.')
    if not re.fullmatch(r'[-+]?([0-9]+(\.[0-9]*)?|\.[0-9]+)', s):
        return None
    return Fraction(s.rstrip('.'))


def read_answer(s):
    """Reads an answer the way the page does: 19,000 or Rp 19,000, -1/2, 1 5/6, 25%."""
    s = re.sub(r'[\u2212\u2013]', '-', str(s).strip())
    s = re.sub(r'^([-+]?)\s*rp\.?\s*', r'\1', s, flags=re.I)
    s = re.sub(r'\s*(' + UNITS + r')$', '', s, flags=re.I).strip()
    m = re.fullmatch(r'(-?)([0-9]+)\s+([0-9]+)\s*/\s*([0-9]+)', s)
    if m:
        if int(m[4]) == 0:
            return None
        v = int(m[2]) + Fraction(int(m[3]), int(m[4]))
        return -v if m[1] else v
    m = re.fullmatch(r'(.+?)\s*/\s*(.+)', s)
    if m:
        p, d = read_number(m[1]), read_number(m[2])
        return p / d if p is not None and d else None
    return read_number(s)


def tidy(s):
    s = s.replace('$', '').replace('{,}', ',').replace(r'\dfrac', r'\frac')
    s = s.replace(r'\,', '').replace(r'\ ', '')
    return re.sub(r'\s+', '', s)


def check(q, i):
    label = f"chapter {q['chapter']} question {i} ({q['question'][:50]})"
    text = tidy(' '.join(q['explanation']))
    out = {k: q[k] for k in ('chapter', 'level', 'type', 'question', 'explanation')}
    n = 0
    if q['type'] == 'numeric':
        key = read_answer(q['answer'])
        assert key is not None, f'{label}: cannot read the answer {q["answer"]}'
        computed = to_sympy(q['computed'])
        if q['places'] is not None:
            d = q['places']
            exact = Decimal(str(sp.N(computed, 40)))
            rounded = exact.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
            assert Fraction(rounded) == key, f'{label}: answer {key} != {rounded}'
            # make sure the next digits are not right at the rounding boundary
            rest = abs(exact - rounded) / Decimal(1).scaleb(-d)
            assert rest < Decimal('0.45'), f'{label}: too close to the rounding boundary'
            out['tolerance'] = 0.6 * 10 ** (-d)
        else:
            assert computed.is_rational, f'{label}: computed value is not rational: {computed}'
            assert Fraction(int(computed.p), int(computed.q)) == key, f'{label}: answer {key} != computed {computed}'
            out['tolerance'] = 0
        n += 1
        shown = tidy(q['display'] or q['answer'])
        assert shown in text, f'{label}: the answer "{shown}" does not appear in the explanation'
        n += 1
        out.update(value=float(key), answer=q['answer'], display=q['display'] or q['answer'],
                   unit=q['unit'], hint=q['hint'])
    else:
        choices = q['choices']
        values = q['values'] if q['values'] is not None else [read_answer(p.strip('$')) for p in choices]
        assert len(values) == len(choices) >= 3, f'{label}: number of choices'
        assert len(set(choices)) == len(choices), f'{label}: two choices are identical'
        for j, value in enumerate(values):
            if j == q['correct']:
                assert same(value, q['computed']), f'{label}: correct choice {choices[j]} != computed {q["computed"]}'
            else:
                assert not same(value, q['computed']), f'{label}: distractor {choices[j]} is also correct'
            n += 1
        assert tidy(choices[q['correct']]) in text, f'{label}: the correct choice does not appear in the explanation'
        n += 1
        out.update(choices=choices, correct=q['correct'])
    return out, n


def main():
    total, questions = 0, []
    per_chapter = {}
    for q in bank.QUESTIONS:
        per_chapter[q['chapter']] = per_chapter.get(q['chapter'], 0) + 1
        o, n = check(q, per_chapter[q['chapter']])
        total += n
        questions.append(o)
    assert sorted(per_chapter) == list(range(1, 15)), 'all chapters 1 to 14 must be present'
    for ch, c in per_chapter.items():
        levels = [q['level'] for q in questions if q['chapter'] == ch]
        assert c >= 10 and all(t in levels for t in ORDER), f'chapter {ch}: too few questions or levels'
    questions.sort(key=lambda q: (q['chapter'], ORDER[q['level']]))
    for ch in per_chapter:
        number = 0
        for q in questions:
            if q['chapter'] == ch:
                number += 1
                q['id'] = f'ch{ch:02d}-{number:02d}'
    data = {'titles': TITLES, 'questions': questions}
    js = json.dumps(data, ensure_ascii=False)
    (DIR / 'questions.json').write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    template = (DIR / 'template.html').read_text(encoding='utf-8')
    assert template.count('/*DATA*/') == 1
    html = template.replace('/*DATA*/', 'const DATA = ' + js.replace('</', '<\\/') + ';')
    (DIR / 'index.html').write_text(html, encoding='utf-8')
    print(f'OK: {len(questions)} questions, {total} checks, {sum(q["type"] == "choice" for q in questions)} multiple choice')
    for ch in sorted(per_chapter):
        print(f'  chapter {ch:2d}: {per_chapter[ch]} questions')


if __name__ == '__main__':
    main()
