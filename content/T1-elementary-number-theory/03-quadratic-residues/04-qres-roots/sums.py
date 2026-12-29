"""The numbers of T1 3.4: the short cut of Oliver, the way back in the hall of 41, and the same way in the hall of 281."""


def calls(a, p): return [x for x in range(1, p) if (x*x-a) % p == 0]
def small(z, q, p): return [pow(z, q*i, p) for i in range((p-1)//q)]


def way_back(a, z, p):
    """The start, the mistake, its place on the small dial, and the root."""
    q = p-1
    while q % 2 == 0: q //= 2
    dial = small(z, q, p)
    x, t = pow(a, (q+1)//2, p), pow(a, q, p)
    place = dial.index(t)
    assert x*x % p == a*t % p and place % 2 == 0
    root = x*dial[(len(dial)-place)//2 % len(dial)] % p
    assert root*root % p == a
    return x, t, place, root


# the short cut in the halls of 23 and 31
assert pow(2, 6, 23) == 18 == 23-5 and 2**6 == 64 == 2*23+18 and 2**8 == 256 == 8*31+8 and calls(2, 31) == [8, 23]
assert 24//4 == 6 and 32//4 == 8 and 42/4 == 10.5
for p in (q for q in range(3, 300, 4) if all(q % d for d in range(2, q))):
    for a in range(1, p):
        if calls(a, p): assert pow(a, (p+1)//4, p) in calls(a, p)
# the hall of 41
assert [5+41*k for k in range(1, 5)] == [46, 87, 128, 169] and 13*13 == 169 and calls(5, 41) == [13, 28] and calls(2, 41) == [17, 24]
assert 5**3 == 125 == 3*41+2 and 5*9 == 45 == 41+4 and 9*9 == 81 == 41+40
assert 3**5 == 243 == 5*41+38 and small(3, 5, 41) == [1, 38, 9, 14, 40, 3, 32, 27] and pow(3, 20, 41) == 40
assert way_back(5, 3, 41) == (2, 9, 2, 28) and 28*28 == 784 == 19*41+5
# the hall of 281
assert all(281 % d for d in range(2, 17)) and 280 == 8*35 and 140*140 == 19600 == 69*281+211 and calls(5, 281) == [75, 206]
assert way_back(5, 3, 281) == (277, 228, 2, 75) and 277 == 281-4 and 5*228 == 1140 == 4*281+16
assert small(3, 35, 281) == [1, 60, 228, 192, 280, 221, 53, 89] and 4*192 == 768 and 3*281-768 == 75
assert 75*75 == 5625 == 20*281+5 and 75 == 5*15
assert 281 % 8 == 1 and pow(3, 140, 281) == 280
# the puzzles: 3 modulo 23, 2 modulo 41, a wrong helper
assert pow(3, 6, 23) == 16 and 16*16 == 256 == 11*23+3 and calls(3, 23) == [7, 16] and 3**6 == 729 == 31*23+16
assert way_back(2, 3, 41) == (8, 32, 6, 8*38 % 41) and 8*38 == 304 == 7*41+17
assert 17*17 == 289 == 7*41+2 and 2**5 == 32
assert small(5, 5, 41)[:5] == [1, 9, 40, 32, 1]
# the experiment
assert [pow(2, k, 13) for k in range(12)] == [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7]
# the play: every gate of 41 that opens
for a in range(2, 41):
    if calls(a, 41): way_back(a, 3, 41)
print('T1 3.4 ok')
