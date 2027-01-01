---
title: Slowly or in a Hurry
form: 2
quote: "We set out for the third vane in spring. I do not wish to be asked again when we arrive."
by: "A snail, half way round"
---

The goose had nothing against Oliver in particular. She lived at the pole in the middle of the slope, and she chased everybody who came out of the henhouse, beginning with the fastest.

The henhouse stands at the vane $(1,0)$, and the kitchen of the reader at $(-1,0)$. Between them a footpath goes half round the pole, always a hundred metres away from it, because nobody cared to go nearer to the goose. On this morning there were twelve eggs to carry. Alice put ten in her apron and walked so that not one of them touched another. Oliver took one in each hand, saw the goose, and ran.

The wind was the round wind $(-y,x)$, and it pushed both of them along the path. Professor Abel sat on his doorstep, which was a door without a house, and was sure of himself: whoever stays in the wind longer gets more of it. Oliver thought that the prize should go to him, because he had gone so fast.

Who got more from the wind, the slow one or the fast one?

## Six pieces and two clocks

The reader cut the half circle into six equal pieces. The radius is 1, in hundreds of metres, so the whole path has the length $\pi$, about 3.14, and each piece has the length $\frac\pi6$, about 0.52. At the distance 1 from the pole the wind is an arrow of length 1, and it points along the path. So for each piece she wrote $1\cdot0.52$ in the ledger.

Then she looked at the watch. Alice had walked evenly, 25 metres in each minute. Oliver had started slowly, because at first he did not quite believe in the goose. After that he had run faster and faster.

| Piece | Alice, minutes | Oliver, minutes | The wind gives |
|---:|---:|---:|---:|
| 1 | 2.09 | 0.72 | 0.52 |
| 2 | 2.09 | 0.30 | 0.52 |
| 3 | 2.09 | 0.23 | 0.52 |
| 4 | 2.09 | 0.19 | 0.52 |
| 5 | 2.09 | 0.17 | 0.52 |
| 6 | 2.09 | 0.15 | 0.52 |
| all | 12.57 | 1.77 | 3.14 |

![Figure 1. The footpath in six equal pieces. The blue arrows are the wind, drawn at a third of its length. The goose is at the pole.](figs/01-en.svg)

The numbers are rounded, so a column can miss its sum by 0.01 or 0.02. The last column has only one number for both. For the sum one needs the wind at the place and the step that is made there, and the step has no clock in it.

But the professor was also right about something: Alice did stay longer in the wind. What became of her extra minutes? Look at the last piece. Oliver ran it in 0.154 minutes at a speed of about 3.4, and $0.154\cdot3.4$ is about 0.52. Alice was there for 2.09 minutes at the speed 0.25, and $2.09\cdot0.25$ is about 0.52 again. Whoever goes more slowly is pushed for more minutes, and in each minute he is pushed along a shorter way. The two things cancel exactly, because time multiplied by speed is the way.

Suppose that Alice had even stood still for a minute, to count the eggs. The wind would have gone on pushing at her back. But her step in this minute would have been 0, and so would the number in the ledger.

![Figure 2. What the wind gives in each minute. Alice: low and long. Oliver: a triangle, short and high. Both areas are π.](figs/02-en.svg)

::: {.verse}
**The Snail and the Goose**

| The snail has been a month about
|     The half of this small round.
| The goose has run it in and out
|     And hardly touched the ground.
|
| They had the same wind at each place
|     Where one of them went by.
| The ledger never asked their pace
|     And wrote for both a π.
:::

## Another clock for the same way

The same can be said with formulas, and then it holds for other winds and other paths too. Count the path by its length $t$, from 0 to $\pi$. Then the place is $\mathbf r(t)=(\cos t,\sin t)$, the velocity is $(-\sin t,\cos t)$, and this is the same arrow as the wind there. The product is $\sin^2t+\cos^2t=1$, and its integral from 0 to $\pi$ is $\pi$.

Oliver has his own clock. After $u$ minutes he had come as far as $t=u^2$: after one minute 1, and after $\sqrt\pi\approx1.77$ minutes $\pi$. So his path is $(\cos u^2,\sin u^2)$. By the chain rule of N1 his velocity is the old velocity multiplied by $2u$, the speed with which $t$ grows. The product becomes $1\cdot2u$, and

$$\int_0^{\sqrt\pi}2u\,du=\left(\sqrt\pi\right)^2=\pi.$$

Alice has $t=\frac u4$. Her factor is $\frac14$, her time is $4\pi$, and $\frac14\cdot4\pi=\pi$.

In general a new clock is a function $t=\varphi(u)$, read "phi of u". It tells how far along the old clock one is after $u$ new minutes. Write $g(t)$ for the product of wind and velocity by the old clock. By the new clock the velocity gets the factor $\varphi'(u)$, so one has to add $g(\varphi(u))\,\varphi'(u)\,du$. This is the sum which N1 treats with the substitution $t=\varphi(u)$, $dt=\varphi'(u)\,du$, and the result is the integral of $g(t)\,dt$. Of the wind we used only that it is continuous. So this works for every such wind and every smooth path, as long as the new clock also runs without jumps in its speed.

To go by another clock is called **reparametrization**. The road stays the same and only gets new time marks.

## There and back

On the next morning Oliver lost a shoe in the fourth piece. He ran back to the beginning of the piece, took the shoe out of the goose's beak and ran forward again. So he was on this piece three times. On the way back his steps point against the wind, and the ledger gets $-0.52$. Together it is $0.52-0.52+0.52=0.52$, and his sum is still $\pi$.

If a path is walked from its end to its beginning, each step turns round, and the wind at each place stays as it was. So each product changes its sign, and the sum changes its sign too. In the formula the new clock runs backwards, and an integral with exchanged ends changes its sign. When Alice carried the empty apron back to the henhouse on the same path, the reader wrote $-\pi$.

![Figure 3. The same half circle in both directions. Left the steps, orange, go with the wind, blue. Right they go against it.](figs/03-en.svg)

The fence of the last tale is different. Its pieces count with their length, and a length does not turn round. One needs the same paint from left to right and from right to left.

| What one changes | $\int F\cdot d\mathbf r$, the wind | $\int f\,ds$, the fence |
|---|---|---|
| Speed | stays | stays |
| A pause on the way | adds 0 | adds 0 |
| The direction | changes its sign | stays |
| A piece forward, back and forward | counts once | counts three times |

## What the line on the map does not tell

Can one rub the clock out and keep only the line on the map? Not quite. One needs an arrow for the direction, and one must know how often the line was walked. Once round the pole at the distance 1 the wind gives $2\pi$, twice round it gives $4\pi$. On the map both walks are the same circle. They are two different walks, and no new clock makes one from the other.

On a round walk one need not say where it began. Take the square with the corners $(0,0)$, $(1,0)$, $(1,1)$ and $(0,1)$, walked against the clock.

| Side | The wind on it | The step | Gives |
|---|---|---|---:|
| to the east, $y=0$ | $(0,x)$ | $(1,0)$ | 0 |
| to the north, $x=1$ | $(-y,1)$ | $(0,1)$ | 1 |
| to the west, $y=1$ | $(-1,x)$ | $(-1,0)$ | 1 |
| to the south, $x=0$ | $(-y,0)$ | $(0,-1)$ | 0 |

Whoever begins at another corner adds the same four numbers in another order, and the sum is 2. For a closed path one writes $\oint F\cdot d\mathbf r$, with a small ring on the sign.

![Figure 4. Left: the square and what each side gets. Right: two rounds from the same start, drawn a little apart. On a true map they are one circle.](figs/04-en.svg)

In the evening the wind dropped. It still blew round the pole, but at the minute $u$ it had only the part $1-\frac u4$ of its strength, and after four minutes it was calm. They went again, just as in the morning. Oliver got

$$\int_0^{\sqrt\pi}2u\left(1-\tfrac u4\right)du\approx2.21,$$

and Alice, who had gone only 100 metres when the calm came, got $\frac14\cdot2=0.5$, because $1-\frac u4$ has the integral 2 from 0 to 4. Now the clock matters. Our rule needs one fixed arrow at each place, and the evening wind has a new one at each moment.

![Figure 5. The evening. The pale line is what each would have got per minute in the morning. The full area is what the falling wind gives.](figs/05-en.svg)

The reader also leaves something out. A runner makes a wind of his own, which blows into his face, and it becomes stronger when he runs faster. That wind depends on the speed, so it does not belong in this ledger.

## The road so far

![Figure 6. What the sum remembers and what it forgets.](figs/06-en.svg)

In the kitchen the eggs were counted. Alice's ten were whole. Oliver's two had arrived more than ten minutes earlier, and one of them could be used.

::: {.verse}
**The Line on the Map**

| The line you draw is thin and black,
|     It shows where someone goes.
| But was it there, or there and back?
|     The drawing never shows.
|
| So put an arrow by the trace
|     And count the rounds as well.
| If every wind stays in its place,
|     No clock has more to tell.
:::

The sum has forgotten the clock. It still remembers the path: in the last tale the straight way got $\frac56$ and the bent one $\frac{13}{15}$. Is there also a wind that forgets the path, and asks only where one began and where one stopped?

## The mathematical secret

> **New clock.** Let $\mathbf r:[a,b]\to\mathbb R^n$ be a piecewise smooth path and $\varphi:[c,d]\to[a,b]$ a map onto $[a,b]$ with a continuous derivative. Let $\varphi'\ge0$ everywhere, or $\varphi'\le0$ everywhere. Then $\mathbf q(u)=\mathbf r(\varphi(u))$ is called a reparametrization of $\mathbf r$.
>
> **Theorem.** Let $F$ and $f$ be continuous on an open set that contains the path. If $\varphi'\ge0$, then $\int F\cdot d\mathbf r$ has the same value along $\mathbf q$ as along $\mathbf r$. If $\varphi'\le0$, the value changes its sign. The value of $\int f\,ds$ is the same in both cases.
>
> **Reason.** On each smooth piece $\mathbf q'(u)=\mathbf r'(\varphi(u))\,\varphi'(u)$. With $g(t)=F(\mathbf r(t))\cdot\mathbf r'(t)$ the substitution rule gives $\int_c^dg(\varphi(u))\,\varphi'(u)\,du=\int_{\varphi(c)}^{\varphi(d)}g(t)\,dt$.

If $\varphi'\ge0$, the clock $\varphi$ goes from $a$ to $b$. If $\varphi'\le0$, it goes from $b$ to $a$, and the exchanged ends give the minus sign. For the fence the factor is $|\varphi'(u)|$, because a length has no sign, and so the minus disappears. At single moments $\varphi'$ may be 0, as for Oliver, whose clock $u^2$ has the derivative 0 at the start. It may also be 0 for a while, and that is a pause. Many books ask that $\varphi'$ is never 0, because then one can also go back from the new clock to the old one. For the sum this is not needed. A walk back and forth is not a reparametrization. For it one cuts the walk into pieces and adds.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Another clock, same sum | Ten eggs and a goose | Choose the most convenient way to write a path |
| Time times speed | 2.09 minutes at 0.25, or 0.154 minutes at 3.4 | Understand why the clock cancels |
| Back means minus | The shoe in the goose's beak | Cancel pieces that are walked there and back |
| Number of rounds | $2\pi$ and $4\pi$ on one circle | Not to trust the line alone |
| $\oint$ | The square, from any corner | Round walks without a first place |
| A wind that changes with time | The evening | Know where the rule stops |

## Think about it

1. In the wind $(y^2,x)$ the straight way from $(0,0)$ to $(1,1)$ gets $\frac56$. What does one get on the straight way from $(1,1)$ to $(0,0)$, at double speed?
2. Somebody goes from $(1,0)$ on the half circle to $(-1,0)$ and comes back on the same half circle. What does he get in the round wind, and how much paint does he need if he paints a fence of height 1 on both walks?
3. The square of the table is walked with the clock. What are the four numbers, and what is the sum?

::: {.answers}
**Answers.** 1. The value is $-\frac56$. The direction changes the sign, and the speed changes nothing. 2. He gets $\pi-\pi=0$. The fence has the area $\pi$ on each walk, so he paints $2\pi$. 3. Each side is walked the other way, so the numbers are $0$, $-1$, $-1$ and $0$, and the sum is $-2$.
:::

## History notes

**The strength of a horse.** The ledger of this tale does not ask how long something takes. Whoever buys an engine asks just this. James Watt wanted to say how fast his steam engines do their work, and for that he needed a work per time. He made experiments with strong dray horses and adopted a unit that is still called horse-power: to raise 33,000 pounds by one foot in one minute. He knew that this is more than an average horse can do for a whole day. In electrical units it is 746 watts. By such a measure Oliver was far ahead of Alice, although both got the same $\pi$.

*Source: "Horse-power", Encyclopaedia Britannica, 11th edition, 1911.*
