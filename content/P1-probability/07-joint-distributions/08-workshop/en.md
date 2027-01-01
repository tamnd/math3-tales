---
title: Three Logs for the Stove
form: 2
quote: "I was asked to keep the soup warm. Nobody asked who would pick up the lentils round my feet."
by: "The stove in the kite loft"
---

At the end of winter the stove in the kite loft still wants a new log every hour, and when the gong sounds at nine, Alice and Oliver go home. Beside the stove lay three logs. On the round table lay the straw from the broom, two strips of paper and 36 cards. One straw does not live through many experiments, and the broom needs the others, so the kite maker put a packet of spaghetti in its place.

"One thing for each log," she said. "If you are not ready in time, the stove goes out, and you will have to think in a scarf."

You need no loft for it. A kitchen will do, and nothing here gets hotter than the soup.

![Figure 1. Three logs, three things on the round table, and a cat who has chosen a place near the stove.](figs/01-en.svg)

## The laboratory

### First experiment: spaghetti on a lid

You need a round lid, a ruler, a bottle, a lentil and a handful of dry spaghetti. The spaghetti must be longer than the lid is wide. Lay it across the lid in the three ways of the sixth tale:

1. **Edge:** spin the bottle twice, mark two points on the edge, and lay the spaghetti through both.
2. **Ruler:** spin the bottle once, lay the ruler from the centre in this direction, and choose a place on it with closed eyes. Lay the spaghetti there at right angles. (A hand does not choose quite evenly. Slips of paper with the numbers of the ruler, drawn from a bowl, are better.)
3. **Lentil:** drop the lentil until it stays on the lid. It marks the middle of the chord, the piece between the edges.

In the tale we asked how often the chord is long. Now measure it. Lay twenty in each way and take the mean of the lengths. *Which way gives the longest chords on the average, and which one the shortest?* Write down your guess first. On a screen there is a machine below, which also asks for your guess before it throws. On paper you need only the lid.

::: {.play #straw-ways}
![Figure 2. A lid with a ruler, a lentil and one piece of spaghetti. How long is the chord on the average?](figs/02-en.svg)

On paper: let the radius be 1. At the distance $r$ from the centre the chord has the length $2\sqrt{1-r^2}$. For the ruler the mean is the area under this curve from 0 to 1. For the lentil the distance has the density $2r$. For the edge, take the angle $\alpha$ of the sixth tale, between the chord and the line to the centre. It is flat between 0 and a right angle, and half the chord is $\cos\alpha$, so the length is $2\cos\alpha$.
:::

### Second experiment: two dice with odd numbers

While the second log burnt, Oliver found two dice in a drawer, and somebody had numbered them in a strange way. The first one has 1, 2, 2, 3, 3, 4 on its six faces, the second one 1, 3, 4, 5, 6, 8. You can make them from two sugar cubes and a pencil.

Which sum is the most frequent, and in how many of the 36 cases does it come? Do not throw yet, take two strips of paper as in the fourth tale. Each one has a cell for each number from 1 to 8, and in the cell stands the count of faces with this number.

| Number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| first strip | 1 | 2 | 2 | 1 | 0 | 0 | 0 | 0 |
| second strip | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 |

Turn the second strip round and slide it along the first one. Where two cells stand one above the other, multiply, and add up the products. Figure 3 shows the place for the sum 5. Do the same for all sums from 2 to 12.

![Figure 3. The strips for the sum 5. Above each other stand 1 and 4, 2 and 3, 3 and 2, 4 and 1.](figs/03-en.svg)

You have seen these eleven numbers before. *Where?* And if a friend rolls these two dice, or two usual ones, behind a book and calls out nothing but the sum, can you find out which pair it is? What if the friend also says whether both dice show the same number?

### Third experiment: thirty-six cards

The last log is for the cards. Each card is a kite. On it stands its drift, left, middle or right, and its height, low or high. There are 12 cards for each drift, and 12 of the 36 are low. Draw six fields and lay out the cards like this:

| | left | middle | right |
|---|---:|---:|---:|
| high | 10 | 8 | 6 |
| low | 2 | 4 | 6 |

One draws a card blind. Let $X$ be $-1$, $0$ or $1$ for left, middle and right, and let $Y$ be 0 for low and 1 for high. The mean of $X$ is 0, so the covariance is the mean of $XY$. Only the high kites on the left and on the right count in it, and here it is $\frac{6-10}{36}=-\frac4{36}$.

Now make swaps. A low kite and a high one from two different columns change their columns. That is a trade as in the second tale: four fields change by one, and the edges stay as they are. *Find a table with the covariance 0 in which $X$ and $Y$ are not independent. Then find another one. How many are there?* And how large can the covariance become?

::: {.play #kite-trade}
![Figure 4. The thirty-six cards at the start: 2, 4 and 6 low ones. The arrows show one swap: a low kite goes from the left to the middle, and a high one comes back.](figs/04-en.svg)

On paper: lay out 36 slips, 12 of them with a cross for the low kites. The buttons on the screen swap only between neighbouring columns, so a swap between left and right takes two steps there. Call the numbers of the low cards on the left, in the middle and on the right $a$, $b$ and $c$. Then $a+b+c=12$, and the covariance is $\frac{(12-c)-(12-a)}{36}=\frac{a-c}{36}$. For independence each column must have the same share of low cards.
:::

## Puzzles

1. Of all kites, $\frac3{10}$ fly high and $\frac4{10}$ pull strongly. Between which limits does the chance lie that a kite drawn blind does both? What is it if the two are independent?
2. A lentil falls on a round table with the radius 1, and no part of the table is preferred. Let $X$ and $Y$ be its distances to the east and to the north of the centre, with a minus sign to the west and to the south. Are they independent? What is their covariance?
3. Two friends want to meet on the pier. Each comes at some moment between six and seven, flat and independent of the other, and waits a quarter of an hour. How likely is it that they meet?
4. Two strings are cut independently, each to a length that is flat between 0 and 1. What is the density of the longer one, and what is its mean?
5. $X$ has the variance 4, $Y$ has the variance 9, and $X+Y$ has the variance 19. Find the covariance, the correlation and the variance of $X-Y$.
6. A die is thrown 36 times. Let $S$ be the number of sixes and $T$ the number of ones. Is their covariance positive or negative? Find it without a table. (The number of throws with a one or a six is $S+T$.)
7. In the sixth tale the kites come down round a peg. The errors to the east and to the north are independent and standard normal, counted in steps. How large is the circle round the peg in which a kite comes down with the chance $\frac12$?
8. In the seventh tale the heights of father and son follow the bivariate normal law, both with the mean 175 and the standard deviation 7 centimetres, and with the correlation $\frac12$. A father is 168 centimetres tall. What height should one expect for his son, and how likely is it that the son is taller than his father?
9. $X$ and $Y$ are independent and standard normal. Are $X+Y$ and $X-Y$ independent? (For two dice they are not: if the sum is 12, the difference is 0.)

::: {.answers}
**Answers.**

1. Between 0 and $\frac3{10}$. It can be 0 because $\frac3{10}+\frac4{10}$ is less than 1, and it cannot be greater than the smaller of the two. If the two are independent, it is $\frac{12}{100}$.
2. They are not independent. The chance of $X>0.8$ is positive, and so is that of $Y>0.8$. Both at once would lie outside the table, so the chance of both is 0 and not the product. The covariance is 0: to each place there is a mirror image with $-x$ instead of $x$, and the products cancel.
3. Draw the two times as a point in a square with the side 1. They miss each other in two triangles with the legs $\frac34$, which together make a square of the area $\frac9{16}$. So they meet with the chance $\frac7{16}$.
4. The longer one is at most $x$ if both are, so with the chance $x^2$. The density is $2x$, and the mean is $\int_0^1x\cdot2x\,dx=\frac23$.
5. $19=4+9+2\operatorname{Cov}(X,Y)$, so the covariance is 3. The correlation is $\frac3{2\cdot3}=\frac12$, and the variance of $X-Y$ is $4+9-6=7$.
6. Negative, because each throw that shows a six cannot show a one. $S+T$ is binomial with 36 trials and the chance $\frac13$, so its variance is $36\cdot\frac13\cdot\frac23=8$. $S$ and $T$ have the variance $36\cdot\frac16\cdot\frac56=5$ each. From $8=5+5+2\operatorname{Cov}(S,T)$ we get $-1$.
7. From $1-e^{-r^2/2}=\frac12$ comes $e^{r^2/2}=2$. The exponent with which $e$ gives 2 is called $\ln2$ and is about $0.69$. So $r=\sqrt{2\ln2}\approx1.18$ steps.
8. The father is 7 below the mean, so one expects $3.5$ below, $171.5$ centimetres. The standard deviation round it is $7\sqrt{1-\frac14}\approx6.06$, and 168 lies $\frac{3.5}{6.06}\approx0.58$ of it below. So the son is taller with the chance $0.72$.
9. Yes. With $u=x+y$ and $v=x-y$ one has $x^2+y^2=\frac{u^2+v^2}2$. A square with the side 1 for $x$ and $y$ becomes a square with the side $\sqrt2$ for $u$ and $v$, standing on a corner. All areas become twice as large, so the thickness is divided by 2, and the density is $\frac1{4\pi}e^{-u^2/4}e^{-v^2/4}$, a product of a part with $u$ and a part with $v$.

*The spaghetti.* The ruler gives the longest chords, $\frac\pi2\approx1.57$ radii on the average: the area under $2\sqrt{1-r^2}$ is half a disc. The lentil gives $\int_0^12\sqrt{1-r^2}\cdot2r\,dr=\frac43\approx1.33$, and the edge gives $2\cdot\frac2\pi\approx1.27$. On a lid with the radius of 10 centimetres that is $15.7$, $13.3$ and $12.7$ centimetres. In one evening, which a computer played with twenty of each, it was $15.1$, $13.6$ and $10.7$. The lentil and the edge are so close together that in about one evening of three they come in the other order.

*The odd dice.* The most frequent sum is 7, in 6 of 36 cases. The sums 2 to 12 come 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1 times, just as with two usual dice. So the sums alone never tell which pair it is, however often the friend rolls. But two usual dice show the same number in 6 of 36 cases, and the odd ones only in 4: once 1 and 1, twice 3 and 3, once 4 and 4. Two different pairs can have the same law of the sum.

*The cards.* The covariance is 0 if $a=c$. The low rows are then

$$\begin{gathered}(0,12,0),\ (1,10,1),\ (2,8,2),\ (3,6,3),\\(4,4,4),\ (5,2,5),\ (6,0,6).\end{gathered}$$

Only $(4,4,4)$ is independent, so there are six tables of the kind we looked for. In the first one the middle kites are all low and the others all high, like the kites beside the pier in the fifth tale. The covariance is largest with all 12 low kites on the left. Then it is $\frac{12}{36}=\frac13$.
:::

## The notebook of the chapter

While the last log burnt down, Alice wrote the whole chapter on one page.

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| Two numbers from one kite | What do two lists not know? | The pair $(X,Y)$ and its table | A chance for each region | Two lists do not make a table |
| The sum at the edge | What stays if one looks at one number only? | $f_X(x)=\int f(x,y)\,dy$ | The marginal laws | Many tables have the same edges |
| If the table is a product | When may one multiply? | $f(x,y)=f_X(x)f_Y(y)$ | Independence | One good cell is not enough |
| Two winds added | What does the hook feel? | $\int f_X(x)f_Y(s-x)\,dx$ | The law of the sum | Only if they are independent |
| They go up together | How much do they go together? | $\operatorname{Cov}(X,Y)$ and $\rho$ | The variance of a sum | 0 does not mean independent |
| A straw on a round table | How does one draw? | $f\cdot\lvert J\rvert$ | New numbers for the same point | Thickness is not chance |
| Tall fathers | What does the one say of the other? | $y=\rho x$, in standard units | The best line | It is less steep than Oliver bets |

::: {.verse}
**Two Winds on One String**

| I had two books, and each was true,
|     One height, one pull a line.
| But what the two together knew
|     Was in no book of mine.
|
| So now I set one point a day
|     For height and pull as one,
| And ask how much the first can say
|     Of what the next has done.
|
| Sometimes it tells me half the rest,
|     Sometimes no word at all.
| A zero is a doubtful test:
|     It may hide rise and fall.
:::

## The next door

The gong sounded, and the stove was allowed to go out. The way home led past the orchard, and there was still a light between the trees. The gardener stood on a ladder, looked at a branch with buds, and then down at a pile of empty baskets.

"How many does one need in autumn?" asked Oliver.

The buds tell something about the apples, but not all. What is the best guess for somebody who has seen only the buds?

![Figure 5. The orchard in the evening. Buds on the branch, and empty baskets under the tree.](figs/05-en.svg)
