"""The six pictures of F1 2.6: three parcels, the mill, two orders, the statement line by line, the two questions, and what lies on what."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ORDERS, answer

planks = runpy.run_path(str(Path(__file__).parents[1] / 'street.py'))['planks']
PARCEL, MILL = '#f0dcc0', '#dbe7f2'
TEXT = {
    'en': dict(
        witness='witness', reason='reason', missing='missing', yes='yes', no='no', wrong='7 · 7 = 49', eight='8 · 8 = 64', mill='the mill', arbitrary='an arbitrary x', parcel='parcel',
        first='1. x comes in', then='2. the parcel is tied up', tied='1. the parcel is tied up', later='2. x comes in', known='x is known', unknown='x? nobody has called it',
        steps=['¬ ∃ y, ∀ x, x + y = 0', '∀ y, ∃ x, x + y ≠ 0', '∃ x, x + y ≠ 0', '1 - y'],
        words=['no y works for all x', 'each y has an x that breaks it', 'y is here now: find the x', '(1 - y) + y = 1, not 0'], commands=['push Not', 'intro y', 'exact'],
        meant=('what was meant', 'nobody else gets in'), stated=('the statement', 'one cut opens it'), proved=('the proof', 'b = c'), clerk='Does the proof fit?', we='Did we mean that?', here='in front of the grille: we', there='behind the grille: the clerk',
        planks=[[(20, 330, 'For each x there is a y', 'a mill that makes parcels'), (350, 330, 'There is one y for all x', 'a parcel with a mill in it')],
                [(20, 330, '"For all" is a function', 'the mill'), (350, 330, '"There is" is a pair', 'the parcel')],
                [(20, 660, 'One uses only names that have been called', 'read from the left')]],
        titles=['Three parcels. With 7 and the reason 7 times 7 is 49: yes. With 8, whose square is 64: no. With 7 and no reason: no',
                'A mill. The numbers 5, 0 and -3 go in at the top, and parcels with the witnesses -5, 0 and 3 come out',
                'Above, x goes into the mill and then a parcel with -x is made. Below, a parcel with -x is closed first and x comes only afterwards',
                'Four boxes one under the other, joined by the commands push Not, intro y and exact',
                'Three boxes: what was meant, the statement, the proof. The clerk behind the grille compares the last two, and we compare the first two',
                'Planks: at the bottom only names that have been called, then the function and the pair, on top the two orders']),
    'vi': dict(
        witness='vật chứng', reason='lý do', missing='thiếu', yes='được', no='không', wrong='7 · 7 = 49', eight='8 · 8 = 64', mill='cối xay', arbitrary='một x tùy ý', parcel='gói',
        first='1. x bước vào', then='2. buộc gói lại', tied='1. buộc gói lại', later='2. x bước vào', known='đã biết x', unknown='x nào? chưa ai gọi',
        steps=['¬ ∃ y, ∀ x, x + y = 0', '∀ y, ∃ x, x + y ≠ 0', '∃ x, x + y ≠ 0', '1 - y'],
        words=['không y nào dùng được cho mọi x', 'mỗi y có một x làm nó kẹt', 'y đã ở đây: hãy tìm x', '(1 - y) + y = 1, khác 0'], commands=['push Not', 'intro y', 'exact'],
        meant=('điều muốn nói', 'không ai khác vào được'), stated=('mệnh đề', 'một kiểu mở được'), proved=('chứng minh', 'b = c'), clerk='Chứng minh có khớp không?', we='Có phải ý mình không?', here='trước song sắt: chúng ta', there='sau song sắt: người thư ký',
        planks=[[(20, 330, 'Với mỗi x, tồn tại y', 'cối xay làm ra những cái gói'), (350, 330, 'Có một y dùng cho mọi x', 'một gói, bên trong có cối xay')],
                [(20, 330, '"Với mọi" là một hàm', 'cái cối'), (350, 330, '"Tồn tại" là một cặp', 'cái gói')],
                [(20, 660, 'Chỉ dùng những cái tên đã được gọi', 'đọc từ trái sang phải')]],
        titles=['Ba cái gói. Có 7 và lý do 7 nhân 7 là 49: được. Có 8, bình phương là 64: không. Có 7 mà không có lý do: không',
                'Một cái cối xay. Các số 5, 0 và -3 đi vào ở trên, và rơi ra những gói có vật chứng -5, 0 và 3',
                'Ở trên, x vào cối rồi mới có gói chứa -x. Ở dưới, gói chứa -x buộc trước, sau đó x mới tới',
                'Bốn khung nối nhau từ trên xuống bằng các lệnh push Not, intro y và exact',
                'Ba khung: điều muốn nói, mệnh đề, chứng minh. Người thư ký sau song sắt so hai khung cuối, còn ta so hai khung đầu',
                'Những tấm ván: dưới cùng là chỉ dùng tên đã được gọi, rồi đến hàm và cặp, trên cùng là hai thứ tự']),
}


def parcel(s, x, y, w, h, left, right='', empty=False):
    """A tied parcel. Its left part holds the witness, its right part the reason."""
    s.rect(x, y, w, h, PARCEL, INK, 2, r=5)
    cut = x + w * (.36 if right or empty else 1)
    if right or empty:
        s.line(cut, y, cut, y + h, ORANGE, 2.5)
        s.text((cut + x + w) / 2, y + h / 2 + 6, right, bold=True, size=15)
    s.text((x + cut) / 2, y + h / 2 + 7, left, bold=True, size=19)
    s.path(f'M{x + w / 2} {y}c-26 -20 -30 2 0 0c30 2 26 -20 0 0', stroke=ORANGE, width=2.5)


def three(t):
    s = Sheet(700, 210)
    for i, (n, reason, good) in enumerate(((7, t['wrong'], True), (8, t['eight'], False), (7, '', False))):
        x = 22 + i * 226
        parcel(s, x, 34, 204, 72, n, reason, empty=not reason)
        s.text(x + 37, 128, t['witness'], size=14)
        s.text(x + 139, 128, t['reason'] if reason else t['missing'], INK if reason else ORANGE, size=14, bold=not reason)
        s.rect(x + 62, 150, 80, 40, '#fff', BLUE if good else ORANGE, 2.5, r=20)
        s.text(x + 102, 176, t['yes'] if good else t['no'], BLUE if good else ORANGE, bold=True, size=17)
    return s


def machine(s, x, y, words, w=170, h=96, more=''):
    s.poly([(x + w / 2 - 54, y - 34), (x + w / 2 + 54, y - 34), (x + w / 2 + 24, y), (x + w / 2 - 24, y)], MILL, INK, 2)
    s.rect(x, y, w, h, MILL, INK, 2, r=8)
    s.text(x + w / 2, y + 27, words, bold=True)
    if more:
        s.text(x + w / 2, y + 50, more, BLUE, bold=True)
        return
    s.ring(x + w / 2 - 20, y + 62, 19, colour=GREY, width=5, dash='')
    s.ring(x + w / 2 + 22, y + 62, 19, colour=GREY, width=5, dash='')


def mill(t):
    s = Sheet(700, 372)
    for i, x in enumerate(ORDERS):
        cx = 120 + i * 230
        s.dot(cx, 32, BLUE, 19)
        s.text(cx, 38, x, '#fff', bold=True)
        s.arrow(cx, 54, cx, 90, INK, 2.5)
        machine(s, cx - 85, 124, 'x  →  -x')
        s.arrow(cx, 224, cx, 262, INK, 2.5)
        y = answer(x)
        parcel(s, cx - 104, 284, 208, 58, y, f'{x} + {f"({y})" if y < 0 else y} = 0')
    return s


def orders(t):
    s = Sheet(700, 370)
    s.text(150, 28, t['first'], bold=True)
    s.text(530, 28, t['then'], bold=True)
    s.dot(40, 108, BLUE, 19)
    s.text(40, 114, 'x', '#fff', italic=True, bold=True, size=18)
    s.path('M60 100C90 40 120 44 145 60', stroke=INK, width=2.5)
    s.arrow(140, 56, 150, 66, INK, 2.5)
    machine(s, 66, 100, t['mill'], h=66, more=t['known'])
    s.arrow(240, 130, 416, 130, INK, 3)
    parcel(s, 426, 100, 210, 62, '-x', 'x + (-x) = 0')
    s.line(20, 192, 680, 192, GREY, 1.5, '6 5')
    s.text(150, 226, t['tied'], bold=True)
    s.text(530, 226, t['later'], bold=True)
    parcel(s, 46, 262, 210, 62, '-x', '?')
    s.text(151, 350, t['unknown'], ORANGE, bold=True)
    s.arrow(500, 294, 352, 294, GREY, 3, '7 6')
    for k in (-1, 1):
        s.line(310, 294 - 13 * k, 336, 294 + 13 * k, ORANGE, 4)
    s.dot(530, 294, BLUE, 19)
    s.text(530, 300, 'x', '#fff', italic=True, bold=True, size=18)
    return s


def steps(t):
    s = Sheet(700, 398)
    for i, (sign, words) in enumerate(zip(t['steps'], t['words'], strict=True)):
        y = 14 + i * 100
        if i < 3:
            s.rect(20, y, 640, 58, SAND, INK, 1.8, r=8)
            s.arrow(170, y + 60, 170, y + 96, ORANGE, 3)
            s.text(192, y + 85, t['commands'][i], ORANGE, at='start', bold=True)
            s.text(40, y + 36, sign, at='start', bold=True, size=18)
            s.text(640, y + 35, words, at='end')
        else:
            parcel(s, 60, y + 4, 380, 60, sign, words)
    return s


def questions(t):
    s = Sheet(700, 218)
    s.rect(262, 12, 424, 196, '#e9edf1', INK, 2, r=6)
    for i in range(3):
        s.line(276 + 12 * i, 12, 276 + 12 * i, 208, '#6f7680', 4)
    for x, w, name, line in ((12, 186, *t['meant']), (320, 160, *t['stated']), (560, 118, *t['proved'])):
        s.rect(x, 72, w, 74, '#fdf8e8', INK, 1.8, r=5)
        s.text(x + w / 2, 104, name, bold=True, size=15)
        s.text(x + w / 2, 128, line, size=14)
    s.arrow(556, 109, 486, 109, BLUE, 3.5)
    s.text(521, 50, t['clerk'], BLUE, bold=True, size=15)
    s.arrow(202, 109, 258, 109, ORANGE, 3.5)
    s.arrow(258, 109, 202, 109, ORANGE, 3.5)
    s.text(130, 50, t['we'], ORANGE, bold=True, size=15)
    s.text(130, 178, t['here'], size=14)
    s.text(500, 178, t['there'], size=14)
    return s


def lies(t):
    s = Sheet(700, 212)
    planks(s, t['planks'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((three, mill, orders, steps, questions, lies), t['titles'], strict=True), 1):
        picture(t).save(f'{n:02d}', lang, title)


both(draw, TEXT)
