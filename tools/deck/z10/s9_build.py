r"""12MAG S9 (2F The correlation coefficient r) in the z10 slide standard.
Converted 21 Nov 2026 from the old deck tools/deck/l06/build.py (planner card gm12-u3-l06; same items, same order). Figure values: tools/deck/l06/figs.py, l05/figs.py (FOOT).
python3 tools/deck/z10/s9_build.py  ->  lessons/S9-slides.html
Sources (verbatim; read from the PDFs on G: 15 Nov 2026):
- CFAT 1.2.2 (2C-2D) at the start (planner card).
- APK: Cambridge U1&2 Ch 7 skills checklist 7C #4 and #5 (data of 7B #2, p. 457; no printed answers: solutions written for 12MAG, r = 0.657 -> moderate)
       VCAA 2016 Further Exam 1 Q12 (Edrolo U1&2 6B Q15; original wording; report D 67%, A 11, B 8, C 3, E 11).
- New learning: Cambridge U3&4 2F pp. 140-144 (properties of r, strength table, warning). Example 16 (p. 144).
- CAS: planner/cas-skills.json 'correlation-r'; Cambridge 2F CAS 2 (income / CO2; r = 0.818: the TI page's 0.8342 is a misprint, checked on the data).
- You try: Edrolo U3&4 2D Worked example 1 (pp. 146-148). Exit: Edrolo U3&4 2C Q17 = VCAA 2020 Further Exam 2 Core Q6b (average 0.5/1 = 50%).
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'l06'))
from lib.deck import *
from lib.cat import *
from lib.assoc import *
from ch2_dn import donow, DN_CSS
import lib.deck as _dk; _dk.AUTO_ASK = True
from figs import INC, CO2, GRADE, LECT, AGEGRP, AGE, HT, corr, rcloud
FOOT = [(172, 24), (172, 22), (177, 28), (165, 20), (176, 28), (155, 25), (166, 22), (166, 30), (182, 32), (160, 26), (153, 22), (177, 28), (172, 26), (173, 25), (185, 40), (159, 24)]
lesson('2F The correlation coefficient r')


def cfat(code, topic, covers, marks):
    S.append(f'<section class="slide z cfat">{bar(code, topic)}'
             '<div class="cols" style="grid-template-columns:1fr 1fr"><div class="col"><h2>How it runs</h2><ul class="zul">'
             f'<li>Individual, in silence</li><li>CAS and your bound reference allowed</li><li>Multiple choice + short answer · {marks} marks</li>'
             f'<li>Covers {covers}</li><li>Pens down when the timer ends</li></ul></div>'
             '<div class="col zc"><h2>Time remaining</h2><div class="ztime ix" data-s="1200">20:00</div>'
             '<div class="ix zbtns"><button data-a="go">▶ Start</button><button data-a="pause">❚❚ Pause</button><button data-a="reset">↺ Reset</button></div></div></div>'
             f'{foot(code + " (" + covers + "): student copy and solutions on the planner")}</section>')


STR = [('0.75 ≤ <i>r</i> ≤ 1', 'strong positive'), ('0.5 ≤ <i>r</i> &lt; 0.75', 'moderate positive'), ('0.25 ≤ <i>r</i> &lt; 0.5', 'weak positive'), ('−0.25 &lt; <i>r</i> &lt; 0.25', 'no association'),
       ('−0.5 &lt; <i>r</i> ≤ −0.25', 'weak negative'), ('−0.75 &lt; <i>r</i> ≤ −0.5', 'moderate negative'), ('−1 ≤ <i>r</i> ≤ −0.75', 'strong negative')]
strt = lambda id_: f'<table class="ztab zstr" id="{id_}"><tr><th><i>r</i></th><th>linear association</th></tr>' + ''.join(f'<tr data-r="{k}"><td>{a}</td><td>{b}</td></tr>' for k, (a, b) in enumerate(STR)) + '</table>'
mini = lambda r, s, w=200, h=160: scat(f'm{abs(int(r*100))}{s}', rcloud(r, 30, s), (-2.6, 2.6, 9), (-2.6, 2.6, 9), '', '', w=w, h=h, r=3.5, grid=False, ticks=False)
r_foot = corr(*zip(*FOOT))

title_slide('Strength of a linear relationship: the correlation coefficient', ['2F Strength of a linear relationship: the correlation coefficient (pp. 140–146)'])
LI = ['To introduce Pearson’s correlation coefficient r as a measure of the strength of a linear association between two variables.',
      'To be able to use technology to determine the value of Pearson’s correlation coefficient r.',
      'To be able to classify the strength of a linear association as weak, moderate or strong based on the value of Pearson’s correlation coefficient r.']
SC = ['I can use technology to determine the value of the correlation coefficient r.',
      'I can classify the strength of a linear association as weak, moderate or strong based on the value of the correlation coefficient r.']
SEQ = ['CFAT 1.2.2 (20 minutes, 2C–2D)', 'Do Now: four VCAA questions', 'Activating prior knowledge', 'Key ideas and formulas', 'What r measures', 'Classifying r · Example 16', 'CAS: finding r', 'Exit task', 'Check-in and coursework']
overview('2F', LI, SC, SEQ, CG + ', 2F Learning intentions; success criteria from the planner card', cols='1.15fr 1fr .85fr')
cfat('CFAT 1.2.2', 'Numerical vs categorical variables, scatterplots', '2C–2D', 16)
donow(9)

# ---- APK
FS = scat('a1s', FOOT, (150, 190, 10), (15, 45, 5), 'height (cm)', 'foot length (cm)', w=440, h=300, r=5)
GAL = '<div class="zgal4">' + ''.join(f'<div>{mini(r, 7 + k)}<i>r</i> = {r}</div>' for k, r in enumerate([0.3, 0.5, 0.7, 0.9])) + '</div>'
S.append(qslide('apk', '1 of 3', 'Estimating and calculating r', 'Cambridge U1&amp;2 · 7C #4',
    'Height (<i>height</i>) and foot length (<i>foot length</i>) of 16 students, in centimetres (data from 7B #2).<br>'
    'Estimate the value of the correlation coefficient, <i>r</i>, between height and foot length by comparing the scatterplot to those on page 420, and then use your calculator to find its exact value. Give your answer rounded to three decimal places.',
    '<div class="kf">Closer to ±1 → closer to a line</div><div class="kx"><b>Sign = direction.</b><br>Estimate, then check on CAS.</div>',
    ['Estimate: positive, more scattered than <i>r</i> = 0.9, about like <i>r</i> = 0.7: <i>r</i> ≈ 0.6 to 0.7.', 'CAS: lists height (EV) and foot (RV) → Linear Regression → <i>r</i> = 0.6567…'],
    f'<i>r</i> ≈ 0.7 (estimate); <i>r</i> = <b>{r_foot:.3f}</b>', CG12 + ', Chapter 7 skills checklist 7C #4 (data from 7B #2, p. 457; plots drawn for 12MAG; ‘page 420’ = the <i>r</i> gallery in Cambridge U1&amp;2). Working by teacher.',
    fig='<div class="zrowc" style="align-items:center">' + FS + GAL + '</div>', figw='1.5fr', cls='tight', twoside=True))
S.append(qslide('apk', '2 of 3', 'Classifying the strength of r', 'Cambridge U1&amp;2 · 7C #5',
    'Use the table on page 428 to classify the value of the correlation coefficient, <i>r</i>, between height and foot length as weak, moderate or strong.',
    '<div class="kf">Size → strength</div><div class="kx"><b>Find the row that holds <i>r</i>.</b><br>Ends: 0.75 strong, 0.5 moderate.</div>', [(f'Row: <i>r</i> = {r_foot:.3f}: 0.5 ≤ {r_foot:.3f} &lt; 0.75', 'hr:a2t:1')],
    f'<i>r</i> = {r_foot:.3f}: a <b>moderate</b> positive linear association.', CG12 + ', Chapter 7 skills checklist 7C #5 (‘page 428’ = the strength table, as Cambridge U3&amp;4 p. 143). Working by teacher.',
    fig=strt('a2t'), figw='.8fr', twoside=True))
OPTDIST['3 of 3'] = [11, 8, 3, 67, 11]
S.append(qslide('apk', '3 of 3', 'Interpreting an association', 'VCAA 2016 Exam 1 Q12',
    'There is a strong positive association between a country’s Human Development Index and its carbon dioxide emissions.<br>From this information, it can be concluded that',
    '<div class="kf">Positive → both rise together</div><div class="kx"><b>Association is not cause.</b></div>',
    ['Direction: higher values of one variable go with higher values of the other.', 'Cause?: an association does not tell us that changing one variable changes the other: A and B ✗'],
    'countries with higher HDI tend to have higher CO₂ emissions.', ED12 + ', 6B Q15 (VCAA 2016 Further Mathematics Exam 1 Q12; original wording); % from the examiner report.',
    figw='1.6fr', marks=1, vcaa=67, cls='s9mc',
    opts=[('A', 'increasing a country’s carbon dioxide emissions will increase the Human Development Index of the country.'), ('B', 'decreasing a country’s carbon dioxide emissions will increase the Human Development Index of the country.'),
          ('C', 'this association must be a chance occurrence and can be safely ignored.'), ('D', 'countries that have higher human development indices tend to have higher levels of carbon dioxide emissions.'),
          ('E', 'countries that have higher human development indices tend to have lower levels of carbon dioxide emissions.')], key='D'))

keyslide('2F',
    [('Pearson’s correlation coefficient <i>r</i>', 'one number for the strength and direction of a <b>linear</b> association'),
     ('Sign of <i>r</i>', 'the direction: positive or negative'),
     ('Size of <i>r</i>', 'the strength: closer to ±1 → points closer to a straight line'),
     ('Use <i>r</i> only when', 'both variables are numerical, the association is linear and there are no outliers')],
    [('Range', r'$-1 \le r \le +1$'), ('Perfect / none', r'$r = \pm 1$ perfect · $r \approx 0$ no linear association'),
     ('Strength guide', r'$|r| \ge 0.75$ strong · $0.5$ to $0.75$ moderate · $0.25$ to $0.5$ weak · below $0.25$ none')],
    CG + ', 2F pp. 140–144')

ROW = '<div class="zgal7">' + ''.join(st(f'{mini(r, 11 + k, 170, 140)}<i>r</i> = {r:+g}'.replace('= +0<', '= 0<'), cls='stp zgi') for k, r in enumerate([-1, -0.7, -0.3, 0, 0.5, 0.9, 1])) + '</div>'
S.append(nl_slide('Pearson’s correlation coefficient, r',
    'One number for a linear association: −1 ≤ <i>r</i> ≤ +1. The <b>sign</b> gives the direction; the <b>size</b> gives the strength.',
    ROW + '<div class="cols" style="grid-template-columns:1fr"><div class="col">'+st('Ends: <i>r</i> = ±1 is a perfect linear association; <i>r</i> ≈ 0 is no linear association', cls='stp zwl')+st('Sign: positive or negative gives the direction', cls='stp zwl')+st('Size: closer to ±1 means the points sit closer to a line', cls='stp zwl')+'</div></div>',
    CG + ', 2F pp. 140–141 (plots drawn for 12MAG)'))
S.append(nl_slide('Classifying the strength of a linear association',
    'Find where <i>r</i> sits in the table. Watch the ends: 0.75 is <b>strong</b>, 0.5 is <b>moderate</b>, 0.25 is <b>weak</b>.',
    '<div class="cols" style="grid-template-columns:1fr 1fr"><div class="col zc">' + strt('lst') + '</div><div class="col">'
    + st('Positive: strong, moderate, weak', do='hr:lst:0,1,2', cls='stp zwl') + st('Close to 0: no association', do='hr:lst:3', cls='stp zwl')
    + st('Negative: weak, moderate, strong', do='hr:lst:4,5,6', cls='stp zwl')
    + st('Check first: only use <i>r</i> when 1 · the variables are numerical, 2 · the association is linear, 3 · there are no outliers. Look at the scatterplot first.', cls='stp zwl') + '</div></div>',
    CG + ', 2F pp. 143–144'))
STRIP = '<table class="ztab zstrip" id="w16"><tr><th><i>r</i></th>' + ''.join(f'<td data-i="c{k}">{a}</td>' for k, (a, b) in enumerate(STR)) + '</tr><tr><th>strength</th>' + ''.join(f'<td data-i="c{k}">{b}</td>' for k, (a, b) in enumerate(STR)) + '</tr></table>'
def abc(kind, num, title, pill, stem, parts, src, ki_=None, top_extra='', cols=3):
    cards = ''.join(f'<div class="zpc3"><div class="zpch"><span class="zpl">{l}</span>{q}</div>' + ''.join(st(x, do=d) if d else st(x) for x, d in xs) + st(a, final=True) + '</div>' for l, q, xs, a in parts)
    top = f'<div class="zabct{" zabk" if ki_ else ""}"><div class="zask">{stem}</div>{top_extra}' + (ki('Key idea', ki_) if ki_ else '') + '</div>'
    S.append(f'<section class="slide z ex{" yt" if kind == "yt" else ""} k-{kind} zabc"><div class="bar{" ytb" if kind == "yt" else ""}"><span class="tag">{TAGS[kind]} {num}</span><h1>{title}</h1><span class="sub zpill">{pill}</span></div>'
             + top + f'<div class="zabcg c{cols}">' + cards + '</div>' + foot(src) + '</section>')
abc('ex', 16, 'Classifying the strength of a linear association', 'Cambridge · Example 16',
    'Classify the strength of each of the following linear associations using the previous table:',
    [('a', '<i>r</i> = 0.35', [('Sign → positive', ''), ('Row → 0.25 ≤ <i>r</i> &lt; 0.5', 'hl:w16:c2')], 'weak, positive'),
     ('b', '<i>r</i> = −0.507', [('Sign → negative', ''), ('Row → −0.75 &lt; <i>r</i> ≤ −0.5', 'hl:w16:c5')], 'moderate, negative'),
     ('c', '<i>r</i> = 0.992', [('Sign → positive', ''), ('Row → 0.75 ≤ <i>r</i> ≤ 1', 'hl:w16:c0')], 'strong, positive'),
     ('d', '<i>r</i> = −0.159', [('Sign → close to 0', ''), ('Row → −0.25 &lt; <i>r</i> &lt; 0.25', 'hl:w16:c3')], 'no association')],
    CG + ', 2F Example 16 (p. 144); working set out by teacher from the Cambridge solution.', top_extra=STRIP, cols=4)
# ---- CAS
IT = ('<table class="ztab zsm2"><tr><th>Income ($’000)</th>' + ''.join(f'<td>{x}</td>' for x in INC) + '</tr><tr><th>CO<sub>2</sub> (tonnes)</th>' + ''.join(f'<td>{x}</td>' for x in CO2) + '</tr></table>')
S.append(qslide('cas', '', 'Finding the correlation coefficient r', 'Cambridge · 2F CAS 2',
    'The following data show the per capita income (in $’000) and the per capita carbon dioxide emissions (in tonnes) of 11 countries.' + IT
    + 'Determine the value of Pearson’s correlation coefficient rounded to two decimal places.',
    '<div class="kf">Linear Regression → <i>r</i></div><div class="kx"><b>EV in x, RV in y.</b><br>Round at the end.</div>', ['Enter: <b>income</b> (x) and <b>co2</b> (y).', 'Read: Linear Regression (a + bx) → read <i>r</i>.'],
    f'<i>r</i> = {corr(INC, CO2):.4f}… = <b>0.82</b> (2 d.p.): a strong positive linear association.', CG + ', 2F CAS 2 (pp. 142–143). CAS steps: planner CAS guide (correlation-r).',
    fig=casbox('correlation-r'), figw='1.2fr', twoside=True))

YT = ('<table class="ztab zsm2"><tr><th><i>grade</i> (%)</th>' + ''.join(f'<td>{g}</td>' for g in GRADE) + '</tr><tr><th><i>lectures attended</i></th>' + ''.join(f'<td>{l}</td>' for l in LECT) + '</tr></table>')
abc('yt', 'CAS', 'Calculating and interpreting r', 'Edrolo 2D WE1',
    'A survey followed the study habits of a group of first-year uni students with the aim of predicting their <i>grade</i>, as a percentage, from the number of <i>lectures attended</i>. The results are shown in the following table.' + YT,
    [('a', 'Is the Pearson correlation coefficient, <i>r</i>, an appropriate statistic for this data set?', [('Types → both numerical', ''), ('Form → no curve: linear, no outliers', '')], 'Yes, <i>r</i> is appropriate.'),
     ('b', 'Determine the value of the correlation coefficient. Give the value correct to two decimal places.', [('CAS → X: lectures, Y: grade', ''), (f'Read → <i>r</i> = {corr(LECT, GRADE):.4f}…', '')], '<i>r</i> = 0.85'),
     ('c', 'If possible, describe the association between the variables in terms of strength, direction, and form.', [('Strength → 0.85 ≥ 0.75: strong', ''), ('Direction → 0.85 &gt; 0: positive', '')], 'Strong, positive, linear association')],
    ED + ', 2D Worked example 1 (pp. 146–148). Working by teacher.',
    top_extra='<div class="zgph ytg"><em>grade vs lectures attended</em>' + scat('y16s', list(zip(LECT, GRADE)), (0, 12, 2), (40, 100, 10), 'lectures attended', 'grade (%)', w=440, h=300, r=5) + '</div>')

# ---- exit
EX = ('<table class="ztab zsm2"><tr><th></th>' + ''.join(f'<th>{g}</th>' for g in AGEGRP) + '</tr><tr><th><i>Mean age</i> (years)</th>' + ''.join(f'<td>{a}</td>' for a in AGE)
      + '</tr><tr><th><i>Mean height</i> (cm)</th>' + ''.join(f'<td>{h}</td>' for h in HT) + '</tr></table>')
S.append(qslide('exit', '1 of 1', 'Show what you know', 'VCAA 2020 Exam 2 Q6b',
    'The table below shows the <i>mean age</i>, in years, and the <i>mean height</i>, in centimetres, of 648 women from seven different age groups.' + EX
    + 'A scatterplot displaying this data shows an association between the <i>mean height</i> and the <i>mean age</i> of these women. In an initial analysis of the data, a line is fitted to the data by eye, as shown.<br>'
    'Describe this association in terms of strength and direction.',
    '<div class="kf">Strength + direction only</div><div class="kx"><b>Answer only what is asked.</b><br>Extra wrong detail loses the mark.</div>', ['Strength: the points lie very close to the line: strong.', 'Direction: mean height decreases as mean age increases: negative.'],
    'The association is <b>strong</b> and <b>negative</b>.', ED + ', 2C Q17 (VCAA 2020 Further Mathematics Exam 2 Core Q6b; original wording; scatterplot redrawn); % = average mark, from the examiner report.',
    fig=scat('x1s', list(zip(AGE, HT)), (20, 90, 10), (155, 170, 5), 'mean age (years)', 'mean height (cm)', seg=((20, 168.0), (90, 156.0)), shown=True, w=460, h=300, r=4.5),
    figw='1.3fr', marks=1, vcaa=50, cls='tight s9x'))

checkin(SC)
coursework('2F', 'Coursework · Exercise 2F', [('Cambridge Exercise 2F', 'Q1–4'), ('Practice booklet', '2F section (Insight + skill sheet)')],
           'Exercise 2F: The correlation coefficient', CG + ', Exercise 2F; Chapter 2 workbook practice questions')

LESSON_CSS = r'''
.zabct .zask{background:#fff;border:2px solid var(--line);border-left:8px solid var(--navy);border-radius:12px;padding:12px 18px;font-size:19px!important;font-weight:400;color:var(--ink)!important}.zopts{margin-top:4px;font-size:inherit;font-weight:400;color:var(--ink)}.zopts span{font-weight:800;color:var(--navy)}
.evtest{background:#fff;border:2px dashed var(--navy);border-radius:12px;padding:12px 16px;font-size:17px;line-height:1.6;color:var(--ink)}.evtest>b:first-child{display:block;color:var(--navy);font-size:18px}
.bv2{margin-top:16px!important}.evtab{margin:10px auto!important;font-size:16px}.evh{background:#eef4ff!important}.rvh{background:#eef9f0!important;white-space:nowrap}.evq{font-size:19px;line-height:1.8;color:var(--ink);padding:24px 0}
.zabct{display:block;gap:22px;align-items:center;margin:2px 0 10px}.zabct .ki{max-width:none!important;width:auto!important;margin:0!important}.zabct .zask{font-size:18px;line-height:1.5;color:var(--ink)}
.zabcg{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;height:440px}
.zpc3{background:#fff;border:2px solid var(--line);border-radius:12px;padding:12px 16px;display:flex;flex-direction:column}
.zpc3 .zpch{min-height:100px;font-weight:400!important;font-size:16px;line-height:1.45;color:var(--ink);margin-bottom:10px}
.zpc3 .st{white-space:normal!important;margin:0 0 8px!important;overflow:visible!important}.zpc3 .st::before{content:none!important}
.slide.z.zabc .zpc3 .st.final{margin-top:auto!important;margin-bottom:0!important;font-size:19px!important}
.zgph{text-align:center;border:1.5px dashed var(--line);border-radius:10px;padding:4px 8px 2px}.zgph svg{width:auto;height:135px;display:block;margin:0 auto}.zgph svg text{font-size:18px!important}.zgph svg text[transform]{font-size:13px!important}.zgph svg text[font-size="10"],.zgph svg text[font-size="11"]{font-size:15px!important}.zgph em{display:block;font-style:normal;font-weight:800;color:var(--navy);font-size:15px}
.vtags{display:flex;flex-direction:column;gap:4px}.vtag{display:block;border-radius:8px;padding:4px 10px;font-size:15px;color:var(--ink);border:1.5px solid}.vtag b{font-weight:800}
.zabct{display:flex!important;gap:14px;align-items:stretch}.zabct .zask{flex:1;font-size:16px!important;padding:8px 14px!important}
.zabcg.c4{grid-template-columns:repeat(4,1fr)!important;height:300px!important}.zabcg.c3{height:250px!important}
.zpl{display:inline-block;background:var(--navy);color:#fff;border-radius:50%;width:26px;height:26px;line-height:26px;text-align:center;font-size:15px;margin-right:8px;font-weight:800}
.zpc3 .zpch{min-height:44px!important}
.ztab.zstr{font-size:16px}.slide.k-apk .zfig .ztab.zstr td,.slide.k-apk .zfig .ztab.zstr th{font-size:16px!important;padding:3px 10px!important}
.ztab.zstrip{font-size:13px;margin-top:6px}.ztab.zstrip td,.ztab.zstrip th{padding:2px 5px!important;text-align:center}.ztab.zstrip td.zhl{background:#fff2a8;font-weight:bold}
.zgph.ytg{flex:0 0 300px;background:#fff}.zgph.ytg svg{height:220px}


.col.zc{min-width:0;overflow-x:hidden}.col.zc *{max-width:100%;box-sizing:border-box}
.slide.k-dn .zfig .ztab td,.slide.k-dn .zfig .ztab th,.slide.k-apk .zfig .ztab td,.slide.k-apk .zfig .ztab th,.slide.k-exit .zfig .ztab td,.slide.k-exit .zfig .ztab th{padding:1px 5px!important;font-size:13px!important;line-height:1.2!important}
.slide.k-dn .zfig .ztab,.slide.k-apk .zfig .ztab,.slide.k-exit .zfig .ztab{margin:3px 0!important}
.slide.k-dn .zfig .dncap{margin:2px 0!important;font-size:14px}
.slide.k-dn .zkis .kn{display:none}

.slide.s9mc .zmc>*{padding-top:3px!important;padding-bottom:3px!important}.slide.s9mc .zmc{font-size:15px}
.slide.s9x .zfig .zq{font-size:16px!important}.slide.s9x .zfig svg{min-height:210px;max-height:240px}

.slide.zs16 .zw .st.zs,.slide.zs16 .zw .zpq{font-size:18px!important;line-height:1.3!important;margin:2px 0!important}

.ztab.zsm2{font-size:14px}.ztab.zsm2 td,.ztab.zsm2 th{padding:1px 5px}
.ztab.zstr{font-size:18px}.ztab.zstr tr.hl td{background:#fff2a8;font-weight:bold}
.slide.z .st.ztest{font-size:19px;color:#000;margin-top:12px!important}
.zgal4{display:grid;grid-template-columns:1fr 1fr;gap:4px 10px;text-align:center;font-size:15px;width:330px}
.zgal7{display:grid;grid-template-columns:repeat(7,1fr);gap:8px;margin:14px 0}
.slide.z .st.zgi{text-align:center;font-size:17px;margin:0!important}
'''
build('S9-slides.html', '12MAG S9 · Strength of a linear relationship: the correlation coefficient · Slides', css=LESSON_CSS + DN_CSS, theme='cream')
