"""The pictures of S3 11.3. The cook got 5 boxes with 6 eggs each, and 7 eggs broke: 30, then 23. All numbers of her letter together make 79."""
import runpy
from pathlib import Path

import kit
from market import INK, WOOD, brace, cloth, egg_box, rack, strip, table
from sheet import Sheet, both

P = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'post.py'))
RED, rufus, sheet = (P[n] for n in 'RED rufus sheet'.split())
AGE, BOXES, SIZE, BROKEN = 61, 5, 6, 7
FIRST = BOXES * SIZE
LEFT = FIRST - BROKEN
NOTE, DARKER = '#f7dc8f', '#c79472'
TEXT = {
    'en': dict(t1='Rufus reads a letter in which the numbers 61, 5, 6 and 7 stand', t2='Five empty egg boxes, and below them 7 full racks of ten and a rack with 9 eggs',
               t3='A strip of paper whose right end is dark. The dark piece is 7, and the whole strip has a question mark.',
               t4='Five egg boxes with 6 eggs in each, and below them a strip with five equal parts of 6 and a question mark for the whole',
               t5='The five boxes again. All 6 eggs in the last box and 1 egg in the box before it are broken. On the strip below, a piece of 7 is dark.',
               t6='The cook stands in her kitchen and holds a very long sheet on which the same line stands again and again. Rain falls on an umbrella over the soup.',
               t7='A letter with the numbers 8, 3, 4 and 5',
               letter=('Dear egg market,', 'I am 61 years old, and it is raining', 'into my soup. Last Friday I got', '5 boxes with 6 eggs in each.', '7 eggs broke on the way.', 'How many can I still use?'),
               home=('I am 8 years old.', 'I had 3 bags with 4 nuts in each.', 'I have eaten 5 nuts.', 'How many do I still have?'), wish='Happy birthday!'),
    'vi': dict(t1='Chú Rufus đọc một lá thư có các số 61, 5, 6 và 7', t2='Năm hộp trứng còn trống, bên dưới là 7 vỉ đầy, mỗi vỉ mười quả, và một vỉ có 9 quả',
               t3='Một dải giấy có đầu bên phải sẫm màu. Khúc sẫm màu là 7, còn cả dải là dấu hỏi.',
               t4='Năm hộp trứng, mỗi hộp 6 quả. Bên dưới là dải giấy có năm phần bằng nhau, mỗi phần 6, và cả dải là dấu hỏi.',
               t5='Lại năm hộp trứng ấy. Cả 6 quả trong hộp cuối cùng và 1 quả trong hộp liền trước bị vỡ. Trên dải giấy bên dưới, một khúc dài 7 sẫm màu.',
               t6='Bà đầu bếp đứng trong bếp, cầm một tờ giấy rất dài, trên đó một dòng chữ lặp đi lặp lại. Mưa rơi lên cái ô che nồi súp.',
               t7='Một lá thư có các số 8, 3, 4 và 5',
               letter=('Gửi chợ trứng,', 'Tôi năm nay 61 tuổi, mưa thì cứ rơi', 'vào nồi súp. Thứ Sáu tuần trước tôi lấy', '5 hộp trứng, mỗi hộp 6 quả.', 'Dọc đường bị vỡ mất 7 quả.', 'Tôi còn dùng được bao nhiêu quả?'),
               home=('Tớ 8 tuổi.', 'Tớ có 3 túi hạt dẻ, mỗi túi 4 hạt.', 'Tớ ăn mất 5 hạt rồi.', 'Tớ còn mấy hạt?'), wish='Chúc mừng sinh nhật!'),
}


def crack(x, y, k):
    """What makes an egg a broken egg: a zigzag across it and a spot of yolk."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><ellipse cx="2" cy="14" rx="17" ry="7" fill="#f0b323" stroke="#b97a12" stroke-width="1.500"/>'
            f'<path d="M-13 -1 L-7 -7 L-3 2 L3 -7 L7 2 L13 -4" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g>')


def boxes(s, y, broken=0):
    """The five boxes of the cook. The broken eggs are the last ones."""
    places = []
    for i in range(BOXES):
        at = egg_box(s, 82 + 134 * i, y, .8)
        places += [at(r, c) for r in (1, 2) for c in (1, 2, 3)]
    assert len(places) == FIRST
    for a, b in places[FIRST - broken:] if broken else ():
        s.add(crack(a, b, .8))


def draw(lang, t, num):
    s = Sheet(700, 360)
    cloth(s, '#e9dfc4')
    s.add(rufus(92, 346, 1.75, 1, -5))
    sheet(s, 176, 30, 496, 300, t['letter'], size=25, gap=44)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 400)
    cloth(s)
    for i in range(BOXES):
        egg_box(s, 94 + 128 * i, 108, .74, 0)
    eggs = AGE + BOXES + SIZE + BROKEN
    for i in range(8):
        rack(s, 184 + 332 * (i % 2), 194 + 52 * (i // 2), .59, min(10, eggs - 10 * i))
    assert eggs == 79
    s.save('02', lang, t['t2'])

    s = Sheet(700, 230)
    cloth(s)
    u, x = 20, 50
    brace(s, x, x + FIRST * u, 84, '?', size=34)
    strip(s, x, 96, [LEFT, BROKEN], u, 60, ['', BROKEN], [NOTE, DARKER])
    s.save('03', lang, t['t3'])

    s = Sheet(700, 340)
    cloth(s)
    boxes(s, 124)
    brace(s, x, x + FIRST * u, 230, '?', size=32)
    strip(s, x, 242, [SIZE] * BOXES, u, 56, [SIZE] * BOXES)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 390)
    cloth(s)
    boxes(s, 124, BROKEN)
    brace(s, x, x + FIRST * u, 230, FIRST, size=30)
    strip(s, x, 242, [LEFT, BROKEN], u, 56, ['', BROKEN], [NOTE, DARKER])
    brace(s, x, x + LEFT * u, 310, '?', below=True, size=30)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 400)
    s.rect(0, 0, 700, 330, '#f3e6cf')
    s.rect(0, 330, 700, 70, '#b9a58a')
    s.path('M40 0 L54 22 L70 8 L86 26 L104 6 L120 18 L132 0 Z', '#bcd3de', INK, 2)
    for a, b in ((66, 46), (92, 74), (110, 40), (78, 96), (104, 104)):
        s.add(f'<path d="M{a} {b - 9} q7 10 0 14 q-7 -4 0 -14 Z" fill="#a9cbdd" stroke="#6f9fb8" stroke-width="1.6"/>')
    table(s, 120, 372, 200, 92)
    s.line(92, 150, 92, 262, '#70451d', 5)
    s.path('M14 186 Q24 122 92 116 Q160 122 170 186 Q157 176 144 186 Q131 176 118 186 Q105 176 92 186 Q79 176 66 186 Q53 176 40 186 Q27 176 14 186 Z', RED, INK, 2.4)
    s.path('M66 186 Q68 136 92 116 Q116 136 118 186', stroke=INK, width=1.8, opacity=0)
    s.line(92, 116, 92, 106, '#70451d', 5)
    s.rect(66, 226, 128, 54, '#6d7b86', INK, 2.4, r=8)
    s.add(f'<ellipse cx="130" cy="227" rx="64" ry="11" fill="#e0a04a" stroke="{INK}" stroke-width="2.4"/>')
    for a in (58, 202):
        s.path(f'M{a - 8} 246 h16', stroke=INK, width=7, opacity=0)
    s.add(kit.person(('clara', dict(coat='#4f7a5a', hair='#c9c5bd')), 330, 384, 1.9, 1, 8))
    s.rect(430, 60, 240, 340, '#fffdf4', WOOD, 2.2)
    s.path('M430 60 q-10 -2 -10 -14 q0 -12 12 -12 H658 q12 0 12 26 Z', '#efe6cf', WOOD, 2.2)
    for i in range(8):
        s.text(550, 96 + 42 * i, t['wish'], size=22)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 270)
    cloth(s)
    sheet(s, 120, 28, 460, 214, t['home'], size=26, gap=48)
    s.save('07', lang, t['t7'])


if __name__ == '__main__':
    both(draw, TEXT)
