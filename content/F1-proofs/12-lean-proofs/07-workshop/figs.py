"""The six pictures of the workshop of F1 12: the other side, the six pages, bread and jam, the paper of the root of 2, the road with twelve gates, the back of the gate."""
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both

BRASS, GOOD, OAK, RED, CHALK, NIGHT, GRASS = '#e3c26b', '#398d76', '#3d3630', '#b5382c', '#f4f1e8', '#8d9cc0', '#8fa884'
KEEPER = ('dealer', dict(coat='#5b6470', hair='#4a4038'))
TEXT = {
    'en': dict(
        claim='Claim: ', half='half', whole='whole sheet', crease='crease', long='long side', slip=['Put the jam', 'on the bread'],
        pages=[
            ('Four is two', ['4 = 2.'], [['Let x be the number 2. Then x² = 2x.'], ['Take 4 from both sides: x² − 4 = 2x − 4.'], ['The left side is (x + 2)(x − 2),', 'and the right side is 2(x − 2).'], ['So (x + 2)(x − 2) = 2(x − 2).'], ['So x + 2 = 2.'], ['With x = 2 this says 4 = 2.']]),
            ('Odd numbers', ['Each odd number larger than 1', 'is prime.'], [['A prime is a number larger than 1', 'whose only divisors are 1 and itself.'], ['3, 5 and 7 are odd and larger than 1.'], ['3, 5 and 7 are primes.'], ['So each odd number larger than 1', 'is prime.']]),
            ('Minus three', ['−3 = 3.'], [['(−3)² = 9.'], ['3² = 9.'], ['So (−3)² = 3².'], ['Equal numbers have equal squares.'], ['So −3 = 3.']]),
            ('Larger squares', ['For each whole number n,', 'n² is larger than n.'], [['Let n be a whole number.'], ['If n is 2 or more, then n · n ≥ 2 · n.'], ['In that case 2 · n > n, so n² > n.'], ['So n² > n for each whole number n.']]),
            ('The eraser', ['There is a number m', 'with n + m = 0 for each number n.'], [['Let n be any number.'], ['Then −n is a number,', 'and n + (−n) = 0.'], ['So for each number n', 'there is a number m with n + m = 0.'], ['So there is a number m', 'with n + m = 0 for each number n.']]),
            ('Odd squares', ['Each odd number', 'has an odd square.'], [['Let n be an odd number.'], ['n² is odd, because odd numbers', 'have odd squares.'], ['So there is a whole number k', 'with n² = 2k + 1.'], ['So each odd number', 'has an odd square.']]),
        ],
        titles=['A black gate stands open. Its back is empty. The keeper, Alice, Oliver and the cat are on the grass with a lantern, a loaf and a jar',
                'Six pages, each with a claim and numbered lines, and an empty box beside each line', 'A closed jar of jam stands on a whole loaf of bread, beside it the keeper with a slip',
                'On the left a half sheet on a whole sheet with a common diagonal. On the right a sheet with its top left corner folded down to the bottom edge, and its crease', 'A winding road at night with twelve small numbered gates and their lamps, far away the first, near the twelfth. Oliver, Alice, the cat and the keeper look back at it',
                'The gate stands open. On its black back there is a small 1 with a stop, a little above the head of Oliver, and in front of it are Oliver, Alice, the cat and the keeper']),
    'vi': dict(
        claim='Khẳng định: ', half='nửa tờ', whole='cả tờ', crease='nếp gấp', long='cạnh dài', slip=['Đặt mứt', 'lên bánh mì'],
        pages=[
            ('Bốn bằng hai', ['4 = 2.'], [['Gọi x là số 2. Khi đó x² = 2x.'], ['Bớt 4 ở cả hai vế: x² − 4 = 2x − 4.'], ['Vế trái là (x + 2)(x − 2),', 'còn vế phải là 2(x − 2).'], ['Vậy (x + 2)(x − 2) = 2(x − 2).'], ['Vậy x + 2 = 2.'], ['Với x = 2, ta được 4 = 2.']]),
            ('Số lẻ', ['Số lẻ nào lớn hơn 1', 'cũng là số nguyên tố.'], [['Số nguyên tố là số lớn hơn 1,', 'chỉ có hai ước: 1 và chính số đó.'], ['3, 5 và 7 là số lẻ và lớn hơn 1.'], ['3, 5 và 7 là số nguyên tố.'], ['Vậy số lẻ nào lớn hơn 1', 'cũng là số nguyên tố.']]),
            ('Âm ba', ['−3 = 3.'], [['(−3)² = 9.'], ['3² = 9.'], ['Vậy (−3)² = 3².'], ['Hai số bằng nhau thì', 'có bình phương bằng nhau.'], ['Vậy −3 = 3.']]),
            ('Bình phương lớn hơn', ['Với mọi số tự nhiên n,', 'n² lớn hơn n.'], [['Gọi n là một số tự nhiên.'], ['Nếu n từ 2 trở lên thì n · n ≥ 2 · n.'], ['Khi ấy 2 · n > n, nên n² > n.'], ['Vậy n² > n với mọi số tự nhiên n.']]),
            ('Cục tẩy', ['Có một số m', 'sao cho n + m = 0 với mọi số n.'], [['Gọi n là một số bất kỳ.'], ['Khi đó −n cũng là số,', 'và n + (−n) = 0.'], ['Vậy với mỗi số n', 'có một số m sao cho n + m = 0.'], ['Vậy có một số m', 'sao cho n + m = 0 với mọi số n.']]),
            ('Bình phương lẻ', ['Số lẻ nào', 'cũng có bình phương lẻ.'], [['Gọi n là một số lẻ.'], ['n² lẻ, vì bình phương của số lẻ', 'là số lẻ.'], ['Vậy có số tự nhiên k', 'sao cho n² = 2k + 1.'], ['Vậy số lẻ nào', 'cũng có bình phương lẻ.']]),
        ],
        titles=['Cánh cổng đen để mở. Mặt sau còn trống. Người gác cổng, Alice, Oliver và con mèo ở trên cỏ, có chiếc đèn, ổ bánh và lọ mứt',
                'Sáu trang giấy, trang nào cũng có khẳng định và các dòng đánh số, cạnh mỗi dòng là một ô trống', 'Lọ mứt đậy kín đặt trên cả ổ bánh mì, bên cạnh là người gác cổng cầm tờ giấy',
                'Bên trái, nửa tờ giấy đặt trên cả tờ, chung một đường chéo. Bên phải, tờ giấy có góc trên bên trái gấp xuống mép dưới, và nếp gấp', 'Con đường uốn khúc trong đêm với mười hai cánh cổng nhỏ có đánh số và có đèn, xa nhất là cổng một, gần nhất là cổng mười hai. Oliver, Alice, con mèo và người gác cổng nhìn lại con đường',
                'Cánh cổng để mở. Trên mặt sau màu đen có số 1 nhỏ và dấu chấm, cao hơn đầu Oliver một chút, phía trước là Oliver, Alice, con mèo và người gác cổng']),
}


def lantern(s, x, y):
    s.add(f'<circle cx="{x}" cy="{y - 16}" r="40" fill="#f6dc8c" opacity=".55"/>')
    s.path(f'M{x - 8} {y - 30} q8 -16 16 0', 'none', INK, 2)
    s.rect(x - 9, y - 30, 18, 28, '#fbe9a9', INK, 2, r=3)
    s.rect(x - 12, y - 4, 24, 6, INK, INK, 1)


def loaf(s, x, y, k=1.):
    s.path(f'M{x - 34 * k} {y} q{-10 * k} {-30 * k} {14 * k} {-32 * k} h{40 * k} q{24 * k} {2 * k} {14 * k} {32 * k} z', '#c98f4e', INK, 2)
    for d in (-14, 2, 18):
        s.line(x + d * k - 4 * k, y - 27 * k, x + d * k + 4 * k, y - 16 * k, '#8a5a2b', 2)


def jar(s, x, y, k=1.):
    s.rect(x - 12 * k, y - 28 * k, 24 * k, 28 * k, '#a3324a', INK, 2, r=4)
    s.rect(x - 14 * k, y - 36 * k, 28 * k, 9 * k, BRASS, INK, 2, r=2)


def scene(s):
    s.rect(0, 0, 700, 250, NIGHT)
    s.rect(0, 250, 700, s.h - 250 if hasattr(s, 'h') else 60, GRASS)
    s.add('<circle cx="640" cy="44" r="18" fill="#fdf6d8"/>')
    for x, y in ((40, 40), (130, 90), (180, 34), (470, 36), (520, 90), (580, 60), (676, 110), (20, 130)):
        s.dot(x, y, '#fdf6d8', 2)


def other(t, num):
    s = Sheet(700, 310)
    scene(s)
    s.rect(60, 16, 26, 254, '#8d8579', INK, 2)
    s.rect(236, 16, 26, 254, '#8d8579', INK, 2)
    s.poly([(86, 270), (236, 270), (206, 240), (116, 240)], '#cdbf9f')
    s.poly([(262, 24), (420, 12), (420, 290), (262, 268)], OAK, INK)
    s.line(276, 226, 404, 234, '#1f1b18', 4)
    s.line(296, 224, 318, 225, CHALK, 5)
    s.add(kit.person('alice', 474, 292, .9, look=-1), kit.person(KEEPER, 556, 292, .9, look=-1), kit.person('oliver', 646, 292, .9, look=-1), kit.cat(170, 290, .6, look=1))
    lantern(s, 602, 298)
    loaf(s, 514, 304, .6)
    jar(s, 436, 304, .7)
    return s


def pages(t, num):
    s = Sheet(700, 796)
    tops, heights = (8, 262, 500), (246, 230, 288)
    for i, (title, claim, lines) in enumerate(t['pages']):
        x, y = 8 + (i % 2) * 346, tops[i // 2]
        s.rect(x, y, 338, heights[i // 2], '#fffdf6', INK, 1.8, r=6)
        s.text(x + 14, y + 26, title, bold=True, at='start', size=17)
        yy = y + 50
        for j, words in enumerate(claim):
            s.text(x + 14, yy, (t['claim'] if j == 0 else '') + words, BLUE, at='start', size=15)
            yy += 19
        s.line(x + 12, yy - 8, x + 326, yy - 8, GREY, 1.2)
        yy += 14
        for k, parts in enumerate(lines, 1):
            s.text(x + 28, yy, f'{k}.', at='end', bold=True, size=15)
            for words in parts:
                s.text(x + 36, yy, words, at='start', size=15)
                yy += 18
            s.rect(x + 310, yy - 32, 18, 18, '#fff', GREY, 1.5, r=2)
            yy += 9
    return s


def jam(t, num):
    s = Sheet(700, 250)
    s.rect(130, 190, 330, 14, '#b9a27e', INK, 2)
    for x in (160, 424):
        s.rect(x, 204, 12, 40, '#b9a27e', INK, 2)
    loaf(s, 290, 189, 1.9)
    jar(s, 286, 129, 1.6)
    s.line(388, 186, 446, 186, '#7d8791', 5)
    s.line(364, 186, 390, 186, INK, 7)
    s.rect(20, 30, 150, 64, '#fffdf6', INK, 1.6, r=3)
    for i, words in enumerate(t['slip']):
        s.text(95, 57 + i * 22, words, italic=True, size=16)
    s.add(kit.person(KEEPER, 520, 246, 1.05, look=-1), kit.person('oliver', 620, 246, 1., look=-1))
    return s


def paper(t, num):
    s = Sheet(700, 290)
    k, x, y = .8, 30, 30
    a, b = 297 * k, 210 * k
    s.rect(x, y, a, b, '#fffdf6', INK, 2.2)
    s.rect(x, y + b - b * 210 / 297, b, b * 210 / 297, SAND, INK, 2, opacity=.75)
    s.line(x, y + b, x + a, y, ORANGE, 2.6, '7 5')
    s.text(x + 8, y + 30, t['whole'], at='start', size=15)
    s.text(x + 88, y + b - 16, t['half'], at='start', size=15, bold=True)
    s.text(x + a / 2, y - 10, '297', bold=True, size=16)
    s.text(x + a + 8, y + b / 2, '210', at='start', bold=True, size=16)
    s.text(x + b / 2, y + b + 22, '210', bold=True, size=16)
    x = 400
    # the top left corner folded down: the left side now lies on the bottom edge
    s.poly([(x, y + b), (x + b, y), (x + a, y), (x + a, y + b)], '#fffdf6', INK)
    s.poly([(x, y + b), (x + b, y), (x + b, y + b)], SAND, INK)
    s.line(x, y + b, x, y, GREY, 1.6, '5 5')
    s.line(x, y, x + b, y, GREY, 1.6, '5 5')
    s.path(f'M{x + 14} {y + 16} Q{x + 96} {y + 24} {x + b - 22} {y + b - 22}', 'none', BLUE, 2.4)
    s.poly([(x + b - 12, y + b - 9), (x + b - 28, y + b - 17), (x + b - 17, y + b - 28)], BLUE, BLUE)
    s.line(x, y + b, x + b, y, ORANGE, 4)
    s.text(x + a / 2 + b / 2, y - 10, '297 − 210 = 87', size=15)
    s.text(x + b / 2, y + b + 22, '210', bold=True, size=16)
    s.text(x - 8, y + b / 2, '210', at='end', bold=True, size=16)
    # the long side, turned to lie along the crease
    s.line(x, y + b + 42, x + a, y + b + 42, INK, 3)
    s.line(x, y + b + 62, x + b * 2 ** .5, y + b + 62, ORANGE, 4)
    s.text(x - 8, y + b + 47, t['long'], at='end', size=15)
    s.text(x - 8, y + b + 67, t['crease'], ORANGE, at='end', bold=True, size=15)
    return s


def road(t, num):
    s = Sheet(700, 500)
    s.rect(0, 0, 700, 60, NIGHT)
    s.rect(0, 60, 700, 440, '#6f8772')
    s.add('<circle cx="70" cy="30" r="14" fill="#fdf6d8"/>')
    for x, y in ((140, 18), (210, 40), (300, 16), (420, 30), (500, 14), (590, 38), (660, 20)):
        s.dot(x, y, '#fdf6d8', 2)
    spots = [(380, 84), (460, 94), (545, 108), (610, 144), (500, 164), (390, 180), (270, 198), (170, 250), (300, 284), (440, 306), (580, 350), (340, 420)]
    s.path('M330 70 ' + ' '.join(f'L{x} {y}' for x, y in spots) + ' L170 490', 'none', '#cfc7b4', 14)
    for n, (x, y) in enumerate(spots, 1):
        k = .5 + n * .06
        w, h = 34 * k, 46 * k
        s.path(f'M{x - w} {y} V{y - h} Q{x} {y - h - 26 * k} {x + w} {y - h} V{y} h{-9 * k} V{y - h + 6 * k} Q{x} {y - h - 12 * k} {x - w + 9 * k} {y - h + 6 * k} V{y} z', OAK if n == 12 else '#8d8579', INK, 1.4)
        s.add(f'<circle cx="{x + w + 9 * k:.1f}" cy="{y - h:.1f}" r="{15 * k:.1f}" fill="#f6dc8c" opacity=".7"/>')
        s.dot(x + w + 9 * k, y - h, '#e8a33d', 4 * k)
        s.dot(x, y - 11 * k - 3, '#fffdf6', 12 + n * .2)
        s.text(x, y - 11 * k + 2, n, bold=True, size=round(13 + n * .3))
    s.add(kit.person('alice', 100, 490, .8, look=1), kit.person('oliver', 45, 490, .8, look=1), kit.person(KEEPER, 235, 490, .8, look=1), kit.cat(290, 488, .5, look=1))
    return s


def back(t, num):
    s = Sheet(700, 340)
    scene(s)
    s.rect(0, 250, 700, 90, GRASS)
    # the opening on the left, with the road behind it, and the wing of the gate that has swung to this side
    s.rect(14, 8, 24, 262, '#8d8579', INK, 2)
    s.rect(172, 8, 24, 262, '#8d8579', INK, 2)
    s.poly([(38, 270), (172, 270), (122, 206), (102, 206)], '#cdbf9f')
    lantern(s, 130, 226)
    s.poly([(196, 14), (486, 6), (486, 296), (196, 268)], OAK, INK)
    for x, y in ((268, 275), (340, 282), (412, 289)):
        s.line(x, 14, x, y - 2, '#2c2723', 1.4)
    s.text(214, 188, '1.', CHALK, at='start', bold=True, size=24)
    s.line(300, 226, 396, 232, '#1f1b18', 5)
    s.line(322, 225, 346, 226.5, CHALK, 5)
    s.add(kit.person('oliver', 262, 316, .95, look=-1), kit.person('alice', 420, 316, .95, look=-1), kit.person(KEEPER, 560, 318, .95, look=-1), kit.cat(110, 312, .6, look=1))
    lantern(s, 626, 326)
    return s


def draw(lang, t, num):
    play = Path(__file__).with_name('play.js').read_text()
    for title, claim, lines in t['pages']:
        for words in (title, ' '.join(claim), *(' '.join(parts) for parts in lines)):
            assert f"'{words}'" in play, words
    for n, (picture, title) in enumerate(zip((other, pages, jam, paper, road, back), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
