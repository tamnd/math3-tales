"""The seven pictures of P1 3.2, drawn from the two queues of the ferry and the tin with eight tickets."""
import runpy
from itertools import product
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CARDS, LAW

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-rv-random-variables') / 'sums.py'))
STORIES = ONE['STORIES']
LAMP, SACK = '#f5cf5b', '#c9a86a'
TEXT = {
    'en': dict(
        before='bags on the stories', shelf='the shelf', noon='Noon', evening='Evening', stories='eight stories', cards='eight cards of the baker', tin='the tin with eight tickets', read='rule: read the ticket',
        piece='more than 0.5 and at most 2.5: 6/8', x='noon', y='evening', same='equal: 20 of 64', people='passengers', empty='empty cushions', chance='chance', sum='together always 3',
        road=[('Stories', 'each has a weight'), ('Rule', 'count the people'), ('Distribution', 'sand on a shelf'), ('Tin', 'the shelf as tickets'), ('Rehearsal', 'draw and read')],
        titles=['Eight bags of sand move from eight story cards to the numbers 0, 1, 2 and 3 on a shelf', 'The shelf with 1, 3, 3 and 1 bags. A frame from 0.5 to 2.5 holds six bags',
                'On the left the stories of noon with their shelf, on the right the cards of the baker with the same shelf', 'A square of 64 cells, noon across and evening upwards. The cells with equal numbers are blue, 20 of them',
                'Four rows: 0 passengers and 3 empty cushions, 1 and 2, 2 and 1, 3 and 0, with their chances', 'The tin with eight tickets, and the shelf that comes from reading them',
                'Five steps: stories, rule, distribution, tin, rehearsal']),
    'vi': dict(
        before='túi cát trên các câu chuyện', shelf='chiếc kệ', noon='Buổi trưa', evening='Buổi tối', stories='tám câu chuyện', cards='tám lá bài của ông thợ bánh', tin='hộp có tám tờ vé', read='quy tắc: đọc số trên vé',
        piece='nhiều hơn 0,5 và không quá 2,5: 6/8', x='trưa', y='tối', same='bằng nhau: 20 trên 64 ô', people='hành khách', empty='đệm trống', chance='xác suất', sum='cộng lại luôn bằng 3',
        road=[('Câu chuyện', 'mỗi chuyện một túi cát'), ('Quy tắc', 'đếm hành khách'), ('Phân phối', 'cát nằm trên kệ'), ('Chiếc hộp', 'chiếc kệ thành vé'), ('Tập dượt', 'rút vé rồi đọc số')],
        titles=['Tám túi cát đi từ tám tấm thẻ câu chuyện tới các số 0, 1, 2 và 3 trên kệ', 'Chiếc kệ có 1, 3, 3 và 1 túi cát. Khung từ 0,5 đến 2,5 chứa sáu túi',
                'Bên trái là các câu chuyện buổi trưa và chiếc kệ, bên phải là các lá bài của ông thợ bánh và chiếc kệ giống hệt', 'Hình vuông 64 ô, trưa theo chiều ngang, tối theo chiều dọc. Các ô có hai số bằng nhau được tô xanh, có 20 ô',
                'Bốn dòng: 0 hành khách và 3 đệm trống, 1 và 2, 2 và 1, 3 và 0, kèm xác suất', 'Chiếc hộp có tám tờ vé và chiếc kệ có được khi đọc vé',
                'Năm bước: câu chuyện, quy tắc, phân phối, chiếc hộp, tập dượt']),
}


def sack(s, x, y, k=1.0):
    """A bag of sand that stands on the point (x, y), about 26 wide."""
    s.path('M-5 -19C-15 -13 -15 0 -10 0H10C15 0 15 -13 5 -19L8 -24H-8Z', SACK, INK, 1.3, extra=f'transform="translate({x:.1f} {y:.1f}) scale({k})"')
    s.path('M-6 -19H6', stroke=INK, width=1.8, extra=f'transform="translate({x:.1f} {y:.1f}) scale({k})"')


def shelf(s, x0, y, step, law=LAW, k=1.0):
    s.rect(x0 - step * .6, y, step * 4.2, 9, '#a9825a', INK, 1.3, 2)
    for n, p in law.items():
        for j in range(int(p * 8)):
            sack(s, x0 + n * step, y - 26 * k * j, k)
        s.text(x0 + n * step, y + 30, n, size=18, bold=True)


def small_card(s, x, y, words, w=44, h=50, fill=SAND):
    s.rect(x, y, w, h, fill, INK, 1.3, 5)
    s.text(x + w / 2, y + h / 2 + 7, words, size=19, bold=True)


def sign(s, who, x, y, k):
    at = f'transform="translate({x:.1f} {y:.1f}) scale({k})"'
    if who == 'W':
        s.path('M-4 -7C-14 0 -12 12 0 12C12 12 14 0 4 -7L7 -12H-7Z', BLUE, INK, 1.2, extra=at)
    elif who == 'P':
        s.path('M-6 -13V-3C-6 5 6 5 6 -3V-13M0 3V13', stroke=INK, width=3.4, extra=at + ' stroke-linecap="round"')
    else:
        s.path('M-13 -1C-9 -5 -3 -4 1 -1C4 -3 4 -8 4 -12C5 -16 11 -15 11 -11L15 -9L11 -8C11 0 11 9 1 9C-7 9 -11 5 -13 -1Z', '#fff', INK, 1.6, extra=at)
        s.path('M-1 9V14M4 9V14', stroke=ORANGE, width=2, extra=at)


def story(s, q, x, y, w=50, h=50, k=.66):
    s.rect(x, y, w, h, SAND, INK, 1.3, 5)
    for who, (dx, dy) in zip(q, {0: [], 1: [(0, 0)], 2: [(-12, 0), (12, 0)], 3: [(-12, -12), (12, -12), (0, 12)]}[len(q)], strict=False):
        sign(s, who, x + w / 2 + dx, y + h / 2 + dy, k)


def moving(t, num):
    s = Sheet(700, 372)
    s.text(24, 24, t['before'], at='start')
    places = {n: 200 + 100 * n for n in LAW}
    for i, q in enumerate(STORIES):
        x, same = 25 + i * 83, [k for k, other in enumerate(STORIES) if len(other) == len(q)]
        sack(s, x + 34, 66)
        story(s, q, x + 7, 70, 54, 54, .72)
        s.arrow(x + 34, 132, places[len(q)] + 28 * (same.index(i) - (len(same) - 1) / 2), 228, GREY, 1.8, head=9)
    shelf(s, 200, 322, 100)
    s.text(596, 332, t['shelf'], at='start', bold=True)
    return s


def piece(t, num):
    s = Sheet(700, 240)
    s.text(350, 30, t['piece'], bold=True)
    s.rect(200 + 50, 46, 200, 160, LAMP, INK, 1.8, 0, .35)
    shelf(s, 200, 160, 100)
    s.text(250, 226, num(.5), size=15)
    s.text(450, 226, num(2.5), size=15)
    return s


def two(t, num):
    s = Sheet(700, 400)
    for x0, name, what in ((14, t['noon'], t['stories']), (364, t['evening'], t['cards'])):
        s.text(x0 + 161, 28, name, size=18, bold=True)
        s.text(x0 + 161, 52, what, size=15)
        for i in range(8):
            x, y = x0 + 34 + (i % 4) * 68, 68 + (i // 4) * 60
            if x0 == 14:
                story(s, STORIES[i], x, y)
            else:
                small_card(s, x + 3, y, CARDS[i], fill='#e3edf6')
        s.arrow(x0 + 161, 192, x0 + 161, 228, INK, 2.5)
        shelf(s, x0 + 65, 340, 64)
    s.line(350, 20, 350, 384, PALE, 2)
    return s


def pairs(t, num):
    s, c, x0, y0 = Sheet(700, 390), 38, 130, 330
    for i, j in product(range(8), repeat=2):
        equal = CARDS[i] == CARDS[j]
        s.rect(x0 + i * c, y0 - (j + 1) * c, c - 3, c - 3, BLUE if equal else SAND, r=4, opacity=.75 if equal else 1)
    for i in range(8):
        s.text(x0 + i * c + c / 2 - 1, y0 + 20, CARDS[i], size=16, bold=True)
        s.text(x0 - 14, y0 - i * c - c / 2 + 6, CARDS[i], size=16, bold=True)
    s.text(x0 + 4 * c, y0 + 46, t['x'])
    s.text(96, y0 - 4 * c + 6, t['y'], at='end')
    s.rect(470, 164, 22, 22, BLUE, r=4, opacity=.75)
    s.text(500, 181, t['same'], at='start', bold=True)
    return s


def cushions(t, num):
    s = Sheet(700, 300)
    s.text(170, 28, t['people'], bold=True)
    s.text(410, 28, t['empty'], bold=True)
    s.text(600, 28, t['chance'], bold=True)
    for n in range(4):
        y = 44 + n * 56
        s.rect(60, y, 580, 48, SAND, r=8)
        s.text(84, y + 31, n, size=20, bold=True)
        for j in range(n):
            s.dot(140 + j * 36, y + 14, INK, 7)
            s.path(f'M{128 + j * 36} {y + 40}q0 -17 12 -17q12 0 12 17z', INK)
        s.text(330, y + 31, 3 - n, size=20, bold=True)
        for j in range(3 - n):
            s.rect(370 + j * 40, y + 15, 32, 19, LAMP, INK, 1.3, 7)
        s.text(600, y + 31, f'{int(LAW[n] * 8)}/8', size=18, bold=True)
    s.text(350, 288, t['sum'], size=15)
    return s


def tin(t, num):
    s = Sheet(700, 250)
    s.text(150, 30, t['tin'], bold=True)
    s.rect(30, 52, 240, 150, '#cfd8dc', INK, 2, 14)
    for i, n in enumerate(CARDS):
        small_card(s, 44 + (i % 4) * 54, 68 + (i // 4) * 62, n, fill='#fff')
    s.arrow(284, 127, 372, 127, INK, 3)
    s.text(328, 234, t['read'], size=15)
    shelf(s, 432, 180, 66)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((moving, piece, two, pairs, cushions, tin)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
