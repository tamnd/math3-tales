---
title: The Workshop in the Barn
form: 2
quote: "The beans have been counted. Please do not cook them one at a time."
by: "On the lid of the tin"
---

On the morning after the reading the barn was empty. The three cousins were bringing in the hay, together for once, and the notary was asleep with the alarm clock under her pillow. On the threshing floor stood the wheel with the three windows. Beside it lay a tin of dried beans, a sheet of paper, and the postcard with the giant. Everything may be touched.

## The laboratory

### 1. Three windows and a handle

The wheel changes a wrong pair until it is right. In the first window stands the side $x$ of the large field, in the second the side $y$ of the small ones, and in the third the miss $x^2-dy^2$. You put the handle at a number $m$ and pull. The wheel multiplies the pair by $(m,\ 1)$ and divides by the old miss. If this does not come out in whole numbers, it jams. In the picture the numbers of the handle lie in a row, so that there is room for the long ones in the windows.

A small help: only the second window needs a test. The wheel turns if $x+ym$ is a multiple of the miss, and otherwise it does not.

::: {.play #three-windows}
![](figs/01-en.svg)

**Can you bring a 1 into the third window, and in how many turns?** Before you begin, say how many turns you expect for thirteen fields. The person who built the wheel needed five.

On paper it goes like this. Write the start for thirteen fields in a row: $4$, $1$, $3$. Choose a number $m$ for which $4+1\cdot m$ is a multiple of $3$. The next row is $(4m+13)/3$, $(4+m)/3$ and $(m^2-13)/3$. Go on with the new row in the same way: $xm+13y$, then $x+ym$, both divided by the old miss without its sign, and $m^2-13$ divided by the old miss with its sign. Stop when the third number is $1$.
:::

Read on after you have tried it. These are two ways for thirteen fields. On the left the handle was always put at the good place nearest to the root of $13$, which is about $3.6$. On the right somebody was careless and took $5$ at the first turn instead of $2$.

| Turn | Handle | The windows | Handle | The windows |
|---:|---:|---|---:|---|
| start | | 4, 1, 3 | | 4, 1, 3 |
| 1 | 2 | 7, 2, −3 | 5 | 11, 3, 4 |
| 2 | 4 | 18, 5, −1 | 3 | 18, 5, −1 |
| 3 | 4 | 137, 38, −3 | 3 | 119, 33, 4 |
| 4 | 2 | 256, 71, 3 | 5 | 256, 71, 3 |
| 5 | 4 | 649, 180, 1 | 4 | 649, 180, 1 |

The careless way arrives too, and just as early. A second-best place only makes a detour round one window. No way with the handle between $1$ and $20$ needs fewer than five turns; the computer has tried them all. But if you often put the handle far from the root, the third number becomes large, and then the good places lie so far apart that there may be none left on the handle. So the rule "near to the root" is there to keep you from getting lost.

For sixty-one fields the handle goes $7$, $9$, $6$, $9$, $7$, $8$, $8$, $7$, $9$, $6$, $9$, $7$, $8$. That is thirteen turns, and at the end the giant stands in the windows. Here too there is no quicker way.

### 2. Two squares in the corners

You need fifty beans and a sheet of squared paper. Draw a square of $7$ by $7$ boxes. Now lay a square of $5$ by $5$ beans into the upper left corner, one bean in each box, and a second one of the same size into the lower right corner. In the middle the two squares overlap, and there you put two beans in a box. Before you do it, guess: are there more boxes with two beans, or more boxes with none?

![Figure 1. Two squares of 5 by 5 in the corners of a square of 7 by 7. In the middle lie two beans in each box, and two corners stay empty.](figs/02-en.svg)

In the middle there are $9$ boxes with two beans. In the other two corners there are $4$ and $4$ empty boxes. So one bean is left over, and it must be so: $25+25$ is one more than $49$.

But now look only at what does not fit. A square of $3$ by $3$ and two squares of $2$ by $2$ are again a large square and two equal small ones, and the large one has one more than the two together. The pair $(7,\ 5)$ with the miss $-1$ has the smaller pair $(3,\ 2)$ with the miss $1$ inside it. Do the same with $3$ by $3$ boxes and two squares of $2$ by $2$, and out comes $(1,\ 1)$ with the miss $-1$.

One can also go up. If the doubled middle has the side $x$ and each empty corner the side $y$, then a small square has the side $x+y$ and the large one $x+2y$. So the pairs for two fields come out of one another: $(1,\ 1)$, $(3,\ 2)$, $(7,\ 5)$, $(17,\ 12)$, $(41,\ 29)$, $(99,\ 70)$. At each step the miss changes only its sign. It is the wedding with $(1,\ 1)$, only this time one can touch it.

### 3. The sheet of paper that knows seventy

You need two sheets of A4 paper. Fold a corner of the first one so that the short side comes to lie exactly along the long side. The crease is the diagonal of a square. Open the sheet and lay its crease along the long side of the second sheet. Which is longer?

![Figure 2. The crease in the first sheet and the long side of the second. The eye finds no difference.](figs/03-en.svg)

You will find no difference, and yet there is one. An A4 sheet is $210$ millimetres wide and $297$ long, and $297/210$ is $99/70$. There it is, the third pair for two fields: $99^2$ is $9{,}801$, and $2\cdot70^2$ is $9{,}800$. The crease is $210\sqrt2$ long, about $296.985$ millimetres. What is missing is $0.015$ millimetres, and that is less than the paper is thick.

Why should a sheet be so? Cut across the middle, it should give two sheets of the same shape. Then the long side has to be to the short one as the short one is to half of the long one, and this holds only for $\sqrt2$. No whole numbers of millimetres can do that. So a pair is needed that misses as little as possible, and such pairs are made by Pell's equation.

## Puzzles

The first three need a pencil. For the last two you should also have something to eat.

1. The smallest answers for $10$, $26$ and $37$ fields can be found without searching. How? Look at which square lies just below each number.
2. For twelve fields the smallest answer is $(7,\ 2)$. Find the next two.
3. In a street the houses have the numbers $1,2,3$ and so on up to the end. In one house somebody notices that the numbers to the left of him have the same sum as those to the right. He lives in number $6$, and there are $8$ houses. What is the next larger street with such a house?
4. The right triangle with the sides $3$, $4$, $5$ has two short sides that differ by $1$. Find the next two with whole sides.
5. How near is $x/y$ to $\sqrt d$, if $x^2-dy^2=1$? Try it with $99/70$. To how many decimals does the pair with $1{,}766{,}319{,}049$ and $226{,}153{,}980$ give the root of $61$?
6. A small riddle of the Sun: the white cattle are half of the black ones and all the brown ones. The black are a third of the white ones and all the brown ones. What is the smallest herd? And what is the smallest one in which the white and the black together form a square?
7. Show that for five fields the miss is never $2$, $-2$, $3$ or $-3$.
8. For seven fields two different pairs have the same miss $2$, namely $(3,\ 1)$ and $(45,\ 17)$. Multiply the second by the mirror picture of the first, and divide by $2$. What comes out? Why does this always work if two pairs have the same miss $k$, their large sides leave the same remainder on division by $k$, and their small sides do so too?

::: {.answers}
**Answers.**

1. The numbers are $3^2+1$, $5^2+1$ and $6^2+1$, so $(3,\ 1)$, $(5,\ 1)$ and $(6,\ 1)$ have the miss $-1$. Their squares have the miss $1$: $(19,\ 6)$, $(51,\ 10)$ and $(73,\ 12)$. In general $d=c^2+1$ has the answer $(2c^2+1,\ 2c)$. It is the smallest, because the tower for such a $d$ has a period of one floor.
2. $(7+2\sqrt{12})^2=97+28\sqrt{12}$. The next pair is $14$ times the last one, less the one before: $(14\cdot97-7,\ 14\cdot28-2)=(1{,}351,\ 390)$.
3. If he lives in number $n$ and there are $m$ houses, then all numbers together are $n$ and twice the left side, which is $n+n(n-1)=n^2$. So $n^2$ is also $1+2+\cdots+m$, and this is the dance floor that is both a square and a triangle. After $36$ comes $1{,}225$, so house $35$ in a street of $49$.
4. For the short sides $a$ and $a+1$ and the long side $c$ we have $(2a+1)^2-2c^2=-1$. The pairs with the miss $-1$ are $(7,\ 5)$, $(41,\ 29)$ and $(239,\ 169)$. They give $3,4,5$, then $20,21,29$, then $119{,}120{,}169$.
5. From $(x-y\sqrt d)(x+y\sqrt d)=1$ it follows that $x/y$ is too large by $1/(y\,(x+y\sqrt d))$. For $99/70$ that is about $1/(70\cdot198)=1/13{,}860$, or $0.00007$. For the giant it is a little more than $10^{-18}$, so $17$ decimals are right.
6. Let $w$, $b$ and $z$ be the numbers of the white, black and brown ones. From $w=\frac b2+z$ and $b=\frac w3+z$ it follows that $w=\frac95z$ and $b=\frac85z$. The smallest herd is $9$, $8$ and $5$, together $22$. White and black are $17$, a prime, so for a square one must take the herd $17$ times: $374$ cattle.
7. On division by $5$ a square leaves only $0$, $1$ or $4$. The miss $x^2-5y^2$ leaves the same remainder as $x^2$. But $2$ and $-3$ leave $2$, and $3$ and $-2$ leave $3$.
8. The product is $(45\cdot3-7\cdot17\cdot1,\ 17\cdot3-45\cdot1)=(16,\ 6)$, and half of it is $(8,\ 3)$, the smallest answer. In general the misses multiply to $k^2$. The large side $x_1x_2-dy_1y_2$ leaves the same remainder as $x_1^2-dy_1^2=k$, so none, and the small side leaves the same as $x_1y_1-x_1y_1=0$. So one may divide both by $k$, and the miss becomes $k^2/k^2=1$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Is there an answer to $x^2-dy^2=1$? | Yes, endlessly many, if $d>0$ is not a square | For a square $d$ only the trivial one |
| How does one find the smallest? | Climb the tower of $\sqrt d$, or turn the wheel | It can be a giant, even for a small $d$ |
| How does one get all of them? | Take the powers of the smallest one | Another seed leaves some out |
| How do two pairs make a third? | Multiply $x+y\sqrt d$, and the misses multiply too | Both pairs must have the same $d$ |
| And one too few? | Exactly if the period is odd | Remainders can forbid it, but never promise it |
| And another right side $N$? | Look through one window, then use the seed | There may be no family, one, or several |
| How long is the answer? | About half a digit for each floor | It is a rule of thumb |

::: {.verse}
**What the Notary Wrote Down**

| Two crooked pairs may marry well.
|     Their misses multiply.
| The smallest pair, as all can tell,
|     Breeds all the rest, and I
|
| Have read each line of it out twice,
|     The tower and the wheel,
| The field too few, the floor (how nice!),
|     The cattle and their meal.
|
| One field is wider than the sun.
|     Nobody ploughs it yet.
| The farm remains with everyone.
|     The alarm clock has been set.
:::

## The next door

Towards noon a carpenter came up the hill, with a folding rule in one pocket and a pencil behind one ear. The barn needed a new door. "In my village there are no halves," said the carpenter. "If you saw a board through, you have two boards."

There was also an order that caused trouble. Somebody has two square table tops with tiles on them, perhaps of different sizes. The tiles are to be enough for three equal square floors, with none left over and none missing. In letters this is $x^2+y^2=3z^2$, in whole numbers above zero.

![Figure 3. Two trials. One tile is missing, or one is left over.](figs/04-en.svg)

Alice took the beans. With $1$ and $1$ one bean was missing for three floors of one tile. With $2$ and $3$ one was left over for three floors of four. She went on up to forty, and Oliver wrote the list. Often a single bean was in the way. It never came out.

The carpenter was in no hurry. For sixty-one fields the answer had been hiding behind ten digits, and nobody who stopped at forty would have found it. So the list proves nothing. But perhaps there is nothing hiding there at all. How does one prove that an equation has no answer, if there are endlessly many numbers to try?
