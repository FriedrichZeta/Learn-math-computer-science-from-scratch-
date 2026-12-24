# Tests the page's logic without a browser: runs the scripts of index.html in V8 (package
# py_mini_racer) with a fake DOM, and answers every question with the key (must be Correct)
# and with a wrong answer. Also tests the answer reader on English input.
# Run: python3 -I test_page.py   (after build.py)
import json
import re
import sys
from pathlib import Path

from py_mini_racer import MiniRacer

DIR = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(DIR))
from build import read_answer  # noqa: E402

# What a reader types, and the number it must mean (None: not a number).
CASES = [
    ('19,000', 19000), ('19000', 19000), ('19 000', 19000), ('Rp 19,000', 19000), ('Rp19,000', 19000),
    ('rp. 19,000', 19000), ('6,050,000', 6050000), ('1,234.5', 1234.5), ('+7', 7),
    ('2.5', 2.5), ('.5', 0.5), ('-.5', -0.5), ('0.375', 0.375), ('19.000', 19), ('10.39 m', 10.39),
    ('-4', -4), ('\u22124', -4), ('\u20134', -4), ('25%', 25), ('25 %', 25), ('180 seconds', 180), ('6 buses', 6),
    ('10 grams', 10), ('16 days', 16), ('30km', 30), ('13 cm', 13),
    ('-1/2', -0.5), ('\u22121/2', -0.5), ('3 / 4', 0.75), ('1 5/6', 11 / 6), ('-1 5/6', -11 / 6),
    ('1,000/4', 250), ('1.5/3', 0.5),
    # not English style, but only one reading is possible
    ('2,5', 2.5), ('3,32', 3.32), ('0,375', 0.375), (',5', 0.5), ('6.050.000', 6050000), ('1.234,5', 1234.5),
    # not numbers
    ('abc', None), ('', None), ('-', None), ('.', None), ('1/0', None), ('1 5/0', None), ('1/2/3', None),
    ('12,34,567', None), ('1.2.3', None), ('1,23.4', None), ('1234,567', None), ('x = 5', None),
]

html = (DIR / 'index.html').read_text(encoding='utf-8')
data, main = re.findall(r'<script>(.*?)</script>', html, re.S)
main = main.strip()[1:-1]  # remove the outer braces so that state can be reached
problems = []

for typed, expected in CASES:
    got = read_answer(typed)
    if (got is None) != (expected is None) or (got is not None and abs(float(got) - expected) > 1e-9):
        problems.append(f'build.py reads {typed!r} as {got}')

ctx = MiniRacer()
ctx.eval(r'''var stored={};
function El(id){return {id, innerHTML:'', textContent:'', value:'', disabled:false, style:{}, dataset:{},
 focus(){}, setSelectionRange(){}, scrollIntoView(){}, querySelectorAll(){return []}, querySelector(){return null}};}
var els={}; var document={getElementById(id){return els[id]||(els[id]=El(id));}};
var window={scrollTo(){}}; var localStorage={getItem(k){return stored[k]||null}, setItem(k,v){stored[k]=v}};
''')
try:
    ctx.eval(data)
    ctx.eval(main)
    ctx.eval('var CASES = ' + json.dumps(CASES) + ';')
    result = json.loads(ctx.eval(r'''
var rep=[];
function run(k, right){
  begin(k);
  for(let i=0;i<state.ids.length;i++){
    if(i>0) render(true);
    const q=BYID[state.ids[i]];
    if(!els.app.innerHTML.includes('Question '+(i+1)+' of')) rep.push('question view failed '+q.id);
    state.answers[q.id] = right ? (q.type==='choice'? q.correct : q.answer) : (q.type==='choice' ? (q.correct+1)%q.choices.length : '123456');
    checkAnswer();
    if(!els.app.innerHTML.includes(right?'>Correct<':'Not quite')) rep.push('feedback failed '+q.id);
    if(state.results[q.id]!==right) rep.push('wrong grading '+q.id+' '+q.answer);
    if(i<state.ids.length-1) state.i++; else finish();
  }
  if(!els.app.innerHTML.includes('Explanations by question')) rep.push('score page failed '+k);
}
if(!els.app.innerHTML.includes('Not tried yet')) rep.push('home page not shown at the start');
for(const c of Object.keys(DATA.titles)){ run(c,false); run(c,true); }
for(let n=0;n<30;n++){ run('mixed',true); if(state.ids.length!==20 || new Set(state.ids).size!==20 || new Set(state.ids.map(id=>BYID[id].chapter)).size!==14) rep.push('mixed review does not have 20 questions from 14 chapters'); }
showHome();
if(!els.app.innerHTML.includes('Best 10 of 10 · last 10')) rep.push('score not shown on the home page');
if(!stored[STORAGE_KEY]) rep.push('scores not saved');
for (const [typed,v] of CASES) {
  const got=readAnswer(typed);
  if (v===null ? Number.isFinite(got) : !(Math.abs(got-v)<=1e-9)) rep.push('page reads "'+typed+'" as '+got);
}
begin('2');
{ const q=QUESTIONS.find(q=>q.answer==='19,000'); state.i=state.ids.indexOf(q.id); state.answers[q.id]='abc'; checkAnswer();
  if(q.id in state.results) rep.push('unreadable input was graded');
  for(const [typed,ok] of [['Rp 19,000',true],['19000',true],['19.000',false],['19,001',false]]) if(isCorrect(q,typed)!==ok) rep.push('grading of "'+typed+'"'); }
JSON.stringify({questions: QUESTIONS.length, problems: rep})'''))
finally:
    ctx.close()
problems += result['problems']
print(json.dumps({'questions': result['questions'], 'parser_cases': len(CASES), 'problems': problems}))
sys.exit(1 if problems else 0)
