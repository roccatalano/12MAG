r"""12MAG S6 (2A Bivariate data, 2B Associations between two categorical variables) in the z10 slide standard.
Converted 21 Nov 2026 from tools/deck/l03/build.py (planner card gm12-u3-l03). Do Now slides and the written You trys 1, 4, 6 added 24 Nov
(taken from the deck saved on G: that day). Rebuilt 25 Nov from Rocco's slide-by-slide corrections (AOS 1\Chapter 2\Ch2 slides corrections.docx):
options down the page, question asked on its own line, colour-coded substitution with vertical working, guided New learning slides
that say what the tool is for, reports built from the template, You trys step through the template sentence by sentence.
python3 tools/deck/z10/s6_build.py  ->  lessons/S6-slides.html
Sources (verbatim; read from the PDFs on G: 15 Nov 2026):
- Do Now: VCAA 2024 Exam 1 Q7 (82%) · 2023 Exam 1 Q5 (84%) · 2024 Exam 2 Q1ai (100%) · 2024 Exam 2 Q1b (90%) (tools/vcaa_current_index.csv)
- APK: Cambridge U1&2 Chapter 2 skills checklist 2A #2 (canteen ratings) · Chapter 1 checklist 1A #1-#4 and Chapter 10 checklist 10A #1-#2
  (conversions both ways and rounding: Rocco, 25 Nov, wanted several back-and-forth conversions with decimal-place and significant-figure rounding)
- New learning: Cambridge U3&4 2A pp. 104-106, 2B pp. 108-117 (gun control, smoking tables; report wording)
- Examples: Cambridge U3&4 Examples 1-8 (pp. 105-117). Example 2 parts b-c and You try 2 parts b-c written for 12MAG (Rocco, 25 Nov: 'make it up if you want').
- You try: YT-2A-1 (written) · Edrolo U3&4 2C WE1, WE2 (p. 132) · YT-2B-4 (written) · Edrolo 2A WE4 (p. 110) · YT-2B-6 (written) · Edrolo 2A WE3 (p. 109), WE5 (pp. 110-111)
- Exits: Edrolo U3&4 2A Q11 = VCAA 2018 Exam 2 (Further) Core Q1d (report: average 1.9/2 = 94%)
         Edrolo U3&4 2A Q13 = VCAA 2021 Exam 1 (Further) Core Q3 (report: A 50%, B 13, C 28, D 1, E 8)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lib.deck import *
from lib.cat import *
from lib.assoc import *
lesson('2A Bivariate data · 2B Two categorical variables')

title_slide('Investigating associations between two categorical variables',
            ['2A Bivariate data – Classifying the variables (pp. 104–107)', '2B Investigating associations between categorical variables (pp. 108–119)'])
LI = ['To introduce bivariate data.', 'To be able to classify data as categorical or numerical.', 'To be able to identify explanatory and response variables.',
      'To be able to summarise data from two categorical variables using two-way frequency tables.', 'To be able to appropriately percentage two-way frequency tables.',
      'To be able to use a percentaged two-way frequency table to identify and describe an association between two categorical variables.']
SC = ['I can identify categorical and numerical variables in bivariate data.', 'I can identify explanatory and response variables.', 'I can construct a two-way frequency table.',
      'I can percentage a two-way frequency table.', 'I can describe an association from a percentaged two-way frequency table.',
      'I can construct a segmented bar chart from a percentaged two-way frequency table.', 'I can describe an association from a percentaged segmented bar chart.']
SEQ = ['Do Now: four VCAA questions', 'Activating prior knowledge', 'Key ideas and formulas', 'Bivariate data · Example 1', 'Explanatory and response variables · Examples 2, 3',
       'Two-way frequency tables · Example 4', 'Percentaged tables and associations · Examples 5, 6', 'Segmented bar charts · Examples 7, 8', 'Exit tasks', 'Check-in and coursework']
overview('2A–2B', LI, SC, SEQ, CG + ', 2A and 2B Learning intentions; success criteria: one per worked example', cols='1.1fr 1fr .9fr')

VC = 'VCAA {} General Mathematics Exam {} Q{}; % from the examiner report. Working by teacher.'
Z = r'$z = \dfrac{x - \bar{x}}{s}$'

# ---- Do Now (retrieval: 1F, 1H)
# 'Easier with CAS' card (Rocco, 9 Dec): its own step, between the working and the answer
def cas_card(cmd, res, how):
    S[-1] = S[-1].replace('<div class="st zs final ', '<div class="st zcasc"><div class="zcah">Easier with CAS</div>'
        f'<div class="zcr"><code>{cmd}</code> <span class="zcn">→ {res}</span></div><div class="zcr zcw">{how}</div></div><div class="st zs final ', 1)
CALC = 'Type it into the Calculator (TI-Nspire) or Main (ClassPad) screen'
OPTDIST['1 of 4'] = [5, 9, 82, 4]
S.append(qslide('dn', '1 of 4', 'Review of 1H', 'VCAA 2024 Exam 1 Q7',
    '<span id="d1q">' + ASK(f'Fiona plays nine holes of golf each week, and records her <i>score</i>.<br>Her mean score for all rounds in 2024 is {HL(0, "55.7")}<br>'
                            f'In one round, when she recorded a score of {HL(1, "48")}, her standardised score was {HL(2, "<i>z</i> = −1.75")}',
                            'The standard deviation for <i>score</i> in 2024 is') + '</span>',
    '<div class="kf">' + Z + '</div><div class="kx"><b>Use it when</b> you know three of <i>z</i>, <i>x</i>, <i>x̄</i>, <i>s</i>.<br>Substitute, then solve for the fourth.</div>', [(r'Start with the formula: ' + Z, None),
        (r'Substitute: $' + CB('-1.75', 'g') + r' = \dfrac{' + CB('48', 'b') + ' - ' + CB('55.7') + r'}{s}$', 'hl:d1q:0 hl:d1q:1:b hl:d1q:2:g'),
        (r'Solve: $-1.75 = \dfrac{-7.7}{s}$', 'hl:d1q:0 hl:d1q:1:b hl:d1q:2:g'),
        (r'$s = \dfrac{-7.7}{-1.75}$', 'hl:d1q:0 hl:d1q:1:b hl:d1q:2:g'),
        (r'$s = 4.4$', 'hl:d1q:0 hl:d1q:1:b hl:d1q:2:g')],
    'the standard deviation is 4.4', VC.format(2024, 1, 7), marks=1, vcaa=82, figw='1fr',
    opts=[('A', '1.1'), ('B', '2.3'), ('C', '4.4'), ('D', '6.95')], key='C'))
cas_card('solve(−1.75=(48−55.7)/s, s)', 's = 4.4', 'TI-Nspire: menu → Algebra → Solve · ClassPad: Action → Advanced → solve')
OPTDIST['2 of 4'] = [4, 84, 6, 4, 1]
S.append(qslide('dn', '2 of 4', 'Review of 1H', 'VCAA 2023 Exam 1 Q5',
    '<span id="d2q">' + ASK(f'The heights of a group of Year 8 students have a mean of {HL(0, "163.56 cm")} and a standard deviation of {HL(1, "8.14 cm")}.<br>'
                            f'One student’s height has a standardised <i>z</i>-score of {HL(2, "−0.85")}.',
                            'This student’s height, in centimetres, is closest to') + '</span>',
    '<div class="kf">' + r'$x = \bar{x} + z \times s$' + '</div><div class="kx"><b>Use it when</b> you know <i>z</i>, <i>x̄</i> and <i>s</i>.<br>It is the <i>z</i>-score formula rearranged for <i>x</i>.</div>', [(r'Start with the formula: $x = \bar{x} + z \times s$', None),
        (r'Substitute: $x = ' + CB('163.56') + ' + (' + CB('-0.85', 'g') + r') \times ' + CB('8.14', 'b') + '$', 'hl:d2q:0 hl:d2q:1:b hl:d2q:2:g'),
        (r'Simplify: $x = 163.56 - 6.919$', 'hl:d2q:0 hl:d2q:1:b hl:d2q:2:g'),
        (r'$x = 156.64$', 'hl:d2q:0 hl:d2q:1:b hl:d2q:2:g')],
    'the student’s height is closest to 156.6 cm', VC.format(2023, 1, 5), marks=1, vcaa=84, figw='1fr',
    opts=[('A', '155.4'), ('B', '156.6'), ('C', '162.7'), ('D', '170.5'), ('E', '171.7')], key='B'))
cas_card('163.56+(−0.85)×8.14', '156.64', CALC)
MG = [(1928, '1.94'), (1932, '1.97'), (1936, '2.03'), (1948, '1.98'), (1952, '2.04'), (1956, '2.12'), (1960, '2.16'), (1964, '2.18'), (1968, '2.24'), (1972, '2.23'), (1976, '2.25'),
      (1980, '2.36'), (1984, '2.35'), (1988, '2.38'), (1992, '2.34'), (1996, '2.39'), (2000, '2.35'), (2004, '2.36'), (2008, '2.36'), (2012, '2.33'), (2016, '2.38'), (2020, '2.37')]
MGT = lambda id_: ''.join(f'<table class="ztab zmg" id="{id_}{h}"><tr><th><i>year</i></th>' + ''.join(f'<td>{y}</td>' for y, _ in MG[a:a + 11]) + '</tr><tr><th><i>Mgold</i> (m)</th>'
                          + ''.join(f'<td data-i="{y}">{v}</td>' for y, v in MG[a:a + 11]) + '</tr></table>' for h, a in ((0, 0), (1, 11)))
MGC = 'Table 1 lists the Olympic year, <i>year</i>, and the gold medal-winning height for the men’s high jump, <i>Mgold</i>, in metres, for each Olympic Games held from 1928 to 2020.<br>No Olympic Games were held in 1940 or 1944, and the 2020 Olympic Games were held in 2021.'
S.append(qslide('dn', '3 of 4', 'Review of 1F', 'VCAA 2024 Exam 2 Q1ai',
    ASK(MGC + '<div class="zgapt"><b>Table 1</b>' + MGT('d3t') + '</div>', 'For the data in Table 1, determine:<br><b>i.</b> the maximum <i>Mgold</i> in metres'),
    '<div class="kf">Max = largest value</div><div class="kx"><b>Check both halves</b> of the table.<br>Give the units (m).</div>', [('Scan: both <i>Mgold</i> rows', None), ('Largest: 2.39 m (1996)', 'hl:d3t1:1996')],
    '2.39 m', VC.format(2024, 2, '1ai'), marks=1, vcaa=100, figw='1.5fr', cls='d3s', ans_do='hl:d3t1:1996'))
S.append(qslide('dn', '4 of 4', 'Review of 1H', 'VCAA 2024 Exam 2 Q1b',
    '<span id="d4q">' + ASK('<div class="zgapt"><b>Table 1</b>' + MGT('d4t') + '</div>' + f'The mean of these <i>Mgold</i> values is {HL(0, "2.23 m")}, and the standard deviation is {HL(1, "0.15 m")}.',
                            f'Calculate the standardised <i>z</i>-score for the 2000 <i>Mgold</i> of {HL(2, "2.35&nbsp;m")}.') + '</span>',
    '<div class="kf">' + Z + '</div><div class="kx"><b>Use it when</b> you know <i>x</i>, <i>x̄</i> and <i>s</i>.<br>A positive <i>z</i> means above the mean.</div>', [(r'Start with the formula: ' + Z, None),
        (r'Substitute: $z = \dfrac{' + CB('2.35', 'g') + ' - ' + CB('2.23') + '}{' + CB('0.15', 'b') + '}$', 'hl:d4q:0 hl:d4q:1:b hl:d4q:2:g hl:d4t1:2000'),
        (r'Simplify: $z = \dfrac{0.12}{0.15}$', 'hl:d4q:0 hl:d4q:1:b hl:d4q:2:g hl:d4t1:2000'),
        (r'$z = 0.8$', 'hl:d4q:0 hl:d4q:1:b hl:d4q:2:g hl:d4t1:2000')],
    '<i>z</i> = 0.8', VC.format(2024, 2, '1b'), marks=1, vcaa=90, figw='1.5fr', cls='d3s'))
cas_card('(2.35−2.23)/0.15', '0.8', CALC)

# ---- APK 1: Cambridge U1&2 2A #2
CN = 'bad, bad, ok, ok, good, bad, good, ok, ok, ok, bad, ok, bad, good, good, good, good, bad, ok, ok'.split(', ')
S.append(qslide('apk', '1 of 2', 'What do you remember?', 'Cambridge U1&amp;2 · 2A #2',
    ASK('Twenty students rated their school canteen as bad, ok or good, giving the following data:' + chips('cn', CN), 'Construct a percentage frequency table.'),
    '<div class="kf">' + r'% $= \dfrac{\text{count}}{\text{total}} \times 100$' + '</div><div class="kx"><b>Count</b> each category first.<br>The %s must add to 100.</div>',
    [('Count: bad 6, ok 8, good 6', 'hv:cn:bad:hy tf:cnt:n0 hv:cn:ok:hb tf:cnt:n1 hv:cn:good:hg tf:cnt:n2'), ('Total: 20', 'tf:cnt:nT'),
     (r'bad: $\dfrac{6}{20} \times 100 = 30$', 'tf:cnt:p0'), (r'ok: $\dfrac{8}{20} \times 100 = 40$', 'tf:cnt:p1'),
     (r'good: $\dfrac{6}{20} \times 100 = 30$', 'tf:cnt:p2'), ('Check: 30 + 40 + 30 = 100', 'tf:cnt:pT')],
    '&larr; the completed table', CG12 + ', Chapter 2 skills checklist 2A #2. Working by teacher.',
    fig=freq_table('cnt', 'Rating', [('bad', 6, '30'), ('ok', 8, '40'), ('good', 6, '30')], (20, '100'), '%'), figw='1fr', cls='apk2s', twoside=True))
# ---- APK 2: conversions both ways + rounding (Cambridge U1&2 checklists 1A #1-#4, 10A #1-#2)
PQ = [('a', 'What is ¾ as a percentage?', '75%'), ('b', 'What is 0.67 as a percentage?', '67%'), ('c', 'What is 40% as a fraction?', '⅖'), ('d', 'What is 85% as a decimal?', '0.85'), ('e', 'Round 307.509 to 2 decimal places.', '307.51'), ('f', 'Round 307.509 to 2 significant figures.', '310')]
PQT = ('<table class="ztab zft zpq2" id="pq"><tr><th></th><th class="l">Question</th><th>Answer</th></tr>'
       + ''.join(f'<tr><th>{l}</th><td class="l">{q}</td><td><span data-f="{l}">{a}</span></td></tr>' for l, q, a in PQ) + '</table>')
PW = {'a': ['$\\dfrac{3}{4} = 0.75$', '$0.75 \\times 100 = 75$'], 'b': ['$0.67 \\times 100 = 67$'], 'c': ['$40\\% = \\dfrac{40}{100} = \\dfrac{2}{5}$'], 'd': ['$85 \\div 100 = 0.85$'], 'e': ['3rd decimal place is 9: round up'], 'f': ['Next digit is 7: round up']}
def pcard(l, q, a):
    return (f'<div class="zpc"><div class="zpch"><span class="zpl">{l}</span>{q}</div>'
            + ''.join(st(w) for w in PW[l]) + st(f'{a}', final=True) + '</div>')
S.append(f'<section class="slide z ex k-apk zpg6"><div class="bar"><span class="tag">{TAGS["apk"]} 2 of 2</span><h1>Percentages, decimals and rounding</h1><span class="sub zpill">Cambridge U1&amp;2 · 1A, 10A</span></div>'
    '<div class="zpgt">' + ki('Key idea · converting', '<div class="kf">× 100 ⇄ ÷ 100</div><div class="kx"><b>Fractions</b>: divide first.<br>Round at the end.</div>') + ki('Key idea · rounding', '<div class="kf">Next digit ≥ 5 → up</div><div class="kx"><b>dp</b>: digits after the point<br><b>sf</b>: from the first non&#8209;zero digit</div>') + '</div>'
    '<div class="zpgg">' + ''.join(pcard(l, q, a) for l, q, a in PQ) + '</div>'
    + foot(CG12 + ', Chapter 1 skills checklist 1A #1–#4 and Chapter 10 checklist 10A #1–#2. Working by teacher.') + '</section>')

# ---- Key ideas
keyslide('2A–2B',
    [('Bivariate data', 'two variables recorded for each individual (subject)'),
     ('Explanatory variable (EV)', 'the variable we expect to explain or predict the other one'),
     ('Response variable (RV)', 'the variable whose value we explain or predict'),
     ('Two-way frequency table', 'counts how often each PAIR of categories occurs: EV labels the columns, RV labels the rows'),
     ('Association', 'knowing the EV category changes the percentages of the RV'),
     ('Segmented bar chart', 'a picture of a percentaged two-way table: one 100% bar per EV category')],
    [('Column percentage', r'$\dfrac{\text{cell frequency}}{\text{column total}} \times 100\%$'),
     ('Report template', '<b>1</b> In this sample, a higher percentage of <i>EV group A</i> than <i>EV group B</i> were <i>RV row</i>: X% compared with Y%. <b>2</b> This indicates that <i>RV</i> is associated with <i>EV</i>.'),
     ('Check', 'each column of a percentaged table adds to 100%')],
    CG + ', 2A pp. 105–106, 2B pp. 109–116')

# ---- NL: bivariate data: what kind of variables, and what display (redesigned 25 Nov)
GRID = ('<table class="zkind" id="kg"><tr><th></th><th class="zk1">Categorical</th><th class="zk1">Numerical</th></tr>'
        '<tr><th class="zk1">Categorical</th><td data-i="cc"><b>two categorical</b><span>residence (city, country) · votes Greens (yes, no)</span><em>two-way table · segmented bar chart</em></td>'
        '<td data-i="cn"><b>one of each</b><span>treatment (new, old) · time to work (minutes)</span><em>parallel dot plots · boxplots</em></td></tr>'
        '<tr><th class="zk1">Numerical</th><td data-i="nc"><b>one of each</b><span>(same as above)</span><em></em></td>'
        '<td data-i="nn"><b>two numerical</b><span>hours studied · test score (%)</span><em>scatterplot</em></td></tr></table>')
# redesigned 9 Dec (Rocco): two steps, sort then pair, plus a COPY box (model: 10MAG L03 teach slides)
# redesigned 9 Dec (Rocco): sort, then pair. One card style, rows aligned across both columns.
_ax = '<line x1="50" y1="8" x2="50" y2="140" stroke="#1f2a44" stroke-width="2"/><line x1="50" y1="140" x2="285" y2="140" stroke="#1f2a44" stroke-width="2"/>'
_yl = lambda t: f'<text x="14" y="74" font-size="13" fill="#1f2a44" text-anchor="middle" transform="rotate(-90 14 74)">{t}</text>'
_xl = lambda t: f'<text x="168" y="178" font-size="13" fill="#1f2a44" text-anchor="middle" font-weight="700">{t}</text>'
def sv_seg(xl, cats=('city', 'country'), lt='Greens voter', lv=('yes', 'no')):
    return ('<svg viewBox="0 0 340 185" class="bvsv">' + _ax + _yl('percentage (%)')
          + ''.join(f'<rect x="{x}" y="8" width="55" height="{a}" fill="#f2c200"/><rect x="{x}" y="{8+a}" width="55" height="{132-a}" fill="#4a7fd4"/>' for x, a in ((80, 45), (180, 90)))
          + f'<text x="107" y="156" font-size="13" fill="#1f2a44" text-anchor="middle">{cats[0]}</text><text x="207" y="156" font-size="13" fill="#1f2a44" text-anchor="middle">{cats[1]}</text>'
          + f'<text x="243" y="14" font-size="10" font-weight="700" fill="#1f2a44">{lt}</text><rect x="245" y="20" width="10" height="10" fill="#4a7fd4"/><text x="259" y="29" font-size="11" fill="#1f2a44">{lv[0]}</text><rect x="245" y="36" width="10" height="10" fill="#f2c200"/><text x="259" y="45" font-size="11" fill="#1f2a44">{lv[1]}</text>'
          + _xl(xl) + '</svg>')
def _box(y, q0, q1, m, q3, q4, c):
    return (f'<line x1="{q0}" y1="{y}" x2="{q1}" y2="{y}" stroke="#1f2a44" stroke-width="2"/><line x1="{q3}" y1="{y}" x2="{q4}" y2="{y}" stroke="#1f2a44" stroke-width="2"/>'
            f'<rect x="{q1}" y="{y-16}" width="{q3-q1}" height="32" fill="{c}" stroke="#1f2a44" stroke-width="2"/><line x1="{m}" y1="{y-16}" x2="{m}" y2="{y+16}" stroke="#1f2a44" stroke-width="3"/>')
def sv_box(yl, groups, xl):
    return ('<svg viewBox="0 0 300 185" class="bvsv">' + _ax + _yl(yl) + _box(45, 65, 100, 125, 150, 205, '#cfe0fb') + _box(105, 95, 140, 170, 205, 270, '#cfe0fb')
          + f'<text x="44" y="49" font-size="13" fill="#1f2a44" text-anchor="end">{groups[0]}</text><text x="44" y="109" font-size="13" fill="#1f2a44" text-anchor="end">{groups[1]}</text>'
          + _xl(xl) + '</svg>')
def sv_sca(xl, yl):
    return ('<svg viewBox="0 0 300 185" class="bvsv">' + _ax + _yl(yl)
          + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#3aa35b" stroke="#1f2a44" stroke-width="1.2"/>' for x, y in ((70,122),(90,115),(105,118),(125,98),(140,103),(160,86),(175,82),(190,74),(210,64),(225,57),(245,46),(265,36),(150,92),(200,78)))
          + _xl(xl) + '</svg>')
SV_SEG = sv_seg('place of residence')
SV_BOX = sv_box('type of vehicle', ('car', 'bus'), 'time to work (minutes)')
SV_SCA = sv_sca('hours studied', 'test score (%)')
BVP = lambda c, h, ex, disp, svg: f'<div class="bvp {c}">' + st(f'<div class="bvph"><b>{h}</b><span>{ex}</span></div>') + st(f'<div class="bvar">↓</div><div class="bvpg"><em>{disp}</em>{svg}</div>') + '</div>'
# ---- Drag-and-drop sort slides (Rocco, 9 Dec; modelled on his 10MAG L03 stem-and-leaf drag). Pairs verbatim from Mathspace 2.01.
DDJS = r"""<script>(function(){if(window.zdd)return;window.zdd=1;
function sc(el){var s=el.closest('.slide');return s?s.getBoundingClientRect().width/s.offsetWidth||1:1}
function dragify(c,onDrop){var sx,sy,d=false;c.style.touchAction='none';
 c.addEventListener('pointerdown',function(e){d=true;sx=e.clientX;sy=e.clientY;c.setPointerCapture(e.pointerId);c.style.transition='none';c.style.zIndex=50;c.classList.add('up');e.stopPropagation();e.preventDefault()});
 c.addEventListener('pointermove',function(e){if(!d)return;var k=sc(c);c.style.transform='translate('+(e.clientX-sx)/k+'px,'+(e.clientY-sy)/k+'px)'});
 c.addEventListener('pointerup',function(e){if(!d)return;d=false;c.classList.remove('up');c.style.visibility='hidden';var h=document.elementFromPoint(e.clientX,e.clientY);c.style.visibility='';c.style.zIndex='';
  if(!onDrop(h&&h.closest('.ddbin'))){c.style.transition='transform .35s ease';c.style.transform='';c.classList.add('shake');setTimeout(function(){c.classList.remove('shake')},600)}});
 c.addEventListener('click',function(e){e.stopPropagation()})}
function init(w){var D=JSON.parse(w.dataset.items),ev=w.dataset.kind=='ev',pile=w.querySelector('.ddpile'),fb=w.querySelector('.ddfb'),n=0,left=0;
 function chip(t,k,bin){var c=document.createElement('div');c.className='ddchip '+k;c.textContent=t;bin.querySelector('.ddin').appendChild(c)}
 function say(ok,t){fb.className='ddfb '+(ok?'ok':'no');fb.textContent=t}
 function next(){pile.innerHTML='';if(n>=D.length){say(true,'All sorted!');return}var it=D[n],card=document.createElement('div');card.className='ddcard';
  if(!ev){card.innerHTML='<b>'+it.a+'</b><i>and</i><b>'+it.b+'</b>';var f=function(bin){if(!bin)return false;if(bin.dataset.k==it.k){chip(it.a+' · '+it.b,it.k,bin);say(true,'✔ '+it.why);n++;next();return true}say(false,'✗ Not that one. What type is each variable?');return false};card._go=[[card,it.k,f]];dragify(card,f)}
  else{card.innerHTML='<i>Drag each variable to EV or RV</i>';left=2;card._go=[];[it.a,it.b].forEach(function(v){var c=document.createElement('div');c.className='ddv';c.textContent=v;card.appendChild(c);var want=(v==it.ev)?'ev':'rv';
   var f=function(bin){if(!bin)return false;if(bin.dataset.k==want){c.remove();chip(v,want,bin);say(true,'✔ '+(want=='ev'?v+' explains the other':v+' responds'));if(--left==0){n++;next()}return true}say(false,'✗ Which one depends on the other?');return false};
   card._go.push([c,want,f]);dragify(c,f)});card._go.sort(function(x,y){return x[1]=='ev'?-1:1})}
  pile.appendChild(card)}
 function reset(){n=0;w.querySelectorAll('.ddin').forEach(function(x){x.innerHTML=''});fb.className='ddfb';fb.textContent=w.dataset.hint;next()}
 w.querySelector('.ddrs').addEventListener('click',function(e){e.stopPropagation();reset()});
 var hand=w.querySelector('.ddhand'),busy=0;
 function demo1(instant,done){var card=pile.firstChild;if(!card||!card._go){done&&done();return}var q=card._go.slice();
  (function one(){var g=q.shift();if(!g){done&&done();return}var el=g[0],bin=w.querySelector('.ddbin[data-k="'+g[1]+'"]');
   if(instant){g[2](bin);one();return}
   var k=sc(w),wr=w.getBoundingClientRect(),er=el.getBoundingClientRect(),br=bin.querySelector('.ddin').getBoundingClientRect();
   var dx=(br.left+br.width/2-(er.left+er.width/2))/k,dy=(br.top+20-(er.top+er.height/2))/k;
   var hx=(er.left-wr.left+er.width/2)/k,hy=(er.top-wr.top+er.height/2)/k;
   hand.style.transition='none';hand.style.left=hx+'px';hand.style.top=hy+'px';hand.style.transform='';hand.style.opacity=1;
   setTimeout(function(){el.classList.add('up');hand.classList.add('grab');el.style.zIndex=50;
    setTimeout(function(){el.style.transition='transform 1.1s cubic-bezier(.45,.05,.35,1)';hand.style.transition='transform 1.1s cubic-bezier(.45,.05,.35,1)';
     el.style.transform='translate('+dx+'px,'+dy+'px)';hand.style.transform='translate('+dx+'px,'+dy+'px)';
     setTimeout(function(){el.classList.remove('up');hand.classList.remove('grab');hand.style.opacity=0;g[2](bin);setTimeout(one,450)},1200)},350)},250)})()}
 function sync(){var want=w.querySelectorAll('.dddemo.show').length;
  if(want<w._done){w._done=0;reset();for(var i=0;i<want;i++)demo1(true);w._done=want;return}
  if(want>w._done&&!busy){busy=1;w._done++;demo1(false,function(){busy=0;sync()})}}
 w._done=0;new MutationObserver(sync).observe(w,{subtree:true,attributes:true,attributeFilter:['class']});
 w.addEventListener('pointerdown',function(e){e.stopPropagation()});w.addEventListener('click',function(e){e.stopPropagation()});
 fb.textContent=w.dataset.hint;next()}
function go(){document.querySelectorAll('.dd').forEach(init)}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',go);else go()})();</script>"""
import json as _json
def dd(kind, items, bins, hint):
    b = ''.join(f'<div class="ddbin {k}" data-k="{k}"><div class="ddh">{h}</div>{sk}<div class="ddin"></div></div>' for k, h, sk in bins)
    return (DDJS + f'<div class="dd ix dd{kind}" data-kind="{kind}" data-hint="{hint}" data-items=\'{_json.dumps(items, ensure_ascii=False)}\'>'
            + st('', cls='dddemo') + st('', cls='dddemo') + '<div class="ddhand">✋</div>'
            + '<div class="ddtop"><div class="ddpile"></div><div class="ddfb"></div><button class="ddrs">Reset</button></div>'
            + f'<div class="ddbins">{b}</div></div>')
S.append(nl_slide('Bivariate data: three kinds',
    '<b>Bivariate data</b>: two variables recorded for each person. The pair of variable types decides the display.',
    '<div class="bv3">'
    + BVP('bvy', 'Two categorical', 'place of residence and Greens voter', 'segmented bar chart', SV_SEG)
    + BVP('bvb', 'One of each', 'type of vehicle and time to work', 'parallel boxplots', SV_BOX)
    + BVP('bvgr', 'Two numerical', 'hours studied and test score', 'scatterplot', SV_SCA)
    + '</div>',
    CG + ', 2A pp. 104–105 (examples from p. 104)'))
S.append(nl_slide('Which graph?',
    '<span class="ddi">✋ Drag each card into its bin.</span> Watch the first two, then you try.',
    dd('g', [dict(a='Gender', b='Music preference', k='sy', why='two categorical: segmented bar chart'),
             dict(a='Day of the week', b='Petrol prices', k='sb', why='one of each: parallel boxplots'),
             dict(a='Amount of fertiliser used on a plant (g)', b='Height of the plant (cm)', k='sg', why='two numerical: scatterplot'),
             dict(a='Age of car', b='Car’s value', k='sg', why='two numerical: scatterplot'),
             dict(a='Speed of the wind', b='Height of the kite', k='sg', why='two numerical: scatterplot'),
             dict(a='Number of soft drinks consumed per week', b='Number of fillings in students’ teeth', k='sg', why='two numerical: scatterplot')],
       [('sy', 'segmented bar chart', '<div class="ddsk">' + SV_SEG + '</div>'), ('sb', 'parallel boxplots', '<div class="ddsk">' + SV_BOX + '</div>'), ('sg', 'scatterplot', '<div class="ddsk">' + SV_SCA + '</div>')],
       'Drag the card to a graph.'),
    'Mathspace U3&amp;4, 2.01 Response and explanatory variables, Example 2 and Q4, 9, 12, 14, 15 (variable pairs). Working by teacher.'))
KI_BIV = '<div class="kf">Measured → numerical</div><div class="kx"><b>Grouped</b> → categorical<br>(even with number codes)</div>'
_bare = lambda v: _re.sub(r'<rect x="245"[^>]*/>', '', _re.sub(r'<text[^>]*>.*?</text>', '', v)).replace('viewBox="0 0 300 185"', 'viewBox="40 0 250 150"')
def twos(kind, num, title, pill, stem, parts, src):
    """a/b/c Example or You try (Rocco, 9 Dec): stem + key idea on top, one tall card per part.
    parts: (letter, question, [(variable, type)], answer, (graph name, svg)). Click: key idea, then per part: tags, answer."""
    tag = lambda v, t: f'<span class="vtag {"vn" if t[0] == "n" else "vc"}"><b>{v}</b> → {t}</span>'
    cards = ''.join(f'<div class="zpc3"><div class="zpch"><span class="zpl">{l}</span>{q}</div>'
                    + st('<div class="vtags">' + ''.join(tag(v, t) for v, t in vs) + '</div>')
                    + st('<div class="zgph"><em>' + g[0] + '</em>' + g[1] + '</div>')
                    + st(a, final=True) + '</div>' for l, q, vs, a, g in parts)
    TAGS_ = {'ex': 'Example', 'yt': 'You try'}
    S.append(f'<section class="slide z ex{" yt" if kind == "yt" else ""} k-{kind} zabc"><div class="bar{" ytb" if kind == "yt" else ""}"><span class="tag">{TAGS[kind]} {num}</span><h1>{title}</h1><span class="sub zpill">{pill}</span></div>'
             f'<div class="zabct"><div class="zask">{stem}</div></div><div class="zabcg">' + cards + '</div>' + foot(src) + '</section>')
import re as _re
STEM1 = 'For each of the following questions, determine if they involve investigating associations between<div class="zopts"><span>one numerical variable and one categorical variable</span> or <span>two categorical variables</span> or <span>two numerical variables</span>.</div>'
twos('ex', 1, 'Identifying associations as categorical or numerical', 'Cambridge · Example 1', STEM1,
    [('a', 'Are younger people (age measured in years) more likely to believe in astrology (measured as ‘yes’ or ‘no’) than older people?', [('age', 'numerical'), ('belief in astrology', 'categorical')], 'one numerical and one categorical', ('parallel boxplots', sv_box('belief in astrology', ('yes', 'no'), 'age (years)'))),
     ('b', 'Do people who weigh more (weight measured in kg) tend to have higher blood pressure (blood pressure measured in mmHg)?', [('weight', 'numerical'), ('blood pressure', 'numerical')], 'two numerical', ('scatterplot', sv_sca('weight (kg)', 'blood pressure (mmHg)'))),
     ('c', 'Are people who have a driver’s licence (measured as ‘yes’ or ‘no’) more likely to be in favour of lowering the driving age (measured as ‘yes’ or ‘no’)?', [('driver’s licence', 'categorical'), ('lower driving age', 'categorical')], 'two categorical', ('segmented bar chart', sv_seg('driver’s licence', ('yes', 'no'), 'lower age', ('yes', 'no'))))],
    CG + ', 2A Example 1 (p. 105).')
twos('yt', 1, 'Identifying associations as categorical or numerical', 'Written for 12MAG', STEM1,
    [('a', 'Are students who catch public transport to school (measured as ‘yes’ or ‘no’) more likely to support a later school start time (measured as ‘for’ or ‘against’)?', [('public transport', 'categorical'), ('later start', 'categorical')], 'two categorical', ('segmented bar chart', sv_seg('public transport', ('yes', 'no'), 'later start', ('for', 'against')))),
     ('b', 'Do students who play a team sport (measured as ‘yes’ or ‘no’) tend to run 100 m faster (time measured in seconds)?', [('team sport', 'categorical'), ('100 m time', 'numerical')], 'one numerical and one categorical', ('parallel boxplots', sv_box('team sport', ('yes', 'no'), '100 m time (seconds)'))),
     ('c', 'Do taller students (height measured in cm) tend to have a longer arm span (measured in cm)?', [('height', 'numerical'), ('arm span', 'numerical')], 'two numerical', ('scatterplot', sv_sca('height (cm)', 'arm span (cm)')))],
    'YT-2A-1: written for 12MAG (mirrors Cambridge 2A Example 1). Working by teacher.')

# ---- NL: EV and RV (redesigned 25 Nov: a test to find which variable depends on which)
S.append(nl_slide('Explanatory and response variables',
    'In bivariate data one variable usually <b>explains</b> the other.',
    '<div class="ev3">'
    + st('<div class="evc2 evb"><b>Explanatory variable</b><span class="cE">EV</span><em>the cause or predictor</em></div>')
    + st('<div class="evarr"><span>a change in the <b class="cE">EV</b></span><svg viewBox="0 0 200 24"><path d="M4 12H184" stroke="#1d2b53" stroke-width="4"/><path d="M180 2L198 12L180 22Z" fill="#1d2b53"/></svg><span>explains a change in the <b class="cR">RV</b></span></div>')
    + st('<div class="evc2 evr"><b>Response variable</b><span class="cR">RV</span><em>the outcome</em></div>') + '</div>'
    + '<div class="ev2">'
    + st('<div class="bvpg"><em>Two-way table</em><table class="ztab evtab"><tr><th class="evc"></th><th class="evh">EV category 1</th><th class="evh">EV category 2</th></tr><tr><th class="rvh">RV category 1</th><td>…</td><td>…</td></tr><tr><th class="rvh">RV category 2</th><td>…</td><td>…</td></tr></table><div class="evcap"><b class="cE">EV</b> across the top · <b class="cR">RV</b> down the side</div></div>')
    + st('<div class="bvpg"><em>Scatterplot</em><div class="evsc">' + sv_sca('EV: hours studied', 'RV: test score') + '</div><div class="evcap"><b class="cE">EV</b> on the horizontal axis · <b class="cR">RV</b> on the vertical axis</div></div>')
    + '</div>',
    CG + ', 2A pp. 105–106'))
S.append(nl_slide('EV or RV?',
    '<span class="ddi">✋ Drag each card into its bin.</span> Watch the first two, then you try.',
    dd('ev', [dict(a='Number of ice cream cones sold', b='Temperature', ev='Temperature'),
              dict(a='Revenue from a show', b='Ticket sales', ev='Ticket sales'),
              dict(a='Sea temperature', b='Amount of healthy coral', ev='Sea temperature'),
              dict(a='Height of the ball', b='Time', ev='Time'),
              dict(a='People’s age', b='Time they spend exercising each day', ev='People’s age'),
              dict(a='The amount of materials needed for costumes', b='The number of performers in the musical', ev='The number of performers in the musical')],
       [('ev', 'Explanatory variable (EV)', ''), ('rv', 'Response variable (RV)', '')],
       'Drag both variables.'),
    'Mathspace U3&amp;4, 2.01 Response and explanatory variables, Example 1 and Q5, 7, 8, 11, 13 (variable pairs). Working by teacher.'))
def abc(kind, num, title, pill, stem, parts, src, ki_=None):
    """a/b/c cards (Rocco, 9 Dec). parts: (letter, question, [step html], answer). Each step is one click; the answer drops in last."""
    cards = ''.join(f'<div class="zpc3"><div class="zpch"><span class="zpl">{l}</span>{q}</div>' + ''.join(st(x) for x in xs) + st(a, final=True) + '</div>' for l, q, xs, a in parts)
    top = f'<div class="zabct{" zabk" if ki_ else ""}"><div class="zask">{stem}</div>' + (ki('Key idea', ki_) if ki_ else '') + '</div>'
    S.append(f'<section class="slide z ex{" yt" if kind == "yt" else ""} k-{kind} zabc"><div class="bar{" ytb" if kind == "yt" else ""}"><span class="tag">{TAGS[kind]} {num}</span><h1>{title}</h1><span class="sub zpill">{pill}</span></div>'
             + top + '<div class="zabcg">' + cards + '</div>' + foot(src) + '</section>')
GA = lambda n, svg: f'<div class="zga"><em>{n}</em>{svg}</div>'
EVt = lambda v: f'<span class="vtag vn"><b>EV</b> → {v}</span>'
RVt = lambda v: f'<span class="vtag vg"><b>RV</b> → {v}</span>'
TEST = lambda a, b, ok: f'<div class="ztest">Does <i>{a}</i> depend on <i>{b}</i>? <b class="{"zok2" if ok else "zno2"}">{"✓" if ok else "✗"}</b></div>'
KI_SC = '<div class="kf">EV → horizontal axis</div><div class="kx"><b>RV → vertical axis</b><br>We predict the RV from the EV.</div>'
KI_TW = '<div class="kf">EV → columns</div><div class="kx"><b>RV → rows.</b> Count each pair.<br>Totals add to the sample size.</div>'
KI_SB = '<div class="kf">One 100% bar per EV</div><div class="kx"><b>Segments = RV categories.</b><br>Each segment ends at the running total.</div>'
KI_RD = '<div class="kf">Compare one segment</div><div class="kx"><b>Heights differ → associated.</b><br>Quote both percentages.</div>'
KI_EV = '<div class="kf">Does RV depend on EV?</div><div class="kx"><b>Say it both ways round.</b><br>Keep the one that makes sense.</div>'
abc('ex', 2, 'Identifying the response and explanatory variables', 'Cambridge · Example 2',
    'Which is the response variable (RV) and which is the explanatory variable (EV)?',
    [('a', 'We wish to investigate the question, ‘Does the time it takes a student to get to school depend on their mode of transport?’ The variables here are <i>time</i> and <i>mode of transport</i>.',
      [TEST('time', 'mode of transport', True) + TEST('mode of transport', 'time', False), '<div class="vtags">' + EVt('mode of transport') + RVt('time') + '</div>'], GA('parallel boxplots', sv_box('mode of transport', ('car', 'walk'), 'time'))),
     ('b', 'Does a person’s <i>blood pressure</i> depend on their <i>age</i>?',
      [TEST('blood pressure', 'age', True) + TEST('age', 'blood pressure', False), '<div class="vtags">' + EVt('age') + RVt('blood pressure') + '</div>'], GA('scatterplot', sv_sca('age', 'blood pressure'))),
     ('c', 'Is the <i>number of umbrellas sold</i> on a day related to the <i>amount of rain</i> that falls?',
      [TEST('umbrellas sold', 'rain', True) + TEST('rain', 'umbrellas sold', False), '<div class="vtags">' + EVt('amount of rain') + RVt('umbrellas sold') + '</div>'], GA('scatterplot', sv_sca('amount of rain', 'umbrellas sold')))],
    CG + ', 2A Example 2 (p. 106). Parts b and c written for 12MAG (Rocco, 25 Nov).', KI_EV)
abc('yt', 2, 'Identifying the response and explanatory variables', 'Edrolo 2C WE1',
    'Identify the response variable, <i>RV</i>, and the explanatory variable, <i>EV</i>.',
    [('a', 'The following question was posed: ‘Can the <i>number of ice creams sold</i> be predicted from the <i>temperature</i>?’',
      [TEST('ice creams sold', 'temperature', True), '<div class="vtags">' + EVt('temperature') + RVt('ice creams sold') + '</div>'], GA('scatterplot', sv_sca('temperature', 'ice creams sold'))),
     ('b', 'Does the <i>time spent on a phone</i> each night depend on a student’s <i>year level</i>?',
      [TEST('time on phone', 'year level', True), '<div class="vtags">' + EVt('year level') + RVt('time on phone') + '</div>'], GA('parallel boxplots', sv_box('year level', ('11', '12'), 'time on phone'))),
     ('c', 'Can a car’s <i>fuel used</i> on a trip be predicted from the <i>distance travelled</i>?',
      [TEST('fuel used', 'distance', True), '<div class="vtags">' + EVt('distance travelled') + RVt('fuel used') + '</div>'], GA('scatterplot', sv_sca('distance travelled', 'fuel used')))],
    ED + ', 2C Worked example 1 (p. 132). Parts b and c written for 12MAG (Rocco, 25 Nov). Working by teacher.', KI_EV)
AX = lambda id_, xl, yl: scat(id_, [], (0, 10, 2), (0, 10, 2), xl, yl, w=440, h=300)
S.append(qslide('ex', 3, 'Identifying the response and explanatory variables', 'Cambridge · Example 3',
    ASK('Can we predict people’s height (in cm) from their wrist measurement? The variables in this investigation are <i>height</i> and <i>wrist measurement</i>.',
        'Which is the response variable (RV) and which is the explanatory variable (EV)?'),
    KI_SC,
    [('Key words: “predict <i>height</i> from <i>wrist</i>”', None),
     ('EV: <i>wrist measurement</i> (we predict FROM it)', ''),
     ('RV: <i>height</i> (what we predict)', '')],
    '<span class="zkb">EV: <i>wrist measurement</i></span><br><span class="zkg">RV: <i>height</i></span>', CG + ', 2A Example 3 (p. 106; axes drawn for 12MAG)',
    fig=AX('e3s', 'wrist measurement (EV)', 'height (RV)'), figw='.9fr', twoside=True))
SP = [(0, 98), (1, 90), (2, 110), (3, 122), (4, 125), (5, 130), (6, 137), (7, 145), (8, 166), (9, 192), (10, 188)]
S.append(qslide('yt', 3, 'Identifying the response and explanatory variables', 'Edrolo 2C WE2',
    ASK('A study was conducted on the association between <i>daily sugar intake</i> and the <i>number of soft drinks consumed per week</i>. The following scatterplot displays the data that was collected.',
        'Identify the response variable, <i>RV</i>, and the explanatory variable, <i>EV</i>.'),
    KI_SC,
    [('Horizontal axis: soft drinks per week → EV', ''), ('Vertical axis: daily sugar intake → RV', '')],
    '<span class="zkg">RV: <i>daily sugar intake</i></span><br><span class="zkb">EV: <i>number of soft drinks consumed per week</i></span>',
    ED + ', 2C Worked example 2 (p. 132; scatterplot redrawn). Working by teacher.',
    fig=scat('y3s', SP, (0, 10, 2), (0, 200, 50), 'number of soft drinks consumed per week', 'daily sugar intake (g)', w=500, h=340), figw='1fr', twoside=True))

# ---- NL: two-way frequency table (rethought 25 Nov: what it is for, then build it)
GT = twoway('gt', 'Attitude to gun control', 'Residence', ['Country', 'City'], [('For', [('a', '32'), ('b', '30')]), ('Against', [('c', '26'), ('d', '12')])],
            total=[('g', '58'), ('h', '42'), ('i', '100')], totcol=[('e', '62'), ('f', '38')])
GL = ('<ul class="zul zgl" id="gl"><li data-i="0"><b>32</b> country people are for gun control</li><li data-i="1"><b>30</b> city people are for gun control</li>'
      '<li data-i="2"><b>26</b> country people are against gun control</li><li data-i="3"><b>12</b> city people are against gun control</li></ul>')
S.append(nl_slide('Two-way frequency tables: what are they for?',
    'Two <b>categorical</b> variables? A two-way table <b>counts how many people have each PAIR of categories</b>, so we can see whether the two variables are linked.',
    '<div class="cols" style="grid-template-columns:1fr 1.05fr"><div class="col"><div class="zctx">100 people: where they live and their attitude to gun control</div>' + GL
    + st('Layout: EV (<i>residence</i>) across the columns · RV (<i>attitude</i>) down the rows', do='hl:gt:ev:b hl:gt:rv:g', cls='stp zwl')
    + st('Cell: people with both categories · country and for = 32', do='hl:gl:0 hl:gt:0 tf:gt:a', cls='stp zwl')
    + st('Fill: the other three pairs', do='tf:gt:a,b,c,d', cls='stp zwl')
    + st('Totals: rows and columns both add to 100 ✓', do='tf:gt:a,b,c,d,e,f,g,h,i', cls='stp zwl')
    + '</div><div class="col zc">' + GT + '<div class="zcap">Next: is attitude linked to residence? Raw counts can’t say yet: there are more country people (58) than city people (42).</div></div></div>',
    CG + ', 2B pp. 109–110'))
ST = [('Female', 'Yes'), ('Male', 'Yes'), ('Female', 'No'), ('Female', 'Yes'), ('Male', 'No'), ('Male', 'Yes'), ('Female', 'Yes'), ('Male', 'No'), ('Female', 'No'), ('Female', 'Yes')]
STT = lambda id_, data, rng, h=('<i>Gender</i>', '<i>University</i>'): (f'<table class="ztab zsm2" id="{id_}"><tr><th>Student</th><th>{h[0]}</th><th>{h[1]}</th></tr>'
                                                                       + ''.join(f'<tr data-i="{i}"><td>{i+1}</td><td>{data[i][0]}</td><td>{data[i][1]}</td></tr>' for i in rng) + '</table>')
idx = lambda data, a, b: ','.join(str(i) for i, r in enumerate(data) if r == (a, b))
W4 = twoway('w4', 'University', 'Gender', ['Male', 'Female'], [('Yes', [('a', '2'), ('b', '4')]), ('No', [('c', '2'), ('d', '2')])],
            total=[('g', '4'), ('h', '6'), ('i', '10')], totcol=[('e', '6'), ('f', '4')])
H4 = lambda t, c='': f'hl:s4a:{t}{c} hl:s4b:{t}{c}'
S.append(qslide('ex', 4, 'Constructing a two-way frequency table', 'Cambridge · Example 4',
    ASK('The following data were obtained when a sample of ten Year 9 students were asked if they intended to go to university (<i>university</i>). The gender of the student was also recorded.',
        'Create a two-way frequency table from these data.'),
    KI_TW,
    ['Variables: <i>gender</i> = EV (columns) · <i>university</i> = RV (rows)',
     ('Male, Yes: students 2, 6 → 2', H4(idx(ST, 'Male', 'Yes')) + ' tf:w4:a'),
     ('Female, Yes: students 1, 4, 7, 10 → 4', H4(idx(ST, 'Female', 'Yes'), ':b') + ' tf:w4:a,b'),
     ('Male, No: students 5, 8 → 2', H4(idx(ST, 'Male', 'No'), ':g') + ' tf:w4:a,b,c'),
     ('Female, No: students 3, 9 → 2', H4(idx(ST, 'Female', 'No')) + ' tf:w4:a,b,c,d'),
     ('Totals: rows 6, 4 · columns 4, 6 · total 10 ✓', 'tf:w4:a,b,c,d,e,f,g,h,i')],
    'Male: 2 yes, 2 no · Female: 4 yes, 2 no', CG + ', 2B Example 4 (pp. 110–111)',
    fig=f'<div class="zfigc"><div class="zrowc">{STT("s4a", ST, range(5))}{STT("s4b", ST, range(5, 10))}</div>{W4}</div>', figw='1fr', cls='tight', twoside=True))
PT4 = [('Far', 'Yes'), ('Near', 'No'), ('Far', 'Yes'), ('Near', 'No'), ('Far', 'No'), ('Near', 'Yes'), ('Far', 'Yes'), ('Near', 'No'), ('Far', 'Yes'), ('Far', 'No')]
Y4T = twoway('y4t', 'Public transport', 'Distance', ['Near', 'Far'], [('Yes', [('a', '1'), ('b', '4')]), ('No', [('c', '3'), ('d', '2')])],
             total=[('g', '4'), ('h', '6'), ('i', '10')], totcol=[('e', '5'), ('f', '5')])
H4y = lambda t, c='': f'hl:s5a:{t}{c} hl:s5b:{t}{c}'
S.append(qslide('yt', 4, 'Constructing a two-way frequency table', 'Written for 12MAG',
    ASK('The following data were obtained when a sample of ten Year 12 students were asked if they usually catch public transport to school (<i>public transport</i>). How far each student lives from school (<i>distance</i>: near or far) was also recorded.',
        'Create a two-way frequency table from these data.'),
    KI_TW,
    ['Variables: <i>distance</i> = EV (columns) · <i>public transport</i> = RV (rows)',
     ('Yes: near 1 (student 6) · far 4 (students 1, 3, 7, 9)', H4y(idx(PT4, 'Near', 'Yes')) + ' ' + H4y(idx(PT4, 'Far', 'Yes'), ':b') + ' tf:y4t:a,b'),
     ('No: near 3 (students 2, 4, 8) · far 2 (students 5, 10)', H4y(idx(PT4, 'Near', 'No'), ':g') + ' ' + H4y(idx(PT4, 'Far', 'No')) + ' tf:y4t:a,b,c,d'),
     ('Totals: rows 5, 5 · columns 4, 6 · total 10 ✓', 'tf:y4t:a,b,c,d,e,f,g,h,i')],
    'Near: 1 yes, 3 no · Far: 4 yes, 2 no', 'YT-2B-4: written for 12MAG (mirrors Cambridge 2B Example 4). Working by teacher.',
    fig=f'<div class="zfigc"><div class="zrowc">{STT("s5a", PT4, range(5), ("<i>Distance</i>", "<i>Public transport</i>"))}{STT("s5b", PT4, range(5, 10), ("<i>Distance</i>", "<i>Public transport</i>"))}</div>{Y4T}</div>',
    figw='1fr', cls='tight', twoside=True))

# ---- NL: percentaged tables and association (simplified 25 Nov)
GT2 = twoway('gt2', 'Attitude to gun control', 'Residence', ['Country', 'City'], [('For', ['32', '30']), ('Against', ['26', '12'])], total=['58', '42', '100'], totcol=['62', '38'], cls='zsm')
PT = twoway('pt', 'Attitude to gun control', 'Residence (%)', ['Country', 'City'], [('For', [('a', '55.2%'), ('b', '71.4%')]), ('Against', [('c', '44.8%'), ('d', '28.6%')])], total=['100%', '100%'], cls='zsm')
S.append(nl_slide('Is there an association? Compare percentages',
    '<b>Association</b> = knowing someone’s EV category changes the chance of their RV category. To see it fairly, turn each <b>column</b> into percentages.',
    '<div class="cols" style="grid-template-columns:1fr 1fr"><div class="col zc">' + GT2 + '<div style="height:10px"></div>' + PT + '</div><div class="col">'
    + st('Why %: 58 country vs 42 city people, so raw counts aren’t fair', do='hl:gt2:900,901', cls='stp zwl')
    + st(r'Country: $\dfrac{32}{58} \times 100 = 55.2\%$ for', do='hl:gt2:0,900 tf:pt:a,c', cls='stp zwl')
    + st(r'City: $\dfrac{30}{42} \times 100 = 71.4\%$ for', do='hl:gt2:1,901:b tf:pt:a,b,c,d', cls='stp zwl')
    + st('Compare: one row, “for”: 71.4% vs 55.2%', do='tf:pt:a,b,c,d hl:pt:l0 hl:pt:0,1', cls='stp zwl')
    + st('Decide: clearly different → associated (about the same → not)', do='tf:pt:a,b,c,d hl:pt:l0 hl:pt:0,1', cls='stp zwl') + '</div></div>',
    CG + ', 2B pp. 112–113'))

def tplw(id_, toks):  # the report template shown from the start in the working column, filled by the steps (Rocco, 25 Nov)
    return '<div class="zpart ztplw"><div class="ztph">Report template</div>' + report(id_, toks) + '</div>'
W5 = twoway('w5', 'University', 'Gender', ['Male', 'Female'], [('Yes', ['50', '54']), ('No', ['55', '41'])], total=['105', '95', '200'], totcol=['104', '96'], cls='zsm')
W5P = twoway('w5p', 'University', 'Gender (%)', ['Male', 'Female'], [('Yes', [('a', '47.6%'), ('b', '56.8%')]), ('No', [('c', '52.4%'), ('d', '43.2%')])], total=['100.0%', '100.0%'], cls='zsm')
KI_ASSOC = '<div class="kf">% down each EV column</div><div class="kx"><b>Compare one row.</b><br>Clearly different % → associated.</div>'
S.append(qslide('ex', 5, 'Describing an association from a percentaged table (2 × 2)', 'Cambridge · Example 5',
    ASK('Are males and females in Year 9 equally likely to indicate an intention to go to university? Data from interviews with 200 Year 9 students are summarised in the following table.',
        'Write a brief report addressing this question and quoting appropriate percentages.'),
    KI_ASSOC,
    [tplw('w5r', ['In this sample of ', ('a', '200 Year 9 students'), ', a greater proportion of ', ('b', 'females'), ' than ', ('c', 'males'), ' (', ('d', '56.8%'), ' compared with ', ('e', '47.6%'),
                  ') were intending to go to university. There ', ('f', 'is'), ' an association between ', ('g', 'gender'), ' and ', ('h', 'intention to go to university'), '.']),
     (r'Male: $\dfrac{50}{105} \times 100 = 47.6\%$ yes', 'hl:w5:0,900 tf:w5p:a,c'),
     (r'Female: $\dfrac{54}{95} \times 100 = 56.8\%$ yes', 'hl:w5:1,901:b tf:w5p:a,b,c,d'),
     ('Sentence 1: the sample, then compare the Yes row', 'tf:w5p:a,b,c,d hl:w5p:0,1 tf:w5r:a,b,c,d,e'),
     ('Sentence 2: 56.8% vs 47.6% clearly differ → associated', 'tf:w5p:a,b,c,d tf:w5r:a,b,c,d,e,f,g,h')],
    'males 47.6% vs females 56.8%: associated', CG + ', 2B Example 5 (p. 114, report verbatim)',
    fig='<div class="zfigc">' + W5 + W5P + '</div>', figw='.75fr', cls='tight zs16', ans_do='tf:w5p:a,b,c,d tf:w5r:a,b,c,d,e,f,g,h', twoside=True))
Y4 = twoway('y4', 'preference', 'age', ['under 20', '%', '20 and over', '%'], [('hardcopy', ['20', '56%', '15', '75%']), ('digital', ['16', '44%', '5', '25%'])], total=['36', '100%', '20', '100%'])
S.append(qslide('yt', 5, 'Describing an association from a percentaged two-way table', 'Edrolo 2A WE4',
    ASK('A group of people were surveyed on their <i>preference</i> towards reading hardcopy or digital books. Their <i>age</i> (under 20, 20 and over) was recorded along with their book <i>preference</i> (hardcopy, digital). The results were displayed in a two-way percentage frequency table.',
        'Is there an association between <i>age</i> and <i>preference</i>? Justify your answer by quoting appropriate percentages.'),
    KI_ASSOC,
    [('Compare: hardcopy row, 56% (under 20) vs 75% (20 and over)', 'hl:y4:1 hl:y4:3:b'),
     ('Sentence 1: In this sample, a higher percentage of people aged 20 and over than people under 20 prefer hardcopy books: 75% compared with 56%.', 'hl:y4:1 hl:y4:3:b'),
     ('Sentence 2: This indicates that <i>preference</i> is associated with <i>age</i>.', 'hl:y4:1 hl:y4:3:b')],
    'Yes: 75% vs 56% prefer hardcopy, so <i>preference</i> and <i>age</i> are associated.', ED + ', 2A Worked example 4 (p. 110). Working by teacher.',
    fig=Y4, figw='.9fr', cls='tight', twoside=True))
W6 = twoway('w6', 'Interest in sport', 'Age group (%)', ['Under 18 years', '19–25 years', '26–35 years', '36–50 years'],
            [('High', ['56.5', '50.2', '40.7', '35.0']), ('Medium', ['30.1', '34.4', '36.8', '44.7']), ('Low', ['13.4', '15.4', '22.5', '20.3'])], total=['100.0'] * 4, cls='zsm')
S.append(qslide('ex', 6, 'Describing associations from a percentaged table (3 × 3)', 'Cambridge · Example 6',
    '<span id="e6q">' + ASK(f'A survey was conducted with 1000 males under 50 years old. As part of this survey, they were asked to rate their {HL("v1", "interest in sport")} as ‘high’, ‘medium’, or ‘low’. Their {HL("v2", "age group")} was also recorded as ‘under 18’, ‘19–25’, ‘26–35’ and ‘36–50’. The results are displayed in the table.',
                            '<b>a</b> Which is the explanatory variable, <i>interest in sport</i> or <i>age group</i>?<br><b>b</b> Is there an association between <i>interest in sport</i> and <i>age group</i>? Write a brief response quoting appropriate percentages.') + '</span>',
    KI_ASSOC,
    [tplw('w6r', [('a', 'There is an association between the level of interest in sport and age.'), ' ', ('b', 'A high level of interest in sport is seen to decrease steadily across the age categories'),
                  ' ', ('c', 'from 56.5% for under 18 years, 50.2% for 19–25 years, 40.7% for 26–35 years to, at its lowest, 35% for 36–50 years.')]),
     ('a: <i>interest in sport</i> depends on <i>age group</i> → EV = <i>age group</i>', 'hl:w6:ev:b'),
     ('b: compare the High row: 56.5 → 50.2 → 40.7 → 35.0', 'hl:w6:l0 hl:w6:0,1,2,3 tf:w6r:a,b'),
     ('Write: quote all four percentages', 'hl:w6:l0 hl:w6:0,1,2,3 tf:w6r:a,b,c')],
    'EV = age group · associated', CG + ', 2B Example 6 (pp. 115–116)',
    fig=W6, figw='1fr', cls='tight', ans_do='hl:w6:l0 hl:w6:0,1,2,3 tf:w6r:a,b,c', twoside=True))
Y6 = twoway('y6', 'Social media use', 'Year level (%)', ['Year 7–8', 'Year 9–10', 'Year 11–12'],
            [('Daily', ['48.0', '62.5', '75.0']), ('Weekly', ['32.0', '25.0', '18.5']), ('Rarely', ['20.0', '12.5', '6.5'])], total=['100.0'] * 3, cls='zsm')
S.append(qslide('yt', 6, 'Describing associations from a percentaged table (3 × 3)', 'Written for 12MAG',
    ASK('A survey was conducted with 600 secondary school students. As part of this survey, they were asked how often they use social media: ‘daily’, ‘weekly’ or ‘rarely’. Their year level was also recorded as ‘Year 7–8’, ‘Year 9–10’ or ‘Year 11–12’. The results are displayed in the table.',
        '<b>a</b> Which is the explanatory variable, <i>social media use</i> or <i>year level</i>?<br><b>b</b> Is there an association between <i>social media use</i> and <i>year level</i>? Write a brief response quoting appropriate percentages.'),
    KI_ASSOC,
    [('a: <i>social media use</i> depends on <i>year level</i> → EV = <i>year level</i>', 'hl:y6:ev:b'),
     ('b: compare the Daily row: 48.0 → 62.5 → 75.0', 'hl:y6:l0 hl:y6:0,1,2'),
     ('Sentence 1: There is an association between social media use and year level.', 'hl:y6:l0 hl:y6:0,1,2'),
     ('Sentence 2: Daily use increases steadily across the year levels, from 48.0% for Year 7–8, to 62.5% for Year 9–10, to 75.0% for Year 11–12.', 'hl:y6:l0 hl:y6:0,1,2')],
    'a: <i>year level</i> · b: associated, daily use rises 48.0% → 75.0%', 'YT-2B-6: written for 12MAG (mirrors Cambridge 2B Example 6). Working by teacher.',
    fig=Y6, figw='1fr', cls='tight', ans_do='hl:y6:l0 hl:y6:0,1,2', twoside=True))

# ---- NL: segmented bar chart (25 Nov: what it is for; everything fits)
SM = twoway('smt', 'Smoking status', 'Education level (%)', ['Year 9 or less', 'Year 10 or 11', 'Year 12', 'University'],
            [('Smoker', ['34.0', '31.7', '26.5', '18.4']), ('Past smoker', ['36.0', '33.8', '30.9', '28.0']), ('Never smoked', ['30.0', '34.5', '42.6', '53.6'])], total=['100.0'] * 4, cls='zxs')
SMG = schart('smg', [('Yr 9 or less', [34.0, 36.0, 30.0]), ('Yr 10 or 11', [31.7, 33.8, 34.5]), ('Yr 12', [26.5, 30.9, 42.6]), ('University', [18.4, 28.0, 53.6])],
             ['Smoker', 'Past smoker', 'Never smoked'], 100, 20, 'Percentage', 'Level of education', h=330)
ALLS = 'bg:smg:0,1,2,10,11,12,20,21,22,30,31,32 lg:smg'
S.append(nl_slide('Segmented bar charts: a picture of the percentaged table',
    'A <b>segmented bar chart</b> draws a percentaged two-way table: <b>one 100% bar per EV column</b>, cut into RV segments. If the segments change height from bar to bar, the variables are <b>associated</b>.',
    '<div class="cols" style="grid-template-columns:.95fr 1.05fr"><div class="col">' + SM
    + st('Axes: EV (<i>education</i>) across · 0–100% up', do='ax:smg', cls='stp zwl')
    + st('Bar 1: Year 9 or less · 34.0, 36.0, 30.0', do='ax:smg hl:smt:0,100,200 bg:smg:0,1,2', cls='stp zwl')
    + st('Rest: the other three columns, then the key', do='ax:smg ' + ALLS, cls='stp zwl')
    + st('Read: smokers fall 34.0% → 18.4% as education rises → associated', do='ax:smg ' + ALLS + ' hl:smg:0,10,20,30 hl:smt:l0', cls='stp zwl')
    + '</div><div class="col zc">' + SMG + '</div></div>', CG + ', 2B pp. 115–116 (smoking table and chart)'))
ALLW7 = 'ax:w7g bg:w7g:0,1,2,10,11,12,20,21,22,30,31,32 lg:w7g'
W7T = twoway('w7', 'Interest in sport', 'Age group (%)', ['Under 18', '19–25', '26–35', '36–50'],
             [('High', ['56.5', '50.2', '40.7', '35.0']), ('Medium', ['30.1', '34.4', '36.8', '44.7']), ('Low', ['13.4', '15.4', '22.5', '20.3'])], total=['100.0'] * 4, cls='zxs')
S.append(qslide('ex', 7, 'Constructing a segmented bar chart', 'Cambridge · Example 7',
    'Construct a segmented bar chart to display the association <i>interest in sport</i> and <i>age group</i> displayed in the table in Example 6.',
    KI_SB,
    [('Axes: <i>age group</i> (EV) across · 0–100% up', 'ax:w7g'), ('Under 18: High to 56.5 · Medium to 86.6 · Low to 100', 'ax:w7g hl:w7:0,100,200 bg:w7g:0,1,2'),
     ('19–25: 50.2 · 84.6 · 100', 'ax:w7g hl:w7:1,101,201 bg:w7g:0,1,2,10,11,12'), ('Then: 26–35, 36–50 and the key', 'hl:w7:2,102,202,3,103,203 ' + ALLW7)],
    'one 100% bar per age group, cut into High · Medium · Low', CG + ', 2B Example 7 (pp. 116–117)',
    fig='<div class="zfigc">' + W7T + schart('w7g', [('Under 18', [56.5, 30.1, 13.4]), ('19–25', [50.2, 34.4, 15.4]), ('26–35', [40.7, 36.8, 22.5]), ('36–50', [35.0, 44.7, 20.3])],
        ['High', 'Medium', 'Low'], 100, 20, 'Interest in sport (%)', 'Age group (years)', h=300) + '</div>', figw='1.15fr', cls='tight', ans_do=ALLW7, twoside=True))
HT_ = twoway('y7t', 'height', 'year level', ['Year 11', 'Year 12'], [('short', ['15%', '20%']), ('average', ['20%', '30%']), ('tall', ['65%', '50%'])], total=['100%', '100%'], cls='zsm')
S.append(qslide('yt', 7, 'Constructing a percentage segmented bar chart', 'Edrolo 2A WE3',
    ASK('A group of students in Year 11 and Year 12 were asked to describe their <i>height</i> as ‘short’, ‘average’ or ‘tall’. Their responses, as well as their <i>year level</i>, were recorded in the following percentage frequency table.',
        'Use the frequency table to construct a percentage segmented bar chart.'),
    KI_SB,
    [('Axes: <i>year level</i> (EV) across · 0–100% up', 'ax:y7g'),
     ('Year 11: short ends at 15 · average at 35 · tall at 100', 'ax:y7g hl:y7t:0,100,200 bg:y7g:0,1,2'),
     ('Year 12: short ends at 20 · average at 50 · tall at 100 · add a key', 'ax:y7g hl:y7t:1,101,201 bg:y7g:0,1,2,10,11,12 lg:y7g')],
    'one 100% bar per year level, cut into short · average · tall', ED + ', 2A Worked example 3 (p. 109). Working by teacher.',
    fig='<div class="zfigc">' + HT_ + schart('y7g', [('Year 11', [15, 20, 65]), ('Year 12', [20, 30, 50])], ['short', 'average', 'tall'], 100, 20, 'frequency (%)', 'year level', h=300) + '</div>',
    figw='.9fr', cls='tight', ans_do='ax:y7g bg:y7g:0,1,2,10,11,12 lg:y7g', twoside=True))
S.append(qslide('ex', 8, 'Identifying and describing associations from a segmented bar chart', 'Cambridge · Example 8',
    ASK('The percentaged segmented bar chart below shows the association between <i>preferred holiday</i> (country or coast) and <i>age group</i> (under 40, 40 or over) for a sample of 800 visitors to a travel website.',
        'Does the percentaged segmented bar chart support the contention there is an association between <i>preferred holiday</i> and <i>age group</i>?'),
    KI_RD,
    [tplw('w8r', ['There ', ('a', 'is'), ' an association between the ', ('b', 'holiday preference'), ' and ', ('c', 'age'), '. Those aged under forty are more likely to choose a coastal holiday (',
                  ('d', '75%'), ') than those aged forty or over (', ('e', '60%'), ').']),
     ('Compare: coast segment, 75% (under 40) vs 60% (40 and over)', 'hl:w8g:0 hl:w8g:10:b tf:w8r:d,e'),
     ('Decide: different heights → associated', 'hl:w8g:0 hl:w8g:10:b tf:w8r:a,b,c,d,e')],
    'coast 75% vs 60%: associated', CG + ', 2B Example 8 (p. 117)',
    fig=schart('w8g', [('under 40', [75, 25]), ('40 and over', [60, 40])], ['coast', 'country'], 100, 20, 'Preferred holiday (%)', 'Age group', full=True, h=320), figw='.85fr', cls='tight',
    ans_do='hl:w8g:0 hl:w8g:10:b tf:w8r:a,b,c,d,e', twoside=True))
S.append(qslide('yt', 8, 'Describing an association from a percentage segmented bar chart', 'Edrolo 2A WE5',
    ASK('A large group of people between the ages of 18 and 25 were asked what their current <i>employment status</i> was. They were classified as either ‘employed’ or ‘unemployed’. Their <i>age</i> was also recorded and classified as ‘18–21’ or ‘22–25’. The results have been displayed in a percentage segmented bar chart.',
        'Is there an association between <i>employment status</i> and <i>age</i>? Justify your answer by quoting appropriate percentages.'),
    KI_RD,
    [('Compare: employed segment, 40% (18–21) vs 75% (22–25)', 'hl:y8g:0 hl:y8g:10:b'),
     ('Sentence 1: In this sample, a higher percentage of 22–25 year olds than 18–21 year olds were employed: 75% compared with 40%.', 'hl:y8g:0 hl:y8g:10:b'),
     ('Sentence 2: This indicates that <i>employment status</i> is associated with <i>age</i>.', 'hl:y8g:0 hl:y8g:10:b')],
    'Yes: 75% vs 40% employed, so <i>employment status</i> and <i>age</i> are associated.', ED + ', 2A Worked example 5 (pp. 110–111). Working by teacher.',
    fig=schart('y8g', [('18–21', [40, 60]), ('22–25', [75, 25])], ['employed', 'unemployed'], 100, 20, 'frequency (%)', 'age', full=True, h=320), figw='.85fr', cls='tight',
    ans_do='hl:y8g:0 hl:y8g:10:b', twoside=True))

# ---- Exits
UK = [('Belfast', 'high', 'small', 52), ('Edinburgh', 'high', 'small', 43), ('London', 'high', 'large', 40), ('Manchester', 'high', 'large', 44), ('Brighton and Hove', 'high', 'small', 35), ('Bournemouth', 'high', 'small', 36),
      ('Sheffield', 'medium', 'small', 36), ('Hull', 'medium', 'small', 40), ('Bristol', 'medium', 'small', 39), ('Newcastle-Sunderland', 'medium', 'large', 34), ('Leicester', 'medium', 'small', 36), ('Liverpool', 'medium', 'large', 29),
      ('Swansea', 'low', 'small', 30), ('Glasgow', 'low', 'large', 34), ('Cardiff', 'low', 'small', 31), ('Nottingham', 'low', 'small', 31), ('Birmingham-Wolverhampton', 'low', 'large', 29), ('Leeds-Bradford', 'low', 'large', 31),
      ('Portsmouth', 'low', 'small', 27), ('Southampton', 'low', 'small', 30), ('Reading', 'low', 'small', 31), ('Coventry', 'low', 'small', 30), ('Stoke-on-Trent', 'low', 'small', 29)]
UKT = lambda id_, rng: (f'<table class="ztab zuk" id="{id_}"><tr><th><i>City</i></th><th><i>Congestion level</i></th><th><i>Size</i></th><th><i>Increase in travel time</i> (min/day)</th></tr>'
                        + ''.join(f'<tr data-i="{i}"><td>{UK[i][0]}</td><td>{UK[i][1]}</td><td>{UK[i][2]}</td><td>{UK[i][3]}</td></tr>' for i in rng) + '</table>')
ukl = lambda c, s: ','.join(str(i) for i, r in enumerate(UK) if r[1] == c and r[2] == s)
HU = lambda c, s, col='': f'hl:u1:{ukl(c, s)}{":" + col if col else ""} hl:u2:{ukl(c, s)}{":" + col if col else ""}'
X1 = twoway('x1t', 'Congestion level', 'City size', ['Small', 'Large'], [('high', ['4', ('a', '2')]), ('medium', [('b', '4'), ('c', '2')]), ('low', [('d', '8'), ('e', '3')])], total=['16', ('f', '7')])
S.append(qslide('exit', '1 of 2', 'Show what you know', 'VCAA 2018 Exam 2 Q1d',
    ASK('The data in Table 1 relates to the impact of traffic congestion in 2016 on travel times in 23 cities in the United Kingdom (UK). The four variables in this data set are: <i>city</i> – name of city · <i>congestion level</i> – traffic congestion level (high, medium, low) · <i>size</i> – size of city (large, small) · <i>increase in travel time</i> – increase in travel time due to traffic congestion (minutes per day).'
        f'<div class="zgapt"><b>Table 1</b><div class="zrowc zukw">{UKT("u1", range(12))}{UKT("u2", range(12, 23))}</div></div>',
        'Use the data in Table 1 to complete the following two-way frequency table, Table 2.'),
    '<div class="kf">Count each pair</div><div class="kx"><b>Check:</b> the total = the number of cities.</div>',
    ['<div class="zpart zt2"><b>Table 2</b>' + X1 + '</div>',
     ('High and large: London, Manchester → 2', HU('high', 'large') + ' tf:x1t:a'),
     ('Medium, low: small 4, 8 · large 2, 3', HU('medium', 'small', 'b') + ' ' + HU('medium', 'large', 'g') + ' ' + HU('low', 'small', 'b') + ' ' + HU('low', 'large', 'g') + ' tf:x1t:a,b,c,d,e'),
     ('Total: large 2 + 2 + 3 = 7 · 16 + 7 = 23 ✓', 'tf:x1t:a,b,c,d,e,f')],
    'red values in Table 2', ED + ', 2A Q11 (VCAA 2018 Further Mathematics Exam 2 Core Q1d); % = average 1.9 out of 2 from the examiner report.',
    figw='1.55fr', marks=2, vcaa=94, cls='tight zs16 x1s', ans_do='tf:x1t:a,b,c,d,e,f'))
OT = lambda d, i, t: (f'<table class="ztab zot"><tr><th></th><th>Under 55</th><th>55 and over</th></tr><tr><td>domestic</td><td>{d[0]}</td><td>{d[1]}</td></tr>'
                      f'<tr><td>international</td><td>{i[0]}</td><td>{i[1]}</td></tr><tr><td><b>Total</b></td><td>{t[0]}</td><td>{t[1]}</td></tr></table>')
OPTDIST['2 of 2'] = [50, 13, 28, 1, 8]
S.append(qslide('exit', '2 of 2', 'Show what you know', 'VCAA 2021 Exam 1 Q3',
    ASK('The percentaged segmented bar chart below shows the <i>age</i> (under 55 years, 55 years and over) of visitors at a travel convention, segmented by <i>preferred travel destination</i> (domestic, international). The results could also be summarised in a two-way frequency table.',
        'Which one of the following frequency tables could match the percentaged segmented bar chart?'),
    '<div class="kf">Column %</div><div class="kx"><b>Match the chart.</b></div>',
    ['Chart: domestic 65% · 45%', r'Check A: $\frac{91}{140} = 65\%$ · $\frac{90}{200} = 45\%$ ✓'],
    'its column % match the chart', ED + ', 2A Q13 (VCAA 2021 Further Mathematics Exam 1 Core Q3); % from the examiner report.',
    fig=schart('x2g', [('under 55 years', [65, 35]), ('55 years and over', [45, 55])], ['domestic', 'international'], 100, 20, 'percentage', 'age (years)', full=True, h=190),
    figw='2.3fr', marks=1, vcaa=50, cls='x2s',
    opts=[('A', OT((91, 90), (49, 110), (140, 200))), ('B', OT((65, 35), (45, 55), (110, 90))), ('C', OT((35, 55), (65, 45), (100, 100))), ('D', OT((50, 70), (100, 50), (150, 120))), ('E', OT((71, 39), (29, 61), (100, 100)))], key='A'))

checkin(SC)
coursework('2A–2B', 'Coursework · Exercises 2A and 2B', [('Cambridge Exercise 2A', 'Q1–6'), ('Cambridge Exercise 2B', 'Q1–12'), ('Practice booklet', '2B section (Insight + skill sheet)')],
           'Exercise 2A: Bivariate data', CG + ', Exercises 2A and 2B; Chapter 2 workbook practice questions', fit=False)

LESSON_CSS = r'''
.zpc3 .st.final:has(.zga){background:#fff!important;border:2px solid var(--line)!important;padding:6px 10px!important}.zpc3 .st.final:has(.zga)::before{content:none!important}.zga em{display:block;font-style:normal;font-weight:800;color:var(--navy);font-size:16px;text-align:center}.zga svg{width:100%;max-height:165px;display:block}
.dd{margin-top:4px;position:relative}.dd .st.dddemo{display:none!important}.ddhand{position:absolute;z-index:60;font-size:34px;opacity:0;pointer-events:none;margin:-6px 0 0 -10px;filter:drop-shadow(0 3px 2px rgba(0,0,0,.25))}.ddhand.grab{font-size:30px}.ddi{background:#fff;border:1.5px solid var(--line);border-radius:16px;padding:2px 12px;font-weight:700;color:var(--navy)}.ddtop{display:grid;grid-template-columns:1fr auto;grid-template-rows:auto auto;gap:6px 12px;align-items:center;justify-items:center;margin-bottom:14px}
.ddpile{grid-column:1/3;min-height:96px;display:flex;align-items:center;justify-content:center}.ddfb{font-size:17px;color:#777;min-height:24px}.ddfb.ok{color:#23804a;font-weight:700}.ddfb.no{color:#c0392b;font-weight:700}
.ddrs{grid-row:2;grid-column:2;font:inherit;font-size:13px;background:#fff;border:1.5px solid var(--line);border-radius:14px;padding:2px 12px;color:#777;cursor:pointer}
.ddcard{background:#fff;border:2px solid var(--navy);border-radius:14px;padding:10px 22px;box-shadow:0 4px 0 rgba(29,43,83,.15);font-size:20px;display:flex;flex-direction:column;align-items:center;gap:2px;cursor:grab;user-select:none;max-width:560px;text-align:center}
.ddcard i{font-style:normal;font-size:14px;color:#888}.ddcard.up,.ddv.up{cursor:grabbing;box-shadow:0 10px 24px rgba(0,0,0,.18)}.shake{animation:ddsh .5s}@keyframes ddsh{25%{margin-left:-8px}50%{margin-left:8px}75%{margin-left:-4px}}
.ddev .ddcard{cursor:default;flex-direction:row;gap:14px;border-style:dashed;border-color:#bbb;box-shadow:none;padding:12px 16px}.ddev .ddcard i{display:none}
.ddv{background:#fff;border:2px solid var(--navy);border-radius:12px;padding:8px 16px;font-size:19px;font-weight:700;cursor:grab;user-select:none;box-shadow:0 3px 0 rgba(29,43,83,.15)}
.ddbins{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.ddev .ddbins{grid-template-columns:1fr 1fr}
.ddbin{background:#fff;border:2px solid var(--line);border-top:6px solid;border-radius:14px;padding:10px 12px;min-height:250px;display:flex;flex-direction:column;align-items:center}
.ddbin.sy{border-top-color:#e0b400}.ddbin.sb,.ddbin.ev{border-top-color:#4a7fd8}.ddbin.sg,.ddbin.rv{border-top-color:#2e9e5b}.ddev .ddbin{min-height:300px}
.ddh{font-weight:800;color:var(--navy);font-size:19px}.ddsk svg{width:170px;height:auto;display:block;margin:2px auto 6px}.ddin{display:flex;flex-direction:column;gap:6px;width:100%}
.ddchip{border-radius:10px;padding:4px 10px;font-size:14px;text-align:center}.ddchip.sy{background:#fff3c4}.ddchip.sb,.ddchip.ev{background:#dce8ff}.ddchip.sg,.ddchip.rv{background:#d8f2df}.ddev .ddchip{font-size:17px;padding:6px 12px}
.ev3{display:grid!important;grid-template-columns:1fr 1.1fr 1fr!important;gap:20px;align-items:center!important}.evc2{background:#fff;border:2px solid var(--line);border-top:6px solid;border-radius:14px;padding:14px;text-align:center;display:flex;flex-direction:column;gap:2px}
.evc2 b{font-size:22px;color:var(--navy)}.evc2 span{font-size:30px;font-weight:800}.evc2 em{font-style:normal;color:#777;font-size:16px}
.ev2{grid-template-columns:1fr 1fr!important;margin-top:22px!important}.ev2 .evtab{font-size:21px!important}.ev2 .evtab td{min-width:110px}.evsc svg{max-height:215px!important}
.srgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:6px}.srt{background:#fff;border:2px solid var(--line);border-left:6px solid var(--navy);border-radius:12px;padding:10px 12px;cursor:pointer;display:flex;flex-direction:column;gap:6px;text-align:center}.srp{font-size:18px;font-weight:700;color:var(--ink);line-height:1.3}.srp span{font-weight:400;font-size:14px;color:#888}.srg{font-size:15px;border:2px dashed #bbb;border-radius:20px;padding:2px 10px;color:#888;align-self:center}.srg.sy{background:#fff3c4;border:2px solid #e0b400;color:#6b5200}.srg.sb{background:#dce8ff;border:2px solid #4a7fd8;color:#1d3f80}.srg.sg{background:#d8f2df;border:2px solid #2e9e5b;color:#16502c}.srt>.st{margin:0!important;white-space:normal!important}.srt>.st::before{content:none!important}.sra{font-size:16px;font-weight:700;border-radius:10px;padding:6px 8px}.sra.sy{background:#fff3c4}.sra.sb{background:#dce8ff}.sra.sg{background:#d8f2df}.sra.sev{background:#f3f6fb;font-weight:600;text-align:left}
.slide.apk2s:has(.st.final.show) .zfig table{box-shadow:0 0 0 3px #2e8b57,0 0 18px 4px rgba(46,139,87,.45)!important;border-radius:10px}
.slide.x1s .zpart.zt2{display:flex;align-items:center;gap:18px;padding-top:8px!important;padding-bottom:8px!important}
.slide.x1s .zpart.zt2 table.ztab.ztw td,.slide.x1s .zpart.zt2 table.ztab.ztw th{padding:2px 12px!important;line-height:1.2}
.slide.x1s .zt2 h4,.slide.x1s .zt2 .zcap{margin:0 0 4px}
.slide.x1s .zw{gap:8px}
.slide.tight .zfig table.ztab.ztw td,.slide.tight .zfig table.ztab.ztw th{padding:3px 8px!important}
.slide.tight .zw .zpart.ztplw,.slide.tight .zw .zpart.ztplw *{font-size:15px!important;line-height:1.3!important}
.slide.tight .ztplw *{line-height:1.3}

.x2s .zq,.x2s .zq *{font-size:15.5px!important;line-height:1.35!important}.x2s .zq{padding:8px 14px!important}
.ztab.zuk td,.ztab.zuk th{padding:2px 5px!important;font-size:12.5px}.slide table.ztab.zot td,.slide table.ztab.zot th{padding:1px 5px!important;font-size:11px}.x2s .zfig svg{max-height:170px}.x2s .zmc>div{padding:4px 6px!important}.x2s .zmc>div{min-width:0}.x2s .zmc .pc{font-size:13px!important}
.zukw{display:grid!important;grid-template-columns:1fr 1fr;gap:6px}.ztab.zuk{width:100%}.slide table.ztab.zuk td,.slide table.ztab.zuk th{white-space:normal!important}
.x2s .zmc{display:grid!important;grid-template-columns:repeat(3,1fr)!important;gap:6px!important}

#e3s [data-i=xl],#y3s [data-i=xl]{fill:#1565c0!important;font-weight:bold}#e3s [data-i=yl],#y3s [data-i=yl]{fill:#2e7d32!important;font-weight:bold}
.slide.zs16 .zw .st.zs,.slide.zs16 .zw .zpq{font-size:15.5px!important;line-height:1.3!important;margin:2px 0!important}
#cn .zc{min-width:44px;text-align:center;font-size:18px}
.ztab.zsm2{font-size:15px}.ztab.zsm2 td,.ztab.zsm2 th{padding:1px 6px}
.ztab.zmg{font-size:15px;margin:4px 0}.ztab.zmg td,.ztab.zmg th{padding:2px 6px}
.zgapt{margin:12px 0 4px}
.slide.d3s .zq{font-size:19px}
table.zkind{border-collapse:collapse;font-size:18px;width:100%}
table.zkind th,table.zkind td{border:2.5px solid #000;padding:10px 12px;vertical-align:top}
table.zkind th.zk1{background:#eee;font-size:19px}
table.zkind td b{display:block;font-size:20px;margin-bottom:4px}
table.zkind td span{display:block;font-size:15px;color:#444}
table.zkind td em{display:block;font-style:normal;font-weight:bold;color:#d00000;margin-top:6px;font-size:16px}
table.zkind td.zhl{background:#ffd54f!important}table.zkind td.zhl.zhl-b{background:#90caf9!important}table.zkind td.zhl.zhl-g{background:#a5d6a7!important}
.zevrv{display:flex;align-items:center;justify-content:center;gap:18px;margin-top:6px}
.zevrv .zbx{border:3px solid #000;padding:10px 22px;font-size:24px;font-weight:bold;text-align:center;box-shadow:4px 4px 0 #bbb}
.zevrv .zbx small{font-size:15px;font-weight:normal;color:#444}
.zevrv .zev{background:#bbdefb}.zevrv .zrv{background:#c8e6c9}.zevrv .zarr{font-size:22px;font-weight:bold}
.zok2{color:#2e7d32}.zno2{color:#c62828}
.zkb{background:#90caf9;padding:0 4px;border-radius:4px}.zkg{background:#a5d6a7;padding:0 4px;border-radius:4px}
.zctx{font-size:19px;font-weight:bold;margin-bottom:4px}
ul.zgl li{font-size:19px;margin:3px 0;border-radius:4px;padding:0 4px}ul.zgl li.zhl{background:#ffd54f}
.zcap{font-size:17px;margin-top:12px;border-left:4px solid #d00000;padding-left:10px}
.zpart.ztplw{border:2.5px solid #000;padding:6px 10px;margin-bottom:8px}
.ztplw .ztph{font-size:13px;font-weight:bold;text-transform:uppercase;letter-spacing:.5px;color:#555}
.ztplw .zrep{border:none;padding:2px 0;font-size:17px;line-height:1.6;background:none}
.zpart.zt2{margin-bottom:8px}.zpart.zt2 .ztab{font-size:17px}
.slide.c2p .zw{display:block!important;column-count:2!important;column-gap:28px;height:auto!important}.slide.c2p .zw>*{break-inside:avoid}.slide.c2p .zw .zpq{break-inside:avoid}
.ztab.zuk{font-size:12.5px;line-height:1.15}.ztab.zuk td,.ztab.zuk th{padding:1px 5px}
.zukw{gap:10px;align-items:flex-start}
.slide.e6s .ztplw .zrep{font-size:14px;line-height:1.35}.slide.e6s .zq{font-size:18px}
.slide.x1s .zq{font-size:16px}
.ztab.zot{font-size:12px;margin:0}.ztab.zot td,.ztab.zot th{padding:0 5px}
.slide.x2s .zmc{grid-template-columns:1fr 1fr 1fr;gap:4px}
.slide.x2s .zmc>div{display:flex;align-items:flex-start;gap:4px;padding:2px 64px 2px 4px}
.zfigc svg.zch{width:100%!important;max-height:300px!important;min-width:0}
'''
build('S6-slides.html', '12MAG S6 · Investigating associations between two categorical variables · Slides', css=LESSON_CSS + '''
/* APK 1 two-sided (Rocco, 9 Dec): data in a neat grid, smaller table */
.zpq2{font-size:17px!important;width:100%}.zpq2 td.l,.zpq2 th.l{text-align:left}.zpq2 td:last-child{width:90px;text-align:center}
#cnt [data-f].on{color:#1f2a44!important;padding:2px 10px;border-radius:6px;border:1.5px solid #1f2a44}
#cnt tr[data-r="0"] [data-f].on{background:#fff2a8}#cnt tr[data-r="1"] [data-f].on{background:#b9cff3}#cnt tr[data-r="2"] [data-f].on{background:#c8ebc8}
#cnt tr[data-r="3"] [data-f].on{border:0;padding:0}#cnt tr[data-r="0"] td.l{background:#fff2a8}#cnt tr[data-r="1"] td.l{background:#b9cff3}#cnt tr[data-r="2"] td.l{background:#c8ebc8}
.bvtop,.bv3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.bv3{margin-top:22px}
.bvtop>.st,.bv3>.st{white-space:normal!important;margin:0!important;color:inherit!important}.bvtop>.st::before,.bv3>.st::before{content:none!important}
.bvs{background:#fff;border:2px solid var(--line);border-left:8px solid var(--navy);border-radius:12px;padding:8px 14px}.bvs b{display:block;font-size:20px;color:var(--navy)}.bvs span{font-size:15px;color:var(--slate)}
.bvw{border-left-color:#6b3fc9}.bvw b{color:#6b3fc9!important}
.bvp .st{white-space:normal!important;margin:0!important;color:inherit!important}.bvp .st::before{content:none!important}.bvp{display:flex;flex-direction:column;align-items:stretch}
.bvph{background:#fff;border:2px solid var(--line);border-top:8px solid;border-radius:12px;padding:10px 16px;text-align:center}.bvph b{display:block;font-size:23px;color:var(--navy)}.bvph span{font-size:15px;color:var(--slate)}
.bvar{text-align:center;font-size:30px;line-height:1;color:var(--navy);margin:4px 0}
.bvpg{background:#fff;border:2px solid var(--line);border-radius:12px;padding:10px 14px 8px;text-align:center}.bvsv{width:100%;height:auto;display:block}.bvpg em{display:block;font-style:normal;font-weight:800;color:var(--navy);font-size:18px;margin-bottom:4px}
.bvy .bvph{border-top-color:#f2c200}.bvb .bvph{border-top-color:#4a7fd4}.bvgr .bvph{border-top-color:#3aa35b}
.zabct .zask{background:#fff;border:2px solid var(--line);border-left:8px solid var(--navy);border-radius:12px;padding:12px 18px;font-size:19px!important;font-weight:400;color:var(--ink)!important}.zopts{margin-top:4px;font-size:inherit;font-weight:400;color:var(--ink)}.zopts span{font-weight:800;color:var(--navy)}
.evtest{background:#fff;border:2px dashed var(--navy);border-radius:12px;padding:12px 16px;font-size:17px;line-height:1.6;color:var(--ink)}.evtest>b:first-child{display:block;color:var(--navy);font-size:18px}
.bv2{margin-top:16px!important}.evtab{margin:10px auto!important;font-size:16px}.evh{background:#eef4ff!important}.rvh{background:#eef9f0!important;white-space:nowrap}.ev3{display:grid;grid-template-columns:1fr 1.25fr 1fr;gap:16px;align-items:start}.slide table.ztab.evtab th.evh{color:#2f63c0!important}.slide table.ztab.evtab th.rvh{color:#23804a!important}.evarr{margin-top:6px}.ev3>.st,.ev2>.st,.evmid>.st{margin:0!important;white-space:normal!important}.ev3>.st::before,.ev2>.st::before,.evmid>.st::before{content:none!important}.evb{border-top:6px solid #4a7fd8}.evr{border-top:6px solid #2e9e5b}.evmid{display:flex;flex-direction:column;gap:10px}.evarr{text-align:center;font-size:17px;color:var(--ink)}.evarr svg{width:100%;height:24px;display:block;margin:4px 0}.cE{color:#2f63c0}.cR{color:#23804a}.ev2{display:grid;grid-template-columns:1.1fr 1fr;gap:18px;margin-top:16px}.evcap{font-size:16px;color:var(--ink);margin-top:6px}.evh{color:#2f63c0!important}.rvh{color:#23804a!important}.ev2 .evtab{font-size:19px;margin:8px auto!important}.ev2 .evtab td{min-width:90px;text-align:center}.evc{background:#fff!important}.evsc svg{max-height:200px;width:100%}.evq{font-size:19px;line-height:1.8;color:var(--ink);padding:24px 0}
.zabct{display:block;gap:22px;align-items:center;margin:2px 0 10px}.zabct .ki{max-width:none!important;width:auto!important;margin:0!important}.zabct .zask{font-size:18px;line-height:1.5;color:var(--ink)}
.zabcg{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;height:440px}
.zpc3{background:#fff;border:2px solid var(--line);border-radius:12px;padding:12px 16px;display:flex;flex-direction:column}
.zpc3 .zpch{min-height:100px;font-weight:400!important;font-size:16px;line-height:1.45;color:var(--ink);margin-bottom:10px}
.zpc3 .st{white-space:normal!important;margin:0 0 8px!important;overflow:visible!important}.zpc3 .st::before{content:none!important}
.slide.z.zabc .zpc3 .st.final{margin-top:auto!important;margin-bottom:0!important;font-size:19px!important}
.zgph{text-align:center;border:1.5px dashed var(--line);border-radius:10px;padding:4px 8px 2px}.zgph svg{width:auto;height:135px;display:block;margin:0 auto}.zgph svg text{font-size:18px!important}.zgph svg text[transform]{font-size:13px!important}.zgph svg text[font-size="10"],.zgph svg text[font-size="11"]{font-size:15px!important}.zgph em{display:block;font-style:normal;font-weight:800;color:var(--navy);font-size:15px}
.vtags{display:flex;flex-direction:column;gap:4px}.vtag{display:block;border-radius:8px;padding:4px 10px;font-size:15px;color:var(--ink);border:1.5px solid}.vtag b{font-weight:800}
.vn{background:#eef4ff;border-color:#4a7fd4}.vg{background:#eef9f0;border-color:#3aa35b}.ztest{font-size:16px;color:var(--ink);margin-bottom:2px}.zabk{display:grid!important;grid-template-columns:1fr 1fr;gap:20px;align-items:center}.vc{background:#fffbe6;border-color:#f2c200}
.zpgt{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:center;margin:14px 0 14px}
.zpgg{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:14px;height:440px}.slide.z.zpg6 .zpc .st.final{margin-top:auto!important;margin-bottom:0!important}.zpgt .ki{max-width:none!important;width:auto!important;margin:0!important}.zpgt{align-items:stretch!important}.zpc .st{overflow:visible!important}.zpgt{margin:6px 0 12px!important}
.zpc{background:#fff;border:2px solid var(--line);border-radius:12px;padding:10px 14px;display:flex;flex-direction:column}
.zpch{font-size:19px;font-weight:700;color:var(--ink);margin-bottom:8px}.zpl{display:inline-block;background:var(--navy);color:#fff;border-radius:50%;width:26px;height:26px;line-height:26px;text-align:center;font-size:15px;margin-right:8px}
.zpc .st{font-size:19px!important;white-space:normal;margin:0 0 6px!important}.zpc .st.final{margin-top:auto!important;font-size:20px!important}
.apk2s .zchips{display:grid!important;grid-template-columns:repeat(5,auto);gap:6px;justify-content:start;margin:10px 0}
.apk2s .zchips .zc{text-align:center;min-width:58px}
.apk2s table.zft{font-size:17px!important;margin-top:12px}
.apk2s table.zft th,.apk2s table.zft td{padding:4px 14px!important}
''', theme='cream')
