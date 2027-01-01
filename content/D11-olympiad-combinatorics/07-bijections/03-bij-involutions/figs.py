"""The six pictures of D11 7.3: cards for teams, drawn from the lists in sums.py."""
from sheet import GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALONE, CARDS, PEOPLE, TALL, teams, toggle, without_tallest

COAT = {'A': '#c9931a', 'O': '#2f6f8f', 'P': '#6b5b8c', 'M': '#3f4f5f'}
NO = '#b4442e'
TEXT = {
    'en': dict(
        names=dict(A='A', O='O', P='P', M='M'), empty='nobody', pays='pays a coin', gets='gets a coin', two='two people: each pays', one='one person: each gets', without='without Alice', with_='with Alice', no='no such card: three people', alone='alone', refuse='nobody comes',
        signs='with signs', plain='without signs', total=['4 · 0 + 3 = 3', '4 · 2 + 3 = 11'],
        flow=['A card', 'even pays, odd gets', 'Ask: is Alice on it?', 'yes: out, no: in', 'Is the new card in the list?', 'yes', 'no', 'A pair', '+1 and −1 give 0', 'Alone', 'its coin counts', '1 − 4 + 6 = 3'],
        titles=['Eleven cards: one empty, four with one letter, six with two letters. The cards with an even number of letters have a dark frame',
                'Six cards with two letters on the left, four cards with one letter on the right. Three arrows end at the card A and none at the card P',
                'Four pairs of cards joined by lines, and three cards O P, O M and P M without a partner',
                'Sixteen cards in eight pairs', 'Four pairs and three single cards, added up with signs and without signs',
                'The way of one card: change Alice, look for the new card, then it is in a pair or alone']),
    'vi': dict(
        names=dict(A='A', O='O', P='G', M='C'), empty='trống', pays='nộp một xu', gets='nhận một xu', two='hai người: mỗi thẻ nộp xu', one='một người: mỗi thẻ nhận xu', without='không có Alice', with_='có Alice', no='ba người: không có thẻ này', alone='một mình', refuse='không ai đến',
        signs='có dấu', plain='không có dấu', total=['4 · 0 + 3 = 3', '4 · 2 + 3 = 11'],
        flow=['Một tấm thẻ', 'chẵn nộp, lẻ nhận', 'Hỏi: có Alice không?', 'có thì bớt, không thì thêm', 'Thẻ mới có trong danh sách không?', 'có', 'không', 'Thành cặp', '+1 và −1 cho 0', 'Một mình', 'đồng xu được tính', '1 − 4 + 6 = 3'],
        titles=['Mười một tấm thẻ: một thẻ trống, bốn thẻ một chữ cái, sáu thẻ hai chữ cái. Thẻ có số chữ cái chẵn mang khung đậm',
                'Sáu thẻ hai chữ cái ở bên trái, bốn thẻ một chữ cái ở bên phải. Ba mũi tên đến thẻ A, không mũi tên nào đến thẻ G',
                'Bốn cặp thẻ có đường nối, và ba thẻ O G, O C, G C không có bạn',
                'Mười sáu tấm thẻ trong tám cặp', 'Bốn cặp và ba thẻ lẻ, cộng có dấu và cộng không có dấu',
                'Đường đi của một tấm thẻ: thêm hoặc bớt Alice, tìm thẻ mới, rồi thành cặp hoặc đứng một mình']),
}


def card(s, x, y, team, t, w=104, h=44):
    """A card with one disc for each person. An even card, which pays, has a dark thick frame, an odd one a thin dashed look."""
    even = len(team) % 2 == 0
    s.rect(x, y, w, h, '#fff6e6' if even else '#fff', INK if even else GREY, 3 if even else 1.4, r=6)
    who = sorted(team, key=PEOPLE.index)
    step = 26 if w < 120 else 30
    for i, p in enumerate(who):
        s.dot(x + w / 2 + (i - (len(who) - 1) / 2) * step, y + h / 2, COAT[p], 12, t['names'][p])
    if not who:
        s.text(x + w / 2, y + h / 2 + 5, t['empty'], '#666', size=14, italic=True)


def eleven(t, num):
    s = Sheet(700, 250)
    for k, x0 in ((0, 298), (1, 130), (2, 12)):
        for i, c in enumerate([c for c in CARDS if len(c) == k]):
            card(s, x0 + i * (112 if k else 0) + (4 if k == 2 else 0), 18 + k * 62, c, t, 104)
    for x, w, colour, word in ((170, 3, INK, t['pays']), (400, 1.4, GREY, t['gets'])):
        s.rect(x, 212, 30, 22, '#fff6e6' if w == 3 else '#fff', colour, w, r=4)
        s.text(x + 40, 228, word, at='start', size=15)
    return s


def tallest(t, num):
    s = Sheet(700, 396)
    left = sorted((c for c in CARDS if len(c) == 2), key=lambda c: sorted(map(TALL.index, c)))
    s.text(132, 26, t['two'], size=15, bold=True)
    s.text(540, 26, t['one'], size=15, bold=True)
    place = {p: 64 + i * 84 for i, p in enumerate(TALL)}
    for i, c in enumerate(left):
        y, (stays,) = 46 + i * 58, without_tallest(c)
        card(s, 80, y, c, t)
        s.arrow(190, y + 22, 480, place[stays] + 22, COAT[stays], 2.6)
    for p, y in place.items():
        card(s, 488, y, frozenset(p), t)
        if not any(without_tallest(c) == {p} for c in left):
            s.text(604, y + 28, t['refuse'], NO, 'start', 14)
    return s


def columns(s, t, pairs, lonely, dy, x1=150, x2=446, w=104, h=44):
    s.text(x1 + w / 2, 24, t['without'], size=16, bold=True)
    s.text(x2 + w / 2, 24, t['with_'], size=16, bold=True)
    for i, c in enumerate(pairs):
        y = 42 + i * dy
        s.line(x1 + w + 4, y + h / 2, x2 - 4, y + h / 2, ORANGE, 3)
        card(s, x1, y, c, t, w, h)
        card(s, x2, y, toggle(c), t, w, h)
    for i, c in enumerate(lonely, len(pairs)):
        y = 42 + i * dy
        card(s, x1, y, c, t, w, h)
        s.line(x1 + w + 4, y + h / 2, x2 - 62, y + h / 2, NO, 1.8, '5 5')
        s.text(x2 + w / 2, y + h / 2 + 5, t['no'], NO, size=14)


def in_or_out(t, num):
    s = Sheet(700, 410)
    columns(s, t, [c for c in CARDS if 'A' not in c and c not in ALONE], ALONE, 52)
    return s


def sixteen(t, num):
    s = Sheet(700, 436)
    columns(s, t, [c for c in teams(PEOPLE, 4) if 'A' not in c], [], 49, 130, 420, 136, 40)
    return s


def two_sums(t, num):
    s = Sheet(700, 400)
    for side, signed in enumerate((True, False)):
        x0 = 26 + side * 346
        s.text(x0 + 150, 26, t['signs' if signed else 'plain'], size=17, bold=True)
        for i, c in enumerate([c for c in CARDS if 'A' not in c]):
            y, one = 44 + i * 43, c in ALONE
            card(s, x0, y, c, t, 84, 35)
            a = 1 if len(c) % 2 == 0 or not signed else -1
            if one:
                sign = '1'
            else:
                card(s, x0 + 92, y, toggle(c), t, 84, 35)
                b = -a if signed else 1
                sign = f'{num(a)} {"+" if b > 0 else "−"} 1 = {a + b}'
            s.text(x0 + 192, y + 23, sign, at='start', size=16, bold=one)
        s.line(x0, 350, x0 + 300, 350, INK, 2)
        s.text(x0 + 192, 376, t['total'][side], at='start', size=16, bold=True)
    return s


def flow(t, num):
    s, w = Sheet(700, 220), t['flow']
    for x, y, a, b, width in ((10, 74, 0, 1, 166), (212, 74, 2, 3, 202)):
        s.rect(x, y, width, 66, SAND, INK, r=9)
        s.text(x + width / 2, y + 28, w[a], size=15, bold=True)
        s.text(x + width / 2, y + 50, w[b], size=14)
    s.arrow(180, 107, 208, 107, INK, 2)
    s.text(430, 24, w[4], at='middle', size=15, bold=True)
    s.arrow(418, 96, 508, 72, INK, 2)
    s.arrow(418, 118, 508, 146, INK, 2)
    s.text(456, 72, w[5], size=15, bold=True)
    s.text(456, 156, w[6], size=15, bold=True)
    for y, a, b in ((36, 7, 8), (118, 9, 10)):
        s.rect(514, y, 176, 62, '#fff6e6' if a == 9 else PALE, INK, r=9)
        s.text(602, y + 26, w[a], bold=True)
        s.text(602, y + 48, w[b], size=14)
    s.text(602, 206, w[11], size=16, bold=True)
    return s


PICTURES = [eleven, tallest, in_or_out, sixteen, two_sums, flow]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
