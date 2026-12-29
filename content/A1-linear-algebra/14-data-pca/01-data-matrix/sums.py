"""The numbers of A1 14.1: five flowers, a hundred and fifty flowers, and the average that nobody has."""
from math import dist

# The iris data of Anderson and Fisher, as in scikit-learn: 150 flowers in the order setosa, versicolor, virginica.
# Each has four numbers in tenths of a centimetre, with two digits for each number.
TEXT = (
    '51351402493014024732130246311502503614025439170446341403503415024429140249311501'
    '54371502483416024830140143301101584012025744150454391304513514035738170351381503'
    '54341702513715044636100251331705483419025030160250341604523515025234140247321602'
    '48311602543415045241150155421402493115025032120255351302493614014430130251341502'
    '50351303452313034432130250351606513819044830140351381602463214025337150250331402'
    '70324714643245156931491555234013652846155728451363334716492433106629461352273914'
    '50203510593042156022401061294714562936136731441456304515582741106222451556253911'
    '59324818612840136325491561284712642943136630441468284814673050176029451557263510'
    '55243811552437105827391260275116543045156034451667314715632344135630411355254013'
    '55264412613046145826401250233310562742135730421257294213622943135125301157284113'
    '63336025582751197130592163295618653058227630662149254517732963186725581872366125'
    '65325120642753196830552157255020582851246432532365305518773867227726692360225015'
    '69325723562849207728672063274918673357217232601862284818613049186428562172305816'
    '74286119793864206428562263285115612656147730612363345624643155186030481869315421'
    '67315624693151235827511968325923673357256730522363255019653052206234542359305118')
IRIS = [tuple(int(TEXT[8*i+2*j:8*i+2*j+2]) / 10 for j in range(4)) for i in range(150)]
FIVE = [IRIS[i - 1] for i in (1, 2, 57, 105, 150)]


def mean(rows):
    return tuple(sum(r[j] for r in rows) / len(rows) for j in range(len(rows[0])))


def centred(rows):
    m = mean(rows)
    return [tuple(a - b for a, b in zip(r, m, strict=True)) for r in rows]


assert FIVE == [(5.1, 3.5, 1.4, .2), (4.9, 3.0, 1.4, .2), (6.3, 3.3, 4.7, 1.6), (6.5, 3.0, 5.8, 2.2), (5.9, 3.0, 5.1, 1.8)]
assert [round(x, 2) for x in mean(FIVE)] == [5.74, 3.16, 3.68, 1.2]
C = [(round(r[0], 2), round(r[1], 2)) for r in centred(FIVE)]
assert C == [(-.64, .34), (-.84, -.16), (.56, .14), (.76, -.16), (.16, -.16)]
assert abs(sum(x for x, _ in C)) < 1e-9 and abs(sum(y for _, y in C)) < 1e-9
assert round(.64 + .84, 2) == round(.56 + .76 + .16, 2) == 1.48 and round(.34 + .14, 2) == round(3 * .16, 2) == .48
assert [round(x, 2) for x in mean(IRIS)] == [5.84, 3.06, 3.76, 1.2]
near = sorted((dist(r, mean(IRIS)), r) for r in IRIS)
assert near[0][1] == (5.6, 2.9, 3.6, 1.3) and round(near[0][0], 2) == .35            # nobody is nearer than this
assert all(abs(sum(c)) < 1e-9 for c in zip(*centred(IRIS), strict=True))
# at one step for a centimetre the five pebbles lie in a patch of 1.6 by 0.5 steps
assert round(6.5 - 4.9, 1) == 1.6 and round(3.5 - 3.0, 1) == .5
# puzzles
assert mean([(1, 2), (3, 4), (4, 5), (5, 8), (7, 6)]) == (4, 5)
assert centred([(1, 2), (3, 4), (4, 5), (5, 8), (7, 6)]) == [(-3, -3), (-1, -1), (0, 0), (1, 3), (3, 1)]
assert round(6 * 6.0 - sum(r[0] for r in FIVE), 1) == 7.3
if __name__ == '__main__':
    print('ok')
