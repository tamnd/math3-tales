---
title: Which Side Is Out?
form: 2
quote: "The label said OUT. So I went out. Now I am in the cupboard."
by: "A guest of the feast"
---

Three hundred labels came on Friday, and on every one of them stood the word OUT.

Nell had ordered them because of the night before. Alice had sat in the big round tent with a candle and Oliver in front of it with another one, and both had written down how much wind came through the cloth on the west side. Alice wrote $+36$ cubic metres in each second, because that much came to her. Oliver wrote $-36$, because that much went away from him. They had measured the same wind in the same cloth, and the paper was no help. Both had forgotten to say which way they counted.

![Figure 1. The same wind through the same cloth. Inside it is a gain, outside it is a loss.](figs/01-en.svg)

So now every piece of cloth gets a label on one of its sides, and the pole stands on the side with the label. What goes through in the direction of the pole counts as plus, what goes against it counts as minus. On a tent, as on any skin that has an inside, one puts the label outside. Then Oliver is right with his minus, and Alice is right as well as soon as she writes beside it: counted inward.

## A net in the wind

How does one get to such a number? Start with something flat. Nell held a net of one square metre into a wind that blows straight to the east with $2$ metres per second. The wind has an arrow at each place, so it is a vector field as in Chapter 12, and here the arrow is $(2,0,0)$ everywhere.

If the net stands square to the wind, then in one second a block of air goes through it that is $2$ metres long, so $2$ cubic metres. If she turns the net, less goes through, and if she holds it along the wind, nothing at all. In one second the air that passes fills a slanted box. Its floor is the net and its long edges are the arrow of the wind. Such a box has the volume floor times height, and the height is measured along the pole of the net, and not along the wind.

![Figure 2. The air that goes through the net in one second, seen from the side. The box is equally long in both pictures, but the slanted one is lower over its net.](figs/02-en.svg)

Let $\mathbf n$ be the pole of the net with the length $1$ and $\mathbf F$ the arrow of the wind. Then this height is the dot product $\mathbf F\cdot\mathbf n$, the part of the wind that goes along the pole (Chapter 1). Nell tried six positions, with poles whose length one can check by hand, because $0.8^2+0.6^2=1$:

| Pole $\mathbf n$ of the net | $\mathbf F\cdot\mathbf n$ | Through one square metre, in m³ per second |
|---|---|---:|
| $(1,0,0)$, along the wind | $2\cdot1$ | $2$ |
| $(0.8,0,0.6)$ | $2\cdot0.8$ | $1.6$ |
| $(0.6,0,0.8)$ | $2\cdot0.6$ | $1.2$ |
| $(0,0,1)$, upright | $2\cdot0$ | $0$ |
| $(-0.6,0,0.8)$ | $2\cdot(-0.6)$ | $-1.2$ |
| $(-1,0,0)$, against the wind | $2\cdot(-1)$ | $-2$ |

The first line and the last are the same net. Only the label sits on the other side, and so only the sign is different.

What goes through is called the **flux**, from the Latin word for flowing. One uses the word also where nothing flows, for example for light or for the force of a magnet.

## Rain on the tent

A tent is not flat. So one does what one has done all week: cut it into small boards, take for each board $\mathbf F\cdot\mathbf n$ times its area, and add. As a formula this is the surface integral of $\mathbf F\cdot\mathbf n$, and one writes

$$\iint_S\mathbf F\cdot d\mathbf S=\iint_S\mathbf F\cdot\mathbf n\,dS.$$

In the calculation something pleasant happens. The long pole $\mathbf N=\mathbf r_u\times\mathbf r_v$ has the direction of $\mathbf n$, and its length is just the factor between ground and cloth. So $\mathbf n\,dS$ is $\mathbf N\,du\,dv$, without any root. One takes the pole as it is.

They tried it with rain. Let it fall straight down, one litre on each square metre of ground in a minute, so $\mathbf F=(0,0,-1)$. This arrow does not tell how fast the drops are. It points where the rain goes, and its length says how many litres go in a minute through one square metre held square to the rain. On the round tent the pole is $(u,v,1)$, and $\mathbf F\cdot\mathbf N=-1$, at every place. Then the sum is minus the area of the ground, $-9\pi\approx-28.27$ litres in a minute. The minus says that the rain goes against the poles, from outside to inside. The tent has $64.1$ square metres of cloth and gets no more rain than the flat circle on which it stands. The three rings from Wednesday show how this comes about. Here only the litres are counted, without the minus:

| Ring | Cloth, in m² | Rain on one m² of cloth | Rain on the ring |
|---|---:|---:|---:|
| $0$ to $1$ | $3.51$ | $0.89$ | $3.14$ |
| $1$ to $2$ | $16.99$ | $0.55$ | $9.42$ |
| $2$ to $3$ | $42.29$ | $0.37$ | $15.71$ |

The third column is $1$ divided by the length of the pole. The steeper the cloth, the more there is of it, and the less rain each square metre gets. Both effects cancel exactly, and what remains is the shadow that the tent would throw if the sun stood straight above it.

![Figure 3. Rain on the tent, cut through the middle. Between two grey lines the same rain falls everywhere. Near the top it meets 0.52 metres of cloth, near the edge 1.46 metres.](figs/03-en.svg)

The same holds for the wind of last night. It blew to the east with $2$ metres per second. Its shadow is the tent seen from the west, a shape under an arch, $6$ metres wide and $4.5$ metres high, with the area $\frac23\cdot6\cdot4.5=18$ square metres. The factor $\frac23$ comes from the integral of $4.5-\frac12y^2$. So $2\cdot18=36$ cubic metres go in through the western half, and if the cloth does not hold the wind up, $36$ go out through the eastern half. Through the ground goes nothing, because the wind blows along it. With all labels outside this makes $-36+36=0$: the air in the tent does not become more or less.

::: {.verse}
**Two Candles**

| The wind came in, the wind went out,
| Two candles saw it go.
| "It comes!" the one began to shout.
| The other one said: "No."
|
| They quarrelled till the night was done,
| And both of them were right.
| But neither told the other one
| Which way was plus that night.
:::

## The box and the ball

With the wind of last night the flux through the closed tent was $0$. With the rain it was not, but there we had left out the ground, and a tent without a floor is not closed. Is the flux through a closed skin always $0$? Nell took a box with edges of one metre, one corner at $(0,0,0)$ and the opposite one at $(1,1,1)$, and thought of a wind that grows stronger away from the corner: at the place $(x,y,z)$ it is $(x,y,z)$. All six labels are outside.

| Face | Pole outward | $\mathbf F\cdot\mathbf n$ on this face | Flux |
|---|---|---:|---:|
| $x=1$ | $(1,0,0)$ | $x=1$ | $1$ |
| $x=0$ | $(-1,0,0)$ | $-x=0$ | $0$ |
| $y=1$ and $y=0$ | $(0,1,0)$, $(0,-1,0)$ | $1$ and $0$ | $1$ and $0$ |
| $z=1$ and $z=0$ | $(0,0,1)$, $(0,0,-1)$ | $1$ and $0$ | $1$ and $0$ |

![Figure 4. The box pulled apart a little. The three orange faces let 1 out each. The three blue ones meet at the corner (0, 0, 0), which is marked with a dot on each of them, and nothing goes through them.](figs/04-en.svg)

Together that is $3$. So in each second three cubic metres more go out than come in, and somewhere in the box new air must appear. With the ball of radius $a$ around $(0,0,0)$ the calculation is even shorter. There the wind points straight outward, along the pole, and has the length $a$ everywhere on the skin. So the flux is $a$ times the area, $a\cdot4\pi a^2=4\pi a^3$. That is three times the volume of the ball, $\frac43\pi a^3$, and for the box we got three times the volume too. Alice put a question mark beside it. The answer is a great theorem and stands in Chapter 15.

## The sash

In the evening Nell sewed a sash for Professor Abel, who was to open the feast. She took a long band, laid it round in a circle and sewed the ends together. It was late, and the band had turned over once by half. She did not notice it. Then Oliver had to put the labels on, one every hand's breadth, each on the same side as the one before.

He came round the circle, and the last label sat behind the first one, on the back of the same piece of cloth.

![Figure 5. Left a sash without a twist: all labels stay on one side. Right Nell's sash. Follow the poles from the blue one at u = 0 all the way round, and the last, orange one at u = 2π stands at the same place on the other side. Dashed poles are behind the cloth.](figs/05-en.svg)

He had not made a mistake. Let the middle line be a circle of radius $2$ and the sash one unit wide. While one goes round by the angle $u$, the sash turns over by $u/2$. So at the distance $v$ from the middle line, with $v$ from $-\frac12$ to $\frac12$, one is at the place

$$\mathbf r(u,v)=\Bigl(\bigl(2+v\cos\tfrac u2\bigr)\cos u,\ \bigl(2+v\cos\tfrac u2\bigr)\sin u,\ v\sin\tfrac u2\Bigr).$$

On the middle line, where $v=0$, the two arrows at the start $u=0$ are $\mathbf r_u=(0,2,0)$ and $\mathbf r_v=(1,0,0)$. Multiplied crosswise they give $(0,0,-2)$, and the pole of length $1$ is $(0,0,-1)$. The other lines are found in the same way:

| Angle $u$ on the way round | Pole |
|---|---|
| $0$ | $(0,0,-1)$, straight down |
| a quarter, $\pi/2$ | about $(0,0.71,-0.71)$ |
| a half, $\pi$ | $(-1,0,0)$, level |
| three quarters, $3\pi/2$ | about $(0,-0.71,0.71)$ |
| once round, $2\pi$ | $(0,0,1)$, straight up |

From line to line the pole only leans a little further and never jumps. But the first line and the last belong to the same place. Could one put the labels differently? At each place there are only two sides, and a neighbour has to sit on the same side as his neighbour. So the first label decides all others, and both choices for the first one end in the same trouble.

A choice of sides without a jump, with one pole of length $1$ at each place, is called an **orientation**. The word comes from the way one once turned maps and churches to the east, the Orient. Tents, balls and tyres have one, in fact two, because one can turn all labels over at the same time. With a box one has to say a little more, since at its edges the pole does jump, from one face to the next. There each face gets its own choice, and the choices must fit: all labels outside, or all labels inside. The twisted sash, which mathematicians call the **Möbius band**, has no orientation. On a small piece of it one can tell two sides apart, but not on the whole, and so the flux through the whole sash has no meaning.

## The road so far

![Figure 6. From three hundred labels to a sash on which they do not help.](figs/06-en.svg)

Professor Abel put the sash on and was delighted. He had worn clothes inside out before, he said, but never a thing that could not be worn inside out.

Late at night a second tailor arrived, with his own book under his arm. He had measured the same round tent and laid quite different threads on it. Hardly any of his poles was as long as ours. Are our $64.1$ square metres worth anything then, and our litres of rain?

## The mathematical secret

> **Orientation.** An orientation of a surface gives each place a unit normal $\mathbf n$ that changes without a jump. With $\mathbf n$ also $-\mathbf n$ is an orientation. For a closed skin we take the one that points outward. If a closed skin has edges, like a box, each smooth piece gets its own $\mathbf n$, and all of them point outward.
>
> **Flux.** If $\mathbf F$ is a continuous vector field and $\mathbf r$ on $D$ a regular surface whose poles $\mathbf r_u\times\mathbf r_v$ stand on the chosen side, then
>
> $$\iint_S\mathbf F\cdot d\mathbf S=\iint_S\mathbf F\cdot\mathbf n\,dS=\iint_D\mathbf F(\mathbf r)\cdot(\mathbf r_u\times\mathbf r_v)\,du\,dv.$$
>
> With $-\mathbf n$ it changes its sign. Several pieces whose sides fit together: add.
>
> **Graph** $z=f(x,y)$, poles upward, $\mathbf F=(P,Q,R)$: $\ \iint_D(-Pf_x-Qf_y+R)\,dx\,dy$.
>
> **Möbius band.** It has no orientation, so no flux through it is defined.

A unit normal is a pole of length $1$. The arrow $d\mathbf S$ is the small piece of cloth together with its pole. $P$, $Q$ and $R$ are the three numbers of the field at the place on the surface. That a smooth closed skin in space always has an inside and an outside is true, but the proof is hard, and we take it on trust.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Label | OUT on one side of the cloth | Fix the sign before counting |
| $\mathbf F\cdot\mathbf n$ | A slanted box of air over a net | What goes through one square metre |
| Flux | Rain on the tent, as much as on its shadow | Wind, water, light through a skin |
| Closed skin | The box that lets out 3 | More goes out than comes in |
| Möbius band | The last label behind the first | A surface with only one side |

## Think about it

1. A roof has the height $f(x,y)=x$ over the square with $0\le x\le1$ and $0\le y\le1$, with the label on top. A wind $(1,0,0)$ blows. Find the flux and explain its sign.
2. The round tent gets a flat floor of cloth, so that it is closed. All labels are outside. What is the flux of the rain $(0,0,-1)$ through the whole?
3. Somebody cuts Nell's twisted sash across at one place and does not sew it together again. Does it have an orientation now?

::: {.answers}
**Answers.** 1. The pole is $(-f_x,-f_y,1)=(-1,0,1)$, and with the wind it gives $-1$ at every place. The ground has the area $1$, so the flux is $-1$. The roof rises towards the east, so the wind from the west meets its upper side and goes through from the label to the back. That counts as minus. 2. Through the tent $-9\pi$. On the floor the label is below, the pole is $(0,0,-1)$, and $\mathbf F\cdot\mathbf n=1$, so $+9\pi$. Together $0$: what comes in above goes out below. 3. Yes. Without the seam the sash is a band that one can lay flat, and then all labels can sit on top. Only the seam asks for the impossible.
:::

## History notes

**Two men and one band.** The band with the half twist is called after August Ferdinand Möbius. He discovered it in 1858 while he worked on a question of the Academy of Sciences in Paris about bodies with flat faces. The memoir in which he described surfaces with one side was found only after his death. But in the same year, 1858, Johann Benedict Listing discovered the band too, and neither knew of the other. Listing was the first to print it, and today's historians say that by any measure the first place belongs to him. The name stayed with Möbius.

*Source: J. J. O'Connor and E. F. Robertson, "August Ferdinand Möbius" and "Johann Benedict Listing", MacTutor History of Mathematics.*
