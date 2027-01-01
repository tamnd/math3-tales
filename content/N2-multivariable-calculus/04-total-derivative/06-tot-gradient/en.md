---
title: The Path with the Benches
form: 2
quote: "I have asked the path which way is up. It said that it was only the path."
by: "Oliver, out of breath"
---

In the crate lay forty-one wooden arrows, and every one of them said UP.

The head office had found the order from the Summit Branch quite sensible. The guests want to know which way is up, so each post gets an arrow. At the head office they had looked at the certificate of the hut, with its slopes of $300$ and $300$. They had painted one arrow that goes as far to the north as to the east, and then they had copied it forty times. Edmund checked it at the hut, twice. There it was right. So he took the hammer and nailed it on all the posts.

The first customer was Professor Abel. At the post with the coordinates $(1.5,\ 1.5)$ he put on his hat, for he wished to see the summit. He followed the arrow to the northeast, about $0.71$ kilometres, and came to the corner of the map. Up to there he had been going down. The post stands at $1425$ metres, and the corner $(2,2)$ lies at $800$.

"I have been on the summit before," he said when they had brought him back. "It was less low."

![Figure 1. The map with the arrows of the head office. All 41 are the same. The blue way is the one of Professor Abel, from 1425 metres down to 800. The summit lies on the other side of his post.](figs/01-en.svg)

The arrow at the hut is right, and its copy sends a man down by $625$ metres. What does such an arrow know, and about which place?

## Two slopes, one arrow

Alice began again at the hut. There a board fits. So on a step of $h$ kilometres to the east and $k$ to the north one rises on the board by $300h+300k$ metres. If one goes one kilometre on the board, in the direction $\mathbf u=(u_1,u_2)$ of length $1$, one climbs

$$300\,u_1+300\,u_2$$

For $(\frac35,\frac45)$ this is $180+240=420$, as in 4.1. But the tale 1.2 had such sums too: first times first, second times second, and both added. That is the dot product of two arrows. One of them is the direction in which one walks. The other consists of the two slopes, and nobody had looked at them as an arrow before.

**The arrow $(300, 300)$, made of the slopes to the east and to the north, is called the gradient of the height at the hut.** One writes $\nabla h(0,0)=(300,300)$. In the order of 4.4 it is the only row of the Jacobian matrix, and now it is allowed to point somewhere. For each direction of length $1$, its dot product with the direction is the slope.

This holds because the board fits. At the middle of the second plaster model of 4.2 both slopes are $0$, so the arrow there is $(0,0)$. Its dot product with the step $(1,1)$ is $0$. But the ground rises by $1$ for each such step. One can write down an arrow from two numbers anywhere, but without a board it knows nothing about the other directions.

## The shadow of the arrow

In which direction is the slope the largest? Oliver wanted to try all of them. He had got to the third when Alice laid the arrow into the sun.

The dot product with an arrow of length $1$ is a shadow. That was in 1.2 too. If the light falls square onto the line in which one walks, the arrow $(300,300)$ throws a shadow on this line, and the length of the shadow is the slope. If it falls to the back, the slope is negative. Now a shadow on a line is never longer than the pole that throws it, and it is as long only if the pole lies in the line.

![Figure 2. The arrow at the hut and its shadow in the direction (3/5, 4/5). The shadow has the length 420, and the arrow about 424.](figs/02-en.svg)

So the slope is never larger than the length of the arrow, $\sqrt{300^2+300^2}\approx424$. It gets this large in exactly one direction, that of the arrow itself. The arrow answers two questions at once: its direction says where the steepest way up begins, and its length says how steep it is there.

If the direction is turned by the angle $\varphi$ away from the arrow, the shadow has the length $424\cos\varphi$:

| Turned away from the arrow by | Direction at the hut | Slope, in metres for a kilometre |
|---:|---|---:|
| 0° | northeast | 424 |
| 45° | north, and also east | 300 |
| 90° | northwest, and also southeast | 0 |
| 135° | west, and also south | −300 |
| 180° | southwest | −424 |

The numbers are rounded. The steepest way down lies opposite the steepest way up, and with the same number. That one could have guessed on a flat board. And in the middle of the table stands a $0$.

![Figure 3. All uphill directions at the hut. In each direction goes an arrow that is as long as the slope, that is, as long as the shadow. The light falls square to each way, so each tip makes a right angle with the two ends of the gradient. By the theorem of Thales, all tips lie on the circle that has the gradient as its diameter. Square to the gradient nothing is left.](figs/03-en.svg)

## Where the benches stand

A $0$ in the table means: here one neither rises nor falls. Now Edmund had a use for the forty copies. They were good wood, and a bench needs a place where one does not slide off to the left or to the right. One sits well if the bench stands square to the arrow.

They tried it at the post $(1,0)$, at $1400$ metres. There the slope to the east is $0$ and the slope to the north $300$, so the arrow is $(0,300)$ and points straight to the north. The bench must go from west to east. Oliver looked for the contour line on the map, the line on which everything lies at $1400$ metres. At the post it runs from west to east too. Is that a law?

First with numbers. After $0.1$ kilometres to the east the line has gone only about $0.0103$ to the north, and after $0.01$ only about $0.0001$. The shorter the step along the line, the more exactly it goes east.

Now the reason. Take a short step $\mathbf s$ along the line, and call its length $d$. It leads from $1400$ metres to $1400$ metres, so the true change is $0$. The board foretells the dot product of the arrow with the step. So the gap is this whole number, without its sign. Divide it by the distance:

$$\frac{\text{gap}}{d}=\left|\,(0,300)\cdot\frac{\mathbf s}{d}\,\right|$$

The left side goes to $0$, because the board fits. So the right side goes to $0$ too. There $\frac{\mathbf s}{d}$ is the direction of the step, and for shorter and shorter steps it goes to the direction of the line at the post. So the dot product of the arrow with the direction of the line is $0$, and that means: square. At other posts the arrow has other numbers, and the reason stays the same.

![Figure 4. Left: the post (1, 0) from close up. The arrow points to the north, and the bench stands along the line of 1400 metres. Right: the pass (1, −1). Two lines of 1200 metres cross there, and there is no arrow.](figs/04-en.svg)

**Where the gradient is not $0$, it stands square to the contour line.** The condition is needed. At the pass $(1,-1)$ both slopes are $0$. The arrow is $(0,0)$, it has no direction, and there two lines of $1200$ metres cross. That elsewhere the places of equal height really do form a smooth line, we trust here. Chapter 8 proves it.

By evening a path with a bench at every bend ran around the summit, always at $1400$ metres. Edmund calls it the Path with the Benches.

## Forty-one different arrows

Then they did what the head office had saved itself. For each post they calculated its own arrow, $\big(300\,(1-x^2),\ 300\,(1-y^2)\big)$:

| Post | Height (m) | Arrow | Its length | It points to the |
|---|---:|---|---:|---|
| (0, 0) | 1200 | (300, 300) | 424 | northeast |
| (1, 0) | 1400 | (0, 300) | 300 | north |
| (0, 1) | 1400 | (300, 0) | 300 | east |
| (1.5, 1.5) | 1425 | (−375, −375) | 530 | southwest |
| (1.5, 0.5) | 1450 | (−375, 225) | 437 | between west and northwest |
| (1, 1) | 1600 | (0, 0) | 0 | nowhere |

The printed arrow had pointed the right way at five posts out of $41$: at the hut and at its four nearest neighbours. At the post of Professor Abel it should have pointed exactly the other way.

Look also at the post $(1.5,\ 0.5)$. The summit lies exactly to the northwest of it, but the arrow points more to the west. An arrow says only which way is the steepest **here**, at its own post. Whoever wants to use it must ask again after a few steps. At the corner $(-2,-2)$ the arrow even points off the map. This corner lies at $1600$ metres, as high as the summit, and behind it the ground goes on rising.

![Figure 5. The right arrows, each at its post and as long as the slope there. They stand square to the lines. Some point off the map, because the ground rises behind the edge. Four posts have no arrow: the summit, the hollow and the two passes.](figs/05-en.svg)

Four boards stayed without an arrow: at the summit, at the hollow, and at the two passes. The head office asked in writing which way was up there. Edmund nailed the letter to the summit post, and that is the sign.

::: {.verse}
**The Traveller and the Arrow**

| "Which way is up?" the stranger asked.
|     "From here, sir, over there."
| He thanked the man and took the words
|     Along with him elsewhere.
|
| An hour later, down the hill,
|     He sat down in the snow.
| He had the *there* beside him still.
|     The *here* he had let go.
:::

## The arrow lies on the map

One pole was left over, for the flag of the firm. It was to stand at the hut, square to the ground. Oliver wanted to lean it along the arrow. But the arrow lies flat on the map. It has two numbers, and a pole in the open air has three.

The ground at the hut is the board. In kilometres, its height above the place $(x,y)$ is

$$z=1.2+0.3\,x+0.3\,y$$

This is the **tangent plane** of 4.3, now for the mountain at the hut. On it lie the ways $(1,0,0.3)$ and $(0,1,0.3)$. The pole must be square to both. $(-0.3,\ -0.3,\ 1)$ does it: the dot products are $-0.3+0.3=0$, twice. So the pole leans to the southwest, away from the slope, by about $23$ degrees from the upright. An arrow that is square to a plane is called a **normal vector** of the plane. Here its first two numbers are the gradient with the signs turned.

![Figure 6. The board, the pole and the arrow at the hut. Left in space, with the map below. The thin line across the map is the direction of the contour line at the hut. Right the upright cut from southwest to northeast: the pole is square to the board, and the arrow lies flat on the map.](figs/06-en.svg)

## The road so far

![Figure 7. What the two slopes have become.](figs/07-en.svg)

The next afternoon Professor Abel reached the summit. He had read every arrow on his way, and at the last post he looked for one a long time.

Try it at the kitchen table. Push something under one corner of a chopping board, so that it leans, and lay a round pencil on it. In most directions the pencil rolls away. Turn it until it stays. Which way is it pointing now? The workshop in 4.7 has the answer.

## The mathematical secret

> Let $f$ have both partial derivatives at $\mathbf a=(a,b)$. The **gradient** of $f$ at $\mathbf a$ is
>
> $$\nabla f(\mathbf a)=\left(\frac{\partial f}{\partial x}(\mathbf a),\ \frac{\partial f}{\partial y}(\mathbf a)\right)$$
>
> **If $f$ is differentiable at $\mathbf a$, then for each $\mathbf u$ of length $1$**
>
> $$D_{\mathbf u}f(\mathbf a)=\nabla f(\mathbf a)\cdot\mathbf u$$
>
> If also $\nabla f(\mathbf a)\ne\mathbf 0$, then $-\lVert\nabla f(\mathbf a)\rVert\le D_{\mathbf u}f(\mathbf a)\le\lVert\nabla f(\mathbf a)\rVert$. The value on the right is reached only if $\mathbf u$ points like the gradient, and the one on the left only in the opposite direction. The slope is $0$ exactly when $\mathbf u$ is square to the gradient. So the gradient is square to the contour line through $\mathbf a$.
>
> The **tangent plane** at $(a,b,f(a,b))$ is
>
> $$z=f(\mathbf a)+\frac{\partial f}{\partial x}(\mathbf a)\,(x-a)+\frac{\partial f}{\partial y}(\mathbf a)\,(y-b)$$
>
> With $p$ and $q$ for the two slopes, $(p,\ q,\ -1)$ is a normal vector of it, and so is $(-p,\ -q,\ 1)$.

How to read the signs: $\nabla f$ is read "gradient of f" or "nabla f". $\lVert\ \rVert$ is the length of an arrow, and the dot is the dot product. With three or more variables the gradient has as many numbers as there are variables, and the rules for the slopes stay the same.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Gradient | The two slopes, nailed together | One sign for each place |
| Slope in a direction | The shadow of the arrow | Calculate every slope with one dot product |
| Steepest way up | The shadow is as long as the arrow | Find direction and steepness at once |
| Square to the contour line | The bench | Read a map |
| Tangent plane and normal vector | The board and the pole | Work on the ground in space |

## Think about it

1. Let $f(x,y)=x^2+2y^2$. What is the gradient at $(1,\ 0.5)$? In which direction does one climb fastest there, how steep is it, and what is the tangent plane?
2. The snow slope of 4.3 has the height $xy$. Which way is the steepest way up at the stake $(2,1)$? A skier wants to cross it there without rising or falling. Which directions can he take?
3. Somewhere on a map the contour lines lie close together, and somewhere else far apart. Each line is $100$ metres higher than the one before. Where is the gradient longer?

::: {.answers}
**Answers.** 1. The gradient is $(2x,4y)$, and that is $(2,2)$ there. One climbs fastest to the northeast, with the slope $\sqrt8\approx2.83$. Since $f(1,\ 0.5)=1.5$, the tangent plane is $z=1.5+2(x-1)+2(y-0.5)$. 2. The gradient is $(y,x)$, so at the stake it is $(1,2)$. The steepest way goes one part to the east and two to the north. Square to this are $(2,-1)$ and $(-2,1)$, since $1\cdot2+2\cdot(-1)=0$. 3. Where the lines are close together. There one climbs the same $100$ metres on a shorter way, so the slope in the steepest direction is larger.
:::

## History notes

**A harp on its head.** The sign $\nabla$ is the Greek letter Delta, upside down. Peter Guthrie Tait used it in a book of 1867 for an idea of William Rowan Hamilton, and needed a name for it. William Robertson Smith proposed *nabla*, because the sign looked to him like an old harp with this name. James Clerk Maxwell asked Tait in a letter of 1870 what he called it. "Atled?" That is "Delta" read backwards. In 1871 he asked whether Tait was still harping on that nabla. Not everybody liked the word. Oliver Heaviside found it "ludicrously inefficient" in 1892. The word *gradient* for the arrow stands in a book by Heinrich Weber of 1900 and became common after that.

*Source: J. Miller and others, "Earliest Known Uses of Some of the Words of Mathematics", entries "nabla" and "gradient", MacTutor, University of St Andrews.*
