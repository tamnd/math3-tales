"""The pictures of tale S2 7.1: the ticket roll that Euclid has torn, two equal wrong answers, and the two pieces at each other.

The lengths of the strips are true: one ticket is UNIT wide. The asserts hold the numbers of the text.
"""
import runpy
from pathlib import Path

import kit
from lane import CREAM, INK, columns, kip, lane, room
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'fair.py'))
piece, roll, tag, page, stall, TICKET, TICKET_EDGE = (F[n] for n in 'piece roll tag page stall TICKET TICKET_EDGE'.split())

NEW, TORN = 604, 278
REST = NEW - TORN


def smaller_from_larger(a, b):
    """The slip: in each column the smaller digit goes from the larger one."""
    return int(''.join(str(abs(int(p) - int(q))) for p, q in zip(str(a), str(b), strict=True)))


WRONG = smaller_from_larger(NEW, TORN)
assert (REST, WRONG) == (326, 474)
assert WRONG + TORN == 752 and REST + TORN == NEW == 604 and WRONG - REST == 148
SQUARES, PIECE = 32, 13                                    # at home
assert SQUARES - PIECE == 19
UNIT = .8

TEXT = {
    'en': dict(way='en', new='new: 604', wide=138),
    'vi': dict(way='vi', new='lúc đầu: 604', wide=184),
}


def ribbon(s, d, wide=26):
    """The long torn strip that lies in loops."""
    s.path(d, stroke=TICKET_EDGE, width=wide + 5, opacity=0, extra='stroke-linejoin="round"')
    s.path(d, stroke=TICKET, width=wide, opacity=0, extra='stroke-linejoin="round"')
    s.path(d, stroke=TICKET_EDGE, width=wide - 6, opacity=0, extra='stroke-dasharray="1.8 22"')


def rows(s, left, y):
    """The new roll above, and under it the rest and the torn piece with their teeth at each other, from the same start."""
    x = 40
    piece(s, x, x + NEW * UNIT, y, 54, label=NEW)
    piece(s, x, x + left * UNIT, y + 92, 54, ('right',), label=left)
    piece(s, x + left * UNIT, x + (left + TORN) * UNIT, y + 92, 54, ('left',))
    s.line(x + NEW * UNIT, y - 14, x + NEW * UNIT, y + 164, INK, 2.5, '7 6')
    s.text(x + (left + 90) * UNIT, y + 128, TORN, size=24, bold=True)


def draw(lang, t, num):
    s = Sheet(700, 420)
    lane(s, 150, houses=False)
    stall(s, 260, 350, 1.05)
    s.add(roll(235, 245, .82), tag(175, 226, t['new'], .8, t['wide']))
    s.add(kip(360, 91, .9, -1))
    ribbon(s, 'M420 392 H520 Q590 392 590 372 Q590 352 520 352 H480 Q440 352 440 334 Q440 316 490 316 H540')
    piece(s, 392, 428, 377, 30, ('left',))
    s.rect(420, 380, 12, 24, TICKET)
    s.add(kit.cat(505, 322, 1.25, look=-1), kit.person('alice', 640, 372, 1.5, -1, -20), kit.person('oliver', 58, 388, 1.5, 1, 15))
    s.save('01', lang, 'The ticket stall with a roll whose end is torn, a long loose strip on the ground, and a black cat on it')

    s = Sheet(700, 300)
    room(s, 110)
    s.add(roll(130, 250, 1.35), tag(130, 48, t['new'], 1, t['wide']))
    piece(s, 330, 660, 170, 62, ('left',), step=33)
    s.add(tag(495, 135, TORN))
    s.save('02', lang, 'The roll with a torn end, and the strip with one torn end and one straight end')

    s = Sheet(700, 290)
    for x in (70, 410):
        page(s, x, 50, NEW, TORN, '−', WRONG, t['way'])
    s.save('03', lang, 'Two pages of the squared book with the same work and the same answer')

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dff0f4')
    s.rect(0, 250, 700, 110, '#ecdcb4')
    s.add(kit.person('oliver', 84, 330, 2, 1, -4), kit.person('alice', 608, 330, 2, -1, 0))
    piece(s, 210, 400, 176, 62, ('right',), label='')
    s.text(325, 218, WRONG, size=30, bold=True)
    s.add(f'<g stroke="{TICKET_EDGE}" stroke-width="2.6"><circle cx="210" cy="246" r="70" fill="{TICKET}"/>' + ''.join(f'<circle cx="210" cy="246" r="{r}" fill="none" stroke-width="1.5"/>' for r in (61, 52, 43, 34)) + f'<circle cx="210" cy="246" r="22" fill="{CREAM}"/></g>')
    piece(s, 400, 560, 176, 62, ('left',), label=TORN, size=30)
    s.save('04', lang, 'Oliver holds the rest with 474 on it, and Alice brings the torn piece with 278 to its torn edge')

    s = Sheet(700, 230)
    rows(s, WRONG, 40)
    s.save('05', lang, 'Above the roll when it was new, below the two pieces together, which are longer')

    s = Sheet(700, 270)
    columns(s, 232, 26, NEW, TORN, '−', t['way'], size=54, word='nhớ' if lang == 'vi' else '')
    s.save('06', lang, 'The work once more, and now with opened bundles')

    s = Sheet(700, 230)
    rows(s, REST, 40)
    s.save('07', lang, 'Above the roll when it was new, below the two pieces together')

    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#f3ead8')
    s.rect(0, 190, 700, 60, '#cfa673')
    w = 19
    piece(s, 30, 30 + PIECE * w, 60, 58, ('right',), step=w)
    a, b = 320, 320 + (SQUARES - PIECE) * w
    piece(s, a, b - 1, 60, 58, ('left',), step=w)
    s.rect(30, 145, 46, 34, CREAM, INK, 2, r=4)
    s.text(53, 170, '32', size=24, bold=True)
    s.save('08', lang, 'A paper strip with squares, torn in two')


both(draw, TEXT)
