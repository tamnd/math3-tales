"""The numbers of A2 1.7: one hand counted with turning numbers and with plain ones, the crates, the plates, small fields, the puzzles and the play."""
from itertools import product


def rank(rows, p=10007):
    """The rank, counted with a clock of p hours; the entries are small, so it is the rank with plain numbers."""
    m = [[x % p for x in r] for r in rows]; k = 0
    for j in range(len(m[0])):
        s = next((i for i in range(k, len(m)) if m[i][j]), None)
        if s is None: continue
        m[k], m[s] = m[s], m[k]; inv = pow(m[k][j], -1, p); m[k] = [x*inv % p for x in m[k]]
        for i in range(len(m)):
            if i != k: m[i] = [(a-m[i][j]*b) % p for a, b in zip(m[i], m[k], strict=True)]
        k += 1
    return k


def below(v):
    """A list of turning numbers, written with plain ones: first how far to the right, then how far up."""
    return [x for z in v for x in (int(z.real), int(z.imag))]


# The order: 3 to the right and 2 up. One number above, two numbers below, and a front hand on the rail never goes up.
assert 1*(3+2j) == 3*1+2*1j == 3+2j and all((c*(1+0j)).imag == 0 for c in range(-9, 10))

# Boards with n dials: n in front above, 2n below, and the quarter turn of a front board is the one that Forsolk puts beside it.
for n in (1, 2, 3):
    front = [[complex(i == k) for i in range(n)] for k in range(n)]
    more = [[1j*z for z in v] for v in front]
    assert rank([below(v) for v in front]) == n and rank([below(v) for v in front+more]) == 2*n
assert [2*n for n in (1, 2, 3)] == [2, 4, 6]

# The crates: 4, 2, 6 and 5 below.
assert [c/2 for c in (4, 2, 6, 5)] == [2, 1, 3, 2.5] and [c for c in (4, 2, 6, 5) if c % 2] == [5]

# The bill, and the pairs of eight and eight.
assert 8*8 == 64


def plate(z):
    """The plate of multiplying by z: the columns are z and iz."""
    a, b = below([z]), below([1j*z])
    return [[a[0], b[0]], [a[1], b[1]]]


assert plate(3+2j) == [[3, -2], [2, 3]] and plate(2-3j) == [[2, 3], [-3, 2]] and 1j*(2-3j) == 3+2j
for z, w in product((3+2j, 2-3j, 1+1j), (1, 1j, -2+5j)):
    P, (x, y) = plate(z), below([w]); assert [P[0][0]*x+P[0][1]*y, P[1][0]*x+P[1][1]*y] == below([z*w])

# The sizes of finite fields are powers of primes: 2, 3, 4, 5, 7, 8 and 9, and neither 6 nor 10.
prime = [p for p in range(2, 30) if all(p % q for q in range(2, p))]
assert sorted({p**n for p in prime for n in range(1, 5)} & set(range(2, 11))) == [2, 3, 4, 5, 7, 8, 9]
assert 8 not in {4**n for n in range(1, 4)} and 4*4 == 16

# The puzzle with two dials, and the postcard: no product of twos is three.
assert below([1+1j, 2+0j]) == [1, 1, 2, 0] and all(2**k != 3 for k in range(9))

# The bridge: the four units as plates with turning numbers keep the law on the stone, and the order counts.
mul = lambda A, B: tuple(tuple(sum(A[r][k]*B[k][c] for k in (0, 1)) for c in (0, 1)) for r in (0, 1))  # noqa: E731
E, I, J = ((1, 0), (0, 1)), ((1j, 0), (0, -1j)), ((0, 1), (-1, 0))
K, minus = mul(I, J), ((-1, 0), (0, -1))
assert mul(I, I) == mul(J, J) == mul(K, K) == mul(K, K) == minus == mul(mul(I, J), K) and mul(I, J) != mul(J, I) and mul(E, I) == I

# The play. Job 1: on the rail one never comes to 3+2i. Job 3: only 1+i leaves the rail. Jobs 4 and 5: 1 and i, both used, and nothing left.
assert 1*1+2*(1+1j) == 3+2j and [rank([below([1+0j]), below([complex(z)])]) for z in (2, -3, 1+1j)] == [1, 1, 2]
assert 1j*1+(-1)*1j == 0 and rank([below([1+0j]), below([1j])]) == 2
