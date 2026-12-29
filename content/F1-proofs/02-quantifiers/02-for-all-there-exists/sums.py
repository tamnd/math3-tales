"""Every number of F1 2.2 that a reader can check: Oliver's day, the staircases, the puzzles, the talk of Cole and the play."""
DOORS = range(1, 61)
start = 8*60
done = {d: start+10*d for d in DOORS}                        # minutes after midnight, ten minutes for each door
assert done[24] == 12*60 and done[59] == 17*60+50 and done[60] == 18*60 and len(DOORS) == 60
assert 10*60 == 10*len(DOORS) and 60//10 == 6                # ten hours, six doors in each

for n in range(1, 200):                                      # the staircases: row i has i blue squares and n+1-i yellow ones
    blue = sum(range(1, n+1)); yellow = sum(n+1-i for i in range(1, n+1))
    assert blue == yellow and blue+yellow == n*(n+1) and n*(n+1) % 2 == 0
assert [n*(n+1) for n in range(1, 6)] == [2, 6, 12, 20, 30]

months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]    # puzzle 1
assert any(m >= 28 for m in months) and all(m >= 28 for m in months)
assert [x for x in DOORS if x+1 not in DOORS] == [60]        # puzzle 3
assert [x for x in range(1, 62) if x+1 not in range(1, 62)] == [61]

assert 2**67-1 == 147573952589676412927 == 761838257287*193707721


# The play: what the opened doors settle, against every way to fill the shut ones
def settled(kind, seen, n=8):
    shut = n-len(seen)
    ends = {(any if kind == 'some' else all)(seen+[bool(k >> i & 1) for i in range(shut)]) for k in range(2**shut)}
    return ends.pop() if len(ends) == 1 else None


assert settled('some', [True]) is True and settled('every', [False]) is False
assert settled('some', [False]*7) is settled('every', [True]*7) is None
assert settled('some', [False]*8) is False and settled('every', [True]*8) is True
