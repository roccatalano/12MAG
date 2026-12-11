"""Assign spaced-retrieval Do Now tasks to every lesson (Rocco, 12 Dec 2026).

Every lesson: 4 current-design VCAA questions (2023-26), 2 x Exam 1 (MC) + 2 x Exam 2 (short answer).
  AoS 1 lesson: all 4 from AoS 1 (one recent + one older per type).
  AoS 2 lesson: AoS 1 one of each type + AoS 2 one of each type.
  AoS 3 lesson: AoS 1 one, AoS 2 one (one MC + one SA, alternating) + AoS 3 one of each type.
  AoS 4 lesson: one from each AoS, 2 MC + 2 SA (pattern alternates lesson to lesson).
Rules: only subchapters taught in an EARLIER lesson; one use per question (tools/ledger.csv:
burnt items from the printed Ch 1 decks S1-S5 are excluded); Ch 1 lessons 1.1.1-1.1.5 keep the
Do Nows printed in their decks. Current-AoS slots alternate 'recent' (taught 1-3 lessons ago) and
'older' (4+ lessons ago); earlier-AoS slots go to the subchapter reviewed least recently.
Exam 2: prefer 1-mark parts; never two parts of the same question in one lesson.

Usage: python3 tools/donow_plan.py   (rewrites card.doNow in planner/unit-plan.json, prints a report)
"""
import csv, json, re, collections

R = __file__.rsplit('/tools/', 1)[0] + '/'
U = R + 'planner/unit-plan.json'
LOCKED = {'1.1.1', '1.1.2', '1.1.3', '1.1.4', '1.1.5'}  # printed Ch 1 decks

u = json.load(open(U))
idx = list(csv.DictReader(open(R + 'tools/vcaa_current_index.csv')))
burnt = set()
for a in csv.DictReader(open(R + 'tools/ledger.csv')):
    m = re.match(r'VCAA (\d{4}(?: NHT)?) E([12]) (Q\w+)', a['item'])
    if m and a['burnt'].strip().lower() == 'yes' and re.match(r'S[1-5]\b', a['where']):
        burnt.add(m.groups())

ref = lambda x: f"VCAA {x['paper']} Exam {x['exam']} {x['q']}"
stem = lambda x: (x['paper'], x['exam'], re.match(r'Q\d+', x['q']).group())
ch = lambda s: int(re.match(r'\d+', s).group())

lessons = []
for a in u['aos']:
    for c in a['chapters']:
        for k, l in enumerate(c['lessons'], 1):
            lessons.append(dict(code=f"{a['n']}.{c['n']}.{k}", aos=a['n'], subs=l['subchapters'], l=l))

taught = {}  # subchapter -> lesson index first taught
for i, L in enumerate(lessons):
    for s in L['subs']:
        taught.setdefault(s, i)

used = set(burnt)
last_rev = collections.defaultdict(lambda: -99)
n_rev = collections.Counter()
for L in lessons:  # locked picks count as used + reviewed
    if L['code'] in LOCKED:
        for x in (L['l'].get('card') or {}).get('doNow') or []:
            m = re.match(r'VCAA (\d{4}(?: NHT)?) Exam ([12]) (Q\w+)', x['ref'])
            used.add(m.groups())

def tags(x):
    return [x['subchapter']] + [t for t in re.split(r'[ ;,]+', x['also']) if t]

def pool(i, aos, exam, lesson_stems):
    out = []
    for x in idx:
        if x['exam'] != exam or int(x['aos']) != aos: continue
        if (x['paper'], x['exam'], x['q']) in used or stem(x) in lesson_stems: continue
        if not all(taught.get(t, 999) < i for t in tags(x)): continue
        out.append(x)
    return out

def pick(i, aos, exam, mode, lesson_stems, lesson_subs):
    """mode: 'recent' | 'older' | 'spaced'"""
    p = pool(i, aos, exam, lesson_stems)
    if not p: return None, ''
    def age(x): return i - taught[x['subchapter']]
    def key(x):
        s = x['subchapter']
        return (s in lesson_subs,                              # spread subchapters within a lesson
                x['marks'] != '1',                             # short parts first
                last_rev[s], n_rev[s],                         # least recently / least often reviewed
                -age(x) if mode == 'older' else 0,
                x['paper'], x['q'])
    if mode == 'recent':
        r = [x for x in p if age(x) <= 3]
        if r: return min(r, key=key), 'recent'
        mode = 'older'
    if mode == 'older':
        o = [x for x in p if age(x) >= 4]
        if o: return min(o, key=key), 'older'
        return min(p, key=key), 'recent'
    return min(p, key=key), 'spaced'

report = []
for i, L in enumerate(lessons):
    card = L['l'].setdefault('card', {})
    if L['code'] in LOCKED:
        for x in card.get('doNow') or []:
            s = x.get('sec', '')
            last_rev[s] = i; n_rev[s] += 1
        report.append((L['code'], 'locked (printed Ch 1 deck)', [x['ref'] for x in card.get('doNow') or []]))
        continue
    a, par = L['aos'], i % 2
    if a == 1:
        slots = [(1, '1', 'recent'), (1, '1', 'older'), (1, '2', 'older'), (1, '2', 'recent')]
    elif a == 2:
        slots = [(1, '1', 'spaced'), (1, '2', 'spaced'), (2, '1', 'recent' if par else 'older'), (2, '2', 'older' if par else 'recent')]
    elif a == 3:
        e = ('1', '2') if par else ('2', '1')
        slots = [(1, e[0], 'spaced'), (2, e[1], 'spaced'), (3, '1', 'recent' if par else 'older'), (3, '2', 'older' if par else 'recent')]
    else:
        e = ['1', '2', '1', '2'] if par else ['2', '1', '2', '1']
        slots = [(k + 1, e[k], 'spaced') for k in range(3)] + [(4, e[3], 'recent' if par else 'older')]
    picks, stems, subs = [], set(), set()
    for aos, exam, mode in slots:
        x, why = pick(i, aos, exam, mode, stems, subs)
        if not x:  # first lesson of an AoS: nothing taught yet, so use an earlier AoS
            for back in range(a - 1, 0, -1):
                x, why = pick(i, back, exam, 'spaced', stems, subs)
                if x: aos = back; break
        if not x:
            picks.append(None); continue
        used.add((x['paper'], x['exam'], x['q'])); stems.add(stem(x)); subs.add(x['subchapter'])
        last_rev[x['subchapter']] = i; n_rev[x['subchapter']] += 1
        picks.append(dict(exam=f"Exam {exam}", ref=ref(x), sec=x['subchapter'],
                          why=f"AoS {aos} · {why}" if aos != a else f"this AoS · {why}"))
    # MC first, then short answer
    picks = sorted([p for p in picks if p], key=lambda p: p['exam'])
    card['doNow'] = picks
    report.append((L['code'], f"AoS {a}", [f"{p['ref']} [{p['sec']}, {p['why']}]" for p in picks]))

json.dump(u, open(U, 'w'), indent=2, ensure_ascii=False)
open(U, 'a').write('\n')
short = [c for c, _, p in report if len(p) < 4 and c != '1.1.1']
for c, k, p in report:
    print(c, k); [print('   ', x) for x in p]
print('lessons short of 4:', short)
never = sorted({x['subchapter'] for x in idx} - {s for s in n_rev if n_rev[s]}, key=lambda s: (ch(s), s))
print('subchapters with items never reviewed:', never)
