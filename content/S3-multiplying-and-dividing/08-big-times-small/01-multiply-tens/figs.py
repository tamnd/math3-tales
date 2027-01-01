"""The pictures of tale S3 8.1: twelve eggs on a cushion, a crew of 24, and twelve full racks.

The data of the scene stand below, and the asserts hold the numbers of the text.
"""
import runpy
from pathlib import Path

from landing import bundle
from market import BED, DARK, INK, WOOD, cart, cloth, donkey, guest, rack, yard
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'loading.py'))
crate, cushion, cook, sailor, loose, stack = (F[n] for n in 'crate cushion cook sailor loose stack'.split())

CRATES, RACKS, CREW, CUSHION = 4, 3, 24, 12
ALL = CRATES * RACKS
assert ALL == 12 == CUSHION and ALL * 10 == 120 == 100 + 20 and CREW > CUSHION
HOME = (4, 3)
assert HOME[0] * HOME[1] * 10 == 120

TEXT = {'en': dict(t1='Quin walks beside her donkey. He pulls a cart with a red cushion, and eggs lie on the cushion', t2='The crew looks over the rail of the ship, and the cook points at the cushion with the eggs',
                   t3='The note of the ship: four crates, and 30 eggs for each', t4='An empty crate, and racks with ten eggs each', t5='Four open crates with three racks each', t6='Above twelve eggs, below twelve racks',
                   t7='Ten racks with a line round them, and two more racks', t8='Four plates with three bundles of straws each', hundred='ten racks: 100'),
        'vi': dict(t1='Bác Quin đi cạnh chú lừa. Chú kéo chiếc xe chở một cái gối đỏ, trên gối có trứng', t2='Cả tàu nhìn qua mạn tàu, chú đầu bếp chỉ vào cái gối có trứng',
                   t3='Tờ giấy của con tàu: bốn cái thùng, mỗi thùng 30 quả trứng', t4='Một cái thùng rỗng và mấy vỉ, mỗi vỉ mười quả', t5='Bốn cái thùng mở, mỗi thùng ba vỉ', t6='Bên trên là mười hai quả trứng, bên dưới là mười hai vỉ',
                   t7='Mười vỉ có vòng khoanh quanh, và hai vỉ nữa', t8='Bốn cái đĩa, mỗi đĩa ba bó ống hút', hundred='mười vỉ: 100')}


def small_crate(x, y, k):
    """The sign for a crate on the note."""
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><rect x="-36" y="-50" width="72" height="50" rx="3" fill="{WOOD}"/><path d="M-36 -34 H36 M-36 -17 H36 M-26 -50 V0 M26 -50 V0" fill="none" stroke-width="2"/></g>'


def draw(lang, t, num):
    # 1: the cushion on its way
    s = Sheet(700, 330)
    yard(s, 250)
    s.add(cart(215, 300, 1.15), cushion(215, 300 - BED * 1.15, .74), donkey(430, 300, 1.15), guest('quin', 612, 300, 1.15, 1, -80))
    s.save('01', lang, t['t1'])

    # 2: the crew
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#dff0f4')
    s.add(f'<path d="M0 60 V330 H700 V60 Q350 96 0 60 Z" fill="#8f5b35" stroke="{INK}" stroke-width="2.6"/>')
    s.path('M0 196 H700 M0 236 H700 M0 278 H700', stroke='#5d3a20', width=2, opacity=0)
    s.rect(0, 84, 700, 56, '#4a2f1b')                           # the long opening of the lower deck, so that the second row looks out of the ship
    for i in range(CREW):
        row, column = divmod(i, 12)
        s.add(sailor(42 + 56 * column, 40 + 62 * row, 1.15, i + row))
    s.rect(0, 138, 700, 14, '#f2c230', INK, 2)
    for a in range(70, 700, 112):
        s.add(f'<circle cx="{a}" cy="256" r="13" fill="#cfe7ee" stroke="{INK}" stroke-width="2.4"/>')
    s.rect(0, 318, 700, 112, '#d7b98b')
    s.path('M0 340 H700 M0 376 H700', stroke='#b08f5e', width=2, opacity=0)
    s.add(cook(190, 410, 1.3, 1, -18), cushion(400, 414, .82))
    s.save('02', lang, t['t2'])

    # 3: the note
    s = Sheet(700, 250)
    cloth(s)
    s.add('<g transform="rotate(-2 350 125)">')
    s.rect(110, 28, 480, 194, '#fffdf7', '#8a8a8a', 2, r=4)
    s.add(''.join(small_crate(180 + 113 * i, 112, 1.15) for i in range(CRATES)), ''.join(f'<path d="M{180 + 113 * i} 124 v22" stroke="{INK}" stroke-width="2.6"/>' for i in range(CRATES)))
    for i in range(CRATES):
        s.text(168 + 113 * i, 190, '30', size=34, bold=True)
        s.add(loose(203 + 113 * i, 178, 1, .9))
    s.add('</g>')
    s.save('03', lang, t['t3'])

    # 4: one empty crate and the racks that wait (five of them, so that the answer is not there)
    s = Sheet(700, 290)
    yard(s, 110, False)
    s.add(crate(176, 262, .96, 0, 0, room=3))
    s.add(stack(522, 262, .96, 5))
    s.save('04', lang, t['t4'])

    # 5: four full crates
    s = Sheet(700, 420)
    yard(s, 110, False)
    for i in range(CRATES):
        s.add(crate(180 + 340 * (i % 2), 224 + 180 * (i // 2), .96, RACKS))
    s.save('05', lang, t['t5'])

    # 6: twelve and twelve
    s = Sheet(700, 470)
    cloth(s)
    s.add(cushion(350, 128, 1.0, CUSHION))
    s.line(40, 156, 660, 156, '#fff', 5)
    s.add(stack(182, 446, .98, ALL // 2), stack(518, 446, .98, ALL // 2))
    s.save('06', lang, t['t6'])

    # 7: ten racks and two racks, from above
    s = Sheet(700, 480)
    cloth(s)
    k = .6
    for i in range(ALL):
        rack(s, 215, 42 + 34 * i + (24 if i >= 10 else 0), k)
    assert 540 * k < 2 * 168
    s.rect(44, 20, 342, 350, 'none', '#a5401c', 4, r=14)
    s.text(400, 204, t['hundred'], at='start', size=28, bold=True)
    s.text(400, 430, '?', at='start', size=34, bold=True)
    s.save('07', lang, t['t7'])

    # 8: at home
    s = Sheet(700, 230)
    cloth(s, '#f0dfc0')
    for i in range(HOME[0]):
        x = 92 + 172 * i
        s.add(f'<ellipse cx="{x}" cy="172" rx="80" ry="34" fill="#fff" stroke="#8a8a8a" stroke-width="2.4"/><ellipse cx="{x}" cy="170" rx="62" ry="23" fill="none" stroke="#c9c9c9" stroke-width="2"/>')
        s.add(''.join(bundle(x - 50 + 50 * j, 178, .66) for j in range(HOME[1])))
    s.save('08', lang, t['t8'])


both(draw, TEXT)
