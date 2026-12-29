"""The pictures of T1 6.2: the eleven windmills of 41 tiles, two mills with one shadow, and four square sails that are pushed together."""
from kit import INK, RED, WOOD, arrow, cat, person, save, text

SKY, GRASS, GRASS2, TILE, TILE2, SAIL = '#dcebf0', '#9dbb7d', '#86a868', '#d98a5b', '#7fa8c4', '#e9e0c8'
BOLD = 'font-weight="700"'


def grid(a, b, u, c, x=0, y=0, w=1.3):
    """a by b tiles of side u, flat; (x, y) is the upper left corner."""
    return ''.join(f'<rect x="{x+i*u:.1f}" y="{y+j*u:.1f}" width="{u}" height="{u}" fill="{c}" stroke="{INK}" stroke-width="{w}"/>' for i in range(a) for j in range(b))


def green(w, h, top):
    return [f'<rect width="{w}" height="{h}" fill="{SKY}"/><path d="M0 {top} C{w*.16} {top-62} {w*.3} {top-70} {w*.46} {top-14} C{w*.6} {top-86} {w*.82} {top-104} {w} {top-34} V{h} H0 Z" fill="{GRASS2}"/><rect y="{top}" width="{w}" height="{h-top}" fill="{GRASS}"/>']


def mill(m, u, x, y, flip=False, one=None, w=1.0):
    """A windmill (middle, along, outwards) with the middle of its square at (x, y). one: a single colour without lines, for the shadow."""
    a, b, c = m
    g = grid(a, a, u, one or TILE, -a*u/2, -a*u/2, 0 if one else w)
    g += ''.join(f'<g transform="rotate({90*k})">'+grid(b, c, u, one or TILE2, -a*u/2, -(a/2+c)*u, 0 if one else w)+'</g>' for k in range(4))
    if one: g = f'<g stroke="{one}" stroke-width="1">'+g.replace(f' stroke="{INK}" stroke-width="0"', '')+'</g>'
    return f'<g transform="translate({x} {y}) scale({-1 if flip else 1} 1)">{g}</g>'


def wide(m): return max(m[0]+2*m[2], 2*m[1]-m[0])


if __name__ == '__main__':
    M = [(1, 1, 10), (1, 2, 5), (1, 5, 2), (1, 10, 1), (3, 1, 8), (3, 2, 4), (3, 4, 2), (3, 8, 1), (5, 1, 4), (5, 2, 2), (5, 4, 1)]
    # ---- 1: the eleven windmills
    b, u = [], 6.4
    for row, y in ((M[:4], 82), (M[4:8], 250), (M[8:], 404)):
        for i, m in enumerate(row):
            x = 380+(i-(len(row)-1)/2)*186
            b += [mill(m, u, x, y, w=.8), text(x, y+(94 if y < 300 else 76), f'{m[0]}:  {m[1]} × {m[2]}', 21, INK, 'middle', BOLD)]
    save('1-mills.svg', 760, 494, b, 'Eleven windmills of 41 tiles each, a square in the middle and four equal sails: four with one tile in the middle, four with three by three, three with five by five')

    # ---- 2: one shadow
    b = [*green(760, 400, 150)]
    b += ['<circle cx="380" cy="58" r="30" fill="#f2cf5b"/>']
    b += [f'<g transform="translate(380 300) matrix(1 0 0 .62 0 0)">{mill((1, 5, 2), 22, 0, 0, one="#4d5b3f")}</g>']
    for x, m in ((150, (1, 5, 2)), (610, (5, 2, 2))): b += [f'<path d="M{x} 130 V292" stroke="{WOOD}" stroke-width="6"/>', mill(m, 21, x, 122, w=1.3)]
    b += [person(('oliver', dict(coat='#a2473b', hair='#c79a2b')), 126, 384, 1.0, 1, 38), person(('oliver', dict(coat='#4d7c5a', hair='#5a4632')), 634, 384, 1.0, -1, 38)]
    b += [person(('alice', dict(coat='#8a6f9e', hair='#a8492e')), 734, 392, .9, -1, -50), cat(262, 388, .8)]
    save('2-shadow.svg', 760, 400, b, 'Two children hold up two windmills, one with a single tile in the middle and one with five by five; between them lies one shadow on the grass, and it belongs to both; a girl stands alone at the edge')

    # ---- 3: four sails become a floor
    b = [mill((5, 2, 2), 26, 150, 148, w=1.4), arrow(290, 148, 362, 148, RED, 5, 16)]
    b += [grid(5, 5, 32, TILE, 392, 68, 1.4)]+[grid(2, 2, 32, TILE2, 590+(66 if i else 0), 98+(66 if j else 0), 1.4) for i in (0, 1) for j in (0, 1)]
    b += [text(150, 290, '41 = 25 + 4 · 4', 25, INK, 'middle', BOLD), text(560, 290, '41 = 25 + 16', 25, INK, 'middle', BOLD)]
    save('3-push.svg', 760, 312, b, 'Left the windmill with five by five in the middle and four sails of two by two; right the five by five floor, and beside it the four sails pushed together to a floor of four by four')

    # ---- the still picture of the play
    b = [mill(m, 17, x, 92, w=1.2) for m, x in (((1, 1, 3), 66), ((1, 3, 1), 180), ((3, 1, 1), 294))]
    b += [text(x, 184, s, 21, INK, 'middle', BOLD) for x, s in ((66, '1:  1 × 3'), (180, '1:  3 × 1'), (294, '3:  1 × 1'))]
    save('play-still.svg', 360, 200, b, 'The three windmills of 13 tiles')
