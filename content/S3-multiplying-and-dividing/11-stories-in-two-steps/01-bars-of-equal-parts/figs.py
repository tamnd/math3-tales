"""The pictures of S3 11.1. The strip is the order: 32 eggs, and 18 on the sheet is one egg."""
import runpy
from pathlib import Path

import kit
from market import INK, basket, brace, cloth, hall, strip, table
from sheet import Sheet, both

P = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'post.py'))
NOTE, RED, calm, customer, doubt, rufus, scissors = (P[n] for n in 'NOTE RED calm customer doubt rufus scissors'.split())
WHOLE, PEOPLE, UNIT = 32, 4, 18
PART = WHOLE // PEOPLE
RIBBON = ('red', 'blue', 'yellow', 'green', 'purple')
TEXT = {
    'en': dict(order=('32 eggs. In equal parts, please,', 'one part for each of us.'), t1='Four customers stand at the counter with one strip of paper. On it stands: 32 eggs. In equal parts, please, one part for each of us. Rufus, Oliver and Alice stand behind it.',
               t2='The strip with four cuts, and scissors at each of them', t3='Five baskets with a piece of paper on each, and four customers. Rufus stands at the last basket.',
               t4='The strip before the first cut, after one cut and after two cuts. At three cuts there is a question mark.', t5='The strip is folded in the middle, and once more in the middle. Then it lies open again.',
               t6='The strip with four parts of 8, together 32, and under each part a basket with 8 eggs', t7='Three equally long strips of paper: one with scissors beside it, one with 20 on it, and one more with scissors'),
    'vi': dict(order=('32 quả trứng. Xin chia thành các phần', 'bằng nhau, mỗi người một phần.'), t1='Bốn người khách đứng trước quầy với một dải giấy ghi: 32 quả trứng. Xin chia thành các phần bằng nhau, mỗi người một phần. Chú Rufus, Oliver và Alice đứng sau quầy.',
               t2='Dải giấy có bốn nhát cắt, ở mỗi nhát có một cái kéo', t3='Năm cái giỏ, trên mỗi giỏ có một khúc giấy, và bốn người khách. Chú Rufus đứng cạnh cái giỏ cuối cùng.',
               t4='Dải giấy khi chưa cắt, sau một nhát và sau hai nhát. Ở ba nhát có dấu hỏi.', t5='Dải giấy gập đôi, rồi gập đôi lần nữa. Sau đó dải giấy được mở ra.',
               t6='Dải giấy có bốn phần, mỗi phần 8, cả dải 32. Dưới mỗi phần là một giỏ có 8 quả trứng.', t7='Ba dải giấy dài bằng nhau: một dải có cái kéo bên cạnh, một dải ghi số 20, và một dải nữa cũng có cái kéo'),
}


def draw(lang, t, num):
    s = Sheet(700, 390)
    hall(s, 306)
    for n, x in ((1, 46), (2, 112), (3, 178), (4, 244)):
        s.add(customer(n, x, 346, 1.25, 1))
    s.add(rufus(360, 330, 1.35, -1, 10), kit.person('oliver', 470, 330, 1.35, -1), kit.person('alice', 580, 330, 1.35, -1))
    table(s, 480, 362, 390, 100)
    strip(s, 480 - WHOLE * 5.9, 276, [WHOLE], 11.8, 56)
    for i, words in enumerate(t['order']):
        s.text(480, 299 + 24 * i, words, size=19, bold=True)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 230)
    cloth(s)
    x = (700 - WHOLE * UNIT) / 2
    strip(s, x, 50, [WHOLE], UNIT, 60)
    for i in range(1, PEOPLE + 1):
        a = x + WHOLE * UNIT * i / (PEOPLE + 1)
        s.line(a, 42, a, 118, RED, 4)
        s.add(scissors(a, 122, .95))
    s.save('02', lang, t['t2'])

    s = Sheet(700, 400)
    hall(s, 290)
    for n, a in zip((1, 2, 3, 4), (70, 190, 310, 430), strict=True):
        s.add(calm(customer(n, a, 306, 1.25, 1)))
    s.add(doubt(rufus(634, 320, 1.35, -1, 28)))
    for i, r in enumerate(RIBBON):
        a = 70 + 120 * i
        s.add(basket(a, 378, r, 0, .8))
        strip(s, a - 32, 300, [WHOLE / 5], 10, 26)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 360)
    cloth(s)
    for i in range(4):
        y = 34 + i * 82
        s.text(60, y + 32, f'{i}', size=30, bold=True)
        s.add(scissors(108, y + 4, .5))
        if i < 3:
            strip(s, 160, y, [WHOLE / (i + 1)] * (i + 1), 14.5, 46, join='cut')
            s.text(676, y + 33, i + 1, size=30, bold=True)
        else:
            strip(s, 160, y, [WHOLE], 14.5, 46)
            s.text(676, y + 33, '?', size=32, bold=True)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 350)
    cloth(s)
    strip(s, x, 30, [WHOLE], UNIT)
    strip(s, x, 102, [WHOLE / 2], UNIT)
    s.path(f'M{x + 288} 102 q16 23 0 46', NOTE, INK, 2.4)
    s.line(x + 4, 142, x + 284, 142, INK, 1.4)
    strip(s, x, 174, [WHOLE / 4], UNIT)
    s.path(f'M{x + 144} 174 q20 23 0 46', NOTE, INK, 2.4)
    for d in (4, 8, 12):
        s.line(x + 4, 220 - d, x + 142, 220 - d, INK, 1.4)
    for y1, a in ((78, x + 300), (150, x + 170)):
        s.path(f'M{a + 84} {y1 - 6} C{a + 90} {y1 + 34} {a + 60} {y1 + 48} {a + 30} {y1 + 50}', stroke='#c2410c', width=4, opacity=0)
        s.arrow(a + 36, y1 + 50, a + 24, y1 + 50, '#c2410c', 4, head=15)
    s.arrow(x + 72, 232, x + 72, 262, '#c2410c', 4, head=15)
    strip(s, x, 272, [PART] * PEOPLE, UNIT, join='fold')
    s.save('05', lang, t['t5'])

    s = Sheet(700, 330)
    cloth(s)
    brace(s, x, x + WHOLE * UNIT, 66, str(WHOLE), size=30)
    at = strip(s, x, 76, [PART] * PEOPLE, UNIT, 54, [str(PART)] * PEOPLE)
    for i in range(1, PEOPLE + 1):
        s.add(basket(at(i)[1], 302, RIBBON[i - 1], PART, 1.18))
    s.save('06', lang, t['t6'])

    s = Sheet(700, 300)
    cloth(s)
    for i, words in enumerate(('', '20', '')):
        y = 30 + 84 * i
        s.text(60, y + 36, i + 1, size=28, bold=True)
        strip(s, 96, y, [20], 21, 50, [words])
        if not words:
            s.add(scissors(556, y + 30, .95, -62))
    s.save('07', lang, t['t7'])


if __name__ == '__main__':
    both(draw, TEXT)
