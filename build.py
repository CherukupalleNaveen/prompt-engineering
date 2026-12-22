#!/usr/bin/env python3
"""Turn content/unit*.txt into one deck per session (slides/sNN.html) + sessions.js + SYLLABUS_COVERAGE.md.

Run:  python3 build.py                      (stdlib only)
      python3 build.py figures <book.pdf>   (extract textbook figures into figures/, local use only, git-ignored)

Content format (one session):
  === 2 | Early Language Models and the GPT Series | 1 | 16-26
  topics: syllabus topics          obj: objective ; objective
  ## Slide title @18-20            @ref = textbook PDF pages, or a label such as @Classroom example
  + Heading: text      card        > text   write-down box     ? text  ask the class     ! text  careful
  * text               bullet      F: a -> b   flow diagram    T: a | b  table row (first = header)
  FIG: 1-3 | what to notice        SIM: rag.html   TRY: activity   Q: question || answer (click to reveal)
  ```prompt / ```out / ```code     preformatted block, closed by ```
  N: speaker note                  recap: / exit: / hw:  close the session
"""
import html, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).parent
MAX_SLIDES = 20
UNITS = {1: ('I', 'Foundations of Prompt Engineering', 1, 9), 2: ('II', 'Core Prompt Engineering Techniques', 10, 17),
         3: ('III', 'Advanced Prompt Engineering and Model Control', 18, 25), 4: ('IV', 'LLM Applications and Conversational AI', 26, 34),
         5: ('V', 'Prompt Optimization, Evaluation, and Security', 35, 42)}
# figure -> (caption page, page holding the image, nth image on that page)
FIGS = {'1-1': 17, '1-2': 18, '1-3': 19, '1-4': (23, 22), '2-1': 31, '2-2': 32, '2-3': 36, '2-4': 38, '2-5': 39, '2-6': 41, '2-7': (43, 42),
        '2-8': 43, '2-9': 46, '2-10': 48, '2-11': 50, '2-12': 51, '2-13': 53, '2-14': 57, '2-15': 59, '3-1': 80, '4-1': 90, '4-2': 102,
        '4-3': 108, '5-1': 115, '5-2': 121, '5-3': 122, '5-4': 125, '5-5': 126, '5-6': 127, '5-7': 129, '5-8': 134, '5-9': 135, '5-10': 138,
        '5-11': 141, '5-12': (147, 146), '5-13': 154, '6-1': 159, '6-2': 163, '6-3': (171, 170), '6-4': 175, '6-5': 180, '6-6': 183,
        '6-7': 185, '6-8': 186, '6-9': 187, '7-1': 188, '7-2': 190, '7-3': 191, '7-4': 192, '7-5': 199, '7-6': 201, '7-7': 204, '7-8': 208,
        '8-1': 233, '8-2': 243, '8-3': 247, '8-4': (249, 248), '9-1': 251, '9-2': (255, 254), '9-3': 255, '9-4': 257, '9-5': 267,
        '9-6': 268, '9-7': (268, 268, 1), '9-8': 271, '10-1': 285, '10-2': 286, '10-3': 292, '10-4': 302}


def fig(fid):
    v = FIGS[fid]
    return (v, v, 0) if isinstance(v, int) else (tuple(v) + (0,))[:3]


def inline(t):
    t = html.escape(t.strip(), quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)


def page_label(ref):
    if re.fullmatch(r'[\d,\- ]+', ref):
        many = bool(re.search(r'[,\-]', ref))
        return f"Textbook PDF p{'p' if many else ''}. {ref.replace('-', '–')}"
    return inline(ref)


def parse(path):
    sessions, s, slide, block = [], None, None, None
    for ln, raw in enumerate(path.read_text().splitlines(), 1):
        if block is not None:
            if raw.strip() == '```': slide['body'].append(('pre', *block)); block = None
            else: block = (block[0], block[1] + raw + '\n')
            continue
        line = raw.rstrip()
        if not line or line.startswith('//'): continue
        if m := re.match(r'=== (\d+) \| (.+?) \| (.+?) \| (.+)$', line):
            s = dict(n=int(m[1]), title=m[2], ch=m[3], pages=m[4], slides=[], topics='', obj=[], recap=[], exit='', hw=''); sessions.append(s); slide = None
        elif m := re.match(r'(topics|obj|recap|exit|hw): (.+)$', line):
            s[m[1]] = [x.strip() for x in m[2].split(' ; ')] if m[1] in ('obj', 'recap') else m[2]
        elif m := re.match(r'## (.+?) @(.+)$', line):
            slide = dict(title=m[1], ref=m[2], body=[], notes=''); s['slides'].append(slide)
        elif slide is None: raise SystemExit(f'{path.name}:{ln}: text outside a slide: {line}')
        elif line.startswith('```'): block = (line[3:] or 'code', '')
        elif line.startswith('N: '): slide['notes'] += line[3:] + ' '
        elif m := re.match(r'(FIG|SIM|TRY|Q|F|T): (.+)$', line): slide['body'].append((m[1], m[2]))
        elif line[0] in '+>?!*' and line[1:2] == ' ': slide['body'].append((line[0], line[2:]))
        else: slide['body'].append(('p', line))
    return sessions


def render_body(body):
    out, k = [], 0
    def run(kind):
        nonlocal k
        got = []
        while k < len(body) and body[k][0] == kind: got.append(body[k][1:]); k += 1
        return got
    fig_open = False
    while k < len(body):
        kind = body[k][0]
        if kind == '+':
            cs = [c[0].split(': ', 1) for c in run('+')]
            for c in cs: assert len(c) == 2, f'card needs "Heading: text": {c}'
            cols = 'stack' if fig_open else {1: 'stack', 2: 'cols', 3: 'cols3', 4: 'cols4'}.get(len(cs), 'cols3')
            out.append(f'<div class="{cols}">' + ''.join(f'<div class="card k{i%5+1}"><h3>{inline(h)}</h3>{inline(t)}</div>' for i, (h, t) in enumerate(cs)) + '</div>')
        elif kind == '*': out.append('<ul>' + ''.join(f'<li>{inline(t[0])}</li>' for t in run('*')) + '</ul>')
        elif kind == 'T':
            rows = [[inline(c) for c in r[0].split(' | ')] for r in run('T')]
            assert len({len(r) for r in rows}) == 1, f'uneven table: {rows}'
            out.append('<table><tr>' + ''.join(f'<th>{c}</th>' for c in rows[0]) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</table>')
        elif kind == 'Q': out.append('<ol class="quiz">' + ''.join('<li>{} <span class="step ans">{}</span></li>'.format(*(inline(x) for x in q[0].split(' || '))) for q in run('Q')) + '</ol>')
        elif kind == 'pre':
            ps = run('pre')
            h = ''.join(f'<pre class="{c}">{html.escape(t.rstrip(), quote=False)}</pre>' for c, t in ps)
            out.append(f'<div class="cols">{h}</div>' if len(ps) == 2 else h)
        else:
            v = body[k][1]; k += 1
            if kind == 'F': out.append('<div class="flow">' + ''.join(f'<div class="b{i%5+1}">{inline(x)}</div>' for i, x in enumerate(v.split(' -> '))) + '</div>')
            elif kind == 'SIM': out.append(f'<iframe class="sim" src="../sims/{html.escape(v)}"></iframe>')
            elif kind == 'FIG':
                fid, cap = v.split(' | '); p = fig(fid)[0]
                out.append(f'<div class="figrow"><figure><img src="../figures/fig{fid}.jpg" alt="Textbook Figure {fid}: {html.escape(cap)}" onerror="this.closest(\'figure\').classList.add(\'nofig\')">'
                           f'<div class="figmissing">📖 Open the textbook<br><b>Figure {fid}</b><br>PDF p. {p}</div><figcaption>Textbook Figure {fid}, PDF p. {p}. {inline(cap)}</figcaption></figure><div class="figside">')
                fig_open = True
            else: out.append(f'<div class="{dict(zip(">?!", ("note", "ask", "warn"))).get(kind, "try" if kind == "TRY" else "para")}">{inline(v)}</div>')
    return '\n'.join(out) + ('</div></div>' if fig_open else '')


def unit_of(n): return next(u for u, (_, _, a, b) in UNITS.items() if a <= n <= b)


def render(s, nxt):
    n, u = s['n'], unit_of(s['n']); ru = UNITS[u][0]
    head = f'<div class="bar-top"><span>DS409 PROMPT ENGINEERING &nbsp;/&nbsp; UNIT {ru} &nbsp;/&nbsp; SESSION {n:02d}</span><span class="ref">{{}}</span></div>'
    book = f"T1: Berryman &amp; Ziegler, <i>Prompt Engineering for LLMs</i> (O'Reilly), {inline(s['ch'])}, PDF pp. {s['pages'].replace('-', '–')}"
    def slide(title, ref, body, notes, cls=''):
        return f'<section class="slide {cls}">{head.format(ref)}<h2>{inline(title)}</h2>{body}<aside class="notes">{notes}</aside></section>'
    out = [f'''<section class="slide title-slide section" id="s{n}"><div class="kicker">DS409 Prompt Engineering · Unit {ru} · Session {n:02d}</div>
<h1>{inline(s['title'])}</h1><p class="muted">III B.Tech · 40 minutes of instruction · {inline(s['ch'])}, PDF pp. {s['pages'].replace('-', '–')}</p>
<p class="small muted">Main reference: John Berryman &amp; Albert Ziegler, <i>Prompt Engineering for LLMs</i></p>
<aside class="notes">Open the session, link it to the previous lecture and state the goal. Syllabus topics: {inline(s['topics'])}.</aside></section>''',
        slide('Learning objectives and plan', 'Session plan', f'<div class="para"><b>Syllabus topics:</b> {inline(s["topics"])}</div><ul>' + ''.join(f'<li>{inline(o)}</li>' for o in s['obj']) + '</ul>'
              '<div class="agenda4"><div><b>0–5 min</b>Attendance, recap</div><div><b>5–30 min</b>Concepts, textbook figures</div><div><b>30–45 min</b>Demo, activity</div><div><b>45–50 min</b>Recap, exit question</div></div>',
              'Keep this to two minutes. Ask one student to recall the main idea of the previous session.')]
    for sl in s['slides']:
        src = page_label(sl['ref'])
        out.append(slide(sl['title'], src, render_body(sl['body']), f'{inline(sl["notes"])}<br><b>Source:</b> {src}.'))
    out.append(slide('Recap: write this down', f'PDF pp. {s["pages"].replace("-", "–")}', '<div class="note"><ol>' + ''.join(f'<li>{inline(r)}</li>' for r in s['recap']) + '</ol></div>'
                     + f'<div class="card"><b class="c2">Exit question:</b> {inline(s["exit"])}</div>' + (f'<div class="card"><b class="c3">Practice:</b> {inline(s["hw"])}</div>' if s['hw'] else ''),
                     'Give two minutes to copy, then two minutes for the exit question.'))
    link = f'<p><a class="nextlink" href="s{nxt["n"]:02d}.html">Next: Session {nxt["n"]} · {inline(nxt["title"])} →</a> <span class="small muted">(press N in a double slot)</span></p>' if nxt else ''
    out.append(slide('References and next session', 'References', f'<ul><li>{book}</li><li>Textbook companion and errata: oreil.ly/PromptEngForLLMs</li>'
                     + ('<li>R1: Phoenix &amp; Taylor, <i>Prompt Engineering for Generative AI</i> (O\'Reilly, 2024)</li>' if any(re.search(r'R1|Supplementary', x['ref']) for x in s['slides']) else '') + f'</ul>{link}', 'Point students to the exact pages to read before the next class.'))
    assert len(out) <= MAX_SLIDES, f'Session {n}: {len(out)} slides, limit is {MAX_SLIDES}'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>DS409 Unit {ru} Session {n:02d}: {html.escape(s["title"])}</title>
<link rel="stylesheet" href="deck.css"><link rel="stylesheet" href="session.css"></head><body class="light"{f' data-next="s{nxt["n"]:02d}.html"' if nxt else ''}><div class="deck">
{chr(10).join(out)}
</div><script src="deck.js"></script></body></html>
'''


def check(s):
    """Every slide cites pages inside the session's own chapters, or says it is an example/supplementary."""
    assert all(s[k] for k in ('topics', 'obj', 'recap', 'exit')), f'Session {s["n"]}: missing topics/obj/recap/exit'
    for sl in s['slides']:
        assert sl['body'], f'Session {s["n"]}: empty slide {sl["title"]}'
        for p in map(int, re.findall(r'\d+', sl['ref']) if re.fullmatch(r'[\d,\- ]+', sl['ref']) else []):
            assert 12 <= p <= 316, f'Session {s["n"]}: page {p} outside the textbook chapters'


def main():
    ss = sorted((s for f in sorted((ROOT / 'content').glob('unit*.txt')) for s in parse(f)), key=lambda s: s['n'])
    for s in ss: check(s)
    for old in (ROOT / 'slides').glob('s[0-9][0-9].html'): old.unlink()
    for i, s in enumerate(ss):
        (ROOT / 'slides' / f's{s["n"]:02d}.html').write_text(render(s, ss[i + 1] if i + 1 < len(ss) else None))
    units = [[f'Unit {r}', t, [[s['n'], s['title'], f"{s['ch']}, PDF pp. {s['pages'].replace('-', '–')}"] for s in ss if a <= s['n'] <= b]] for r, t, a, b in UNITS.values()]
    (ROOT / 'sessions.js').write_text('// Generated by build.py. Edit content/unit*.txt instead.\nconst UNITS=' + json.dumps(units, ensure_ascii=False, indent=1) + ';\n')
    md = ['# Syllabus Coverage: DS409 Prompt Engineering', '', 'Generated by `build.py`. T1 = Berryman & Ziegler, *Prompt Engineering for LLMs*; pages are PDF pages of the supplied copy.', '']
    for r, t, a, b in UNITS.values():
        md += [f'## Unit {r}: {t}', '', '| Session | Title | Syllabus topics | T1 reference |', '|---|---|---|---|']
        md += [f"| {s['n']} | {s['title']} | {s['topics']} | {s['ch']}, pp. {s['pages'].replace('-', '–')} |" for s in ss if a <= s['n'] <= b] + ['']
    (ROOT / 'SYLLABUS_COVERAGE.md').write_text('\n'.join(md))
    print(f'{len(ss)} sessions, {sum(len(s["slides"]) + 4 for s in ss)} slides, max {max(len(s["slides"]) + 4 for s in ss)} per session')


def figures(pdf):
    out = ROOT / 'figures'; out.mkdir(exist_ok=True)
    for fid in FIGS:
        _, page, nth = fig(fid)
        subprocess.run(['pdfimages', '-f', str(page), '-l', str(page), '-all', pdf, str(out / 'tmp')], check=True)
        imgs = [p for p in sorted(out.glob('tmp-*')) if p.stat().st_size > 20000]
        imgs[nth].rename(out / f'fig{fid}.jpg')
        for p in out.glob('tmp-*'): p.unlink()
    print(len(list(out.glob('fig*.jpg'))), 'figures')


if __name__ == '__main__':
    figures(sys.argv[2]) if sys.argv[1:2] == ['figures'] else main()
