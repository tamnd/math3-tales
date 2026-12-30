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

You need a sheet of A4 paper, the kind that lies in most printers, and a pair of scissors. You do not need a ruler. (A sheet of American letter paper has another shape, and we shall come to it.)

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

The sheet carries $\sqrt2$ in its shape. After the first square there remains a strip that is $1$ long and $\sqrt2-1$ wide. Two squares are cut off it. What remains then has the width

$$1-2(\sqrt2-1)=3-2\sqrt2=(\sqrt2-1)^2.$$

So the small strip is $\sqrt2-1$ long and $(\sqrt2-1)^2$ wide. Each of its sides is $\sqrt2-1$ times the side of the first strip, that is, about $0.41$ times. The shape is the same. What the scissors had to do to the first strip they must do to the second one as well, and then to the third. That is why there is a $2$ on each floor below the roof: $\sqrt2=[1;2,2,2,\dots]$.

You can see it with your own eyes. Keep the first strip of one sheet and the second strip of another. Turn the small one so that it lies like the large one, and put it into its corner. Then the corners opposite lie on one line.

![Figure 2. The small strip lies in the corner of the large one. One line runs through the corners of both, so they have the same shape.](figs/02-en.svg)

But the table ended at $3$ millimetres, and the tower of $\sqrt2$ has no last floor. Which of them is lying? The factory cuts to whole millimetres. A sheet that is $210$ wide should be $296.98$ long, and $297$ was good enough. The fraction $\frac{297}{210}$ is $\frac{99}{70}=[1;2,2,2,2,2]$, and this is one of the convergents of $\sqrt2$. If you ever need a good fraction for $\sqrt2$, you can find one in any printer.

Then the children cut up whatever else was in the cupboard.

| Thing | Sides | Its floors |
|---|---|---|
| A4 sheet | $297$ by $210$ | $1,2,2,2,2,2$, and it ends |
| American letter paper | $11$ by $8\frac12$ inches | $1,3,2,2$, and it ends |
| Photograph | $15$ by $10$ cm | $1,2$, and it ends |
| Bank card (only on paper) | $85.60$ by $53.98$ mm | $1,1,1,2,\dots$ |

People like to say of the bank card that it has the golden number in it. The golden number has nothing but ones. The card keeps that up for three floors.

### Second experiment: a wheel for the moon

In the next evening's post there was a card from Professor Abel. His clock now showed the days, and he would like it to show the moons as well. From one full moon to the next it takes $29.53059$ days on average, and a year has $365.2422$. So a year has twelve moons, and $10.88$ days are left over. A calendar that counts twelve moons for each year therefore needs an extra moon now and then. One pin on the leap wheel shall mean one extra moon, and a wheel with $q$ teeth goes round once in $q$ years.

The best number of pins is easy to find: it is the one that leaves the smallest error after one turn. Here are the first three wheels.

| Teeth | Pins | Error after one turn, in days |
|---:|---:|---:|
| 1 | 0 | $+10.88$ |
| 2 | 1 | $-7.78$ |
| 3 | 1 | $+3.09$ |

A plus says that the pins have added too little, and a minus that they have added too much. *Find the best wheel with at most $60$ teeth. You have six tries.* Which one would you try first? Oliver took $60$ at once.

::: {.play #moon-wheel}
![Figure 3. The first three wheels for the moon. The height of a dot is the error after one turn: above the line too little has been added, below it too much.](figs/03-en.svg)

On paper: add two wheels, teeth to teeth and pins to pins. The new wheel then has the sum of the two errors. If one of them adds too little and the other one too much, the errors eat each other up. So always keep the best wheel from each side, add these two, and see on which side the new one lies. Begin with $3$ and $2$. The solution stands behind the puzzles.
:::

In the tale of the best wheel, mixing made everything worse. That was because we took turns of one wheel *away* from turns of the other. Here we add them, and it is the errors that lose. In this way one climbs down the tower without a single division.

### Third experiment: a bracelet for your house

Now for the string. In the tale of the scarves, the tower of a root of a whole number began to repeat after some floors. A pattern that repeats does not need a scarf without an end. It can be written on a ring. For this you need the number of your house, a pencil, some scraps of paper from the bucket and a piece of string.

Let your house have the number $19$. Its root lies between $4$ and $5$, so the roof is $4$. The visitors on the floors look like $\frac{\sqrt{19}+P}Q$, and you only need to write down their two numbers $P$ and $Q$. Start with $P=0$ and $Q=1$, for the first visitor is $\sqrt{19}$ itself. Then do the same again and again:

1. *The floor.* How many times does $Q$ go into the roof plus $P$? This is the number $a$ of the floor.
2. *The new* $P$. It is $a\cdot Q$ less the old $P$.
3. *The new* $Q$. Take $19$ less the square of the new $P$, and divide it by the old $Q$. It always comes out even.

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

![Figure 4. The bracelet of house number 19, from the front and from the back. From the large bead on, one reads the same both ways.](figs/04-en.svg)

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

1. A sheet is $89$ long and $55$ wide. Which squares do the scissors make of it? How many of the smallest?
2. You have two sticks without any marks, one $43$ cm long and one $19$ cm. How can you mark off exactly $1$ cm with them? (Build the tower of $\frac{43}{19}$ and look at the floor before the last.)
3. The tower of $\frac{67}{29}$ is $[2;3,4,2]$. Oliver hangs it on the wall upside down, $[2;4,3,2]$. Which fraction is it now? What do the two have in common?
4. The ink has run, and of a tower one can read only $[2;5,\dots]$. There are more floors below. Between which two fractions does the number lie?
5. From a certain sheet one can cut three equal squares, and what is left has exactly the shape of the whole sheet. What is its tower? How many times as long as it is wide is it?
6. The fractions $\frac38$ and $\frac25$ are neighbours: crosswise one gets $16$ and $15$. Which fraction between them has the smallest denominator? Why is there none with a smaller one?
7. A number has the tower $[1;2,1,90,3,\dots]$. Where would you stop if you had to cut a wheel?
8. On a string there is a single bead with a $12$. On another there are two, a $1$ and a $12$. At which houses do they belong?
9. Oliver finds a tower that begins with $2,1,2,1,1,4,1,1,6,1,1,8$. He says that it is the root of some whole number, because one can see a pattern. What do you say?

::: {.answers}
**Answers.**

1. The sides of the squares are $55,34,21,13,8,5,3,2$ and $1$. There is one square of each size, and only of the smallest there are two. So $\frac{89}{55}=[1;1,1,1,1,1,1,1,2]$.
2. The tower is $[2;3,1,4]$, and the floor before the last gives $\frac94$. Crosswise, $4\cdot43-9\cdot19=172-171=1$. So lay the long stick four times forwards from a line, and from there the short one nine times back. You end $1$ cm beyond the line.
3. It is $\frac{67}{30}$. Both have the $67$ on top. In the first tower the convergents have $2,7,30,67$ on top, and each is made from the two before it: $67=2\cdot30+7$ and $30=4\cdot7+2$. If one divides $67$ by $30$, one therefore meets the same floors, only from the bottom to the top.
4. The number below the $2$ is more than $5$ and less than $6$. So the number lies between $2+\frac16=\frac{13}6$ and $2+\frac15=\frac{11}5$.
5. After three squares everything begins again, so the tower is $[3;3,3,3,\dots]$. If the width is $1$ and the length $x$, then $x=3+\frac1x$. This gives $x^2=3x+1$ and $x=\frac{3+\sqrt{13}}2\approx3.30$.
6. It is $\frac{3+2}{8+5}=\frac5{13}$. The two neighbours are $\frac1{40}$ apart. A fraction $\frac pq$ between them is at least $\frac1{8q}$ from one and at least $\frac1{5q}$ from the other, together $\frac{13}{40q}$. That must not be more than $\frac1{40}$, so $q$ is at least $13$.
7. Before the $90$, at $[1;2,1]=\frac43$. The next denominator is $90\cdot3+2=272$, so the error of $\frac43$ is less than $\frac1{3\cdot272}$, about one thousandth. That is a lot of accuracy for three teeth.
8. The last bead is twice the roof, so both houses have the roof $6$. The single bead belongs to $37$, for $\sqrt{37}=[6;12,12,\dots]$. The two beads belong to $48$, for $\sqrt{48}=[6;1,12,1,12,\dots]$. Your three rules will confirm it.
9. A pattern is not enough. In the tower of a root the *same* numbers must come back, and here the numbers $2,4,6,8$ grow. Also, the beginning looks like the tower of $e$. But it is only a beginning, and the next floor may be anything. One can decide only if one knows where the number comes from.

*The wheel for the moon.* From $3$ and $2$ one gets $5$ with $-4.69$, from $3$ and $5$ then $8$ with $-1.59$, from $3$ and $8$ then $11$ with $+1.50$, and from $8$ and $11$ the wheel with $19$ teeth and $7$ pins. Its error is $-0.09$, which is two hours in nineteen years. The wheels with $38$ and $57$ teeth are the same wheel after two and three turns, with two and three times the error. Oliver's $60$ misses by almost three days. The next wheel that is better than $19$ has $334$ teeth. The moon calendar of Vietnam goes by the same wheel: as a rule it has seven extra months in nineteen years.
:::

## The notebook of the chapter

On the third evening Alice took the last clean sheet and wrote the whole chapter on it. Oliver held it down, because by now the sheets had begun to distrust the table.

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| The two strips | How do I find two numbers without a ruler? | $[a_0;a_1,a_2,\dots]$, floor by floor | For a fraction the tower ends | It knows the ratio, not the sizes |
| From the top | What is the upper part worth? | $p_n=a_np_{n-1}+p_{n-2}$, and $q_n$ in the same way | Neighbours differ crosswise by $1$ | The signs take turns |
| No last floor | Where is the true number? | Too little, too much, too little | The error of $\frac{p_n}{q_n}$ is below $\frac1{q_nq_{n+1}}$ | Only an irrational number goes on for ever |
| The best wheel | Which wheel is worth its teeth? | The error after one turn, $\lvert qx-p\rvert$ | No smaller wheel does better | For the error in one year there are steps in between |
| The scarves | Why does a root repeat? | $\frac{\sqrt d+P}Q$, two whole numbers | Few chairs, so somebody comes back | A cube root has no such chairs |
| The two guests | Can one know a stranger by his floors? | The floors of $e$ and of $\pi$ | $e$ has a law, for $\pi$ nobody knows one | A beginning proves nothing |

Under the table she wrote what one does in all six tales: take away the whole part, and divide $1$ by the rest.

::: {.verse}
**What the Scissors Know**

| A fraction comes down to the last of its floors,
|     And nothing is left in the tray.
| A root has a ring with a handful of doors
|     And goes through them day after day.
|
| And pi has a staircase. What comes after this
|     No rule that we know of can tell.
| But stop where you like: it is little you miss,
|     And a wheel of that size will do well.
:::

Urradom came in, picked a square of three millimetres off her sleeve and looked at the bucket. For the first time in its life it was full. She asked whether anybody had thought of the wheel for the Professor. Nobody had cut it yet, but they knew how many teeth it needed.

## The next door

At the bottom of the drawer, below the last sheet, there lay an old map of the fields around the village. Somebody had drawn a large square field on it and beside it two small ones, equal to each other. The large one had a side of $3$ metres, and the small ones $2$ metres. Nine is twice four and one more. So the large field was exactly one square metre larger than the two small ones together, and on this square metre somebody had drawn a chair.

![Figure 5. The large field is as large as the two small ones and one square metre more.](figs/05-en.svg)

On the back it said, in the same handwriting: *Now the same with 61.*

Oliver began at once. Sixty-one fields with side $1$ and one square metre are $62$, and that is no square number. With side $2$ one gets $245$, which is no square number either. At side $20$ he sharpened his pencil, and at side $50$ he asked for his supper. Alice had laid the bracelet of house number $61$ on the map, the one with eleven beads. She multiplied for a long time and got $29\,718$ for the large side and $3805$ for the small ones. It was almost right. The large field was exactly one square metre *smaller* than the sixty-one.

One too few, where one too many was wanted! It could hardly be an accident that the bracelet came so near. But was there an answer at all? Can one square field be exactly one square metre larger than $61$ equal ones?
