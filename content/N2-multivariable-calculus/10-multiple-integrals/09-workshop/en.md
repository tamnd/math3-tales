---
title: The Milkman's Kitchen
form: 2
quote: "Whoever has borrowed the potato, please bring it back. In one piece."
by: "Note from the cook, on the kitchen door of the snow store"
---

On the last evening the milkman left his kitchen to the two of them, with everything that lay on the table: paper with squares, a bowl of barley, a knife and a potato. He only asked them to clear up afterwards. Whoever comes in may join them. For each experiment there is a guess to make first, and what came out stands at the end of the puzzles.

## The laboratory

### First experiment: four bills

Beside the kitchen there is a pantry of $1$ by $1$ metre. In it the snow is $x^2+y^2$ metres high at the place $(x,\ y)$. Four people have guessed the volume in cubic metres: the cook says $0.50$, Oliver $0.60$, Alice $0.67$ and the mason $0.72$. Nobody integrates now. There is only a net, with boxes below the snow and lids above it. A bill is thrown out when it is smaller than the lower sum or larger than the upper sum.

::: {.play #four-bills}
![Figure 1. Four strips in each direction. On the left are the blue boxes, which stand in the snow. On the right are the orange lids, which lie above it, each with the box that it closes. All four bills still lie between the two sums.](figs/01-en.svg)

**Which bills can one throw out, and which one is left at the end?** Choose the bill that you believe. Then move the slider and make the net finer.

On paper: in a net with $n$ strips the lower sum is $\frac23-\frac1n+\frac1{3n^2}$ and the upper sum $\frac23+\frac1n+\frac1{3n^2}$. Calculate both for $n=4$, $6$, $15$, $20$ and $24$, and cross out the bills that do not lie between them.
:::

One more question for those who have moved the slider to its end: is the bill that is left the right one?

### Second experiment: grain on a quarter disc

Draw a square with the side $30$ centimetres on a large sheet of paper. Around one corner draw a quarter of a circle with the radius $30$ centimetres. The square stands for $1$ by $1$, so the quarter disc has the area $\frac\pi4$. Now let grain or rice fall evenly on the square, and count. Four times the share of the grains in the quarter disc is a value for $\pi$.

::: {.play #quarter-round}
![Figure 2. A hundred grains on the square. A computer has thrown them.](figs/02-en.svg)

**How many grains does one need so that the usual mistake is only 0.01?** Say a number aloud, and then throw. (On the page the computer throws, with its own random numbers, so you see other grains than we do.)

On paper: throw ten grains ten times, and add up the results as you go. Write down the value of $\pi$ after each throw.
:::

### Third experiment: a potato

This experiment needs a kitchen. Take a potato, a knife, paper with squares of $1$ centimetre, a pencil and a measuring jug. First measure the smallest box into which the potato fits: length, width and height. Multiply them. **How much of this box is potato: a third, half or two thirds?** Write down your guess.

Now cut the potato across, every $1$ centimetre. Lay each cut face on the paper, draw around it, and count the squares. Where the edge cuts a square, two halves count as one. Add up all the faces. Since the cuts are $1$ centimetre apart, this sum is about the volume in cubic centimetres.

![Figure 3. An invented potato, 8 cm long, 6 cm wide and 5 cm high. On the right are three of its cuts, at 0, 2 and 3 cm from the middle.](figs/03-en.svg)

At the end put all the pieces into the measuring jug with water. The water rises by the volume of the potato. Compare it with your sum.

## Puzzles

The first ones fit into a tea break. The last ones are for a longer evening.

1. A room has a floor of $3$ by $2$ metres, and the snow is $40$ centimetres high everywhere. How many glasses of milk does it cost, if one glass pays for ten litres?
2. On a floor of $1$ by $1$ metre the snow is $x+y$ metres high. The milkman puts a single rod into the middle and says: one cubic metre. How large is his mistake, and why?
3. Calculate $\iint xy^2\,dA$ for $x$ from $0$ to $2$ and $y$ from $0$ to $3$. Is there a way with only two short integrals?
4. Which of these sets on a floor of $1$ by $1$ have content zero: a thousand single points; a straight line from corner to corner; all places whose $x$ is a fraction?
5. On a floor of $1$ by $1$ the height at $(x,\ y)$ is the smaller of the two numbers $x$ and $y$. How large is the volume? It helps to cut the floor along a line first.
6. Calculate $\int_0^1\int_{\sqrt x}^1\cos(y^3)\,dy\,dx$.
7. From a board of $2$ by $2$ metres the square in the north-east corner is missing, with the side $1$ metre (Figure 4). Where does the rest balance? Can the balance point of a flat board lie where there is no wood at all?
8. A throw of $100$ grains has a usual mistake of $8$ litres. How many grains bring it down to $2$ litres? And how many times more points does a net of middle points need for the same step in three directions?
9. A tent is $1$ metre high. Its slice at the height $z$ is a square with the side $2\sqrt{1-z^2}$ (Figure 4). How large is its volume? Half a ball with the radius $1$ has discs with the radius $\sqrt{1-z^2}$ as slices. What does the tent say about its volume?
10. On an endless floor with $x\ge0$ and $y\ge0$ the snow is $e^{-x-y}$ metres high. How much is it? How far out must the fence of a square from $0$ to $a$ stand, so that less than one hundredth of the snow is missing?

![Figure 4. The board of puzzle 7, and the tent of puzzle 9 with one of its slices.](figs/04-en.svg)

::: {.answers}
**Answers.**

**The four bills.** One after the other they are thrown out, and only Alice's $0.67$ is left.

| Strips | 4 | 6 | 15 | 20 | 24 |
|---|---:|---:|---:|---:|---:|
| Lower sum | 0.438 | 0.509 | 0.601 | 0.618 | 0.626 |
| Upper sum | 0.938 | 0.843 | 0.735 | 0.718 | 0.709 |
| Thrown out | none | 0.50 | 0.60 | 0.72 | none |

But $0.67$ is wrong too. The only number that lies between all lower and all upper sums is $\frac23$. The net with $24$ strips is too coarse to see the difference of a third of a hundredth. This needs $301$ strips.

**The grain.** Our computer threw these grains one after the other:

| Grains | 10 | 100 | 1000 | 10000 |
|---|---:|---:|---:|---:|
| In the quarter disc | 9 | 80 | 778 | 7854 |
| Value for $\pi$ | 3.6 | 3.2 | 3.112 | 3.1416 |
| Usual mistake | 0.519 | 0.164 | 0.052 | 0.016 |

The last value is so good by luck, for the usual mistake is still $0.016$. A grain says $4$ or $0$, and the share in the quarter disc is $\frac\pi4$. So the usual mistake of one grain is $4\sqrt{\frac\pi4\,(1-\frac\pi4)}\approx1.64$, as in Tale 10.7, and that of $N$ grains is $\frac{1.64}{\sqrt N}$. For $0.01$ one needs about $27000$ grains, and for one more figure a hundred times as many.

**The potato.** The invented potato is a ball that was stretched and pressed. So each cut is a pressed disc, and its area can be calculated:

| Distance of the cut from the middle, cm | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Area, cm² | 23.56 | 22.09 | 17.67 | 10.31 | 0 |

All but the middle one occur twice, so the sum is $123.7$ cubic centimetres. The exact volume is $125.7$. Each piece holds more than a straight block on its smaller face and less than one on its larger face. (With the bumps of a real potato this need not be quite true.) So one has a lower sum, $100.1$, and an upper sum, $147.3$, and the sum of the cuts lies exactly in the middle. The box around the potato holds $8\cdot6\cdot5=240$, so about half of it is potato, $52$ hundredths.

**The puzzles.**

1. $3\cdot2\cdot0.4=2.4$ cubic metres are $2400$ litres, and that makes $240$ glasses.
2. The mistake is $0$. The height is a slanting flat board, and what it has too much on one side of the middle it lacks on the other.
3. The height is a product and the floor a box, so $\int_0^2x\,dx\cdot\int_0^3y^2\,dy=2\cdot9=18$.
4. The first two. Thin boards cover them with a total that is as small as one likes. The places whose $x$ is a fraction lie in every field of every net, so the upper sum stays $1$. But they have measure zero, because one may take infinitely many boards: one for each fraction, each half as large as the last one.
5. Cut along the line $x=y$. Where $y\le x$ the height is $y$, and there the volume is $\int_0^1\int_0^xy\,dy\,dx=\int_0^1\frac{x^2}2\,dx=\frac16$. The other half is its mirror image. Together this is $\frac13$.
6. In this order one gets stuck at once: no antiderivative of $\cos(y^3)$ can be written with the usual functions (we take this on trust). The knife meets $y=\sqrt x$ first, which is $x=y^2$. So the floor lies between $x=0$ and $x=y^2$, and the other order gives $\int_0^1\int_0^{y^2}\cos(y^3)\,dx\,dy=\int_0^1y^2\cos(y^3)\,dy=\frac{\sin1}3\approx0.280$.
7. The whole board has the area $4$ and balances at $x=1$, and the missing piece has the area $1$ and its middle at $x=\frac32$. So for the rest $\bar x=\frac{4\cdot1-1\cdot\frac32}3=\frac56$, and in the same way $\bar y=\frac56$. This is still wood. But a flat ring balances at the middle of its hole.
8. A quarter of the mistake costs $16$ times as many grains, so $1600$. The net must halve its step in three directions, and this takes $2^3=8$ times as many points.
9. $\int_0^14(1-z^2)\,dz=4\cdot\frac23=\frac83$ cubic metres. The disc at the height $z$ has the area $\pi(1-z^2)$, and that is $\frac\pi4$ of the square. This holds at every height, so it holds for the volumes too: half the ball has $\frac\pi4\cdot\frac83=\frac{2\pi}3$.
10. Inside the fence there is $\left(\int_0^ae^{-x}\,dx\right)^2=(1-e^{-a})^2$, and this goes to $1$ cubic metre. It is more than $0.99$ as soon as $e^{-a}$ is smaller than $1-\sqrt{0.99}\approx0.00501$, so from $a\approx5.3$ metres on.
:::

## The notebook of the chapter

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| 10.1 | How much snow is it? | $L\le\int_Qf\le U$ | Only one number is left between all sums | A height without a bound has no lid |
| 10.2 | Can one promise a small mistake? | One step length $\delta$ for the whole floor | Each continuous height on a closed box has a volume | A floor without its edge |
| 10.3 | What does a round edge cost? | Boards with a total below $\varepsilon$ | Content zero changes nothing | Dust in each field |
| 10.4 | May one cut? | $\int\left(\int f\,dy\right)dx$ | Two ordinary integrals, in either order | The height needs a bound |
| 10.5 | And a floor without four corners? | Inner limits with the outer letter | One order is often easier | Outer limits are numbers |
| 10.6 | How heavy, and where does it balance? | $m=\iint\rho\,dA$, $\bar x=\frac1m\iint x\rho\,dA$ | Mass, centre of mass, moment of inertia | Half the mass is not the balance point |
| 10.7 | And without a formula? | $v(Q)\cdot$ mean height | A net, or a throw with the mistake $v(Q)\frac\sigma{\sqrt N}$ | An uneven hand |
| 10.8 | And without an end? | Fences that grow | The round heap holds $\pi$, the bell $\sqrt\pi$ | With plus and minus first look at $\lvert f\rvert$ |

::: {.verse}
**What the Winter Came To**

| We caught the snow with boxes low
|     And lids that lay above.
| We made them smaller, row by row.
|     They fitted like a glove.
|
| We cut it north, we cut it east,
|     And both ways gave the same.
| We threw some grain, and to the feast
|     The hens, unbidden, came.
|
| We set a fence on endless ground
|     And pushed it far away.
| One thing is left: the ice is round,
|     And squares will not obey.
:::

## The next door

When the kitchen was clean again, the milkman stood at the window and pointed up. Above the snow store, in the last light, lay a glacier, and it was almost round. Alice drew a circle on the back of a bill and laid a net of squares over it. She counted $32$ fields that lay wholly on the ice. Another $28$ stuck out over the edge, and for each of them one had to argue.

"Then I would cut the net to fit the ice," said Oliver. He drew four rings at equal distances and twelve lines from the middle. Now there were $48$ fields, and none stuck out.

![Figure 5. The same round floor with squares and with rings. On the left the orange fields stick out. On the right the two marked pieces belong to the same net.](figs/05-en.svg)

The milkman was pleased. Then he put one finger on the piece at the very middle and another on a piece at the edge. Both reached over one ring and one twelfth of a turn. So both would stand in the book as one field. But the outer one was seven times as large as the inner one. If one measures in rings, by how much must one then multiply each piece, so that nobody is cheated?
