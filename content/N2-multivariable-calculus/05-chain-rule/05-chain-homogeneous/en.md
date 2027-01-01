---
title: Double the Whole Mountain
form: 2
quote: "We liked last year's mountain. Please send the same one again, a little more so."
by: "A customer of the workshop at the upper station"
---

The letter asked for the same mountain as last year, only twice as wide.

In winter, when the cable stands still, the keeper of the cable builds mountains. She makes them of wood and plaster, for schools and for shop windows. Last year's model was a pass where three ridges and three valleys meet, on a round board 60 centimetres across. It has a rule for the heights, and the customer wanted exactly this rule once more, on a board 120 centimetres across. Oliver, who was helping for a cup of cocoa a day, ordered twice as much plaster. When the plaster was used up, the mountain had only just begun. When it was finished, it no longer went through the door.

How much higher does a mountain become if its rule stays and its board is doubled?

![Figure 1. The new model and the old door. Last year's model stands on the shelf.](figs/01-en.svg)

## Three lengths in each piece

We measure from the middle of the board, where the ridges and valleys meet. A place is $x$ units to the east and $y$ units to the north, one unit being 10 centimetres. The rule of the pass is

$$z=x^3-3xy^2,$$

and $z$ is the height in centimetres. Less than 0 means: in a valley, below the middle. At $(2,1)$ we get $8-6=2$ centimetres.

![Figure 2. The old model, from the side and as a map with contour lines. Seen from the west, the north is on the left. The number at a line is its height. The point (2, 1) lies on the line 2.](figs/02-en.svg)

Oliver followed the straight line from the middle through $(2,1)$. Such a line, which begins in the middle and never ends, is a ray. He took the place half as far, twice as far and three times as far.

| How many times as far | Place | Height $z$ | How many times as high |
|---:|---|---:|---:|
| $\frac12$ | $(1,\,\frac12)$ | $\frac14$ | $\frac18$ |
| 1 | $(2,\,1)$ | 2 | 1 |
| 2 | $(4,\,2)$ | 16 | 8 |
| 3 | $(6,\,3)$ | 54 | 27 |

These are $2\cdot2\cdot2=8$ and $3\cdot3\cdot3=27$, and one can see why. In $x^3$ three lengths are multiplied, and in $3xy^2$ also three, one $x$ and two times $y$. If each length becomes $t$ times as long, each of the two pieces becomes $t\cdot t\cdot t$ times as large, and so does their difference. That holds on each ray, and the rule can also be used beyond the edge of the board. On the old board the highest place of the eastern ridge was at $(3,0)$, 27 centimetres above the middle. On the new one it is at $(6,0)$, and $6\cdot6\cdot6=216$ centimetres are more than two metres. The other two ridges end at the edge with the same height, and the valleys go down just as far.

A function with such a rule is called **homogeneous**. Its **degree** is the number $k$ with

$$f(tx,ty)=t^k f(x,y)\quad\text{for each }t>0.$$

The word has nothing to do with heat. It counts here how many lengths are multiplied. The model has the degree 3.

## One per cent farther

The keeper needs the slopes of the model, because the plaster slides where it is too steep. At the place $(2,1)$ they are $3x^2-3y^2=12-3=9$ to the east and $-6xy=-12$ to the north, so the gradient there is $(9,-12)$.

Oliver went one per cent farther out along his ray, from $(2,1)$ to $(2.02,1.01)$. By 5.1 each direction gives its own share: $9\cdot0.02-12\cdot0.01=0.18-0.12=0.06$. That is 3 per cent of the height 2. The true height there is $2\cdot1.01^3=2.060602$. So one per cent farther is about three per cent higher.

Behind this stands a fact about every homogeneous function. We start in the middle at the time 0 and walk out along a ray, so that at the time $t$ we stand at $(tx,ty)$. Each unit of time takes us on by $x$ to the east and by $y$ to the north, so our velocity is $(x,y)$, the same two numbers as the place at $t=1$. At this time there are two ways to say how fast the height grows:

- By the chain rule it is the slope to the east times $x$ plus the slope to the north times $y$. Here that is $9\cdot2-12\cdot1=6$.
- By the degree the height is $t^3$ times 2, and at $t=1$ this grows $3\cdot2=6$ per unit of time.

Both tell of the same walk, so they are equal. This is **Euler's identity**: the dot product of place and gradient, in short place times gradient, equals the degree times the height.

$$x\,\frac{\partial f}{\partial x}+y\,\frac{\partial f}{\partial y}=k\,f(x,y)$$

![Figure 3. The height along the ray through (2, 1). At t = 1 it is 2, and the slope there is 6, three times as much.](figs/03-en.svg)

Alice tried it at once. She covered the heights with her hand and asked the keeper for the slopes at $(1,2)$ only. They are $3-12=-9$ and $-12$. Then $1\cdot(-9)+2\cdot(-12)=-33$, and a third of that is $-11$. Under her hand stood $1-12=-11$. So the slopes at one place, together with the degree, had told her how deep the valley is there.

::: {.verse}
**What the Keeper Hums**

| Three lengths I multiply each time,
| And then the mountains grow:
| With every length two times as long,
| Eight times as high they go.
|
| So if the place and slopes are known,
| You need not climb to see:
| Just multiply them, add them up,
| And then divide by three.
:::

## The other way round

Could a mountain keep Euler's identity and still not be homogeneous? Suppose we only know that at each place, place times gradient is 3 times the height. We walk as before: at the time $t$ we stand at $(tx,ty)$, and our velocity is $(x,y)$. Let $h$ be the height there, and let $a$ and $b$ be the slopes there to the east and to the north.

- The chain rule gives the speed of $h$: it is $a\cdot x+b\cdot y$.
- The identity at the place $(tx,ty)$ says $tx\cdot a+ty\cdot b=3h$. The left side is $t\cdot(a x+b y)$, so $t$ times the speed of $h$.

So the speed of $h$ is $\frac{3h}{t}$.

Now look at the quotient $\frac{h}{t^3}$. By the rule for quotients its speed is

$$\frac{\frac{3h}{t}\cdot t^3-h\cdot3t^2}{t^6}=\frac{3ht^2-3ht^2}{t^6}=0.$$

A number whose speed is always 0 stays as it is. So $\frac{h}{t^3}$ is the same number all along the ray, namely the height at $t=1$, and $h$ is $t^3$ times this height. The model is homogeneous of degree 3. With $k$ in place of 3 it goes in the same way. Euler's identity thus holds everywhere exactly for the homogeneous functions, if they are differentiable and the way along the ray never leaves the region.

## Mountains of other degrees

On the shelf stood other models. Oliver read each one at $(3,4)$ and at the doubled place $(6,8)$.

| Rule | At $(3,4)$ | At $(6,8)$ | Degree |
|---|---:|---:|---|
| distance $\sqrt{x^2+y^2}$ | 5 | 10 | 1 |
| $xy$ | 12 | 48 | 2 |
| $\frac xy$ for $y>0$ | $\frac34$ | $\frac34$ | 0 |
| one divided by the distance | $\frac15$ | $\frac1{10}$ | $-1$ |
| $x^2+y$ | 13 | 44 | none |

Two places do not prove a degree. For that one puts $tx$ and $ty$ into the rule and counts how many factors $t$ come out:

- In a product the lengths are added up. So $xy$ has the degree $1+1=2$.
- In a quotient the lengths below the line are taken away. So $\frac xy$ has the degree $1-1=0$, and one divided by the distance has $0-1=-1$.
- A square root takes half. Under the root $x^2+y^2$ becomes $t^2$ times as large, so the root becomes $t$ times as large, and its degree is $2:2=1$.

In $x^2+y$ one piece has two lengths and the other only one. So at $(1,0)$ doubling makes the height 4 times as large, and at $(0,1)$ only twice, and no degree fits both.

The degree 0 says that on each ray the height stays the same. Euler's identity says the same with arrows: place times gradient is 0, so the gradient stands square to the ray.

![Figure 4. Two maps with their gradients. Left the distance, degree 1: all arrows have the same length. Right x divided by y, degree 0: the contour lines are rays, and the arrows stand square to them. Half as far out on a ray, the arrow is twice as long.](figs/04-en.svg)

And what do the slopes do on the doubled board? At $(4,2)$ the gradient is $(48-12,\,-48)=(36,-48)$, 4 times as long as at $(2,1)$ and in the same direction. For the heights became 8 times as large and the ways only twice as long, and $8:2=4$. In general the slopes of a function of degree $k$ have the degree $k-1$. So on the right of Figure 4 the arrows have the degree $-1$. And on the big model the plaster slides more easily.

![Figure 5. The map of the new board. Twice as far out the gradient is four times as long. Both arrows are drawn at a tenth of their length.](figs/05-en.svg)

## Twelve cheeses

In summer the keeper runs a dairy with a neighbour. She sends the helpers, and the neighbour sends the goats. With $H$ helpers and $G$ goats they make $H^{\frac23}G^{\frac13}$ cheeses a day, or so their books say. For 8 helpers and 27 goats that is $4\cdot3=12$. The degree is $\frac23+\frac13=1$: twice as many helpers and twice as many goats make twice as much cheese.

How do they share the 12 cheeses fairly? The neighbour proposes: each one receives the slope, which is nearly what one more of the kind would add. For a helper the slope is $\frac23\cdot\frac{12}{8}=1$ cheese. In truth a ninth helper would add about $0.98$. For a goat the slope is $\frac13\cdot\frac{12}{27}=\frac4{27}$ of a cheese. The neighbour keeps the share of the goats and gives them hay for it.

| | How many | Cheese for each | Together |
|---|---:|---:|---:|
| helpers | 8 | 1 | 8 |
| goats | 27 | $\frac4{27}$ | 4 |
| all | | | 12 |

Nothing is left over and nothing is missing. That is Euler's identity for the degree 1: number times slope, added up, is once the whole. With the degree 2 the shares would come to 24 cheeses on a day on which there are only 12. Whether the proposal is also just is another question, which the identity does not answer.

![Figure 6. Twelve cheeses, shared by the slopes: 8 for the helpers and 4 for the goats.](figs/06-en.svg)

## The road so far

![Figure 7. From the doubled board to the cheese.](figs/07-en.svg)

The keeper wrote to the customer that the mountain was ready, and that it would have to leave through the big gate of the cable. When Alice wiped the plaster off the big board, she found strange marks on it. A former owner had drawn circles and rays there, and he had named each place by a distance and a turn. What do the slopes of the mountain look like for somebody who names the places in this way?

## The mathematical secret

> **Homogeneous of degree $k$.** $f(t\mathbf x)=t^kf(\mathbf x)$ for all places $\mathbf x$ of the region and all $t>0$. With each place the region must contain its whole ray.
>
> **Euler's identity.** Let $f$ be differentiable on an open region of this kind. Then $f$ is homogeneous of degree $k$ if and only if everywhere
> $$\mathbf x\cdot\nabla f(\mathbf x)=x_1\frac{\partial f}{\partial x_1}+\dots+x_n\frac{\partial f}{\partial x_n}=k\,f(\mathbf x).$$
>
> **Slopes.** Then each partial derivative is homogeneous of degree $k-1$:
> $$\frac{\partial f}{\partial x_i}(t\mathbf x)=t^{k-1}\,\frac{\partial f}{\partial x_i}(\mathbf x).$$

The place $\mathbf x$ has $n$ numbers $x_1,\dots,x_n$. For the model there were two, $x$ and $y$, and the gradient $\nabla f$ collects the slopes. The ray through $\mathbf x$ consists of all places $t\mathbf x$ with $t>0$. The degree $k$ may also be 0, negative or a fraction. For the rule $\frac xy$ the region is the half of the map with $y>0$, and for one divided by the distance it is the map without the middle.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Homogeneous of degree $k$ | Board twice as wide, pass 8 times as high | Know a whole ray from one place |
| Euler's identity | $9\cdot2-12\cdot1=3\cdot2$ | Get the height from the slopes |
| Its reason | Walk out along a ray, and look at $t=1$ | Use the chain rule with the place as velocity |
| The other way round | $\frac{h}{t^3}$ has the speed 0 | Recognise homogeneous functions by their slopes |
| Slopes have degree $k-1$ | $8:2=4$ | Know how steep the doubled mountain is |
| Degree 1 | 12 cheeses, 8 and 4 | Share without a rest |

## Think about it

1. Let $f(x,y)=3x^2+xy$. Which degree has it? Check Euler's identity at $(1,4)$.
2. A function is homogeneous of degree 2. At $(2,3)$ its slopes are 5 and 4. How large is it there?
3. Is $x^3-3xy^2+1$ homogeneous?

::: {.answers}
**Answers.** 1. Each piece has two lengths, so the degree is 2. At $(1,4)$ the slopes are $6x+y=10$ and $x=1$. So $1\cdot10+4\cdot1=14$, and $2f=2\cdot(3+4)=14$. 2. $2\cdot5+3\cdot4=22$ is twice the height, so the height is 11. 3. No. At $(0,0)$ it has the height 1, and doubling leaves this place where it is. So only the degree 0 would be possible. But at $(1,0)$ it has the height 2, and at $(2,0)$ the height 9.
:::

## History notes

**A property to note.** In his textbook on the differential calculus of 1755, Leonhard Euler treats functions whose pieces all have the same number of dimensions, as he puts it. He finds that if one sets $x$ and $y$ in place of the small changes $dx$ and $dy$, the function itself comes out, multiplied by the number of dimensions. One of his examples is $\sqrt{x^2+y^2}$ with the number 1. He also allows negative numbers, and says that the property deserves to be noted well.

*Source: Leonhard Euler, Foundations of Differential Calculus, Part I, Chapter 7, sections 222 to 225, translated by Ian Bruce.*

**The dairy of a whole country.** In 1928 Charles Cobb and Paul Douglas looked for a rule for the production of American factories from 1899 to 1922. They took the workers to the power $\frac34$ and the machines to the power $\frac14$, and a factor $1.01$ in front. They name as a feature that the rule is homogeneous of the first degree: with $m$ times as much labour and capital it gives $m$ times as much production.

*Source: Charles W. Cobb and Paul H. Douglas, "A Theory of Production", American Economic Review 18 (1928), pages 139 to 165.*
