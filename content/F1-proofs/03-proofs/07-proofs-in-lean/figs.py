"""The six pictures of F1 3.7: the window, two doors behind "not even", the shrinking gap, one drawer, the bridge for nobody, what lies on what."""
import runpy
from pathlib import Path

from kit import person
from sheet import GREY, INK, ORANGE, SAND, Sheet, both

B = runpy.run_path(str(Path(__file__).resolve().parent.parent/'bridge.py'))
Stack, cliff, grass, PLANK, EDGE, STONE, DARK = (B[k] for k in ('Stack', 'cliff', 'grass', 'PLANK', 'EDGE', 'STONE', 'DARK'))
RED, GREEN = '#c62828', '#4d7a35'

TEXT = {
    'en': dict(
        no='no', yes='yes', sheet=['1. n is odd', '2. n² is odd', '3. n² is not even'], start='n is not even', odd='odd', neither='neither', nail='each integer is even or odd',
        have='what one has', want='what is wanted', state=[(['nothing yet'], ['for all odd m, n:', 'm + n is even']), (['m = 2k + 1', 'n = 2j + 1'], ['m + n is even']), (['witness k + j + 1'], ['nothing left'])],
        drawer='n is not even  ⇔  n is odd', first='nail 1', second='nail 2', a=('n is not even', 'n is odd'), b=('n² is odd', 'n² is not even'),
        both='even and odd', nobody='nobody', goal='n = 1000',
        stack=[('n² is not even', 'the claim'), ('n² is odd', 'line 4'), ('Not both even and odd', 'nail from 3.4'), ('n is odd', 'line 3'), ('Odd · odd is odd', 'proved in 3.2'), ('n is not even', 'the start'), ('Even or odd', 'nail from 3.5'), ('Division by 2', 'Chapter 8'), ('Even and odd', 'definitions')],
        titles=['A window with a grille in a wall of stone, a clerk behind it, a sheet with a pencil mark and the word no, and Oliver who bows',
                'From the words not even two doors lead away, odd with 7 and minus 5, and neither with one half. A plank is nailed across the second door',
                'Three states of the proof with what one has on the left and what is wanted on the right. The gap becomes smaller',
                'A drawer with the sentence not even if and only if odd. Nail 1 goes through it from left to right, nail 2 from right to left',
                'A good bridge from the bank even and odd, on which nobody stands, to the bank n equals 1000',
                'The six lines of the proof. The two nails are drawn in orange and lie on the rock']),
    'vi': dict(
        no='không được', yes='được', sheet=['1. n lẻ', '2. n² lẻ', '3. n² không chẵn'], start='n không chẵn', odd='lẻ', neither='không loại nào', nail='số nguyên nào cũng chẵn hoặc lẻ',
        have='cái đã có', want='cái cần có', state=[(['chưa có gì'], ['với mọi m, n lẻ:', 'm + n chẵn']), (['m = 2k + 1', 'n = 2j + 1'], ['m + n chẵn']), (['vật chứng k + j + 1'], ['không còn gì'])],
        drawer='n không chẵn  ⇔  n lẻ', first='đinh 1', second='đinh 2', a=('n không chẵn', 'n lẻ'), b=('n² lẻ', 'n² không chẵn'),
        both='vừa chẵn vừa lẻ', nobody='không có ai', goal='n = 1000',
        stack=[('n² không chẵn', 'điều cần chứng minh'), ('n² lẻ', 'câu 4'), ('Không vừa chẵn vừa lẻ', 'đinh từ 3.4'), ('n lẻ', 'câu 3'), ('Lẻ nhân lẻ ra lẻ', 'đã chứng minh ở 3.2'), ('n không chẵn', 'chỗ bắt đầu'), ('Chẵn hoặc lẻ', 'đinh từ 3.5'), ('Chia cho 2', 'Chương 8'), ('Chẵn và lẻ', 'định nghĩa')],
        titles=['Ô cửa có song sắt trên tường đá, phía sau là người thư ký, một tờ giấy có vết chì và hai chữ không được, và Oliver đang cúi chào',
                'Từ hai chữ không chẵn có hai cánh cửa đi ra, lẻ với 7 và âm 5, và không loại nào với một nửa. Cánh cửa thứ hai bị đóng một tấm ván ngang',
                'Ba lúc của chứng minh, bên trái là cái đã có, bên phải là cái cần có. Khoảng trống hẹp dần',
                'Ngăn kéo có câu không chẵn khi và chỉ khi lẻ. Đinh 1 đi qua từ trái sang phải, đinh 2 từ phải sang trái',
                'Cây cầu tốt đi từ bờ vừa chẵn vừa lẻ, nơi không có ai đứng, đến bờ n bằng 1000',
                'Sáu câu của chứng minh. Hai chiếc đinh vẽ màu cam và nằm trên đá']),
}


def window(s, t, num):
    s.rect(20, 10, 300, 250, STONE, DARK, 2)
    for y in (60, 110, 160, 210):
        s.line(20, y, 320, y, DARK, 1)
    for i, y in enumerate((10, 60, 110, 160, 210)):
        for x in range(60+(40 if i % 2 else 0), 320, 90):
            s.line(x, y, x, y+50, DARK, 1)
    s.rect(80, 44, 180, 150, '#3a3f4a', EDGE, 7)
    s.add('<circle cx="170" cy="108" r="24" fill="#e9c9a5"/><path d="M118 192 C118 150 146 136 170 136 C194 136 222 150 222 192 Z" fill="#5a6b7d"/>'
          '<path d="M146 100 C146 80 194 80 194 100 Z" fill="#6b4a2e"/><path d="M142 100 L198 100 L206 108 L134 108 Z" fill="#4d7a35"/>'
          '<path d="M160 121 C164 127 176 127 180 121" fill="none" stroke="#222" stroke-width="2" stroke-linecap="round"/>'
          '<path d="M162 138 L170 146 L178 138 L178 152 L170 146 L162 152 Z" fill="#d9730d"/>')
    s.dot(162, 114, INK, 2.2)
    s.dot(178, 114, INK, 2.2)
    for x in range(102, 250, 17):
        s.line(x, 48, x, 70, '#8d96a3', 4)
    s.line(86, 72, 254, 72, '#8d96a3', 5)
    s.rect(66, 194, 208, 14, PLANK, EDGE, 2)
    s.rect(100, 184, 44, 10, '#fff', INK, 1.5)
    s.line(216, 190, 246, 182, ORANGE, 4)
    s.rect(350, 34, 200, 150, '#fff', INK, 2)
    for i, words in enumerate(t['sheet']):
        s.text(366, 70+42*i, words, at='start', bold=True)
    s.line(500, 78, 532, 54, RED, 5)
    s.rect(378, 200, 144, 42, '#fbe3e0', RED, 3, r=6)
    s.text(450, 228, t['no'], bold=True, size=20, colour=RED)
    s.add('<g transform="rotate(-24 620 262)">'+person('oliver', 620, 262, 1.2, -1, 10)+'</g>')
    grass(s, 340, 690, 264)


def doors(s, t, num):
    s.rect(20, 108, 160, 50, PLANK, EDGE, 2.5, r=6)
    s.text(100, 139, t['start'], bold=True, size=17)
    s.arrow(184, 124, 262, 82, INK, 3)
    s.arrow(184, 142, 262, 186, INK, 3)
    for y, words, numbers, colour in ((14, t['odd'], '7,  −5', GREEN), (142, t['neither'], '½', GREY)):
        s.rect(270, y, 400, 112 if y < 100 else 148, SAND, r=8)
        s.rect(290, y+10, 62, 96, '#7b4a2b', EDGE, 3, r=5)
        s.dot(341, y+60, ORANGE, 4)
        s.text(376, y+38, words, at='start', bold=True, size=18, colour=colour if colour != GREY else INK)
        s.text(376, y+68, numbers, at='start', size=20)
    s.add(f'<g transform="rotate(-5 480 224)"><rect x="276" y="234" width="386" height="32" rx="4" fill="{PLANK}" stroke="{ORANGE}" stroke-width="3.5"/></g>')
    s.add(f'<text x="476" y="255" transform="rotate(-5 480 224)" text-anchor="middle" font-size="16" font-weight="600" fill="{INK}">{t["nail"]}</text>')
    s.dot(292, 266, INK, 4)
    s.dot(652, 235, INK, 4)


def gap(s, t, num):
    s.text(140, 22, t['have'], bold=True, colour=GREY)
    s.text(560, 22, '⊢  '+t['want'], bold=True, colour=GREY)
    for i, (have, want) in enumerate(t['state']):
        y, wide = 36+82*i, (200, 250, 326)[i]
        for x, w, lines, fill, edge in ((14, wide, have, '#eef4ea' if i else '#fff', GREEN if i else GREY), (686-wide, wide, want, '#dfe9f5' if i < 2 else '#fff', '#2a6fbb' if i < 2 else GREY)):
            s.rect(x, y, w, 64, fill, edge, 2.5, r=6)
            for j, words in enumerate(lines):
                s.text(x+w/2, y+(38 if len(lines) == 1 else 27+23*j), words, bold=True)
        if i < 2:
            s.line(14+wide+6, y+32, 680-wide, y+32, RED, 2, '6 6')


def drawer(s, t, num):
    s.rect(170, 98, 360, 84, PLANK, EDGE, 3, r=6)
    s.rect(190, 114, 320, 52, '#fff', EDGE, 1.5, r=4)
    s.text(350, 147, t['drawer'], bold=True, size=18)
    s.dot(350, 182, ORANGE, 8)
    for y, (a, b), left, words in ((44, t['a'], True, t['first']), (236, t['b'], False, t['second'])):
        x1, x2 = (100, 600) if left else (600, 100)
        s.rect(x1-86, y-24, 172, 44, '#fff', INK, 2, r=6)
        s.text(x1, y+4, a, bold=True)
        s.rect(x2-86, y-24, 172, 44, '#eef4ea', GREEN, 2.5, r=6)
        s.text(x2, y+4, b, bold=True)
        d = 1 if left else -1
        s.arrow(x1+92*d, y-2, x2-92*d, y-2, ORANGE, 6, head=16)
        s.text(350, y-14 if left else y+26, words, bold=True, colour='#b85c05', size=17)


def nobody(s, t, num):
    cliff(s, 0, 128, 190, 130, 1)
    cliff(s, 510, 128, 190, 130, -1)
    s.rect(150, 110, 400, 20, PLANK, EDGE, 3, r=3)
    for x in (230, 310, 390, 470):
        s.line(x, 112, x, 128, EDGE, 2)
    for x in (160, 540):
        s.line(x, 110, x, 60, EDGE, 6)
    s.path('M160 64 C280 100 420 100 540 64', stroke=EDGE, width=4)
    s.text(90, 180, t['both'], bold=True)
    s.text(608, 180, t['goal'], bold=True)
    s.add(f'<ellipse cx="80" cy="82" rx="30" ry="42" fill="none" stroke="{GREY}" stroke-width="2.5" stroke-dasharray="6 6"/>')
    s.text(80, 30, t['nobody'], italic=True, colour=GREY, size=17)
    s.add(f'<g transform="rotate(-10 350 50)"><rect x="300" y="24" width="100" height="46" rx="8" fill="#eef4ea" stroke="{GREEN}" stroke-width="3.5"/></g>')
    s.text(350, 54, t['yes'], bold=True, size=22, colour=GREEN)


def lies(s, t, num):
    p, w = Stack(s), t['stack']
    p.put('claim', 330, 10, 420, *w[0], kind='top')
    p.put('sq', 230, 98, 200, *w[1])
    p.put('nail2', 550, 98, 250, *w[2], kind='hot')
    p.put('odd', 150, 186, 170, *w[3])
    p.put('prod', 346, 186, 190, *w[4])
    p.put('start', 90, 274, 150, *w[5], kind='gone')
    p.put('nail1', 290, 274, 210, *w[6], kind='hot')
    p.put('div', 290, 362, 210, *w[7], kind='rock')
    p.put('def', 550, 362, 250, *w[8], kind='rock')
    p.on('claim', 'sq', 'nail2')
    p.on('sq', 'odd', 'prod')
    p.on('odd', 'start', 'nail1')
    p.on('nail1', 'div')
    p.on('nail2', 'def')
    p.draw()


PICTURES = [(window, 274), (doors, 300), (gap, 276), (drawer, 276), (nobody, 262), (lies, 428)]


def draw(lang, t, num):
    for n, (picture, high) in enumerate(PICTURES):
        s = Sheet(700, high)
        picture(s, t, num)
        s.save(f'{n+1:02d}', lang, t['titles'][n])


both(draw, TEXT)
