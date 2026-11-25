r"""Bound reference v3 (Rocco, 26 Nov 2026): one section per chapter, 2 pages, in the style of the handwritten GoodNotes notes
(02 Sources\Bound references\General Maths 3 4 - Handwritten notes (GenMathNotesFINAL).pdf): coloured title banner, grid paper,
'Term: meaning' lines in two columns, small diagrams. Content in our own words (Cambridge U3&4 Ch 1, Study Design, our slide templates);
page 3 = a few Cambridge worked examples, cropped verbatim (tools/bref2/img/ch1/). Printed inside a 185 x 265 mm cut-out.
Fonts: Patrick Hand, Kalam (SIL Open Font Licence, Google Fonts).
python3 tools/bref3/ch1.py  ->  lessons/bref3/Ch1 bound reference.pdf
"""
import base64, math
from pathlib import Path
from collections import Counter
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; OUT = ROOT / 'lessons' / 'bref3'
IMG = ROOT / 'tools' / 'bref2' / 'img' / 'ch1'
C = '#1f4fa0'; C2 = '#cfdcf3'; C3 = '#163a78'; INK = '#222'   # chapter 1 colour: pink

def font(name, fam, w='normal'):
    b = base64.b64encode((HERE / 'fonts' / name).read_bytes()).decode()
    return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/ttf;base64,{b})}}"
CSS = font('PatrickHand-Regular.ttf', 'PH') + font('Kalam-Bold.ttf', 'KB', 'bold') + font('Kalam-Regular.ttf', 'KR') + f"""
@page{{size:A4;margin:16mm 12.5mm}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:'PH',sans-serif;color:{INK};font-size:10.6pt;line-height:1.22}}
.cut{{position:fixed;top:0;left:0;width:185mm;height:265mm;border:1.2px dashed #777;z-index:-1;
  background-color:#fffdfb;background-image:linear-gradient(#eee 0.4px,transparent 0.4px),linear-gradient(90deg,#eee 0.4px,transparent 0.4px);background-size:5mm 5mm}}
.cut::before{{content:"✂";position:absolute;top:-4.3mm;left:4mm;font-size:11pt;color:#777}}
.pg{{height:265mm;padding:3mm 5mm 3mm;break-after:page;position:relative;overflow:hidden}}
.pg:last-child{{break-after:auto}}
.ban{{text-align:center;margin:0 0 2mm}}
.ban span{{font-family:'KB';font-weight:bold;font-size:25pt;color:#444;background:linear-gradient(transparent 38%,{C2} 38%,{C2} 88%,transparent 88%);padding:0 5mm;border-radius:8px}}
.sub{{text-align:center;font-size:9pt;color:#777;margin:-1.5mm 0 2mm}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:0 5mm;border-top:1px solid #bbb}}
.two>div{{padding-top:1.5mm}}.two>div:first-child{{border-right:1px solid #bbb;padding-right:4mm}}
.t{{color:{C};font-size:11.6pt}}
.h{{color:{C};font-size:12.4pt;margin:2.2mm 0 .6mm;text-decoration:underline;text-decoration-color:{C2};text-decoration-thickness:2px}}
.h:first-child{{margin-top:0}}
p{{margin:.5mm 0}}
.f{{font-family:'Times New Roman',serif;font-size:11.5pt;text-align:center;margin:1mm 0}}
.fr{{display:inline-block;vertical-align:middle;text-align:center}}.fr>span{{display:block}}.fr>span:first-child{{border-bottom:1px solid {INK};padding:0 2px}}
.tpl{{border:1.4px solid {C};border-radius:4px;padding:1.2mm 2.4mm;margin:1.2mm 0;background:#fff}}
.tpl b{{color:{C};font-weight:normal}}
.note{{color:#666;font-size:9.6pt}}
table.g{{border-collapse:collapse;margin:1mm auto;font-size:10pt}}table.g td,table.g th{{border:1px solid #555;padding:.3mm 2mm;text-align:center;font-weight:normal}}table.g th{{background:{C2}}}
.row{{display:flex;justify-content:space-around;align-items:flex-end;gap:2mm}}
svg{{display:block;margin:.6mm auto}}svg text{{font-family:'PH'}}
.exs{{column-count:2;column-gap:5mm}}.exs img{{width:100%;display:block;margin:0 0 3mm;break-inside:avoid}}
.src{{position:absolute;bottom:2mm;left:5mm;right:5mm;font-size:7.6pt;color:#888;font-family:Arial}}
"""
def fr(a, b): return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
def T(term, text): return f'<p><span class="t">{term}:</span> {text}</p>'
def svg(w, h, g): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-size="9">{g}</svg>'

def tree():
    box = lambda x, y, w, t, f='#fff': f'<rect x="{x-w/2}" y="{y}" width="{w}" height="17" rx="5" fill="{f}" stroke="{C3}"/><text x="{x}" y="{y+12.5}" text-anchor="middle" font-size="10.5">{t}</text>'
    ln = lambda x1, y1, x2, y2: f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{C3}" stroke-width="1.4"/>'
    g = ln(150, 19, 78, 34) + ln(150, 19, 222, 34) + ln(78, 51, 42, 66) + ln(78, 51, 114, 66) + ln(222, 51, 186, 66) + ln(222, 51, 258, 66)
    g += box(150, 2, 70, 'Variables', C2) + box(78, 34, 82, 'Categorical', C2) + box(222, 34, 82, 'Numerical', C2)
    g += box(42, 66, 62, 'Nominal') + box(114, 66, 62, 'Ordinal') + box(186, 66, 62, 'Discrete') + box(258, 66, 62, 'Continuous')
    for x, t in ((42, 'no order'), (114, 'natural order'), (186, 'counted'), (258, 'measured')): g += f'<text x="{x}" y="96" text-anchor="middle" fill="#666">{t}</text>'
    return svg(300, 100, g)
def bars(vals, labs, w=130, h=92, maxv=None, hatch=True, yl='frequency', xl=''):
    """Bar chart with a labelled frequency scale; gaps between bars."""
    maxv = maxv or max(vals); X0, Y0 = 30, h - 22; bw = (w - X0 - 4) / len(vals); K = (Y0 - 6) / maxv
    g = f'<line x1="{X0}" y1="{Y0}" x2="{w}" y2="{Y0}" stroke="#444"/><line x1="{X0}" y1="4" x2="{X0}" y2="{Y0}" stroke="#444"/>'
    step = 2 if maxv <= 10 else 5
    g += ''.join(f'<line x1="{X0-3}" y1="{Y0-f*K:.1f}" x2="{X0}" y2="{Y0-f*K:.1f}" stroke="#444"/><text x="{X0-5}" y="{Y0-f*K+3:.1f}" text-anchor="end">{f}</text>' for f in range(0, maxv + 1, step))
    for i, (v, l) in enumerate(zip(vals, labs)):
        x = X0 + 4 + i * bw; g += f'<rect x="{x:.1f}" y="{Y0-v*K:.1f}" width="{bw*.68:.1f}" height="{v*K:.1f}" fill="{C2}" stroke="{C}"/><text x="{x+bw*.34:.1f}" y="{Y0+10}" text-anchor="middle">{l}</text>'
    g += f'<text x="9" y="{Y0/2}" transform="rotate(-90 9 {Y0/2})" text-anchor="middle">{yl}</text>' + (f'<text x="{(X0+w)/2}" y="{h-2}" text-anchor="middle">{xl}</text>' if xl else '')
    return svg(w, h, g)
def hist(vals, edges, xl='', yl='frequency', w=190, h=96):
    """A real histogram: bars touch, labels on the interval boundaries, frequency scale."""
    n = len(vals); X0, Y0 = 24, h - 22; bw = (w - X0 - 8) / n; top = max(vals); K = (Y0 - 6) / (top + .5)
    g = ''.join(f'<rect x="{X0+i*bw:.1f}" y="{Y0-v*K:.1f}" width="{bw:.1f}" height="{v*K:.1f}" fill="{C2}" stroke="{C}"/>' for i, v in enumerate(vals))
    g += f'<line x1="{X0}" y1="{Y0}" x2="{X0+n*bw}" y2="{Y0}" stroke="#444"/><line x1="{X0}" y1="4" x2="{X0}" y2="{Y0}" stroke="#444"/>'
    g += ''.join(f'<text x="{X0+i*bw:.1f}" y="{Y0+10}" text-anchor="middle">{e}</text>' for i, e in enumerate(edges))
    g += ''.join(f'<line x1="{X0-3}" y1="{Y0-f*K:.1f}" x2="{X0}" y2="{Y0-f*K:.1f}" stroke="#444"/><text x="{X0-5}" y="{Y0-f*K+3:.1f}" text-anchor="end">{f}</text>' for f in range(0, top + 1, 2))
    g += f'<text x="{X0+n*bw/2}" y="{h-2}" text-anchor="middle">{xl}</text><text x="8" y="{Y0/2}" transform="rotate(-90 8 {Y0/2})" text-anchor="middle">{yl}</text>'
    return svg(w, h, g)
def seg(pcs, labs, w=150, h=92, xl='rating'):
    """Percentage segmented bar chart: % scale 0-100 with ticks, horizontal axis, key."""
    fills = ['#eef3fb', C2, '#6f93cf', C3]; X0, Y0 = 30, h - 22; K = (Y0 - 6) / 100; y = Y0; g = ''
    for p, l, f in zip(pcs, labs, fills):
        y -= p * K; g += f'<rect x="{X0+10}" y="{y:.1f}" width="30" height="{p*K:.1f}" fill="{f}" stroke="{C3}"/>'
    g += f'<line x1="{X0}" y1="4" x2="{X0}" y2="{Y0}" stroke="#444"/><line x1="{X0}" y1="{Y0}" x2="{X0+52}" y2="{Y0}" stroke="#444"/>'
    g += ''.join(f'<line x1="{X0-3}" y1="{Y0-v*K:.1f}" x2="{X0}" y2="{Y0-v*K:.1f}" stroke="#444"/><text x="{X0-5}" y="{Y0-v*K+3:.1f}" text-anchor="end">{v}</text>' for v in range(0, 101, 20))
    g += f'<text x="{X0+25}" y="{Y0+10}" text-anchor="middle">{xl}</text><text x="9" y="{Y0/2}" transform="rotate(-90 9 {Y0/2})" text-anchor="middle">percentage (%)</text>'
    g += ''.join(f'<rect x="{X0+58}" y="{10+i*12}" width="7" height="7" fill="{f}" stroke="{C3}"/><text x="{X0+68}" y="{16.5+i*12}">{l} {p}%</text>' for i, (p, l, f) in enumerate(reversed(list(zip(pcs, labs, fills)))))
    return svg(w, h, g)
def shape(v, t, sub):
    bw = 11; g = ''.join(f'<rect x="{4+i*bw}" y="{46-x*5}" width="{bw}" height="{x*5}" fill="{C2}" stroke="{C}"/>' for i, x in enumerate(v))
    return svg(4 + len(v) * bw + 4, 72, g + f'<line x1="2" y1="46" x2="{6+len(v)*bw}" y2="46" stroke="#444"/><text x="{4+len(v)*bw/2}" y="57" text-anchor="middle" fill="{C}" font-size="9.5">{t}</text><text x="{4+len(v)*bw/2}" y="68" text-anchor="middle" fill="#666" font-size="8.5">{sub}</text>')
def dots():
    vals = [1, 2, 2, 3, 3, 3, 3, 4, 4, 5, 7]; g = f'<line x1="10" y1="52" x2="170" y2="52" stroke="#444"/>'
    g += ''.join(f'<text x="{10+i*20}" y="62" text-anchor="middle">{i}</text>' for i in range(9))
    for v, c in Counter(vals).items(): g += ''.join(f'<circle cx="{10+v*20}" cy="{46-k*8}" r="3.3" fill="{C3}"/>' for k in range(c))
    return svg(180, 66, g)
def boxplot(lab=True):
    sx = lambda v: 12 + (v - 10) * 4.6
    g = f'<line x1="{sx(10)}" y1="52" x2="{sx(50)}" y2="52" stroke="#444"/>' + ''.join(f'<text x="{sx(v)}" y="62" text-anchor="middle">{v}</text>' for v in range(10, 51, 10))
    g += f'<rect x="{sx(20)}" y="20" width="{sx(28)-sx(20)}" height="18" fill="{C2}" stroke="{C3}"/><line x1="{sx(23)}" y1="20" x2="{sx(23)}" y2="38" stroke="{C3}" stroke-width="2"/>'
    g += f'<line x1="{sx(14)}" y1="29" x2="{sx(20)}" y2="29" stroke="{C3}"/><line x1="{sx(28)}" y1="29" x2="{sx(38)}" y2="29" stroke="{C3}"/><circle cx="{sx(47)}" cy="29" r="2.6" fill="#fff" stroke="{C3}"/>'
    g += f'<line x1="{sx(40)}" y1="14" x2="{sx(40)}" y2="44" stroke="{C}" stroke-dasharray="2 2"/>'
    for v, l, y in ((14, 'min', 14), (20, 'Q₁', 14), (23, 'M', 8), (28, 'Q₃', 14), (38, 'whisker end', 8), (47, 'outlier', 14), (40, 'fence', 50)):
        g += f'<text x="{sx(v)}" y="{y if v != 40 else 48}" text-anchor="middle" fill="{C if v == 40 else INK}" font-size="8.5">{l}</text>'
    return svg(205, 66, g)
def bell(w=270):
    """Normal curve: dotted line at each sd up to the curve; % labels in the bands under the curve, tails labelled outside with a leader."""
    X0, Y0, sd, A = w / 2, 78, w / 7.6, 58
    f = lambda t: Y0 - A * math.exp(-t * t / 2)
    pts = ' '.join(f'{X0+t*sd:.1f},{f(t):.1f}' for t in [i / 20 for i in range(-76, 77)])
    g = ''
    for a, b, c in ((-1, 1, C2), (1, 2, '#eef3fb'), (-2, -1, '#eef3fb')):
        p = ' '.join(f'{X0+t*sd:.1f},{f(t):.1f}' for t in [a + (b - a) * i / 30 for i in range(31)])
        g += f'<polygon points="{X0+a*sd},{Y0} {p} {X0+b*sd},{Y0}" fill="{c}"/>'
    for k in range(-3, 4):
        x = X0 + k * sd; g += f'<line x1="{x:.1f}" y1="{Y0}" x2="{x:.1f}" y2="{f(k):.1f}" stroke="{C3}" stroke-dasharray="2 2" stroke-width=".9"/>'
    g += f'<polyline points="{pts}" fill="none" stroke="{C3}" stroke-width="1.8"/><line x1="4" y1="{Y0}" x2="{w-4}" y2="{Y0}" stroke="#444"/>'
    labs = ['x̄ − 3s', 'x̄ − 2s', 'x̄ − s', 'x̄', 'x̄ + s', 'x̄ + 2s', 'x̄ + 3s']
    for k in range(-3, 4):
        x = X0 + k * sd; g += f'<text x="{x:.1f}" y="{Y0+11}" text-anchor="middle" font-size="8">{labs[k+3]}</text><text x="{x:.1f}" y="{Y0+21}" text-anchor="middle" font-size="8" fill="{C}">z = {k}</text>'
    for m in (-.5, .5): g += f'<text x="{X0+m*sd:.1f}" y="{Y0-12}" text-anchor="middle" font-size="9">34%</text>'
    for m in (-1.5, 1.5): g += f'<text x="{X0+m*sd:.1f}" y="{Y0-4}" text-anchor="middle" font-size="7.5">13.5%</text>'
    for m in (-2.5, 2.5):
        x = X0 + m * sd; tx = X0 + (3.25 if m > 0 else -3.25) * sd
        g += f'<line x1="{x:.1f}" y1="{Y0-2}" x2="{tx:.1f}" y2="{Y0-22}" stroke="#777" stroke-width=".7"/><text x="{tx:.1f}" y="{Y0-25}" text-anchor="middle" font-size="8">2.35%</text>'
    return svg(w, 104, g)
def logline():
    g = f'<line x1="10" y1="22" x2="250" y2="22" stroke="#444"/>'
    for i, (a, b) in enumerate((('0.01', '−2'), ('0.1', '−1'), ('1', '0'), ('10', '1'), ('100', '2'), ('1000', '3'), ('10 000', '4'))):
        x = 18 + i * 37; g += f'<line x1="{x}" y1="18" x2="{x}" y2="26" stroke="#444"/><text x="{x}" y="13" text-anchor="middle">{a}</text><text x="{x}" y="38" text-anchor="middle" fill="{C}">{b}</text>'
    return svg(262, 42, g + f'<text x="2" y="13" font-size="8" fill="#666">x</text><text x="0" y="38" font-size="8" fill="{C}">log</text>')

STEM = f'''<div class="row" style="align-items:flex-start;font-family:'Times New Roman';font-size:10.5pt">
<table style="border-collapse:collapse"><tr><td style="border-right:1.5px solid #444;padding:0 3px;color:{C}">1</td><td style="padding-left:4px">2 5 8</td></tr><tr><td style="border-right:1.5px solid #444;padding:0 3px;color:{C}">2</td><td style="padding-left:4px">0 3 3 6 9</td></tr><tr><td style="border-right:1.5px solid #444;padding:0 3px;color:{C}">3</td><td style="padding-left:4px">1 4</td></tr></table>
<table style="border-collapse:collapse"><tr><td style="border-right:1.5px solid #444;padding:0 3px;color:{C}">1</td><td style="padding-left:4px">2</td><td class="note" style="padding-left:6px">10–14</td></tr><tr><td style="border-right:1.5px solid #444;padding:0 3px;color:{C}">1</td><td style="padding-left:4px">5 8</td><td class="note" style="padding-left:6px">15–19</td></tr>
<tr><td style="border-right:1.5px solid #444;padding:0 3px;color:{C}">2</td><td style="padding-left:4px">0 3 3</td><td class="note" style="padding-left:6px">20–24</td></tr><tr><td style="border-right:1.5px solid #444;padding:0 3px;color:{C}">2</td><td style="padding-left:4px">6 9</td><td class="note" style="padding-left:6px">25–29</td></tr>
<tr><td style="border-right:1.5px solid #444;padding:0 3px;color:{C}">3</td><td style="padding-left:4px">1 4</td><td class="note" style="padding-left:6px">30–34</td></tr></table></div>
<p class="note" style="text-align:center">regular · split stems (same data) · key: 2 | 3 = 23</p>'''

P1 = f'''<div class="pg"><div class="ban"><span>Data Distributions</span></div><div class="sub">Chapter 1 · 1A–1D · page 1 of 2</div><div class="two"><div>
{T('Variable', 'something we measure or classify, e.g. <i>height</i>, <i>eye colour</i>')}{T('Data', 'the values a variable takes')}
{tree()}
<p class="note">Numbers used as labels (postcodes, 1 = yes) are categorical. Can you average it? No → categorical.</p>
<div class="h">Frequency table (1B)</div>
{T('Frequency', 'the count: how many in each category')}{T('% frequency', 'that count as a share of the total')}
<div class="f">% frequency = {fr('frequency', 'total')} × 100%</div>
<table class="g"><tr><th>Rating</th><th>Frequency</th><th>% frequency</th></tr><tr><td>bad</td><td>8</td><td>40</td></tr><tr><td>ok</td><td>8</td><td>40</td></tr><tr><td>good</td><td>4</td><td>20</td></tr><tr><th>Total</th><th>20</th><th>100</th></tr></table>
<p class="note">The % may add to 99.9 or 100.1 (rounding).</p>
<div class="h">Graphs of categorical data</div>
<div class="row">{bars([8, 8, 4], ['bad', 'ok', 'good'], 118, 72)}{seg([40, 40, 20], ['bad', 'ok', 'good'])}</div>
{T('Bar chart', 'one bar per category, gaps between bars; keep ordinal categories in order')}
{T('Segmented bar chart', 'one 100% bar cut into the % of each category; read a segment as top − bottom')}
{T('Mode', 'the most frequent category (the tallest bar)')}
<div class="tpl"><b>Report:</b> The <i>variable</i> of <i>n</i> <i>individuals</i> were classified as … The majority / most, __%, were <i>mode</i>. Of the rest, __% were … and __% were …</div>
<p class="note">“Majority” only if the % is over 50.</p>
</div><div>
<div class="h">Grouped frequency table (1C)</div>
<p>Many values? Group them into <span class="t">intervals</span>: no gaps, no overlaps, about 5–15 of equal width. 30–&lt;35 = at least 30 but less than 35.</p>
{T('Histogram', 'graph of a grouped frequency table: bars touch, frequency (or %) up')}
<div class="h">Shapes</div>
<div class="row">{shape([1, 2, 4, 6, 4, 2, 1], 'symmetric', 'mean ≈ median')}{shape([2, 5, 3, 1, 2, 5, 2], 'bimodal', 'two peaks')}</div>
<div class="row">{shape([5, 7, 4, 3, 2, 1, 1], 'positively skewed', 'tail right → mean > median')}{shape([1, 1, 2, 3, 4, 7, 5], 'negatively skewed', '← tail left · mean < median')}</div>
{T('Outlier', 'a value well away from the rest (a gap in the graph)')}
<div class="h">Dot plot (1D)</div>
<div class="row"><p style="flex:1">One dot per value; repeated values stack. Small data sets of discrete values.</p>{dots()}</div>
<div class="h">Stem plot (1D)</div>
<p>Each value = a <span class="t">stem</span> (leading digits) + a <span class="t">leaf</span> (last digit). Leaves in order, always a key. Too few stems? Split them (leaves 0–4, 5–9).</p>
{STEM}
<div class="h">Which display?</div>
{T('Categorical', 'bar chart, segmented bar chart')}{T('Numerical', 'histogram, dot plot, stem plot, boxplot')}
<div class="h">Describe a numerical distribution: SOCS</div>
<div class="tpl"><b>S</b> The distribution is symmetric / positively / negatively skewed.<br><b>O</b> There are no outliers / is an outlier at __.<br><b>C</b> The distribution is centred at __, the median.<br><b>S</b> The range / IQR is __.</div>
</div></div></div>'''

P2 = f'''<div class="pg"><div class="ban"><span>Data Distributions</span></div><div class="sub">Chapter 1 · 1E–1I · page 2 of 2</div><div class="two"><div>
<div class="h">Log scales (1E)</div>
<div class="f">log<sub>10</sub> <i>x</i> = <i>b</i> &nbsp;means&nbsp; 10<sup><i>b</i></sup> = <i>x</i></div>
{logline()}
<p>Each step of 1 on a log scale is <span class="t">× 10</span>. Use one when data cover several powers of 10 or are strongly positively skewed: taking logs often makes the distribution symmetric.</p>
<p class="note">Back to real values: log value 2.5 → 10<sup>2.5</sup> ≈ 316.</p>
<div class="h">Centre (1F)</div>
{T('Mode', 'most frequent value')}
{T('Median <i>M</i>', f'middle of the ordered data; the ({fr("<i>n</i> + 1", "2")}) th value')}
{T('Mean <i>x̄</i>', f'{fr("sum of values", "number of values")} = {fr("Σ<i>x</i>", "<i>n</i>")} (CAS)')}
<div class="h">Spread (1F)</div>
{T('Range', 'max − min')}{T('IQR', '<i>Q</i>₃ − <i>Q</i>₁: the spread of the middle 50%')}
{T('Standard deviation <i>s</i>', 'typical distance of the values from the mean (CAS)')}
<div class="h">Which pair?</div>
<table class="g"><tr><th>Shape</th><th>Centre</th><th>Spread</th></tr><tr><td>symmetric, no outliers</td><td>mean</td><td>sd</td></tr><tr><td>skewed or outliers</td><td>median</td><td>IQR</td></tr></table>
<p class="note">Median and IQR are not affected by outliers; mean, sd and range are.</p>
<div class="h">Five-number summary (1G)</div>
<p style="font-family:'Times New Roman';text-align:center;font-size:11pt">3, 6, 7, 7, 7, 8, 13, 19, 20, 22, 26</p>
<p style="text-align:center" class="note">min 3 · <i>Q</i>₁ 7 · <i>M</i> 8 · <i>Q</i>₃ 20 · max 26 &nbsp;(leave <i>M</i> out of the halves when <i>n</i> is odd)</p>
<div class="h">Boxplot and outliers (1G)</div>
{boxplot()}
<div class="f">lower fence = <i>Q</i>₁ − 1.5 × IQR</div><div class="f">upper fence = <i>Q</i>₃ + 1.5 × IQR</div>
<p>Outside a fence → <span class="t">outlier</span> (a dot). Whiskers stop at the last value inside the fences. Each quarter holds about 25%.</p>
</div><div>
<div class="h">Boxplot shapes</div>
{T('Symmetric', 'median in the middle of the box, whiskers about equal')}
{T('Positively skewed', 'longer right whisker / right part of the box')}
{T('Negatively skewed', 'longer left whisker / left part of the box')}
<div class="h">The normal distribution (1H)</div>
<p>Symmetric and bell-shaped: mean = median = mode.</p>
{bell(290)}
{T('68–95–99.7% rule', '68% within 1 sd of the mean, 95% within 2 sd, 99.7% within 3 sd')}
<p class="note">Halves: 34%, 47.5%, 49.85%. Tails beyond 2 sd: 2.5% each; beyond 3 sd: 0.15% each.</p>
<div class="h">Standardised scores (1H)</div>
<div class="f"><i>z</i> = {fr('<i>x</i> − <i>x̄</i>', '<i>s</i>')} &nbsp;&nbsp;&nbsp; <i>x</i> = <i>x̄</i> + <i>z</i> × <i>s</i></div>
{T('<i>z</i>', 'how many standard deviations a value is above (+) or below (−) the mean')}
<p><i>z</i> &gt; 0 → above the mean · <i>z</i> = 0 → the mean · <i>z</i> &lt; 0 → below the mean</p>
{T('Comparing', 'work out <i>z</i> for each score; the larger <i>z</i> is the better relative result')}
<div class="tpl"><b>Method:</b> write the formula · substitute each value · one step per line · answer in context.</div>
<div class="h">Populations and samples (1I)</div>
{T('Population', 'every individual we want to know about')}{T('Sample', 'the group we actually measure; random → every member has the same chance')}
<table class="g"><tr><th></th><th>population</th><th>sample</th></tr><tr><td>mean</td><td><i>μ</i></td><td><i>x̄</i></td></tr><tr><td>sd</td><td><i>σ</i></td><td><i>s</i></td></tr></table>
</div></div></div>'''

def img(n): return f'<img src="data:image/png;base64,{base64.b64encode((IMG / f"ex{n}.png").read_bytes()).decode()}">'
P3 = f'''<div class="pg"><div class="ban"><span>Worked Examples</span></div><div class="sub">Chapter 1 · from Cambridge</div>
<div class="exs">{''.join(img(n) for n in (5, 9, 22, 26, 29, 30))}</div>
<div class="src">Worked examples: Cambridge General Mathematics Units 3&amp;4 (2023), Examples 5, 9, 22, 26, 29, 30 (sections 1B, 1C, 1G, 1H).</div></div>'''

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    h = OUT / 'Ch1 bound reference.html'
    h.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="cut"></div>{P1}{P2}{P3}</body></html>')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto(h.as_uri()); pg.wait_for_timeout(500)
        pg.pdf(path=str(OUT / 'Ch1 bound reference.pdf'), print_background=True, prefer_css_page_size=True); b.close()
    print('ok')
