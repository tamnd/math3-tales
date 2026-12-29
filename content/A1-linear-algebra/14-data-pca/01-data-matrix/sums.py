"""The numbers of A1 14.1: five flowers, their distances, their average, and their variances."""
from math import dist, sqrt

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
# Flowers 1, 2, 57, 105 and 150: sepal length, sepal width, petal length, petal width.
FIVE = [IRIS[i - 1] for i in (1, 2, 57, 105, 150)]


def mean(rows):
    return tuple(sum(c) / len(rows) for c in zip(*rows, strict=True))


def centred(rows):
    m = mean(rows)
    return [tuple(a - b for a, b in zip(r, m, strict=True)) for r in rows]


def variances(rows):
    return [sum(z * z for z in c) / (len(rows) - 1) for c in zip(*centred(rows), strict=True)]


def distances(rows):
    return [[dist(a, b) for b in rows] for a in rows]


def standardized(rows):
    return [tuple(z / sqrt(s) for z, s in zip(r, variances(rows), strict=True)) for r in centred(rows)]


if __name__ == '__main__':
    assert FIVE == [(5.1, 3.5, 1.4, .2), (4.9, 3.0, 1.4, .2), (6.3, 3.3, 4.7, 1.6), (6.5, 3.0, 5.8, 2.2), (5.9, 3.0, 5.1, 1.8)]
    m, z, v, d = mean(FIVE), centred(FIVE), variances(FIVE), distances(FIVE)
    assert [round(x, 2) for x in m] == [5.74, 3.16, 3.68, 1.2]
    # alike means close together: the two groups of Figure 5
    assert round(d[0][1], 2) == round(sqrt(.2 ** 2 + .5 ** 2), 2) == .54
    inside = [d[0][1], d[2][3], d[2][4], d[3][4]]
    across = [d[i][j] for i in (0, 1) for j in (2, 3, 4)]
    assert max(inside) < 1.5 < 3 < min(across)
    # the plank: what is missing on the left is what is over on the right, and no flower has a petal of 3.7
    petal = [round(r[2], 2) for r in z]
    assert petal == [-2.28, -2.28, 1.02, 2.12, 1.42]
    assert round(-sum(p for p in petal if p < 0), 2) == round(sum(p for p in petal if p > 0), 2) == 4.56
    assert min(abs(r[2] - m[2]) for r in FIVE) > 1
    # centring
    assert round(z[2][0], 2) == .56 and all(abs(sum(c)) < 1e-9 for c in zip(*z, strict=True))
    assert all(abs(a - b) < 1e-9 for r, q in zip(distances(z), d, strict=True) for a, b in zip(r, q, strict=True))
    # the variance of the petal length, line by line
    assert [round(p * p, 2) for p in petal] == [5.2, 5.2, 1.04, 4.49, 2.02]
    assert round(v[2] * 4, 2) == 17.95 and round(v[2], 2) == 4.49 and round(sqrt(v[2]), 2) == 2.12
    assert min(v) == v[1] and round(v[1], 3) == .053
    mm = variances([(a, 10 * b, c, e) for a, b, c, e in FIVE])
    assert round(mm[1], 1) == 5.3 and max(mm) == mm[1]  # ten times as large, a variance a hundred times as large
    # the unit decides who is alike: the distances from flower 1 in the three versions of Figure 9
    small = [(a, 10 * b, c, e) for a, b, c, e in FIVE]
    assert [[round(x, 2) for x in distances(rows)[0][1:]] for rows in (FIVE, small, standardized(FIVE))] == [
        [.54, 3.79, 5.06, 4.14], [5.0, 4.28, 7.09, 6.47], [2.19, 2.87, 4.18, 3.45]]
    assert all(dist(a, b) < 1e-9 for a, b in zip(standardized(FIVE), standardized(small), strict=True))
    assert all(abs(x - 1) < 1e-9 for x in variances(standardized(FIVE)))
    # flower 5 is nearer to flower 3 of another species than to flower 4 of its own
    assert d[4][2] < d[4][3]
    near = distances(standardized(FIVE))[4]
    assert min(near[:4]) == near[3]  # standardized, its own species is the nearest
    # one lost decimal point, the divisor 5, and the men of average height
    assert round((sum(r[2] for r in FIVE) - 5.1 + 51) / 5, 2) == 12.86 > max(r[2] for r in IRIS)
    assert round(v[2] * 4 / 5, 2) == 3.59 and .24 < 1055 / 4063 < .27
    # think about it: the worn ruler, the plank without flower 4
    worn = centred([(r[2] + .1,) for r in FIVE])
    assert all(abs(a[0] - b[2]) < 1e-9 for a, b in zip(worn, z, strict=True))
    assert round(mean([r for i, r in enumerate(FIVE) if i != 3])[2], 2) == 3.15
    print('ok')
