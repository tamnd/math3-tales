"""The four pictures of the workshop of F1 Chapter 2: the table of Thursday, jars and lids, the duel of the fingers, and the odd numbers behind the lantern."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import DOORS, HAND, JARS, KEYS, LIDS, PAIRS, RULES, THURSDAY

TEXT = {
    'en': dict(
        door='door', key='key', a='Paper A: each door has a key', b='Paper B: one key for all doors', yes='true', no='false', dots='13 dots',
        fits='the lid fits', covers='the lid covers', jar='jar', lid='lid', alice='Alice shows', oliver='Oliver shows', rules=('together there are five', 'the product is 0'), full='full row', each='a mark in each column',
        even='even', beyond='and these?', more='without an end',
        titles=['The table of Thursday evening with 13 dots. Paper A is true and paper B is false',
                'Two tables of three lids and three jars. On the left only the diagonal is marked. On the right the lid of 9 cm covers all three jars',
                'Two tables of six by six hands. On the left the marks run along a slanted line. On the right the first row and the first column are full',
                'A lantern lights four pairs of odd numbers with even sums. To the right the row goes on into the dark with question marks']),
    'vi': dict(
        door='cửa', key='chìa', a='Tờ A: cửa nào cũng có chìa', b='Tờ B: một chìa cho mọi cửa', yes='đúng', no='sai', dots='13 dấu',
        fits='nắp vặn vừa', covers='nắp che hết miệng', jar='lọ', lid='nắp', alice='Alice giơ', oliver='Oliver giơ', rules=('cộng lại được năm', 'tích bằng 0'), full='hàng đầy', each='cột nào cũng có dấu',
        even='chẵn', beyond='còn những cặp này?', more='đi mãi không hết',
        titles=['Bảng tối thứ Năm có 13 dấu. Tờ A đúng, tờ B sai',
                'Hai bảng gồm ba nắp và ba lọ. Bên trái chỉ có dấu trên đường chéo. Bên phải cái nắp rộng 9 cm che hết miệng cả ba lọ',
                'Hai bảng sáu nhân sáu cách giơ tay. Bên trái các dấu nằm trên một đường xiên. Bên phải hàng đầu và cột đầu đều đầy',
                'Ngọn đèn rọi vào bốn cặp số lẻ có tổng chẵn. Về bên phải dãy ấy đi vào chỗ tối với những dấu hỏi']),
}


def two(t):
    s, u = Sheet(480, 420), 58
    s.text(236, 24, t['door'], size=15)
    s.text(30, 58, t['key'], size=15)
    for c, d in enumerate(DOORS):
        s.text(90 + (c + .5) * u, 50, d, bold=True)
    for r, k in enumerate(KEYS):
        s.text(66, 60 + (r + .5) * u + 6, k, bold=True)
        for c, d in enumerate(DOORS):
            s.rect(90 + c * u, 60 + r * u, u, u, '#fff', GREY, 1.4)
            if d in THURSDAY[k]:
                s.dot(90 + (c + .5) * u, 60 + (r + .5) * u, BLUE, 14)
    s.text(424, 210, t['dots'].split()[0], bold=True, size=24)
    s.text(424, 234, t['dots'].split()[1], size=15)
    s.text(90, 380, t['a'], at='start')
    s.text(380, 380, t['yes'], ORANGE, bold=True)
    s.text(90, 406, t['b'], at='start')
    s.text(380, 406, t['no'], ORANGE, bold=True)
    return s


def jars(t):
    s, u = Sheet(700, 372), 62
    for i, (title, p) in enumerate(((t['fits'], lambda j, d: j == d), (t['covers'], lambda j, d: d >= j))):
        x0 = 120 + i * 340
        s.text(x0 + 93, 26, title, bold=True)
        for c, j in enumerate(JARS):
            x, w = x0 + (c + .5) * u, j * 5
            s.path(f'M{x - w / 2} 62v5q-5 4 -5 9v26h{w + 10}v-26q0 -5 -5 -9v-5z', fill='#e6eef6', stroke=INK, width=1.8)
            s.text(x, 96, j, bold=True, size=15)
        for r, d in enumerate(LIDS):
            y = 122 + r * u
            s.rect(x0 - 48 - d * 2.7, y + 22, d * 5.4, 16, '#c79a2b', INK, 1.6, r=3)
            s.text(x0 - 48, y + 56, d, bold=True, size=15)
            full = all(p(j, d) for j in JARS)
            for c, j in enumerate(JARS):
                s.rect(x0 + c * u, y, u, u, '#fbdcc0' if full else '#fff', GREY, 1.4)
                if p(j, d):
                    s.dot(x0 + (c + .5) * u, y + u / 2, ORANGE if full else BLUE, 13)
        s.text(x0 - 48, 92, t['jar'], size=14)
        s.text(x0 - 48, 132, t['lid'], size=14)
        s.text(x0 + 93, 342, t['full'] if i else t['each'], ORANGE if i else BLUE, bold=True, size=15)
    s.line(360, 20, 360, 350, '#dddddd', 1.6)
    return s


def fingers(t):
    s, u = Sheet(700, 354), 40
    for i, rule in enumerate(('five', 'zero')):
        x0 = 100 + i * 340
        s.text(x0 + 120, 24, t['rules'][i], bold=True)
        s.text(x0 + 120, 48, t['alice'], size=14)
        s.text(x0 - 54, 194, t['oliver'].split()[0], size=14, at='middle')
        s.text(x0 - 54, 212, t['oliver'].split()[1], size=14, at='middle')
        for a in HAND:
            s.text(x0 + (a + .5) * u, 70, a, bold=True, size=15)
            y = 78 + a * u
            s.text(x0 - 14, y + u / 2 + 5, a, bold=True, size=15)
            full = all(RULES[rule](q, a) for q in HAND)
            for q in HAND:
                s.rect(x0 + q * u, y, u, u, '#fbdcc0' if full else '#fff', GREY, 1.2)
                if RULES[rule](q, a):
                    s.dot(x0 + (q + .5) * u, y + u / 2, ORANGE if full else BLUE, 9)
        s.text(x0 + 120, 342, t['full'] if i else t['each'], ORANGE if i else BLUE, bold=True, size=15)
    return s


def lantern(t):
    s = Sheet(700, 262)
    s.poly([(64, 58), (14, 224), (640, 224)], '#fdf0c4', None)
    s.ring(64, 22, 12, colour=INK, width=2.5, dash='')
    s.path('M46 38l18 -12l18 12z', fill='#6f7680', stroke=INK, width=2)
    s.rect(48, 38, 32, 40, '#fff6cf', INK, 2)
    s.path('M64 46q10 12 0 24q-10 -12 0 -24z', fill=ORANGE)
    s.rect(43, 78, 42, 8, '#6f7680', INK, 2)
    s.line(10, 226, 690, 226, INK, 3)
    for i, (a, b) in enumerate(PAIRS):
        x = 72 + i * 100
        s.rect(x - 46, 158, 92, 60, '#fff', INK, 1.8, r=4)
        s.text(x, 182, f'{a} + {b} = {a + b}', bold=True, size=14)
        s.text(x, 206, t['even'], BLUE, size=14)
    for i in range(3):
        x = 474 + i * 86
        s.rect(x - 38, 158, 76, 60, '#c9cdd3', GREY, 1.8, r=4)
        s.text(x, 197, '?', bold=True, size=24)
    s.text(560, 134, t['beyond'], ORANGE, bold=True)
    s.arrow(470, 246, 688, 246, GREY, 2.5)
    s.text(460, 250, t['more'], at='end', size=14)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((two, jars, fingers, lantern), t['titles'], strict=True), 1):
        picture(t).save(f'{n:02d}', lang, title)


both(draw, TEXT)
