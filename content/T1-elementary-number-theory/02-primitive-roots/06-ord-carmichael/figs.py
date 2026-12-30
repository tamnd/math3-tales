"""The pictures of T1 2.6: who is home at which beat, two dancers and their product, three bells for 105, the paper of 561, the lock with two bells."""
from kit import cat
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HOW_MANY, bell

TEXT = {
    'en': dict(order='order {}', many='{} children', one='1 child', beat='beat', bell='bell', d3='dancer 3', d5='dancer 5', d2='dancer 2', times='3 · 5 is 2 (mod 13)', dial='dial of {}', big='dial of 105',
               paper='PAPER OF NUMBER 561', all='At beat 560 all 320 units are at home.', yes='true', prime='prime?', no='not said', below='under the coat', number='561', seven='seventh stroke',
               lock='lock: 5 beats', open='open: 5 times 5 beats', shows='the number 2', stone='stone', send='32 is sent', home='home',
               t1='Six rows of dots for the orders 1, 2, 3, 4, 6 and 12 over the beats 1 to 24. The columns 12 and 24 are full',
               t2='The beats 1 to 12 for dancer 3, dancer 5 and dancer 2. Only at beat 12 all three are at home', t3='The bells of the dials 3, 5 and 7 over twelve beats and the common bell at 12',
               t4='A paper for the number 561 with a stamp, and a line with the seven strokes of its bell from 80 to 560', t5='Twenty-five beats in five jumps of five. The bell rings at 12 and 24, one beat is left',
               t6='The road of the tale in six boxes',
               road_=[('48 children', 'orders 1, 2, 3, 4, 6, 12'), ('One bell', 'least common multiple'), ('One who needs all', 'the largest order'), ('Small dials', 'one bell for each foot'),
                      ('561', 'passes, but is not prime'), ('The lock', '25 = 12 + 12 + 1')]),
    'vi': dict(order='cấp {}', many='{} em', one='1 em', beat='nhịp', bell='chuông', d3='vũ công số 3', d5='vũ công số 5', d2='vũ công số 2', times='3 · 5 là 2 (mod 13)', dial='mặt số {}',
               big='mặt số 105', paper='GIẤY CỦA SỐ 561', all='Vào nhịp 560, cả 320 phần tử khả nghịch ở nhà.', yes='đúng', prime='nguyên tố?', no='không nói', below='dưới áo choàng', number='561',
               seven='lần rung thứ bảy', lock='khóa: 5 nhịp', open='mở: 5 lần 5 nhịp', shows='con số 2', stone='phiến', send='gửi đi số 32', home='nhà',
               t1='Sáu dòng chấm cho các cấp 1, 2, 3, 4, 6 và 12, từ nhịp 1 đến nhịp 24. Cột 12 và cột 24 đặc cả',
               t2='Các nhịp từ 1 đến 12 của vũ công số 3, số 5 và số 2. Chỉ ở nhịp 12 cả ba cùng ở nhà', t3='Chuông của các mặt số 3, 5 và 7 trong mười hai nhịp, và chuông chung ở nhịp 12',
               t4='Tờ giấy của số 561 có đóng dấu, và một vạch ghi bảy lần rung chuông từ 80 đến 560', t5='Hai mươi lăm nhịp chia thành năm bước nhảy, mỗi bước năm nhịp. Chuông rung ở nhịp 12 và 24, còn thừa một nhịp',
               t6='Con đường của câu chuyện trong sáu ô',
               road_=[('48 em nhỏ', 'cấp 1, 2, 3, 4, 6, 12'), ('Một hồi chuông', 'bội chung nhỏ nhất'), ('Một em cần đủ', 'cấp lớn nhất'), ('Mặt số nhỏ', 'mỗi chân một chuông'),
                      ('561', 'qua cửa, không nguyên tố'), ('Ổ khóa', '25 = 12 + 12 + 1')]),
}
GOLD = '#e2a72e'


def ring_bell(s, x, y, k=1.0):
    """A small hand bell with its middle at x, y."""
    s.add(f'<g transform="translate({x} {y}) scale({k})"><rect x="-3" y="-21" width="6" height="10" rx="3" fill="{INK}"/>'
          f'<path d="M-13 9C-9 4 -10 -12 0 -12C10 -12 9 4 13 9Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><circle cx="0" cy="12" r="3.4" fill="{INK}"/></g>')


def first(t, num):
    s = Sheet(700, 316)
    for beat in (12, 24):
        x = 196 + 20.6 * (beat - 1)
        s.rect(x - 10, 38, 20, 242, GOLD, GOLD, 1, 6, .35)
        ring_bell(s, x, 22, .8)
    for i, (d, many) in enumerate(HOW_MANY.items()):
        y = 60 + 40 * i
        s.text(12, y + 5, t['order'].format(d), at='start', bold=True)
        s.text(84, y + 5, t['one'] if many == 1 else t['many'].format(many), at='start', size=15)
        for beat in range(1, 25):
            home = beat % d == 0
            s.add(f'<circle cx="{196 + 20.6 * (beat - 1):.1f}" cy="{y}" r="7.5" fill="{BLUE if home else "#fff"}" stroke="{BLUE if home else GREY}" stroke-width="1.3"/>')
    for beat in (1, 4, 8, 12, 16, 20, 24):
        s.text(196 + 20.6 * (beat - 1), 304, beat, size=15, bold=beat % 12 == 0)
    s.text(150, 304, t['beat'], at='end', size=15)
    return s


def second(t, num):
    s = Sheet(700, 268)
    s.rect(640, 40, 42, 178, GOLD, GOLD, 1, 8, .35)
    for i, (key, d, colour) in enumerate((('d3', 3, BLUE), ('d5', 4, '#3d8b57'), ('d2', 12, ORANGE))):
        y = 68 + 60 * i
        s.text(12, y + 6, t[key], colour, at='start', bold=True)
        for beat in range(1, 13):
            x, home = 166 + 45 * (beat - 1), beat % d == 0
            s.add(f'<circle cx="{x}" cy="{y}" r="15" fill="{colour if home else "#fff"}" stroke="{colour if home else GREY}" stroke-width="1.5"/>')
            if home:
                s.text(x, y + 6, 1, '#fff', bold=True)
    for beat in range(1, 13):
        s.text(166 + 45 * (beat - 1), 246, beat, size=15, bold=beat == 12)
    s.text(12, 246, t['beat'], at='start', size=15)
    ring_bell(s, 661, 22, .8)
    s.text(12, 26, t['times'], at='start', size=15)
    return s


def third(t, num):
    s = Sheet(700, 290)
    left = 160
    s.rect(left + 43 * 12 - 20, 36, 40, 212, GOLD, GOLD, 1, 8, .35)
    for i, (n, colour) in enumerate(((3, BLUE), (5, '#3d8b57'), (7, '#7a5ea8'))):
        y = 64 + 48 * i
        s.text(12, y + 5, t['dial'].format(n), colour, at='start', bold=True)
        s.line(left, y, left + 43 * 12, y, GREY, 2)
        for beat in range(0, 13, bell(n)):
            if beat:
                x, back = left + 43 * beat, left + 43 * (beat - bell(n))
                s.path(f'M{back + 3} {y}Q{(x + back) / 2} {y - 34} {x - 3} {y}', stroke=colour, width=2.4)
                s.dot(x, y, colour, 7)
        s.dot(left, y, INK, 5)
    y = 226
    s.text(12, y + 5, t['big'], '#a8520a', at='start', bold=True)
    s.path(f'M{left} {y}Q{left + 43 * 6} {y - 46} {left + 43 * 12 - 14} {y - 4}', stroke=ORANGE, width=3)
    s.dot(left, y, INK, 5)
    ring_bell(s, left + 43 * 12, y, 1.1)
    for beat in range(13):
        s.text(left + 43 * beat, 274, beat, size=15, bold=beat == 12)
    s.text(12, 274, t['beat'], at='start', size=15)
    return s


def fourth(t, num):
    s = Sheet(700, 356)
    s.rect(20, 16, 440, 200, SAND, INK, 2, 4)
    s.text(240, 48, t['paper'], bold=True, size=19)
    s.line(60, 62, 420, 62, GREY, 1.4)
    s.text(44, 98, t['all'], at='start', size=16)
    s.text(44, 134, t['yes'], '#3d8b57', at='start', bold=True, size=18)
    s.text(44, 178, t['prime'], at='start', size=16)
    s.text(150, 178, t['no'], '#a8520a', at='start', bold=True, size=18)
    s.add(f'<g transform="rotate(-12 380 158)"><circle cx="380" cy="158" r="42" fill="none" stroke="{BLUE}" stroke-width="3"/><circle cx="380" cy="158" r="35" fill="none" stroke="{BLUE}" stroke-width="1.2"/></g>')
    s.text(380, 164, '560', BLUE, bold=True, size=20)
    # the guest: a coat, a hat and six thin legs
    for k, x in enumerate((540, 551, 574, 585, 608, 619)):
        s.line(x, 176, x, 208, (BLUE, BLUE, '#3d8b57', '#3d8b57', ORANGE, ORANGE)[k], 4)
    s.poly([(560, 72), (600, 72), (634, 182), (526, 182)], '#5b5f73', INK, 2)
    s.add(f'<circle cx="580" cy="52" r="20" fill="#f3cfa8" stroke="{INK}" stroke-width="1.6"/><circle cx="573" cy="50" r="2.2" fill="{INK}"/><circle cx="587" cy="50" r="2.2" fill="{INK}"/>')
    s.rect(556, 30, 48, 6, INK, INK, 1, 2)
    s.rect(565, 8, 30, 24, INK, INK, 1, 2)
    s.text(580, 138, t['number'], '#fff', bold=True, size=20)
    for x, v, colour in ((545, 3, BLUE), (580, 11, '#3d8b57'), (614, 17, ORANGE)):
        s.text(x, 229, v, colour, bold=True)
    s.add(cat(662, 208, .75))
    s.arrow(40, 292, 672, 292, INK, 2)
    for k in range(8):
        x = 50 + 84 * k
        s.line(x, 285, x, 299, INK, 2)
        s.text(x, 322, 80 * k, bold=k == 7, size=16)
        if k:
            ring_bell(s, x, 270, .8 if k < 7 else 1.05)
    s.text(660, 346, t['seven'], '#a8520a', at='end', size=15, bold=True)
    s.text(50, 346, t['beat'], size=15)
    return s


def fifth(t, num):
    s = Sheet(700, 226)

    def at(beat):
        return 36 + 25 * beat
    y = 130
    s.line(at(0), y, at(25), y, GREY, 2)
    for beat in range(26):
        s.dot(at(beat), y, PALE if beat % 5 else BLUE, 5 if beat % 5 else 8)
    for k in range(5):
        a, b = at(5 * k), at(5 * k + 5)
        s.path(f'M{a} {y - 10}Q{(a + b) / 2} {y - 66} {b} {y - 10}', stroke=ORANGE if k == 0 else BLUE, width=3)
    s.text((at(0) + at(5)) / 2, 62, t['lock'], '#a8520a', bold=True, size=15)
    s.text((at(5) + at(25)) / 2, 62, t['open'], BLUE, bold=True, size=15)
    for beat, label in ((0, t['home']), (5, t['send']), (25, t['shows'])):
        s.text(at(beat) if beat < 25 else 692, 214, label, at='start' if beat == 0 else 'end' if beat == 25 else 'middle', size=15, bold=beat == 25)
    for beat in (12, 24):
        ring_bell(s, at(beat), y + 28, .95)
        s.text(at(beat) - (8 if beat == 24 else 0), 190, beat, bold=True, size=15)
    for beat in (0, 5, 25):
        s.text(at(beat) + (6 if beat == 25 else 0), 190 if beat != 25 else 158, beat, bold=True, size=15)
    return s


def sixth(t, num):
    s = Sheet(700, 214)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((first, second, third, fourth, fifth, sixth), 1):
        picture(t, num).save(f'{i:02d}', lang, t[f't{i}'])


if __name__ == '__main__':
    both(draw, TEXT)
