---
title: The Zigzag and the Straight Path
form: 2
quote: "I am not lost. I am merely longer."
by: "The zigzag path, to a gentleman with a map"
---

The second porter's bill had to be unfolded twice.

Professor Abel reads better high up, so he had sent two trunks of books from the hollow to the summit. For such work the hut in the mountains has an old rule: a penny for each metre up, and a penny back for each metre down, because on the way down the trunk pulls the porter along. The first porter had gone straight across the slope, and he asked for 800 pennies. The second had seen the east pass, the hut and the west pass on his way. His bill had six lines, and a seventh for the view.

He was sure that he had earned far more. Eight kilometres he had walked, and the other man not quite three.

The reader of the wind vanes was sent for, because she owns a ledger. She did not look at the bills. She asked for the map.

Does a longer way bring more metres?

## The arrows of a hill

On the map of the hut $x$ counts the kilometres to the east and $y$ those to the north. The reader had never been here, and nobody told her a single height. But at each place the map has an arrow. Chapter 4 drew such arrows on a slope and called them gradients: each one points to where it goes up most steeply, and its length says how many metres one gains there for a kilometre. On this map the arrow at $(x,y)$ is

$$\left(300(1-x^2),\ 300(1-y^2)\right).$$

At the hut it is $(300,300)$. In the hollow $(-1,-1)$ and at the summit $(1,1)$ it is $(0,0)$, for there the ground is level.

The reader treated the arrows as a wind. This wind pushes nobody. But the part of it along a short step, times the step, is the height that one gains on the step. A step across the arrow goes along a contour line and gains nothing. So her ledger works here as it does at home, and it notes metres.

![Figure 1. The map of the hut with its arrows, drawn small, each with its middle at its place. The straight way is orange, the way with six legs is black.](figs/01-en.svg)

The first leg of the long way goes two kilometres east, from the hollow to the east pass $(1,-1)$. Oliver wanted to strike it out at once. At the hollow the arrow is zero and at the pass it is zero, so what should it bring?

But between the two ends the arrow is not zero. In the middle it is 300 long and points exactly along the way. On this leg $y=-1$, and the whole arrow is $300(1-x^2)$ to the east. The sum of 12.2 is

$$\int_{-1}^1300(1-x^2)\,dx=300\left(2-\tfrac23\right)=400.$$

![Figure 2. The first leg. The arrow is zero at both ends, and the area between them is 400 metres.](figs/02-en.svg)

The other legs go the same way. If a leg runs west, it goes against the arrows, and the number gets a minus. When the reader had finished, Alice took the table of heights from the wall of the hut and wrote it beside her numbers.

| Leg | From the arrows | Height at its end |
|---|---:|---:|
| start in the hollow $(-1,-1)$ | | 800 |
| 1. east to the pass $(1,-1)$ | $+400$ | 1200 |
| 2. north to $(1,0)$ | $+200$ | 1400 |
| 3. west to the hut $(0,0)$ | $-200$ | 1200 |
| 4. north to $(0,1)$ | $+200$ | 1400 |
| 5. west to the other pass $(-1,1)$ | $-200$ | 1200 |
| 6. east to the summit $(1,1)$ | $+400$ | 1600 |
| together | $+800$ | |

Now the straight way: $\mathbf r(t)=(t,t)$ with $t$ from $-1$ to $1$, and the velocity is $(1,1)$. The product is $300(1-t^2)+300(1-t^2)$, and

$$\int_{-1}^1600(1-t^2)\,dt=600\left(2-\tfrac23\right)=800.$$

Eight hundred pennies for each of them. The second porter had climbed 1200 metres in all, which makes 1200 pennies. But he had also come down 400 metres, and for these he had to give back 400. That leaves 800.

![Figure 3. The heights along both ways. They begin at 800 and end at 1600 metres. What the long way climbs too much, it loses again.](figs/03-en.svg)

::: {.verse}
**The Bill**

| The porter wrote: I went by far
|     The longer way of two.
| I know where both the passes are,
|     I stopped to see the view.
|
| The ledger asked him where he stood
|     And where his way began.
| And then it paid, as ledgers should,
|     The same to either man.
:::

## Only two heights are left

Is that luck, or must it be so on every way? Under the table of heights stood the formula of the man who had measured the mountain:

$$h(x,y)=1200+300\left(x-\tfrac{x^3}3\right)+300\left(y-\tfrac{y^3}3\right).$$

Its slopes to the east and to the north are just the two numbers of the arrow. Now look at one short step. At the hut somebody goes 10 metres east and 20 metres north, the step $(0.01,0.02)$ in kilometres. The arrow gives $300\cdot0.01+300\cdot0.02=9$ metres. The formula gives the height 1208.9991 there, and the gain is 8.9991. So on a short step the arrow tells the difference of two heights, with a tiny mistake.

Now add many steps. The first brings the second height minus the first. The next brings the third minus the second, and so the second height comes once with plus and once with minus, and it cancels. In the same way every height on the way cancels, except the last one and the first one. On the long way:

$$(1200-800)+(1400-1200)+\dots+(1600-1200)=1600-800.$$

The tiny mistakes disappear if one works with velocities. Write $h$ for the height and $\nabla h$ for its arrow, the **gradient**, read "nabla h". Somebody walks the path $\mathbf r(t)$, and his height at the time $t$ is $h(\mathbf r(t))$. The chain rule of Chapter 5 says how fast it grows: $\nabla h(\mathbf r(t))\cdot\mathbf r'(t)$. This is exactly the product that the reader adds. She adds a speed of climbing over the whole time, and by the fundamental theorem of calculus in N1 that is the height at the end minus the height at the start:

$$\int\nabla h\cdot d\mathbf r=h(B)-h(A).$$

Here $A$ is the start and $B$ is the end. This is the **fundamental theorem for line integrals**, also called the gradient theorem. We used only that the height is there all along the way and that its slopes have no jumps. Corners in the path do no harm, because one does each smooth piece for itself, and at a corner the heights cancel again.

If the walk ends where it began, both heights are the same and the sum is 0. At the summit the professor noticed that his spectacles were still in the hollow. The second porter went down for them on one new way and came up on another, and his bill for this was a clean sheet.

## To find the hill behind a wind

The next question came from the reader. At home she has pages full of winds and no heights. If a wind is the arrow of a hill, how does one find the hill?

She had brought a page with the wind $(2xy,\ x^2+3y^2)$. If there is a hill $f$ behind it, its height at $(x,y)$ is the sum along any way from $(0,0)$, for we can begin with the height 0. So let us take an easy way. First east along the axis: there $y=0$, the push to the east is $2xy=0$, and nothing is gained. Then north: $x$ stays as it is, $y$ grows, and the push to the north is $x^2+3y^2$. Its integral from 0 to $y$ is

$$f(x,y)=x^2y+y^3.$$

![Figure 4. An easy way to the place (x, y): first east, where the wind blows only across, then north.](figs/04-en.svg)

One must still test it, since up to now there was an "if" in it. The slope of $f$ to the east is $2xy$, and the slope to the north is $x^2+3y^2$. Both are right, so the hill is real. A hill that is ten metres higher everywhere has the same arrows, so the wind tells the height only up to a constant. For differences this does not matter.

A function $f$ with $\nabla f=F$ is called a **potential** of the wind $F$.

Oliver had meanwhile begun with a hard one on the same page: the path $(\cos t,t^2)$ for $t$ from 0 to $\pi$. He had to integrate $-2t^2\cos t\sin t+2t(\cos^2t+3t^4)$, and his pencil was already half as long as before. Alice looked at the two ends. The path starts at $(1,0)$, where $f=0$, and stops at $(-1,\pi^2)$.

| Place | $x^2y$ | $y^3$ | Height $f$ |
|---|---:|---:|---:|
| start $(1,0)$ | 0 | 0 | 0 |
| end $(-1,\pi^2)$ | $\pi^2$ | $\pi^6$ | $\pi^2+\pi^6$ |

So the sum is $\pi^2+\pi^6$, about 971.3. Oliver put down what was left of the pencil.

Not every wind has such a hill. In 12.2 the wind $(y^2,x)$ gave $\frac56$ on one way to the vane and $\frac{13}{15}$ on another. With a hill both would be the same difference of heights. So nobody needs to look for a hill there.

## The trunk and the sledge

The weight of a trunk is a force of this kind. It points straight down and is the same everywhere. A trunk of 10 kilograms weighs $10\cdot9.81=98.1$ newton. Whoever lifts it from the hollow to the summit does, against its weight, the work $98.1\cdot800=78\,480$ joule, whether he goes over the passes or straight up. Physicists call this the gain of potential energy, and they can calculate it from two heights without knowing the way.

Now put the trunk on a sledge and pull it over flat snow. The friction is, say, 50 newton, and it points against each step, wherever one goes. On 8 kilometres it takes $50\cdot8000=400\,000$ joule. On the straight way of 2.83 kilometres it takes about 141 000. And whoever returns does not get it back but pays again. So friction has no potential. It is not even an arrow for each place, since it turns round when the walker turns round.

![Figure 5. Left: lifting, the work depends on two heights. Right: pulling on flat snow, the work grows with each metre of the way.](figs/05-en.svg)

The second porter listened to this with great interest. He asked whether the rule of the hut could be changed to sledges.

## The road so far

![Figure 6. From the first leg to the two ends.](figs/06-en.svg)

The professor paid both bills, 800 pennies each. For the seventh line he paid nothing. But he let himself be shown the view, and it took until evening.

::: {.verse}
**The Heights Between**

| Each height between came up two times,
|     A gain and then a cost.
| Whoever walks, whoever climbs,
|     Finds all of them are lost.
|
| So never ask how far he went,
|     Nor by which way he came.
| Two heights decide each penny spent,
|     On every path the same.
:::

So there are winds that forget the path, and they come from hills. The reader turned the pages of her book. Which of the winds in it have a hill behind them, and how can one see it without trying every way?

## The mathematical secret

> **Potential.** Let $F$ be a continuous vector field on an open set $U\subset\mathbb R^n$. A function $f$ with continuous partial derivatives on $U$ and $\nabla f=F$ is called a potential of $F$.
>
> **Theorem.** If $f$ has continuous partial derivatives on $U$ and $\mathbf r:[a,b]\to U$ is a piecewise smooth path from $A$ to $B$, then $\int\nabla f\cdot d\mathbf r=f(B)-f(A)$. For a closed path the value is 0.
>
> **Reason.** On each smooth piece $\frac{d}{dt}f(\mathbf r(t))=\nabla f(\mathbf r(t))\cdot\mathbf r'(t)$ by the chain rule. By the fundamental theorem of calculus the piece from $t_0$ to $t_1$ gives $f(\mathbf r(t_1))-f(\mathbf r(t_0))$. In the sum over all pieces the values at the corners cancel.

The sign $U\subset\mathbb R^n$ says that $U$ is a part of the space with $n$ numbers for each place, and open means that round each of its places there is some room in $U$. The whole path must lie in $U$, where the potential lives. In physics one often takes $-f$ and calls it the potential energy, so that a force points to where the energy falls.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Arrow times step is a gain of height | 10 metres east, 20 north, 9 up | Add a hill like a wind |
| $\int\nabla h\cdot d\mathbf r=h(B)-h(A)$ | Two porters, 800 pennies each | Replace an integral by two heights |
| Closed path, sum 0 | The forgotten spectacles | See at once what a round trip brings |
| Potential | First east, then north | Find the hill from its wind |
| Up to a constant | A hill ten metres higher | Choose the height 0 where it is convenient |
| Friction has no potential | The sledge on flat snow | Know where the theorem does not help |

## Think about it

1. In the wind $(y,x)$ somebody goes from $(1,2)$ to $(3,4)$ on a path with many bends. What does he get?
2. On the map of the hut somebody goes from the hut to the summit, then to the pass $(1,-1)$, then back to the hut. What are the three sums, and what is the total?
3. For which number $c$ can the wind $(x^2+cy,\ x)$ have a hill?

::: {.answers}
**Answers.** 1. The hill is $f=xy$, for its slopes are $y$ and $x$. So he gets $3\cdot4-1\cdot2=10$. 2. The heights are 1200, 1600, 1200 and 1200, so the sums are $+400$, $-400$ and $0$, together 0. 3. The slope to the north is $x$, so the height is $xy$ plus something that depends only on $x$. Its slope to the east is $y$ plus something without $y$. So $c$ must be 1, and $f=\frac{x^3}3+xy$ is a hill.
:::

## History notes

**A nail in the wall.** In his "Two New Sciences" Galileo lets a lead bullet hang on a thread, four to six feet long, in front of a wall. One lifts it to the height of a line on the wall and lets it go. It swings through and rises on the other side to the same line, except for a little that the air and the thread take away. Then Galileo drives a nail into the wall, so that the thread catches on it half way. The bullet must now climb on a much narrower arc. And again it stops exactly at the line, wherever the nail is, as long as it does not sit too low. The thread pulls at the bullet too, but always square to the way, so it gives nothing. What is left is the weight, and for the weight only the two heights matter. That is our theorem, drawn on a wall before there was an integral.

*Source: Galileo Galilei, "Dialogues Concerning Two New Sciences", translated by H. Crew and A. de Salvio, 1914, Third Day.*
