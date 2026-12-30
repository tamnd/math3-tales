"""The numbers of G1 10.4: three families of districts, the shared duty at house 2.3, and Rudin's rounds on Long Street."""
from fractions import Fraction as F


def wide(n):
    """The old district of brigade n = 1, 2, 3, ...: from house -n to house n, without the ends."""
    return F(-n), F(n)


def shrinking(n):
    return F(1, n + 1), F(1, n)


def block(n):
    """The new district around house n, for each whole number n."""
    return F(n - 1), F(n + 1)


def meets(piece, room):
    return piece[0] < room[1] and room[0] < piece[1]


def has(piece, x):
    return piece[0] < x < piece[1]


def share(n, x):
    """The part of the duty of brigade n at house x."""
    return max(F(0), 1 - abs(F(x) - n))


def step(n):
    """The step of round n: a disc is one step large, and its centre needs three steps of room."""
    return F(1, 2 ** n)


def minus(pieces, holes):
    """Closed pieces [a, b] without open holes (c, d). A single place [a, a] can be left over."""
    for c, d in holes:
        out = []
        for a, b in pieces:
            if d <= a or b <= c:
                out.append((a, b))
                continue
            out += [(a, c)] if a <= c else []
            out += [(d, b)] if d <= b else []
        pieces = out
    return pieces


def rounds(brigades, last):
    """Rudin's proof on the right half of the street with the old districts (-k, k) and the queue 1, 2, 3, ...

    Brigade k is the first in the queue for the houses from k - 1 to k, without k. It gives {(round, k): (centres, new district)}."""
    out, done = {}, []
    for n in range(1, last + 1):
        now = []
        for k in range(1, brigades + 1):
            low, high = F(k - 1), k - 3 * step(n)
            centres = minus([(low, high)], done) if low <= high else []
            if centres:
                discs = [(a - step(n), b + step(n)) for a, b in centres]
                out[n, k] = centres, discs
                now += discs
        done += now
    return out, done


if __name__ == '__main__':
    tiny = [(-F(1, k), F(1, k)) for k in (2, 10, 100)]
    # (-n, n): house 0 lies in all of them; to keep only some of them does not help
    assert all(has(wide(n), 0) for n in range(1, 500))
    # (1/(n+1), 1/n): each place in at most one (and in the whole street of the head brigade), and still each room around 0 meets nearly all
    assert all(sum(has(shrinking(n), F(j, 997)) for n in range(1, 1200)) <= 1 for j in range(998))
    assert not any(has(shrinking(n), 0) for n in range(1, 500))
    assert all(sum(meets(shrinking(n), room) for n in range(1, 500)) >= 398 for room in tiny)
    # (n-1, n+1): at most three districts meet the room of one half around a house, and each lies in an old one
    for j in range(-300, 301):
        x = F(j, 60)
        near = [n for n in range(-9, 10) if meets(block(n), (x - F(1, 2), x + F(1, 2)))]
        assert 2 <= len(near) <= 3 and any(has(block(n), x) for n in range(-9, 10))
        assert sum(share(n, x) for n in range(-9, 10)) == 1
    assert [n for n in range(-9, 10) if meets(block(n), (-F(1, 2), F(1, 2)))] == [-1, 0, 1]
    assert all(wide(abs(n) + 1)[0] <= block(n)[0] and block(n)[1] <= wide(abs(n) + 1)[1] for n in range(-50, 51))
    assert [float(share(n, F('2.3'))) for n in (1, 2, 3, 4)] == [0, .7, .3, 0]
    assert share(2, F('2.3')) * 10 + share(3, F('2.3')) * 20 == 13                   # buckets of water
    # a room of 1 around a house meets the blocks (n-1, n+2) for at most five n
    assert max(sum(meets((F(n - 1), F(n + 2)), (F(j, 7) - 1, F(j, 7) + 1)) for n in range(-9, 10)) for j in range(-20, 21)) <= 5
    # Rudin's rounds on Long Street
    new, done = rounds(7, 6)
    new = {k: v for k, v in new.items() if k[1] < 7}                                # the last brigade has no neighbour to the right
    assert not [k for k in new if k[0] == 1] and not [k for k in new if k[0] > 4]
    assert new[2, 1] == ([(0, F(1, 4))], [(-F(1, 4), F(1, 2))]) and new[2, 2] == ([(1, F(5, 4))], [(F(3, 4), F(3, 2))])
    assert 1 - 3 * step(2) == F(1, 4) and 1 - 3 * step(3) == F(5, 8)               # the houses that brigade 1 can choose
    assert new[3, 1] == ([(F(1, 2), F(5, 8))], [(F(3, 8), F(3, 4))]) and new[3, 2] == ([(F(3, 2), F(13, 8))], [(F(11, 8), F(7, 4))])
    assert new[4, 1] == ([(F(3, 4), F(3, 4))], [(F(11, 16), F(13, 16))]) and new[4, 2] == ([(F(7, 4), F(7, 4))], [(F(27, 16), F(29, 16))])
    assert all(any(has(d, F(j, 64)) for d in done) for j in range(64 * 5))          # each house is served
    for (n, k), (centres, discs) in new.items():
        assert all(b <= k for _, b in discs)                                        # inside the old district
        for (m, q), (others, _) in new.items():
            if m == n and q > k:
                assert min(c[0] for c in others) - max(c[1] for c in centres) >= 3 * step(n)
    # that each cover of each metrizable space can be treated like this is thm:metz-stone; the shares in general are thm:metz-partition
    print('ok')
