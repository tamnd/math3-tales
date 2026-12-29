"""F1 1.6: the paper of the small window, step by step, and the four papers of the play."""
from itertools import product

YES = (True, False)


def imp(p, q): return not (p and not q)


# a night: platform, points stuck, lamp burns, stove at platform 1 lit, wind from the north
nights = list(product((1, 2, 3), YES, YES, YES, YES)); assert len(nights) == 48
lamp = lambda x: imp(x[1], x[2])                    # noqa: E731
board = lambda x: x[0] == 2 or x[1]                 # noqa: E731
stove = lambda x: imp(x[0] == 1, x[3])              # noqa: E731
wind = lambda x: imp(x[4], x[0] != 3)               # noqa: E731
dark = lambda x: not x[2]                           # noqa: E731
free = lambda x: not x[1]                           # noqa: E731
two = lambda x: x[0] == 2                           # noqa: E731


def follows(paper, line, all_=nights): return all(imp(all(p(x) for p in paper), line(x)) for x in all_)


# the nine words jump: with the lamp alone, and with the lamp and one sign, nothing follows about the platform
assert len('It is platform 2, because the lamp is out.'.split()) == 9
assert len('Là sân ga số 2, vì đèn không sáng.'.split()) == 9
assert not follows([dark], two) and not follows([dark, lamp], two) and not follows([dark, board], two)
# "platform 1, because the lamp is out" gets a no as well, and there the end is even false on Saturday
assert not follows([dark], lambda x: x[0] == 1) and follows([dark, lamp, board], lambda x: x[0] != 1)
# the three lines of Oliver: each one needs only the line before it and one sign
assert follows([dark, lamp], free) and follows([free, board], two)
# the longer paper, in words
en = ['The red lamp does not burn. We have seen it.', 'So the points are not stuck. From 1, and the sign at the points.',
      'So the train leaves from platform 2. From 2, and the board in the middle.']
assert sum(len(z.split()) for z in en) == 39
vi = ['Đèn đỏ không sáng. Chúng cháu đã nhìn thấy.', 'Vậy ghi không bị kẹt. Theo dòng 1 và tấm biển ở chỗ bẻ ghi.',
      'Vậy tàu chạy từ sân ga số 2. Theo dòng 2 và tấm bảng ở giữa.']
print('words of the long paper in Vietnamese:', sum(len(z.split()) for z in vi))

# the paper of Dovenn and the paper of his sister: valid, and with a letter that neither has written the first line is false
pairs = list(product(YES, YES))                     # (forgiven, written)
assert all(imp(imp(f, w) and not w, not f) for f, w in pairs)
forgiven, written = True, False
assert not imp(forgiven, written)                   # the first line is false on the real night
assert not (not forgiven)                           # and so is the last one


def holds(paper, line, all_): return any(follows([a, b], line, all_) for a in paper for b in paper)


def play(given, more, goal, all_):
    """What the clerk of the play can be made to accept, and the smallest number of own lines."""
    seen, layer, n = {frozenset()}, [frozenset()], 0
    lines = {**more, 'goal': goal}
    while layer:
        new = []
        for own in layer:
            if 'goal' in own: return n
            for k, f in lines.items():
                if k not in own and holds(given+[lines[o] for o in own], f, all_):
                    s = own | {k}
                    if s not in seen: seen.add(s); new.append(s)
        layer, n = new, n+1
    return None


at = lambda k: (lambda x: x[0] == k)                # noqa: E731
off = lambda k: (lambda x: x[0] != k)               # noqa: E731
lit, stuck, always = (lambda x: x[3]), (lambda x: x[1]), (lambda x: True)
assert play([lamp, board, dark, stove, lit], {'1': at(1), 's': stuck, 'f': free, 'n3': off(3)}, two, nights) == 2
assert play([always, stove, wind, lambda x: not x[3], lambda x: x[4]], {'f': free, 'n3': off(3), '3': at(3), 'n1': off(1)}, two, nights) == 3
third = [lamp, board, stove, lambda x: x[2], lit]
assert play(third, {'s': stuck, 'n2': off(2), 'f': free, 'n3': off(3)}, at(1), nights) is None
assert {x[0] for x in nights if all(p(x) for p in third)} == {1, 2, 3}
mornings = list(product(YES, YES, YES, YES))        # fish eaten, sleeps, stove lit, smoke
fish = [lambda x: imp(x[0], x[1]), lambda x: imp(x[1], x[2]), lambda x: imp(x[2], x[3]), lambda x: not x[3]]
assert play(fish, {'z': lambda x: x[1], 'nw': lambda x: not x[2], 'nz': lambda x: not x[1]}, lambda x: not x[0], mornings) == 3

# puzzle 1: Sunday and the baker. The third line does not follow
days = [d for d in product(YES, YES) if imp(*d)]    # (Sunday, baker shut)
assert any(shut and not sunday for sunday, shut in days)
# puzzle 2: the kettle, Dovenn gets up, the pencils are straight
house = list(product(YES, YES, YES))
kettle = [lambda x: imp(x[0], x[1]), lambda x: imp(x[1], x[2]), lambda x: not x[2]]
assert not holds(kettle, lambda x: not x[0], house) and holds(kettle, lambda x: not x[1], house)
assert holds(kettle+[lambda x: not x[1]], lambda x: not x[0], house)
print('steps ok; the papers of the play need 2, 3, none and 3 own lines')
