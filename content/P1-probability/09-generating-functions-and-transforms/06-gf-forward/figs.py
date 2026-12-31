"""The six pictures of P1 9.6."""
import runpy
from math import comb, log10
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import UMBRELLAS, best, bound, promise, tail

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-gf-pgf') / 'figs.py'))
TEXT = {
    'en': dict(
        yes='probably', no='probably not', ink='74 prints', coin='the coin', letters='100 letters', before='chance', after='chance times 2ᵏ', at='the whole sum: 3.8', peg='number of umbrellas',
        level=['1 in 10', '1 in 100', '1 in 1,000', '1 in 10,000', '1 in 100,000', '1 in 1,000,000'], old='promise of chapter 4', lowest='best: s = 3', exact='exact chance',
        heads='number of heads', fair='fair coin', bent='after the factor, s = 3', border='border 75', best='best bound', promise='promise',
        far=['1', '1 in 10²', '1 in 10⁴', '1 in 10⁶', '1 in 10⁸', '1 in 10¹⁰', '1 in 10¹²', '1 in 10¹⁴', '1 in 10¹⁶'], a='a',
        road=[('The promise', 'only mean and variance'), ('Factors', 'sᵏ on each peg k'), ('The bound', 'G(s) divided by sᵃ'),
              ('Best s', 'the middle goes to a'), ('One factor each', 'far values: rare quickly'), ('Conditions', 'independent, finite')],
        titles=['The archivist at a table with ten piles of letters, a coin, two stamps and an ink pad',
                'Bars for the four chances, and beside them the bars after the factors 1, 2, 4 and 8',
                'A curve that falls from s = 1 to its lowest point at s = 3 and climbs again until s = 10, with a dashed line for the promise and one for the exact chance',
                'A blue hill of bars around 50 and an orange hill of bars around 75',
                'Three falling curves for the borders 50 to 90. The promise stays high, the best bound falls steeply just above the exact chance',
                'Six boxes: the promise, factors, the bound, best s, one factor each, conditions']),
    'vi': dict(
        yes='có lẽ có', no='có lẽ không', ink='đóng 74 lần', coin='đồng xu', letters='100 lá thư', before='xác suất', after='xác suất nhân 2ᵏ', at='cả tổng: 3,8', peg='số ô',
        level=['1 / 10', '1 / 100', '1 / 1000', '1 / 10 000', '1 / 100 000', '1 / 1 000 000'], old='lời hứa của chương 4', lowest='tốt nhất: s = 3', exact='xác suất đúng',
        heads='số mặt ngửa', fair='đồng xu cân đối', bent='sau khi nhân thừa số, s = 3', border='mốc 75', best='chặn trên tốt nhất', promise='lời hứa',
        far=['1', '1 / 10²', '1 / 10⁴', '1 / 10⁶', '1 / 10⁸', '1 / 10¹⁰', '1 / 10¹²', '1 / 10¹⁴', '1 / 10¹⁶'], a='a',
        road=[('Lời hứa', 'chỉ kỳ vọng và phương sai'), ('Thẻ xa nặng thêm', 'thừa số sᵏ ở mỗi mấu'), ('Chặn trên', 'G(s) chia cho sᵃ'),
              ('Số s tốt nhất', 'tâm dời đến a'), ('Mỗi lần một thừa số', 'giá trị xa hiếm đi nhanh'), ('Điều kiện', 'độc lập, hữu hạn')],
        titles=['Ông giữ kho bên bàn có mười chồng thư, một đồng xu, hai con dấu và một hộp mực',
                'Các cột cho bốn xác suất, bên cạnh là các cột sau khi nhân thừa số 1, 2, 4 và 8',
                'Đường cong đi xuống từ s = 1 đến điểm thấp nhất tại s = 3 rồi lên lại đến s = 10, có đường đứt nét cho lời hứa và cho xác suất đúng',
                'Ngọn đồi cột màu xanh quanh số 50 và ngọn đồi cột màu cam quanh số 75',
                'Ba đường đi xuống theo mốc từ 50 đến 90. Lời hứa vẫn cao, chặn trên tốt nhất xuống dốc ngay phía trên xác suất đúng',
                'Sáu ô: lời hứa, thẻ xa nặng thêm, chặn trên, số s tốt nhất, mỗi lần một thừa số, điều kiện']),
}



def stamp(s, x, y, words, w):
    s.rect(x - 5, y - 44, 10, 26, '#8a6a42', INK, 1.5, r=4)
    s.dot(x, y - 48, '#8a6a42', 9)
    s.rect(x - 26, y - 18, 52, 14, '#8a6a42', INK, 1.5, r=2)
    s.line(x, y - 57, x, y - 72, GREY, 1.5)
    s.rect(x - w / 2, y - 100, w, 28, '#fff', ONE['RED'], 2, r=3)
    s.text(x, y - 81, words, ONE['RED'], bold=True, size=15)


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 280, '#f1efe8')
    s.rect(0, 280, 700, 50, '#d9d2c2')
    s.add(kit.person(ONE['ARCHIVIST'], 60, 282, 1.05, 1, 12))
    s.rect(110, 206, 570, 12, '#8a6a42', INK, 2)
    for x in (126, 650):
        s.rect(x, 218, 12, 62, '#8a6a42', INK, 2)
    for i in range(10):
        for j in range(10):
            s.rect(392 + 28 * i, 200 - 6 * j, 24, 6, '#fff', INK, 1)
    s.text(530, 134, t['letters'], size=15)
    s.dot(104, 128, '#c79a2b', 10)
    s.text(112, 106, t['coin'], size=15)
    stamp(s, 230, 210, t['yes'], 108)
    stamp(s, 350, 210, t['no'], 108)
    s.rect(140, 190, 48, 16, '#4a5560', INK, 1.5, r=2)
    s.rect(145, 186, 38, 5, ONE['RED'], INK, 1)
    s.text(160, 174, t['ink'], size=14)
    s.save('01', lang, next(names))

    s = Sheet(700, 330)
    for i, high in enumerate((None, 2)):
        x0 = 60 + 340 * i
        s.line(x0 - 20, 270, x0 + 270, 270, GREY, 1.5)
        for k, p in enumerate(UMBRELLAS):
            v = float(p) * (2 ** k if high else 1)
            x = x0 + 66 * k + 24
            s.rect(x - 22, 270 - 82 * v, 44, 82 * v, ONE['COLOURS'][k], opacity=.85)
            s.text(x, 270 - 82 * v - 8, num(v), bold=True, size=15)
            s.text(x, 290, k, GREY, size=15)
        s.text(x0 + 124, 30, t['after' if high else 'before'], bold=True)
    s.text(350, 318, t['peg'], size=15)
    s.text(400 + 124, 54, t['at'], GREY, size=15)
    s.save('02', lang, next(names))

    s = Sheet(700, 420)
    q = Plane(80, 20, 54, 50)

    def at(x, v):
        return q(x, log10(float(v)))
    for i, words in enumerate(t['level']):
        s.line(*q(1, -i - 1), *q(10, -i - 1), PALE, 1)
        s.text(q(1, 0)[0] - 8, q(0, -i - 1)[1] + 5, words, GREY, at='end', size=14)
    s.line(*q(1, 0), *q(1, -7), GREY, 1.5)
    s.arrow(*q(1, -7), 656, 370, GREY, 1.5, head=8)
    s.text(664, 375, 's', at='start', size=15)
    for v in range(1, 11):
        s.text(q(v, 0)[0], 392, v, GREY, size=14)
    s.line(*at(1, promise(75)), *at(10, promise(75)), INK, 2, '7 6')
    s.text(q(5, 0)[0], at(1, promise(75))[1] - 8, t['old'], size=15)
    s.line(*at(1, tail(75)), *at(10, tail(75)), INK, 2, '2 5')
    s.text(q(7.5, 0)[0], at(1, tail(75))[1] - 8, t['exact'], size=15)
    s.curve([at(1 + i / 40, bound(1 + i / 40)) for i in range(361)], BLUE, 3)
    for v in (1.5, 2, 3, 4, 10):
        s.dot(*at(v, bound(v)), ORANGE if v == 3 else BLUE, 6)
    s.text(at(3, bound(3))[0] + 26, at(3, bound(3))[1] - 56, t['lowest'], bold=True, size=15)
    s.save('03', lang, next(names))

    s = Sheet(700, 320)
    q = Plane(60 - 25 * 8, 250, 8, 1900)
    s.line(50, 250, 672, 250, GREY, 1.5)
    for k in range(28, 101):
        for share, colour in ((.5, BLUE), (.75, ORANGE)):
            p = comb(100, k) * share ** k * (1 - share) ** (100 - k)
            if p > .0002:
                s.rect(q(k, 0)[0] - 3.4, q(0, p)[1], 6.8, 1900 * p, colour, opacity=.75)
    for k in range(30, 101, 10):
        s.text(q(k, 0)[0], 270, k, GREY, size=14)
    s.line(*q(74.5, 0), q(74.5, 0)[0], 48, INK, 1.8, '6 5')
    s.text(q(74.5, 0)[0], 40, t['border'], size=15)
    s.text(q(50, 0)[0], 84, t['fair'], bold=True, size=15)
    s.text(q(88, 0)[0] + 10, 66, t['bent'], bold=True, size=15 if lang == 'en' else 14)
    s.text(365, 300, t['heads'], size=15)
    s.save('04', lang, next(names))

    s = Sheet(700, 420)
    q = Plane(110 - 50 * 11, 30, 11, 19)
    for i, words in enumerate(t['far']):
        s.line(*q(50, -2 * i), *q(90, -2 * i), PALE, 1)
        s.text(102, q(0, -2 * i)[1] + 5, words, GREY, at='end', size=14)
    s.line(110, 30, 110, 362, GREY, 1.5)
    s.arrow(110, 362, 575, 362, GREY, 1.5, head=8)
    for k in range(50, 91, 10):
        s.text(q(k, 0)[0], 384, k, GREY, size=14)
    s.text(340, 410, t['a'], size=15)
    shown = [k for k in range(51, 91) if log10(float(tail(k))) > -17.2]
    low = [k for k in range(51, 91) if log10(float(bound(best(k), k))) > -17.2]
    s.curve([q(k, min(0, log10(float(promise(k))))) for k in range(51, 91)], INK, 3)
    s.curve([q(k, log10(float(bound(best(k), k)))) for k in low], ORANGE, 3)
    s.curve([q(k, log10(float(tail(k)))) for k in shown], BLUE, 3)
    s.text(556, q(0, log10(1 / 64))[1] + 5, t['promise'], at='start', bold=True)
    s.text(q(77, 0)[0], q(0, -5.7)[1], t['best'], at='start', bold=True)
    s.text(q(70.5, 0)[0], q(0, -7.6)[1], t['exact'], at='end', bold=True)
    s.save('05', lang, next(names))

    s = Sheet(700, 214)
    s.road(t['road'], w=206)
    s.save('06', lang, next(names))


if __name__ == '__main__':
    both(draw, TEXT)
