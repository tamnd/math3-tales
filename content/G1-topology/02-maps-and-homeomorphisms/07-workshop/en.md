---
title: The Table after Supper
form: 2
quote: "Take one E. Bend until it is a T. Bake until brown."
by: "Weyla's cookery book, chapter on letters"
---

The following things on Weyla's table must not be eaten: the cup, the ring, the ball, the doll's house, the dough while it is raw, and the letter X, for she wanted it back after the first experiment. Everything else could be eaten, and nothing of it is left.

Weyla pushed the plates together and put a bowl in the middle. "What can one find out with this?" asked Oliver, who had hoped for pudding. In the bowl there was flour with a little water. They stayed at the table until the candle was as short as a thumb. Here is what they did, so that you can do it too.

## The laboratory

### First experiment: an alphabet to cut up

You need two cups of flour, about half a cup of water, a pinch of salt and a table that may get dirty. Knead a firm dough and roll strings out of it, as thin as you can. Lay letters with them, as in the picture: without any feet, and joined wherever two strokes meet.

Which letters are the same thing for a topologist? You may bend a letter and pull it longer, but not tear it, and not stick together what was apart. An E becomes a T in this way. Turn it until its middle stroke points down. The back of the E is now a bar on top, and its two arms hang down from the ends. Bend these arms up and outward until they lie in one line with the bar. (Try it before you believe it.) But who tells you that an H can *not* be turned into an X? Perhaps you were only too clumsy.

For this there are the scissors of tale 2.3. A homeomorphism matches the points of two letters, and if one takes a point out here and its partner out there, the rest is still homeomorphic. So it falls into the same number of pieces. Pinch one tiny piece out of a letter, count the pieces that are left, and lay the letter again for the next try. Guess before you pinch.

![Figure 1. Six letters of dough. The white spot shows a point that leaves the most pieces. Below, an E becomes a T.](figs/01-en.svg)

| Letters | The most pieces that one point can leave | Points that leave a single piece |
|---|:-:|---|
| C, I, S | $2$ | the two ends |
| O, D | $1$ | all of them |
| T, E, Y | $3$ | the three ends |
| H | $3$ | the four ends |
| X | $4$ | the four ends |
| P | $2$ | the end, and the loop except for the place where it is joined |

No two rows are equal. So letters from different rows are not homeomorphic, and no patience will help. Within a row of this table one letter can be bent into the other, and only this bending shows that they are the same. Equal numbers would not prove it, and in the first puzzle one point will not settle the matter. T and H agree in the first column, and only the second one keeps them apart.

One thing must be said, or the dough will tell you a lie. A string of dough has a thickness, and whoever takes a crumb out of a thick T has not cut it at all. The table speaks of letters whose strokes are as thin as a line. The dough is only to help you think of them.

In the end put the letters on a baking tray, and let a grown-up bake them until they are brown. Here Weyla took her X back.

### Second experiment: the longest piece of the street

The second postman of tale 2.1 is torn, that is settled. At a time $t$ before $2$ he is at the place $t$, and from $2$ to $4$ o'clock he is at the place $t+2$. Whoever wants to convict him paints an open piece $V$ of the street, from the place $a$ to the place $b$ without the ends, and asks for the moments at which he is in it. If these moments are not open, he is caught.

A short piece round house 4 will do it, as we know. But Oliver was in a generous mood and wanted to paint as much as possible. *Which is the longest piece of the street between $0$ and $6$ that convicts the second postman?* Guess first. If you read this on a screen, you can move the two ends. On paper a pencil will do. And if you do not trust the machine, let it try the first postman, who walks to house 2, has his lunch there from $2$ to $3$, and goes on twice as fast.

::: {.play #catch-tear}
![Figure 2. Two painted pieces, and below each the moments of the second postman. The piece from 1.5 to 4.5 does not convict him, since its moments are open. The piece from 3.5 to 4.5 does, since its moments begin with 2 itself.](figs/02-en.svg)

On paper: draw the street from $0$ to $6$, and below it the time from $0$ to $4$. For the piece from $a$ to $b$ look first at the time before $2$: he is in it when $a<t<b$. Then look at the time from $2$ on: he is in it when $a<t+2<b$. If $a<4<b$, the moment $2$ itself belongs to the second part. Now everything hangs on the time shortly before $2$. If $a<2$, he is in the piece then as well, and he gets away. If $a\ge2$, he is not in it, and he is caught. Try the pieces from $0.5$ to $1.5$, from $1.5$ to $4.5$, from $2$ to $3$, from $3.5$ to $5$, from $4.5$ to $5.5$, and then your own.
:::

### Third experiment: seven compartments in six presses

In tale 2.4 there was a box with eight compartments. The stamps were C for continuous, O for open and K for closed, and each map had its place according to the stamps that it gets. The maps of the doll's house fill seven of the compartments. Now it becomes a game.

In the evening each doll lies in her own bed: that is the map $abc$, with all three stamps, and the first compartment is filled. With one press you send one doll one room higher, and from the attic $c$ she goes down to the kitchen $a$. After each press the new map gets its stamps and goes into its compartment. *Fill seven compartments with as few presses as possible.* At the start seven are still empty, but one of them no map of this house can fill. So six are to be filled, and that takes at least six presses. Are six enough?

::: {.play #three-stamps}
![Figure 3. The start of the game. Each doll is in her own bed, and one compartment is filled.](figs/03-en.svg)

On paper: put three buttons on a drawing of the three rooms and write down each map as a string of three letters. Take $aab$: the dolls of $a$ and $b$ sleep in the kitchen, and the doll of $c$ sleeps in $b$.

**C:** no doll may pass another one on the stairs, so the letters may never go back in the alphabet. In $aab$ they do not, and it gets a C.

**O:** read the string from the left. Which rooms are used by the first doll, which by the first two, which by all three? Here they are $\{a\}$, $\{a\}$ and $\{a,b\}$. All three sets must be open. They are, and $aab$ gets an O.

**K:** read it from the right in the same way, and now all three sets must be closed. Here they are $\{b\}$, $\{a,b\}$ and $\{a,b\}$. Already the first one is not closed, and $aab$ gets no K.

The open sets are $\varnothing$, $\{a\}$, $\{a,b\}$ and $\{a,b,c\}$, and the closed ones are $\varnothing$, $\{c\}$, $\{b,c\}$ and $\{a,b,c\}$.
:::

## Puzzles

Puzzles 4 and 8 are the hardest, and nobody minds if you leave them for tomorrow.

1. The letters P and A: whichever point one takes out, there are never more than two pieces left. Are they homeomorphic all the same? (Take out two points at once.)
2. Weyla has a wooden cube. Is its surface homeomorphic to the surface of a ball? What happens to the corners?
3. And the letter O and the figure 8?
4. A smaller doll's house has only a kitchen $a$ and an attic $b$, with the open sets $\varnothing$, $\{a\}$ and $\{a,b\}$. How many continuous maps are there from the small house to the big one with three rooms, and how many from the big one to the small one?
5. For all $x\le1$ a function is $2x$. For $x\ge1$ somebody offers the pieces $3-x$, $x+2$ and $\frac2x$. Which of them may be pasted on?
6. Oliver says that whoever has once gone through a torn machine comes out torn for ever. The second postman goes through the machine that gives everyone a button. Is the way from the time to the button torn?
7. The graph of $x^3$ lies quite flat at $0$. Is $x\mapsto x^3$ a homeomorphism of the line with itself? And $x\mapsto x^2$?
8. On the island of tale 2.5 the open sets were $\varnothing$, $\{q\}$, $\{p,q\}$, $\{q,r\}$, $\{p,q,r\}$ and the whole. In how many ways can one match the four houses with themselves by a homeomorphism?
9. The keeper turns his lamps. Now the red one is seen only from $p$, and the blue one from $q$, $r$ and $s$. Which list does the island get? Is one of its sets open and closed?
10. Two more ants set out. The first is $\frac1n$ metre from the sugar at stop $n$, but at each tenth stop she runs back to the start, one metre away, to see whether she has left anything there. The second jumps from the left side to the right and back, and at stop $n$ she too is $\frac1n$ away. Which one arrives?

::: {.answers}
**Answers.**

1. No. In the A one takes out the two places where a leg meets the rest. This leaves two legs and two pieces of the loop, four pieces in all. In the P two points leave three pieces at most.
2. Yes. Put the cube inside a hollow ball, with a lamp at the centre. Each ray from the lamp meets the surface of the cube in one point and the ball in one point, and this matching is continuous there and back. The corners come to lie somewhere on the ball, and there is nothing about them that a list of open sets could notice.
3. No. If one takes the crossing out of the 8, two pieces are left. An O without a point is always one piece.
4. No doll may pass another one on the stairs. From the small house to the big one there are six maps: $aa$, $ab$, $ac$, $bb$, $bc$, $cc$. From the big one to the small one there are four: $aaa$, $aab$, $abb$, $bbb$.
5. At $x=1$ the first piece has the value $2$. $3-x$ and $\frac2x$ also have $2$ there, and they fit. $x+2$ has $3$ there, and it does not.
6. No. At each moment he gets the same button, so the whole way is a constant map. The rule says that two untorn maps in a row are not torn. About torn ones it promises nothing.
7. $x^3$ is one: each number has exactly one cube root, and the cube root is continuous. To be flat is a matter for rulers. $x^2$ is not one, for $1$ and $-1$ go to the same point, and no point goes to $-1$.
8. In two ways. The house $q$ is alone in an open set, and $s$ is only in the largest one, so both must stay. One may leave $p$ and $r$ as they are or exchange them.
9. The list is $\varnothing$, $\{p\}$, $\{q,r,s\}$ and the whole island. All four sets are open and closed, for the complement of $\{p\}$ is $\{q,r,s\}$.
10. Only the second. The ring with the radius $0.5$ loses the first ant again at the stops $10,20,30,\dots$, and there is no stop from which on she stays in it. The second may change the side as often as she likes. For each ring of radius $r$ she is inside as soon as $\frac1n<r$.

*The longest piece.* It runs from $2$ to $6$. A piece that begins to the left of $2$ takes in the time shortly before $2$ o'clock, and this hides the tear. So $a$ must be at least $2$, and it may be $2$ exactly, because the end does not belong to the piece. The moments are then $2\le t<4$, and before $2$ there is no room. The tests on paper give $0.5<t<1.5$, then $1.5<t<2.5$, then no moment at all, then $2\le t<3$, and then $2.5<t<3.5$. Only the fourth convicts him. The first postman is not convicted by any piece.

*Seven compartments.* It can be done, and in three ways. One of them is $abc$, $aba$, $abb$, $bbb$, $cbb$, $cbc$, $ccc$, with the stamps COK, O, CO, C, none, K, CK. The compartment with O and K but without C stays empty in this house.
:::

## The notebook of the chapter

Alice wrote the whole chapter on one sheet, and Weyla put the cup on it, so that it would not blow away.

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| The postman | Does a map tear? | $f^{-1}(V)$ for each open $V$ | Continuous, if all of them are open | Ask who arrives, and do not look where a set goes |
| The machine | Must one begin again each time? | $(g\circ f)^{-1}(W)=f^{-1}(g^{-1}(W))$ | New maps out of old ones | Paste closed parts only if there are finitely many |
| The cup | When are two things the same? | A bijection, continuous there and back | A homeomorphism | The way back must be tested too |
| The stamps | Where do the open sets go? | $f(U)$ and $f(F)$ | Open maps and closed maps | None of the three stamps follows from the others |
| The island | Who writes the list? | $f_i^{-1}(V)$, or all $V$ with open $g_i^{-1}(V)$ | Initial and final topology | Maps out are given: the fewest open sets. Maps in are given: the most |
| The ant | Where does an endless walk arrive? | $x_n\in U$ for all $n\ge N$ | $f(x_n)\to f(x)$ | No witness is no proof, unless there is a numbered stock |

Under it she wrote the answer to the first question of all. Two things are the same if each point of the one can be given a partner in the other, so that every point there is the partner of exactly one, and neither the way across nor the way back tears.

::: {.verse}
**There and Back Again**

| Paint the place where you are going,
|     Ask who comes to it, and when.
| Nothing tears if all the answers
|     Stand upon the list again.
|
| Go across and come back safely,
|     Point by point and set by set.
| Then the cup and ring are equal.
|     No one drinks from rings as yet.
|
| Do not trust your eyes with kneading,
|     Dough has fooled good eyes before.
| Ask both ways, and after asking
|     Clear the table, sweep the floor.
:::

## The next door

They were still sweeping when somebody knocked. Outside stood a thin old man in a coat with many pockets. Out of one pocket looked a pair of scissors, out of another a pot of glue, and under his arm he had a roll of paper. This was Möbius, the tailor. The professor had known him for a long time, and set a plate before him.

The tailor did not look at the plate. He cut a long strip from his roll, and asked Oliver how many sides it had and how many edges it would have if one glued its two ends together. Two sides, said Oliver, and two edges, one above and one below. Then the tailor turned one end upside down, which is half a turn, before he glued it, and asked again.

![Figure 4. The same strip, glued without a turn and with half a turn. The arrows show which way round the ends are put together, and the orange line is the seam.](figs/04-en.svg)

Oliver took a pencil and drew a line along the middle. After one round the pencil was where it had set out, but on the other side of the paper. He had not gone over any edge. After a second round the line met its own beginning. Alice ran along the edge with her finger, and came by the whole edge before she was back. One side, then, and one edge. The half turn had joined the upper edge of the strip to the lower one.

The tailor pulled a drawing out of his coat. It showed a bottle, but nobody could say where its inside was. He had more such things at home, he said, and for all of them he had only needed the two tools that they saw here. Can one build a whole universe with a pair of scissors and a pot of glue?
