"""The numbers of the workshop of S4 Chapter 2. play.js has the same ROUNDS, and it reads them in the same words."""
from itertools import combinations

ROUNDS = [18020350, 70015, 806000, 2000090, 45600700, 10000000, 300040005]
STRIP = '12030456'                                          # the strip under the cat, which covers the first two digits. The play does not show it
GAME = (('87 204', ' 87420'), (4, 7, 0, 8, 2))              # the sheets of Alice and of Oliver with one free field, and the cards so far
SAID = 30004020                                             # the number for the paper strip
WRONG_FOLDS = dict(A=('123', '456', '7'), B=('1', '234', '567'), C=('12', '345', '67'))
BUTTONS = (0, 1, 0, 0, 1, 0, 1)                             # 100 101 on the board with seven fields
SEVENS = (7000707, 707007, 7007007)
CRATES = (99899, 103000, 80999)
COVERED, OTHER = '45 210', 456999
LABELS = ('120000', '1 wan 2000', '12000', '12 wan')            # the pictures draw the sign for the word wan
SNIP = '507294'

ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = '- - twenty thirty forty fifty sixty seventy eighty ninety'.split()
CHU = 'không một hai ba bốn năm sáu bảy tám chín'.split()


def groups(n, size=3):
    """The groups of a number as strings, from the left."""
    digits = str(n)
    first = len(digits) % size
    return ([digits[:first]] if first else []) + [digits[i:i + size] for i in range(first, len(digits), size)]


def small_en(n):
    """A number from 1 to 999 in English."""
    rest = n % 100
    low = ONES[rest] if rest < 20 else TENS[rest // 10] + ('-' + ONES[rest % 10] if rest % 10 else '')
    return low if n < 100 else ONES[n // 100] + ' hundred' + (' and ' + low if rest else '')


def english(n):
    parts = [(int(g), name) for g, name in zip(groups(n), (' million', ' thousand', '')[-len(groups(n)):], strict=True)]
    said = [(v, small_en(v) + name) for v, name in parts if v]
    return ''.join(('' if i == 0 else ' and ' if i == len(said) - 1 and parts[-1][0] and v < 100 else ', ') + words for i, (v, words) in enumerate(said))


def small_vi(n, full):
    """A number from 1 to 999 in Vietnamese. full: with its empty hundreds, as in every group behind the first one."""
    h, t, u = n // 100, n // 10 % 10, n % 10
    out = [CHU[h], 'trăm'] if h or full else []
    if t > 1:
        out += [CHU[t], 'mươi']
    elif t == 1:
        out += ['mười']
    elif u and out:
        out += ['linh']
    if u:
        out += ['mốt' if u == 1 and t > 1 else 'tư' if u == 4 and t > 1 else 'lăm' if u == 5 and t else CHU[u]]
    return ' '.join(out)


def vietnamese(n):
    parts = [int(g) for g in groups(n)]
    names, out = ('triệu', 'nghìn', '')[-len(parts):], []
    for i, (v, name) in enumerate(zip(parts, names, strict=True)):
        if v:
            out.append(f'{small_vi(v, i > 0)} {name}'.strip())
        elif name and any(parts[i + 1:]):
            out.append(f'không {name}')
    return ' '.join(out)


def by_four(n, lang='en'):
    """The number with the names of the Chinese signs at its folds."""
    g = groups(n, 4)
    return ' '.join(f'{a} {b}'.strip() for a, b in zip(g, (('yi', 'wan', '') if lang == 'en' else ('ức', 'vạn', ''))[-len(g):], strict=True))


if __name__ == '__main__':
    assert [english(n) for n in ROUNDS] == [
        'eighteen million, twenty thousand, three hundred and fifty', 'seventy thousand and fifteen', 'eight hundred and six thousand',
        'two million and ninety',
        'forty-five million, six hundred thousand, seven hundred', 'ten million', 'three hundred million, forty thousand and five']
    assert [vietnamese(n) for n in ROUNDS] == [
        'mười tám triệu không trăm hai mươi nghìn ba trăm năm mươi', 'bảy mươi nghìn không trăm mười lăm', 'tám trăm linh sáu nghìn',
        'hai triệu không nghìn không trăm chín mươi',
        'bốn mươi lăm triệu sáu trăm nghìn bảy trăm', 'mười triệu', 'ba trăm triệu không trăm bốn mươi nghìn không trăm linh năm']
    assert [by_four(n) for n in ROUNDS] == [
        '1802 wan 0350', '7 wan 0015', '80 wan 6000', '200 wan 0090', '4560 wan 0700', '1000 wan 0000', '3 yi 0004 wan 0005']
    assert by_four(ROUNDS[6], 'vi') == '3 ức 0004 vạn 0005'
    assert english(int(STRIP)) == 'twelve million, thirty thousand, four hundred and fifty-six'
    assert vietnamese(int(STRIP)).endswith('triệu không trăm ba mươi nghìn bốn trăm năm mươi sáu')
    # the numbers of the tales, read by the same two functions
    assert english(5000207) == 'five million, two hundred and seven' and vietnamese(5000207) == 'năm triệu không nghìn hai trăm linh bảy'
    assert english(2405016) == 'two million, four hundred and five thousand and sixteen' and vietnamese(64012) == 'sáu mươi tư nghìn không trăm mười hai'
    assert english(3040500) == 'three million, forty thousand, five hundred' and vietnamese(3040500) == 'ba triệu không trăm bốn mươi nghìn năm trăm'
    # the game: which of the cards that are left gives Oliver the point
    (alice, oliver), seen = GAME
    for sheet in (alice, oliver):
        assert sorted(sheet.replace(' ', '')) == sorted(map(str, seen))
    left = [d for d in range(10) if d not in seen]
    assert left == [1, 3, 5, 6, 9]
    assert [d for d in left if int(oliver.replace(' ', str(d))) > int(alice.replace(' ', str(d)))] == [9]
    assert int(oliver.replace(' ', '9')) == 987420 and int(alice.replace(' ', '9')) == 879204
    # the strip of paper
    assert groups(SAID) == ['30', '004', '020'] and english(SAID) == 'thirty million, four thousand and twenty'
    assert vietnamese(SAID) == 'ba mươi triệu không trăm linh bốn nghìn không trăm hai mươi'
    # the puzzles
    assert [k for k, v in WRONG_FOLDS.items() if list(v) == groups(1234567)] == ['B']
    assert english(1234567) == 'one million, two hundred and thirty-four thousand, five hundred and sixty-seven'
    worth = sum(b * 10 ** i for i, b in enumerate(reversed(BUTTONS)))
    pushed = {i: worth + 9 * 10 ** i for i, b in enumerate(reversed(BUTTONS)) if b}
    assert worth == 100101 and pushed == {0: 100110, 2: 101001, 5: 1000101}
    assert [english(n) for n in SEVENS] == [
        'seven million, seven hundred and seven', 'seven hundred and seven thousand and seven', 'seven million, seven thousand and seven']
    assert vietnamese(SEVENS[2]) == 'bảy triệu không trăm linh bảy nghìn không trăm linh bảy'
    assert sorted(CRATES) == [80999, 99899, 103000]
    assert [d for d in range(10) if int(COVERED.replace(' ', str(d))) > OTHER] == [7, 8, 9]
    value = {t: int(t.split(' wan')[0]) * 10000 + int(t.split(' wan')[1] or 0) if 'wan' in t else int(t) for t in LABELS}
    assert value['12 wan'] == value['120000'] == 120000 and value['1 wan 2000'] == value['12000'] == 12000
    rest = {int(''.join(c)) for c in combinations(SNIP, 4)}
    assert max(rest) == 7294 and int(SNIP.replace('0', '').replace('2', '')) == 5794 < 7294
    print('S4 2.6: the numbers are right')
