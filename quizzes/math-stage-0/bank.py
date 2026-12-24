# Question bank for the Stage 0 practice quiz (Chapters 1 to 14).
# Every question carries a hand-written answer AND a value computed by the program.
# build.py makes sure the two agree before it writes questions.json.
from fractions import Fraction as F
import math
import sympy as sp

x, y, a, b, t, u, v = sp.symbols('x y a b t u v')
oo = sp.oo
R = sp.Rational
S = sp.sqrt

QUESTIONS = []


def numeric(chapter, level, question, answer, computed, explanation, display=None,
            places=None, unit=None, hint=None):
    QUESTIONS.append(dict(chapter=chapter, level=level, type='numeric', question=question,
                          answer=answer, computed=computed, explanation=explanation,
                          display=display, places=places, unit=unit, hint=hint))


def choice(chapter, level, question, choices, correct, computed, explanation, values=None):
    QUESTIONS.append(dict(chapter=chapter, level=level, type='choice', question=question,
                          choices=choices, correct=correct, computed=computed,
                          values=values, explanation=explanation))


def solution_set(relation):
    """Solution set of an inequality or equation over the real numbers."""
    return sp.solveset(relation, x, domain=sp.S.Reals)


def system_kind(eqs, variables):
    sol = sp.linsolve(eqs, variables)
    if sol == sp.EmptySet:
        return 'none'
    (s,) = tuple(sol)
    return 'infinite' if any(e.free_symbols for e in s) else 'one'


def equation_kind(eq):
    s = solution_set(eq)
    if s == sp.EmptySet:
        return 'none'
    if s == sp.S.Reals:
        return 'infinite'
    return 'one'


FRACTION_HINT = 'Write a fraction, for example 3/4, or a whole number.'

# ---------------------------------------------------------------- Chapter 1
C = 1
numeric(C, 'easy', r'Compute $-9 + 4 - (-6)$.', '1', -9 + 4 - (-6), [
    r'Work from the left: $-9 + 4 = -5$.',
    r'Subtracting a negative number is the same as adding its opposite: $-(-6) = +6$.',
    r'$-5 + 6 = 1$. The answer is $1$.'])
choice(C, 'easy', 'Which of these is a prime number?',
       ['51', '57', '59', '63'], 2, True, [
    r'$51 = 3 \times 17$, $57 = 3 \times 19$, and $63 = 7 \times 9$, so none of these three is prime.',
    r'For 59, it is enough to try prime divisors up to 7, because $8 \times 8 = 64$ is already more than 59.',
    r'59 is not divisible by 2, 3, 5, or 7. So the prime number is 59.'],
       values=[sp.isprime(n) for n in (51, 57, 59, 63)])
numeric(C, 'easy', r'Compute $(-6) \times 7 \div (-3)$.', '14', F(-6 * 7, -3), [
    r'Multiply and divide from left to right: $(-6) \times 7 = -42$ (different signs, negative result).',
    r'$-42 \div (-3) = 14$ (same signs, positive result). The answer is $14$.'])
numeric(C, 'medium', r'Compute $20 - 6 \times (5 - 9) \div 3$.', '28',
        20 - F(6 * (5 - 9), 3), [
    r'Parentheses first: $5 - 9 = -4$.',
    r'Multiply and divide from the left: $6 \times (-4) = -24$, then $-24 \div 3 = -8$.',
    r'Finally, $20 - (-8) = 20 + 8 = 28$. The answer is $28$.'])
numeric(C, 'medium', 'Find the GCD of 72 and 96.', '24', math.gcd(72, 96), [
    r'Prime factorizations: $72 = 2 \times 2 \times 2 \times 3 \times 3$ and $96 = 2 \times 2 \times 2 \times 2 \times 2 \times 3$.',
    r'The factors they share are three 2s and one 3.',
    r'GCD $= 2 \times 2 \times 2 \times 3 = 24$.'])
choice(C, 'medium', 'Which of these is the prime factorization of 360?',
       [r'$2 \times 2 \times 2 \times 3 \times 3 \times 5$',
        r'$2 \times 2 \times 3 \times 3 \times 10$',
        r'$2 \times 2 \times 2 \times 3 \times 5 \times 5$',
        r'$2 \times 3 \times 3 \times 4 \times 5$'], 0, True, [
    r'A prime factorization must meet two conditions: the product is 360, and every factor is a prime number.',
    r'The choices that contain 10 and 4 do equal 360, but 10 and 4 are not prime.',
    r'$2 \times 2 \times 2 \times 3 \times 5 \times 5 = 600$, not 360.',
    r'Factor tree: $360 = 2 \times 180 = 2 \times 2 \times 90 = 2 \times 2 \times 2 \times 45 = 2 \times 2 \times 2 \times 3 \times 3 \times 5$.'],
       values=[math.prod(p) == 360 and all(sp.isprime(q) for q in p) for p in
               ((2, 2, 2, 3, 3, 5), (2, 2, 3, 3, 10), (2, 2, 2, 3, 5, 5), (2, 3, 3, 4, 5))])
numeric(C, 'medium', r'What is the remainder when 257 is divided by 9? (In Python this is written `257 % 9`.)', '5',
        257 % 9, [
    r'Find the largest multiple of 9 that does not exceed 257: $9 \times 28 = 252$.',
    r'Remainder $= 257 - 252 = 5$. So $257 = 9 \times 28 + 5$, and the remainder is $5$.'])
numeric(C, 'challenging', 'Light A blinks every 12 seconds, light B every 18 seconds, and light C every 20 seconds. All three blink together at exactly 8:00. After how many seconds do all three blink together again?',
        '180', math.lcm(12, 18, 20), [
    r'We need the LCM of 12, 18, and 20.',
    r'$12 = 2 \times 2 \times 3$, $18 = 2 \times 3 \times 3$, $20 = 2 \times 2 \times 5$.',
    r'Take each factor as many times as it appears in the number that has the most of it: $2 \times 2 \times 3 \times 3 \times 5 = 180$.',
    r'So it happens after $180$ seconds (3 minutes).'], unit='seconds')
numeric(C, 'challenging', 'A field trip has 230 participants. One bus holds at most 45 people. What is the smallest number of buses needed?',
        '6', -(-230 // 45), [
    r'$230 \div 45 = 5$ remainder $5$, because $45 \times 5 = 225$.',
    r'Five buses hold only 225 people, so the 5 people left over need one more bus.',
    r'Buses needed $= 5 + 1 = 6$.'], unit='buses')
numeric(C, 'challenging', 'Mr. Budi has 84 oranges and 126 snake fruits. All the fruit is put into bags so that every bag has the same number of oranges and the same number of snake fruits, with nothing left over. What is the largest number of bags that can be made?',
        '42', math.gcd(84, 126), [
    r'The number of bags must divide both 84 and 126 evenly, and we want the largest such number. So we need the GCD.',
    r'$84 = 2 \times 2 \times 3 \times 7$ and $126 = 2 \times 3 \times 3 \times 7$.',
    r'GCD $= 2 \times 3 \times 7 = 42$. Each bag holds 2 oranges and 3 snake fruits.'], unit='bags')

# ---------------------------------------------------------------- Chapter 2
C = 2
choice(C, 'easy', r'Which fraction is equivalent to $\frac{20}{32}$?',
       [r'$\frac{5}{8}$', r'$\frac{2}{3}$', r'$\frac{4}{7}$', r'$\frac{5}{9}$'], 0, F(20, 32), [
    r'The GCD of 20 and 32 is 4.',
    r'Divide the numerator and the denominator by 4: $\frac{20 \div 4}{32 \div 4} = \frac{5}{8}$.'],
       values=[F(5, 8), F(2, 3), F(4, 7), F(5, 9)])
numeric(C, 'easy', r'Compute $\frac{2}{5} + \frac{1}{4}$.', '13/20', F(2, 5) + F(1, 4), [
    r'The LCM of 5 and 4 is 20, so use 20 as the common denominator.',
    r'$\frac{2}{5} = \frac{8}{20}$ and $\frac{1}{4} = \frac{5}{20}$.',
    r'$\frac{8}{20} + \frac{5}{20} = \frac{13}{20}$.'], display=r'\frac{13}{20}', hint=FRACTION_HINT)
numeric(C, 'easy', r'Compute $\frac{3}{4} \times \frac{8}{9}$ and simplify.', '2/3',
        F(3, 4) * F(8, 9), [
    r'Multiply numerator by numerator and denominator by denominator: $\frac{3 \times 8}{4 \times 9} = \frac{24}{36}$.',
    r'The GCD of 24 and 36 is 12, so $\frac{24}{36} = \frac{2}{3}$.'],
        display=r'\frac{2}{3}', hint=FRACTION_HINT)
numeric(C, 'medium', r'Compute $\frac{5}{6} \div \frac{10}{9}$.', '3/4', F(5, 6) / F(10, 9), [
    r'Dividing is the same as multiplying by the reciprocal: $\frac{5}{6} \times \frac{9}{10}$.',
    r'$= \frac{45}{60}$.',
    r'The GCD of 45 and 60 is 15, so the result is $\frac{3}{4}$.'],
        display=r'\frac{3}{4}', hint=FRACTION_HINT)
numeric(C, 'medium', r'Compute $3\tfrac{1}{2} - 1\tfrac{2}{3}$.', '11/6', F(7, 2) - F(5, 3), [
    r'Change to improper fractions: $3\tfrac{1}{2} = \frac{7}{2}$ and $1\tfrac{2}{3} = \frac{5}{3}$.',
    r'Use 6 as the common denominator: $\frac{21}{6} - \frac{10}{6} = \frac{11}{6}$.',
    r'As a mixed number, $\frac{11}{6} = 1\tfrac{5}{6}$.'],
        display=r'\frac{11}{6}', hint='Write a fraction (for example 7/4) or a mixed number (for example 1 3/4).')
choice(C, 'medium', r'Put $\frac{2}{3}$, $\frac{5}{8}$, and $\frac{7}{12}$ in order from smallest to largest.',
       [r'$\frac{7}{12} < \frac{5}{8} < \frac{2}{3}$',
        r'$\frac{2}{3} < \frac{5}{8} < \frac{7}{12}$',
        r'$\frac{5}{8} < \frac{7}{12} < \frac{2}{3}$',
        r'$\frac{7}{12} < \frac{2}{3} < \frac{5}{8}$'], 0,
       tuple(sorted([F(2, 3), F(5, 8), F(7, 12)])), [
    r'The LCM of 3, 8, and 12 is 24.',
    r'$\frac{2}{3} = \frac{16}{24}$, $\frac{5}{8} = \frac{15}{24}$, $\frac{7}{12} = \frac{14}{24}$.',
    r'Compare the numerators: $14 < 15 < 16$. So $\frac{7}{12} < \frac{5}{8} < \frac{2}{3}$.'],
       values=[(F(7, 12), F(5, 8), F(2, 3)), (F(2, 3), F(5, 8), F(7, 12)),
               (F(5, 8), F(7, 12), F(2, 3)), (F(7, 12), F(2, 3), F(5, 8))])
numeric(C, 'medium', r'Write $0.375$ as a fraction in simplest form.', '3/8', F('0.375'), [
    r'Three digits after the decimal point means thousandths: $0.375 = \frac{375}{1000}$.',
    r'The GCD of 375 and 1000 is 125.',
    r'$\frac{375 \div 125}{1000 \div 125} = \frac{3}{8}$.'], display=r'\frac{3}{8}', hint=FRACTION_HINT)
numeric(C, 'medium', r'Convert $\frac{5}{7}$ to a decimal, then round to two decimal places.', '0.71',
        sp.Rational(5, 7), [
    r'Divide 5 by 7: $5 \div 7 = 0.71428\ldots$',
    r'For two decimal places, look at the third digit after the decimal point, which is 4. Because it is less than 5, the second digit stays the same.',
    r'The result is $0.71$.'], places=2)
numeric(C, 'challenging', r'A water tank is $\frac{3}{4}$ full. Then $\frac{2}{5}$ of the water in the tank is used to water plants. What fraction of the tank is still full?',
        '9/20', F(3, 4) * (1 - F(2, 5)), [
    r'If $\frac{2}{5}$ of the water is used, what remains is $1 - \frac{2}{5} = \frac{3}{5}$ of the original amount of water.',
    r'Remaining $= \frac{3}{5} \times \frac{3}{4} = \frac{9}{20}$ of the tank.',
    r'Note: the answer is not $\frac{3}{4} - \frac{2}{5}$, because $\frac{2}{5}$ is a part of the water, not of the full tank.'],
        display=r'\frac{9}{20}', hint=FRACTION_HINT)
numeric(C, 'challenging', 'Ani buys 1.25 kg of shallots at Rp36,000 per kg and 0.75 kg of chili peppers at Rp48,000 per kg. Ani pays with one Rp100,000 note. How much change does Ani get?',
        '19,000', 100000 - F('1.25') * 36000 - F('0.75') * 48000, [
    r'Shallots: $1.25 \times 36{,}000 = 45{,}000$.',
    r'Chili peppers: $0.75 \times 48{,}000 = 36{,}000$.',
    r'The total is $45{,}000 + 36{,}000 = 81{,}000$, so the change is $100{,}000 - 81{,}000 = 19{,}000$ rupiah.'],
        unit='Rp')
numeric(C, 'challenging', r'Compute $\left(\frac{3}{4} - \frac{1}{3}\right) \div \frac{5}{8}$.', '2/3',
        (F(3, 4) - F(1, 3)) / F(5, 8), [
    r'Parentheses first: $\frac{3}{4} - \frac{1}{3} = \frac{9}{12} - \frac{4}{12} = \frac{5}{12}$.',
    r'Then $\frac{5}{12} \div \frac{5}{8} = \frac{5}{12} \times \frac{8}{5} = \frac{40}{60}$.',
    r'Simplify using the GCD, 20: the result is $\frac{2}{3}$.'], display=r'\frac{2}{3}', hint=FRACTION_HINT)

# ---------------------------------------------------------------- Chapter 3
C = 3
numeric(C, 'easy', 'What is 35% of 240?', '84', F(35, 100) * 240, [
    r'$35\% = \frac{35}{100} = 0.35$.',
    r'$0.35 \times 240 = 84$.'])
choice(C, 'easy', r'Write $\frac{3}{8}$ as a percentage.',
       [r'$37.5\%$', r'$38\%$', r'$3.8\%$', r'$26.7\%$'], 0, F(3, 8) * 100, [
    r'Multiply by 100%: $\frac{3}{8} \times 100\% = \frac{300}{8}\%$.',
    r'$300 \div 8 = 37.5$, so $\frac{3}{8} = 37.5\%$.'],
       values=[F('37.5'), 38, F('3.8'), F('26.7')])
numeric(C, 'easy', '18 is what percent of 72?', '25', F(18, 72) * 100, [
    r'Compare the part with the whole: $\frac{18}{72} = \frac{1}{4}$.',
    r'$\frac{1}{4} \times 100\% = 25\%$. The answer is $25$.'], unit='%')
numeric(C, 'medium', 'A pair of shoes priced at Rp320,000 has a 15% discount. What price do you pay?',
        '272,000', 320000 * (1 - F(15, 100)), [
    r'After a 15% discount, you pay $100\% - 15\% = 85\%$ of the original price.',
    r'$0.85 \times 320{,}000 = 272{,}000$ rupiah.'], unit='Rp')
numeric(C, 'medium', 'After a 25% discount, the price of a jacket is Rp135,000. What was the original price?',
        '180,000', F(135000) / (1 - F(25, 100)), [
    r'The Rp135,000 price is $75\%$ of the original price, so $0.75 \times \text{original} = 135{,}000$.',
    r'$\text{original} = 135{,}000 \div 0.75 = 180{,}000$ rupiah.',
    r'Check: $25\%$ of $180{,}000$ is $45{,}000$, and $180{,}000 - 45{,}000 = 135{,}000$.'], unit='Rp')
numeric(C, 'medium', "Dina's salary goes up from Rp4,000,000 to Rp4,600,000. What is the percentage increase?",
        '15', F(4600000 - 4000000, 4000000) * 100, [
    r'Size of the increase: $4{,}600{,}000 - 4{,}000{,}000 = 600{,}000$.',
    r'Compare it with the ORIGINAL value: $\frac{600{,}000}{4{,}000{,}000} = 0.15 = 15\%$. The answer is $15$.'],
        unit='%')
numeric(C, 'medium', 'Rp3,500,000 is saved at 4% simple interest per year. What is the total interest after 5 years?',
        '700,000', 3500000 * F(4, 100) * 5, [
    r'Interest for one year: $4\% \times 3{,}500{,}000 = 140{,}000$.',
    r'Simple interest is the same every year, so for 5 years: $5 \times 140{,}000 = 700{,}000$ rupiah.'],
        unit='Rp')
choice(C, 'challenging', 'The price of an item is raised by 25%, then the new price is lowered by 20%. Compared with the original price, the final price is...',
       ['the same as the original price', 'up 5%', 'down 5%', 'down 1%'], 0, F(5, 4) * F(4, 5), [
    r'Up 25% means multiplying by $1.25$. Down 20% means multiplying by $0.8$.',
    r'Combined factor: $1.25 \times 0.8 = 1$, which is $100\%$ of the original price.',
    r'So the final price is the same as the original price. You cannot simply add or subtract the percentages, because the 20% decrease is taken from the price that has already gone up.'],
       values=[1, F(105, 100), F(95, 100), F(99, 100)])
numeric(C, 'challenging', 'Eight workers can finish painting a building in 12 days. If there are 6 workers, all working at the same speed, in how many days is the job finished?',
        '16', F(8 * 12, 6), [
    r'Fewer workers means more days: this is an inverse proportion, so the product stays constant.',
    r'Total work $= 8 \times 12 = 96$ worker-days.',
    r'With 6 workers: $96 \div 6 = 16$ days.'], unit='days')
numeric(C, 'challenging', 'A map has a scale of 1 : 400,000. The distance between two cities on the map is 7.5 cm. What is the actual distance in kilometers?',
        '30', F('7.5') * 400000 / 100000, [
    r'Actual distance $= 7.5 \times 400{,}000 = 3{,}000{,}000$ cm.',
    r'$1$ km $= 100{,}000$ cm, so $3{,}000{,}000 \div 100{,}000 = 30$ km.'], unit='km')
numeric(C, 'challenging', "Rp1,500,000 is shared among Ayu, Bima, and Cici in the ratio 2 : 3 : 5. How much is Cici's share?",
        '750,000', F(5, 2 + 3 + 5) * 1500000, [
    r'Total number of parts in the ratio $= 2 + 3 + 5 = 10$.',
    r'One part $= 1{,}500{,}000 \div 10 = 150{,}000$.',
    r"Cici's share $= 5 \times 150{,}000 = 750{,}000$ rupiah."], unit='Rp')

# ---------------------------------------------------------------- Chapter 4
C = 4
numeric(C, 'easy', r'Compute $7^3 \times 7^2 \div 7^4$.', '7', F(7**3 * 7**2, 7**4), [
    r'Multiplying powers with the same base: add the exponents, $7^3 \times 7^2 = 7^{5}$.',
    r'Dividing powers with the same base: subtract the exponents, $7^5 \div 7^4 = 7^{1}$.',
    r'$7^1 = 7$.'])
choice(C, 'easy', r'What are the values of $(-3)^2$ and $-3^2$, in that order?',
       [r'$9$ and $-9$', r'$-9$ and $9$', r'$9$ and $9$', r'$-9$ and $-9$'], 0, ((-3)**2, -(3**2)), [
    r'$(-3)^2 = (-3) \times (-3) = 9$, because the parentheses make the negative sign part of what is squared.',
    r'$-3^2$ means $-(3^2) = -9$, because the exponent is applied before the negative sign.',
    r'So the values are $9$ and $-9$.'],
       values=[(9, -9), (-9, 9), (9, 9), (-9, -9)])
numeric(C, 'easy', r'Compute $5^0 + 4^{-1}$.', '5/4', F(1) + F(1, 4), [
    r'Any nonzero number raised to the power zero is 1, so $5^0 = 1$.',
    r'A negative exponent means the reciprocal: $4^{-1} = \frac{1}{4}$.',
    r'$1 + \frac{1}{4} = \frac{5}{4}$.'], display=r'\frac{5}{4}', hint=FRACTION_HINT)
numeric(C, 'medium', r'Compute $2 + 3 \times 2^3 - (-2)^2$.', '22', 2 + 3 * 2**3 - (-2)**2, [
    r'Exponents first: $2^3 = 8$ and $(-2)^2 = 4$.',
    r'Then multiply: $3 \times 8 = 24$.',
    r'Finally, add and subtract from the left: $2 + 24 - 4 = 22$.'])
choice(C, 'medium', r'The simplest form of $\sqrt{98}$ is...',
       [r'$7\sqrt{2}$', r'$2\sqrt{7}$', r'$4\sqrt{6}$', r'$9\sqrt{2}$'], 0, S(98), [
    r'Find the largest factor of 98 that is a perfect square: $98 = 49 \times 2$.',
    r'$\sqrt{98} = \sqrt{49} \times \sqrt{2} = 7\sqrt{2}$.'],
       values=[7 * S(2), 2 * S(7), 4 * S(6), 9 * S(2)])
numeric(C, 'medium', r'Compute $27^{2/3}$.', '9', sp.Integer(27)**R(2, 3), [
    r'$27^{2/3}$ means the cube root of 27, then squared.',
    r'$\sqrt[3]{27} = 3$, because $3 \times 3 \times 3 = 27$.',
    r'$3^2 = 9$.'])
choice(C, 'medium', r'Compute $\sqrt{20} + \sqrt{45}$.',
       [r'$5\sqrt{5}$', r'$\sqrt{65}$', r'$6\sqrt{5}$', r'$13\sqrt{5}$'], 0, S(20) + S(45), [
    r'$\sqrt{20} = \sqrt{4 \times 5} = 2\sqrt{5}$ and $\sqrt{45} = \sqrt{9 \times 5} = 3\sqrt{5}$.',
    r'These are like radicals ($\sqrt{5}$), so add the coefficients: $2\sqrt{5} + 3\sqrt{5} = 5\sqrt{5}$.',
    r'Remember, $\sqrt{20} + \sqrt{45}$ is not equal to $\sqrt{65}$.'],
       values=[5 * S(5), S(65), 6 * S(5), 13 * S(5)])
choice(C, 'medium', r'Simplify $\dfrac{(2a^3)^2}{4a^2}$ for $a \neq 0$.',
       [r'$a^4$', r'$a^3$', r'$2a^4$', r'$\frac{a^4}{2}$'], 0, (2 * a**3)**2 / (4 * a**2), [
    r'Power of a product: $(2a^3)^2 = 2^2 \times (a^3)^2 = 4a^6$.',
    r'Divide: $\frac{4a^6}{4a^2} = a^{6-2}$.',
    r'The result is $a^4$.'],
       values=[a**4, a**3, 2 * a**4, a**4 / 2])
choice(C, 'challenging', r'Rationalize the denominator of $\dfrac{15}{\sqrt{3}}$.',
       [r'$5\sqrt{3}$', r'$15\sqrt{3}$', r'$\frac{\sqrt{3}}{5}$', r'$3\sqrt{5}$'], 0, 15 / S(3), [
    r'Multiply the numerator and the denominator by $\sqrt{3}$: $\frac{15}{\sqrt{3}} \times \frac{\sqrt{3}}{\sqrt{3}} = \frac{15\sqrt{3}}{3}$.',
    r'Simplify: $\frac{15\sqrt{3}}{3} = 5\sqrt{3}$.'],
       values=[5 * S(3), 15 * S(3), S(3) / 5, 3 * S(5)])
choice(C, 'challenging', r'Compute $(4 \times 10^{-3}) \times (6 \times 10^{5})$ in scientific notation.',
       [r'$2.4 \times 10^{3}$', r'$2.4 \times 10^{2}$', r'$24 \times 10^{-15}$', r'$2.4 \times 10^{-2}$'], 0,
       F(4, 1000) * 6 * 10**5, [
    r'Multiply the leading numbers: $4 \times 6 = 24$. Multiply the powers of ten: $10^{-3} \times 10^{5} = 10^{2}$.',
    r'The result is $24 \times 10^{2}$. The leading number must be at least 1 and less than 10, so $24 = 2.4 \times 10$.',
    r'$2.4 \times 10 \times 10^{2} = 2.4 \times 10^{3}$, which is 2,400.'],
       values=[F('2.4') * 10**3, F('2.4') * 10**2, 24 * F(1, 10**15), F('2.4') / 100])
numeric(C, 'challenging', r'Compute $16^{3/4} \times 8^{-1/3}$.', '4',
        sp.Integer(16)**R(3, 4) * sp.Integer(8)**R(-1, 3), [
    r'$16^{3/4} = (\sqrt[4]{16})^3 = 2^3 = 8$.',
    r'$8^{-1/3} = \frac{1}{8^{1/3}} = \frac{1}{2}$.',
    r'$8 \times \frac{1}{2} = 4$.'])

# ---------------------------------------------------------------- Chapter 5
C = 5
choice(C, 'easy', r'Simplify $4x - 3 + 2x + 8$.',
       [r'$6x + 5$', r'$2x + 5$', r'$6x + 11$', r'$11x$'], 0, 4 * x - 3 + 2 * x + 8, [
    r'Group the like terms: $(4x + 2x) + (-3 + 8)$.',
    r'$4x + 2x = 6x$ and $-3 + 8 = 5$, so the result is $6x + 5$.'],
       values=[6 * x + 5, 2 * x + 5, 6 * x + 11, 11 * x])
numeric(C, 'easy', r'Find the value of $2a^2 - 3b$ for $a = -2$ and $b = 4$.', '-4',
        2 * (-2)**2 - 3 * 4, [
    r'Replace the variables with the numbers, using parentheses: $2(-2)^2 - 3(4)$.',
    r'Exponents first: $(-2)^2 = 4$, so $2 \times 4 - 3 \times 4 = 8 - 12$.',
    r'$8 - 12 = -4$.'])
numeric(C, 'easy', r'Solve $5x - 7 = 18$. What is the value of $x$?', '5', sp.solve(5 * x - 7 - 18, x)[0], [
    r'Add 7 to both sides: $5x = 25$.',
    r'Divide both sides by 5: $x = 5$.',
    r'Check: $5(5) - 7 = 18$. Correct.'])
numeric(C, 'medium', r'Solve $3(x - 2) = 2x + 5$.', '11', sp.solve(3 * (x - 2) - (2 * x + 5), x)[0], [
    r'Expand the parentheses: $3x - 6 = 2x + 5$.',
    r'Subtract $2x$ from both sides: $x - 6 = 5$.',
    r'Add 6: $x = 11$. Check: $3(9) = 27$ and $2(11) + 5 = 27$.'])
numeric(C, 'medium', r'Solve $\dfrac{x}{3} + \dfrac{x}{4} = 14$.', '24',
        sp.solve(x / 3 + x / 4 - 14, x)[0], [
    r'The LCM of 3 and 4 is 12. Multiply both sides by 12: $4x + 3x = 168$.',
    r'$7x = 168$, so $x = 24$.',
    r'Check: $\frac{24}{3} + \frac{24}{4} = 8 + 6 = 14$.'])
choice(C, 'medium', r'Factor $15x - 25$ by taking out the greatest common factor.',
       [r'$5(3x - 5)$', r'$5(3x + 5)$', r'$3(5x - 25)$', r'$5(x - 5)$'], 0, 15 * x - 25, [
    r'The GCD of 15 and 25 is 5.',
    r'$15x \div 5 = 3x$ and $25 \div 5 = 5$, so $15x - 25 = 5(3x - 5)$.',
    r'Check with the distributive property: $5 \times 3x - 5 \times 5 = 15x - 25$.'],
       values=[5 * (3 * x - 5), 5 * (3 * x + 5), 3 * (5 * x - 25), 5 * (x - 5)])
choice(C, 'medium', r'The equation $4(x - 2) + 3 = 4x - 5$ has...',
       ['exactly one solution', 'no solution', 'infinitely many solutions',
        'only the solution x = 0'], 2, equation_kind(sp.Eq(4 * (x - 2) + 3, 4 * x - 5)), [
    r'Simplify the left side: $4x - 8 + 3 = 4x - 5$.',
    r'The two sides are exactly the same, so this equation is true for any value of $x$.',
    r'That means the equation has infinitely many solutions. If you subtract $4x$, what remains is $-5 = -5$, which is always true.'],
       values=['one', 'none', 'infinite', 'one'])
numeric(C, 'challenging', 'A motorcycle taxi ride costs Rp8,000 plus Rp2,500 per kilometer. Rudi pays Rp33,000. How many kilometers long is the ride?',
        '10', sp.solve(8000 + 2500 * x - 33000, x)[0], [
    r'Let the distance be $x$ km. Then $8{,}000 + 2{,}500x = 33{,}000$.',
    r'Subtract 8,000: $2{,}500x = 25{,}000$.',
    r'Divide by 2,500: $x = 10$ km.'], unit='km')
choice(C, 'challenging', r'Rearrange the formula $v = u + at$ to make $t$ the subject.',
       [r'$t = \dfrac{v - u}{a}$', r'$t = \dfrac{v}{a} - u$', r'$t = a(v - u)$', r'$t = \dfrac{v + u}{a}$'], 0,
       sp.solve(sp.Eq(v, u + a * t), t)[0], [
    r'Move $u$: subtract $u$ from both sides, so $v - u = at$.',
    r'Divide both sides by $a$: $t = \dfrac{v - u}{a}$.'],
       values=[(v - u) / a, v / a - u, a * (v - u), (v + u) / a])
numeric(C, 'challenging', "A father is now 3 times as old as his child. In ten years, the father will be 2 times as old as the child. How old is the child now?",
        '10', sp.solve(3 * x + 10 - 2 * (x + 10), x)[0], [
    r"Let the child's age now be $x$, so the father's age is $3x$.",
    r'In ten years: $3x + 10 = 2(x + 10)$, that is, $3x + 10 = 2x + 20$.',
    r'$x = 10$. Check: the father is 30; in 10 years they will be 40 and 20, and $40 = 2 \times 20$.'], unit='years')

# ---------------------------------------------------------------- Chapter 6
C = 6
choice(C, 'easy', r'The solution set of $3x - 4 > 11$ is...',
       [r'$x > 5$', r'$x < 5$', r'$x > \frac{7}{3}$', r'$x \geq 5$'], 0, solution_set(3 * x - 4 > 11), [
    r'Add 4 to both sides: $3x > 15$.',
    r'Divide by 3 (positive, so the inequality sign stays the same): $x > 5$.'],
       values=[sp.Interval.open(5, oo), sp.Interval.open(-oo, 5), sp.Interval.open(R(7, 3), oo),
               sp.Interval(5, oo)])
choice(C, 'easy', r'The solution set of $-4x \leq 12$ is...',
       [r'$x \geq -3$', r'$x \leq -3$', r'$x \geq 3$', r'$x \leq 3$'], 0, solution_set(-4 * x <= 12), [
    r'Divide both sides by $-4$.',
    r'Dividing by a negative number flips the inequality sign: $\leq$ becomes $\geq$.',
    r'The result is $x \geq -3$. Check with $x = 0$: $0 \leq 12$ is true, and 0 is indeed $\geq -3$.'],
       values=[sp.Interval(-3, oo), sp.Interval(-oo, -3), sp.Interval(3, oo), sp.Interval(-oo, 3)])
numeric(C, 'easy', r'Compute $|-7| + |3 - 8|$.', '12', abs(-7) + abs(3 - 8), [
    r'$|-7| = 7$, because the distance from $-7$ to zero is 7.',
    r'$|3 - 8| = |-5| = 5$.',
    r'$7 + 5 = 12$.'])
choice(C, 'medium', r'The interval notation for $-2 < x \leq 5$ is...',
       [r'$(-2, 5]$', r'$[-2, 5)$', r'$[-2, 5]$', r'$(-2, 5)$'], 0, sp.Interval.Lopen(-2, 5), [
    r'The endpoint $-2$ is not included (the sign is $<$), so use a parenthesis $($.',
    r'The endpoint 5 is included (the sign is $\leq$), so use a square bracket $]$.',
    r'The result is $(-2, 5]$.'],
       values=[sp.Interval.Lopen(-2, 5), sp.Interval.Ropen(-2, 5), sp.Interval(-2, 5), sp.Interval.open(-2, 5)])
choice(C, 'medium', r'Solve $-3 \leq 2x + 1 < 9$.',
       [r'$[-2, 4)$', r'$(-2, 4]$', r'$[-1, 4.5)$', r'$[-2, 5)$'], 0,
       sp.Intersection(solution_set(2 * x + 1 >= -3), solution_set(2 * x + 1 < 9)), [
    r'Subtract 1 from all three parts: $-4 \leq 2x < 8$.',
    r'Divide all three parts by 2: $-2 \leq x < 4$.',
    r'In interval notation: $[-2, 4)$.'],
       values=[sp.Interval.Ropen(-2, 4), sp.Interval.Lopen(-2, 4), sp.Interval.Ropen(-1, R(9, 2)),
               sp.Interval.Ropen(-2, 5)])
choice(C, 'medium', r'Solve $|x - 5| = 3$.',
       [r'$x = 8$ or $x = 2$', r'$x = 8$ only', r'$x = -8$ or $x = -2$', r'$x = 2$ only'], 0,
       solution_set(sp.Eq(sp.Abs(x - 5), 3)), [
    r'This says that the distance from $x$ to 5 is 3, so there are two possibilities.',
    r'$x - 5 = 3$ gives $x = 8$, and $x - 5 = -3$ gives $x = 2$.',
    r'So $x = 8$ or $x = 2$.'],
       values=[sp.FiniteSet(8, 2), sp.FiniteSet(8), sp.FiniteSet(-8, -2), sp.FiniteSet(2)])
choice(C, 'medium', r'Solve $|x + 2| < 4$.',
       [r'$(-6, 2)$', r'$(-2, 6)$', r'$(-\infty, -6) \cup (2, \infty)$', r'$[-6, 2]$'], 0,
       solution_set(sp.Abs(x + 2) < 4), [
    r'$|x + 2| = |x - (-2)|$ is the distance from $x$ to $-2$. That distance is less than 4, so $-4 < x + 2 < 4$.',
    r'Subtract 2 from all three parts: $-6 < x < 2$.',
    r'In interval notation: $(-6, 2)$.'],
       values=[sp.Interval.open(-6, 2), sp.Interval.open(-2, 6),
               sp.Union(sp.Interval.open(-oo, -6), sp.Interval.open(2, oo)), sp.Interval(-6, 2)])
choice(C, 'challenging', r'Solve $|3x - 2| \geq 7$.',
       [r'$(-\infty, -\frac{5}{3}] \cup [3, \infty)$', r'$[-\frac{5}{3}, 3]$',
        r'$(-\infty, -3] \cup [\frac{5}{3}, \infty)$', r'$[3, \infty)$'], 0, solution_set(sp.Abs(3 * x - 2) >= 7), [
    r'An absolute value of at least 7 means $3x - 2 \geq 7$ OR $3x - 2 \leq -7$.',
    r'$3x - 2 \geq 7$ gives $3x \geq 9$, so $x \geq 3$. $3x - 2 \leq -7$ gives $3x \leq -5$, so $x \leq -\frac{5}{3}$.',
    r'Their union is $(-\infty, -\frac{5}{3}] \cup [3, \infty)$.'],
       values=[sp.Union(sp.Interval(-oo, R(-5, 3)), sp.Interval(3, oo)), sp.Interval(R(-5, 3), 3),
               sp.Union(sp.Interval(-oo, -3), sp.Interval(R(5, 3), oo)), sp.Interval(3, oo)])
numeric(C, 'challenging', 'Rina has Rp150,000. Rina has already bought a bag for Rp42,000 and wants to spend the rest of the money on books that cost Rp12,000 each. What is the largest number of books Rina can buy?',
        '9', (150000 - 42000) // 12000, [
    r'Let the number of books be $n$. The condition is $42{,}000 + 12{,}000n \leq 150{,}000$.',
    r'$12{,}000n \leq 108{,}000$, so $n \leq 9$.',
    r'The number of books must be a whole number, so the most Rina can buy is $9$ books.'], unit='books')
numeric(C, 'challenging', "Bayu's scores on three tests are 72, 85, and 78. The average of four tests (the sum of the scores divided by 4) must be at least 80. What is the minimum score needed on the fourth test?",
        '85', sp.solve(sp.Eq((72 + 85 + 78 + x) / 4, 80), x)[0], [
    r'Let the fourth score be $n$. The condition is $\frac{72 + 85 + 78 + n}{4} \geq 80$.',
    r'Multiply by 4: $235 + n \geq 320$.',
    r'$n \geq 85$, so the minimum score is $85$.'])

# ---------------------------------------------------------------- Chapter 7
C = 7
choice(C, 'easy', r'Expand $(x - 3)(x + 7)$.',
       [r'$x^2 + 4x - 21$', r'$x^2 - 4x - 21$', r'$x^2 + 4x + 21$', r'$x^2 - 21$'], 0,
       sp.expand((x - 3) * (x + 7)), [
    r'Multiply every term: $x \cdot x + x \cdot 7 - 3 \cdot x - 3 \cdot 7$.',
    r'$= x^2 + 7x - 3x - 21$.',
    r'Combine like terms: $x^2 + 4x - 21$.'],
       values=[x**2 + 4 * x - 21, x**2 - 4 * x - 21, x**2 + 4 * x + 21, x**2 - 21])
choice(C, 'easy', r'Factor $x^2 - 81$.',
       [r'$(x - 9)(x + 9)$', r'$(x - 9)^2$', r'$(x + 9)^2$', r'$(x - 3)(x + 27)$'], 0, x**2 - 81, [
    r'This is a difference of two squares: $x^2 - 9^2$.',
    r'The formula is $a^2 - b^2 = (a - b)(a + b)$, so $x^2 - 81 = (x - 9)(x + 9)$.'],
       values=[(x - 9) * (x + 9), (x - 9)**2, (x + 9)**2, (x - 3) * (x + 27)])
choice(C, 'easy', r'Solve $(x + 4)(2x - 6) = 0$.',
       [r'$x = -4$ or $x = 3$', r'$x = 4$ or $x = -3$', r'$x = -4$ or $x = 6$',
        r'$x = 4$ or $x = 3$'], 0, solution_set(sp.Eq((x + 4) * (2 * x - 6), 0)), [
    r'Zero product property: at least one of the factors must be zero.',
    r'$x + 4 = 0$ gives $x = -4$. $2x - 6 = 0$ gives $x = 3$.',
    r'So $x = -4$ or $x = 3$.'],
       values=[sp.FiniteSet(-4, 3), sp.FiniteSet(4, -3), sp.FiniteSet(-4, 6), sp.FiniteSet(4, 3)])
choice(C, 'medium', r'Solve $x^2 - 2x - 15 = 0$.',
       [r'$x = 5$ or $x = -3$', r'$x = -5$ or $x = 3$', r'$x = 15$ or $x = -1$',
        r'$x = 5$ or $x = 3$'], 0, solution_set(sp.Eq(x**2 - 2 * x - 15, 0)), [
    r'Find two numbers whose product is $-15$ and whose sum is $-2$: they are $-5$ and $3$.',
    r'$x^2 - 2x - 15 = (x - 5)(x + 3) = 0$.',
    r'So $x = 5$ or $x = -3$.'],
       values=[sp.FiniteSet(5, -3), sp.FiniteSet(-5, 3), sp.FiniteSet(15, -1), sp.FiniteSet(5, 3)])
choice(C, 'medium', r'Factor $3x^2 + 10x - 8$.',
       [r'$(3x - 2)(x + 4)$', r'$(3x + 2)(x - 4)$', r'$(3x - 4)(x + 2)$', r'$(3x + 4)(x - 2)$'], 0,
       3 * x**2 + 10 * x - 8, [
    r'$a \times c = 3 \times (-8) = -24$. Find two numbers whose product is $-24$ and whose sum is $10$: they are $12$ and $-2$.',
    r'Split the middle term: $3x^2 + 12x - 2x - 8 = 3x(x + 4) - 2(x + 4)$.',
    r'The result is $(3x - 2)(x + 4)$.'],
       values=[(3 * x - 2) * (x + 4), (3 * x + 2) * (x - 4), (3 * x - 4) * (x + 2), (3 * x + 4) * (x - 2)])
numeric(C, 'medium', r'Compute the discriminant $D = b^2 - 4ac$ of $2x^2 - 5x + 4 = 0$.', '-7',
        sp.discriminant(2 * x**2 - 5 * x + 4, x), [
    r'Here $a = 2$, $b = -5$, $c = 4$.',
    r'$D = (-5)^2 - 4(2)(4) = 25 - 32 = -7$.',
    r'Because $D < 0$, this equation has no real roots.'])
choice(C, 'medium', r'Solve $x^2 + 8x - 9 = 0$ by completing the square.',
       [r'$x = 1$ or $x = -9$', r'$x = -1$ or $x = 9$', r'$x = -4 \pm \sqrt{7}$',
        r'$x = 4$ or $x = -9$'], 0, solution_set(sp.Eq(x**2 + 8 * x - 9, 0)), [
    r'Move the constant: $x^2 + 8x = 9$.',
    r'Add $(\frac{8}{2})^2 = 16$ to both sides: $x^2 + 8x + 16 = 25$, that is, $(x + 4)^2 = 25$.',
    r'$x + 4 = 5$ or $x + 4 = -5$, so $x = 1$ or $x = -9$.'],
       values=[sp.FiniteSet(1, -9), sp.FiniteSet(-1, 9), sp.FiniteSet(-4 + S(7), -4 - S(7)),
               sp.FiniteSet(4, -9)])
choice(C, 'challenging', r'Solve $x^2 - 6x + 4 = 0$ with the quadratic formula.',
       [r'$x = 3 \pm \sqrt{5}$', r'$x = -3 \pm \sqrt{5}$', r'$x = 3 \pm \sqrt{13}$', r'$x = 6 \pm \sqrt{5}$'],
       0, solution_set(sp.Eq(x**2 - 6 * x + 4, 0)), [
    r'$a = 1$, $b = -6$, $c = 4$. The discriminant is $D = 36 - 4(1)(4) = 20$.',
    r'$x = \dfrac{6 \pm \sqrt{20}}{2} = \dfrac{6 \pm 2\sqrt{5}}{2}$.',
    r'Divide every term by 2: $x = 3 \pm \sqrt{5}$.'],
       values=[sp.FiniteSet(3 + S(5), 3 - S(5)), sp.FiniteSet(-3 + S(5), -3 - S(5)),
               sp.FiniteSet(3 + S(13), 3 - S(13)), sp.FiniteSet(6 + S(5), 6 - S(5))])
choice(C, 'challenging', r'Solve $x^2 - 2x - 24 \geq 0$.',
       [r'$x \leq -4$ or $x \geq 6$', r'$-4 \leq x \leq 6$', r'$x \leq -6$ or $x \geq 4$',
        r'$x \geq 6$'], 0, solution_set(x**2 - 2 * x - 24 >= 0), [
    r'Factor: $(x - 6)(x + 4) \geq 0$. The points where it equals zero are $-4$ and $6$.',
    r'Test points: $x = 0$ gives $-24$ (negative), $x = 7$ gives $11$ (positive), $x = -5$ gives $11$ (positive).',
    r'The parts where the value is $\geq 0$ are the outer ones, including the endpoints: $x \leq -4$ or $x \geq 6$.'],
       values=[sp.Union(sp.Interval(-oo, -4), sp.Interval(6, oo)), sp.Interval(-4, 6),
               sp.Union(sp.Interval(-oo, -6), sp.Interval(4, oo)), sp.Interval(6, oo)])
numeric(C, 'challenging', 'A parking lot is a rectangle. Its length is 5 m more than its width, and its area is 84 m². How many meters wide is it?',
        '7', [s for s in sp.solve(x * (x + 5) - 84, x) if s > 0][0], [
    r'Let the width be $x$, so the length is $x + 5$ and $x(x + 5) = 84$.',
    r'$x^2 + 5x - 84 = 0$, that is, $(x + 12)(x - 7) = 0$.',
    r'$x = -12$ is impossible for a measurement, so the width is $x = 7$ m (and the length is 12 m).'], unit='m')

# ---------------------------------------------------------------- Chapter 8
C = 8
choice(C, 'easy', r'Which pair $(x, y)$ satisfies $3x + 2y = 17$?',
       [r'$(5, 1)$', r'$(1, 5)$', r'$(4, 3)$', r'$(2, 6)$'], 0, True, [
    r'Substitute each pair. $(5, 1)$: $3(5) + 2(1) = 15 + 2 = 17$. Correct.',
    r'$(1, 5)$ gives 13, while $(4, 3)$ and $(2, 6)$ both give 18.',
    r'So the answer is $(5, 1)$.'],
       values=[3 * p + 2 * q == 17 for p, q in ((5, 1), (1, 5), (4, 3), (2, 6))])
choice(C, 'easy', r'Solve the system $x + y = 11$ and $x - y = 5$.',
       [r'$x = 8,\ y = 3$', r'$x = 3,\ y = 8$', r'$x = 6,\ y = 5$', r'$x = 16,\ y = -5$'], 0,
       tuple(sp.linsolve([x + y - 11, x - y - 5], [x, y]))[0], [
    r'Add the two equations and $y$ disappears: $2x = 16$, so $x = 8$.',
    r'Substitute into $x + y = 11$: $8 + y = 11$, so $y = 3$.',
    r'Solution: $x = 8,\ y = 3$.'],
       values=[(8, 3), (3, 8), (6, 5), (16, -5)])
numeric(C, 'easy', r'Given $y = 2x$ and $x + y = 15$, what is the value of $y$?', '10',
        tuple(sp.linsolve([y - 2 * x, x + y - 15], [x, y]))[0][1], [
    r'Substitute $y = 2x$ into the second equation: $x + 2x = 15$.',
    r'$3x = 15$, so $x = 5$.',
    r'$y = 2 \times 5 = 10$.'])
choice(C, 'medium', r'Solve the system $5x + 3y = 21$ and $2x - 3y = 0$.',
       [r'$x = 3,\ y = 2$', r'$x = 2,\ y = 3$', r'$x = 3,\ y = -2$', r'$x = 6,\ y = -3$'], 0,
       tuple(sp.linsolve([5 * x + 3 * y - 21, 2 * x - 3 * y], [x, y]))[0], [
    r'Add the two equations and $y$ disappears: $7x = 21$, so $x = 3$.',
    r'From $2x - 3y = 0$: $6 = 3y$, so $y = 2$.',
    r'Solution: $x = 3,\ y = 2$.'],
       values=[(3, 2), (2, 3), (3, -2), (6, -3)])
choice(C, 'medium', r'Solve the system $2x + 3y = 7$ and $3x - 4y = -15$.',
       [r'$x = -1,\ y = 3$', r'$x = 1,\ y = -3$', r'$x = 2,\ y = 1$', r'$x = -3,\ y = 1$'], 0,
       tuple(sp.linsolve([2 * x + 3 * y - 7, 3 * x - 4 * y + 15], [x, y]))[0], [
    r'Match the coefficients of $y$: multiply the first equation by 4 and the second by 3. This gives $8x + 12y = 28$ and $9x - 12y = -45$.',
    r'Add them: $17x = -17$, so $x = -1$.',
    r'Substitute: $2(-1) + 3y = 7$, so $3y = 9$ and $y = 3$. Solution: $x = -1,\ y = 3$.'],
       values=[(-1, 3), (1, -3), (2, 1), (-3, 1)])
choice(C, 'medium', r'The system $2x - y = 4$ and $6x - 3y = 5$ has...',
       ['exactly one solution', 'no solution', 'infinitely many solutions'], 1,
       system_kind([2 * x - y - 4, 6 * x - 3 * y - 5], [x, y]), [
    r'Multiply the first equation by 3: $6x - 3y = 12$.',
    r'But the second equation says $6x - 3y = 5$. The left sides are the same and the right sides are different, so both cannot be true.',
    r'The graph is two parallel lines that never intersect. So this system has no solution.'],
       values=['one', 'none', 'infinite'])
choice(C, 'medium', r'The system $x - 3y = 4$ and $-2x + 6y = -8$ has...',
       ['exactly one solution', 'no solution', 'infinitely many solutions'], 2,
       system_kind([x - 3 * y - 4, -2 * x + 6 * y + 8], [x, y]), [
    r'Multiply the first equation by $-2$: $-2x + 6y = -8$.',
    r'The result is exactly the second equation, so both equations describe the same line (the lines coincide).',
    r'Every point on that line satisfies the system, so there are infinitely many solutions.'],
       values=['one', 'none', 'infinite'])
numeric(C, 'challenging', '3 books and 2 pens cost Rp23,000. 2 books and 5 pens cost Rp30,000. What is the price of 1 book?',
        '5,000', tuple(sp.linsolve([3 * x + 2 * y - 23000, 2 * x + 5 * y - 30000], [x, y]))[0][0], [
    r'Let a book cost $b$ and a pen cost $p$: $3b + 2p = 23{,}000$ and $2b + 5p = 30{,}000$.',
    r'Match the coefficients of $b$: multiply by 2 and by 3, which gives $6b + 4p = 46{,}000$ and $6b + 15p = 90{,}000$. Subtract: $11p = 44{,}000$, so $p = 4{,}000$.',
    r'Substitute: $3b + 8{,}000 = 23{,}000$, so $3b = 15{,}000$ and $b = 5{,}000$ rupiah.'], unit='Rp')
numeric(C, 'challenging', 'A trader mixes type A rice at Rp12,000 per kg with type B rice at Rp15,000 per kg. The mixture weighs 20 kg and costs Rp261,000 in total. How many kg of type B rice are in it?',
        '7', tuple(sp.linsolve([x + y - 20, 12000 * x + 15000 * y - 261000], [x, y]))[0][1], [
    r'Let there be $a$ kg of A and $b$ kg of B: $a + b = 20$ and $12{,}000a + 15{,}000b = 261{,}000$.',
    r'From the first equation, $a = 20 - b$. Substitute: $240{,}000 - 12{,}000b + 15{,}000b = 261{,}000$.',
    r'$3{,}000b = 21{,}000$, so $b = 7$ kg (and $a = 13$ kg).'], unit='kg')
z = sp.Symbol('z')
choice(C, 'challenging', r'Solve the system $x + y + z = 9$, $x - y + z = 3$, and $2x + y - z = 3$.',
       [r'$x = 2,\ y = 3,\ z = 4$', r'$x = 3,\ y = 2,\ z = 4$', r'$x = 2,\ y = 4,\ z = 3$',
        r'$x = 4,\ y = 3,\ z = 2$'], 0,
       tuple(sp.linsolve([x + y + z - 9, x - y + z - 3, 2 * x + y - z - 3], [x, y, z]))[0], [
    r'Subtract the second equation from the first: $2y = 6$, so $y = 3$.',
    r'With $y = 3$, the first equation becomes $x + z = 6$, and the third becomes $2x - z = 0$.',
    r'Add these two: $3x = 6$, so $x = 2$ and $z = 4$. Solution: $x = 2,\ y = 3,\ z = 4$.'],
       values=[(2, 3, 4), (3, 2, 4), (2, 4, 3), (4, 3, 2)])

# ---------------------------------------------------------------- Chapter 9
C = 9
P = sp.Poly(4 - 3 * x**2 + 5 * x**4 - x, x)
choice(C, 'easy', r'What are the degree and the leading coefficient of $4 - 3x^2 + 5x^4 - x$?',
       ['degree 4, leading coefficient 5', 'degree 2, leading coefficient -3',
        'degree 4, leading coefficient 4', 'degree 1, leading coefficient -1'], 0, (P.degree(), P.LC()), [
    r'Write it in standard form (exponents from largest to smallest): $5x^4 - 3x^2 - x + 4$.',
    r'The highest exponent is 4, so the degree is 4. The coefficient of that term is 5.',
    r'The answer is degree 4, leading coefficient 5.'],
       values=[(4, 5), (2, -3), (4, 4), (1, -1)])
choice(C, 'easy', r'Compute $(3x^2 - 2x + 4) - (x^2 + 5x - 1)$.',
       [r'$2x^2 - 7x + 5$', r'$2x^2 + 3x + 3$', r'$4x^2 + 3x + 3$', r'$2x^2 - 7x + 3$'], 0,
       (3 * x**2 - 2 * x + 4) - (x**2 + 5 * x - 1), [
    r'The minus sign in front of the parentheses flips every sign inside: $3x^2 - 2x + 4 - x^2 - 5x + 1$.',
    r'Combine like terms: $(3 - 1)x^2 + (-2 - 5)x + (4 + 1)$.',
    r'The result is $2x^2 - 7x + 5$.'],
       values=[2 * x**2 - 7 * x + 5, 2 * x**2 + 3 * x + 3, 4 * x**2 + 3 * x + 3, 2 * x**2 - 7 * x + 3])
choice(C, 'easy', r'Expand $(x + 6)^2$.',
       [r'$x^2 + 12x + 36$', r'$x^2 + 36$', r'$x^2 + 6x + 36$', r'$x^2 + 12x + 12$'], 0, (x + 6)**2, [
    r'Use the identity $(a + b)^2 = a^2 + 2ab + b^2$ with $a = x$ and $b = 6$.',
    r'$x^2 + 2(x)(6) + 6^2 = x^2 + 12x + 36$.'],
       values=[x**2 + 12 * x + 36, x**2 + 36, x**2 + 6 * x + 36, x**2 + 12 * x + 12])
choice(C, 'medium', r'Expand $(2x - 1)(x^2 + 3x - 4)$.',
       [r'$2x^3 + 5x^2 - 11x + 4$', r'$2x^3 + 6x^2 - 8x - 4$', r'$2x^3 + 7x^2 - 5x + 4$',
        r'$2x^3 + 5x^2 - 11x - 4$'], 0, (2 * x - 1) * (x**2 + 3 * x - 4), [
    r'$2x \times (x^2 + 3x - 4) = 2x^3 + 6x^2 - 8x$.',
    r'$-1 \times (x^2 + 3x - 4) = -x^2 - 3x + 4$.',
    r'Add them: $2x^3 + 5x^2 - 11x + 4$.'],
       values=[2 * x**3 + 5 * x**2 - 11 * x + 4, 2 * x**3 + 6 * x**2 - 8 * x - 4,
               2 * x**3 + 7 * x**2 - 5 * x + 4, 2 * x**3 + 5 * x**2 - 11 * x - 4])
numeric(C, 'medium', r'What is the remainder when $x^3 - 2x^2 + 4x - 7$ is divided by $(x - 2)$?', '1',
        sp.rem(x**3 - 2 * x**2 + 4 * x - 7, x - 2, x), [
    r'Remainder theorem: the remainder when $f(x)$ is divided by $(x - 2)$ equals $f(2)$.',
    r'$f(2) = 8 - 8 + 8 - 7$.',
    r'$= 1$. So the remainder is $1$.'])
choice(C, 'medium', r"Using synthetic division (Horner's method), the quotient of $(x^3 - 4x^2 + x + 6) \div (x - 2)$ is...",
       [r'$x^2 - 2x - 3$', r'$x^2 - 3x - 2$', r'$x^2 + 2x - 3$', r'$x^2 - 2x + 3$'], 0,
       sp.quo(x**3 - 4 * x**2 + x + 6, x - 2, x), [
    r'The coefficients are $1,\ -4,\ 1,\ 6$, and the divisor is $x - 2$, so the number to use in synthetic division is 2.',
    r'Bring down the 1. Then $1 \times 2 - 4 = -2$, $-2 \times 2 + 1 = -3$, $-3 \times 2 + 6 = 0$.',
    r'The quotient is $x^2 - 2x - 3$ with remainder 0.'],
       values=[x**2 - 2 * x - 3, x**2 - 3 * x - 2, x**2 + 2 * x - 3, x**2 - 2 * x + 3])
f9 = x**3 - 7 * x + 6
choice(C, 'medium', r'Which of these is a factor of $x^3 - 7x + 6$?',
       [r'$(x - 1)$', r'$(x + 1)$', r'$(x - 3)$', r'$(x + 2)$'], 0, True, [
    r'Factor theorem: $(x - k)$ is a factor if $f(k) = 0$.',
    r'$f(1) = 1 - 7 + 6 = 0$, so $(x - 1)$ is a factor.',
    r'The other choices: $f(-1) = 12$, $f(3) = 12$, $f(-2) = 12$. None of these is zero.'],
       values=[sp.rem(f9, d, x) == 0 for d in (x - 1, x + 1, x - 3, x + 2)])
choice(C, 'challenging', r'Factor $x^3 - 2x^2 - 5x + 6$.',
       [r'$(x - 1)(x - 3)(x + 2)$', r'$(x + 1)(x + 3)(x - 2)$', r'$(x - 1)(x + 3)(x - 2)$',
        r'$(x - 1)(x - 2)(x - 3)$'], 0, x**3 - 2 * x**2 - 5 * x + 6, [
    r'Try the factors of the constant term 6. $f(1) = 1 - 2 - 5 + 6 = 0$, so $(x - 1)$ is a factor.',
    r'Divide with synthetic division (using the number 1): the coefficients are $1,\ -1,\ -6$, so the quotient is $x^2 - x - 6$.',
    r'$x^2 - x - 6 = (x - 3)(x + 2)$. So the answer is $(x - 1)(x - 3)(x + 2)$.'],
       values=[(x - 1) * (x - 3) * (x + 2), (x + 1) * (x + 3) * (x - 2), (x - 1) * (x + 3) * (x - 2),
               (x - 1) * (x - 2) * (x - 3)])
k = sp.Symbol('k')
numeric(C, 'challenging', r'When the polynomial $f(x) = x^3 + kx^2 - 4x + 3$ is divided by $(x - 1)$, the remainder is 5. What is the value of $k$?',
        '5', sp.solve(sp.Eq((x**3 + k * x**2 - 4 * x + 3).subs(x, 1), 5), k)[0], [
    r'Remainder theorem: $f(1) = 5$.',
    r'$f(1) = 1 + k - 4 + 3 = k$.',
    r'So $k = 5$.'])
cA, cB = sp.symbols('cA cB')
rem9 = sp.solve([cA * 1 + cB - 3, cA * (-2) + cB + 9], [cA, cB])
choice(C, 'challenging', r'A polynomial $f(x)$ leaves remainder 3 when divided by $(x - 1)$ and remainder $-9$ when divided by $(x + 2)$. The remainder when $f(x)$ is divided by $(x - 1)(x + 2)$ is...',
       [r'$4x - 1$', r'$-4x + 7$', r'$4x + 1$', r'$2x + 1$'], 0, rem9[cA] * x + rem9[cB], [
    r'The divisor has degree 2, so the remainder has degree at most 1: let it be $px + q$.',
    r'From the remainder theorem: $f(1) = p + q = 3$ and $f(-2) = -2p + q = -9$.',
    r'Subtract: $3p = 12$, so $p = 4$ and $q = -1$. The remainder is $4x - 1$.'],
       values=[4 * x - 1, -4 * x + 7, 4 * x + 1, 2 * x + 1])

# ---------------------------------------------------------------- Chapter 10
C = 10
numeric(C, 'easy', r'Given $f(x) = 2x^2 - 3x + 4$, compute $f(-3)$.', '31',
        (2 * x**2 - 3 * x + 4).subs(x, -3), [
    r'Replace $x$ with $(-3)$: $f(-3) = 2(-3)^2 - 3(-3) + 4$.',
    r'$= 2(9) + 9 + 4 = 18 + 9 + 4$.',
    r'$= 31$.'])


def quadrant(p, q):
    return 'I' if p > 0 and q > 0 else 'II' if p < 0 < q else 'III' if p < 0 and q < 0 else 'IV'


choice(C, 'easy', r'The point $(-3, 5)$ lies in...',
       ['quadrant I', 'quadrant II', 'quadrant III', 'quadrant IV'], 1, quadrant(-3, 5), [
    r'The coordinate $x = -3$ is negative (left of the $y$-axis), and $y = 5$ is positive (above the $x$-axis).',
    r'The upper left is quadrant II.'],
       values=['I', 'II', 'III', 'IV'])
numeric(C, 'easy', r'What is the slope of the line through the points $(1, 2)$ and $(4, 11)$?', '3',
        F(11 - 2, 4 - 1), [
    r'Slope $m = \dfrac{y_2 - y_1}{x_2 - x_1}$.',
    r'$m = \dfrac{11 - 2}{4 - 1} = \dfrac{9}{3} = 3$.'])
choice(C, 'medium', r'The equation of the line through $(2, -1)$ with slope $-3$ is...',
       [r'$y = -3x + 5$', r'$y = -3x - 7$', r'$y = -3x + 1$', r'$y = 3x - 7$'], 0,
       -3 * (x - 2) + (-1), [
    r'Use $y - y_1 = m(x - x_1)$: $y - (-1) = -3(x - 2)$.',
    r'$y + 1 = -3x + 6$.',
    r'$y = -3x + 5$. Check: $x = 2$ gives $y = -6 + 5 = -1$.'],
       values=[-3 * x + 5, -3 * x - 7, -3 * x + 1, 3 * x - 7])
choice(C, 'medium', r'The domain of the function $f(x) = \sqrt{x - 4}$ is...',
       [r'$x \geq 4$', r'$x > 4$', r'$x \geq -4$', r'all real numbers'], 0,
       sp.calculus.util.continuous_domain(sp.sqrt(x - 4), x, sp.S.Reals), [
    r'In the real numbers, the expression under a square root cannot be negative. So the condition is $x - 4 \geq 0$.',
    r'So $x \geq 4$. The value $x = 4$ is allowed, because $\sqrt{0} = 0$.'],
       values=[sp.Interval(4, oo), sp.Interval.open(4, oo), sp.Interval(-4, oo), sp.S.Reals])
numeric(C, 'medium', r'What is the slope of a line perpendicular to $y = 2x + 1$?', '-1/2', F(-1, 2), [
    r'The slope of the line $y = 2x + 1$ is 2.',
    r'Two lines are perpendicular if the product of their slopes is $-1$: $2 \times m = -1$.',
    r'$m = -\frac{1}{2}$.'], display=r'-\frac{1}{2}', hint=FRACTION_HINT)
fv = x**2 - 8 * x + 12
xv = sp.solve(sp.diff(fv, x), x)[0]
choice(C, 'medium', r'The vertex of the parabola $f(x) = x^2 - 8x + 12$ is...',
       [r'$(4, -4)$', r'$(-4, 60)$', r'$(4, 12)$', r'$(8, 12)$'], 0, (xv, fv.subs(x, xv)), [
    r'Axis of symmetry: $x = -\dfrac{b}{2a} = -\dfrac{-8}{2} = 4$.',
    r'$f(4) = 16 - 32 + 12 = -4$.',
    r'The vertex is $(4, -4)$.'],
       values=[(4, -4), (-4, 60), (4, 12), (8, 12)])
choice(C, 'challenging', r'Given $f(x) = 4x + 3$ and $g(x) = x^2 - 2$, find $(f \circ g)(x)$, that is, $f(g(x))$.',
       [r'$4x^2 - 5$', r'$(4x + 3)^2 - 2$', r'$4x^2 + 1$', r'$4x^2 - 2$'], 0, (4 * x + 3).subs(x, x**2 - 2), [
    r'$(f \circ g)(x)$ means apply $g$ to $x$ first, then put the result into $f$.',
    r'$f(g(x)) = f(x^2 - 2) = 4(x^2 - 2) + 3 = 4x^2 - 8 + 3$.',
    r'The result is $4x^2 - 5$. Compare: $(g \circ f)(x) = (4x + 3)^2 - 2$, so the order matters.'],
       values=[4 * x**2 - 5, (4 * x + 3)**2 - 2, 4 * x**2 + 1, 4 * x**2 - 2])
choice(C, 'challenging', r'The inverse function of $f(x) = \dfrac{3x - 2}{5}$ is...',
       [r'$f^{-1}(x) = \dfrac{5x + 2}{3}$', r'$f^{-1}(x) = \dfrac{5x - 2}{3}$',
        r'$f^{-1}(x) = \dfrac{5}{3x - 2}$', r'$f^{-1}(x) = \dfrac{3x + 2}{5}$'], 0,
       sp.solve(sp.Eq(y, (3 * x - 2) / 5), x)[0].subs(y, x), [
    r'Write $y = \dfrac{3x - 2}{5}$, then solve for $x$.',
    r'$5y = 3x - 2$, so $3x = 5y + 2$ and $x = \dfrac{5y + 2}{3}$.',
    r'Rename the variable: $f^{-1}(x) = \dfrac{5x + 2}{3}$. Check: $f(1) = \frac{1}{5}$ and $f^{-1}(\frac{1}{5}) = 1$.'],
       values=[(5 * x + 2) / 3, (5 * x - 2) / 3, 5 / (3 * x - 2), (3 * x + 2) / 5])
choice(C, 'challenging', r'The graph of $y = x^2$ is shifted 3 units right and 2 units up. The equation of the new graph is...',
       [r'$y = (x - 3)^2 + 2$', r'$y = (x + 3)^2 + 2$', r'$y = (x - 3)^2 - 2$', r'$y = (x - 2)^2 + 3$'], 0,
       (x**2).subs(x, x - 3) + 2, [
    r'To shift right by $h$ units, replace $x$ with $x - h$. So $x^2$ becomes $(x - 3)^2$.',
    r'To shift up by $k$ units, add $k$. So we get $(x - 3)^2 + 2$.',
    r'The vertex moves from $(0, 0)$ to $(3, 2)$. The answer is $y = (x - 3)^2 + 2$.'],
       values=[(x - 3)**2 + 2, (x + 3)**2 + 2, (x - 3)**2 - 2, (x - 2)**2 + 3])

# ---------------------------------------------------------------- Chapter 11
C = 11
numeric(C, 'easy', r'Compute $\log_6 216$.', '3', sp.log(216, 6), [
    r'$\log_6 216$ asks: 6 raised to what power gives 216?',
    r'$6^3 = 6 \times 6 \times 6 = 216$, so $\log_6 216 = 3$.'])
numeric(C, 'easy', r'Compute $\log 1000$ (logarithm base 10).', '3', sp.log(1000, 10), [
    r'$\log 1000$ asks: 10 raised to what power gives 1000?',
    r'$10^3 = 1000$, so $\log 1000 = 3$.'])


def is_exponential(e):
    return any(p.exp.has(x) for p in e.atoms(sp.Pow))


choice(C, 'easy', 'Which of these is an exponential function?',
       [r'$f(x) = 5 \cdot 3^x$', r'$f(x) = 3x + 5$', r'$f(x) = x^3$', r'$f(x) = \frac{x}{3}$'], 0, True, [
    r'In an exponential function, the variable is in the EXPONENT and the base is a fixed number.',
    r'$x^3$ also has an exponent, but there the variable is in the base. That is a polynomial.',
    r'So the exponential one is $f(x) = 5 \cdot 3^x$: each time $x$ goes up by 1, the value is multiplied by 3.'],
       values=[is_exponential(e) for e in (5 * sp.Integer(3)**x, 3 * x + 5, x**3, x / 3)])
numeric(C, 'medium', r'Solve $2^{x + 1} = 64$.', '5', sp.solve(2**(x + 1) - 64, x)[0], [
    r'Write both sides with the same base: $64 = 2^6$, so $2^{x + 1} = 2^6$.',
    r'The bases are equal, so the exponents are equal: $x + 1 = 6$.',
    r'$x = 5$.'])
numeric(C, 'medium', r'Compute $\log_3 54 - \log_3 2$.', '3', sp.simplify(sp.log(54, 3) - sp.log(2, 3)), [
    r'Quotient rule: $\log_3 54 - \log_3 2 = \log_3 \frac{54}{2}$.',
    r'$= \log_3 27$.',
    r'$3^3 = 27$, so the result is $3$.'])
numeric(C, 'medium', 'There are 300 bacteria at the start, and the number doubles every 4 hours. How many bacteria are there after 12 hours?',
        '2400', 300 * 2**(12 // 4), [
    r'In 12 hours there are $12 \div 4 = 3$ doublings.',
    r'Number of bacteria $= 300 \times 2^3 = 300 \times 8$.',
    r'$= 2{,}400$.'], display='2,400')
numeric(C, 'medium', 'An 80 gram sample of a radioactive substance has a half-life of 5 years. How many grams are left after 15 years?',
        '10', 80 * F(1, 2)**(15 // 5), [
    r'A half-life of 5 years means that every 5 years the mass drops to half. In 15 years there are 3 half-lives.',
    r'Remaining $= 80 \times (\frac{1}{2})^3 = 80 \times \frac{1}{8}$.',
    r'$= 10$ grams.'], unit='grams')
numeric(C, 'challenging', 'Rp8,000,000 is saved at 5% compound interest per year. What is the balance after 2 years?',
        '8,820,000', 8000000 * F(105, 100)**2, [
    r'Every year the balance is multiplied by $1.05$, so after 2 years it is multiplied by $1.05^2 = 1.1025$.',
    r'$8{,}000{,}000 \times 1.1025 = 8{,}820{,}000$ rupiah.',
    r'Compare with simple interest: only $8{,}800{,}000$. The difference of 20,000 is interest on interest.'],
        unit='Rp')
numeric(C, 'challenging', r'Solve $\log(x - 2) + \log(x + 1) = 1$.', '4',
        [s for s in sp.solve((x - 2) * (x + 1) - 10, x) if s - 2 > 0 and s + 1 > 0][0], [
    r'Product rule: $\log\big((x - 2)(x + 1)\big) = 1$, so $(x - 2)(x + 1) = 10^1 = 10$.',
    r'$x^2 - x - 2 = 10$, that is, $x^2 - x - 12 = 0$, so $(x - 4)(x + 3) = 0$ and $x = 4$ or $x = -3$.',
    r'The argument of a logarithm must be positive: $x - 2 > 0$. The value $x = -3$ fails, so the only answer is $x = 4$.'])
numeric(C, 'challenging', r'Solve $9^{x} = 27^{x - 1}$.', '3', sp.solve(2 * x - 3 * (x - 1), x)[0], [
    r'Write both sides with base 3: $9^x = (3^2)^x = 3^{2x}$ and $27^{x - 1} = 3^{3(x - 1)}$.',
    r'The exponents must be equal: $2x = 3x - 3$.',
    r'$x = 3$. Check: $9^3 = 729$ and $27^2 = 729$.'])
numeric(C, 'challenging', r'Solve $2^x = 10$. Round to two decimal places. (Use $\log 2 \approx 0.30103$.)',
        '3.32', 1 / sp.log(2, 10), [
    r'Take the logarithm of both sides: $\log 2^x = \log 10$, so $x \log 2 = 1$.',
    r'$x = \dfrac{1}{\log 2} = \dfrac{1}{0.30103} \approx 3.3219$.',
    r'Rounded to two decimal places: $3.32$. Check: $2^3 = 8$ and $2^4 = 16$, so this makes sense.'], places=2)

# ---------------------------------------------------------------- Chapter 12
C = 12
choice(C, 'easy', r'Write $225^\circ$ in radians.',
       [r'$\frac{5\pi}{4}$', r'$\frac{3\pi}{4}$', r'$\frac{4\pi}{5}$', r'$\frac{7\pi}{4}$'], 0,
       sp.rad(225), [
    r'Because $180^\circ = \pi$ radians, multiply by $\frac{\pi}{180}$.',
    r'$225 \times \frac{\pi}{180} = \frac{225\pi}{180}$.',
    r'Simplify using the GCD, 45: $\frac{5\pi}{4}$.'],
       values=[5 * sp.pi / 4, 3 * sp.pi / 4, 4 * sp.pi / 5, 7 * sp.pi / 4])
numeric(C, 'easy', 'The legs of a right triangle are 5 cm and 12 cm long. How long is the hypotenuse?',
        '13', S(5**2 + 12**2), [
    r'Pythagorean theorem: $c^2 = 5^2 + 12^2 = 25 + 144 = 169$.',
    r'$c = \sqrt{169} = 13$ cm.'], unit='cm')
choice(C, 'easy', r'In a right triangle, the side opposite angle $\theta$ is 7, the adjacent side is 24, and the hypotenuse is 25. What is $\sin\theta$?',
       [r'$\frac{7}{25}$', r'$\frac{24}{25}$', r'$\frac{7}{24}$', r'$\frac{25}{7}$'], 0, F(7, 25), [
    r'$\sin\theta = \dfrac{\text{opposite}}{\text{hypotenuse}}$.',
    r'$\sin\theta = \frac{7}{25}$.'],
       values=[F(7, 25), F(24, 25), F(7, 24), F(25, 7)])
numeric(C, 'medium', r'Compute $\sin 30^\circ + \cos 60^\circ$.', '1',
        sp.sin(sp.rad(30)) + sp.cos(sp.rad(60)), [
    r'From the 30-60-90 triangle: $\sin 30^\circ = \frac{1}{2}$ and $\cos 60^\circ = \frac{1}{2}$.',
    r'$\frac{1}{2} + \frac{1}{2} = 1$.'])
choice(C, 'medium', r'What is the value of $\tan 60^\circ$?',
       [r'$\sqrt{3}$', r'$\frac{\sqrt{3}}{3}$', r'$1$', r'$\frac{\sqrt{3}}{2}$'], 0, sp.tan(sp.rad(60)), [
    r'$\tan 60^\circ = \dfrac{\sin 60^\circ}{\cos 60^\circ} = \dfrac{\frac{\sqrt{3}}{2}}{\frac{1}{2}}$.',
    r'$= \frac{\sqrt{3}}{2} \times 2 = \sqrt{3}$.'],
       values=[S(3), S(3) / 3, 1, S(3) / 2])
choice(C, 'medium', r'What is the value of $\sin 300^\circ$?',
       [r'$-\frac{\sqrt{3}}{2}$', r'$\frac{\sqrt{3}}{2}$', r'$-\frac{1}{2}$', r'$\frac{1}{2}$'], 0,
       sp.sin(sp.rad(300)), [
    r'$300^\circ$ is in quadrant IV, where the sine is negative.',
    r'Its reference angle is $360^\circ - 300^\circ = 60^\circ$, and $\sin 60^\circ = \frac{\sqrt{3}}{2}$.',
    r'So $\sin 300^\circ = -\frac{\sqrt{3}}{2}$.'],
       values=[-S(3) / 2, S(3) / 2, R(-1, 2), R(1, 2)])
choice(C, 'medium', r'Given $\sin\theta = -\frac{3}{5}$ and $\theta$ in quadrant III, what is $\cos\theta$?',
       [r'$-\frac{4}{5}$', r'$\frac{4}{5}$', r'$-\frac{3}{4}$', r'$\frac{3}{4}$'], 0, -S(1 - R(9, 25)), [
    r'Use the identity $\sin^2\theta + \cos^2\theta = 1$: $\cos^2\theta = 1 - \frac{9}{25} = \frac{16}{25}$.',
    r'So $\cos\theta = \pm\frac{4}{5}$.',
    r'In quadrant III, the cosine is negative. So $\cos\theta = -\frac{4}{5}$.'],
       values=[R(-4, 5), R(4, 5), R(-3, 4), R(3, 4)])
choice(C, 'challenging', r'What are the amplitude and the period of $y = 3\sin 2x$ (in degrees)?',
       [r'amplitude 3, period $180^\circ$', r'amplitude 2, period $180^\circ$',
        r'amplitude 3, period $720^\circ$', r'amplitude 3, period $360^\circ$'], 0, (3, F(360, 2)), [
    r'For $y = A\sin Bx$, the amplitude is $|A|$ and the period is $\frac{360^\circ}{B}$.',
    r'Here $A = 3$ and $B = 2$, so the period is $\frac{360^\circ}{2} = 180^\circ$.',
    r'The answer is amplitude 3, period $180^\circ$: the graph goes up and down between $-3$ and $3$, and repeats twice as fast.'],
       values=[(3, 180), (2, 180), (3, 720), (3, 360)])
numeric(C, 'challenging', 'A rope 12 m long is stretched from the top of a flagpole to the ground, where it makes a 60° angle with the ground. How tall is the pole? Round to two decimal places.',
        '10.39', 12 * sp.sin(sp.rad(60)), [
    r'The height of the pole is the side opposite the $60^\circ$ angle, and the rope is the hypotenuse. So the height is $12\sin 60^\circ$.',
    r'$= 12 \times \frac{\sqrt{3}}{2} = 6\sqrt{3} \approx 10.392$.',
    r'Rounded: $10.39$ m.'], places=2, unit='m')
numeric(C, 'challenging', r'In triangle $ABC$, $b = 5$, $c = 8$, and angle $A = 60^\circ$. Use the law of cosines to find the length $a$.',
        '7', S(5**2 + 8**2 - 2 * 5 * 8 * sp.cos(sp.rad(60))), [
    r'Law of cosines: $a^2 = b^2 + c^2 - 2bc\cos A$.',
    r'$a^2 = 25 + 64 - 2(5)(8)(\frac{1}{2}) = 89 - 40 = 49$.',
    r'$a = 7$.'])

# ---------------------------------------------------------------- Chapter 13
C = 13
numeric(C, 'easy', r'Find the 20th term of the sequence $5, 11, 17, 23, \ldots$', '119', 5 + (20 - 1) * 6, [
    r'This is an arithmetic sequence with $a = 5$ and common difference $b = 6$.',
    r'$U_{20} = a + (20 - 1)b = 5 + 19 \times 6$.',
    r'$= 5 + 114 = 119$.'])
numeric(C, 'easy', r'What is the next term of $2, 6, 18, 54, \ldots$?', '162', 54 * 3, [
    r'Each term is 3 times the previous term, so this is a geometric sequence with common ratio 3.',
    r'The next term is $54 \times 3 = 162$.'])
numeric(C, 'easy', r'What is the common ratio of the geometric sequence $48, 24, 12, 6, \ldots$?', '1/2', F(24, 48), [
    r'Ratio $r = \dfrac{U_2}{U_1} = \dfrac{24}{48}$.',
    r'$r = \frac{1}{2}$. Each term is half of the previous term.'],
        display=r'\frac{1}{2}', hint=FRACTION_HINT)
numeric(C, 'medium', r'Find the sum of the first 15 terms of the series $4 + 7 + 10 + \ldots$', '375',
        sum(4 + 3 * i for i in range(15)), [
    r'$a = 4$, $b = 3$, $n = 15$. The formula is $S_n = \frac{n}{2}\big(2a + (n - 1)b\big)$.',
    r'$S_{15} = \frac{15}{2}(8 + 14 \times 3) = \frac{15}{2} \times 50$.',
    r'$= 15 \times 25 = 375$.'])
numeric(C, 'medium', r'A geometric sequence has first term 3 and common ratio 2. What is the 7th term?', '192', 3 * 2**6, [
    r'$U_n = a \times r^{n - 1}$.',
    r'$U_7 = 3 \times 2^6 = 3 \times 64 = 192$.'])
numeric(C, 'medium', r'Compute $\displaystyle\sum_{k=1}^{5} (2k + 1)$.', '35', sum(2 * k_ + 1 for k_ in range(1, 6)), [
    r'Replace $k$ with 1 through 5: $3 + 5 + 7 + 9 + 11$.',
    r'The sum is $35$.'])
numeric(C, 'medium', r'In an arithmetic sequence, $U_3 = 11$ and $U_8 = 31$. What is $U_{12}$?', '47',
        (lambda d: 11 - 2 * d + 11 * d)(F(31 - 11, 8 - 3)), [
    r'From $U_3$ to $U_8$ there are 5 common differences: $5b = 31 - 11 = 20$, so $b = 4$.',
    r'$U_1 = U_3 - 2b = 11 - 8 = 3$.',
    r'$U_{12} = 3 + 11 \times 4 = 47$.'])
numeric(C, 'medium', r'In reinforcement learning, a discount factor of 0.8 produces the series $1 + 0.8 + 0.8^2 + 0.8^3 + \ldots$ What is its sum?',
        '5', 1 / (1 - F(8, 10)), [
    r'This is an infinite geometric series with $a = 1$ and $r = 0.8$. Because $|r| < 1$, the sum exists.',
    r'$S_\infty = \dfrac{a}{1 - r} = \dfrac{1}{0.2}$.',
    r'$= 5$.'])
numeric(C, 'challenging', r'Find the sum of the infinite geometric series $12 + 4 + \frac{4}{3} + \ldots$', '18',
        12 / (1 - F(1, 3)), [
    r'$a = 12$ and $r = \frac{4}{12} = \frac{1}{3}$.',
    r'$S_\infty = \dfrac{12}{1 - \frac{1}{3}} = \dfrac{12}{\frac{2}{3}}$.',
    r'$= 12 \times \frac{3}{2} = 18$.'])
numeric(C, 'challenging', 'Dimas saves Rp40,000 in the first month, and every month after that saves Rp15,000 more than the month before. How much has Dimas saved in total after 10 months?',
        '1,075,000', sum(40000 + 15000 * i for i in range(10)), [
    r'Arithmetic series: $a = 40{,}000$, $b = 15{,}000$, $n = 10$.',
    r'$S_{10} = \frac{10}{2}\big(2 \times 40{,}000 + 9 \times 15{,}000\big) = 5 \times 215{,}000$.',
    r'$= 1{,}075{,}000$ rupiah.'], unit='Rp')
numeric(C, 'challenging', r'A ball is dropped from a height of 9 m. On each bounce it rises to $\frac{2}{3}$ of its previous height. How many meters does the ball travel in total before it comes to rest?',
        '45', 9 + 2 * (9 * F(2, 3)) / (1 - F(2, 3)), [
    r'The first fall is 9 m. After that, the ball goes up and then down on every bounce, so each bounce height counts twice.',
    r'Bounce heights: $6 + 4 + \frac{8}{3} + \ldots$, an infinite series with sum $\dfrac{6}{1 - \frac{2}{3}} = 18$.',
    r'Total $= 9 + 2 \times 18 = 45$ m.'], unit='m')

# ---------------------------------------------------------------- Chapter 14
C = 14
choice(C, 'easy', r'Given $\mathbf{a} = (5, -2)$ and $\mathbf{b} = (-2, 7)$, find $\mathbf{a} + \mathbf{b}$.',
       [r'$(3, 5)$', r'$(7, -9)$', r'$(3, -9)$', r'$(-10, -14)$'], 0,
       tuple(sp.Matrix([5, -2]) + sp.Matrix([-2, 7])), [
    r'Add component by component: $(5 + (-2),\ -2 + 7)$.',
    r'The result is $(3, 5)$.'],
       values=[(3, 5), (7, -9), (3, -9), (-10, -14)])
choice(C, 'easy', r'Given $\mathbf{a} = (2, -5, 1)$, find $3\mathbf{a}$.',
       [r'$(6, -15, 3)$', r'$(5, -2, 4)$', r'$(6, -5, 1)$', r'$(6, 15, 3)$'], 0,
       tuple(3 * sp.Matrix([2, -5, 1])), [
    r'Multiply every component by 3: $(3 \times 2,\ 3 \times (-5),\ 3 \times 1)$.',
    r'The result is $(6, -15, 3)$.'],
       values=[(6, -15, 3), (5, -2, 4), (6, -5, 1), (6, 15, 3)])
numeric(C, 'easy', r'What is the length of the vector $(8, 15)$?', '17', sp.Matrix([8, 15]).norm(), [
    r'Length $= \sqrt{8^2 + 15^2} = \sqrt{64 + 225}$.',
    r'$= \sqrt{289} = 17$.'])
numeric(C, 'medium', r'What is the length of the vector $(4, 4, 7)$?', '9', sp.Matrix([4, 4, 7]).norm(), [
    r'In three-dimensional space: length $= \sqrt{4^2 + 4^2 + 7^2}$.',
    r'$= \sqrt{16 + 16 + 49} = \sqrt{81} = 9$.'])
numeric(C, 'medium', r'Compute $\mathbf{a} \cdot \mathbf{b}$ for $\mathbf{a} = (3, -2, 4)$ and $\mathbf{b} = (1, 5, 2)$.',
        '1', sp.Matrix([3, -2, 4]).dot(sp.Matrix([1, 5, 2])), [
    r'Multiply the matching components, then add: $3(1) + (-2)(5) + 4(2)$.',
    r'$= 3 - 10 + 8 = 1$.'])
choice(C, 'medium', r'The unit vector in the same direction as $(3, 4)$ is...',
       [r'$\left(\frac{3}{5}, \frac{4}{5}\right)$', r'$\left(\frac{3}{7}, \frac{4}{7}\right)$',
        r'$\left(\frac{4}{5}, \frac{3}{5}\right)$', r'$(1, 1)$'], 0,
       tuple(sp.Matrix([3, 4]) / sp.Matrix([3, 4]).norm()), [
    r'The length of $(3, 4)$ is $\sqrt{9 + 16} = 5$.',
    r'Divide every component by the length: $\left(\frac{3}{5}, \frac{4}{5}\right)$.',
    r'Check: $\left(\frac{3}{5}\right)^2 + \left(\frac{4}{5}\right)^2 = \frac{9}{25} + \frac{16}{25} = 1$.'],
       values=[(R(3, 5), R(4, 5)), (R(3, 7), R(4, 7)), (R(4, 5), R(3, 5)), (1, 1)])
choice(C, 'medium', r'Given $\mathbf{a} = (1, 4)$ and $\mathbf{b} = (3, -2)$, find $2\mathbf{a} - \mathbf{b}$.',
       [r'$(-1, 10)$', r'$(-1, 6)$', r'$(5, 6)$', r'$(-2, 10)$'], 0,
       tuple(2 * sp.Matrix([1, 4]) - sp.Matrix([3, -2])), [
    r'$2\mathbf{a} = (2, 8)$.',
    r'$2\mathbf{a} - \mathbf{b} = (2 - 3,\ 8 - (-2)) = (-1, 10)$.'],
       values=[(-1, 10), (-1, 6), (5, 6), (-2, 10)])
numeric(C, 'medium', r'For what value of $k$ is the vector $(k, 3)$ perpendicular to $(4, -2)$?', '3/2',
        sp.solve(4 * k - 6, k)[0], [
    r'Two vectors are perpendicular if their dot product is zero: $4k + 3(-2) = 0$.',
    r'$4k - 6 = 0$, so $k = \frac{6}{4} = \frac{3}{2}$.'],
        display=r'\frac{3}{2}', hint='Write a fraction (for example 5/2) or a decimal (for example 2.5).')
choice(C, 'challenging', r'What is the angle between $\mathbf{a} = (2, 0)$ and $\mathbf{b} = (1, \sqrt{3})$?',
       [r'$60^\circ$', r'$30^\circ$', r'$45^\circ$', r'$90^\circ$'], 0,
       sp.deg(sp.acos(sp.Matrix([2, 0]).dot(sp.Matrix([1, S(3)])) /
                      (sp.Matrix([2, 0]).norm() * sp.Matrix([1, S(3)]).norm()))), [
    r'$\mathbf{a} \cdot \mathbf{b} = 2(1) + 0(\sqrt{3}) = 2$.',
    r'$|\mathbf{a}| = 2$ and $|\mathbf{b}| = \sqrt{1 + 3} = 2$, so $\cos\theta = \frac{2}{2 \times 2} = \frac{1}{2}$.',
    r'The angle with $\cos\theta = \frac{1}{2}$ is $60^\circ$.'],
       values=[60, 30, 45, 90])
numeric(C, 'challenging', r'Compute the cosine similarity between $\mathbf{a} = (1, 4, 8)$ and $\mathbf{b} = (4, 1, 8)$, that is, $\dfrac{\mathbf{a} \cdot \mathbf{b}}{|\mathbf{a}|\,|\mathbf{b}|}$.',
        '8/9', sp.Matrix([1, 4, 8]).dot(sp.Matrix([4, 1, 8])) /
        (sp.Matrix([1, 4, 8]).norm() * sp.Matrix([4, 1, 8]).norm()), [
    r'$\mathbf{a} \cdot \mathbf{b} = 4 + 4 + 64 = 72$.',
    r'$|\mathbf{a}| = \sqrt{1 + 16 + 64} = \sqrt{81} = 9$, and $|\mathbf{b}| = 9$ too.',
    r'Cosine similarity $= \frac{72}{9 \times 9} = \frac{72}{81} = \frac{8}{9} \approx 0.89$. The value is close to 1, so the two vectors point in similar directions.'],
        display=r'\frac{8}{9}', hint=FRACTION_HINT)
