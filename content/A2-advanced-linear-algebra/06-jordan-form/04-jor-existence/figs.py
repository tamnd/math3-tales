"""The seven pictures of A2 6.4, drawn from the plate in the flat box and from the sets of the proof."""
import sys
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ALICE, BUILT, FORM, OLIVER, SHELF, SINGLE, N, shorter

sys.path.append(str(Path(__file__).parents[1]))
from stairs import DARK, bend, beside, stair

TEXT = {
    'en': dict(
        dials=['first dial', 'middle dial', 'third dial'], before='before', after='after one beat', nobody='nothing falls here', builders=['Alice', 'Oliver'],
        shelf=['at the start', '1 beat', '2 beats', '3 beats'], image='the image: r = 3, s = 2', parts=['s = 2 top steps', '2 single steps'], one='for the number 1', two='for the number −2',
        road=[('From the ground', 'nothing falls onto it'), ('From the top', 'the beat lays the rest'), ('The image', 'the set without its tops'),
              ('Back again', 'tops and single steps'), ('Jordan block', 'stretch and fall'), ('Jordan form', 'stairs on the diagonal')],
        titles=['Three dials on the left and three on the right. Two arrows go from the middle dial y to the first and the third dial on the right, which then show y. The second shows 0',
                'Two single steps with the vectors (1, 0, 0) and (0, 0, 1). Above each there is a dashed empty step with a question mark',
                'Two sets side by side. Alice: a stair with (1, 0, 1) and (0, 1, 0), and the single step (1, 0, 0). Oliver: a stair with (1, 0, 1) and (2, 1, 0), and the single step (0, 0, 1)',
                'The set 4, 2, 1 becomes 3, 1, then 2, then 1. The top steps are dashed each time',
                'On the left the stairs 2 and 1. On the right the stairs 3 and 2 with orange top steps, and two blue single steps',
                'A plate of five rows with four coloured blocks on the main diagonal: the block 1 1 over 0 1, the block 1, and two blocks −2',
                'Six steps: from the ground, from the top, the image, back again, Jordan block, Jordan form']),
    'vi': dict(
        dials=['mặt thứ nhất', 'mặt giữa', 'mặt thứ ba'], before='trước nhịp', after='sau một nhịp', nobody='chẳng có gì rơi xuống', builders=['Alice', 'Oliver'],
        shelf=['lúc đầu', '1 nhịp', '2 nhịp', '3 nhịp'], image='ảnh: r = 3, s = 2', parts=['s = 2 bậc trên cùng', '2 bậc rời'], one='ứng với số 1', two='ứng với số −2',
        road=[('Từ dưới đất', 'chẳng có gì rơi xuống'), ('Từ trên cùng', 'nhịp máy đặt phần còn lại'), ('Ảnh', 'bộ đã bỏ bậc trên cùng'),
              ('Quay trở về', 'thêm bậc trên, bậc rời'), ('Khối Jordan', 'vừa kéo giãn vừa rơi'), ('Dạng chuẩn Jordan', 'cầu thang dọc đường chéo')],
        titles=['Ba mặt số bên trái và ba mặt số bên phải. Hai mũi tên đi từ mặt giữa y sang mặt thứ nhất và mặt thứ ba bên phải, hai mặt này chỉ y. Mặt giữa bên phải chỉ 0',
                'Hai bậc rời mang vector (1; 0; 0) và (0; 0; 1). Phía trên mỗi bậc là một bậc trống nét đứt có dấu hỏi',
                'Hai bộ cạnh nhau. Alice: cầu thang có (1; 0; 1) và (0; 1; 0), cùng bậc rời (1; 0; 0). Oliver: cầu thang có (1; 0; 1) và (2; 1; 0), cùng bậc rời (0; 0; 1)',
                'Bộ 4; 2; 1 thành bộ 3; 1, rồi chỉ còn 2, rồi còn 1. Mỗi lần các bậc trên cùng vẽ nét đứt',
                'Bên trái là các cầu thang 2 và 1. Bên phải là các cầu thang 3 và 2 có bậc trên cùng màu cam, và hai bậc rời màu xanh',
                'Tấm biển năm hàng có bốn khối màu dọc đường chéo chính: khối 1 1 trên 0 1, khối 1, và hai khối −2',
                'Sáu bước: từ dưới đất, từ trên cùng, ảnh, quay trở về, khối Jordan, dạng chuẩn Jordan']),
}


def triple(v, lang):
    return '(' + ('; ' if lang == 'vi' else ', ').join(map(str, v)) + ')'


def wires(lang, t, num):
    s, y = Sheet(700, 282), [62, 142, 222]
    s.text(240, 24, t['before'], bold=True)
    s.text(460, 24, t['after'], bold=True)
    out = ['y' if any(row) else '0' for row in N]
    for i, row in enumerate(N):
        for j, c in enumerate(row):
            if c:
                s.arrow(272, y[j], 428, y[i], ORANGE, 3.5, head=14)
        for x, word in ((240, 'xyz'[i]), (460, out[i])):
            s.ring(x, y[i], 28, colour=INK, width=2.5, dash='')
            s.text(x, y[i] + 6, word, size=20, bold=True, colour=GREY if word in 'xz0' else INK)
        s.text(200, y[i] + 5, t['dials'][i], at='end', size=15)
    return s


def ground(lang, t, num):
    s = Sheet(700, 210)
    s.line(60, 172, 640, 172, DARK, 3)
    for x, v in ((140, (1, 0, 0)), (420, (0, 0, 1))):
        stair(s, x, 170, 1, 90, 40)
        s.text(x + 45, 156, triple(v, lang), size=15, bold=True)
        s.rect(x + 90, 90, 90, 80, 'none', GREY, 2)
        s.body[-1] = s.body[-1].replace('/>', ' stroke-dasharray="6 5"/>')
        s.text(x + 135, 126, '?', GREY, size=24, bold=True)
        bend(s, x + 128, 80, x + 52, 70, x + 45, 122, GREY, 2, '5 4')
        s.text(x + 90, 58, t['nobody'], size=15)
    return s


def builders(lang, t, num):
    s = Sheet(700, 200)
    for k, (low, top, single) in enumerate((ALICE, OLIVER)):
        x = 30 + 350 * k
        s.text(x + 145, 28, t['builders'][k], bold=True)
        stair(s, x, 176, 2, 90, 48)
        stair(s, x + 200, 176, 1, 90, 48)
        for px, py, v in ((x + 45, 156, low), (x + 135, 108, top), (x + 245, 156, single)):
            s.text(px, py, triple(v, lang), size=15, bold=True)
    return s


def shelf(lang, t, num):
    s, x, sizes, w, h = Sheet(700, 176), 16, SHELF, 32, 26
    for i in range(4):
        start = x
        for k in sizes:
            if k > 1:
                stair(s, x, 128, k - 1, w, h)
            a, b = x + (k - 1) * w, 128 - k * h
            s.rect(a, b, w, k * h, '#fff', GREY, 2)
            s.body[-1] = s.body[-1].replace('/>', ' stroke-dasharray="4 4"/>')
            x += k * w + 8
        s.text((start + x - 8) / 2, 156, t['shelf'][i], size=15)
        x = max(x, start + 74) + 24
        if i < 3:
            s.arrow(x - 24, 116, x + 10, 116)
            x += 22
        sizes = shorter(sizes)
    return s


def back(lang, t, num):
    s, w, h, y, x = Sheet(700, 190), 46, 36, 144, 24
    for k in BUILT:
        stair(s, x, y, k, w, h)
        x += k * w + 12
    s.text(98, 172, t['image'], size=15)
    s.arrow(194, 108, 240, 108)
    x = 262
    for k in BUILT:
        stair(s, x, y, k, w, h)
        s.rect(x + k * w, y - (k + 1) * h, w, (k + 1) * h, ORANGE, DARK, 2, opacity=.75)
        x += (k + 1) * w + 12
    s.text(388, 172, t['parts'][0], size=15)
    x += 18
    for _ in range(SINGLE):
        s.rect(x, y - h, w, h, BLUE, DARK, 2, opacity=.7)
        x += w + 12
    s.text(x - w - 18, 172, t['parts'][1], size=15)
    return s


def form(lang, t, num):
    s, sizes, spot, k = Sheet(700, 250), [len(b) for b in FORM], {}, 0
    for b, size in enumerate(sizes):
        spot |= dict.fromkeys(range(k, k + size), b)
        k += size
    s.matrix(216, 18, [[num(c) for c in row] for row in beside(*FORM)], 50, 38,
             fill=lambda i, j: (SAND, 1) if spot[i] != spot[j] else (BLUE, .3 if spot[i] == 0 else .16) if spot[i] < 2 else (ORANGE, .32 if spot[i] == 2 else .18))
    s.text(196, 88, t['one'], at='end', size=15, bold=True)
    s.text(196, 194, t['two'], at='end', size=15, bold=True)
    return s


def draw(lang, t, num):
    for i, make in enumerate((wires, ground, builders, shelf, back, form)):
        make(lang, t, num).save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 212)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
