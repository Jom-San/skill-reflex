"""The words a visitor copies from the market page: their own order, checked facts if the job has any, and one line about who is asking."""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
DATA = json.loads((HERE / 'items.json').read_text('utf-8'))
ITEMS = {i['id']: i for s in DATA['stalls'] for i in s['items']}
SETS = {s['id']: s for s in DATA['sets']}
BLANK = re.compile(r'\{([^{}|]*)\|([^{}]*)\}')


def example(item):
    """The order with its sample words filled in."""
    return re.sub(r' +', ' ', BLANK.sub(lambda m: ' ' + m[2] + ' ' if '\n' not in m[2] else m[2], item['say'])).replace(' \n', '\n').strip()


def fact(f):
    return f['title'] + ' ตรวจเมื่อ ' + f['on'] + '\n' + '\n'.join('- ' + x for x in f['lines']) + '\nที่มา ' + ' '.join(u for _, u in f['src'])


def pack(order, ids=(), steps=False):
    """`steps`: a set, one job after another in the same chat."""
    plan = ['ทำตามลำดับนี้\n' + '\n'.join('%d. %s' % (n, ITEMS[i]['name']) for n, i in enumerate(ids, 1)) + '\n' + DATA['steps']] if steps else []
    return '\n\n'.join([order.strip()] + plan + [fact(ITEMS[i]['facts']) for i in ids if ITEMS[i].get('facts')] + [DATA['tail']])
