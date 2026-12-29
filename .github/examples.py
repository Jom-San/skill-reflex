"""Name the guides in the examples on docs/index.html from the bundled list. Run after `skill_reflex.py catalog`, which changes that list."""
import json, os, re, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ['SKILL_REFLEX_HOME'] = tempfile.mkdtemp()
sys.path.insert(0, str(ROOT))
import skill_reflex as sr

sr.save('index.json', sr.starter())
page = ROOT / 'docs/index.html'
html = page.read_text('utf-8')


def names(text):
    return re.findall(r'^- ([^: \n]+)', sr.hint(text, learn=False), re.M)


def pairs(text):
    groups = sr.topics(text)[0]
    ranked = list(zip(groups, sr.rank(groups)))
    return [[n, next((g for g, r in ranked if n in [x[1]['name'] for x in r[:3]]), '')] for n in names(text)]


def put(start, value):
    global html
    html, n = re.subn('^' + re.escape(start) + '.*$', lambda m: start + json.dumps(value, ensure_ascii=False), html, flags=re.M)
    if n != 1: raise SystemExit('docs/index.html: %d lines start with %r' % (n, start))


tasks = [names(q) for q in re.findall(r"^  \['[^']*','([^']+)', \[", html, re.M)]
if [len(t) for t in tasks] != [3] * 9: raise SystemExit('each example needs three guides: %s' % tasks)
put('const workflowGuides = ', {lang: tasks[i * 3:i * 3 + 3] for i, lang in enumerate(('en', 'th', 'zh'))})
for start in ('const runs = ', 'runs.zh = '):
    old = json.loads(html.split('\n' + start)[1].split('\n')[0])
    new = lambda rows: [[q, pairs(q)] for q, _ in rows]
    put(start, {lang: new(rows) for lang, rows in old.items()} if isinstance(old, dict) else new(old))
first = iter(tasks[0])
html = re.sub(r'(?s)<ol id="stages">.*?</ol>', lambda m: re.sub(r'<code>[^<]*</code>', lambda c: '<code>%s</code>' % next(first), m[0]), html)
page.write_text(html, 'utf-8')
