---
title: What the Wind Gives and Takes
form: 2
quote: "I pushed him in the back all the way home, and he thanked his boots."
by: "The south wind, still waiting for a letter"
---

Professor Abel had bought a door in the village. It was a good door with a brass handle, and it cost very little, because there was no house round it. Now he was carrying it home over the slope with the forty-nine vanes.

A door is a sail with a handle. Whatever wind came, the professor turned the door until it caught all of it, for he liked to see what was hitting him. Sometimes he was pushed along, so that his boots could hardly follow. Sometimes he leaned on the door with his whole weight and stood still.

The reader of the vanes has a second book for such people, a ledger with two columns. In one she writes what the wind has given on a walk, and in the other what it has taken. "Just walk, and I shall write it down," she said to the professor, and she sharpened a pencil.

How does one add up a wind that now pushes and now holds back?

## The wind along the way

From today on the arrows of the map say something else. Yesterday an arrow told how far a feather goes in a minute. Now it tells how hard the wind pushes the door, and in which direction.

On the first day the wind was the same everywhere: $(2,1)$, a push of 2 to the east and of 1 to the north. Oliver drew it with a ruler and found the length $\sqrt5$, about 2.24. He proposed to multiply 2.24 by the length of the walk, for a strong wind surely helps a lot.

But the professor does not always go where the wind goes. When he walks east, only the push of 2 moves him on his way. The push of 1 to the north presses him sideways, and against that his boots stand firm. So on 400 metres to the east, four times a hundred, he gets $2\cdot4=8$. The reader counts in this unit: a push of 1 along 100 metres.

| Walk, in hundreds of metres | What the wind gives | Why |
|---|---:|---|
| $(4,0)$ | $+8$ | the push of 2 goes his way |
| $(0,4)$ | $+4$ | only the push of 1 goes his way |
| $(-4,0)$ | $-8$ | the push of 2 is against him |
| $(-1,2)$ | $0$ | $-2$ for the west and $+2$ for the north |

![Figure 1. The same wind, blue, and four walks, orange. The number tells what the wind gives on the walk.](figs/01-en.svg)

All four walks meet the same wind, and no two of them get the same. On the last one the wind blows exactly across the way. It is as strong as before and gives nothing.

Now a slanting walk: $(4,3)$, which is 500 metres long. Alice let the professor go 400 metres east and then 300 north, and she wrote $8+3=11$. On the slanting line itself he gets the same. Let the wind cast a shadow on the way, straight down on the line: the shadow is the part of the push that goes along. How long is it? One step of length 1 on this way is $(\frac45,\frac35)$, a fifth of $(4,3)$, and along it the wind pushes with $2\cdot\frac45+1\cdot\frac35=2.2$. That is the shadow, and $2.2\cdot5=11$.

![Figure 2. The walk (4, 3). Only the part of the wind along the way counts, the shadow of the blue arrow. The part across gives nothing.](figs/02-en.svg)

We know this product. It is the dot product of Chapter 1, which multiplies the length of one arrow by the shadow of the other on it. For a steady wind $F$ and a straight step $d$ the wind gives

$$F\cdot d=2\cdot4+1\cdot3=11.$$

::: {.verse}
**The Two Columns**

| The wind that pushes from behind
|     Is written down as plus.
| The wind ahead is not so kind:
|     It takes the same from us.
|
| And if it blew across the way,
|     However strong it grew,
| The ledger has no more to say
|     Than nought for me and you.
:::

## A wind that is not the same twice

On the second day the wind was $(y^2,x)$ at the place $(x,y)$, and the professor carried his door from the pole at $(0,0)$ straight to the vane at $(1,1)$. Oliver had learnt his lesson and multiplied the wind by the walk $(1,1)$. But which wind? At the pole there is none, and that gives 0. At the vane the wind is $(1,1)$, and that gives 2. So he had two answers, far apart, for one door.

Alice took the wind in the middle, at $(\frac12,\frac12)$. It is $(\frac14,\frac12)$ and gives $\frac14+\frac12=0.75$. Then she cut the way into two halves and took for each half the wind in its own middle:

| Piece | Middle | Wind there | The step | Gives |
|---|---|---|---|---:|
| first half | $(\frac14,\frac14)$ | $(\frac1{16},\frac14)$ | $(\frac12,\frac12)$ | 0.15625 |
| second half | $(\frac34,\frac34)$ | $(\frac9{16},\frac34)$ | $(\frac12,\frac12)$ | 0.65625 |

Together that is 0.8125. With four pieces the sum is 0.828125, with ten 0.8325. The sums still grow, but by less and less.

![Figure 3. The way in four pieces. At the middle of each piece stands the wind that counts for it, drawn at a quarter of its length.](figs/03-en.svg)

Why may one pretend that the wind is steady on a piece? Because the mistake can be held small. Say that on each piece the true wind differs from the noted one by a push of at most 0.01. Then the mistake on a piece is at most 0.01 times the length of this piece. All pieces together are as long as the way, so the whole mistake is at most 0.01 times the whole length, however many pieces there are. And a wind without jumps lets us reach 0.01, or any smaller number, if the pieces are short enough.

So the sums run to one number. With a clock one finds it without cutting. Let the professor be at $\mathbf r(t)=(t,t)$ at the time $t$, from 0 to 1. His velocity is $\mathbf r'(t)=(1,1)$, and in a short time $\Delta t$ he makes the step $\mathbf r'(t)\,\Delta t$. The wind at his place is $(t^2,t)$, so the step gives $(t^2+t)\,\Delta t$. That is a thin board of width $\Delta t$ and height $t^2+t$, and N1 knows how to add such boards: by an integral.

$$\int_0^1(t^2+t)\,dt=\tfrac13+\tfrac12=\tfrac56\approx0.833.$$

This number is called the **line integral** of the wind along the path. It is written $\int F\cdot d\mathbf r$, where $d\mathbf r$ reminds us of the small step. If $F$ is a force, as the push on our door, it is called the **work** of the force. It does not measure the professor's trouble. He may sweat a great deal while the work of the wind is 0.

## The bent path gets more

There is also a footpath from the pole to the same vane. It follows the curve $y=x^2$, first flat and then steep. Oliver went there with the handle of the door, which had come off. The ledger counts every walker as if he carried the whole door, and both ways are calculated in the same four steps.

| Step | The straight way | The bent way |
|---|---|---|
| 1. Write the path | $(t,t)$ | $(t,t^2)$ |
| 2. Its velocity | $(1,1)$ | $(1,2t)$ |
| 3. Wind there, times velocity | $(t^2,t)\cdot(1,1)=t^2+t$ | $(t^4,t)\cdot(1,2t)=t^4+2t^2$ |
| 4. Add from 0 to 1 | $\frac13+\frac12=\frac56$ | $\frac15+\frac23=\frac{13}{15}$ |

Now $\frac56=\frac{25}{30}$ and $\frac{13}{15}=\frac{26}{30}$. The bent path gets $\frac1{30}$ more, although it has the same two ends and the same wind blows over the same slope. Alice looked at some moments to see where the difference comes from.

| Time $t$ | 0 | $\frac14$ | $\frac12$ | $\frac34$ | 1 |
|---|---:|---:|---:|---:|---:|
| straight, $t^2+t$ | 0 | 0.31 | 0.75 | 1.31 | 2 |
| bent, $t^4+2t^2$ | 0 | 0.13 | 0.56 | 1.44 | 3 |

At first the straight way gets more at the same moment, and later the bent way. To find the reason, look at both ways when they have come equally far north, at the same $y$. The straight way is then at $x=y$, and the bent way at $x=\sqrt y$, which is farther east. The push to the north is $x$, so the bent way has more of it at every $y$: at $y=\frac14$ it is $\frac12$ against $\frac14$. On its way north it gets $\frac23$, and the straight way only $\frac12$. On the way east the push is $y^2$, and there the bent way, which lies farther south, gets less: $\frac15$ against $\frac13$. It wins $\frac16$ and loses $\frac2{15}$, and $\frac1{30}$ is left.

![Figure 4. Two ways from the pole to the vane, with the wind at some places, drawn at a quarter of its length.](figs/04-en.svg)

![Figure 5. What each way gets at each moment. The areas under the curves are 5/6 and 13/15.](figs/05-en.svg)

If a path has a corner, it has no velocity there. One then calculates each smooth piece for itself and adds the results, as Alice did with $8+3$.

A round walk is possible too. In the round wind $(-y,x)$ let the door go once round the pole at the distance 1, against the clock. At this distance the arrows have the length 1 and point along the circle. The way is $2\pi$ long, so the wind gives $1\cdot2\pi$. In the wind $(x,y)$, which blows straight away from the pole, the same round gives 0. It was windy all the way, but the wind was always square to the steps.

How large a sum can be at most, one sees without any integral. On the straight way the strongest wind was $\sqrt2$, at the vane, and the way is $\sqrt2$ long. So the sum cannot be above $\sqrt2\cdot\sqrt2=2$, or below $-2$.

## The fence has no direction

In the evening the reader was painting the fence of her garden. Here the numbers are metres. The fence stands on a quarter of a circle of radius 2, from $(2,0)$ to $(0,2)$, and at the place $(x,y)$ it is $1+\frac{xy}4$ metres high. To know how much paint she needs, she also cuts a way into pieces and adds. But a piece counts with its height times its length, and nobody asks where the piece points to.

Take $(2\cos t,2\sin t)$ with $t$ from 0 to $\frac\pi2$. The speed is 2, so the time $\Delta t$ makes $2\,\Delta t$ of fence, and the height is $1+\cos t\sin t$. The area in square metres is

$$\int_0^{\pi/2}(1+\cos t\sin t)\cdot2\,dt=\pi+1\approx4.14.$$

![Figure 6. The fence on the map and the same fence rolled out flat. Its area is π + 1 square metres, from whichever end one paints.](figs/06-en.svg)

Here the small length is written $ds$, and the sum is $\int f\,ds$, the line integral of a function. It serves for lengths, for the areas of fences and for the weight of a wire. For a wind one needs the other kind, because there the direction counts.

## The road so far

![Figure 7. From one straight step to the line integral.](figs/07-en.svg)

At sunset the door stood at the vane $(1,1)$, closed, with a wide view on both sides. Oliver brought the handle and knocked.

::: {.verse}
**Two Ways to One Vane**

| Two walkers left the pole at one
|     To meet beside the vane.
| The straight one had the shorter run,
|     The bent one had the gain.
|
| They shared the end, they shared the start,
|     They added as one should
| Each little step, each little part,
|     And still the difference stood.
:::

The professor was not content with his $\frac56$. He had walked quickly, he said, and a person who goes slowly stays longer in the wind and must get more of it. Is that so?

## The mathematical secret

> **Path with corners.** A path $\mathbf r:[a,b]\to\mathbb R^n$ is piecewise smooth if it is continuous and consists of finitely many pieces with a continuous velocity on each of them, the ends of the pieces included.
>
> **Line integral of a vector field.** Let $F$ be a continuous vector field on an open set that contains the path. Then $\int F\cdot d\mathbf r=\int_a^bF(\mathbf r(t))\cdot\mathbf r'(t)\,dt$, added over the pieces. In the plane one also writes $\int P\,dx+Q\,dy$. If $F$ is a force, this is its work.
>
> **Line integral of a function.** For a continuous function $f$ on the path, $\int f\,ds=\int_a^bf(\mathbf r(t))\,\lVert\mathbf r'(t)\rVert\,dt$.
>
> **Bound.** If $\lVert F\rVert\le M$ on the path and the path has the length $L$, then $\left|\int F\cdot d\mathbf r\right|\le M\cdot L$.

The signs $dx$ and $dy$ stand for $x'(t)\,dt$ and $y'(t)\,dt$, the parts of the small step to the east and to the north. The bound holds because a shadow is never longer than its arrow: on each step the wind gives at most $M$ times the length of the step. If the path never stands still, the wind integral is a fence integral too, $\int F\cdot T\,ds$, where $T$ is the arrow of length 1 in the direction of the path.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $F\cdot d$ | The shadow of the wind on the way | What a steady wind gives on a straight step |
| Plus, minus and 0 | Wind behind, ahead and across | Keep the ledger with its signs |
| Small pieces | The mistake is at most 0.01 times the whole length | Be allowed to treat a changing wind as steady |
| $\int F\cdot d\mathbf r$ | The professor with the door | Work of a force along any path |
| Two ways, two sums | $\frac56$ and $\frac{13}{15}$ | Remember that the path counts |
| $\int f\,ds$ | Paint on a fence | Areas, lengths and weights, without a direction |

## Think about it

1. The wind is $(3,0)$ everywhere. What does it give on the walk from $(0,0)$ to $(0,5)$ to $(2,5)$, and what on the straight way from $(0,0)$ to $(2,5)$?
2. In the wind $(y^2,x)$ the professor goes from $(0,0)$ east to $(1,0)$ and then north to $(1,1)$. What does he get?
3. The sum for a walk is 0. What can you say about the wind on this walk?

::: {.answers}
**Answers.** 1. On the way north it gives 0, and on the 200 metres to the east $3\cdot2=6$. On the straight way it is $3\cdot2+0\cdot5=6$ too. 2. On the way east $y=0$, so the wind is $(0,x)$, square to the way, and gives 0. On the way north $x=1$, the push to the north is 1, and it gives 1. Together 1, more than on both other ways. 3. Not much. Perhaps there was no wind, perhaps it blew across all the time, and perhaps it gave something and took the same amount later.
:::

## History notes

**The word work.** The sum of this tale owes its name to Gaspard-Gustave de Coriolis, who taught mechanics in Paris. He gave the words "work" and "kinetic energy" the meaning that they have in science today. He had begun to think about such things in 1819, and in 1829 he published a book on how to calculate the effect of machines. Jean-Victor Poncelet, who wrote about the same subject, said that the word work came from Coriolis. Coriolis also proposed a unit, the dynamode, which is the work of lifting a thousand kilograms by one metre. It was meant for a person, a horse and a steam engine alike. The unit did not become popular, and the word work stayed.

*Source: J. J. O'Connor and E. F. Robertson, "Gaspard-Gustave de Coriolis", MacTutor.*
