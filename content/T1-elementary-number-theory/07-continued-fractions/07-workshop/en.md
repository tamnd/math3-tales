---
title: A Drawer Full of Paper
form: 2
quote: "We were five hundred and got on well, until somebody introduced us to the scissors."
by: "The top sheet in the drawer"
---

The drawer had been stuck for nine years. When Oliver got it open at last, it came out all the way and brought the cupboard with it. Under the cupboard they found Oliver, who was well, a ball of string, a pair of scissors and about five hundred sheets of paper, all of the same size. There was no ruler. Urradom had mentioned that.

She took a wheel down from the wall and went on counting its teeth. The children could have the kitchen table, she said, and the bucket for the leftovers was under it. This page tells you what they found out in three evenings, so that you can do it too.

## The laboratory

### First experiment: the sheet that knows a root

You need a sheet of A4 paper, the kind that lies in most printers, and a pair of scissors. You do not need a ruler. (American letter paper has another shape and gives other numbers.)

1. Fold the sheet so that a short side comes to lie exactly on a long side. The fold runs slantwise and marks the largest square. Cut this square off.
2. A strip is left. Cut the largest possible square off the strip in the same way, and then another one, as long as there is room.
3. What is left then is a smaller strip. Go on with it until your fingers are too thick.

Write down how many squares of each size you got. These numbers are the floors of a tower, for how many squares fit is the same question as how many times the short side goes into the long one. But guess before you cut. Will the numbers jump about, or is there an order in them?

![Figure 1. A sheet of A4 paper cut into squares: one large one, then two of each size.](figs/01-en.svg)

On the first evening Alice got $1$, and then $2$, $2$, $2$. Oliver cut faster and got $1$, $2$, $2$ and a piece that looked like a square but had been sat on. Whoever measures an A4 sheet finds that it is $297$ millimetres long and $210$ wide. So one can check the scissors by calculating.

| Side of the squares, in mm | How many | What is left, in mm |
|---:|---:|---:|
| 210 | 1 | 87 |
| 87 | 2 | 36 |
| 36 | 2 | 15 |
| 15 | 2 | 6 |
| 6 | 2 | 3 |
| 3 | 2 | nothing |

Where does this order come from? Take a second sheet, fold it in the middle, short side on short side, and cut it along the fold. Each half has the same shape as the whole sheet, only smaller. The sheet was made for this purpose. Now let the short side be $1$ and the long side $x$. The half has the long side $1$ and the short side $\frac x2$. Long to short must give the same in both, so

$$\frac x1=\frac1{x/2},\qquad\text{and therefore}\qquad x^2=2.$$

The sheet carries $\sqrt2$ in its shape. After the first square there remains a strip that is $1$ long and $\sqrt2-1$ wide. Two squares are cut off it. What remains then is $1-2(\sqrt2-1)=3-2\sqrt2$ wide. This is $\sqrt2-1$ times itself, as one sees by multiplying:

$$(\sqrt2-1)(\sqrt2-1)=2-\sqrt2-\sqrt2+1=3-2\sqrt2.$$

The small strip is therefore $\sqrt2-1$ long and $(\sqrt2-1)\cdot(\sqrt2-1)$ wide. Each of its sides is $\sqrt2-1$ times the side of the first strip, that is, about $0.41$ times. The shape is the same. What the scissors had to do to the first strip they must do to the second one as well, and then to the third. That is why there is a $2$ on each floor below the roof: $\sqrt2=[1;2,2,2,\dots]$.

You can see it with your own eyes. Keep the first strip of one sheet and the second strip of another. Turn the small one so that it lies like the large one, and put it into one of its corners. Now lay a thread from this common corner to the opposite corner of the large strip. It runs through the opposite corner of the small one as well: the three corners lie on one straight line.

![Figure 2. The small strip lies in the corner of the large one. One straight line runs through the common corner and the two opposite corners, so both strips have the same shape.](figs/02-en.svg)

But the table ended at $3$ millimetres, and the tower of $\sqrt2$ has no last floor. The two do not agree, because the factory cuts to whole millimetres. A sheet that is $210$ wide should be $296.98$ long, and $297$ was good enough. The fraction $\frac{297}{210}$ is $\frac{99}{70}=[1;2,2,2,2,2]$, and this is one of the convergents of $\sqrt2$. If you ever need a good fraction for $\sqrt2$, you can find one in any printer.

The children also cut up a sheet of American letter paper, $11$ inches by $8\frac12$. It gave $1$, $3$, $2$, $2$ and was used up. Half of such a sheet has another shape than the whole one, and so nothing forces the numbers to be equal.

### Second experiment: a wheel for the moon

In the next evening's post there was a card from Professor Abel. His clock now showed the days, and he would like it to show the moons as well. From one full moon to the next it takes $29.53059$ days on average, and a year has $365.2422$. So a year has twelve moons, and $10.88$ days are left over. A calendar that counts twelve moons for each year therefore needs an extra moon now and then. One pin on the leap wheel shall mean one extra moon, and a wheel with $q$ teeth goes round once in $q$ years.

The best number of pins is easy to find: it is the one that leaves the smallest error after one turn. Here are the first three wheels.

| Teeth | Pins | Error after one turn, in days |
|---:|---:|---:|
| 1 | 0 | $+10.88$ |
| 2 | 1 | $-7.78$ |
| 3 | 1 | $+3.09$ |

A plus says that the pins have added too little, and a minus that they have added too much. *Find the best wheel with at most $60$ teeth. You have six tries.* A try is one new wheel whose error you find out. Which one would you try first? Oliver took $60$ at once.

::: {.play #moon-wheel}
![Figure 3. The first three wheels for the moon, and the first try. The height of a dot is the error after one turn: above the line too little has been added, below it too much.](figs/03-en.svg)

On paper: add two wheels, teeth to teeth and pins to pins. The new wheel then has the sum of the two errors. If one of them adds too little and the other one too much, the two errors partly cancel. So keep the best wheel from each side, the one above the line and the one below it, and add these two. That is one try. The new wheel takes the place of the old one on its side. Begin with $3$ and $2$, and stop when the next sum would have more than $60$ teeth. The solution stands behind the puzzles.
:::

In the tale of the best wheel we took turns of one wheel *away* from turns of another. There the two errors piled up, and the mixture was worse than the smaller wheel. Here we add two wheels that are wrong on opposite sides, and so the errors get smaller. In this way one climbs down the tower without a single division.

### Third experiment: a bracelet for your house

Now for the string. In the tale of the scarves, the tower of a root of a whole number began to repeat after some floors. A pattern that repeats does not need a scarf without an end. It can be written on a ring. For this you need the number of your house, a pencil, some scraps of paper from the bucket and a piece of string.

Let your house have the number $19$. Its root lies between $4$ and $5$, so the roof is $4$. The visitors on the floors look like $\frac{\sqrt{19}+P}Q$, and you only need to write down their two numbers $P$ and $Q$. Start with $P=0$ and $Q=1$, for the first visitor is $\sqrt{19}$ itself. Then do the same again and again:

1. *The floor.* How many times does $Q$ go into the roof plus $P$? This is the number $a$ that stands on the floor. For example, the roof $4$ plus $P=4$ is $8$, and $Q=3$ goes into it twice.
2. *The new* $P$. It is $a\cdot Q$ less the old $P$.
3. *The new* $Q$. Take $19$ less the square of the new $P$, and divide it by the old $Q$. It always comes out even.

Why is the roof enough in the first step, when the visitor has the whole $\sqrt{19}$ in it? $P$ and $Q$ are whole numbers. The bit of $\sqrt{19}$ behind the point is less than $1$, so it is never enough for one more $Q$.

| Floor | $P$ | $Q$ | $a$ |
|---:|---:|---:|---:|
| 0 (the roof) | 0 | 1 | 4 |
| 1 | 4 | 3 | 2 |
| 2 | 2 | 5 | 1 |
| 3 | 3 | 2 | 3 |
| 4 | 3 | 5 | 1 |
| 5 | 2 | 3 | 2 |
| 6 | 4 | 1 | 8 |

As soon as $Q$ is $1$ again, write down this last floor and stop. After it everything would come once more from floor $1$. Write each floor below the roof on a scrap of paper, thread the scraps on the string in their order, and tie the ends together. If you go round this ring with your finger, you read the tower of $\sqrt{19}$ down to whatever floor you like. The roof does not belong to the ring. It is the hook on which it hangs.

![Figure 4. The bracelet of house number 19, from the front and from the back. The two sides look alike, and that is no mistake: from the large bead on, one reads the same both ways.](figs/04-en.svg)

There are two ways to find a mistake. The last bead must be twice the roof, here $8=2\cdot4$. And the others must read the same from both ends, here $2,1,3,1,2$. So you can turn the bracelet over and hang it up the wrong way round, and nobody will notice. If your house has a square number, $16$ or $25$ for example, the tower is only a roof, and you save the string.

Before you ask the neighbours, make a guess. Does a larger house number have a longer bracelet?

| House | Roof | The beads | How many |
|---:|---:|---|---:|
| 37 | 6 | 12 | 1 |
| 46 | 6 | 1, 3, 1, 1, 2, 6, 2, 1, 1, 3, 1, 12 | 12 |
| 60 | 7 | 1, 2, 1, 14 | 4 |
| 61 | 7 | 1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14 | 11 |
| 62 | 7 | 1, 6, 1, 14 | 4 |
| 63 | 7 | 1, 14 | 2 |

It does not. Houses $60$ and $62$ have four beads each, and $61$ between them has eleven. Nobody knows a short rule that tells the length from the number of the house. One has to thread the beads.

## Puzzles

1. You have two sticks without any marks, one $31$ cm long and one $22$ cm. How can you mark off exactly $1$ cm with them? (Build the tower of $\frac{31}{22}$, leave off its last floor, and see which fraction the rest is worth.)
2. The tower of $\frac{67}{29}$ is $[2;3,4,2]$. Oliver hangs it on the wall upside down, $[2;4,3,2]$. Which fraction is it now? What do the two have in common?
3. The ink has run, and of a tower one can read only $[2;5,\dots]$. There are more floors below. Between which two fractions does the number lie?
4. The fractions $\frac38$ and $\frac25$ are close together: multiplied crosswise they give $16$ and $15$, and these differ only by $1$. Which fraction between them has the smallest denominator? Why is there none with a smaller one?
5. A number has the tower $[1;2,1,90,3,\dots]$. Where would you stop if you had to cut a wheel?
6. On a string there is a single bead with a $12$. On another there are two, a $1$ and a $12$. At which houses do they belong?

::: {.answers}
**Answers.**

1. The tower is $[1;2,2,4]$, and without the last floor it is $[1;2,2]=\frac75$. Crosswise, $5\cdot31-7\cdot22=155-154=1$. So lay the long stick five times forwards from a line, and from there the short one seven times back. You end $1$ cm beyond the line.
2. It is $\frac{67}{30}$. Both have the $67$ on top. In the first tower the convergents have $2,7,30,67$ on top, and from the third on each is made from the two before it: $67=2\cdot30+7$ and $30=4\cdot7+2$. If one divides $67$ by $30$, one therefore meets the same floors, only from the bottom to the top.
3. The number below the $2$ is more than $5$ and less than $6$. So the number lies between $2+\frac16=\frac{13}6$ and $2+\frac15=\frac{11}5$.
4. It is $\frac{3+2}{8+5}=\frac5{13}$. The two fractions are $\frac1{40}$ apart. A fraction $\frac pq$ between them is at least $\frac1{8q}$ from one and at least $\frac1{5q}$ from the other, together $\frac{13}{40q}$. That must not be more than $\frac1{40}$, so $q$ is at least $13$.
5. Before the $90$, at $[1;2,1]=\frac43$. The next denominator is $90\cdot3+2=272$, so the error of $\frac43$ is less than $\frac1{3\cdot272}$, about one thousandth. That is a lot of accuracy for three teeth.
6. The last bead is twice the roof, so both houses have the roof $6$. The single bead belongs to $37$, for $\sqrt{37}=[6;12,12,\dots]$. The two beads belong to $48$, for $\sqrt{48}=[6;1,12,1,12,\dots]$. Your three rules will confirm it.

*The wheel for the moon.* The tries are $3+2=5$ with $-4.69$, $3+5=8$ with $-1.59$, $3+8=11$ with $+1.50$, $11+8=19$ with $-0.09$, $11+19=30$ with $+1.42$ and $30+19=49$ with $+1.33$. The next sum has $68$ teeth, so here one stops. The best wheel has $19$ teeth and $7$ pins. It is wrong by two hours in nineteen years.

*Why does no other wheel up to* $60$ *do better?* Take another wheel with $q$ teeth, and let it go round $19$ times. Let the wheel with $19$ teeth go round $q$ times. Then both have counted the same years. The wheel with $19$ teeth is now less than $6$ days wrong, because $60$ times $0.09$ is $5.4$. If the other wheel has counted a different number of moons, then the two differ by at least one whole moon, by $29.5$ days. So it is more than $23$ days wrong after $19$ turns, and that is more than one day for each turn. If it has counted the same number of moons, it adds the same share of a moon in each year. This is so only for $38$ and $57$ teeth, and they are the same wheel after two and three turns, with two and three times the error. Oliver's $60$ misses by almost three days.

The next wheel that is better than $19$ has $334$ teeth. The moon calendar of Vietnam goes by the wheel with $19$: as a rule it has seven extra months in nineteen years.
:::

## The notebook of the chapter

On the third evening Alice took the last clean sheet and wrote the whole chapter on it. Oliver held it down with both hands, for it was the last one and the window was open.

| Tale | What one writes down | What one finds | Take care |
|---|---|---|---|
| The two strips | $[a_0;a_1,a_2,\dots]$, floor by floor | For a fraction the tower ends | It knows the ratio, not the sizes |
| From the top | $p_n=a_np_{n-1}+p_{n-2}$, and $q_n$ in the same way | Neighbours differ crosswise by $1$ | The signs take turns |
| No last floor | Too little, too much, too little | The error of $\frac{p_n}{q_n}$ is below $\frac1{q_nq_{n+1}}$ | Only an irrational number goes on for ever |
| The best wheel | The error after one turn, $\lvert qx-p\rvert$ | No smaller wheel does better | For the error in one year there are steps in between |
| The scarves | $\frac{\sqrt d+P}Q$, two whole numbers | Few chairs, so somebody comes back | A cube root has no such chairs |
| The two guests | The floors of $e$ and of $\pi$ | $e$ has a law, for $\pi$ nobody knows one | A beginning proves nothing |

Under the table she wrote what one does in all six tales: take away the whole part, and divide $1$ by the rest.

::: {.verse}
**What the Scissors Know**

| A fraction comes down to a floor that is last,
|     And then you may put me away.
| A root has a ring, and the beads that went past
|     Come round again, day after day.
|
| And pi has a staircase. What comes after this
|     No rule that we know of can tell.
| But stop above big floors: it's little you miss,
|     And a wheel of that size will do well.
:::

Urradom came in, picked a square of three millimetres off her sleeve and looked at the bucket. It could no longer be seen, only the hill of paper that stood where it had been. She asked whether anybody had thought of the wheel for the Professor. Nobody had cut it yet, but they knew how many teeth it needed.

## The next door

At the bottom of the drawer, below the last sheet, there lay an old map of the fields around the village. Somebody had drawn a large square field on it and beside it two small ones, equal to each other. The large one had a side of $3$ metres, and the small ones $2$ metres. Nine is twice four and one more. So the large field was exactly one square metre larger than the two small ones together, and on this square metre somebody had drawn a chair.

![Figure 5. The large field is as large as the two small ones and one square metre more.](figs/05-en.svg)

On the back it said, in the same handwriting: *Now the same with 61.*

Oliver began at once. Sixty-one fields with side $1$ and one square metre are $62$, and that is no square number. With side $2$ one gets $245$, which is no square number either. At side $20$ he sharpened his pencil, and at side $50$ he asked for his supper. Alice had laid the bracelet of house number $61$ on the map, the one with eleven beads. She left off the last bead, hung the other ten under the roof, and worked out from the top what this tower is worth. She got $\frac{29718}{3805}$, and tried the upper number as the large side and the lower one as the small side. It was almost right. The large field was exactly one square metre *smaller* than the sixty-one.

One too few, where one too many was wanted! It could hardly be an accident that the bracelet came so near. But was there an answer at all? Can one square field be exactly one square metre larger than $61$ equal ones?
