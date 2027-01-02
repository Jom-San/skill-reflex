#!/usr/bin/env python3
"""Build the market page from items.json, samples/ and page.html. Standard library only.

    python3 market/build.py            write docs/market.html (Thai) and docs/market-en.html (English)
"""
import html, json, os, pathlib, re, subprocess, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from pack import BLANK, DATA, HERE as SHELF, ITEMS, SETS, WORDS

DOCS = HERE.parent / 'docs'
SAMPLES = SHELF / 'samples'
PAGE = 'market-en.html' if WORDS else 'market.html'
# Copied and pasted, never put in a link, because links stay in the browser history: health, phone, ID and account numbers, e-mail.
# shortcut: a word list, so some will slip through. The foot of the page says where the text goes.
HUSH = [
    'หมอ(?![นก])|แพทย์|พยาบาล|ป่วย|ไข้|โรค|อาการ|ปวด|เจ็บ|บวม|อักเสบ|ติดเชื้อ|เลือด(?!หมู)|ความดัน|เบาหวาน|มะเร็ง|ผ่าตัด|ผื่น|ภูมิแพ้|แพ้(?:ยา|ท้อง|อาหาร)|เวียนหัว|ไมเกรน|คลื่นไส้|อาเจียน|น้ำมูก|ใจสั่น|หายใจไม่|แน่นหน้าอก|ตัวร้อน|ตุ่ม(?:แดง|ใส)|เต้านม'
    '|ท้อง(?:เสีย|ผูก|ได้| ?\\d)|ครรภ์|แท้ง|ประจำเดือน|เมนส์|เพศสัมพันธ์|ซึมเศร้า|แพนิค|นอนไม่หลับ|ฆ่าตัวตาย|อยากตาย|ไม่อยากอยู่|ทำร้ายตัวเอง|วัคซีน|เอดส์|เภสัช|กรดไหลย้อน|สโตรก|(?:กิน|ทาน|ฉีด|เม็ด)ยา|ยา(?:แก้|คุม|นอนหลับ|พารา|ความดัน)',
    r'\b(?:doctors?|nurses?|hospital|stroke|x-?rays?|symptoms?|pain(?:s|ful|killers?)?|(?:head|stomach|tooth|back|ear|belly) ?aches?|hurts?|sick(?:ness)?|illness|fever|cough\w*|rash|dizz\w*|nause\w*|vomit\w*|throwing up|diarrh\w*|bleed\w*|blood|migraines?|allerg\w*|asthma|pills?|meds|medicines?|medications?'
    r'|antibiotics?|prescri\w*|vaccin\w*|surgery|injur\w*|pregnan\w*|miscarr\w*|abortion|my period|menopause|depress\w*|anxi\w*|insomnia|can.?t sleep|lump|panic attacks?|cancer|diabet\w*|hiv|therap\w*|diagnos\w*|diseases?|infect\w*|suicid\w*|kill myself|self-harm)\b',
    r'(?!(?:0[ \u00a0()./\u2010-\u2014-]{0,3}){9})[\d\u0e50-\u0e59\uff10-\uff19](?:[ \u00a0()./\u2010-\u2014-]{0,3}[\d\u0e50-\u0e59\uff10-\uff19]){8,}',  # nine digits or more, but not the all-zero ones in our samples
    r'\S@\S+\.\w',
]


def inline(s):
    s = html.escape(s.replace(' ๆ', '\u00a0ๆ'), quote=False).replace('&lt;br&gt;', '<br>').replace('&lt;br/&gt;', '<br>').replace('&lt;br /&gt;', '<br>')
    s = re.sub(r'\\([*_|~#])', lambda m: '&#%d;' % ord(m[1]), s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'!?\[([^\]]+)\]\((https?://[^\s)]+)\)', r'\1', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'==(.+?)==', r'<mark>\1</mark>', s)  # what to look at in the side-by-side answers
    s = re.sub(r'(?<![\w*])\*([^\s*][^*]*?)\*(?![\w*])', r'<i>\1</i>', s)
    return re.sub(r'(?<![\w_])_([^\s_][^_]*?)_(?![\w_])', r'<i>\1</i>', s)


def maths(m):
    s = re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}', r'\1/\2', m[1])
    for a, b in ((r'\times', '×'), (r'\div', '÷'), (r'\neq', '≠'), (r'\leq', '≤'), (r'\geq', '≥')): s = s.replace(a, b)
    return re.sub(r'\\(?:text|mathrm)\{([^{}]*)\}', r'\1', s)


def markdown(text):
    """The small part of Markdown that chat apps answer with. Everything is escaped first."""
    text = re.sub(r'\$\$?([^$\n]*\\[a-z][^$\n]*)\$\$?', maths, text)
    out, rows, stack, para, code = [], [], [], [], None

    def flush():
        if para:
            out.append('<p>' + '<br>'.join(inline(x) for x in para) + '</p>'); para.clear()
        if rows:
            cells = [[inline(c.strip()) for c in re.split(r'(?<!\\)\|', r.strip().strip('|'))] for r in rows]
            body = [r for r in cells if not all(re.fullmatch(r':?-{2,}:?', c) for c in r)]
            head = len(body) < len(cells)
            out.append('<div class="tb"><table>' + ''.join('<tr>' + ''.join(('<th>%s</th>' if head and n == 0 else '<td>%s</td>') % c for c in r) + '</tr>' for n, r in enumerate(body)) + '</table></div>')
            rows.clear()

    def close(depth=0):
        while len(stack) > depth:
            out.append('</li></%s>' % stack.pop()[1])

    for line in re.sub(r'\\$', '', text.replace('\t', '    '), flags=re.M).split('\n'):
        if code is not None:
            if line.strip().startswith('```'):
                out.append('<pre>' + html.escape('\n'.join(code), quote=False) + '</pre>'); code = None
            else:
                code.append(line)
            continue
        item = re.match(r'(\s*)([-*•]|\d+[.)])\s+(.*)', line)
        if line.strip().startswith('```'):
            flush(); close(); code = []
        elif line.strip().startswith('|') and line.count('|') > 1:
            if para: flush()
            close(); rows.append(line)
        elif re.fullmatch(r'\s*([-*_])(\s*\1){2,}\s*', line):
            flush(); close(); out.append('<hr>')
        elif item:
            flush(); depth, kind = len(item[1]), 'ol' if item[2][0].isdigit() else 'ul'
            while stack and stack[-1][0] > depth: close(len(stack) - 1)
            if stack and stack[-1][0] == depth and stack[-1][1] == kind:
                out.append('</li>')
            else:
                if stack and stack[-1][0] == depth: close(len(stack) - 1)
                n = re.match(r'\d+', item[2]); stack.append((depth, kind))
                out.append('<ol start="%s">' % n[0] if n and n[0] != '1' else '<%s>' % kind)
            out.append('<li>' + re.sub(r'^\[([ xX])\] ', '☐ ', inline(item[3])))
        elif not line.strip():
            flush()
        elif re.match(r'#{1,6} ', line):
            flush(); close(); n = len(line) - len(line.lstrip('#')); out.append('<h%d>%s</h%d>' % (min(n + 2, 5), inline(line.lstrip('# ')), min(n + 2, 5)))
        elif line.lstrip().startswith('>'):
            flush(); q = '<p>' + inline(line.lstrip()[1:].strip()) + '</p>'
            if stack and line[:1] != ' ': close()
            if out and out[-1].endswith('</blockquote>'): out[-1] = out[-1][:-13] + q + '</blockquote>'
            else: out.append('<blockquote>' + q + '</blockquote>')
        elif stack and line.startswith('  '):
            out.append('<br>' + inline(line.strip()))
        else:
            close(); para.append(line.strip())
    flush(); close()
    if code: out.append('<pre>' + html.escape('\n'.join(code), quote=False) + '</pre>')
    return ''.join(out)


def sample(i):
    f = SAMPLES / (i + '.md')
    text = f.read_text('utf-8').strip() if f.exists() else ''
    if re.search(r'[\w.+-]+@[\w-]+\.\w', text):
        sys.exit('มีอีเมลจริงอยู่ในตัวอย่าง ' + f.name + ' ลบออกก่อน')
    return text


def top(text):
    """Enough of a real answer to fill the small sheet on the shelf."""
    cut, n, chars = [], 0, 1150 if '\n|' in text[:700] else 640
    for line in text.split('\n'):
        cut.append(line); n += len(line) + 12
        if n > chars and not line.lstrip().startswith('|'): break
        if n > chars * 2: break
    return markdown('\n'.join(cut))


def mini(text):
    return '<div class="mini%s" aria-hidden="true"><div class="pp">%s</div></div>' % (' wide' if '\n|' in text[:700] else '', top(text))


def card(i):
    return '<a class="good" href="#%s">%s<div class="tag"><b>%s</b><span>%s</span></div></a>' % (
        i['id'], mini(sample(i['id'])), html.escape(i['name']), html.escape(i['get']))


def piece(m):
    """A finished piece in docs/made: its picture, and the order it was made from."""
    return '<a class="good piece" href="#%s"><img src="made/%s.webp" width="390" height="520" alt="" loading="lazy"><div class="tag"><b>%s</b><span>“%s”</span></div></a>' % (m['id'], m['id'], html.escape(m['name']), html.escape(m['say']))


def chat(i):
    """The real answers of a set, one per step."""
    return [x.strip() for x in sample('set-' + i).split('\n<!-- next -->\n') if x.strip()]


def tray(s):
    says = chat(s['id'])
    return '<a class="tray" href="#%s"><div class="pile">%s</div><b>%s</b><ol>%s</ol></a>' % (
        s['id'], ''.join(mini(x) for x in ([says[0], says[-1], says[1]] if len(says) > 2 else says)), html.escape(s['name']),
        ''.join('<li>%s </li>' % html.escape(ITEMS[i]['name']) for i in s['steps']))


def versus():
    """One order, answered with and without the market's text."""
    v = DATA.get('vs')
    if not v: return ''
    paper = lambda name, k: '<figure><figcaption>%s</figcaption><div class="paper">%s</div><p>%s</p></figure>' % (name, markdown(sample('vs-' + k)), inline(v[k]))
    return ('<div class="wrap"><h2>คำสั่งเดียวกัน ต่างกันตรงไหน</h2><p>สองแผ่นนี้ AI ตัวเดียวกันตอบ แผ่นแรกพิมพ์ถามเฉย ๆ แผ่นที่สองใช้ข้อความจากตลาด</p><p class="ask">“%s”</p><div class="vs">%s%s</div></div>'
            % (html.escape(v['q']), paper('พิมพ์ถามเอง', 'plain'), paper('หยิบจากตลาด', 'market')))


def stall(s, goods, note, extra=''):
    return ('<section class="stall {x}" id="s-{id}" data-c="{id}"><div class="awn"><i></i><b></b></div>'
            '<div class="wrap"><header><h2>{n}</h2><p>{c}</p><div class="arrows"><button type="button" aria-label="เลื่อนกลับ">‹</button><button type="button" aria-label="เลื่อนไป">›</button></div></header>'
            '<div class="shelf{two}" tabindex="0" role="group" aria-label="ของในแผง{n}">{g}</div></div></section>').format(
        id=s['id'], n=html.escape(s['name']), c=note, x=extra, two=' two' if len(goods) > 6 else '', g=''.join(goods))


def say(text):
    """The order as a sentence with blanks to fill in."""
    out, last, k = [], 0, 0
    for m in BLANK.finditer(text):
        out.append(['t', text[last:m.start()]]); out.append(['b', m[1], m[2]]); last = m.end()
    out.append(['t', text[last:]])
    return [x for x in out if x[0] == 'b' or x[1]]


def render():
    shown, code = re.split('(?=<script)', (HERE / 'page.html').read_text('utf-8'), maxsplit=1)
    page = shown.replace(' ๆ', '\u00a0ๆ') + code  # never at the start of a line
    data = {i['id']: dict(name=i['name'], get=i['get'], say=say(i['say']), facts=i.get('facts'), sample=markdown(sample(i['id'])), stall=s['id']) for s in DATA['stalls'] for i in s['items']}
    put = {
        'SETS': stall(dict(id='sets', name='เซ็ตเมนู'), [tray(s) for s in DATA['sets']], 'ทำต่อกันจนจบ', 'sets'),
        'STALLS': ''.join(stall(s, [card(i) for i in s['items']], '%d อย่าง' % len(s['items'])) for s in DATA['stalls']),
        'JUMP': ''.join('<a href="#s-%s" data-c="%s"><i></i>%s</a>' % (i, i, html.escape(n)) for i, n in [(s['id'], s['name']) for s in DATA['stalls']] + [('sets', 'เซ็ตเมนู')]),
        'MADE': stall(dict(id='made', name='ของจริง'), [piece(m) for m in DATA['made']], 'Claude ทำจากคำสั่งเดียว กดเปิดเล่นได้', 'made'),
        'ONCE': html.escape(DATA['once']),
        'VS': versus(),
        'WHY': '<div class="why">%s</div>' % ''.join('<div><p class="big">%s</p><p>%s</p></div>' % (html.escape(a), inline(b)) for a, b in DATA['why']) if DATA['why'] else '',
        'DATA': json.dumps(dict(tail=DATA['tail'], steps=DATA['steps'], hush='|'.join(HUSH).encode('ascii', 'backslashreplace').decode(), season=DATA['season'], lost=DATA['lost'], made=DATA['made'], items=data, sets={i: dict(name=s['name'], say=say(s['say']), steps=s['steps'], sample=[markdown(x) for x in chat(i)]) for i, s in SETS.items()}), ensure_ascii=False).replace('</', '<\\/'),
    }
    page = re.sub(r'\{\{([A-Z]+)\}\}', lambda m: put[m[1]], page)
    if WORDS: page = page.replace('\u00a0ๆ', ' ๆ')
    for th in sorted(WORDS, key=len, reverse=True): page = page.replace(th, WORDS[th])
    return page


def main():
    page = render()
    (DOCS / PAGE).write_text(page, 'utf-8')
    print('docs/' + PAGE, len(page.encode()) // 1024, 'KB ·', len(ITEMS), 'งาน · ตัวอย่างจริง', sum(bool(sample(i)) for i in ITEMS))
    if not WORDS: subprocess.run([sys.executable, __file__], env=dict(os.environ, MARKET='en'), check=True)


if __name__ == '__main__':
    main()
