"""The eight pictures of D1 12.2: the bench, the stairs of full groups, the two cases of the proof, and the rota."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import MONDAY, ROTA, SHORT, STAIRS, STEPS, TUESDAY

WHO = dict(smith=('oliver', dict(coat='#5a5148', hair='#2b2b2b')), gardener=('alice', dict(coat='#4f7a4a', hair='#8a5a2b')), sailor=('oliver', dict(coat='#2c4a75', hair='#c08a3e')))
TEXT = {
    'en': dict(
        names=dict(baker='baker', smith='smith', fiddler='fiddler', gardener='gardener', sailor='sailor', lamps='lamps', soup='soup', flags='flags', chairs='chairs', gate='gate'),
        people='people', jobs='jobs', rest='a shorter list', full='the full group', five='its five jobs', others='the others', left='the jobs that are left',
        gone='gone', eight='8 people', seven='7 jobs', evening='evening',
        road=[('A short bench', 'three people, two jobs'), ('All groups', 'also those in the middle'), ('One to spare', 'give a job away'),
              ('Exactly full', 'serve this group first'), ('Hall', 'no other obstacle'), ('Equal ribbons', 'no need to check')],
        titles=['Three people on a bench. Their ribbons go to two cards, lamps and flags',
                'Five people and five jobs in a new order. The thick pairs lie side by side, and the other ribbons go upwards',
                'Four people in a ring with four jobs. The first person and the first job are struck out, and three people with three jobs remain',
                'Above a box with five people and a box with their five jobs, below the others and the jobs that are left',
                'Five people and three people together know the five jobs that are gone and two more, so eight people know seven jobs',
                'Five people and five jobs with fifteen ribbons. The six ribbons of two people are thick and end at four jobs',
                'A table with five rows for the evenings. Three rows are written, and two are still empty',
                'Six steps: a short bench, all groups, one to spare, exactly full, the theorem of Hall, equal ribbons']),
    'vi': dict(
        names=dict(baker='thợ bánh', smith='thợ rèn', fiddler='nhạc công', gardener='làm vườn', sailor='thủy thủ', lamps='đèn', soup='súp', flags='cờ', chairs='ghế', gate='cổng'),
        people='người', jobs='việc', rest='danh sách ngắn hơn', full='nhóm vừa khít', five='năm việc của nhóm', others='những người khác', left='những việc còn lại',
        gone='đã hết', eight='8 người', seven='7 việc', evening='tối',
        road=[('Ghế băng ngắn', 'ba người, hai việc'), ('Xem mọi nhóm', 'cả những nhóm ở giữa'), ('Dư một việc', 'cho đi cũng không sao'),
              ('Vừa khít', 'chia cho nhóm này trước'), ('Định lý Hall', 'không còn trở ngại khác'), ('Số dải đều nhau', 'khỏi phải xem')],
        titles=['Ba người trên ghế băng. Ruy băng của họ đi tới hai tấm thẻ, đèn và cờ',
                'Năm người và năm việc theo thứ tự mới. Các cặp nét đậm nằm ngang nhau, những dải khác đi lên trên',
                'Bốn người thành vòng với bốn việc. Người đầu và việc đầu bị gạch, còn lại ba người với ba việc',
                'Phía trên là khung năm người và khung năm việc của họ, phía dưới là những người khác và những việc còn lại',
                'Năm người và ba người gộp lại biết năm việc đã hết và thêm hai việc, vậy tám người biết bảy việc',
                'Năm người và năm việc với mười lăm dải ruy băng. Sáu dải của hai người nét đậm, dẫn tới bốn việc',
                'Bảng có năm hàng cho năm buổi tối. Ba hàng đã viết, hai hàng còn trống',
                'Sáu bước: ghế băng ngắn, xem mọi nhóm, dư một việc, vừa khít, định lý Hall, số dải đều nhau']),
}
THIN = '#a9a9a9'


def dot(s, x, y, word='', side='end', colour=None, size=17, bold=False):
    s.add(f'<circle cx="{x}" cy="{y}" r="8.5" fill="{colour or "#fff"}" stroke="{colour or INK}" stroke-width="2"/>')
    if word:
        s.text(x + (-18 if side == 'end' else 18), y + 6, word, at=side, size=size, bold=bold)


def bench(t, num):
    s, spots, cards = Sheet(700, 300), dict(zip(SHORT, (190, 350, 510), strict=True)), dict(lamps=250, flags=450)
    for p, x in spots.items():
        for j in sorted(MONDAY[p]):
            s.line(x, 138 if p == 'gardener' else 120, cards[j], 60, THIN, 2)
    for j, x in cards.items():
        s.rect(x - 48, 20, 96, 40, SAND, INK, r=5)
        s.text(x, 46, t['names'][j], bold=True)
    s.rect(130, 214, 440, 12, SAND, INK, 1.5, r=4)
    for x in (145, 545):
        s.rect(x, 226, 10, 40, SAND, INK, 1.5, r=2)
    for p, x in spots.items():
        s.add(person(WHO[p], x, 262, 1.1, 1 if x < 400 else -1, None))
        s.text(x, 292, t['names'][p])
    return s


def stairs(t, num):
    s, y = Sheet(700, 300), [36 + 56 * i for i in range(5)]
    for i in range(5):
        s.rect(100 - 14 * i, 14, 500 + 28 * i, 46 + 56 * i, None, '#cfc6b4', 1.6, r=8)
    for i, p in enumerate(STAIRS):
        for j in sorted(TUESDAY[p]):
            k = STEPS.index(j)
            assert k <= i
            s.line(250, y[i], 450, y[k], BLUE if k == i else THIN, 6 if k == i else 1.8)
    for i, (p, j) in enumerate(zip(STAIRS, STEPS, strict=True)):
        dot(s, 250, y[i], t['names'][p], 'end', BLUE)
        dot(s, 450, y[i], t['names'][j], 'start', BLUE)
    return s


def spare(t, num):
    s, y = Sheet(700, 270), [34 + 58 * i for i in range(4)]
    s.rect(180, y[1] - 28, 340, 174, SAND, None, r=10)
    for i in range(4):
        for k in (i, (i + 1) % 4):
            out = i == 0 or k == 0
            thick = (i, k) == (0, 0)
            s.line(250, y[i], 450, y[k], BLUE if thick else THIN, 6 if thick else 1.8, dash='5 5' if out and not thick else None)
    for i in range(4):
        dot(s, 250, y[i], str(i + 1), 'end', BLUE if i == 0 else None, bold=True)
        dot(s, 450, y[i], 'ABCD'[i], 'start', BLUE if i == 0 else None, bold=True)
    s.text(166, y[0] + 6, t['people'], at='end', size=15)
    s.text(534, y[0] + 6, t['jobs'], at='start', size=15)
    s.text(350, 262, t['rest'], size=15)
    return s


def boxes(t, num):
    s = Sheet(700, 270)
    for x, y, n, word, sand in ((90, 34, 5, t['full'], True), (410, 34, 5, t['five'], True), (90, 166, 4, t['others'], False), (410, 166, 5, t['left'], False)):
        s.rect(x, y, 200, 62, SAND if sand else '#fff', INK if sand else GREY, r=10)
        for i in range(n):
            s.dot(x + 100 + (i - (n - 1) / 2) * 34, y + 31, BLUE if sand else GREY, 8)
        s.text(x + 100, y - 10 if y < 100 else y + 86, word, bold=sand)
    s.line(290, 65, 410, 65, BLUE, 6)
    s.line(290, 185, 410, 90, THIN, 2, dash='5 5')
    s.line(290, 198, 410, 198, THIN, 2)
    return s


def eight(t, num):
    s = Sheet(700, 270)
    s.rect(80, 40, 220, 186, None, ORANGE, 2.5, r=12)
    s.rect(400, 40, 220, 186, None, ORANGE, 2.5, r=12)
    for x, n, y, sand in ((90, 5, 52, True), (410, 5, 52, True), (90, 3, 142, False), (410, 2, 142, False)):
        s.rect(x, y, 200, 74, SAND if sand else '#fff', GREY, r=10)
        for i in range(n):
            s.dot(x + 100 + (i - (n - 1) / 2) * 34, y + (37 if x < 400 or not sand else 26), BLUE if sand else INK, 8)
        if sand and x > 400:
            s.text(x + 100, y + 62, t['gone'], size=15)
    s.line(290, 89, 410, 89, THIN, 2)
    s.line(290, 168, 410, 108, THIN, 2)
    s.line(290, 182, 410, 182, THIN, 2)
    s.text(190, 26, t['eight'], bold=True)
    s.text(510, 26, t['seven'], bold=True)
    return s


def regular(t, num):
    s, y = Sheet(700, 310), [32 + 60 * i for i in range(5)]
    people = ['baker', 'smith', 'fiddler', 'gardener', 'sailor']
    jobs = ['lamps', 'soup', 'flags', 'chairs', 'gate']
    ribbons = [(i, k) for i in range(5) for k in range(5) if all(row[i] != str(k + 1) for row in ROTA[:2])]
    assert len(ribbons) == 15 and all(sum(k == j for _, k in ribbons) == 3 for j in range(5))
    for i, k in ribbons:
        s.line(230, y[i], 470, y[k], BLUE if i < 2 else THIN, 3.5 if i < 2 else 1.6)
    for i in range(5):
        dot(s, 230, y[i], t['names'][people[i]], 'end', BLUE if i < 2 else None)
        dot(s, 470, y[i], t['names'][jobs[i]], 'start', BLUE if any(k == i for a, k in ribbons if a < 2) else None)
    return s


def rota(t, num):
    s = Sheet(700, 270)
    jobs, people = ['lamps', 'soup', 'flags', 'chairs', 'gate'], ['baker', 'smith', 'fiddler', 'gardener', 'sailor']
    for i, p in enumerate(people):
        s.text(150 + 90 * i + 41, 26, t['names'][p], size=15)
    for r in range(5):
        s.text(136, 62 + 46 * r, f'{t["evening"]} {r + 1}', at='end', size=15)
        for i in range(5):
            if r < 3:
                s.cell(150 + 90 * i, 38 + 46 * r, 82, 38, t['names'][jobs[int(ROTA[r][i]) - 1]], fill=ORANGE if r == 2 else BLUE, opacity=.22 if r == 2 else .13)
            else:
                s.rect(150 + 90 * i, 38 + 46 * r, 82, 38, '#fff', '#bbb', 1.5, r=4)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((bench, stairs, spare, boxes, eight, regular, rota, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
