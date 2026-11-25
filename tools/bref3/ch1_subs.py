r"""Bound reference v3, by subchapter (Rocco, 26 Nov 2026): 1A-1I. Each page: our summary (own words; content from Cambridge U3&4, the Study Design,
our slide templates and the handwritten GenMathNotesFINAL notes in 02 Sources\Bound references) + that subchapter's Cambridge worked examples
(cropped verbatim). AoS 1 blue. 185 x 265 mm cut-out on A4.
House style (26 Nov review): every page = two columns of headed blocks; definitions as 'Term: meaning'; every formula in a FORMULA box (FB);
every sentence template in a TEMPLATE box (TPL, filled header); tips / key points / methods in a grey TIP box. Diagrams drawn from the data shown.
python3 tools/bref3/ch1_subs.py  ->  lessons/bref3/<sub> bound reference.pdf + Ch1 bound reference (all).pdf
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch1 import *   # CSS, helpers (T, fr, svg), diagrams, C, C2, C3, OUT, IMG

CSS2 = CSS + f"""
.sec{{break-before:page;padding:3mm 5mm 2mm}}
.sec:first-of-type{{break-before:auto}}
.ban{{margin-bottom:.6mm}}.ban span{{font-size:21pt}}
.ban .code{{font-size:14pt;color:#fff;background:{C};border-radius:5px;padding:0 2.2mm;margin-right:2mm;vertical-align:middle;font-family:'KB'}}
.two{{margin-bottom:2mm;border-bottom:1px solid #bbb;padding-bottom:1.5mm}}
.exh{{break-after:avoid;font-family:'KB';font-weight:bold;color:#444;font-size:12.5pt;margin:1mm 0 1.5mm}}
.exs img{{margin-bottom:2.5mm}}
.src2{{font-size:7.4pt;color:#888;font-family:Arial;margin-top:1mm}}
.fb{{border:2px solid {C};background:#eef3fb;border-radius:6px;padding:1.2mm 2.5mm 1.6mm;margin:1.6mm 0;text-align:center}}
.fb .lb,.tp .lb{{display:block;text-align:left;font-size:8.6pt;letter-spacing:.5px;text-transform:uppercase;color:{C};margin-bottom:.6mm}}
.fb .m{{font-family:'Times New Roman',serif;font-size:13pt;line-height:1.5}}
.tp{{border:2px solid {C};border-radius:6px;margin:1.6mm 0;background:#fff;overflow:hidden}}
.tp .lb{{background:{C};color:#fff;padding:.5mm 2.5mm;margin:0}}
.tp .bd{{padding:1.2mm 2.5mm 1.4mm;font-size:10.8pt;line-height:1.35}}
.tp .bd b{{color:{C};font-weight:normal}}
.tp .bl{{display:inline-block;min-width:9mm;border-bottom:1px solid #444}}
.tip{{background:#f0f0f0;border-left:3px solid #777;padding:1mm 2.5mm;margin:1.6mm 0;font-size:10.2pt}}
.tip .lb{{color:#555;font-size:8.6pt;letter-spacing:.5px;text-transform:uppercase;display:block}}
"""
def FB(*lines, label='Formula'):
    return f'<div class="fb"><span class="lb">{label}</span>' + ''.join(f'<div class="m">{l}</div>' for l in lines) + '</div>'
def TPL(title, body): return f'<div class="tp"><span class="lb">{title}</span><div class="bd">{body}</div></div>'
def TIP(label, body): return f'<div class="tip"><span class="lb">{label}</span>{body}</div>'
H = lambda t: f'<div class="h">{t}</div>'
BL = '<span class="bl"></span>'
SOCS = TPL('Report template · SOCS (like a sock)',
           f'<b>S</b>hape: The distribution is symmetric / positively skewed / negatively skewed.<br>'
           f'<b>O</b>utliers: There are no outliers. / There is an outlier at {BL}. / There are outliers at {BL} and {BL}.<br>'
           f'<b>C</b>entre: The distribution is centred at {BL}, the median.<br>'
           f'<b>S</b>pread: The middle 50% of values spread from {BL} (<i>Q</i>₁) to {BL} (<i>Q</i>₃), an IQR of {BL}. The range is {BL}.')
MED = f'median position = {fr("<i>n</i> + 1", "2")} th value'

def sec(code, title, left, right, exs=()):
    h = f'<div class="sec"><div class="ban"><span><span class="code">{code}</span>{title}</span></div><div class="two"><div>{left}</div><div>{right}</div></div>'
    if exs:
        h += '<div class="exh">Worked examples (Cambridge)</div><div class="exs">' + ''.join(img(n) for n in exs) + '</div>'
        h += f'<div class="src2">Cambridge General Mathematics Units 3&amp;4 (2023), {code}: Example{"s" if len(exs) > 1 else ""} {", ".join(map(str, exs))}.</div>'
    return h + '</div>'

S = {}
S['1A'] = sec('1A', 'Types of data', f"""
{H('Variables and data')}
{T('Variable', 'something we measure or classify, e.g. <i>height</i>, <i>eye colour</i>')}{T('Data', 'the values a variable takes')}
{tree()}
{H('Categorical: sorts into groups')}
{T('Nominal', 'groups with no order: eye colour, postcode, sport')}
{T('Ordinal', 'groups with a natural order: shirt size S/M/L, rating poor/ok/good')}""", f"""
{H('Numerical: a quantity')}
{T('Discrete', 'counted, whole values: number of siblings, goals')}
{T('Continuous', 'measured, any value in a range (as accurate as the instrument allows): height, time, mass')}
{H('Not sure?')}
<p>Can you find the average? No → <span class="t">categorical</span>.</p>
<p>Numbers that are only labels (postcodes, jersey numbers, 1 = yes) are categorical.</p>
<p>Recorded in groups (‘under 20’, ‘20–39’…) → ordinal.</p>
{TIP('Exam tip', '“What type of variable?” Give both levels, e.g. <i>categorical, ordinal</i>.')}""", (1,))

S['1B'] = sec('1B', 'Displaying and describing categorical data', f"""
{H('Frequency table')}
{T('Raw data', 'the values as collected, not yet organised')}
{T('Frequency', 'the count: how many in each category')}{T('% frequency', 'that count as a share of the total')}
{FB(f'% frequency = {fr("frequency", "total")} × 100%')}
<table class="g"><tr><th>Rating</th><th>Frequency</th><th>% frequency</th></tr><tr><td>bad</td><td>8</td><td>40</td></tr><tr><td>ok</td><td>8</td><td>40</td></tr><tr><td>good</td><td>4</td><td>20</td></tr><tr><th>Total</th><th>20</th><th>100</th></tr></table>
<p class="note">Frequencies add to the total; the % add to 100 (99.9 or 100.1 is rounding).</p>
{T('Mode (modal category)', 'the most frequent category: the tallest bar, the longest segment')}""", f"""
{H('Graphs')}
<div class="row">{bars([8, 8, 4], ['bad', 'ok', 'good'], 118, 72)}{seg([40, 40, 20], ['bad', 'ok', 'good'])}</div>
{T('Bar chart', 'one bar per category, gaps between bars; bars may go up or across; keep ordinal categories in order')}
{T('Segmented bar chart', 'one bar cut into the categories; a <i>percentage</i> segmented bar chart goes to 100%; read a segment as top − bottom')}
{TPL('Report template', f'The <i>variable</i> of <i>n</i> <i>individuals</i> were classified as {BL}. The majority / most, {BL}%, were <i>modal category</i>. Of the rest, {BL}% were {BL} and {BL}% were {BL}.')}
{TIP('Exam tip', '“Majority” only if over 50%. Quote the % for every category.')}""", (2, 4, 5))

S['1C'] = sec('1C', 'Displaying and describing numerical data', f"""
{H('Grouped frequency table')}
<p>Values grouped into <span class="t">intervals</span>: no gaps, no overlaps, about 5–15 of equal width. 30–&lt;35 = at least 30 but less than 35.</p>
<table class="g"><tr><th>Hours worked</th><th>Freq.</th><th>%</th></tr><tr><td>30.0–34.9</td><td>1</td><td>4.3</td></tr><tr><td>35.0–39.9</td><td>6</td><td>26.1</td></tr><tr><td>40.0–44.9</td><td>8</td><td>34.8</td></tr><tr><td>45.0–49.9</td><td>5</td><td>21.7</td></tr><tr><td>50.0–54.9</td><td>3</td><td>13.0</td></tr><tr><th>Total</th><th>23</th><th>99.9</th></tr></table>
{H('Histogram')}
<p>The graph of a grouped frequency table: one bar per interval, bars <span class="t">touch</span>, frequency (or %) up.</p>
<div class="row">{hist([1, 6, 8, 5, 3], [30, 35, 40, 45, 50, 55], 'hours worked')}</div>""", f"""
{H('Shape')}
<div class="row">{shape([1, 2, 4, 6, 4, 2, 1], 'symmetric', 'mean ≈ median ≈ mode')}{shape([2, 5, 3, 1, 2, 5, 2], 'bimodal', 'two peaks (modes)')}</div>
<div class="row">{shape([5, 7, 4, 3, 2, 1, 1], 'positively skewed', 'tail right → mean > median')}{shape([1, 1, 2, 3, 4, 7, 5], 'negatively skewed', '← tail left · mean < median')}</div>
{T('Outlier', 'a value well away from the rest (a gap in the histogram); it may or may not be an error')}
{SOCS}""", (7, 9))

STEM2 = f'''<div class="row" style="align-items:flex-start;font-family:'Times New Roman';font-size:11pt;gap:8mm">
<div><div class="note" style="text-align:center">regular</div><table style="border-collapse:collapse">{''.join(f'<tr><td style="border-right:1.5px solid #444;padding:0 4px;color:{C};text-align:right">{s}</td><td style="padding-left:5px">{l}</td></tr>' for s, l in (('1', '2 5 8'), ('2', '0 3 3 6 9'), ('3', '1 4')))}</table></div>
<div><div class="note" style="text-align:center">split stems</div><table style="border-collapse:collapse">{''.join(f'<tr><td style="border-right:1.5px solid #444;padding:0 4px;color:{C};text-align:right">{s}</td><td style="padding-left:5px;min-width:16mm">{l}</td><td class="note" style="padding-left:4px">{r}</td></tr>' for s, l, r in (('1', '2', '10–14'), ('1', '5 8', '15–19'), ('2', '0 3 3', '20–24'), ('2', '6 9', '25–29'), ('3', '1 4', '30–34')))}</table></div></div>
<p class="note" style="text-align:center">Key: 2 | 3 = 23</p>'''
S['1D'] = sec('1D', 'Dot plots and stem plots', f"""
{H('Dot plot')}
<p>One dot per value above a number line; repeated values <span class="t">stack</span>. Best for small data sets whose values are not widely spread out.</p>
{dots()}
<p class="note" style="text-align:center">number of pets · 11 values · mode 3</p>
{H('Which display?')}
{T('Dot plot', 'all types of data')}{T('Histogram, stem plot, boxplot', 'numerical data only')}{T('Bar chart, segmented bar chart', 'categorical data only')}
{H('Finding the median')}
{FB(MED)}""", f"""
{H('Stem plot')}
<p>The values in order, each split into a <span class="t">stem</span> (leading digits) and a <span class="t">leaf</span> (final digit). Like a histogram on its side, but every value is kept.</p>
{STEM2}
<p>Leaves in order and evenly spaced, one digit each; always give a <span class="t">key</span>. Few stems? <span class="t">Split</span> each stem: leaves 0–4, then 5–9.</p>
{SOCS}""", (10, 11))

S['1E'] = sec('1E', 'Logarithmic scales', f"""
{H('Logs base 10')}
{FB('log<sub>10</sub> <i>x</i> = <i>b</i> &nbsp;⇔&nbsp; 10<sup><i>b</i></sup> = <i>x</i>')}
<table class="g"><tr><th>actual value</th><td>0.01</td><td>0.1</td><td>1</td><td>10</td><td>100</td><td>1000</td></tr><tr><th>power form</th><td>10<sup>−2</sup></td><td>10<sup>−1</sup></td><td>10<sup>0</sup></td><td>10<sup>1</sup></td><td>10<sup>2</sup></td><td>10<sup>3</sup></td></tr><tr><th>log form</th><td>−2</td><td>−1</td><td>0</td><td>1</td><td>2</td><td>3</td></tr></table>
<p>Each step of 1 on the log scale is <span class="t">× 10</span>.</p>
{T('Number above 1', 'positive log')}{T('Number between 0 and 1', 'negative log')}{T('0 or a negative number', 'no log')}""", f"""
{H('Log scales')}
{T('Log scale', 'a scale where each mark is 10 times the one before')}
<p>Use one when the data cover several powers of 10 (e.g. 5 to 500 000) or are strongly <span class="t">positively skewed</span>. Taking log<sub>10</sub> of each value often makes the distribution <span class="t">symmetric</span>.</p>
{H('Back to real values')}
{FB('actual value = 10<sup>log value</sup>')}
<p>A bar from 2 to 3 holds values from 10<sup>2</sup> = 100 to 10<sup>3</sup> = 1000. A log value of 2.5 → 10<sup>2.5</sup> ≈ 316.</p>
{TIP('Exam tip', 'Say which scale you are reading: log(weight) = 2 means weight = 10<sup>2</sup> = 100 kg.')}""", (12, 13))

S['1F'] = sec('1F', 'Measures of centre and spread', f"""
{H('Centre')}
{T('Mode', 'the most frequent value; there may be more than one')}
{T('Median <i>M</i>', 'the middle of the ordered values')}
{T('Mean <i>x̄</i>', 'the average (use CAS)')}
{FB(MED, f'<i>x̄</i> = {fr("sum of the values", "number of values")} = {fr("Σ<i>x</i>", "<i>n</i>")}')}
{H('Spread')}
{T('Range', 'the spread of all the values')}{T('IQR', 'the spread of the middle 50%')}
{T('Standard deviation <i>s</i>', 'the typical distance of the values from the mean (CAS)')}
{FB('range = max − min', 'IQR = <i>Q</i>₃ − <i>Q</i>₁')}""", f"""
{H('Quartiles by hand')}
<p>1 Order the data and find <i>M</i>. &nbsp;2 Split into a lower and an upper half (leave <i>M</i> out if <i>n</i> is odd). &nbsp;3 <i>Q</i>₁ = median of the lower half; <i>Q</i>₃ = median of the upper half.</p>
{H('Mean or median?')}
<p>Symmetric: mean ≈ median · positively skewed: mean &gt; median · negatively skewed: mean &lt; median. Outliers pull the mean towards them.</p>
<table class="g"><tr><th>Shape</th><th>Centre</th><th>Spread</th></tr><tr><td>symmetric, no outliers</td><td>mean (or median)</td><td>sd (or IQR)</td></tr><tr><td>symmetric with outliers</td><td>median</td><td>IQR</td></tr><tr><td>skewed</td><td>median</td><td>IQR</td></tr></table>
{H('What works on what?')}
{T('Mode', 'all variables')}{T('Median, range', 'numerical and ordinal variables')}{T('Mean, sd', 'numerical variables only')}
{TIP('Key point', 'The median and IQR are <b>not</b> affected by outliers; the mean, sd and range are.')}""", (14, 18))

S['1G'] = sec('1G', 'The five-number summary and the boxplot', f"""
{H('Five-number summary')}
<p>min · <i>Q</i>₁ · <i>M</i> · <i>Q</i>₃ · max</p>
<p style="font-family:'Times New Roman';text-align:center;font-size:12pt;margin:1.5mm 0">3, 6, <u>7</u>, 7, 7, <b>8</b>, 13, 19, <u>20</u>, 22, 26</p>
<table class="g"><tr><th>min</th><th><i>Q</i>₁</th><th><i>M</i></th><th><i>Q</i>₃</th><th>max</th></tr><tr><td>3</td><td>7</td><td>8</td><td>20</td><td>26</td></tr></table>
<p class="note" style="text-align:center"><i>n</i> = 11: <i>M</i> is the 6th value; halves 3–7 and 13–26 (leave <i>M</i> out)</p>
{H('Outliers')}
{FB('lower fence = <i>Q</i>₁ − 1.5 × IQR', 'upper fence = <i>Q</i>₃ + 1.5 × IQR')}
<p>A value below the lower fence or above the upper fence is an <span class="t">outlier</span>.</p>""", f"""
{H('Boxplot')}
{boxplot()}
<p>Box from <i>Q</i>₁ to <i>Q</i>₃ with a line at <i>M</i>; whiskers stop at the last value inside the fences; outliers are dots. Each whisker and each half of the box holds about <span class="t">25%</span>.</p>
{H('Boxplot shapes')}
{T('Symmetric', 'median near the middle of the box, whiskers about equal')}
{T('Positively skewed', 'longer box half and whisker on the right')}{T('Negatively skewed', 'longer box half and whisker on the left')}
{SOCS}""", (22, 26))

S['1H'] = sec('1H', 'The normal distribution and z-scores', f"""
{H('The normal distribution')}
<p>Symmetric and bell-shaped: mean = median = mode; 50% of values on each side of the mean.</p>
{bell(290)}
{FB('68% within 1 sd of the mean', '95% within 2 sd', '99.7% within 3 sd', label='68–95–99.7% rule')}
<p class="note">Halves: 34%, 47.5%, 49.85%. Each tail beyond 2 sd: 2.5%; beyond 3 sd: 0.15%. Only for approximately normal data.</p>""", f"""
{H('Standardised (<i>z</i>) scores')}
{FB(f'<i>z</i> = {fr("<i>x</i> − <i>x̄</i>", "<i>s</i>")}', '<i>x</i> = <i>x̄</i> + <i>z</i> × <i>s</i>')}
{T('<i>z</i>-score', 'how many standard deviations a value is above (+) or below (−) the mean; <i>z</i>-scores have mean 0 and sd 1')}
<table class="g"><tr><th><i>z</i></th><th>actual value</th></tr><tr><td>&gt; 0</td><td>above the mean</td></tr><tr><td>0</td><td>= the mean</td></tr><tr><td>&lt; 0</td><td>below the mean</td></tr><tr><td>1</td><td><i>x̄</i> + <i>s</i></td></tr><tr><td>−2</td><td><i>x̄</i> − 2<i>s</i></td></tr></table>
{T('Comparing scores', 'work out <i>z</i> for each score; the larger <i>z</i> is the better relative result')}
{TIP('Method', 'Write the formula · substitute each value · one step per line · answer in context.')}""", (29, 30, 32, 33))

S['1I'] = sec('1I', 'Populations and samples', f"""
{H('Population and sample')}
{T('Population', 'every individual we want to know about')}{T('Sample', 'the group selected from the population and actually measured')}
{T('Random sample', 'every member of the population has the same chance of being chosen: the best way to get a sample that represents the population')}""", f"""
{H('Notation')}
<table class="g"><tr><th></th><th>population</th><th>sample</th></tr><tr><td>mean</td><td><i>μ</i></td><td><i>x̄</i></td></tr><tr><td>standard deviation</td><td><i>σ</i></td><td><i>s</i></td></tr></table>
<p>We use sample values to estimate population values. Different samples give different results; larger samples vary less.</p>""")

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    from playwright.sync_api import sync_playwright
    def pdf(name, secs):
        h = OUT / f'{name}.html'
        h.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS2}</style></head><body><div class="cut"></div>{"".join(secs)}</body></html>')
        pg.goto(h.as_uri()); pg.wait_for_timeout(300); pg.pdf(path=str(OUT / f'{name}.pdf'), print_background=True, prefer_css_page_size=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, v in S.items(): pdf(f'{k} bound reference', [v])
        pdf('Ch1 bound reference (all)', list(S.values())); b.close()
    print('ok')
