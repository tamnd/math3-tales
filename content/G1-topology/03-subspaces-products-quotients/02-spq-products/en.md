---
title: When Two Worlds Combine
form: 2
quote: "Customers may choose the temperature of as many tubs as they like, provided that they finish."
by: "Notice on the endless ice cream machine"
---

The ice cream shop on the square of Topolia has three flavours, two shapes of cone and one opinion, which is that a person who hurries should not eat ice cream. The queue agreed with this. It had brought chairs.

Oliver took chocolate in a pointed cone. Alice took strawberry in a cup-shaped one. Möbius, who could not see a shelf without counting it, asked the ice cream man in how many ways he could serve one scoop. "Six," said the ice cream man. "And you have three flavours and two cones," said Möbius. He looked pleased, as if a sleeve had fitted at the first try.

![Figure 1. Each scoop is a pair: one flavour and one cone. Three and two give six pairs.](figs/01-en.svg)

From two sets $X$ and $Y$ you can make a new set. Its points are all the pairs $(x,y)$ with $x$ from $X$ and $y$ from $Y$, and it is called the **product**, $X\times Y$. For flavours and cones that is the whole story. But a world in Topolia is more than its points. It also has a list of open sets, the neighbourhoods in which each resident has some room on all sides. If $X$ and $Y$ are worlds, each with its list, what is a neighbourhood of a pair?

## An ant and a ladybird

The ant from the garden had come along on Oliver's collar, and a ladybird had been in the strawberries. Professor Abel laid two pieces of string on the table, each marked from 0 to 1, and gave one string to each animal. The ant sat at $0.35$ and the ladybird at $0.65$.

Two animals and two strings are a lot to keep an eye on. So Alice drew the two strings at a right angle, and put down one single dot at $(0.35,\ 0.65)$. The dot knows where both animals are. If the ant walks, the dot moves to the left or to the right. If the ladybird walks, it moves up or down. All the dots together fill a square.

![Figure 2. One point of the square tells the places of both animals. Its shadow on each side is the place of one of them.](figs/02-en.svg)

"Both of them live in one dimension," said Oliver, "but together they live in two." The way back is easy as well. Light the square from above, and the shadow of the dot on the lower side is the place of the ant. Light it from the side, and you see the ladybird. These two shadows are maps, $p_1(x,y)=x$ and $p_2(x,y)=y$, and they are called the **projections**.

## Two strips cross

What should count as open in the square? When the dot glides without a jump, neither animal may jump, so the least that we can ask for is that both shadows are continuous. That means: the points which land in an open set are an open set themselves. So take a neighbourhood $U$ on the string of the ant. The dots whose ant is in $U$, wherever the ladybird may be, form an upright strip, and we must call this strip open. In the same way, each neighbourhood $V$ of the ladybird makes a level strip.

Now the rules of a topology do the rest. Where two open sets cross, there is an open set. An upright strip and a level strip cross in a rectangle, $U\times V$. The weaver does it just like this, with one thread up and one thread across.

![Figure 3. The strip over U and the strip beside V cross in the open rectangle U × V. The dashed edges do not belong to it.](figs/03-en.svg)

And a union of open sets is open, so all unions of rectangles have to go on the list. There we may stop, because these unions already obey the rules. Unions of unions are unions. And two unions cross in the places where a rectangle of the one meets a rectangle of the other, each of which is a rectangle again. This list is the **product topology**. It is the shortest list for which both shadows are continuous. Nobody has to learn it by heart, because it is what the two strips force on us.

It is a common mistake to think that every open set of the square is such a rectangle. The rectangles are only the bricks. Take a round pond without its edge. Oliver wanted to fill it with rectangular bricks, and he laid the largest square that would go in. It covered about 64 hundredths of the pond. He filled the gaps with smaller squares and the new gaps with still smaller ones. No finite number of bricks will ever do it, because there is always a thin gap somewhere along the round edge. But an open set may be a union of as many bricks as you like. Each single point of the pond is a little way from the edge, so there is a brick round it that fits. All these bricks together are the pond.

![Figure 4. Bricks of five sizes in a round pond. The largest covers about 64 hundredths. The gaps that are left get still smaller bricks, without end.](figs/04-en.svg)

You can see the same thing in a world so small that it fits on a cone. It has two points, $a$ and $b$, and three open sets: the empty set, $\{a\}$, and $\{a,b\}$. Whoever wants a neighbourhood of $b$ gets $a$ as well. Cross this world with itself, and there are four pairs and six open sets.

| Open set of the product | Which pairs | Is it a rectangle? |
|---|---|---|
| empty | none | yes, $\varnothing\times\varnothing$ |
| one corner | $(a,a)$ | yes, $\{a\}\times\{a\}$ |
| one strip | $(a,a),\ (a,b)$ | yes, $\{a\}\times\{a,b\}$ |
| the other strip | $(a,a),\ (b,a)$ | yes, $\{a,b\}\times\{a\}$ |
| both strips together | $(a,a),\ (a,b),\ (b,a)$ | no |
| everything | all four | yes, $\{a,b\}\times\{a,b\}$ |

![Figure 5. The six open sets of the small product, where ab stands for the pair (a, b). The fifth is a union of two strips, and no single rectangle is equal to it.](figs/05-en.svg)

## Watching one animal with each eye

What is the use of all this? Suppose that both animals walk about, and the dot walks about in the square. Is the dot moving without jumps? You need not look at the dot at all. Look at the ant with one eye and at the ladybird with the other. The dot is in the rectangle $U\times V$ exactly while the ant is in $U$ and the ladybird is in $V$. The moments with the ant in $U$ form an open set of the time, and so do the moments with the ladybird in $V$, so the moments which they share form an open set as well. So a map into a product is continuous exactly when each of its coordinates is continuous. With a thousand animals it is the same.

The shadows have a second good habit. The shadow of an open set is open, because the shadow of a brick $U\times V$ is $U$, and the shadow of many bricks is the union of their shadows. Oliver at once supposed that the shadow of a closed set is closed. Professor Abel took a paper napkin and drew the curve $xy=1$ on it. The curve runs along both axes for ever and never touches them. It is a closed set of the plane, for every point beside it has some room without it. And its shadow on the level axis? Over $x=0.01$ the curve is $100$ high, but it is there. Only over $x=0$ is there nothing. So the shadow is the whole line without the point 0, and that is not closed.

![Figure 6. The curve xy = 1 is closed in the plane. Its shadow is the line without the point 0, and the shadow is not closed.](figs/06-en.svg)

Closures are better behaved. To close a rectangle, close each side: the closure of the square without its edges is the square with them, $\overline{(0,1)\times(0,1)}=[0,1]\times[0,1]$.

## One wish for each tub

Behind the shop stood the ice cream man's new machine. It had tubs without end, numbered 1, 2, 3 and so on, and it had one lever. Set the lever to $t$ degrees, and every tub goes to $t$ degrees. The state of the machine is an endless list $(x_1,x_2,x_3,\dots)$ with one temperature for each tub, so it is a point in a product of infinitely many lines.

Oliver was invited to say how he would like his ice cream. A customer may have a wish for a tub, he learned, such as: tub 1 must be less than one degree away from 0. He reasoned that in a product of two you make a wish for both, so in an endless product you make a wish for all. And he started to dictate. Tub 1, less than 1 degree from 0. Tub 2, less than $\frac12$. Tub 3, less than $\frac13$. Tub $n$, less than $\frac1n$.

::: {.verse}
**The Endless Order**

| "One full degree for tub the first,
|     And half for tub the second,
| A third for three, a fourth for four!"
|     (He had it neatly reckoned.)
|
| The ice cream man took hold and pushed.
|     The lever would not stay.
| A hair above, a hair below,
|     Some tub refused to play.
|
| "At nought point three, it's number four.
|     At nought point nought one, then,
| It's tub one hundred that complains!"
|     He put it back again.
|
| The sun went down, the queue went home,
|     The shopman took his hat.
| "One wish, or ten, or ten times ten,
|     But endless? Not like that."
:::

| Lever at | First tub that refuses | Why |
|---|---:|---|
| $0.3$ | 4 | $0.3$ is not less than $\frac14$ |
| $0.1$ | 10 | $0.1$ is not less than $\frac1{10}$ |
| $0.01$ | 100 | $0.01$ is not less than $\frac1{100}$ |
| $0.001$ | 1000 | $0.001$ is not less than $\frac1{1000}$ |
| $0$ | none | |

![Figure 7. Oliver's wishes for the first tubs, and the lever at 0.3. The tubs 1, 2 and 3 are content. Tub 4 is not, and neither is any tub after it.](figs/07-en.svg)

However little you move the lever from 0, some tub far down the row will refuse. The positions of the lever that satisfy Oliver are the single point 0, and a single point is not an open set of the line. If Oliver's order were an open set, the lever would not be continuous. But every tub follows the lever as smoothly as you please, and we want to keep our rule that this is enough. Something has to give way, and it is the order.

So the open sets of an endless product are made from strips, as before, and from nothing else. Each strip carries a wish for one tub. But the rules let us cross only a finite number of open sets, so a basic neighbourhood has wishes for a finite number of tubs, and it lets all the others do as they like. With wishes for the tubs 1, 2 and 3 only, the lever may stand anywhere less than $\frac13$ from 0. Of three positive numbers one is the smallest, and it is still positive. Infinitely many, such as $1$, $\frac12$, $\frac13$ and so on, can go down to 0 and leave no room at all. With a finite number of wishes the rule of the two eyes stays true, because a finite number of open sets of moments share an open set.

A list with a wish for every tub can be made too, and it is called the **box topology**. For two factors, or for a thousand, it is the same as the product topology. For endless products it can have more open sets, here so many that the lever is no longer continuous. When a mathematician says "product", the finite wishes are meant.

## The road so far

![Figure 8. From the cones to the endless row of tubs.](figs/08-en.svg)

So a neighbourhood of a pair is a place where two strips cross, or a union of such places. On the way home Möbius walked behind the others and hummed what the weavers of his town sing at the loom:

::: {.verse}
**The Weaver's Song**

| One thread goes up, one goes across,
| And neither suffers any loss.
| At every crossing sits a pair:
| One name from here, one name from there.
|
| Two strips will cross and leave a brick,
| And many bricks will do the trick:
| They fill a pond as round as pie,
| Where one would leave the edges dry.
|
| And if the loom is endless wide,
| With threads and threads on every side,
| A neighbourhood can only bind
| A few of them. The rest don't mind.
:::

At the garden gate he stopped and took another map out of his bag. It showed a kingdom in the shape of a rectangle. Its traveller's guide had one line only: whoever leaves the kingdom in the east enters it at the same moment in the west. Alice turned the map over, to see how the traveller got round to the other side. There was nothing on the back.

## The mathematical secret

> **Product topology of two spaces:** the open sets of $X\times Y$ are all unions of rectangles $U\times V$, with $U$ open in $X$ and $V$ open in $Y$.
>
> **Product topology in general:** for spaces $X_i$, a basic open set of $\prod_i X_i$ is $\prod_i U_i$ with each $U_i$ open in $X_i$ and $U_i=X_i$ for all but a finite number of $i$. It is the coarsest topology for which all projections $p_i$ are continuous.
>
> **Maps into a product:** $f:Z\to\prod_i X_i$ is continuous if and only if each $p_i\circ f:Z\to X_i$ is continuous.
>
> **Projections** are open maps. In general they are not closed maps.
>
> **Closures:** $\overline{\prod_i A_i}=\prod_i\overline{A_i}$.
>
> **Box topology:** all products $\prod_i U_i$ of open sets are basic open sets. For a finite number of factors it is the product topology. For infinitely many it can have more open sets, and the rule for maps can fail.

How to read the signs: $\prod_i X_i$ is the product of all the spaces $X_i$, and a point of it has one coordinate $x_i$ from each. The small $i$ may run through $1,2$ or through any set of names. Coarsest means with the fewest open sets. $p_i\circ f$ says "first $f$, then the projection", so it is the coordinate number $i$ of $f$. A map is open if it sends open sets to open sets, and closed if it sends closed sets to closed sets. The line over $A$ is the closure.

The lever in this language is $d(t)=(t,t,t,\dots)$. It is continuous for the product topology, since each coordinate is just $t$. For the box topology it is not: the box $\prod_n(-\frac1n,\frac1n)$ is open there, and only $t=0$ lands in it. For the same reason, the points $(\frac1k,\frac1k,\frac1k,\dots)$ go to $(0,0,0,\dots)$ in the product topology as $k$ grows, and in the box topology they do not. The point with number $k$ is stopped by tub $k$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Product | Flavours and cones | Put two worlds into one |
| Projection | The shadow on one side | Get one coordinate back |
| Product topology | Two strips cross in a brick | Know the neighbourhoods of a pair |
| Union of bricks | A round pond | Remember that not each open set is a rectangle |
| Map into a product | One animal for each eye | Check one coordinate at a time |
| Endless product | Wishes for a few tubs only | Keep the lever continuous |

## Think about it

1. One world is a closed interval, and the other is a circle. What does their product look like? What does it look like if both are circles?
2. In the small product of Figure 5, which is the smallest open set that holds the pair $(b,b)$?
3. A customer wants all tubs, without exception, less than 1 degree from 0. For which positions of the lever is he content? Is his order an open set of the product topology?

::: {.answers}
**Answers.** 1. At each point of the circle stands an interval, so the product is a tube with a rim at each end, like a paper cuff. With two circles, at each point of the first circle stands another circle, and the product is the skin of a ring-shaped cake. The next tale makes both of them from paper. 2. Everything. The only neighbourhood of $b$ in the small world is $\{a,b\}$, so the smallest rectangle round $(b,b)$ is the whole product. 3. For all $t$ between $-1$ and $1$, without the ends. The lever does not complain, but the order is not open: a basic neighbourhood leaves nearly all tubs free, and a free tub can be at 5 degrees. His order is open in the box topology.
:::

## History notes

**Mistrusted neighbourhoods.** The rule with a finite number of wishes was found by Andrei Tikhonov in Moscow. He had it by 1926, before he graduated in 1927. The topologist Pavel Aleksandrov recalled later with what mistrust he met this definition. The neighbourhoods looked enormous to him, because they differ from the whole space in only a finite number of coordinates. How could such a topology catch anything of what a product is? It was the right one, and with it Tikhonov proved one of the best-known theorems of topology: every product of compact spaces is compact. What compact means is told in a later chapter. Oliver, who also wanted smaller neighbourhoods, is in good company.

*Source: MacTutor History of Mathematics, "Andrei Nikolaevich Tikhonov".*
