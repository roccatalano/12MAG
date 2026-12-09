r"""12MAG S11 (2I Which graph?) in the z10 slide standard.
Converted 21 Nov 2026 from the old deck tools/deck/l08/build.py (planner card gm12-u3-l08; same content, same order).
python3 tools/deck/z10/s11_build.py  ->  lessons/S11-slides.html
Sources: Cambridge U3&4 2I p. 155 (guideline table; own words; flowchart drawn for 12MAG). Examples of variable pairs: Exercise 2I Q1.
Learning intention / success criteria written for 12MAG (the textbook prints none for 2I). No APK and no exit task on the planner card (Rocco, 15 Nov).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lib.deck import *
from lib.assoc import *
from ch2_dn import donow, DN_CSS
import lib.deck as _dk; _dk.AUTO_ASK = True
lesson('2I Which graph?')

title_slide('Which graph?', ['2I Which graph? (pp. 155–156)'])
LI = ['To choose an appropriate graph to display the association between two variables.']
SC = ['I can classify each variable as categorical or numerical.', 'I can identify the explanatory and response variables.', 'I can choose an appropriate graph for two variables from their types.']
SEQ = ['Do Now: four VCAA questions', 'Key ideas', 'Before you draw: two questions', 'Which graph?', 'Summary table', 'Check-in and coursework']
overview('2I', LI, SC, SEQ, 'Learning intention and success criteria written for 12MAG (the textbook prints none for 2I)')
donow(11)

keyslide('2I',
    [('Categorical variable', 'data that are labels or groups (e.g. sex, school type, yes/no)'),
     ('Numerical variable', 'data that are counts or measurements (e.g. height, income)'),
     ('Explanatory variable (EV)', 'the variable we expect to explain or predict the RV'),
     ('Response variable (RV)', 'the variable that responds: the one we want to predict')],
    [('Two categorical', 'segmented bar chart (from a percentaged two-way table)'),
     ('Numerical RV, categorical EV', 'parallel boxplots · parallel dot plots; two categories: back-to-back stem plot too'),
     ('Two numerical', 'scatterplot (EV on the horizontal axis)')],
    CG + ', 2I p. 155')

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
EVt = lambda v: f'<span class="vtag vn"><b>EV</b> → {v}</span>'
RVt = lambda v: f'<span class="vtag vg"><b>RV</b> → {v}</span>'
CT = lambda v, t: f'<span class="vtag vc"><b>{v}</b> → {t}</span>'
def PAIR(c, pair, types, ev, rv, disp, svg):
    return (f'<div class="bvp {c}">' + f'<div class="bvph"><b>{pair}</b></div>'
            + st('<div class="vtags"><em class="vq">1 · Types?</em>' + ''.join(CT(v, t) for v, t in types) + '</div>')
            + st('<div class="vtags"><em class="vq">2 · Which explains which?</em>' + EVt(ev) + RVt(rv) + '</div>')
            + st(f'<div class="bvar">↓</div><div class="bvpg"><em>{disp}</em>{svg}</div>') + '</div>')
S.append(nl_slide('Before you draw: two questions',
    'Ask <b>1</b> is each variable categorical or numerical? and <b>2</b> which is the EV and which is the RV? The answers pick the graph.',
    '<div class="bv3">'
    + PAIR('bvy', 'vegetarian and sex', [('vegetarian', 'categorical'), ('sex', 'categorical')], 'sex', 'vegetarian', 'segmented bar chart', sv_seg('sex', ('male', 'female'), 'vegetarian'))
    + PAIR('bvb', 'hours at the beach and state of residence', [('hours', 'numerical'), ('state', 'categorical')], 'state', 'hours at the beach', 'parallel boxplots', sv_box('state', ('Vic', 'Qld'), 'hours at the beach'))
    + PAIR('bvgr', 'test mark and hours spent studying', [('test mark', 'numerical'), ('hours', 'numerical')], 'hours studying', 'test mark', 'scatterplot', sv_sca('hours spent studying', 'test mark'))
    + '</div>',
    CG + ', 2I p. 155 (variable pairs from Exercise 2I Q1). Working by teacher.', cls='noalign'))
FC = ('<div class="zfc"><div class="znd zq2">What types are the RV and EV?</div><div class="zfr">'
      '<div class="zbr">' + st('both categorical', cls='zlab') + st('Segmented bar chart', cls='znd zgr') + st('from a percentaged two-way table', cls='zlab') + '</div>'
      '<div class="zbr">' + st('RV numerical · EV categorical', cls='zlab') + st('How many categories?', cls='znd zq2')
      + st('two: back-to-back stem plot, parallel dot plots or parallel boxplots', cls='znd zgr') + st('three or more: parallel boxplots, parallel dot plots', cls='znd zgr') + '</div>'
      '<div class="zbr">' + st('both numerical', cls='zlab') + st('Scatterplot', cls='znd zgr') + st('EV on the horizontal axis', cls='zlab') + '</div></div></div>')
S.append(nl_slide('Which graph?',
    'Match the graph to the types of variables. They are guidelines only: sometimes more than one graph is suitable.',
    FC + st('<div class="zkey"><b>Key idea</b><div class="kf">One variable → histogram, dot plot, stem plot</div><div class="kx">Never the answer for an <b>association</b> (two variables).</div></div>', cls='stp zkst'),
    CG + ', 2I p. 155 (table redrawn as a flowchart)'))
TB = ('<table class="ztab zbig"><tr><th>Response variable</th><th>Explanatory variable</th><th>Graph</th></tr>'
      '<tr data-r="0" class="ry"><td>Categorical</td><td>Categorical</td><td><b>Segmented bar chart</b></td></tr>'
      '<tr data-r="1" class="rb"><td>Numerical</td><td>Categorical</td><td><b>Parallel boxplots, parallel dot plots</b></td></tr>'
      '<tr data-r="2" class="rb"><td>Numerical</td><td>Categorical (two categories only)</td><td><b>Back-to-back stem plot</b>, parallel dot plots or parallel boxplots</td></tr>'
      '<tr data-r="3" class="rg"><td>Numerical</td><td>Numerical</td><td><b>Scatterplot</b></td></tr></table>')
S.append(nl_slide('Summary: type of variables → graph',
    'Chapter 2 in one table: every display from 2A–2F fits one row.',
    '<div class="zc">' + TB + '</div>' + st('<div class="zkey"><b>Exam tip</b> Back-to-back stem plots need exactly two categories (e.g. sex, licence type).</div>', cls='stp zkst'),
    CG + ', 2I p. 155'))

checkin(SC)
coursework('2I', 'Coursework · Exercise 2I', [('Cambridge Exercise 2I', 'Q1–3'), ('Practice booklet', '2I section (Insight)')],
           'Exercise 2I: Which graph?', CG + ', Exercise 2I; Chapter 2 workbook practice questions')

LESSON_CSS = r'''
.slide.k-dn .zw>*{margin-top:6px!important;margin-bottom:0!important}.slide.k-dn .zw .katex{font-size:1em}.slide.k-dn .zfin1,.slide.k-dn .zans{font-size:16px!important}
.slide.k-dn .zfig .ztab td,.slide.k-dn .zfig .ztab th,.slide.k-apk .zfig .ztab td,.slide.k-apk .zfig .ztab th,.slide.k-exit .zfig .ztab td,.slide.k-exit .zfig .ztab th{padding:1px 5px!important;font-size:13px!important;line-height:1.2!important}
.slide.k-dn .zfig .ztab,.slide.k-apk .zfig .ztab,.slide.k-exit .zfig .ztab{margin:3px 0!important}
.slide.k-dn .zfig .dncap{margin:2px 0!important;font-size:14px}
.slide.k-dn .zkis .kn{display:none}

.bv3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:14px}
.bvp .st{white-space:normal!important;margin:0!important;color:inherit!important}.bvp .st::before{content:none!important}.bvp{display:flex;flex-direction:column;align-items:stretch;gap:6px}
.bvph{background:#fff;border:2px solid var(--line);border-top:8px solid;border-radius:12px;padding:8px 14px;text-align:center}.bvph b{display:block;font-size:19px;color:var(--navy)}
.bvar{text-align:center;font-size:24px;line-height:1;color:var(--navy);margin:0}
.bvpg{background:#fff;border:2px solid var(--line);border-radius:12px;padding:6px 12px 4px;text-align:center}.bvsv{width:100%;height:auto;display:block;max-height:175px}.bvpg em{display:block;font-style:normal;font-weight:800;color:var(--navy);font-size:17px;margin-bottom:2px}
.bvy .bvph{border-top-color:#f2c200}.bvb .bvph{border-top-color:#4a7fd4}.bvgr .bvph{border-top-color:#3aa35b}
.vtags{display:flex;flex-direction:column;gap:4px}.vtag{display:block;border-radius:8px;padding:3px 10px;font-size:15px;color:var(--ink);border:1.5px solid}.vtag b{font-weight:800}
.vq{font-style:normal;font-weight:800;font-size:14px;color:var(--slate)}
.vn{background:#eef4ff;border-color:#4a7fd4}.vg{background:#eef9f0;border-color:#3aa35b}.vc{background:#fffbe6;border-color:#f2c200}
.zkst{margin-top:16px!important;white-space:normal!important}.zkst::before{content:none!important}
.zkey{background:#fff;border:2px solid var(--line);border-left:8px solid var(--navy);border-radius:12px;padding:10px 16px;font-size:19px;color:var(--ink)}.zkey b:first-child{color:var(--navy);margin-right:8px}
.zfc{display:flex;flex-direction:column;align-items:center;gap:12px;margin-top:8px}
.zfc .zfr{display:grid;grid-template-columns:1fr 1.3fr 1fr;gap:18px;width:100%}
.zfc .zbr{display:flex;flex-direction:column;align-items:center;gap:8px}
.zfc .znd{background:#fff;border:2px solid var(--line);border-radius:12px;padding:8px 14px;font-weight:800;text-align:center;font-size:19px;color:var(--navy);margin:0!important}
.zfc .zq2{border-left:8px solid var(--navy)}.zfc .zgr{border-top:6px solid #3aa35b}
.zfc .zbr:nth-child(1) .zgr{border-top-color:#f2c200}.zfc .zbr:nth-child(2) .zgr{border-top-color:#4a7fd4}
.zfc .zlab{font-size:18px;color:var(--slate);text-align:center;margin:0!important}
.zfc .st::before{content:none!important}
.slide .ztab.zbig{font-size:22px!important;margin:16px auto;width:100%}.slide .ztab.zbig td,.slide .ztab.zbig th{padding:14px 16px!important;white-space:normal!important}
.ztab.zbig tr.ry td:last-child{border-left:6px solid #f2c200}.ztab.zbig tr.rb td:last-child{border-left:6px solid #4a7fd4}.ztab.zbig tr.rg td:last-child{border-left:6px solid #3aa35b}
'''
build('S11-slides.html', '12MAG S11 · Which graph? · Slides', css=LESSON_CSS + DN_CSS, theme='cream')
