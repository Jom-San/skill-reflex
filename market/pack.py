"""The words a visitor copies from the market page: their own order, checked facts if the job has any, and one line about who is asking.

The Thai market lives in this folder. MARKET=en reads the English one in en/, where words.json holds the words of the page itself."""
import json, os, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent / os.environ.get('MARKET', '')
DATA = json.loads((HERE / 'items.json').read_text('utf-8'))
ITEMS = {i['id']: i for s in DATA['stalls'] for i in s['items']}
SETS = {s['id']: s for s in DATA['sets']}
BLANK = re.compile(r'\{([^{}|]*)\|([^{}]*)\}')
WORDS = json.loads((HERE / 'words.json').read_text('utf-8')) if (HERE / 'words.json').exists() else {}


def t(s):
    return WORDS.get(s, s)


def example(item):
    """The order with its sample words filled in."""
    return re.sub(r' +(?=[ .,?!:;])', '', BLANK.sub(lambda m: ' ' + m[2] + ' ' if '\n' not in m[2] else m[2], item['say'])).replace(' \n', '\n').strip()


def fact(f):
    return f['title'] + t(' ตรวจเมื่อ ') + f['on'] + '\n' + '\n'.join('- ' + x for x in f['lines']) + '\n' + t('ที่มา ') + ' '.join(u for _, u in f['src'])


def pack(order, ids=(), steps=False):
    """`steps`: a set, one job after another in the same chat."""
    plan = [t('ทำตามลำดับนี้') + '\n' + '\n'.join('%d. %s' % (n, ITEMS[i]['name']) for n, i in enumerate(ids, 1)) + '\n' + DATA['steps']] if steps else []
    return '\n\n'.join([order.strip()] + plan + [fact(ITEMS[i]['facts']) for i in ids if ITEMS[i].get('facts')] + [DATA['tail']])
