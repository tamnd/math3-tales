---
title: Throw the Grain
form: 2
quote: "I counted them all. Twice. They were delicious."
by: "A hen of the snow store, asked about the lake"
---

The sheet on the kitchen table was four kilometres wide and three kilometres high. At least that was written on its edge, and nobody in the kitchen of the snow store wished to argue with a map. It showed a lake with land all around it, $12$ square kilometres in all. How much of them was water? The shore ran in and out as it liked, with a bay in the west and a long nose in the east.

Cutting needs to know where the knife enters and where it leaves, and this shore tells nobody. But one thing is easy. For each single place one can see whether it is wet or dry. Alice took a handful of barley out of the sack for the hens and threw it high, so that the grains fell evenly over the whole sheet. Exactly $100$ grains lay on the map, and $40$ of them lay on the lake.

"So forty in a hundred parts of the map are water," she said. "$0.4\cdot12=4.8$ square kilometres."

![Figure 1. The map with 100 grains. The full dots lie on the lake, the open rings lie on land. (For this page a computer has thrown the grain.)](figs/01-en.svg)

This is a method, and it has the name of a town with a famous casino: the **Monte Carlo method**. When each place on the floor $Q$ is equally likely, a grain falls on the lake with a chance that is the lake's share of the floor. So the share among many grains is about the share of the area. It works for snow as well. Then a grain does not say "wet" or "dry", it says how high the snow is at its place. The mean of all these heights is about the mean height, and the volume is the area of the floor times the mean height:

$$\int_Qf\approx v(Q)\cdot\frac{f(\mathbf x_1)+f(\mathbf x_2)+\dots+f(\mathbf x_N)}N$$

For the lake $f$ is $1$ on the water and $0$ on the land. Nobody needs a formula for the shore, and nobody integrates anything.

## The hens

Before the milkman could count for himself, the door stood open for a moment too long.

::: {.verse}
**The Hens**

| A hundred grains lay on the sheet,
|     Some dry and some in water.
| A hen came by on careful feet
|     And brought along her daughter.
|
| They did not care about the shore,
|     They had not come to measure.
| The lake held forty and no more.
|     They swallowed it with pleasure.
:::

So Alice threw once more, and now only $38$ grains lay on the lake. That makes $4.56$ square kilometres. The lake had not changed. The milkman got his stomach ache, because this was again a case of "about", and this time nobody could even say how much "about" was. She took more grain.

| Grains | 100 | 100 | 400 | 1600 | 6400 |
|---|---:|---:|---:|---:|---:|
| On the lake | 40 | 38 | 172 | 672 | 2668 |
| Area in square kilometres | 4.80 | 4.56 | 5.16 | 5.04 | 5.00 |

(The land surveyor of the valley has measured the lake with much patience, and he found $5.00$.) How many times more grains does one need if the mistake shall be only half as large? Say a number before you read on.

## The usual mistake

Ask one single grain. It says "everything is lake", which is $12$, or "no lake", which is $0$. The truth is $5$, so the grain is wrong by $7$ or by $5$. Of twelve grains about five say $12$, and seven say $0$. The mean of the squares of the mistakes is therefore $\frac{5\cdot7^2+7\cdot5^2}{12}=35$. The root of it, $\sqrt{35}\approx5.9$, is the usual mistake of one grain. Its school name is **standard deviation**.

How do two grains work together? Say that the first one is wrong by $7$. The second one knows nothing of it. In five of twelve cases it is $7$ too high, in seven cases $5$ too low, and the product of the two mistakes is on average

$$\frac{5\cdot(7\cdot7)+7\cdot(7\cdot(-5))}{12}=0$$

With a first mistake of $-5$ it comes out the same way. Now add the mistakes of $N$ grains and square the sum. All products of two different mistakes are $0$ on average. What stays is $N$ squares, each about $35$. So the sum of the mistakes is about $\sqrt{35N}$, and not $N$ times $5.9$: too much and too little partly cancel. For the mean one divides by $N$:

$$\text{usual mistake}=\frac{\sqrt{35}}{\sqrt N}\approx0.59\ \text{ for }N=100$$

In schools this is called the **standard error**. The root answers the question. For half the mistake one needs $4$ times as many grains, and for a tenth of it $100$ times as many. It is not a promise for each throw. About two throws out of three have a smaller mistake than this, and about $95$ in $100$ stay below twice as much. We take these two shares on trust, and the reason belongs to the theory of chance.

"But you put in the $5$," said the milkman, "and the $5$ is what we are looking for." He was right. Who has only the grains takes their own share instead. If the share $p$ of the grains is wet, the same calculation gives $12\sqrt{p\,(1-p)}$ for one grain. Alice's first throw had $p=0.4$, and so

$$12\cdot\sqrt{\frac{0.4\cdot0.6}{100}}\approx0.59$$

The grains alone say: $4.8$ square kilometres, and a mistake of about $0.59$ is usual.

![Figure 2. Each dot is the result of one whole throw, twenty throws for each number of grains. The band shows the usual mistake. With four times as many grains it is half as wide. In the first column nine of the twenty dots lie outside: two out of three is a share for very many throws.](figs/02-en.svg)

Oliver had already thrown too. He had held his hand low over the middle of the map, so as not to lose any grain under the stove, and he got $85$ grains in the water and a lake of $10.2$ square kilometres. Here no larger number of grains helps. If some places are more likely than others, the result tells more about the hand than about the lake.

![Figure 3. Left: Alice's first throw, even over the whole map. Right: Oliver's throw from a hand low over the middle. The same lake, but 85 instead of 40 grains.](figs/03-en.svg)

## The patient net

The milkman does not trust the air. He prefers a net with one rod in the middle of each field, as in Tale 10.1. Which is better? They tried both on the blue room, where the snow is $e^{x+y}$ decimetres high and the volume is known: $295.2$ litres. All mistakes here are in litres, and a computer has added the many rods.

| Rods or grains | 4 | 16 | 64 | 256 | 1024 |
|---|---:|---:|---:|---:|---:|
| Mistake of the net | 6.07 | 1.53 | 0.38 | 0.10 | 0.02 |
| Usual mistake of a throw | 61.0 | 30.5 | 15.2 | 7.6 | 3.8 |

The net wins, and not by a little. Four times as many points halve the mistake of the throw, but they bring the mistake of the net down to a quarter. Why? Look at one field. At its middle one lays a flat board against the snow, so that it touches. On one side the board rises above the measured height, and on the opposite side it falls by the same amount. Over the whole field this cancels, so the slant costs nothing. Only the bending is left, the gap between the snow and the board. It grows with the square of the distance: at half the distance the gap is a quarter as large. (For the heights $xy$ of Tale 10.1 even the gap cancels. The snow lies above the board in two opposite corners of the field and just as far below it in the other two. That is why sixteen rods were enough there.)

![Figure 4. One field of the net, seen from the side. What the slanting board has too much on the right it lacks on the left. Only the narrow gap between the board and the snow remains.](figs/04-en.svg)

One must add that this reason needs snow without jumps and kinks. At the shore of the lake the height jumps from $0$ to $1$, and the mistake comes from the fields that the shore cuts. A net of $12$ by $9$ middle points has $44$ of them on the lake, which makes $4.89$. That is still good. It also remains true that the mistake is at most the area of all the fields that the shore cuts, and with a finer net this area shrinks to $0$. But nobody promises a quarter of the mistake for four times as many points any more.

## Ten directions

So never throw grain? The milkman has ten rooms, and nobody knows how high the snow will lie in them next winter. Each height can be anything from $0$ to $1$ metre. A possible winter is thus a list of ten numbers, a point on a floor with ten directions. For his bill the heights are added, so ten ordinary means would do, one for each room. But he also wants one measuring rod for the fullest room, and asks how high the snow in the fullest room is on average. This number is no sum. It depends on all ten heights together, and its mean is an integral with ten variables.

Let him try his net, with no more than two rods in each direction. On a line that makes $2$ rods, on a square $4$, in a cube $8$. With ten directions there are $2^{10}=1024$, and with twenty directions $2^{20}=1\,048\,576$. Nobody would call two rods in a direction a fine net.

![Figure 5. Two rods in each direction: 2 on a line, 4 on a square, 8 in a cube. Each new direction doubles their number.](figs/05-en.svg)

Even with smooth snow the mistake of the net goes only with the square of the step. Half the step leaves a quarter of the mistake, and for this every direction needs twice as many rods, all $n$ directions together $2^n$ times as many. For half the mistake the step must become $\sqrt2$ times smaller, because $\big(\frac1{\sqrt2}\big)^2=\frac12$. Then every direction needs $\sqrt2$ times as many rods, and $n$ directions $(\sqrt2)^n=2^{n/2}$ times as many. In the reason for the throw, however, the number of directions did not occur at all.

| For half the mistake | 2 directions | 4 directions | 10 directions | 20 directions |
|---|---:|---:|---:|---:|
| Net, points times | 2 | 4 | 32 | 1024 |
| Throw, points times | 4 | 4 | 4 | 4 |

![Figure 6. The price of half the mistake: for each point that one has now, one needs so many. The net begins cheaper, at four directions both cost the same, and then the throw is cheaper.](figs/06-en.svg)

Alice let a computer throw a hundred winters. In the fullest room the snow was $0.91$ metres high on average, with a usual mistake of $0.01$. (The exact value is $\frac{10}{11}$.) So with few directions and smooth snow one takes the net, and with many directions or a wild shore one throws.

## The road so far

![Figure 7. The road from a handful of barley to the price of ten directions.](figs/07-en.svg)

The hens had been locked up, the lake was paid for, and only one door of the snow store was left. It is the last one in the corridor, and it leads into the mountain. The milkman opened it a hand's breadth. Snow lay there, lower and lower, as far as the lamp reached. There was no wall at the other end. One can throw grain evenly only on a floor that stops somewhere. What becomes of an integral when the floor does not stop?

## The mathematical secret

> **Net of middle points:** cut the box $Q$ into fields whose diagonal is at most $d$. If $f$ has continuous second derivatives and bends by at most $M$ in each direction, then
>
> $$\Big|\int_Qf-\sum_Rf(\mathbf c_R)\,v(R)\Big|\le\frac{M\,d^2}8\,v(Q)$$
>
> where $\mathbf c_R$ is the middle point of the field $R$.
>
> **Monte Carlo method:** let $\mathbf x_1,\dots,\mathbf x_N$ fall independently, and evenly over $Q$. Then
>
> $$\int_Qf\approx\frac{v(Q)}N\sum_{i=1}^Nf(\mathbf x_i)\quad\text{with the usual mistake}\quad v(Q)\,\frac\sigma{\sqrt N}$$
>
> where $\sigma$ is the standard deviation of the height $f$ on $Q$, the root of the mean square of $f$ minus its mean.
>
> **Half the mistake:** in $n$ directions the net needs about $2^{n/2}$ times as many points, the throw $4$ times as many.

How to read the signs: $v(Q)$ is the area or the volume of the box $Q$, and for the map it was $12$. The bold $\mathbf x_i$ is the place of the $i$th grain with all its coordinates. "Bends by at most $M$" means: walk over $Q$ along any straight line, one unit of length in each unit of time. The second derivative of the height by the time then lies between $-M$ and $M$. (For the height $x^2$ it is $2$ on the way to the east and $0$ on the way to the north, so $M=2$.) From the middle to the edge of a field it is at most $\frac d2$, so the gap to the flat board is at most $\frac12M(\frac d2)^2=\frac{Md^2}8$. The letter $\sigma$ is read "sigma". On the map $f$ is only $1$ or $0$, and a grain says $12f$. So its usual mistake $\sqrt{35}$ is $12\,\sigma$, which is $v(Q)\,\sigma$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Monte Carlo method | Grains on the map | An integral without a formula for the floor |
| Usual mistake $\sigma v(Q)/\sqrt N$ | The band gets half as wide | Say how large "about" is |
| Falling evenly | Oliver's hand over the map | The one condition of every throw |
| Net of middle points | A board that touches in the middle | Few directions, smooth snow |
| Many directions | Two rods in each of twenty directions | See when the net becomes too dear |

## Think about it

1. Why does the mistake of the throw not become ten times smaller when one takes ten times as many grains?
2. Measure $\iint(x^2+y^2)\,dA$ on the floor of $1$ by $1$ with one rod in the middle, and then with $2$ by $2$ rods. The exact value is $\frac23$. How do the mistakes compare?
3. What if the lake filled the whole map? How large would the usual mistake of the throw be then?

::: {.answers}
**Answers.** 1. The mistakes of single grains partly cancel, and their sum grows like $\sqrt N$. Divided by $N$ this leaves $\frac1{\sqrt N}$. Ten times as many grains make the mistake about $\sqrt{10}\approx3.2$ times smaller. 2. One rod at $(\frac12,\ \frac12)$ gives $\frac14+\frac14=\frac12$. Four rods at the places with the coordinates $\frac14$ and $\frac34$ give $2\cdot\frac12(\frac1{16}+\frac9{16})=\frac58$. The mistakes are $\frac23-\frac12=\frac16$ and $\frac23-\frac58=\frac1{24}$, a quarter of it. 3. It would be $0$. Every grain would say $12$, and it would be right. The method is the surer, the less the answers of the grains differ.
:::

## History notes

**A card game in bed.** In 1946 the mathematician Stanislaw Ulam was recovering from an illness and played patience. He asked himself how likely it is that a Canfield solitaire, a game with $52$ cards, comes out. He tried for a long time to calculate it. Then he wondered whether it would not be more practical to lay the game out a hundred times and to count. He told John von Neumann of this idea, and in 1949 he and Nicholas Metropolis published an article with the title "The Monte Carlo Method". A hundred games are a hundred grains, and the successful ones lie on the lake.

*Source: R. Eckhardt, "Stan Ulam, John von Neumann, and the Monte Carlo Method", Los Alamos Science, Special Issue 1987; MacTutor History of Mathematics, "Stanislaw Ulam".*

**Sticks over the shoulder.** Georges-Louis Leclerc, Comte de Buffon, is known for his studies of nature. He also made an experiment that looks strange from behind. He threw sticks over his shoulder onto a tiled floor and counted how often a stick fell across a line between two tiles. In 1777 he described the experiment with a needle, and people argued much about it. The chance can be calculated, and the number $\pi$ occurs in it. So whoever throws often enough and counts gets a value of $\pi$ from the floor, with the usual mistake of a throw.

*Source: MacTutor History of Mathematics, "Georges Louis Leclerc Comte de Buffon".*
