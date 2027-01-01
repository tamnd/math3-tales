---
title: The Map on the Floor of the Hut
form: 2
quote: "I have seen the whole country, and I have never left the house."
by: "A doormat, about the map that was spread over it"
---

Oliver stood on the stove with both feet and did not burn himself, because the stove was made of pencil.

Sevlumma the mapmaker had begun with a map of the whole country. It lay on the floor of the hut, in the country, and Alice had asked whether some point of the paper lies exactly on its own place. But on that sheet the hut is smaller than a grain of sand, and nobody could look into it. So Sevlumma rolled the map up again and fetched her plan of the floor. She does not like to leave things out, and therefore she had drawn the floor half as large as it is. The floor is $6$ metres by $4$, the plan $3$ metres by $2$. She threw it down, and it came to lie a quarter turn askew. Now the stove on the paper was beside the real table, and the window of the north wall was, on the paper, in the west.

Oliver looked at the disorder under his feet and was sure of one thing. Each pencil line lay in a wrong place, and if one single point was in the right place, this would be a strange piece of luck. Was it luck? And how does one find such a point, when all points look alike?

## Look, go there, look again

![Figure 1. The floor of the hut from above, and on it the plan, half as large and a quarter turn askew. In the plan one sees stove, table and window again. Which point of the paper lies on the place that it shows?](figs/01-en.svg)

Measure from the corner on the left below, in metres to the east and to the north. On the plan, as it lies there, this corner is drawn at $(4,\ 0.5)$. Whoever goes one metre to the east on the floor goes half a metre to the north on the paper. Whoever goes one metre to the north on the floor goes half a metre to the west on the paper. So the spot $(x,y)$ of the floor is drawn at the place

$$g(x,y)=\Bigl(4-\frac y2,\ \frac12+\frac x2\Bigr).$$

Alice did not know how to find the point, and so she did the nearest thing. She crept under the table into the corner $(0,0)$ and asked where on the paper this corner is. It is at $(4,\ 0.5)$. She went there. Now she stood at $(4,\ 0.5)$, and she asked again where on the paper this spot is, and went there too. And so on.

| Walk | Alice arrives at | Length of the walk in metres |
|---|---|---|
| 1 | $(4,\ 0.5)$ | about $4.03$ |
| 2 | $(3.75,\ 2.5)$ | about $2.02$ |
| 3 | $(2.75,\ 2.375)$ | about $1.01$ |
| 4 | $(2.8125,\ 1.875)$ | about $0.50$ |
| 5 | $(3.0625,\ 1.90625)$ | about $0.25$ |

Each walk is half as long as the one before. After the tenth she only moved her toes, and she stood near $(3,2)$. Is this the point? A spot that is drawn at itself must have $x=4-\frac y2$ and $y=\frac12+\frac x2$. Put the second into the first: $x=\frac{15}4-\frac x4$, so $x=3$ and $y=2$. Alice put a cross there. The spot $(3,2)$ of the floor is drawn exactly at $(3,2)$. A place which a rule sends to itself is called a **fixed point** of the rule.

![Figure 2. Alice's walks from the corner (0, 0). They turn round the cross at (3, 2) and come nearer to it.](figs/02-en.svg)

Oliver did not trust the corner. He began at $(6,0)$, and Euclid the cat, who had been sleeping at $(5,4)$, was carried from spot to spot. All three came to the same cross.

![Figure 3. Three starts, one goal. At each dot somebody looks for the same spot on the paper.](figs/03-en.svg)

## Why there are not two

Why does this happen? The plan does only one thing with lengths: it halves them. Take two spots on the floor, $d$ metres apart. Their drawings are $d/2$ apart, however askew the paper lies.

Suppose that two different points were both in the right place. On the floor they are $d$ apart. Their drawings lie on them, so these are $d$ apart too. But they must be $d/2$ apart. Then $d=d/2$, and this is true only for $d=0$. So there is at most one right point.

The factor does not have to be $\frac12$. Let a rule $g$ have a fixed number $L<1$ such that the new distance of two places is always at most $L$ times their old distance. Then $g$ is called a **contraction**. The same reason says that a contraction has at most one fixed point.

## Why there is one

The walks become shorter. Is this enough for them to come to rest somewhere? Add all of Alice's walks, also those that she has not made:

$$4.03+2.02+1.01+0.50+\cdots\approx4.03\cdot\Bigl(1+\frac12+\frac14+\frac18+\cdots\Bigr)=8.06.$$

The sum never passes this number. So from some walk on, all the walks that are still to come are together shorter than a hair. From then on the dots lie in a spot as large as a hair, and later in a smaller spot. Therefore they come closer and closer to one place $p$. This needs a floor in which no point is missing. That the plane has no gaps we know from Chapter 2, where the same was said about fences in the fog.

![Figure 4. The walks laid end to end. Each fills half of what is left, and together they never get farther than 8.06 metres.](figs/04-en.svg)

And does $p$ lie on its own drawing? If Alice stands very near to $p$, then the next dot is very near to the drawing of $p$, because the plan halves distances. But the next dot is also very near to $p$ itself. So $p$ and its drawing are as near to each other as one likes, and this is possible only if they are the same point.

The sum also tells how far Alice can still be from the goal, though she does not know the goal. After $k$ walks the rest is at most

$$\frac{L^k}{1-L}\cdot(\text{length of the first walk}).$$

With $L=\frac12$, a first walk of $4.03$ metres and $k=10$ this is $0.0079$ metres, about $8$ millimetres. In truth she is about $3.5$ millimetres away. One can calculate this bound right after the first walk.

Now the map of the whole country is easy. It shows $4$ kilometres by $4$ on a sheet of $40$ centimetres, so its factor is $\frac1{10\,000}$. From the farthest corner of the country the first look leads to a place on the sheet, and the sheet is $57$ centimetres from corner to corner. After the second look the mistake is less than a tenth of a millimetre, and no pencil is so fine.

## Three ways to have no such point

The plan gives a contraction of the floor into itself. Sevlumma left out one word of this after the other.

**The factor must be fixed.** Put your finger on a ruler at $x\ge1$ and go to $x+\frac1x$. Two fingers always come nearer to each other, because the one that is farther out makes the shorter step. From $1$ one comes to $2$, then to $2.5$, $2.9$ and $3.24$. The steps become shorter for ever, but the finger never rests, since each step is $\frac1x$ and not $0$. It does not even stay on a ruler, for the square grows by more than $2$ with each step: $(x+\frac1x)^2=x^2+2+\frac1{x^2}$. Far out the fingers hardly come nearer, and no single number $L<1$ serves for all places.

**No point may be missing.** In the night a mouse gnaws a hole in the floor, and the hole is a single point, exactly at $(3,2)$. The walks come nearer to it as before. But their goal does not belong to the floor any more. Therefore the set must be closed: what its points come close to must belong to it.

**The rule must stay in the house.** If the plan hangs half out of the door, Alice may be sent out onto the wet grass, and her floor knows nothing about that. How does one see beforehand that nobody is sent out? Draw a disc of radius $r$ round a centre $c$. The rule takes $c$ to $g(c)$, and all the others to places at most $L\cdot r$ from there. If $c$ itself moves by at most $(1-L)\cdot r$, then all stay within $(1-L)r+Lr=r$ of $c$. With $L=\frac12$ this means: the centre may move by half the radius.

![Figure 5. Left: the steps on the ruler become shorter and never end. Middle: the goal is a hole. Right: the small disc stays in the large one if its centre does not move too far.](figs/05-en.svg)

## Equations that say where to look

What is all this for, when nobody throws plans on the floor? Here are two equations in which $x$ and $y$ stand on both sides, also inside a sine and a cosine:

$$x=\tfrac12\sin(x+y),\qquad y=\tfrac12\cos(x-y).$$

One cannot free the letters. But one can read the two lines as a rule for walking: whoever stands at $(x,y)$ looks at the right side and goes there. A solution is a place from which one is not sent away, a fixed point.

Is this rule a contraction? Take two places that differ by $h$ to the east and by $k$ to the north. Then $x+y$ differs by $h+k$ and $x-y$ by $h-k$. A sine or a cosine never changes by more than the number inside it. So the new places differ by at most $\frac12\lvert h+k\rvert$ and $\frac12\lvert h-k\rvert$, and by Pythagoras the square of their distance is at most

$$\tfrac14(h+k)^2+\tfrac14(h-k)^2=\tfrac12(h^2+k^2).$$

So the new distance is at most $\sqrt{1/2}\approx0.71$ times the old one, and this is our $L$. The whole plane has no gap and no door, so there is exactly one solution. Begin at $(0,0)$:

| Walk | $x$ | $y$ |
|---|---|---|
| 1 | $0$ | $0.5$ |
| 2 | $0.240$ | $0.439$ |
| 3 | $0.314$ | $0.490$ |
| 4 | $0.360$ | $0.492$ |
| 5 | $0.376$ | $0.496$ |
| after many | $0.386$ | $0.497$ |

Whoever puts the last line into the right sides gets the last line back. Many equations that nobody can take apart are solved in this way.

## The road so far

![Figure 6. What the proof uses, step by step.](figs/06-en.svg)

::: {.verse}
**How to Find the Spot**

| Where do you stand? Look at the sheet
| and find the floor beneath your feet.
| Go there, and look, and go once more.
| Each walk is half the walk before.
|
| The walks grow short, the walks grow small,
| until you hardly walk at all.
| You come as near as near can be
| to where the floor and sheet agree.
:::

While they rolled up the plan, somebody shouted outside. Oliver had gone back to the moor for his scarf, and the mist had come back too. "Here!" he shouted. "$0.8$ and $1.1$!" These were the two numbers chalked on the small stone beside him, and it could not be far from the rock on which the hat had been. Can one make out of two shouted numbers a rule that says "look and go there", and that ends at Oliver?

## The mathematical secret

> **Contraction:** a map $\mathbf g\colon E\to\mathbb R^n$ on a set $E\subseteq\mathbb R^n$ is a contraction if there is a number $L$ with $0\le L<1$ and $\lVert\mathbf g(\mathbf x)-\mathbf g(\mathbf y)\rVert\le L\,\lVert\mathbf x-\mathbf y\rVert$ for all $\mathbf x,\mathbf y$ in $E$.
>
> **Contraction principle:** let $E$ be closed and not empty, and let $\mathbf g$ be a contraction that maps $E$ into $E$. Then there is exactly one $\mathbf p$ in $E$ with $\mathbf g(\mathbf p)=\mathbf p$. From each start $\mathbf x_0$ in $E$ the places $\mathbf x_{k+1}=\mathbf g(\mathbf x_k)$ tend to $\mathbf p$.
>
> **How far still:** $\lVert\mathbf x_k-\mathbf p\rVert\le\dfrac{L^k}{1-L}\,\lVert\mathbf x_1-\mathbf x_0\rVert$.
>
> **A test:** if $\lVert D\mathbf g\rVert\le L<1$ on the closed ball with the centre $\mathbf c$ and the radius $r$, and $\lVert\mathbf g(\mathbf c)-\mathbf c\rVert\le(1-L)\,r$, then $\mathbf g$ is a contraction of this ball into itself.

The double bars mean a length, so $\lVert\mathbf x-\mathbf y\rVert$ is the distance of two places. $\lVert D\mathbf g\rVert$ is the norm of the table of slopes: the largest factor by which it stretches an arrow (Chapter 1). Suppose that this factor is at most $L$ at each place of a ball. The straight way between two places of the ball lies in the ball, and each small piece of it becomes at most $L$ times as long. So the new distance is at most $L$ times the old one. Chapter 5 proved this.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Fixed point | The cross that lies on its own drawing | To write a solution as a place from which one is not sent away |
| Contraction | The plan, half as large as the floor | To be sure that there is only one |
| Repeat | Look, go there, look again | To find the place without knowing it |
| $\frac{L^k}{1-L}$ times the first walk | All the walks that are left, end to end | To know beforehand when one may stop |
| Closed, and into itself | The mouse hole, and the wet grass | To see when the principle says nothing |

## Think about it

1. A contraction has $L=\frac12$, and the first walk is $2$ metres long. After how many walks is the mistake certainly smaller than one millimetre?
2. Somebody crumples the plan into a ball and puts it on the floor. Each point of the paper lies above some point of the floor. Crumpling does not pull any two points of the paper farther apart. Is there still a point above its own place?
3. On a pocket calculator set to radians Oliver types any number and presses the key for the cosine again and again. The display comes to rest at $0.739$ and a few more figures. Which equation has he solved?

::: {.answers}
**Answers.** 1. After $12$. The rest is at most $4\cdot(\frac12)^k$ metres. For $k=11$ this is $0.00195$, for $k=12$ it is $0.00098$. 2. Yes, exactly one, if the whole ball lies inside the hut. The plan halves distances, and neither the crumpling nor the look straight down makes them larger again, so the rule is still a contraction with $L=\frac12$. 3. The equation $x=\cos x$. After the first two times the numbers lie between $0$ and $1$, and there the cosine makes each distance at most $0.85$ times as long.
:::

## History notes

**A thesis without the papers.** In 1920 Stefan Banach was an assistant at the Technical University of Lwów, which is now Lviv in Ukraine. He wanted to become a doctor, but he had no university degree in mathematics. An exception was made for him, and he was allowed to hand in his work *On Operations on Abstract Sets and their Application to Integral Equations*. It is sometimes said that functional analysis was born with it. Many theorems bear his name today, and one of them is the Banach fixed point theorem. It is our story of the plan, but the points may be whole functions instead of spots on a floor.

*Source: J. J. O'Connor and E. F. Robertson, "Stefan Banach", MacTutor.*

**Step by step to a curve.** Émile Picard used successive approximations to show that differential equations have solutions: one puts a guess into the equation, gets a better one, and puts this in again. In 1903 Édouard Goursat wrote that the same method applies to equations such as $y-y_0=f(x,y)$, in which $y$ stands on both sides. His condition was that a difference in $y$ becomes smaller by a factor $K$, and that $K$ is less than one. Then there is one solution, and only one, that tends to $y_0$ when $x$ tends to its starting value. This is the condition on the plan: the factor must be fixed, and it must be below $1$.

*Sources: J. J. O'Connor and E. F. Robertson, "Charles Émile Picard", MacTutor. É. Goursat, "Sur la théorie des fonctions implicites", Bulletin de la Société Mathématique de France 31 (1903), 184-192.*
