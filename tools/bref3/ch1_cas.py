r"""Bound reference CAS pages, Chapter 1 (Rocco, 26 Nov 2026): one page (or two) per CAS skill, a TI-Nspire and a ClassPad version,
titled with exactly what the steps are for. Steps and screenshots = the Cambridge U3&4 CAS boxes, cropped verbatim (tools/bref2/img/ch1/cas*.png),
split at blank rows and flowed into two columns inside the 185 x 265 mm cut-out.
python3 tools/bref3/ch1_cas.py  ->  lessons/bref3/<sub> CAS <skill> (TI-Nspire|ClassPad).pdf + Ch1 CAS (TI-Nspire|ClassPad).pdf
"""
import sys, base64, io
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch1 import CSS, OUT, IMG

SKILLS = [('1C', 'cas1', 'histogram', 'Constructing a histogram from raw data', 'CAS 1, 1C pp. 16–20'),
          ('1E', 'cas2', 'log histogram', 'Constructing a histogram with a log scale', 'CAS 2, 1E pp. 38–41'),
          ('1F', 'cas3', 'mean and sd', 'Calculating the mean and standard deviation', 'CAS 3, 1F pp. 53–54'),
          ('1G', 'cas4', 'boxplot', 'Boxplot with outliers + five-number summary', 'CAS 4, 1G pp. 64–65')]
CALC = {'TI-Nspire': 'ti', 'ClassPad': 'cp'}
CSS3 = CSS + """
.sec{break-before:page;padding:3mm 5mm 2mm}.sec:first-of-type{break-before:auto}
.ban{margin-bottom:1mm}.ban span{font-size:17pt}
.ban .code{font-size:13pt;color:#fff;background:#1f4fa0;border-radius:5px;padding:0 2.2mm;margin-right:2mm;vertical-align:middle;font-family:'KB'}
.calc{text-align:center;font-size:11pt;color:#1f4fa0;margin-bottom:2mm}
.exs{column-count:2;column-gap:4mm;column-fill:balance}.exs img{margin:0;break-inside:avoid}
.src2{font-size:7.4pt;color:#888;font-family:Arial;margin-top:1.5mm}
"""
def chunks(path, target=330):
    a = np.asarray(Image.open(path).convert('RGB')).astype(int)
    core = a[:, 12:-12]; blank = (core.max(1) - core.min(1)).max(1) < 25   # rows of one plain colour
    cuts = [0]; y = 0
    while y + target < len(a):
        c = next((r for r in list(range(y + target, y + target // 3, -1)) + list(range(y + target, min(len(a) - 1, y + 3 * target))) if blank[r] and blank[r - 1] and blank[r + 1]), y + target); cuts.append(c); y = c
    cuts.append(len(a)); out = []
    for y0, y1 in zip(cuts, cuts[1:]):
        if y1 - y0 < 8: continue
        b = io.BytesIO(); Image.fromarray(a[y0:y1].astype('uint8')).save(b, 'PNG'); out.append(base64.b64encode(b.getvalue()).decode())
    return out
def sec(sub, key, title, src, calc):
    imgs = ''.join(f'<img src="data:image/png;base64,{c}">' for c in chunks(IMG / f'{key}-{CALC[calc]}.png'))
    return (f'<div class="sec"><div class="ban"><span><span class="code">{sub}</span>CAS · {title}</span></div><div class="calc">{calc}</div>'
            f'<div class="exs">{imgs}</div><div class="src2">Steps and screens: Cambridge General Mathematics Units 3&amp;4 (2023), {src}.</div></div>')
if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    from playwright.sync_api import sync_playwright
    def pdf(name, secs):
        h = OUT / f'{name}.html'
        h.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS3}</style></head><body><div class="cut"></div>{"".join(secs)}</body></html>')
        pg.goto(h.as_uri()); pg.wait_for_timeout(300); pg.pdf(path=str(OUT / f'{name}.pdf'), print_background=True, prefer_css_page_size=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for calc in CALC:
            for sub, key, short, title, src in SKILLS: pdf(f'{sub} CAS {short} ({calc})', [sec(sub, key, title, src, calc)])
            pdf(f'Ch1 CAS ({calc})', [sec(*s[:2], s[3], s[4], calc) for s in SKILLS])
        b.close()
    print('ok')
