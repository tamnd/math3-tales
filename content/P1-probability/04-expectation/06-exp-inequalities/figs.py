"""The six pictures of P1 4.6, drawn from the slips and the promises in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import SHARP, SLIPS, ferry

BRASS, IRON, SKIN, WOOD, DARK = '#c9a24a', '#8d99a6', '#f0c9a4', '#d9b382', '#8a5a2b'
TEXT = {
    'en': dict(
        policy='Flowerpots', two=['mean 20', 'spread 10'], ask='100 or more?',
        slips=['before: together 2000', 'cut: together 1200'], zero='{} with 0', line='100 pennies', count=['88 slips', '12 slips'],
        steps='distance from the mean, in spreads', inside='at least {}',
        out='outside: at most {}', lines='2 spreads', balance='mean 20',
        know=['mean only', 'mean and spread', 'the whole board'], ferry='the chance of 50 minutes or more',
        road=[('A lost table', 'mean 20, spread 10'), ('A hundred slips', '2000 pennies in all'), ('Cut the values', 'to the line or to 0'),
              ('Square the distance', 'never below 0'), ('Divide by d squared', 'for every table'), ('How careful?', 'three weights reach it')],
        titles=['Mr Edmund with a policy that shows two numbers, an open empty cupboard, and a clerk who looks at the floor',
                'Hundred bars with the sum 2000 and a line at 100. After the cut only 12 bars of the height 100 are left',
                'A line with steps of one spread. At least 3/4 of the weight within 2 steps, 8/9 within 3, 15/16 within 4',
                'A rod with the weights 1/8, 3/4 and 1/8 at 0, 20 and 40 and a finger at 20',
                'Three bars: at most 0.4 with the mean, at most 0.22 with the spread, and in truth 0.03',
                'Six steps from a lost table to a promise that cannot be improved']),
    'vi': dict(
        policy='Chậu hoa', two=['trung bình 20', 'độ lệch chuẩn 10'], ask='Từ 100 trở lên?',
        slips=['trước: tổng cộng 2000', 'đã cắt: tổng cộng 1200'], zero='{} mảnh ghi 0', line='100 xu', count=['88 mảnh', '12 mảnh'],
        steps='khoảng cách tới trung bình, tính bằng độ lệch chuẩn', inside='ít nhất {}',
        out='ở ngoài: nhiều nhất {}', lines='2 lần độ lệch chuẩn', balance='trung bình 20',
        know=['chỉ trung bình', 'thêm độ lệch chuẩn', 'cả tấm ván'], ferry='xác suất trễ 50 phút trở lên',
        road=[('Bảng đã mất', 'chỉ còn hai con số'), ('Trăm mảnh giấy', 'cả thảy 2000 xu'), ('Cắt các giá trị', 'còn đúng vạch hoặc 0'),
              ('Lấy bình phương', 'của khoảng cách, không âm'), ('Chia cho d²', 'đúng cho mọi bảng'), ('Dè dặt tới đâu?', 'ba quả cân chạm đúng mức')],
        titles=['Ông Edmund cầm hợp đồng có hai con số, chiếc tủ mở trống không, và người thư ký nhìn xuống sàn',
                'Một trăm cột có tổng 2000 và vạch 100. Sau khi cắt chỉ còn 12 cột cao 100',
                'Trục chia theo độ lệch chuẩn. Ít nhất 3/4 trọng lượng trong 2 bước, 8/9 trong 3 bước, 15/16 trong 4 bước',
                'Thanh có các quả cân 1/8, 3/4, 1/8 ở 0, 20, 40 và ngón tay ở 20',
                'Ba cột ngang: nhiều nhất 0,4 khi biết trung bình, nhiều nhất 0,22 khi biết thêm độ lệch chuẩn, thật ra là 0,03',
                'Sáu bước, từ bảng đã mất tới một lời hứa không thể siết chặt hơn']),
}


def finger(s, x, y):
    s.path(f'M{x - 7} {y + 40}v-32q0 -8 7 -8q7 0 7 8v32z', fill=SKIN, stroke=INK, width=1.5)
    s.path(f'M{x - 3.5} {y + 12}q0 -7 3.5 -7q3.5 0 3.5 7z', fill='#fbe6d3', stroke=INK, width=1)


def weight(s, x, y, r):
    s.line(x, y, x, y + 14, INK, 1.4)
    s.path(f'M{x - r * .7:.1f} {y + 14}h{r * 1.4:.1f}l{r * .4:.1f} {2 * r:.1f}h{-2.2 * r:.1f}z', fill=IRON, stroke=INK)


def cupboard(t, num):
    s = Sheet(700, 290)
    s.line(20, 268, 680, 268, GREY, 2)
    s.rect(440, 40, 130, 228, WOOD, INK, 1.8)
    s.rect(450, 50, 110, 208, '#5b4632', INK, 1.2)
    for y in (100, 152, 204):
        s.rect(450, y, 110, 7, WOOD, INK, 1)
    s.poly([(570, 40), (618, 60), (618, 284), (570, 268)], WOOD, INK, 1.8)
    s.dot(608, 172, INK, 3)
    s.add(kit.person('edmund', 136, 246, 1.25, 1, 14), kit.person(('nell', dict(coat='#4d6b57', hair='#7a5230')), 655, 246, 1.15, -1))
    s.rect(196, 74, 190, 128, '#fffdf5', INK, 1.5, 3)
    s.text(291, 104, t['policy'], bold=True, size=18)
    s.line(214, 116, 368, 116, GREY, 1)
    s.text(291, 144, t['two'][0], BLUE, size=17)
    s.text(291, 170, t['two'][1], BLUE, size=17)
    s.text(291, 192, t['ask'], ORANGE, size=15, italic=True)
    return s


def slips(t, num):
    s = Sheet(700, 290)
    base, h = 235, .95
    for x0, k in ((40, 0), (375, 1)):
        for i, v in enumerate(SLIPS):
            v = v if k == 0 else (100 if v >= 100 else 0)
            if v:
                s.rect(x0 + i * 2.9, base - v * h, 2.9, v * h, ORANGE if v >= 100 else BLUE, opacity=.85)
            else:
                s.rect(x0 + i * 2.9 + .4, base - 3, 2.1, 3, GREY)
        n = 34 if k == 0 else 88
        assert SLIPS.count(0) == 34 and sum(x < 100 for x in SLIPS) == 88
        s.text(x0 + n * 1.45, base - 12, t['zero'].format(n), GREY, size=14)
        s.line(x0 - 6, base, x0 + 296, base, INK, 1.8)
        s.line(x0 - 6, base - 100 * h, x0 + 296, base - 100 * h, ORANGE, 1.6, '6 5')
        s.text(x0, base - 100 * h - 8, t['line'], ORANGE, at='start', size=14)
        s.text(x0 + 130, 34, t['slips'][k], bold=True)
        s.text(x0 + 126, base + 22, t['count'][0], BLUE, size=15)
        s.text(x0 + 273, base + 22, t['count'][1], ORANGE, size=15)
    s.arrow(330, 120, 362, 120, INK, 2.5)
    return s


def bands(t, num):
    s = Sheet(700, 270)
    zero, unit, y = 350, 72, 205
    s.line(zero - 4.6 * unit, y, zero + 4.6 * unit, y, INK, 2)
    for k in range(-4, 5):
        s.line(zero + k * unit, y - 6, zero + k * unit, y + 6, INK, 1.6)
        s.text(zero + k * unit, y + 26, num(k), ORANGE if k == 0 else INK, bold=k == 0)
    for k, top, words in ((2, 150, '3/4'), (3, 95, '8/9'), (4, 40, '15/16')):
        s.rect(zero - k * unit, top, 2 * k * unit, 32, BLUE, None, opacity=.1 + .06 * (5 - k), r=4)
        s.text(zero, top + 22, t['inside'].format(words), BLUE, bold=True)
        for x in (zero - k * unit, zero + k * unit):
            s.line(x, top, x, y - 8, GREY, 1.2, '4 4')
    s.text(zero, 256, t['steps'], size=15)
    return s


def sharp(t, num):
    s = Sheet(700, 254)
    y, unit, left = 88, 11, 130
    s.rect(left - 22, y - 5, 40 * unit + 44, 8, BRASS, INK, 1.2)
    for v in SHARP:
        x = left + v * unit
        s.line(x, y - 5, x, y + 3, INK, 1.4)
        s.text(x, y - 16, v, ORANGE if v == 20 else INK, bold=True)
        if v == 20:
            s.line(x, y + 3, x, y + 52, INK, 1.4)
            s.path(f'M{x - 32} {y + 52}h64l16 58h-96z', fill=IRON, stroke=INK)
            s.text(x, y + 88, '3/4', '#ffffff', bold=True)
            finger(s, x, y + 3)
            s.text(x + 18, y + 30, t['balance'], ORANGE, 'start', 15)
        else:
            weight(s, x, y + 3, 16)
            s.text(x, y + 72, '1/8', bold=True)
    s.size(left + 20 * unit + 6, 46, left + 40 * unit, 46, t['lines'], -34)
    s.size(left, 46, left + 20 * unit - 6, 46, t['lines'], -34)
    s.text(350, 232, t['out'].format('1/4'), BLUE, bold=True)
    return s


def know(t, num):
    s = Sheet(700, 222)
    s.text(218, 212, num(0), GREY, size=14)
    s.text(618, 212, num(1), GREY, size=14)
    s.text(350, 28, t['ferry'], bold=True)
    for i, (name, p) in enumerate(zip(t['know'], (.4, 200 / 900, float(ferry(50))), strict=True)):
        y = 56 + i * 46
        s.text(205, y + 21, name, at='end')
        s.rect(218, y, 400, 30, PALE, None, opacity=.5)                             # the whole track is the chance 1
        s.rect(218, y, 400 * p, 30, ORANGE if i == 2 else BLUE, None, opacity=.85)
        s.text(218 + 400 * p + 9, y + 21, ('≤ ' if i < 2 else '') + num(round(p, 2)), ORANGE if i == 2 else BLUE, at='start', bold=True)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((cupboard, slips, bands, sharp, know, way)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
