#!/usr/bin/env python3
"""Write static Thai and Chinese pages (docs/th.html and docs/zh.html) from docs/index.html.

    python3 market/langs.py
"""
from html.parser import HTMLParser
import html, json, pathlib, re, sys
sys.dont_write_bytecode = True

DOCS = pathlib.Path(__file__).resolve().parent.parent / 'docs'
BASE = 'https://jom-san.github.io/skill-reflex/'
PAGES = {'th': ('th', 'th.html'), 'zh': ('zh-Hans', 'zh.html')}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}
ESC = {'n': '\n', 'r': '\r', 't': '\t', 'b': '\b', 'f': '\f', '\\': '\\', "'": "'", '"': '"'}
LOADER = (
    "<script>\n"
    "fetch('./').then(r => { if (!r.ok) throw 0; return r.text() }).then(h => {\n"
    " const i = h.lastIndexOf('<script>'), j = h.indexOf('</scr' + 'ipt>', i + 8)\n"
    " if (i >= 0 && j > i) { const s = document.createElement('script'); s.textContent = h.slice(i + 8, j); document.body.append(s) }\n"
    "}).catch(() => {})\n"
    "</script>"
)


def unescape_js(s):
    return re.sub(
        r"\\(u[0-9a-fA-F]{4}|x[0-9a-fA-F]{2}|.)",
        lambda m: chr(int(m[1][1:], 16)) if m[1][0] in 'ux' else ESC.get(m[1], m[1]),
        s,
    )


def read_dict(script, name):
    body = script.split('const %s = {' % name, 1)[1].split('\n}', 1)[0]
    if name == 'zh':
        return json.loads('{' + body + '}')
    pat = re.compile(r'''(?:(\w+)|"(\w+)")\s*:\s*(?:'((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)")''')
    out = {}
    for m in pat.finditer(body):
        out[m[1] or m[2]] = unescape_js(m[3]) if m[3] is not None else json.loads('"' + m[4] + '"')
    leftover = pat.sub('', body).replace(',', '').strip()
    if leftover:
        raise ValueError('unparsed %s dictionary tokens: %r' % (name, leftover))
    return out


def data_t_spans(src):
    starts = [0]
    for line in src.splitlines(True):
        starts.append(starts[-1] + len(line))

    class Finder(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=False)
            self.stack = []
            self.spans = []

        def pos(self):
            line, col = self.getpos()
            return starts[line - 1] + col

        def handle_starttag(self, tag, attrs):
            if tag in VOID:
                return
            attr_map = dict(attrs)
            if 'data-t' in attr_map:
                self.stack.append([attr_map['data-t'], tag, self.pos() + len(self.get_starttag_text()), 1])
            elif self.stack and tag == self.stack[-1][1]:
                self.stack[-1][3] += 1

        def handle_endtag(self, tag):
            if self.stack and tag == self.stack[-1][1]:
                self.stack[-1][3] -= 1
                if self.stack[-1][3] == 0:
                    key, _, start, _ = self.stack.pop()
                    self.spans.append((start, self.pos(), key))

    parser = Finder()
    parser.feed(src)
    parser.close()
    if parser.stack:
        raise ValueError('unclosed data-t tags: %r' % parser.stack)
    return parser.spans


def sub_once(text, pattern, replacement):
    out, count = re.subn(pattern, lambda _: replacement, text, count=1)
    if count != 1:
        raise ValueError('expected 1 match for %r, got %d' % (pattern, count))
    return out


def render(src, key):
    lang, filename = PAGES[key]
    url = BASE + filename
    scripts = list(re.finditer(r'<script>([\s\S]*?)</script>', src))
    if not scripts:
        raise ValueError('no inline script found')
    last = scripts[-1]
    words = read_dict(last.group(1), key)

    edits = [(s, e, '' if k == 'note' else words[k]) for s, e, k in data_t_spans(src)]
    edits.append((last.start(), last.end(), LOADER))
    stages = re.search(r'(?s)<ol id="stages">.*?</ol>', src)
    edits += [(stages.start() + m.start(1), stages.start() + m.end(1), '') for m in re.finditer(r'<code>([^<]*)</code>', stages[0])]  # the daily robot renames these, the script fills them
    out = src
    for s, e, rep in sorted(edits, key=lambda x: x[0], reverse=True):
        out = out[:s] + rep + out[e:]

    title = html.escape(words['title'], quote=False)
    title_attr = html.escape(words['title'], quote=True)
    desc_attr = html.escape(words['desc'], quote=True)
    out = sub_once(out, r'<html lang="en">', '<html lang="%s">' % lang)
    out = sub_once(out, r'<title>[^<]*</title>', '<title>%s</title>' % title)
    out = sub_once(out, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc_attr)
    out = sub_once(out, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url)
    out = sub_once(out, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url)
    out = sub_once(out, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % title_attr)
    out = sub_once(out, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % desc_attr)
    out = sub_once(out, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % title_attr)
    out = sub_once(out, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % desc_attr)
    out = sub_once(out, r'placeholder="[^"]*"', 'placeholder="%s"' % html.escape(words['askp'], quote=True))
    if key == 'th':
        out = sub_once(out, r'action="market-en.html"', 'action="market.html"')
    out = sub_once(out, r'<option lang="%s" value="%s">' % (lang, key), '<option lang="%s" value="%s" selected>' % (lang, key))
    return out


def main(out_dir=None):
    dest = pathlib.Path(out_dir) if out_dir else DOCS
    dest.mkdir(parents=True, exist_ok=True)
    src = (DOCS / 'index.html').read_text('utf-8')
    for key, (_, filename) in PAGES.items():
        (dest / filename).write_text(render(src, key), 'utf-8')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
