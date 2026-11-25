r"""Bound reference cards, version 2 (Rocco, 25 Nov 2026): super simple, half A4, black and white + one grey.
Content written for 12MAG (own words, own diagrams); style reference only: ATAR Notes course notes (plain headings, centred formulas,
numbered how-tos, one grey key-point box). Templates match the slides exactly.
python3 tools/bref2/build.py 1A 1B 1C  ->  lessons/bref2/<sub> bound reference.pdf + a combined sample
"""
import os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'lessons' / 'bref2'

CSS = r'''
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:Arial,"Liberation Sans",Helvetica,sans-serif;color:#000}
.pg{width:210mm;height:297mm;display:flex;flex-direction:column}
.card{height:148.5mm;padding:7mm 9mm 6mm;border-bottom:1px dashed #888;position:relative;overflow:hidden;font-size:9.6pt;line-height:1.32}
.card:last-child{border-bottom:none}
.hd{display:flex;align-items:baseline;gap:3mm;border-bottom:1.6px solid #000;padding-bottom:1.2mm;margin-bottom:2.6mm}
.hd .c{font-size:15pt;font-weight:bold}.hd .t{font-size:12.5pt;font-weight:bold}.hd .s{margin-left:auto;font-size:8pt;color:#555}
h3{font-size:10.2pt;margin:2.6mm 0 1mm}
h3:first-child{margin-top:0}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:6mm}
.f{text-align:center;font-size:11.5pt;margin:1.4mm 0;font-family:"Times New Roman",serif}
.f i{font-family:"Times New Roman",serif}
.key{background:#e8e8e8;padding:1.6mm 2.6mm;margin:2mm 0;border-left:2.2px solid #000}
.key b:first-child{display:block;font-size:8pt;text-transform:uppercase;letter-spacing:.4px;margin-bottom:.6mm}
.tpl{border:1.4px solid #000;padding:1.6mm 2.6mm;margin:1.6mm 0}
.tpl .l{font-size:8pt;font-weight:bold;text-transform:uppercase;letter-spacing:.4px;margin-bottom:.6mm}
.bl{display:inline-block;min-width:14mm;border-bottom:1px solid #000}
table.t{border-collapse:collapse;margin:1mm auto;font-size:9pt}
table.t th,table.t td{border:1px solid #000;padding:.6mm 2.2mm;text-align:center}
table.t th{background:#e8e8e8}
ol,ul{margin:.6mm 0 .6mm 5mm;padding:0}li{margin:.4mm 0}
.sm{font-size:8.4pt;color:#333}
svg{display:block;margin:1mm auto}
'''

def card(code, title, body, side=''):
    return f'<div class="card"><div class="hd"><span class="c">{code}</span><span class="t">{title}</span><span class="s">{side}</span></div>{body}</div>'

# ---------------------------------------------------------------- 1A
TREE = '''<svg width="300" height="120" viewBox="0 0 300 120" font-size="11" font-family="Arial">
<rect x="110" y="2" width="80" height="22" fill="#e8e8e8" stroke="#000"/><text x="150" y="17" text-anchor="middle" font-weight="bold">Data</text>
<line x1="150" y1="24" x2="70" y2="44" stroke="#000"/><line x1="150" y1="24" x2="230" y2="44" stroke="#000"/>
<rect x="20" y="44" width="100" height="22" fill="#fff" stroke="#000"/><text x="70" y="59" text-anchor="middle" font-weight="bold">Categorical</text>
<rect x="180" y="44" width="100" height="22" fill="#fff" stroke="#000"/><text x="230" y="59" text-anchor="middle" font-weight="bold">Numerical</text>
<line x1="70" y1="66" x2="35" y2="86" stroke="#000"/><line x1="70" y1="66" x2="105" y2="86" stroke="#000"/>
<line x1="230" y1="66" x2="195" y2="86" stroke="#000"/><line x1="230" y1="66" x2="265" y2="86" stroke="#000"/>
<text x="35" y="99" text-anchor="middle">nominal</text><text x="105" y="99" text-anchor="middle">ordinal</text>
<text x="195" y="99" text-anchor="middle">discrete</text><text x="265" y="99" text-anchor="middle">continuous</text>
<text x="35" y="113" text-anchor="middle" font-size="9" fill="#444">no order</text><text x="105" y="113" text-anchor="middle" font-size="9" fill="#444">has an order</text>
<text x="195" y="113" text-anchor="middle" font-size="9" fill="#444">counted</text><text x="265" y="113" text-anchor="middle" font-size="9" fill="#444">measured</text></svg>'''
A1 = card('1A', 'Types of data', TREE + '''
<div class="cols"><div>
<h3>Categorical: sorts into groups</h3>
<ul><li><b>Nominal</b>: groups with no order: eye colour, postcode, sport played</li>
<li><b>Ordinal</b>: groups with a natural order: shirt size (S, M, L), rating (poor, ok, good)</li></ul>
</div><div>
<h3>Numerical: a quantity</h3>
<ul><li><b>Discrete</b>: counted, whole values: number of siblings, goals scored</li>
<li><b>Continuous</b>: measured, any value in a range: height, time, mass</li></ul>
</div></div>
<div class="key"><b>Watch out</b>Numbers used as labels are categorical: postcodes, jersey numbers, codes like 1 = yes, 2 = no.<br>
Ask: “Does it make sense to find the average?” No → categorical.</div>''', 'Chapter 1 · Data analysis')

# ---------------------------------------------------------------- 1B
def segbar():
    return '''<svg width="150" height="118" viewBox="0 0 150 118" font-size="9" font-family="Arial">
<line x1="30" y1="6" x2="30" y2="96" stroke="#000"/><line x1="30" y1="96" x2="100" y2="96" stroke="#000"/>
<text x="26" y="99" text-anchor="end">0</text><text x="26" y="54" text-anchor="end">50</text><text x="26" y="9" text-anchor="end">100</text>
<rect x="45" y="60" width="40" height="36" fill="#fff" stroke="#000"/><rect x="45" y="24" width="40" height="36" fill="#bbb" stroke="#000"/><rect x="45" y="6" width="40" height="18" fill="#555" stroke="#000"/>
<text x="65" y="81" text-anchor="middle">40%</text><text x="65" y="45" text-anchor="middle">40%</text><text x="65" y="18" text-anchor="middle" fill="#fff">20%</text>
<rect x="106" y="10" width="8" height="8" fill="#555" stroke="#000"/><text x="117" y="17">good</text>
<rect x="106" y="24" width="8" height="8" fill="#bbb" stroke="#000"/><text x="117" y="31">ok</text>
<rect x="106" y="38" width="8" height="8" fill="#fff" stroke="#000"/><text x="117" y="45">bad</text>
<text x="10" y="56" transform="rotate(-90 10 56)" text-anchor="middle">%</text><text x="65" y="110" text-anchor="middle">one 100% bar</text></svg>'''
def barch():
    return '''<svg width="150" height="118" viewBox="0 0 150 118" font-size="9" font-family="Arial">
<line x1="30" y1="6" x2="30" y2="96" stroke="#000"/><line x1="30" y1="96" x2="145" y2="96" stroke="#000"/>
<text x="26" y="99" text-anchor="end">0</text><text x="26" y="54" text-anchor="end">20</text><text x="26" y="9" text-anchor="end">40</text>
<rect x="40" y="24" width="24" height="72" fill="#bbb" stroke="#000"/><rect x="75" y="24" width="24" height="72" fill="#bbb" stroke="#000"/><rect x="110" y="60" width="24" height="36" fill="#bbb" stroke="#000"/>
<text x="52" y="107" text-anchor="middle">bad</text><text x="87" y="107" text-anchor="middle">ok</text><text x="122" y="107" text-anchor="middle">good</text>
<text x="10" y="56" transform="rotate(-90 10 56)" text-anchor="middle">%</text><text x="88" y="117" text-anchor="middle">gaps between bars</text></svg>'''
B1 = card('1B', 'Displaying and describing categorical data', '''
<div class="cols"><div>
<h3>Frequency table</h3>
<table class="t"><tr><th>Rating</th><th>Frequency</th><th>%</th></tr><tr><td>bad</td><td>8</td><td>40</td></tr><tr><td>ok</td><td>8</td><td>40</td></tr><tr><td>good</td><td>4</td><td>20</td></tr><tr><th>Total</th><th>20</th><th>100</th></tr></table>
<div class="f">percentage frequency = <span style="display:inline-block;vertical-align:middle;text-align:center"><span style="display:block;border-bottom:1px solid #000;padding:0 2px">count</span><span style="display:block">total</span></span> × 100%</div>
<div class="sm" style="text-align:center">Check: the % column adds to 100.</div>
</div><div>
<h3>Displays</h3>
<div style="display:flex;gap:2mm">''' + barch() + segbar() + '''</div>
</div></div>
<h3>Describe it: the mode, with its %</h3>
<div class="tpl"><div class="l">Template</div>The majority / most of the <span class="bl">&nbsp;group&nbsp;</span> were <span class="bl">&nbsp;mode&nbsp;</span> (<span class="bl">&nbsp;&nbsp;%&nbsp;&nbsp;</span>).
<span class="sm"> Use “majority” only if the % is over 50.</span></div>
<div class="key"><b>Key point</b>Modal category = the category with the highest frequency. Always quote the percentage.</div>''', 'Chapter 1 · Data analysis')

# ---------------------------------------------------------------- 1C
def shape(kind):
    pts = {'sym': [8, 18, 34, 46, 34, 18, 8], 'pos': [30, 46, 34, 22, 13, 7, 3], 'neg': [3, 7, 13, 22, 34, 46, 30]}[kind]
    bars = ''.join(f'<rect x="{6+i*14}" y="{56-v}" width="14" height="{v}" fill="#bbb" stroke="#000"/>' for i, v in enumerate(pts))
    lab = {'sym': 'symmetric', 'pos': 'positively skewed', 'neg': 'negatively skewed'}[kind]
    sub = {'sym': 'mirror image', 'pos': 'tail to the right →', 'neg': '← tail to the left'}[kind]
    return (f'<svg width="112" height="84" viewBox="0 0 112 84" font-size="9" font-family="Arial">{bars}<line x1="4" y1="56" x2="108" y2="56" stroke="#000"/>'
            f'<text x="56" y="68" text-anchor="middle" font-weight="bold">{lab}</text><text x="56" y="80" text-anchor="middle" fill="#444">{sub}</text></svg>')
C1 = card('1C', 'Displaying and describing numerical data', '''
<div class="cols" style="grid-template-columns:1.05fr 1fr"><div>
<h3>Histogram</h3>
<ul><li>Bars <b>touch</b> (no gaps); each bar is one interval, e.g. 10–&lt;20</li>
<li>Height = frequency (or %)</li><li>A value on a boundary goes in the <b>higher</b> interval</li></ul>
<h3>Shape</h3>
<div style="display:flex;justify-content:space-between">''' + shape('sym') + shape('pos') + shape('neg') + '''</div>
<div class="sm">Outlier: a value well away from the rest (a gap in the histogram).</div>
</div><div>
<h3>Describe it with SOCS (like a sock)</h3>
<div class="tpl"><div class="l">Template</div>
<b>S</b> The distribution is symmetric / positively skewed / negatively skewed.<br>
<b>O</b> There are no outliers / is an outlier at <span class="bl"></span>.<br>
<b>C</b> The distribution is centred at <span class="bl"></span>, the median.<br>
<b>S</b> The range / IQR is <span class="bl"></span>.<br>
<span class="sm">Optional: Most values lie between <span class="bl"></span> and <span class="bl"></span>.</span></div>
<div class="key"><b>Key point</b>Read the median from the middle value: for <i>n</i> values it is the <span style="font-family:Times New Roman">(<i>n</i> + 1) ÷ 2</span> th value.<br>Range = maximum − minimum.</div>
</div></div>''', 'Chapter 1 · Data analysis')


# ---------------------------------------------------------------- full-page version (Rocco, 25 Nov: the whole cycle, worked example, CAS)
CSS += r"""
.full{height:297mm;padding:9mm 11mm 8mm;font-size:9.4pt;line-height:1.3;overflow:hidden}
.cyc{display:flex;gap:1.2mm;margin:0 0 3mm}
.cyc div{flex:1;border:1.3px solid #000;padding:1.2mm 1.5mm;font-size:8pt;text-align:center;position:relative;background:#fff}
.cyc div b{display:block;font-size:9pt}
.cyc div.on{background:#000;color:#fff}
.cyc div:not(:last-child)::after{content:"▶";position:absolute;right:-3.4mm;top:50%;transform:translateY(-50%);font-size:8pt;color:#000;z-index:2}
.step{display:grid;grid-template-columns:24mm 1fr;gap:4mm;border-top:1.2px solid #000;padding:2.2mm 0}
.step .n{font-weight:bold;font-size:10.5pt}.step .n span{display:block;font-size:8pt;font-weight:normal;color:#444}
.ex{font-size:8.4pt;font-weight:bold;text-transform:uppercase;letter-spacing:.4px;color:#444;margin:.6mm 0}
.chips{display:flex;flex-wrap:wrap;gap:1mm}.chips span{border:1px solid #000;padding:0 1.6mm;font-size:8.5pt}
.cas{border:1.6px solid #000;padding:2mm 3mm;margin-top:2mm}
.cas h3{margin:0 0 1.5mm}
.scr{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm}
.scr .s{font-size:8.4pt}.scr .s b{display:block}
.mock{font-size:7pt;color:#666;text-align:right;margin-top:1mm}
"""
def calc(title, inner):
    return (f'<svg width="150" height="112" viewBox="0 0 150 112" font-family="Arial" font-size="8"><rect x="1" y="1" width="148" height="110" rx="4" fill="#f4f4f4" stroke="#000"/>'
            f'<rect x="1" y="1" width="148" height="13" rx="4" fill="#d0d0d0" stroke="#000"/><text x="6" y="10.5" font-weight="bold">{title}</text>{inner}</svg>')
def ti_list():
    rows = ['bad', 'bad', 'ok', 'ok', 'good', '⋮']
    g = '<rect x="6" y="18" width="138" height="12" fill="#fff" stroke="#999"/><text x="10" y="27" font-weight="bold">A rating</text>'
    g += ''.join(f'<rect x="6" y="{30+i*12}" width="138" height="12" fill="#fff" stroke="#ccc"/><text x="10" y="{39+i*12}">{i+1}</text><text x="30" y="{39+i*12}">“{r}”</text>' for i, r in enumerate(rows[:-1]))
    return calc('Lists &amp; Spreadsheet', g + '<text x="30" y="104">⋮ 20 values</text>')
def ti_freq():
    g = '<rect x="6" y="18" width="138" height="12" fill="#fff" stroke="#999"/><text x="10" y="27" font-weight="bold">C value</text><text x="80" y="27" font-weight="bold">D frequency</text>'
    g += ''.join(f'<rect x="6" y="{30+i*12}" width="138" height="12" fill="#fff" stroke="#ccc"/><text x="10" y="{39+i*12}">{a}</text><text x="80" y="{39+i*12}">{b}</text>' for i, (a, b) in enumerate([('bad', 8), ('good', 4), ('ok', 8)]))
    return calc('Frequency table', g + '<text x="10" y="80" fill="#444">Menu › Data › Frequency Table</text><text x="10" y="92" fill="#444">Data list: rating</text>')
def ti_bar():
    g = '<line x1="24" y1="20" x2="24" y2="92" stroke="#000"/><line x1="24" y1="92" x2="144" y2="92" stroke="#000"/>'
    g += ''.join(f'<rect x="{32+i*38}" y="{92-h}" width="26" height="{h}" fill="#bbb" stroke="#000"/><text x="{45+i*38}" y="102" text-anchor="middle">{c}</text>' for i, (c, h) in enumerate([('bad', 64), ('good', 32), ('ok', 64)]))
    return calc('Data &amp; Statistics', g + '<text x="84" y="110" text-anchor="middle" font-weight="bold">rating</text>')

def full_1B(cas='TI-Nspire'):
    data = 'bad bad ok ok good bad good ok ok ok bad ok bad bad good ok bad ok good bad'.split()
    chips = ''.join(f'<span>{d}</span>' for d in data)
    return f"""<div class="pg"><div class="full">
<div class="hd"><span class="c">1B</span><span class="t">Displaying and describing categorical data</span><span class="s">Chapter 1 · Data analysis · {cas}</span></div>
<div class="cyc"><div class="on"><b>1 Question</b>the variable</div><div class="on"><b>2 Collect</b>the values</div><div class="on"><b>3 Tabulate</b>frequency table</div><div class="on"><b>4 Display</b>the graph</div><div class="on"><b>5 Report</b>describe it</div></div>

<div class="step"><div class="n">1 Question<span>name the variable</span></div><div>
Ask a question about ONE variable. Say what type it is (1A).
<div class="ex">Worked example</div><i>“How do students rate the school canteen?”</i> &nbsp;Variable: <i>rating</i> (bad, ok, good) · <b>categorical, ordinal</b></div></div>

<div class="step"><div class="n">2 Collect<span>the raw values</span></div><div>
Record one value for each person. Raw data is hard to read: we need to organise it.
<div class="ex">Worked example · 20 students</div><div class="chips">{chips}</div></div></div>

<div class="step"><div class="n">3 Tabulate<span>frequency table</span></div><div style="display:grid;grid-template-columns:1fr 1.1fr;gap:4mm"><div>
<ol><li>List every category.</li><li>Count (tally) each one: the <b>frequency</b>.</li><li>Add the total.</li><li>Turn each count into a %.</li></ol>
<div class="f">percentage = <span style="display:inline-block;vertical-align:middle;text-align:center"><span style="display:block;border-bottom:1px solid #000;padding:0 2px">count</span><span style="display:block">total</span></span> × 100%</div>
<div class="sm">Check: the counts add to the total; the % add to 100.</div></div><div>
<div class="ex">Worked example</div>
<table class="t"><tr><th>Rating</th><th>Frequency</th><th>%</th></tr><tr><td>bad</td><td>8</td><td>8/20 × 100 = 40</td></tr><tr><td>ok</td><td>8</td><td>8/20 × 100 = 40</td></tr><tr><td>good</td><td>4</td><td>4/20 × 100 = 20</td></tr><tr><th>Total</th><th>20</th><th>100</th></tr></table></div></div></div>

<div class="step"><div class="n">4 Display<span>the graph</span></div><div style="display:grid;grid-template-columns:1fr auto auto;gap:3mm;align-items:center"><div>
<b>Bar chart</b>: one bar per category, <b>gaps</b> between bars, height = frequency or %.<br>
<b>Segmented bar chart</b>: ONE bar to 100%, cut into the % of each category, with a key.<br>
<span class="sm">Ordinal data: keep the categories in order (bad, ok, good).</span></div>{barch()}{segbar()}</div></div>

<div class="step"><div class="n">5 Report<span>describe it</span></div><div>
Name the <b>mode</b> (the category with the highest frequency) and quote its %. If two categories tie, name both.
<div class="tpl"><div class="l">Template</div>The majority / most of the <span class="bl">&nbsp;group&nbsp;</span> were <span class="bl">&nbsp;mode&nbsp;</span> (<span class="bl">&nbsp;&nbsp;%&nbsp;&nbsp;</span>).
<span class="sm">“Majority” only if the % is over 50.</span></div>
<div class="ex">Worked example</div>The canteen ratings were split: the most common ratings were bad and ok (40% each); only 20% rated it good.</div></div>

<div class="cas"><h3>Do it on CAS · {cas}</h3><div class="scr">
<div class="s">{ti_list()}<b>1 Enter the data</b>Add Lists &amp; Spreadsheet. Name column A <i>rating</i>. Type each value in quotes: “bad”.</div>
<div class="s">{ti_freq()}<b>2 Frequency table</b>Click in column C. Menu › Data › Frequency Table. Data list: <i>rating</i> → OK.</div>
<div class="s">{ti_bar()}<b>3 Bar chart</b>Add Data &amp; Statistics. Click the horizontal axis and choose <i>rating</i>: a bar chart appears.</div>
</div><div class="mock">Screens drawn as a mock-up: real screenshots to be added.</div></div>
</div></div>"""

# ---------------------------------------------------------------- v3 (Rocco, 25 Nov): start from a complete exam question, follow the logic part by part
CSS += r"""
.qbox{border:1.6px solid #000;padding:2.2mm 3mm;margin-bottom:2.4mm;font-size:9pt}
.qbox .qh{display:flex;justify-content:space-between;font-weight:bold;font-size:9.4pt;margin-bottom:1mm}
.oy{display:grid;grid-template-columns:repeat(5,auto);justify-content:start;gap:.2mm 5mm;margin:1mm 0 1mm 4mm;font-size:8.8pt}
.side{border-left:1.2px solid #000;padding-left:3mm}
.tip{border:1.2px dashed #000;padding:1.4mm 2.4mm;margin:1.6mm 0;font-size:8.6pt}
.tip b:first-child{display:block;font-size:7.8pt;text-transform:uppercase;letter-spacing:.4px}
.sd{font-size:8.4pt;background:#e8e8e8;padding:1.4mm 2.4mm;margin-bottom:2mm}
.sd b{display:block;font-size:7.8pt;text-transform:uppercase;letter-spacing:.4px}
.pt{display:grid;grid-template-columns:1fr 52mm;gap:4mm;border-top:1.2px solid #000;padding:1.4mm 0}
.full.v3{font-size:9pt;padding-top:7mm;padding-bottom:4mm}.v3 .pt{padding:1mm 0}.v3 .sd{margin-bottom:1.4mm}.v3 .oy{grid-template-columns:repeat(10,auto);gap:.2mm 3.4mm}.v3 .qbox table.t{display:inline-table;vertical-align:top}.v3 .cas svg{width:128px;height:auto}
.pt .h{font-weight:bold;font-size:10pt;margin-bottom:.8mm}
.ans{font-weight:bold}
"""
def segq(fill=True):
    # VCAA 2023 E2 Q2aii chart; filled = solution
    g = '<line x1="34" y1="6" x2="34" y2="106" stroke="#000"/><line x1="34" y1="106" x2="110" y2="106" stroke="#000"/>'
    g += ''.join(f'<text x="30" y="{109-v}" text-anchor="end">{v}</text><line x1="31" y1="{106-v}" x2="34" y2="{106-v}" stroke="#000"/>' for v in range(0, 101, 20))
    if fill:
        for lo, hi, c, l in ((0, 35, '#fff', 'small 35%'), (35, 85, '#bbb', 'medium 50%'), (85, 100, '#555', 'large 15%')):
            g += f'<rect x="52" y="{106-hi}" width="40" height="{hi-lo}" fill="{c}" stroke="#000"/>'
        g += '<text x="72" y="91" text-anchor="middle">35</text><text x="72" y="64" text-anchor="middle">50</text><text x="72" y="17" text-anchor="middle" fill="#fff">15</text>'
    g += '<rect x="116" y="14" width="8" height="8" fill="#555" stroke="#000"/><text x="127" y="21">large</text><rect x="116" y="28" width="8" height="8" fill="#bbb" stroke="#000"/><text x="127" y="35">medium</text><rect x="116" y="42" width="8" height="8" fill="#fff" stroke="#000"/><text x="127" y="49">small</text>'
    return f'<svg width="165" height="122" viewBox="0 0 165 122" font-size="8.5" font-family="Arial">{g}<text x="72" y="118" text-anchor="middle">size</text><text x="10" y="56" transform="rotate(-90 10 56)" text-anchor="middle">percentage (%)</text></svg>'

def OYL():
    rows = ['small', 'small', 'large', 'medium', 'medium']
    g = '<rect x="6" y="18" width="138" height="12" fill="#fff" stroke="#999"/><text x="10" y="27" font-weight="bold">A size</text>'
    g += ''.join(f'<rect x="6" y="{30+i*12}" width="138" height="12" fill="#fff" stroke="#ccc"/><text x="10" y="{39+i*12}">{i+1}</text><text x="30" y="{39+i*12}">“{r}”</text>' for i, r in enumerate(rows))
    return calc('Lists &amp; Spreadsheet', g + '<text x="30" y="104">⋮ 20 values</text>')
def OYF():
    g = '<rect x="6" y="18" width="138" height="12" fill="#fff" stroke="#999"/><text x="10" y="27" font-weight="bold">C value</text><text x="80" y="27" font-weight="bold">D frequency</text>'
    g += ''.join(f'<rect x="6" y="{30+i*12}" width="138" height="12" fill="#fff" stroke="#ccc"/><text x="10" y="{39+i*12}">{a}</text><text x="80" y="{39+i*12}">{b}</text>' for i, (a, b) in enumerate([('large', 3), ('medium', 10), ('small', 7)]))
    return calc('Frequency table', g + '<text x="10" y="80" fill="#444">Menu › Data › Frequency Table</text><text x="10" y="92" fill="#444">Data list: size</text>')
def OYB():
    g = '<line x1="24" y1="20" x2="24" y2="92" stroke="#000"/><line x1="24" y1="92" x2="144" y2="92" stroke="#000"/>'
    g += ''.join(f'<rect x="{32+i*38}" y="{92-h}" width="26" height="{h}" fill="#bbb" stroke="#000"/><text x="{45+i*38}" y="101" text-anchor="middle">{c}</text>' for i, (c, h) in enumerate([('large', 21), ('medium', 70), ('small', 49)]))
    return calc('Data &amp; Statistics', g + '<text x="84" y="109" text-anchor="middle" font-weight="bold">size</text>')
def full_1B_v3(cas='TI-Nspire'):
    oy = 'small small large medium medium medium large small medium medium small medium small small medium medium medium medium small large'.split()
    grid = ''.join(f'<span>{o}</span>' for o in oy)
    return f"""<div class="pg"><div class="full v3">
<div class="hd"><span class="c">1B</span><span class="t">Displaying and describing categorical data</span><span class="s">Chapter 1 · Data analysis · {cas}</span></div>
<div class="sd"><b>Study Design</b>Representation, display and description of the distributions of categorical variables: frequency tables, percentages, bar charts and segmented bar charts; the mode.</div>

<div class="qbox"><div class="qh"><span>The question</span><span>VCAA 2023 Exam 2 Q2a</span></div>
The following data shows the sizes of a sample of 20 oysters rated as small, medium or large.
<div class="oy">{grid}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:4mm;align-items:start"><div><b>i.</b> Use the data above to complete the following frequency table. <span class="sm">(1 mark)</span><div class="sm"><b>Table 2</b></div>
<table class="t" style="margin:1mm 0"><tr><th rowspan="2">Size</th><th colspan="2">Frequency</th></tr><tr><th>Number</th><th>Percentage (%)</th></tr>
<tr><td>small</td><td></td><td>35</td></tr><tr><td>medium</td><td></td><td>50</td></tr><tr><td>large</td><td></td><td>15</td></tr><tr><td>Total</td><td></td><td>100</td></tr></table></div>
<div><b>ii.</b> Use the percentages in Table 2 to construct a percentage segmented bar chart below. A key has been provided. <span class="sm">(1 mark)</span>{segq(False)}</div></div></div>

<div class="pt"><div><div class="h">Step 1 · Read the variable</div>
One variable, <i>size</i>, sorted into groups: <b>categorical</b>. The groups have an order (small &lt; medium &lt; large): <b>ordinal</b>.
<div class="sm">Could be asked: “What type of variable is size?” → categorical (ordinal). Numbers used as labels are still categorical.</div></div>
<div class="side"><div class="tip"><b>Exam tip</b>“Type of variable”: name BOTH levels, e.g. categorical, ordinal.</div></div></div>

<div class="pt"><div><div class="h">Step 2 · Tabulate (part i)</div>
Count each category; check the counts add to the total.
<div class="f">percentage = <span style="display:inline-block;vertical-align:middle;text-align:center"><span style="display:block;border-bottom:1px solid #000;padding:0 2px">count</span><span style="display:block">total</span></span> × 100% &nbsp;&nbsp; count = <span style="display:inline-block;vertical-align:middle;text-align:center"><span style="display:block;border-bottom:1px solid #000;padding:0 2px">%</span><span style="display:block">100</span></span> × total</div>
<span class="ans">small 7 · medium 10 · large 3 · total 20</span> &nbsp;<span class="sm">(check: 7 ÷ 20 × 100 = 35 ✓)</span>
<div class="sm">Could be asked: the % from counts, a count from a % (here 35% of 20 = 7), or the missing total.</div></div>
<div class="side"><div class="tip"><b>Exam tip</b>Tick each value as you count it. Counts add to the total; % add to 100.</div><div class="sm">VCAA report: 95% correct.</div></div></div>

<div class="pt"><div style="display:grid;grid-template-columns:1fr auto;gap:3mm"><div><div class="h">Step 3 · Display (part ii)</div>
A <b>percentage segmented bar chart</b> is ONE bar from 0 to 100%, cut into segments. Stack them: each segment ends at the running total.
<div class="f" style="font-size:10pt">small 0 → 35 · medium 35 → 85 · large 85 → 100</div>
Follow the key's order and shading. A <b>bar chart</b> instead: one bar per category, gaps between bars.
<div class="sm">Could be asked: read a % from a segmented bar (top − bottom of the segment), or draw a bar chart.</div></div>{segq()}</div>
<div class="side"><div class="tip"><b>Exam tip</b>Segments are read as a <b>difference</b>: medium = 85 − 35 = 50%.</div><div class="sm">VCAA report: 84% correct.</div></div></div>

<div class="pt"><div><div class="h">Step 4 · Report (often the next part)</div>
Describe a categorical distribution with the <b>mode</b> (the most frequent category) and its %.
<div class="tpl"><div class="l">Template</div>The majority / most of the <span class="bl">&nbsp;group&nbsp;</span> were <span class="bl">&nbsp;mode&nbsp;</span> (<span class="bl">&nbsp;&nbsp;%&nbsp;&nbsp;</span>).</div>
<span class="ans">Most of the oysters in the sample were medium (50%).</span></div>
<div class="side"><div class="tip"><b>Exam tip</b>“Majority” means more than 50%. At exactly 50%, say “most” or “half”.</div></div></div>

<div class="cas"><h3>Do it on CAS · {cas}</h3><div class="scr">
<div class="s">{OYL()}<b>1 Enter the data</b>Lists &amp; Spreadsheet. Name column A <i>size</i>. Type each value in quotes: “small”.</div>
<div class="s">{OYF()}<b>2 Frequency table</b>Click in column C. Menu › Data › Frequency Table. Data list: <i>size</i> → OK.</div>
<div class="s">{OYB()}<b>3 Bar chart</b>Data &amp; Statistics. Click the horizontal axis and choose <i>size</i>.</div>
</div><div class="mock">Screens drawn as a mock-up: real screenshots to be added.</div></div>
</div></div>"""

# ---------------------------------------------------------------- v4 (Rocco, 25 Nov): a summary of key ideas only. Less is more. No CAS.
# Content: Study Design 2023-27 AoS 1 key knowledge; Cambridge U3&4 1A-1C; Edrolo U3&4 1A-1C; ATAR Notes 1.1.1-1.1.4 (all paraphrased).
def frac(a, b): return f'<span style="display:inline-block;vertical-align:middle;text-align:center"><span style="display:block;border-bottom:1px solid #000;padding:0 2px">{a}</span><span style="display:block">{b}</span></span>'
A4 = card('1A', 'Types of data', TREE + """
<div class="cols"><div>
<b>Categorical</b>: sorts into groups.<br>
<b>Nominal</b>: no order (eye colour, postcode).<br><b>Ordinal</b>: natural order (shirt size S/M/L, rating).
</div><div>
<b>Numerical</b>: a quantity.<br>
<b>Discrete</b>: counted (number of pets).<br><b>Continuous</b>: measured (height, time, age).
</div></div>
<div class="key"><b>Not sure?</b>Can you average it? No → categorical. Numbers that are only labels (postcodes, codes 1 = yes) are categorical.<br>
Recorded in groups (‘under 60 kg’, ‘60–80 kg’) → ordinal.</div>""", 'Chapter 1 · Data analysis')
B4 = card('1B', 'Displaying and describing categorical data', f"""
<div class="cols"><div>
<h3>Frequency table</h3>
<b>Frequency</b> = the count: how many in each category. The frequencies add to the total.<br>
<b>% frequency</b> = that count as a share of the total:
<div class="f">% frequency = {frac('frequency', 'total')} × 100%</div>
<table class="t"><tr><th>Rating</th><th>Frequency</th><th>% frequency</th></tr><tr><td>bad</td><td>8</td><td>40</td></tr><tr><td>ok</td><td>8</td><td>40</td></tr><tr><td>good</td><td>4</td><td>20</td></tr><tr><th>Total</th><th>20</th><th>100</th></tr></table>
<div class="sm">% column adds to 100 (99.9 or 100.1 is rounding).</div>
</div><div>
<h3>Mode</h3>The <b>modal category</b> is the most common one: tallest bar, longest segment.
<div style="display:flex;gap:1mm">{barch()}{segbar()}</div>
<div class="sm"><b>Bar chart</b>: gaps between bars; ordinal → keep the order.<br><b>Segmented bar chart</b>: one 100% bar; read a segment as top − bottom.</div>
</div></div>
<div class="tpl"><div class="l">Report template</div>The <span class="bl">&nbsp;variable&nbsp;</span> of <span class="bl">&nbsp;number&nbsp;</span> <span class="bl">&nbsp;individuals&nbsp;</span> were classified as <span class="bl">&nbsp;categories&nbsp;</span>.
The majority / most, <span class="bl">&nbsp;%&nbsp;</span>, were <span class="bl">&nbsp;modal category&nbsp;</span>. Of the rest, <span class="bl">&nbsp;%&nbsp;</span> were … and <span class="bl">&nbsp;%&nbsp;</span> were ….</div>
<div class="sm">“Majority” only if over 50%; otherwise “most”.</div>""", 'Chapter 1 · Data analysis')
def hist4():
    v = [1, 6, 8, 5, 3]; N = 23; X0, Y0, W, K = 38, 104, 26, 11.5   # K px per unit of frequency
    g = ''.join(f'<rect x="{X0+i*W}" y="{Y0-h*K}" width="{W}" height="{h*K}" fill="#bbb" stroke="#000"/>' for i, h in enumerate(v))
    g += f'<line x1="{X0}" y1="{Y0}" x2="{X0+5*W}" y2="{Y0}" stroke="#000"/><line x1="{X0}" y1="{Y0-8.6*K}" x2="{X0}" y2="{Y0}" stroke="#000"/><line x1="{X0+5*W}" y1="{Y0-8.6*K}" x2="{X0+5*W}" y2="{Y0}" stroke="#000"/>'
    g += ''.join(f'<line x1="{X0-3}" y1="{Y0-f*K}" x2="{X0}" y2="{Y0-f*K}" stroke="#000"/><text x="{X0-5}" y="{Y0-f*K+3}" text-anchor="end">{f}</text>' for f in range(0, 9, 2))
    g += ''.join(f'<line x1="{X0+5*W}" y1="{Y0-pc*N/100*K:.1f}" x2="{X0+5*W+3}" y2="{Y0-pc*N/100*K:.1f}" stroke="#000"/><text x="{X0+5*W+5}" y="{Y0-pc*N/100*K+3:.1f}">{pc}</text>' for pc in range(0, 36, 5))
    g += ''.join(f'<text x="{X0+i*W}" y="{Y0+11}" text-anchor="middle">{30+5*i}</text>' for i in range(6))
    return (f'<svg width="215" height="132" viewBox="0 0 215 132" font-size="8" font-family="Arial">{g}<text x="{X0+2.5*W}" y="{Y0+22}" text-anchor="middle">hours worked</text>'
            f'<text x="10" y="{Y0-45}" transform="rotate(-90 10 {Y0-45})" text-anchor="middle">frequency</text><text x="208" y="{Y0-45}" transform="rotate(90 208 {Y0-45})" text-anchor="middle">% frequency</text></svg>')
def seg4():
    pc = [4.3, 26.1, 34.8, 21.7, 13.0]; lab = ['30.0–34.9', '35.0–39.9', '40.0–44.9', '45.0–49.9', '50.0–54.9']; fill = ['#fff', '#ddd', '#bbb', '#888', '#555']
    X, Y0, H = 30, 104, 0.92; g = ''; y = Y0; cum = 0
    for p_, l, f in zip(pc, lab, fill):
        h = p_ * H; y -= h; cum += p_
        g += f'<rect x="{X}" y="{y:.1f}" width="34" height="{h:.1f}" fill="{f}" stroke="#000"/>'
    g += f'<line x1="{X}" y1="{Y0}" x2="{X}" y2="{Y0-100*H}" stroke="#000"/>' + ''.join(f'<text x="{X-4}" y="{Y0-v*H+3:.1f}" text-anchor="end">{v}</text>' for v in range(0, 101, 20))
    g += ''.join(f'<rect x="72" y="{14+i*12}" width="8" height="8" fill="{f}" stroke="#000"/><text x="83" y="{21+i*12}">{l}</text>' for i, (l, f) in enumerate(reversed(list(zip(lab, fill)))))
    return f'<svg width="130" height="132" viewBox="0 0 130 132" font-size="8" font-family="Arial">{g}<text x="47" y="{Y0+11}" text-anchor="middle">one 100% bar</text><text x="8" y="56" transform="rotate(-90 8 56)" text-anchor="middle">%</text></svg>'
C4 = card('1C', 'Displaying and describing numerical data', f"""
<div class="cols" style="grid-template-columns:1fr 1fr"><div>
<h3>Grouped frequency table</h3>
Many different values (or continuous data)? Group them into <b>intervals</b>:
<ul><li>every value fits in exactly one interval: no gaps, no overlaps</li><li>about 5–15 intervals of equal, easy width (5, 10, 100…)</li>
<li>start each interval on an exact value: 30.0–34.9, 35.0–39.9 (30–&lt;35 = at least 30 but less than 35)</li></ul>
<h3>Histogram</h3>
The graph of a grouped frequency table: one bar per interval, bars <b>touch</b>, frequency (or %) up, the variable across.
</div><div>
<table class="t"><tr><th>Hours worked</th><th>Frequency</th><th>% frequency</th></tr><tr><td>30.0–34.9</td><td>1</td><td>4.3</td></tr><tr><td>35.0–39.9</td><td>6</td><td>26.1</td></tr>
<tr><td>40.0–44.9</td><td>8</td><td>34.8</td></tr><tr><td>45.0–49.9</td><td>5</td><td>21.7</td></tr><tr><td>50.0–54.9</td><td>3</td><td>13.0</td></tr><tr><th>Total</th><th>23</th><th>99.9</th></tr></table>
<div style="display:flex;justify-content:center;gap:2mm">{hist4()}{seg4()}</div>
<div class="sm" style="text-align:center">Same table: a histogram (frequency left, % right) and a percentage segmented bar chart.</div></div></div>
<h3>Shape</h3>
<div style="display:flex;justify-content:space-between">{shape('sym')}{shape('pos')}{shape('neg')}</div>
<div class="tpl"><div class="l">Describe: SOCS (like a sock)</div>
<b>S</b>hape: symmetric / positively / negatively skewed · <b>O</b>utliers: none / at … · <b>C</b>entre: about … · <b>S</b>pread: from … to …</div>""", 'Chapter 1 · Data analysis')

CARDS = {'1A': A4, '1B': B4, '1C': C4}

# ---------------------------------------------------------------- v5 (Rocco, 25 Nov): key ideas + Cambridge worked examples and CAS steps as screenshots (verbatim), whole page used
import base64
IMG = Path(__file__).resolve().parent / 'img'
def img(name, w='100%'):
    b = base64.b64encode((IMG / f'{name}.png').read_bytes()).decode()
    return f'<img src="data:image/png;base64,{b}" style="width:{w};display:block;margin:0 0 2.5mm">'
CSS += r"""
.v5{break-before:page;width:210mm;padding:8mm 9mm 6mm;font-size:9.4pt;line-height:1.3}
.v5 .sum{border:1.4px solid #000;padding:2.4mm 3mm;margin-bottom:3mm}
.v5 .sum .card{height:auto;padding:0;border:none;overflow:visible}
.v5 .sum .card .hd{display:none}
.v5 .exs{column-count:2;column-gap:5mm}
.v5 .exs img{break-inside:avoid}
.v5 .src{font-size:7.5pt;color:#555;margin-top:1mm}
.v5 .cas2 img{max-height:258mm;width:auto!important;max-width:100%}
.v5 .cas2{display:grid;grid-template-columns:1fr 1fr;gap:4mm;break-before:page}
.v5 h2{font-size:11pt;margin:2mm 0 2mm;break-after:avoid}
"""
KEYS = {'1A': ['key-14-0', 'key-15-0', 'key-15-1', 'key-15-2', 'key-15-3', 'key-15-4'], '1B': ['key-19-0', 'key-21-0', 'key-22-0'], '1C': []}
EXS = {'1A': ['cam-1A-ex1'], '1B': ['cam-1B-ex2', 'cam-1B-ex3', 'cam-1B-ex4', 'cam-1B-ex5'], '1C': ['cam-1C-ex6', 'cam-1C-ex7', 'cam-1C-ex8']}
CAS5 = {'1C': [('cam-1C-cas', 'Constructing a histogram', 3)]}
CASK = {'TI-Nspire': 'ti', 'ClassPad': 'cp'}
TITLES = {'1A': 'Types of data', '1B': 'Displaying and describing categorical data', '1C': 'Displaying and describing numerical data'}
PAGES = {'1A': 'pp. 2–5', '1B': 'pp. 5–11', '1C': 'pp. 13–20'}
CUT_CSS = r"""
@page{size:A4;margin:16mm 12.5mm 16mm 12.5mm}
.cutline{position:fixed;top:0;left:0;width:185mm;height:265mm;border:1.2px dashed #666;box-sizing:border-box;z-index:-1}
.cutline::before{content:"✂";position:absolute;top:-4.2mm;left:4mm;font-size:11pt;color:#666}
.v5{width:auto!important;padding:4mm 5mm 3mm!important;font-size:8.6pt!important}
.v5 .cas2 img{max-height:235mm!important}
"""
def v5(sub, cas='TI-Nspire'):
    body = CARDS[sub]
    h = (f'<div class="v5"><div class="hd"><span class="c">{sub}</span><span class="t">{TITLES[sub]}</span><span class="s">Chapter 1 · Data analysis' + (f' · {cas}' if sub in CAS5 else '') + '</span></div>'
         f'<div class="sum">{body}</div>' + (f'<h2>Key ideas (Cambridge)</h2><div class="exs">' + ''.join(img(k) for k in KEYS[sub]) + '</div>' if KEYS[sub] else '') + f'<h2>Worked examples (Cambridge)</h2><div class="exs">' + ''.join(img(e) for e in EXS[sub]) + '</div>')
    for base, t, n in CAS5.get(sub, []):
        h += f'<h2>CAS · {cas} · {t}</h2><div class="exs">' + ''.join(img(f'{base}-{CASK[cas]}-{i}') for i in range(n)) + '</div>'
    return h + f'<div class="src">Worked examples and CAS steps: Cambridge General Mathematics Units 3&amp;4 (2023), {sub} {PAGES[sub]}.</div></div>'

def page(cards):
    return f'<div class="pg">{"".join(cards)}</div>'

def write(name, pages):
    OUT.mkdir(parents=True, exist_ok=True)
    html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
    h = OUT / f'{name}.html'; h.write_text(html)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto(h.as_uri()); pg.pdf(path=str(OUT / f'{name}.pdf'), format='A4', print_background=True, prefer_css_page_size=True); b.close()

if __name__ == '__main__' and sys.argv[1:2] == ['v5']:
    for sub in ('1A', '1B', '1C'): write(f'{sub} bound reference', [v5(sub)])
    write('sample v5 1A-1C', [v5(x) for x in ('1A', '1B', '1C')])
    for c in ('TI-Nspire', 'ClassPad'):
        for x in ('1A', '1B', '1C'): write(f'{x} bound reference ({c})', ['<style>' + CUT_CSS + '</style><div class="cutline"></div>', v5(x, c)])
        write(f'sample cut 1A-1C ({c})', ['<style>' + CUT_CSS + '</style><div class="cutline"></div>'] + [v5(x, c) for x in ('1A', '1B', '1C')])
    print('ok'); sys.exit()
if __name__ == '__main__' and sys.argv[1:2] == ['v3']:
    write('1B bound reference (TI-Nspire) v3', [full_1B_v3()]); print('ok'); sys.exit()
if __name__ == '__main__' and sys.argv[1:2] == ['full']:
    write('1B bound reference (TI-Nspire) sample', [full_1B()]); print('ok'); sys.exit()
if __name__ == '__main__' and sys.argv[1:2] != ['ch1']:
    subs = sys.argv[1:] or list(CARDS)
    for s in subs:
        write(f'{s} bound reference', [page([CARDS[s]])])
    write('sample ' + '-'.join(subs), [page([CARDS[s] for s in subs[i:i + 2]]) for i in range(0, len(subs), 2)])
    print('wrote', OUT)

# ================================================================ Chapter 1 build (Rocco, 25 Nov): own summary on top, Cambridge yellow boxes + worked examples, cut-out box, no CAS
IMG1 = Path(__file__).resolve().parent / 'img' / 'ch1'
def img1(name):
    b = base64.b64encode((IMG1 / f'{name}.png').read_bytes()).decode()
    return f'<img src="data:image/png;base64,{b}" style="width:100%;display:block;margin:0 0 2.5mm">'
def ax(svgw, svgh, inner, xl='', yl=''):
    return f'<svg width="{svgw}" height="{svgh}" viewBox="0 0 {svgw} {svgh}" font-size="8" font-family="Arial">{inner}</svg>'

def dotplot1():
    vals = [1, 2, 2, 3, 3, 3, 3, 4, 4, 5, 7]
    g = '<line x1="15" y1="70" x2="195" y2="70" stroke="#000"/>' + ''.join(f'<line x1="{15+i*22.5}" y1="70" x2="{15+i*22.5}" y2="73" stroke="#000"/><text x="{15+i*22.5}" y="82" text-anchor="middle">{i}</text>' for i in range(9))
    from collections import Counter
    for v, c in Counter(vals).items(): g += ''.join(f'<circle cx="{15+v*22.5}" cy="{63-k*9}" r="3.6"/>' for k in range(c))
    return ax(210, 92, g + '<text x="105" y="91" text-anchor="middle">number of pets</text>')
D1 = card('1D', 'Dot plots and stem plots', f"""
<div class="cols"><div>
<h3>Dot plot</h3>One dot per value above a number line; repeated values <b>stack</b>. Best for small data sets of discrete values.
{dotplot1()}
<div class="sm" style="text-align:center">11 values · mode 3</div>
</div><div>
<h3>Stem plot</h3>Splits each value into a <b>stem</b> (leading digits) and a <b>leaf</b> (last digit). Keeps every value and shows the shape.
<table class="t" style="font-family:'Times New Roman';font-size:10.5pt"><tr><td style="border-right:2px solid #000;border-left:none;border-top:none;border-bottom:none">1</td><td style="border:none;text-align:left">2 5 8</td></tr>
<tr><td style="border-right:2px solid #000;border-left:none;border-top:none;border-bottom:none">2</td><td style="border:none;text-align:left">0 3 3 6 9</td></tr><tr><td style="border-right:2px solid #000;border-left:none;border-top:none;border-bottom:none">3</td><td style="border:none;text-align:left">1 4</td></tr></table>
<div class="sm" style="text-align:center">Key: 2 | 3 = 23</div>
<ul><li>Leaves in order, evenly spaced, one digit each</li><li>Always include a <b>key</b></li><li>Too few stems? <b>Split</b> each stem: leaves 0–4 and 5–9</li></ul>
</div></div>
<div class="key"><b>Reading them</b>Count the values to find the median: (<i>n</i> + 1) ÷ 2 th value. Describe with SOCS, as for a histogram.</div>""", 'Chapter 1 · Data analysis')

E1 = card('1E', 'Logarithmic scales', f"""
<div class="cols"><div>
<h3>The log<sub>10</sub> of a number</h3>
<div class="f">If log<sub>10</sub> <i>x</i> = <i>b</i>, then 10<sup><i>b</i></sup> = <i>x</i></div>
<table class="t"><tr><th><i>x</i></th><td>0.01</td><td>0.1</td><td>1</td><td>10</td><td>100</td><td>1000</td><td>10 000</td></tr><tr><th>log<sub>10</sub> <i>x</i></th><td>−2</td><td>−1</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td></tr></table>
<div class="sm">Each step of 1 on the log scale = × 10. Only positive numbers have a log.</div>
</div><div>
<h3>When and why</h3>
Use a log scale when the data spread over several <b>powers of 10</b> (e.g. 5 to 500 000), or are strongly <b>positively skewed</b>. Taking log<sub>10</sub> of every value spreads out the small values and pulls in the large ones, often making the distribution <b>symmetric</b>.
</div></div>
<h3>Reading a log-scale histogram</h3>
<div class="tpl"><div class="l">Back to the real value</div>A bar from 2 to 3 on the log scale holds values from 10<sup>2</sup> = 100 to 10<sup>3</sup> = 1000. A log value of 2.5 is 10<sup>2.5</sup> ≈ 316.</div>""", 'Chapter 1 · Data analysis')

def frac2(a, b): return frac(a, b)
F1 = card('1F', 'Measures of centre and spread', f"""
<div class="cols"><div>
<h3>Centre</h3>
<b>Median</b> <i>M</i>: the middle value of the ordered data; it is the <span class="f" style="display:inline">({frac('<i>n</i> + 1', '2')})</span> th value.<br>
<b>Mean</b>: <span class="f" style="display:inline"><i>x̄</i> = {frac('Σ<i>x</i>', '<i>n</i>')}</span> (CAS)<br>
<b>Mode</b>: the most frequent value.
<h3>Spread</h3>
<b>Range</b> = max − min<br>
<b>IQR</b> = <i>Q</i><sub>3</sub> − <i>Q</i><sub>1</sub>: the spread of the middle 50%<br>
<b>Standard deviation</b> <i>s</i>: the typical distance of values from the mean (CAS)
</div><div>
<h3>Quartiles by hand</h3>
<ol><li>Order the data; find <i>M</i>.</li><li>Split into a lower half and an upper half (leave <i>M</i> out if <i>n</i> is odd).</li><li><i>Q</i><sub>1</sub> = median of the lower half · <i>Q</i><sub>3</sub> = median of the upper half.</li></ol>
<div class="sm">2 3 5 <u>6</u> 8 9 | 10 12 <u>13</u> 15 17 18 → <i>Q</i><sub>1</sub> = 5.5, <i>M</i> = 9.5, <i>Q</i><sub>3</sub> = 14, IQR = 8.5</div>
<h3>Which pair?</h3>
<table class="t"><tr><th>Shape</th><th>Centre</th><th>Spread</th></tr><tr><td>symmetric, no outliers</td><td>mean</td><td>standard deviation</td></tr><tr><td>skewed or outliers</td><td>median</td><td>IQR</td></tr></table>
</div></div>
<div class="key"><b>Key point</b>The median and IQR are <b>not affected by outliers</b>; the mean, standard deviation and range are.</div>""", 'Chapter 1 · Data analysis')

def boxplot1():
    sx = lambda v: 20 + (v - 10) * 5.2
    g = f'<line x1="{sx(10)}" y1="66" x2="{sx(50)}" y2="66" stroke="#000"/>' + ''.join(f'<line x1="{sx(v)}" y1="66" x2="{sx(v)}" y2="69" stroke="#000"/><text x="{sx(v)}" y="78" text-anchor="middle">{v}</text>' for v in range(10, 51, 5))
    g += f'<rect x="{sx(20)}" y="28" width="{sx(28)-sx(20)}" height="22" fill="#e8e8e8" stroke="#000"/><line x1="{sx(23)}" y1="28" x2="{sx(23)}" y2="50" stroke="#000" stroke-width="2"/>'
    g += f'<line x1="{sx(14)}" y1="39" x2="{sx(20)}" y2="39" stroke="#000"/><line x1="{sx(28)}" y1="39" x2="{sx(38)}" y2="39" stroke="#000"/><circle cx="{sx(47)}" cy="39" r="2.8" fill="#fff" stroke="#000"/>'
    for v, l in ((14, 'min'), (20, 'Q₁'), (23, 'M'), (28, 'Q₃'), (38, 'whisker end')): g += f'<text x="{sx(v)}" y="{22 if v != 23 else 14}" text-anchor="middle">{l}</text>'
    g += f'<text x="{sx(47)}" y="22" text-anchor="middle">outlier</text><line x1="{sx(40)}" y1="26" x2="{sx(40)}" y2="54" stroke="#000" stroke-dasharray="2 2"/><text x="{sx(40)}" y="61" text-anchor="middle" font-size="7">upper fence</text>'
    return ax(240, 84, g)
G1 = card('1G', 'The five-number summary and the boxplot', f"""
<div class="cols"><div>
<h3>Five-number summary</h3>min · <i>Q</i><sub>1</sub> · <i>M</i> · <i>Q</i><sub>3</sub> · max
<h3>Outliers (the 1.5 × IQR rule)</h3>
<div class="f">lower fence = <i>Q</i><sub>1</sub> − 1.5 × IQR</div><div class="f">upper fence = <i>Q</i><sub>3</sub> + 1.5 × IQR</div>
Any value below the lower fence or above the upper fence is an <b>outlier</b>.
<div class="sm">Example: <i>Q</i><sub>1</sub> = 20, <i>Q</i><sub>3</sub> = 28, IQR = 8 → fences 8 and 40, so 47 is an outlier.</div>
</div><div>
{boxplot1()}
<ul><li>Box from <i>Q</i><sub>1</sub> to <i>Q</i><sub>3</sub>, line at <i>M</i></li><li>Whiskers go to the most extreme values <b>inside</b> the fences</li><li>Outliers are drawn as separate dots</li>
<li>Each whisker and each half of the box holds about <b>25%</b> of the data</li></ul>
</div></div>
<div class="tpl"><div class="l">Describe: SOCS (like a sock)</div>
<b>S</b> The distribution is symmetric / positively skewed / negatively skewed.<br><b>O</b> There are no outliers / is an outlier at <span class="bl"></span>.<br>
<b>C</b> The distribution is centred at <span class="bl"></span>, the median.<br><b>S</b> The IQR is <span class="bl"></span> (range <span class="bl"></span>).</div>""", 'Chapter 1 · Data analysis')

def bell():
    import math
    W, H, X0, Y0, sd = 270, 98, 135, 74, 32
    pts = ' '.join(f'{X0+t*sd:.1f},{Y0-58*math.exp(-t*t/2):.1f}' for t in [i / 20 for i in range(-75, 76)])
    g = f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="1.3"/><line x1="10" y1="{Y0}" x2="240" y2="{Y0}" stroke="#000"/>'
    for k in range(-3, 4):
        x = X0 + k * sd; g += f'<line x1="{x}" y1="{Y0-58*math.exp(-k*k/2)}" x2="{x}" y2="{Y0+3}" stroke="#000" stroke-dasharray="{"" if k == 0 else "2 2"}"/><text x="{x}" y="{Y0+12}" text-anchor="middle">{k:+d}</text>'.replace('+0', '0')
    for a, b_, t in ((0, 1, '34%'), (-1, 0, '34%'), (1, 2, '13.5%'), (-2, -1, '13.5%'), (2, 3, '2.35%'), (-3, -2, '2.35%')):
        g += f'<text x="{X0+(a+b_)/2*sd}" y="{Y0-6 if abs(a)+abs(b_) > 1 else Y0-20}" text-anchor="middle" font-size="7.5">{t}</text>'
    g += f'<text x="{X0}" y="{Y0+22}" text-anchor="middle">z-score (standard deviations from the mean)</text>'
    return ax(W, H, g)
H1 = card('1H', 'The normal distribution and standardised scores', f"""
<div class="cols" style="grid-template-columns:1.1fr 1fr"><div>
<h3>The 68–95–99.7% rule</h3>{bell()}
<div class="sm">68% within 1 sd of the mean · 95% within 2 sd · 99.7% within 3 sd. Halves: 34, 47.5, 49.85%. Tails beyond ±2: 2.5% each.</div>
</div><div>
<h3>Standardised (z) scores</h3>
<div class="f"><i>z</i> = {frac('<i>x</i> − <i>x̄</i>', '<i>s</i>')}</div>
<div class="f"><i>x</i> = <i>x̄</i> + <i>z</i> × <i>s</i></div>
<ul><li><i>z</i> = how many standard deviations a value is above (+) or below (−) the mean</li><li>Compare scores from different tests: the larger <i>z</i> is the better relative result</li>
<li>Only use the 68–95–99.7% rule for data that are approximately <b>normal</b> (symmetric, bell-shaped)</li></ul>
</div></div>
<div class="key"><b>Exam method</b>Write the formula · substitute each value · simplify one step per line · answer with units and context.</div>""", 'Chapter 1 · Data analysis')

I1 = card('1I', 'Populations and samples', """
<div class="cols"><div>
<b>Population</b>: every individual we want to know about.<br><b>Sample</b>: a group selected from the population and actually measured.
<h3>Random sampling</h3>Every member of the population has the same chance of being chosen. A random sample is the best way to get a sample that represents the population.
</div><div>
<table class="t"><tr><th></th><th>Population</th><th>Sample</th></tr><tr><td>mean</td><td><i>μ</i></td><td><i>x̄</i></td></tr><tr><td>standard deviation</td><td><i>σ</i></td><td><i>s</i></td></tr></table>
<div class="sm">We use the sample values to estimate the population values. Different samples give different results (sample-to-sample variation); larger samples vary less.</div>
</div></div>""", 'Chapter 1 · Data analysis')

CH1 = {'1A': (A4, ['key14_0', 'key15_1', 'key15_2', 'key15_3', 'key15_4', 'key15_5'], [1], 'Types of data'),
       '1B': (B4, ['key19_6', 'key21_7', 'key22_8'], [2, 3, 4, 5], 'Displaying and describing categorical data'),
       '1C': (C4, [], [6, 7, 8, 9], 'Displaying and describing numerical data'),
       '1D': (D1, [], [10, 11], 'Dot plots and stem plots'),
       '1E': (E1, ['key46_9', 'key47_10', 'key47_11'], [12, 13], 'Logarithmic scales'),
       '1F': (F1, ['key56_12', 'key58_13', 'key59_14', 'key61_15', 'key64_16'], [14, 15, 16, 17, 18, 19, 20, 21], 'Measures of centre and spread'),
       '1G': (G1, ['key73_17', 'key73_18', 'key74_19', 'key75_20', 'key76_21'], [22, 23, 24, 25, 26, 27], 'The five-number summary and the boxplot'),
       '1H': (H1, ['key89_22', 'key92_23', 'key95_24'], [28, 29, 30, 31, 32, 33, 34], 'The normal distribution and standardised scores'),
       '1I': (I1, [], [], 'Populations and samples')}
def ch1card(sub):
    body, keys, exs, title = CH1[sub]
    h = (f'<div class="v5"><div class="hd"><span class="c">{sub}</span><span class="t">{title}</span><span class="s">Chapter 1 · Data analysis</span></div><div class="sum">{body}</div>')
    if keys: h += '<h2>Key ideas (Cambridge)</h2><div class="exs">' + ''.join(img1(k) for k in keys) + '</div>'
    if exs: h += '<h2>Worked examples (Cambridge)</h2><div class="exs">' + ''.join(img1(f'ex{n}') for n in exs) + '</div>'
    if keys or exs: h += f'<div class="src">Key ideas and worked examples: Cambridge General Mathematics Units 3&amp;4 (2023), section {sub}.</div>'
    return h + '</div>'
if __name__ == '__main__' and sys.argv[1:2] == ['ch1']:
    subs = sys.argv[2:] or list(CH1)
    pre = ['<style>' + CUT_CSS + '</style><div class="cutline"></div>']
    for x in subs: write(f'{x} bound reference', pre + [ch1card(x)])
    if not sys.argv[2:]: write('Ch1 bound reference (all)', pre + [ch1card(x) for x in CH1])
    print('ok', subs)
