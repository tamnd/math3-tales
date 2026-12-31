"""The eight pictures of P1 3.1, drawn from the eight stories of the noon ferry."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import STORIES, feet, flag, heads

LAMP, GREEN = '#f5cf5b', '#4d8a6a'
TEXT = {
    'en': dict(
        W='washerwoman', P='piano tuner', G='woman with geese', people='passengers', feet='feet on the plank', stories='stories', numbers='numbers', rule='the rule X',
        day='The day draws', rules='The rule reads', chance='chance: 1/8 for each card', none='no chance: the same card, the same number',
        bag='at most one passenger', bagless='more than one', flagup='flag up: odd', flagdown='flag down: even', cannot='"at most one" lies in both heaps',
        most2='at most two', most1='at most one', exact='exactly two', take='without', gives='=',
        road=[('Day', 'draws a story'), ('Rule X', 'gives a number'), ('Question', 'at most x?'), ('Bag of cards', 'set of stories'), ('Event?', 'can one ask it?'), ('Chance', 'add the weights')],
        titles=['Eight cards with the stories of the noon ferry and the number of passengers below each card', 'Arrows from the eight cards to the numbers 0, 1, 2 and 3',
                'The eight cards in two rows: sorted by passengers from 0 to 3, and sorted by feet from 0 to 10', 'The day draws one card, and the rule turns it into the number 2',
                'Four of the eight cards stand in a frame with the name at most one passenger', 'The ferryman on the other shore sees a flag. Four cards belong to the raised flag and four to the lowered one',
                'Seven cards for at most two, without four cards for at most one, leave three cards', 'Six steps: day, rule, question, bag of cards, event, chance']),
    'vi': dict(
        W='bà thợ giặt', P='ông chỉnh đàn', G='bà dắt ngỗng', people='hành khách', feet='bàn chân trên ván', stories='câu chuyện', numbers='con số', rule='quy tắc X',
        day='Ngày rút thẻ', rules='Quy tắc đọc thẻ', chance='may rủi: mỗi thẻ 1/8', none='không may rủi: cùng một thẻ, cùng một số',
        bag='không quá một hành khách', bagless='nhiều hơn một', flagup='cờ lên: số lẻ', flagdown='cờ xuống: số chẵn', cannot='"không quá một" nằm ở cả hai chồng',
        most2='không quá hai', most1='không quá một', exact='đúng hai', take='bỏ đi', gives='=',
        road=[('Ngày', 'rút một câu chuyện'), ('Quy tắc X', 'cho ra một số'), ('Câu hỏi', 'không quá x?'), ('Túi thẻ', 'các câu chuyện'), ('Biến cố?', 'có hỏi được không?'), ('Xác suất', 'cộng các phần')],
        titles=['Tám tấm thẻ ghi các câu chuyện của chuyến đò trưa, dưới mỗi thẻ là số hành khách', 'Những mũi tên từ tám tấm thẻ tới các số 0, 1, 2 và 3',
                'Tám tấm thẻ xếp thành hai dãy: theo số hành khách từ 0 đến 3 và theo số bàn chân từ 0 đến 10', 'Ngày rút một tấm thẻ, rồi quy tắc biến tấm thẻ thành số 2',
                'Bốn trong tám tấm thẻ nằm trong khung mang tên không quá một hành khách', 'Người lái đò ở bờ bên kia nhìn thấy lá cờ. Bốn tấm thẻ ứng với cờ lên, bốn tấm ứng với cờ xuống',
                'Bảy tấm thẻ không quá hai, bỏ đi bốn tấm không quá một, còn lại ba tấm', 'Sáu bước: ngày, quy tắc, câu hỏi, túi thẻ, biến cố, xác suất']),
}


def ferryman(x, y, s=1.0, look=1, arm=None):
    return person(('boris', dict(h=146, coat='#56685f', hair='#7a5230')), x, y, s, look, arm) + (
        f'<g transform="translate({x} {y}) scale({s * look} {s})"><path d="M-17 -136 C-18 -158 14 -160 16 -137 Z" fill="{LAMP}" stroke="{INK}" stroke-width="1.6"/>'
        f'<path d="M-27 -128 C-20 -139 14 -141 25 -134 C16 -133 -12 -133 -27 -128 Z" fill="{LAMP}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></g>')


def sign(s, who, x, y, k=1.0):
    """The sign of a person, about 22 wide: a sack, a tuning fork, a goose. (x, y) is its middle."""
    at = f'transform="translate({x:.1f} {y:.1f}) scale({k})"'
    if who == 'W':
        s.path('M-4 -7C-14 0 -12 12 0 12C12 12 14 0 4 -7L7 -12H-7Z', BLUE, INK, 1.2, extra=at)
        s.path('M-6 -7H6', stroke=INK, width=2, extra=at)
    elif who == 'P':
        s.path('M-6 -13V-3C-6 5 6 5 6 -3V-13M0 3V13', stroke=INK, width=3.4, extra=at + ' stroke-linecap="round"')
    else:
        s.path('M-13 -1C-9 -5 -3 -4 1 -1C4 -3 4 -8 4 -12C5 -16 11 -15 11 -11L15 -9L11 -8C11 0 11 9 1 9C-7 9 -11 5 -13 -1Z', '#fff', INK, 1.6, extra=at)
        s.path('M-1 9V14M4 9V14', stroke=ORANGE, width=2, extra=at)


def card(s, story, x, y, w=62, h=62, fill=SAND, k=1.0):
    """One story as a card with its corner at (x, y)."""
    s.rect(x, y, w, h, fill, INK, 1.4, 6)
    spots = {0: [], 1: [(0, 0)], 2: [(-15, 0), (15, 0)], 3: [(-15, -15), (15, -15), (0, 15)]}[len(story)]
    for who, (dx, dy) in zip(story, spots, strict=False):
        sign(s, who, x + w / 2 + dx * k, y + h / 2 + dy * k, .82 * k)


def legend(s, t, y):
    for x, who in ((110, 'W'), (300, 'P'), (470, 'G')):
        sign(s, who, x, y - 4)
        s.text(x + 22, y + 1, t[who], at='start', size=15)


def eight(t, num):
    s = Sheet(700, 170)
    legend(s, t, 28)
    for i, story in enumerate(STORIES):
        x = 24 + i * 83
        card(s, story, x, 56, 70, 70)
        s.text(x + 35, 152, heads(story), size=20, bold=True)
    return s


def rule(t, num):
    places = {k: 170 + k * 120 for k in range(4)}
    s = Sheet(700, 300)
    s.text(24, 28, t['stories'], at='start', size=15)
    for i, story in enumerate(STORIES):
        x = 24 + i * 83
        card(s, story, x + 5, 42, 60, 60)
        s.arrow(x + 35, 108, places[heads(story)] + (i % 3 - 1) * 9 * (heads(story) in (1, 2)), 208, GREY, 1.8, head=9)
    for k, x in places.items():
        s.dot(x, 234, INK, 20, k)
    s.text(24, 240, t['numbers'], at='start', size=15)
    s.text(676, 176, t['rule'], at='end', size=17, bold=True)
    s.text(350, 284, t['people'], size=15)
    return s


def sorted_twice(t, num):
    s = Sheet(700, 500)
    for top, name, value, places in ((0, t['people'], heads, {k: 130 + 150 * k for k in range(4)}), (250, t['feet'], feet, {k: 80 + 54 * k for k in range(0, 11, 2)})):
        base = top + 204
        s.text(24, top + 26, name, at='start', size=17, bold=True)
        s.arrow(40, base, 676, base, GREY, 1.5, head=8)
        pile = {}
        for story in STORIES:
            v = value(story)
            pile[v] = pile.get(v, 0) + 1
            card(s, story, places[v] - 23, base - 52 * pile[v] - 2, 46, 48, k=.74)
        for v, x in places.items():
            s.line(x, base, x, base + 6, GREY, 1.5)
            s.text(x, base + 26, v, size=17, bold=True)
    return s


def draws(t, num):
    s = Sheet(700, 240)
    s.text(140, 30, t['day'], size=17, bold=True)
    for i, story in enumerate(STORIES):
        if i != 4:
            card(s, story, 30 + (i % 4) * 56, 56 + (i // 4) * 60, 48, 48, k=.76)
    s.path('M30 116H78V164H30Z', stroke=GREY, width=1.6, extra='stroke-dasharray="5 4"')
    s.arrow(262, 116, 318, 116, ORANGE, 3)
    card(s, STORIES[4], 330, 76, 80, 80, k=1.15)
    s.arrow(422, 116, 474, 116, INK, 3)
    s.rect(486, 82, 100, 68, '#dfe9f3', INK, 1.6, 10)
    s.text(536, 123, 'X', size=26, bold=True, italic=True)
    s.arrow(598, 116, 634, 116, INK, 3)
    s.text(660, 128, '2', size=34, bold=True)
    s.text(536, 60, t['rules'], size=17, bold=True)
    s.text(140, 212, t['chance'], size=15)
    s.text(676, 212, t['none'], at='end', size=15)
    return s


def bag(t, num):
    s = Sheet(700, 180)
    s.rect(14, 44, 338, 122, LAMP, INK, 2, 14, .35)
    s.text(183, 30, t['bag'], size=17, bold=True)
    s.text(520, 30, t['bagless'], size=15)
    for i, story in enumerate(STORIES):
        x = 24 + i * 83 + (6 if i > 3 else 0)
        card(s, story, x, 56, 68, 68, '#fff')
        s.text(x + 34, 151, heads(story), size=18, bold=True)
    return s


def other_shore(t, num):
    s = Sheet(700, 372)
    s.path('M0 330C80 322 150 322 220 334L230 372H0Z', SAND)
    s.add(ferryman(74, 336, 1.1, 1))
    for top, up, name in ((44, 1, t['flagup']), (194, 0, t['flagdown'])):
        x = 184
        s.line(x, top + 108, x, top, INK, 4)
        y = top + 4 if up else top + 72
        s.path(f'M{x + 2} {y}L{x + 44} {y + 12}L{x + 2} {y + 26}Z', '#c0392b', INK, 1.2)
        s.text(250, top - 6, name, at='start', size=17, bold=True)
        for i, story in enumerate(q for q in STORIES if flag(q) == up):
            fits = heads(story) <= 1
            card(s, story, 250 + i * 104, top + 10, 80, 72, LAMP if fits else '#fff')
            s.text(290 + i * 104, top + 106, heads(story), size=18, bold=True)
    s.rect(250, 344, 18, 18, LAMP, INK, 1.2, 3)
    s.text(276, 358, t['cannot'], at='start', size=15)
    return s


def without(t, num):
    s = Sheet(700, 230)
    small = [q for q in STORIES if heads(q) <= 1]
    two = [q for q in STORIES if heads(q) == 2]
    s.text(134, 28, t['most2'], size=16, bold=True)
    s.rect(14, 40, 240, 176, LAMP, INK, 1.8, 12, .25)
    for i, q in enumerate(small + two):
        card(s, q, 24 + (i % 4) * 56, 62 + (i // 4) * 70, 50, 56, '#fff', k=.76)
    s.text(300, 122, t['take'], size=15)
    s.text(410, 28, t['most1'], size=16, bold=True)
    s.rect(346, 40, 128, 176, LAMP, INK, 1.8, 12, .25)
    for i, q in enumerate(small):
        card(s, q, 357 + (i % 2) * 56, 62 + (i // 2) * 70, 50, 56, '#fff', k=.76)
    s.text(499, 136, '=', size=26, bold=True)
    s.text(605, 28, t['exact'], size=16, bold=True)
    s.rect(524, 40, 162, 176, ORANGE, INK, 1.8, 12, .18)
    for i, q in enumerate(two):
        card(s, q, 552 + (i % 2) * 58 if i < 2 else 581, 62 + (i // 2) * 70, 50, 56, '#fff', k=.76)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((eight, rule, sorted_twice, draws, bag, other_shore, without)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
