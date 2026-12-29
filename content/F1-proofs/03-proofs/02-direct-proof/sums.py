"""Every number and every claim of F1 3.2 that a reader can check."""
OLIVER, ALICE = 23, 31                                                    # the two piles of the morning
assert (OLIVER//2, OLIVER % 2, ALICE//2, ALICE % 2) == (11, 1, 15, 1)     # eleven pairs and one, fifteen pairs and one
assert OLIVER+ALICE == 54 == 2*27 and 11+15+1 == 27                       # the pairs on the deck, after the last one
assert 2*(11+15) == 52                                                    # what lay on the deck at noon

for k in range(-40, 41):
    for m in range(-40, 41):
        a, b = 2*k+1, 2*m+1
        assert a+b == 2*(k+m+1) and a*b == 2*(2*k*m+k+m)+1                # the two claims of the secret
        assert (a+b == 4*k+2) == (k == m)                                 # the plank with one letter speaks of equal piles only
        assert 2*k+2*m == 2*(k+m) and 2*k+b == 2*(k+m)+1                  # even and even, even and odd
assert 7+7 == 14 == 4*3+2 and 7+9 == 16 and 4*3+2 != 16 != 4*4+2          # the piles after lunch: 14 or 18, and there were 16
assert 7 == 2*3+1 and 9 == 2*4+1 and 16 == 2*(3+4+1)
assert 5*7 == 35 == 2*17+1 and 2*2*3+2+3 == 17                            # the tray of five rows with seven biscuits: 17 pairs and one
assert 5*(7//2) == 15 and 5//2 == 2 and 15+2 == 17                        # 15 pairs in the rows, 2 pairs in the last column

assert all((a+b+c) % 2 == 1 for a in range(1, 30, 2) for b in range(1, 30, 2) for c in range(1, 30, 2))    # puzzle 1
assert (2+4) % 4 == 2 and all((2*k+2*k) % 4 == 0 for k in range(50))      # puzzle 2: two and four are six
assert all((n+n+2) % 4 == 0 for n in range(-99, 100, 2)) and 7+9 == 16    # puzzle 3: neighbours
assert all((2*k+1)+(2*k+3) == 4*(k+1) for k in range(-50, 50))
