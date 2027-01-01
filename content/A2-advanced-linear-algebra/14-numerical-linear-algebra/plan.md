# Plan: Near Enough

A2, Chapter 14, sections 14.1 to 14.6 and the workshop. This page is for writers. The place is the signal cabin beside the shaft of the lift. The guest is Gilmirk, the signaller: round, in no hurry, and content with near enough. In the cabin stands the counting engine. It keeps three digits of each number.

The question of the chapter: the numbers of the other chapters were exact. What are they worth if the engine keeps three digits only? The answer: a good method gives the exact answer to a question that lies near ours, and one can say how near.

## The rule of the engine

The engine calculates each single sum, difference, product or quotient exactly. Then it keeps the three first digits and rounds to the nearest number that it can show. If two such numbers are equally near, it takes the larger one in size. Each number that a tale gives as a result of the engine comes from the function `fl` in its `sums.py`, which rounds after each operation.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 14.1 Floating point | The engine keeps a fixed number of digits and the place of the point | A machine for sums is exact | One third is 0.333, and three of them make 0.999 |
| 14.1 | The gap between neighbours grows with the number, so the error is a fixed part of the number: at most $u$ | The gap is the same for all numbers | Three rulers with the same marks |
| 14.1 | A small number can vanish beside a large one, a hundred times in a row. Small first is better | An error that nobody sees stays small | A cast wheel, a hundred boxes of screws and a lift that does not go up |
| 14.1 | Each operation gives a factor $1+\delta$. After $n$ of them the factor is within $nu/(1-nu)$ of 1 | Errors can add up to anything, or they always cancel | A ticket that is stamped at each gate |
| 14.1 | A subtraction of near numbers makes an old error visible | The subtraction makes the error | Two wheels of 1234 and 1226 kilograms |
| 14.1 | The result is exact for slightly changed data | A wrong answer is only wrong | A wheel of 996 kilograms |
| 14.2 Backward stability | The same system in two orders gives (0, 1) and (1, 1) | The order of the lines does not matter to an engine | Two slips of paper that change places |
| 14.2 | Forward error: how far is the answer. Backward error: how far is the question that it answers | There is only one way to be wrong | The right soup for the next table |
| 14.2 | Backward stable: for each input the answer is exact for an input that differs by a small multiple of $u$ | Good means close to the true answer | The plate with 1.0001 |
| 14.2 | Forward error is at most about the condition number times the backward error | A stable method makes each problem harmless | The two rods of Chapter 13 |
| 14.2 | Partial pivoting keeps the multipliers at 1 or less. The numbers can still double at each step, but this is rare, and nobody has a full reason | Exchange lines, and all is proved safe | The column 1, 2, 4, 8 |
| 14.2 | Turns and mirrors do not enlarge an error, so QR is backward stable | | On trust, with the source |
| 14.2 | Accurate and backward stable are two things | Each good answer answers a near question | A table of products with two rows that are no longer multiples |
| 14.3 The QR algorithm | $A=QR$, then $RQ=Q^{\mathsf T}AQ$: the same machine, seen after a turn, so the eigenvalues stay | One finds eigenvalues by solving the characteristic equation | Oliver puts the works of the bell together in the wrong order |
| 14.3 | The turns collect the powers of $A$, and the first arrow goes to the eigenvector of the largest eigenvalue | It works by accident | The arrows (2, 1), (5, 4), (14, 13) |
| 14.3 | The corner shrinks with the ratio of the two sizes | It is always quick | A table of rounds |
| 14.3 | A shift near an eigenvalue makes it quick. One shift can stall, and the shift of Wilkinson does not | | A plate with 2 taken off the diagonal |
| 14.3 | First make zeros in a finite number of mirrors, one row below the diagonal. No finite list of steps reaches the triangle in general | One could finish with mirrors | A map of zeros, and Niels Abel |
| 14.3 | Equal sizes: a quarter turn never settles with real shifts | | A plate that comes back for ever |
| 14.4 Krylov methods | A huge plate with few numbers in each row can be used without being written down: only knocks | One must have the plate to know its numbers | A wall with one hole for a push and one for the answer |
| 14.4 | $b,Ab,A^2b,\dots$ span the Krylov space. The first answer that depends on the earlier ones gives the recipe | | (1, 1, 1), (1, 2, 3), (1, 4, 9), (1, 8, 27) |
| 14.4 | A knock without a part of some eigenvector never hears it | One knock tells all | The knock (1, 1, 0) |
| 14.4 | The answers lean to one direction, so make each new one orthogonal at once: Arnoldi, Lanczos | More knocks always bring more | All answers look alike to three digits |
| 14.4 | The small plate has the Ritz values, and they find the outer eigenvalues first | One needs as many knocks as there are dials | A wall with 102 dials |
| 14.4 | Conjugate gradients solve $A\mathbf x=\mathbf b$ in the same spaces for symmetric positive definite $A$ | | Two steps to the bottom of a bowl |
| 14.5 Randomized methods | Two chance mixtures of a hundred columns span the whole column space if the rank is 2 | Chance gives chance answers | Soup from a hundred jars with two spoons |
| 14.5 | With dice a failure is possible and rare. With normal numbers its probability is 0 | | Two mixtures that are multiples |
| 14.5 | Nearly rank $k$: the error is near $\sigma_{k+1}$, and a few more mixtures make it safe | | A table with dust on it |
| 14.5 | Right with high probability, not with certainty. Test with a new mixture | One must believe the dice | The sixth mixture |
| 14.6 Where to go next | One sentence of A2, "a machine that forgets nothing reaches everything", at three doors | What is true in A2 is true upstairs | Three doors, and a card on each |
| 14.6 | Whole numbers instead of a field (A6): doubling forgets nothing and misses 1 | | Boxes in pairs |
| 14.6 | A machine without beats (N4): $e^{tA}$ never forgets, also if $A$ does | | A tap that never closes in one moment |
| 14.6 | A push is an endless list or a whole curve (N7): the shift forgets nothing and misses a dial | | A row of dials without end |
| 14.6 | Two habits: a basis in which it is simple, and a small example before belief | | Oliver's pocket example |

## The scenes and the endings

| Tale | Way in | Odd event | Last question |
| --- | --- | --- | --- |
| 14.1 | The lift with a wheel and a hundred boxes of screws | Oliver carries forty kilograms of nothing | Is an answer wrong if it is right for another question? |
| 14.2 | A question on two slips of paper, sent up the speaking tube | The slips fall down and go back in the wrong order | What do you do with an equation that no rule can solve? |
| 14.3 | The clockwork of the signal bell on a cloth | Oliver puts it together the wrong way round, and it rings better | What if the plate is too large to take apart? |
| 14.4 | A wall with two holes | Oliver knocks until all answers sound alike | What if one lets chance do the knocking? |
| 14.5 | A hundred jars made from two jars | Oliver's dice show the same twice | What is left of all this if one goes up? |
| 14.6 | The lift goes up, and it stops at each door | Oliver has a sentence in his pocket and tries it at each door | |

## The workshop

Three experiments: the reader plays the engine with three digits and puts loads in a good order (play and kitchen), turns a paper strip with the QR step (squared paper), and tastes a table of columns with dice (kitchen). Ten puzzles or fewer. The page at the end looks back at all fourteen chapters.
