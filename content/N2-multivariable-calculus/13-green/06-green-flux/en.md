---
title: Around and Across
form: 2
quote: "I went over the fence on Tuesday, and not one of you counted me."
by: "A wisp of hay, now in the plum tree"
---

On Monday the first field was mown, and the hay lay flat on the ground. Now it had to be turned, so that it would dry on the other side as well. So the farmer had a question about the wind that blew over the field: does it turn the hay, and can she leave the rake in the barn? A second question had come by letter. The neighbour's washing line hangs behind the eastern fence, and his shirts would not dry. He wrote that her field kept back the wind, and that he wanted a coin for each gust that went in and did not come out again.

She wanted to have both answers from the edge, as always. Alice and Oliver began at the same corner and had the same wind and the same field. When they met again, Alice had $-1$ in her book and Oliver $0$. Each of them thought that the other one had made a mistake.

## A wind without a bend

The wind that evening came from the west and blew straight to the east, everywhere. At the southern hedge it was calm, and farther north it blew more strongly. At the distance $y$ from the southern hedge it had the strength $y$. So it was the wind $(y,0)$.

"Such a wind turns nothing," said the farmer. "It doesn't go round anything, it only goes straight on." This is what most people would say. Alice laid two straws crosswise, put a needle through the middle, and stuck it into the ground. The cross began to turn, clockwise.

![Figure 1. The wind goes straight to the east, weaker in the south and stronger in the north. The straw cross turns clockwise.](figs/01-en.svg)

The northern end of the cross is pushed more strongly than the southern end. So the northern end goes ahead to the east and takes the whole cross round. For this the wind does not need to go in circles. If it blows straight on everywhere, it is enough that it is not equally strong on both sides.

::: {.verse}
**The Straw Cross**

| The wind went straight on like a rule on a page,
|     It did not go round, not at all.
| The straw cross went round like a bird in a cage
|     That looks for the door in the wall.
|
| "Up here it blows strongly, and down there it's slack,"
|     Said the cross, "so I turn with the strong.
| A straight wind can turn me, and won't turn me back,
|     And nothing about it is wrong."
:::

## One fence, two books

Now the two books. Take a square with sides of length $1$, with its south-west corner at $(0,0)$. Alice had counted what blows *along* the fence, as in the whole chapter: with the walker plus, against the walker minus. This number is called the **circulation**. Oliver had counted what blows *across* the fence: out of the field plus, into the field minus. This number is called the **flux**.

| Side | Alice, along | Oliver, across |
|---|---:|---:|
| South, the wind is $0$ | $0$ | $0$ |
| East, the wind blows out | $0$ | $+\frac12$ |
| North, the wind blows against the walker | $-1$ | $0$ |
| West, the wind blows in | $0$ | $-\frac12$ |
| Round | $-1$ | $0$ |

On the east side the strength grows from $0$ to $1$, so its mean is $\frac12$. On the west side it is the same, only there the wind comes in. So both books are right, and each answers one of the two questions. Alice's $-1$ says that the hay is turned, clockwise. Oliver's $0$ says that as much air goes out as comes in, so the field keeps back nothing.

![Figure 2. The same wind at the same fence. On the left what blows along, on the right what blows across.](figs/02-en.svg)

Where is "out"? Who walks counterclockwise has the field on the left hand, so out is on the right hand. The arrow of length $1$ in the direction of the walk is called $\mathbf T$. The arrow of length $1$ that points from the fence straight to the right is called the **normal vector** $\mathbf n$, from an old word for a right angle. A small step $(dx,dy)$ of the length $ds$ is $\mathbf T\,ds$. The same step turned to the right is $(dy,-dx)$, and this is $\mathbf n\,ds$. So across the step there blows

$$(P,Q)\cdot(dy,-dx)=P\,dy-Q\,dx.$$

![Figure 3. The walker has the field on the left. T points forward, and the normal vector n points to the right, out of the field.](figs/03-en.svg)

Take another wind, $(x,y)$, which blows away from the corner $(0,0)$ on all sides. Along the four sides it gives $\frac12$, $\frac12$, $-\frac12$ and $-\frac12$, together $0$. Across them it gives $0$, $1$, $1$ and $0$, together $2$. This wind turns nothing, but more air goes out than comes in. Some of it must come from above, and in such a wind the neighbour would owe the farmer a coin.

![Figure 4. The wind that blows away from a corner. Along the fence everything cancels. Across it, 2 goes out.](figs/04-en.svg)

## The same law once more

Alice's number is a sum over the inside. This is Green's theorem: the circulation is the sum of the scalar curl. Is Oliver's number such a sum too? He was ready to begin again with a cabbage bed, four sides, and strips.

It is not necessary. Turn the wind at each place to the left by a right angle, without changing its strength. Then $(P,Q)$ becomes $(-Q,P)$. What blew out across the fence before, to the right of the walker, now blows forward along it. So Oliver's sum across in the old wind is Alice's sum along in the new one. And for the new wind we have a law. Its scalar curl is

$$\frac{\partial P}{\partial x}-\frac{\partial(-Q)}{\partial y}=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}.$$

![Figure 5. The wind and the wind turned to the left by a right angle. What went across the fence now goes along it.](figs/05-en.svg)

This number is called the **divergence** of the wind, $\operatorname{div}$. So the flux out of a field is the sum of the divergence over the inside. For $(y,0)$ the divergence is $0+0=0$, and Oliver has his $0$. For $(x,y)$ it is $1+1=2$ at each place, and on the area $1$ this gives $2$.

## At one place

Both books speak of a whole field. What can one say about one place? One lets the field shrink. Around a small square the circulation is the sum of the scalar curl over this square. The scalar curl has no jumps, so on a small square it is nearly the same everywhere. Divide the circulation by the area, and what is left is nearly the scalar curl at the place. With the flux and the divergence it is the same. Here is the wind $(x^2-y,\,xy)$ at small squares whose south-west corner is $(1,1)$:

| Side of the square | Circulation by area | Flux by area |
|---:|---:|---:|
| $1$ | $2{.}5$ | $4{.}5$ |
| $0{.}5$ | $2{.}25$ | $3{.}75$ |
| $0{.}1$ | $2{.}05$ | $3{.}15$ |
| $0{.}01$ | $2{.}005$ | $3{.}015$ |

The scalar curl is $y-(-1)=y+1$ and has the value $2$ at $(1,1)$. The divergence is $2x+x=3x$ and has the value $3$ there. The divergence at a place is the flux out of it for each unit of area. Where it is positive there is a spring, where it is negative a drain. The scalar curl at a place is the circulation round it for each unit of area.

The straw cross shows the scalar curl, one arm after the other. An arm that lies from west to east is turned by $\frac{\partial Q}{\partial x}$, because this says how much more its eastern end is pushed to the north than its middle. An arm from south to north is turned by $-\frac{\partial P}{\partial y}$. The two arms are tied together, so a small cross turns with the mean of the two, and this is half the scalar curl. In the wind $(y,0)$ the first arm wants to stay as it is, with $0$, and the second wants to turn with $-1$. So the cross turns with $-\frac12$.

In all this only the differences between the ends and the middle count. So it does not matter whether a needle holds the middle in its place or the cross drifts with the wind. It turns equally fast.

The two numbers do not depend on each other. All four cases exist:

| Wind | Scalar curl | Divergence | What one sees |
|---|---:|---:|---|
| $(y,0)$ | $-1$ | $0$ | the cross turns, as much air comes as goes |
| $(x,y)$ | $0$ | $2$ | the cross does not turn, more air goes than comes |
| $(x-y,\,x+y)$ | $2$ | $2$ | the cross turns, more air goes than comes |
| round the pole, beside it | $0$ | $0$ | the cross does not turn, as much air comes as goes |

![Figure 6. Four winds and a cross on a needle in each. Two of them turn the cross, and two of them carry more out of a small square than comes in. The brown dot in the last square is the pole.](figs/06-en.svg)

The last line is the opposite of the first. In the wind round the pole from Chapter 13.4 everything goes in circles. Put the needle at $(1,0)$, one step to the east of the pole. There the wind blows to the north with the strength $1$. Farther out it is weaker. This turns the arm from west to east clockwise, with $-1$. But the wind also bends to the left. So the northern end of the other arm is pushed a little to the west, and this turns that arm counterclockwise, with $+1$. The two cancel, and the cross stands still. Without the needle it drifts once round the pole and points in the same directions all the time. And a straight wind turns it. So nobody can see from the way of the wind alone whether it turns something.

Whoever draws the weather on maps uses both numbers. Where the divergence of the wind near the ground is negative, more air comes together than goes away, and it must go up. There one looks for clouds.

## The road so far

![Figure 7. From two questions about hay to two numbers at each place.](figs/07-en.svg)

So the farmer got two answers. Her field keeps back nothing: what comes in at the west goes out at the east, and the neighbour got a copy of Oliver's page. And the wind does turn the hay. But it turns it like the hands of a clock, flat on the ground, and the lower side stays below. She fetched the rake after all. The field was mown, so for the first time in the whole week everybody was allowed to step on it, and for a while nobody knew how to begin.

On Tuesday a wisp of hay hung in the plum tree behind the fence. Oliver looked into his book again. The $0$ was right, but it was a sum about the air. For all the air that goes out, other air comes in from the west. No hay comes in from the west. So a flux of $0$ does not keep a loose wisp at home, and about hay nobody had asked him.

::: {.verse}
**Two at One Fence**

| Alice goes on with the wind at her back,
|     Counting whatever runs by.
| Oliver stands with his face to the track,
|     Letting the other wind fly
|
| Out at the one side and in at the other,
|     Squinting a bit in the haze.
| One of them knows how the straws chase each other,
|     One of them, how much air stays.
:::

In the kitchen of the farm lay two heavy cookery books and the lid of a jam jar. Can one make a wind with them that goes straight and turns something?

## The mathematical secret

> **Circulation and flux:** let the edge of $D$ be walked with $D$ on the left, let $\mathbf T$ be the direction of the walk, and $\mathbf n$ the normal vector, which points out of $D$. Both have length $1$. The circulation is $\oint\mathbf F\cdot\mathbf T\,ds=\oint P\,dx+Q\,dy$, and the flux is $\oint\mathbf F\cdot\mathbf n\,ds=\oint P\,dy-Q\,dx$. Here $ds$ is a small piece of the length of the edge.
>
> **Green's theorem, twice:** circulation $=\iint_D\Bigl(\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}\Bigr)\,dA$ and flux $=\iint_D\Bigl(\dfrac{\partial P}{\partial x}+\dfrac{\partial Q}{\partial y}\Bigr)\,dA$.
>
> **At one place:** let small squares with the side $h$ shrink to a place. Then circulation divided by $h^2$ goes to the scalar curl there, and flux divided by $h^2$ goes to the divergence.

The conditions are those of Chapter 13.4: $P$ and $Q$ have continuous partial derivatives on an open set that contains $D$ and its edge. The second law is the first one for the wind $(-Q,P)$. The third line follows because a continuous function on a small square differs only a little from its value at the place. A small cross, with a needle or without, turns at half the scalar curl, if each arm would follow the wind at its ends and the two are tied together.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Circulation | Alice counts along the fence | Does the wind turn something? |
| Flux | Oliver counts across the fence | Does more air go out than come in? |
| Scalar curl at a place | A straw cross on a needle | Find what turns, even in a straight wind |
| Divergence at a place | A spring or a drain | Find where something arises or vanishes |
| The turned wind | Out becomes forward | Get the second law from the first |

## Think about it

1. Find the flux of the wind $(x^3,\,y^3)$ out of the square with $x$ and $y$ from $0$ to $1$, once from the sides and once from the inside.
2. The turning wind $(-y,x)$ blows round a circle with the radius $r$ about $(0,0)$. What are the circulation and the flux? Check both with an area.
3. In a closed pond the water flows here and there, and nothing comes in or goes out over the bank. What does this tell you about the divergence inside? Must it be $0$ at each place?

::: {.answers}
**Answers.** 1. Across the east side and across the north side the wind blows out with the strength $1$, across the other two it is $0$: together $2$. From the inside: the divergence is $3x^2+3y^2$, and its sum over the square is $1+1=2$. 2. The wind blows along the circle with the strength $r$. So the circulation is $r\cdot2\pi r=2\pi r^2$, twice the area, in agreement with the scalar curl $2$. Nothing goes across, so the flux is $0$, in agreement with the divergence $0$. 3. The sum of the divergence over the pond is $0$. In single places it may be different from $0$: at one place water can well up from below, if it sinks as strongly at another. The edge tells only the sum.
:::

## History notes

**Twirl or curl.** In November $1870$ the physicist James Clerk Maxwell was looking for names, and he wrote about them to his friend Peter Guthrie Tait. For the number that we call divergence he proposed Convergence, because he counted what comes in. For the turning he had a whole list: Twist would do, but it sounds like a screw. Turn or Version would be better. Twirl was free from the screw and "sufficiently racy", but perhaps too lively for pure mathematicians. So for the sake of his colleague Cayley one might say Curl. This is the word that remained. Convergence was turned round by William Kingdon Clifford in $1878$: he counted what goes out, as Oliver does, and called it divergence.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C and D)", MacTutor.*
