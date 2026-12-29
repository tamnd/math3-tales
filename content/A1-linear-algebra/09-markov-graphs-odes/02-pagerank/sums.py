"""Every number of A1 9.2 that a reader can check."""
from fractions import Fraction as F

VOTES = dict(edmund=['mayor'], nell=['mayor'], sorrel=['mayor'], clara=['mayor'], bookseller=['mayor'], thomas=['baker'], mayor=['rosamund'],
             baker=['rosamund'], rosamund=['baker', 'magnus'], magnus=['boris'], boris=['magnus'])
TOWN = list(VOTES)
assert len(TOWN) == 11


def hand_on(x, votes=VOTES):
    """Each person shares out all that he holds among the people whom he has named."""
    y = dict.fromkeys(votes, F(0))
    for who, named in votes.items():
        for q in named:
            y[q] += x[who]/len(named)
    return y


def with_coin(x, votes=VOTES, follow=F(1, 2)):
    """A part goes by the votes. The rest goes into the hat, and the hat gives the same to everybody."""
    y, hat = hand_on(x, votes), (1-follow)*sum(x.values())/len(votes)
    return {p: follow*y[p]+hat for p in votes}


count = {p: sum(p in named for named in VOTES.values()) for p in TOWN}
assert {p: n for p, n in count.items() if n} == dict(mayor=5, baker=2, rosamund=2, magnus=2, boris=1) and sum(count.values()) == 12
# the rounds with the strips of paper
x = dict.fromkeys(TOWN, F(1)); rounds = []
for _ in range(60):
    x = hand_on(x); rounds.append({p: v for p, v in x.items() if v})
    assert sum(x.values()) == 11
assert rounds[0] == dict(mayor=5, baker=F(3, 2), rosamund=2, magnus=F(3, 2), boris=1)
assert rounds[1] == dict(baker=1, rosamund=F(13, 2), magnus=2, boris=F(3, 2))
assert rounds[2] == dict(baker=F(13, 4), rosamund=1, magnus=F(19, 4), boris=2)
assert rounds[3] == dict(baker=F(1, 2), rosamund=F(13, 4), magnus=F(5, 2), boris=F(19, 4))
assert rounds[4] == dict(baker=F(13, 8), rosamund=F(1, 2), magnus=F(51, 8), boris=F(5, 2))
assert [round(float(rounds[n][g]), 4) for n in (58, 59) for g in ('magnus', 'boris')] in ([3, 8, 8, 3], [8, 3, 3, 8])
# with the coin
END = dict(rosamund=F(2), mayor=F(7, 4), magnus=F(5, 3), boris=F(4, 3), baker=F(5, 4))
END |= dict.fromkeys(('edmund', 'nell', 'sorrel', 'clara', 'bookseller', 'thomas'), F(1, 2))
assert with_coin(END) == END and sum(END.values()) == 11
x = dict.fromkeys(TOWN, F(1))
for n in range(1, 13):
    x = with_coin(x)
    if n == 12:
        assert max(abs(x[p]-END[p]) for p in TOWN) < F(1, 1000)
# all strips with Clara at the start, the same end
x = {p: F(11 if p == 'clara' else 0) for p in TOWN}
for _ in range(20):
    x = with_coin(x)
assert max(abs(x[p]-END[p]) for p in TOWN) < F(1, 10000)
# without the hat there is an end with the giants alone
assert hand_on(dict.fromkeys(TOWN, F(0)) | dict(magnus=F(11, 2), boris=F(11, 2)))['boris'] == F(11, 2)


def end(votes, follow):
    x = dict.fromkeys(votes, 1.0)
    for _ in range(300):
        x = with_coin(x, votes, follow)
    return sorted(((v, p) for p, v in x.items()), reverse=True)


# with 0.85 the giants win again
web = {p: round(v, 2) for v, p in end(VOTES, .85)}
assert web['magnus'] == 3.53 and web['boris'] == 3.15 and web['rosamund'] == 1.65


# the play: with two more votes the baker can win, with one he cannot
def more(*new):
    v = {p: list(q) for p, q in VOTES.items()}
    for a, b in new:
        if b not in v[a]: v[a].append(b)
    return end(v, .5)


pairs = [(a, b) for a in TOWN for b in TOWN if a != b]
assert not [e for e in pairs if (r := more(e))[0][1] == 'baker' and r[0][0]-r[1][0] > .005]
for giant in ('magnus', 'boris'):
    r = more(('mayor', 'baker'), (giant, 'baker'))
    assert r[0][1] == 'baker' and r[0][0]-r[1][0] > .02
small = more(*((p, 'baker') for p in ('edmund', 'nell', 'sorrel')))
assert small[0][1] != 'baker'
# puzzle 1: A names B and D, B names D, C names A, D names C
four = dict(a=['b', 'd'], b=['d'], c=['a'], d=['c'])
rest = dict(a=F(8, 7), b=F(4, 7), c=F(8, 7), d=F(8, 7))
assert hand_on(rest, four) == rest and sum(rest.values()) == 4
# puzzle 2: somebody who names nobody loses paper
assert F(1, 2)+F(1, 2)*(5*F(1, 2)) == F(7, 4)
# puzzle 3: each of three friends names the other two
three = dict(p=['q', 'r'], q=['p', 'r'], r=['p', 'q'])
assert with_coin(dict.fromkeys('pqr', F(1)), three) == dict.fromkeys('pqr', F(1))
print('fine')
