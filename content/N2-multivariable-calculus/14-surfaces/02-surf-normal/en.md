---
title: The Pole Square to the Cloth
form: 2
quote: "We ordered a hedgehog. So far we have received a hairbrush."
by: "Letter from the Friends of the Hedgehog"
---

The order of the Friends of the Hedgehog was short: one round tent with spines for the body, and one pointed hat beside it for the nose. "The spines stand square to the skin," the letter said at the end. "We shall check."

On Tuesday morning Oliver took the round tent from Monday and a bundle of thin green poles. He stuck the poles through the cloth, each one upright, because upright is how a good pole stands. Then the president of the Friends came over the meadow. She walked round the tent once and said that she had a thing at home which looked like this. She used it for her hair.

![Figure 1. Both tents have seven spines. On the left all of them stand upright, on the right each stands square to the cloth at its own place.](figs/01-en.svg)

Only the spine on the very top was right. At all other places the cloth is slanted, and a spine has to lean. But how far, and to which side? Nell wanted to know it too. She had a pole that she meant to push from inside against the cloth, and if it stands askew, it slips.

## Ask both threads

They began at the patch, which is at $(2,2,0.5)$. Two coloured threads cross there, and since Monday their velocities are known: $(1,0,-2)$ on the orange thread and $(0,1,-2)$ on the blue one. Whatever "square to the cloth" means, the pole must be square to these two at least.

Two arrows are square to each other if the products of their matching numbers add up to $0$; that was the test in Chapter 1. Oliver's upright pole is $(0,0,1)$, and with the orange thread it gives $1\cdot0+0\cdot0+(-2)\cdot1=-2$. So it fails. He tried another one.

| Pole | With $(1,0,-2)$ | With $(0,1,-2)$ | Square to both? |
|---|---:|---:|---|
| $(0,0,1)$, upright | $-2$ | $-2$ | no |
| $(1,1,0)$, straight away from the mast | $1$ | $1$ | no |
| $(2,2,1)$ | $0$ | $0$ | yes |
| $(-2,-2,-1)$ | $0$ | $0$ | yes, from inside |

Nobody has to guess the third line. Call the pole $(p,q,r)$. The orange thread asks for $p-2r=0$, the blue one for $q-2r=0$. So $p$ and $q$ are both twice $r$, and only the length is still free: every answer is a multiple of $(2,2,1)$. All of them lie on one line, and this line goes out of the tent on one side and into it on the other. Oliver needs the half that points out, Nell the half that points in.

![Figure 2. The green pole at the patch. On the right one sees the orange thread from the side: the grey pole is upright and not square, the green one makes a right angle with the thread. Arrows on the tent are drawn at half their length.](figs/02-en.svg)

Two threads are satisfied. What about the beetle that walks slantwise over the patch? Its velocity is $a\,\mathbf r_u+b\,\mathbf r_v$, as we saw on Monday. Multiply this with the pole, and each of the two parts gives $0$, so the sum is $a\cdot0+b\cdot0=0$. For example $(1,-1,0)$ with $(2,2,1)$ gives $2-2+0=0$. So whoever is square to the two threads is square to every way over the cloth through this place. Such a pole is called a **normal vector** of the surface. The word has nothing to do with "usual". It comes from the Latin name for a carpenter's square. At the meadow everybody said "pole", and in this chapter a pole is always such an arrow, square to the cloth. The thing that holds up the middle of a tent is the mast.

::: {.verse}
**The Spine**

| I asked the blue thread: "Am I right?"
| It answered: "Yes, my dear."
| The orange thread was less polite:
| "You're crooked over here."
|
| I leaned until the two agreed.
| It took me half the day.
| And after that there was no need
| To ask another way.
:::

## One pole says two things

The tent needed a hundred spines, and for each of them Oliver would have had to solve two equations. Alice had sat in the grass and drawn the pole at three places. She also drew the small board that one gets if one puts the two arrows $\mathbf r_u$ and $\mathbf r_v$ together as sides, a parallelogram. Every multiple of a pole is square to the cloth too, so she had to choose one, and she took the pole with the last number $1$.

![Figure 3. At three places a board lies against the tent. Two of its sides are the two black arrows, and the pole stands where they begin. Everything is drawn at half its length.](figs/03-en.svg)

| Place | The two arrows | Pole with last number $1$ | Length of the pole | Area of the board |
|---|---|---|---:|---:|
| $(0,0)$ | $(1,0,0)$, $(0,1,0)$ | $(0,0,1)$ | $1$ | $1$ |
| $(1,2)$ | $(1,0,-1)$, $(0,1,-2)$ | $(1,2,1)$ | $\sqrt6\approx2.45$ | $\sqrt6\approx2.45$ |
| $(2,2)$ | $(1,0,-2)$, $(0,1,-2)$ | $(2,2,1)$ | $3$ | $3$ |

The last two columns are the same. That is worth a second look, because nobody has asked the pole about an area. Take the board at the patch. Each of its sides has the length $\sqrt{1+4}=\sqrt5$. The shadow of one side on the other is their product divided by this length, so it is $\frac{4}{\sqrt5}$, again by Chapter 1. Pythagoras gives the height of the board over this side: its square is $5-\frac{16}5=\frac95$. So the square of the area is $5\cdot\frac95=9$, and the area is $3$. The pole $(2,2,1)$ has the length $\sqrt{4+4+1}=3$.

Is it luck that Alice had chosen the last number $1$? Look at the board from straight above. One side goes one metre east, the other one metre north, so the shadow of the board on the ground at noon is exactly one square metre. If the board leans, it is larger than its shadow. The pole leans by the same angle as the board, and so the pole is longer than its upright part by the same factor. The shadow is $1$ and the upright part is $1$, therefore the length of the pole is the area of the board. With the last number $2$ it would be wrong.

![Figure 4. The three boards laid flat, each with its area, and under it the pole with its length. The dashed line is the height.](figs/04-en.svg)

So the direction of this pole says how the small piece leans, and its length says how large the piece is. At the top the cloth lies flat, and one square metre on the grass carries about one square metre of cloth. The steeper it gets, the longer is the pole and the larger the piece over the same spot of ground.

There is a recipe that finds just this pole from any two arrows $\mathbf a=(a_1,a_2,a_3)$ and $\mathbf b=(b_1,b_2,b_3)$. It is called the **cross product** and is written with a slanted cross:

$$\mathbf a\times\mathbf b=(a_2b_3-a_3b_2,\ a_3b_1-a_1b_3,\ a_1b_2-a_2b_1).$$

For each of the three numbers one leaves out the line with this number and multiplies the other two lines crosswise. The order matters. Go round in the circle $1,2,3,1,2$: the first number begins with $a_2b_3$, the second with $a_3b_1$, the third with $a_1b_2$. Whoever starts the second one with $a_1b_3$ gets the wrong sign. At the patch this gives

$$\bigl(0\cdot(-2)-(-2)\cdot1,\ (-2)\cdot0-1\cdot(-2),\ 1\cdot1-0\cdot0\bigr)=(2,2,1).$$

Why is the result always square to $\mathbf a$? Multiply with $a_1,a_2,a_3$ and add. Six products appear, and they cancel in pairs: $a_1a_2b_3$ comes from the first number and $-a_2a_1b_3$ from the second, and it is the same with the other four. With $\mathbf b$ it goes the same way. And the length is always the area of the parallelogram: if one multiplies out the square of the length, one finds $(\mathbf a\cdot\mathbf a)(\mathbf b\cdot\mathbf b)-(\mathbf a\cdot\mathbf b)^2$, and that is the reckoning with the shadow that we have just done, $5\cdot5-4^2=9$.

If one takes the arrows in the other order, all signs turn round, and the pole points to the other side. For a tent that is the height of a roof, the recipe is done once and for all. If the roof has the height $f$, the arrows are $(1,0,f_x)$ and $(0,1,f_y)$, and the pole is

$$(-f_x,\ -f_y,\ 1).$$

On the round tent the slopes are $-u$ and $-v$, so the pole at $(u,v)$ is $(u,v,1)$. Oliver had his hundred spines before lunch.

## The board at the patch

Now one can nail a board to the spine at the patch, square to it, so that it touches the cloth. A place $(x,y,z)$ lies on the board if the way from the patch to this place is square to the pole:

$$2(x-2)+2(y-2)+(z-0.5)=0.$$

This is the tangent plane, known from Chapter 4 for the height of a hill. How well does it fit? Walk east along the orange thread. After a step of length $h$ on the ground the board is at the height $0.5-2h$ and the cloth at $0.5-2h-\frac12h^2$.

| Step $h$ | Board | Cloth | Gap $\frac12h^2$ | Gap divided by the step |
|---:|---:|---:|---:|---:|
| $1$ | $-1.5$ | $-2$ | $0.5$ | $0.5$ |
| $0.1$ | $0.3$ | $0.295$ | $0.005$ | $0.05$ |
| $0.01$ | $0.48$ | $0.47995$ | $0.00005$ | $0.005$ |

In the first line the rule is followed on beyond the edge of the tent, down into the ground. What counts is the last column: the gap becomes small even in comparison with the step. In every other direction it is like this too, for with a step $h$ to the east and $k$ to the north the gap is $\frac12(h^2+k^2)$. That is what we mean when we say that a small piece of the tent is almost flat.

![Figure 5. The orange thread and the board from the side. At half the step the gap is a quarter as large.](figs/05-en.svg)

## The nose

On the ball tent of the small children the two arrows are

$$\begin{aligned}\mathbf r_\varphi&=(2\cos\varphi\cos\theta,\ 2\cos\varphi\sin\theta,\ -2\sin\varphi),\\ \mathbf r_\theta&=(-2\sin\varphi\sin\theta,\ 2\sin\varphi\cos\theta,\ 0).\end{aligned}$$

The third number of the cross product is $4\cos\varphi\sin\varphi\,(\cos^2\theta+\sin^2\theta)=2\sin\varphi\cdot2\cos\varphi$, and $2\cos\varphi$ is the height of the place, seen from the middle of the ball. The other two numbers come out in the same way: each is $2\sin\varphi$ times the number of the place. So all spines point straight away from the middle, as on a chestnut. Only at the very top, where $\varphi=0$, and at the very bottom, where $\varphi=180°$, the recipe gives $(0,0,0)$, and that has no direction. Must the spine at the top be left out?

No, there is one that fits. At the top the twelve buttons of Monday sit on one point, one of the two threads stands still there, and a thread that stands still cannot be asked. But one can see that the cloth lies level at this place, so the upright pole fits. The same happens on a flat cloth if Nell pushes the threads together in the middle, so that the address $(u,v)$ goes to $(u^3,v,0)$. The arrow $\mathbf r_u=(3u^2,0,0)$ is zero for $u=0$, and there the recipe says nothing, although the cloth is as flat as a table.

The last one was the hat for the nose. Oliver took a spine, climbed up to the tip and did not know how to hold it. Four ways lead down from there, to the east, the west, the north and the south, with the velocities $(1,0,-1)$, $(-1,0,-1)$, $(0,1,-1)$, $(0,-1,-1)$. For a pole $(p,q,r)$ the first two ask for $p-r=0$ and $-p-r=0$. Add them: $r=0$, and then $p=0$. The other two give $q=0$. So no pole at all is left, whatever threads one draws.

That is also how one tells the two cases apart when the recipe gives $(0,0,0)$: one asks the ways over the cloth. At the top of the ball all ways set out level, and one pole suits them all. At the tip no pole does.

![Figure 6. On the ball there is a right spine everywhere, even at the top. At the tip of the hat four ways run down, two of them behind, and no pole is square to all four.](figs/06-en.svg)

He confessed it to the president. She looked up at the bare tip and was satisfied for the first time that day. "Naturally," she said. "No hedgehog has a spine on its nose."

## The road so far

![Figure 7. From the hairbrush to the nose.](figs/07-en.svg)

Inside the tent, Nell's pole now stands at the patch in the direction $(-2,-2,-1)$ and does not slip, because nothing in its push goes along the cloth. Before she left, she wrote the three lengths $1$, $2.45$ and $3$ into her pattern book, beside the three places. On Wednesday the cloth merchant comes with his bill. If one knows for each small piece how large it is, can one say how much cloth is in a whole tent?

## The mathematical secret

> **Cross product** of $\mathbf a,\mathbf b\in\mathbb R^3$: $\ \mathbf a\times\mathbf b=(a_2b_3-a_3b_2,\ a_3b_1-a_1b_3,\ a_1b_2-a_2b_1)$. It is square to $\mathbf a$ and to $\mathbf b$, its length is the area of the parallelogram with the sides $\mathbf a$ and $\mathbf b$, and $\mathbf b\times\mathbf a=-\mathbf a\times\mathbf b$. It is $\mathbf 0$ exactly when one of the arrows is a multiple of the other.
>
> **Normal vector** of the surface $\mathbf r$ with these threads: $\ \mathbf N=\mathbf r_u\times\mathbf r_v$. If $\mathbf N\ne\mathbf 0$, it is square to the velocity of every smooth curve on the surface through this place.
>
> **Tangent plane** at $\mathbf p=\mathbf r(u_0,v_0)$, if $\mathbf N\ne\mathbf 0$ there: all $\mathbf x$ with $\mathbf N\cdot(\mathbf x-\mathbf p)=0$.
>
> **Graph** of $f$: $\ \mathbf N=(-f_x,-f_y,1)$, never $\mathbf 0$.
>
> **Sphere** of radius $a$, with the threads $\varphi,\theta$: $\ \mathbf N=a\sin\varphi\;\mathbf r$, of length $a^2\sin\varphi$.

Read $\mathbf N\cdot(\mathbf x-\mathbf p)=0$ as "the way from $\mathbf p$ to $\mathbf x$ is square to the pole". The side to which $\mathbf a\times\mathbf b$ points is given by the right hand: if the fingers curl from $\mathbf a$ to $\mathbf b$, the thumb shows it. We take this last rule on trust; for $(1,0,0)$ and $(0,1,0)$ one can check it, for the recipe gives $(0,0,1)$. Books call a surface **regular** if $\mathbf N\ne\mathbf 0$ and no place has two addresses, both inside the edge of $D$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Square to two threads | Oliver's second try | Be square to every way over the cloth |
| Cross product | The recipe for a hundred spines | Find the pole without equations |
| Length of the pole | The board laid flat | Know the size of a small piece |
| Tangent plane | A board nailed to the spine | Replace bent cloth by flat, near one place |
| $\mathbf N=\mathbf 0$ at the top of the ball | A thread that stands still | Know that the threads are to blame |
| No pole at the tip | The nose of the hedgehog | Know that the cloth is to blame |

## Think about it

1. A roof has the height $u^2-v^2$. Which pole stands on it at $(1,1)$, and how long is it?
2. What is the pole of the round wall $(2\cos\theta,\ 2\sin\theta,\ s)$? Does it point into the room or out of it?
3. Why does the pole $(-f_x,-f_y,1)$ of a roof never become shorter than $1$? What does this say about cloth and ground?

::: {.answers}
**Answers.** 1. The slopes are $2u=2$ and $-2v=-2$, so the pole is $(-2,2,1)$. Its length is $\sqrt{4+4+1}=3$. 2. The arrows are $(-2\sin\theta,\ 2\cos\theta,\ 0)$ and $(0,0,1)$, and the recipe gives $(2\cos\theta,\ 2\sin\theta,\ 0)$. It points straight away from the mast, so out of the room. In the other order of the threads it would point in. 3. Its length is $\sqrt{f_x^2+f_y^2+1}$, and a sum of squares takes nothing away from the $1$. So a small piece of roof is at least as large as the ground under it, and it is equally large only where the roof lies level.
:::

## History notes

**A book that the author did not write.** Josiah Willard Gibbs of Yale built a small system of recipes for arrows in space. For his own students he had notes printed, in 1881 and in 1884. He used ideas of Grassmann, and the result was much easier to apply to physics than the system of Hamilton. Gibbs tried his recipes on a comet that had been seen in 1880. They found its path from three observations, with less reckoning than the method of Gauss. But a proper book appeared only in 1901, and a student, E. B. Wilson, had prepared it from the teaching of Gibbs. There the cross stands between two arrows, as it does in the tale.

*Source: J. J. O'Connor and E. F. Robertson, "Josiah Willard Gibbs", and "Earliest Uses of Symbols of Operation", MacTutor History of Mathematics.*
