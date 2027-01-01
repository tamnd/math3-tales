---
title: Two Doors in the Attic
form: 2
quote: "Your parcel was delivered to a corridor. We regret that you live behind a door."
by: "The post office of the Dark Works, reply to complaint number 31"
---

The parcel that was addressed to nobody in particular was put down in the corridor, for where else should it go? The corridor runs along the back of the attic, and it has two doors. On one of them hangs a brass $2$, on the other a brass $3$. The postman is a man of principle. He takes a parcel to a door if the parcel belongs behind that door. If it does not, he puts it on the floor, makes a cross in his book, and calls it delivered.

By now one could hardly get through. Edmund had written thirty-one letters of complaint to the post office, and each reply had come as a parcel, which was also lying there. How do you clear a corridor in which almost nothing belongs to either door?

![Figure 1. The corridor. The first two parcels have found their doors, and the others lie where the post has delivered them.](figs/01-en.svg)

## What lies behind the doors

The doors belong to a machine with three dials and the plate

$$P=\begin{pmatrix}1&1&1\\-1&3&1\\0&0&3\end{pmatrix}.$$

A parcel is a push on this machine, so it has three numbers. Behind door $2$ lies what vanishes when one takes the doubling away again and again. Behind door $3$ it is the same with the threefold stretching. These are the two generalized eigenspaces of tale 6.1, $G_2$ and $G_3$. To see how large they are, one must weigh:

$$P-2I=\begin{pmatrix}-1&1&1\\-1&1&1\\0&0&1\end{pmatrix},\qquad(P-2I)^2=\begin{pmatrix}0&0&1\\0&0&1\\0&0&1\end{pmatrix}.$$

After the first weighing $(x,y,z)$ has become $(y-x+z,\ y-x+z,\ z)$. That is $0$ for $z=0$ and $x=y$, on the line of $(1,1,0)$. After the second one, $(z,z,z)$ is left, and that is $0$ as soon as $z=0$. So $G_2$ is a whole plane, all pushes whose third number is $0$. A third weighing changes nothing any more, because $(z,z,z)$ stays $(z,z,z)$.

Behind door $3$ there is less. $P-3I$ makes $(-2x+y+z,\ -x+z,\ 0)$ out of $(x,y,z)$. For this to be $0$ one needs $z=x$ and then $y=x$. That is the line of $(1,1,1)$.

![Figure 2. The room behind door 2, seen from above: all pushes with the third number 0. The blue line keeps its direction. The arrow (0, 1, 0) needs two weighings: first it falls onto the line, then it is gone.](figs/02-en.svg)

| Parcel | Third number is 0? | All three equal? | Where the postman puts it |
|---|---|---|---|
| $(1,1,0)$ | yes | no | door 2 |
| $(2,2,2)$ | no | yes | door 3 |
| $(1,2,1)$ | no | no | on the floor |
| $(4,7,3)$ | no | no | on the floor |

A parcel that somebody packs without thinking of the doors will nearly always end up on the floor.

## Oliver looks for a third door

Oliver had an explanation. On each door he counted only the arrows that keep their direction, and that made two lines, the line of $(1,1,0)$ and the line of $(1,1,1)$. Two lines can span a plane at most. The space has three dimensions, so one line is missing, so there must be a third door. He knocked along the wall until it sounded hollow, and there was in fact a door behind the paper. It led to a broom cupboard.

The third direction was behind door $2$ all the time. It is $(0,1,0)$, and it does not keep its direction, so Oliver had not counted it. But it needs only one weighing more than the others. If one counts everything that vanishes sooner or later, the two rooms have $2+1=3$ dimensions, and nothing is missing.

This does not yet clear the corridor, for $(1,2,1)$ still belongs to neither door. Alice sat down beside it and looked at the string. The postman may deliver only whole parcels. But who says that a parcel must stay whole?

$$(1,2,1)=(0,1,0)+(1,1,1)$$

The first part goes behind door $2$, the second behind door $3$. And it works for each parcel on the floor. The part for door $3$ must have three equal numbers, and the third number must be the third number of the parcel, because the other part has a $0$ there. So there is no choice at all:

$$(x,y,z)=\underbrace{(x-z,\ y-z,\ 0)}_{\text{door }2}+\underbrace{(z,z,z)}_{\text{door }3}$$

![Figure 3. Three parcels and their two parts. In the part for door 2 the last number is 0, and in the part for door 3 all numbers are equal.](figs/03-en.svg)

When each vector of a space $V$ is a sum of one vector from each room, and in only one way, one says that $V$ is the **direct sum** of the rooms, and one writes $V=G_2\oplus G_3$. (A2, Chapter 1, has the sign for the first time.) So this is the **generalized eigenspace decomposition**: the rooms $G_\lambda$ of all eigenvalues together fill the space, and nothing is counted twice.

::: {.verse}
**Complaint Number 32**

| The parcels lie about the floor,
| For none of them has found its door.
| "Too tall for Two, too long for Three!"
| The postman writes, and leaves them be.
|
| Then Alice cuts the string right through:
| One part for Three, one part for Two.
| The corridor is bare by four,
| And every part behind its door.
:::

## The knife is made of the plate

Is this luck? In this example one could see the cut in the numbers. Alice wanted to know if a machine itself can make it. She looked again at the second weighing. It had left $(z,z,z)$ of the parcel, and that is exactly the part for door $3$! The square $(P-2I)^2$ is a knife. It throws the part for door $2$ away and leaves the other one as it was.

That it leaves the other part exactly as it was is indeed luck. $P$ triples this part, so $P-2I$ multiplies it by $3-2=1$. With a $7$ on the door it would be $7-2=5$, and the square would give $25$ times the part. Then one divides by $25$.

That one can always cut comes from a small sum with recipes. A recipe is what the handbook calls a polynomial, and A2, Chapter 5, puts a machine in the place of its letter $t$. Divide $(t-2)^2=t^2-4t+4$ by $t-3$. It goes $t-1$ times, for $(t-1)(t-3)=t^2-4t+3$, and the remainder is $1$:

$$(t-2)^2-(t-1)(t-3)=1.$$

If one puts the plate $P$ in for $t$, the $1$ becomes the plate $I$, which changes nothing. So for each push $v$

$$v=(P-2I)^2v\;-\;(P-I)(P-3I)v.$$

The **characteristic polynomial** of $P$ is $\chi=(t-2)^2(t-3)$, and by the theorem of Cayley and Hamilton (Chapter 5) it gives the zero plate if one puts $P$ in. (The sign $\chi$ is the Greek letter chi.) Weigh the first part, $(P-2I)^2v$, once for $3$. Now all factors of $\chi$ have been used on $v$, so the result is $0$, and the first part belongs behind door $3$. Weigh the second part twice for $2$. Again all factors of $\chi$ have been used, so the second part belongs behind door $2$.

And why is there only one way to cut? Suppose that some push lay behind both doors. Weigh it for $2$ until just before it vanishes. What you hold then is doubled by the machine, and it still lies behind door $3$, because the machine never leaves this room. But $P-3I$ only turns a doubled push round, into its opposite, so this push never vanishes for $3$, and that contradicts door $3$. There is no such push, except the vector $0$. Now suppose that a parcel is cut in two ways, $a+b$ and $a'+b'$, with $a$, $a'$ for door $2$ and $b$, $b'$ for door $3$. Then $a-a'=b'-b$ lies behind both doors, so it is $0$, and the two cuts are the same.

For more doors the sum of recipes that gives $1$ is longer. That there always is one when the recipes have no common factor is shown in Chapter 5, and here we take it on trust.

## What the doors tell about the machine

Alice now chose arrows that suit the rooms: $(1,1,0)$ and $(0,1,0)$ from behind door $2$, $(1,1,1)$ from behind door $3$. The machine makes $2(1,1,0)$ of the first, $(1,3,0)=(1,1,0)+2(0,1,0)$ of the second and $3(1,1,1)$ of the third. If one writes this into the columns, the plate looks like this:

![Figure 4. The machine with the plate P, written with the arrows of its rooms. Each room has its own block, and outside of the blocks there are only zeros.](figs/04-en.svg)

The first block speaks only about door $2$, the second only about door $3$. From such a plate one can read off three things that hold for all machines whose characteristic polynomial splits into factors like $(t-2)$.

| Question | Where the answer stands | Here, for 2 and for 3 |
|---|---|---|
| How large is the room $G_\lambda$? | how often $\lambda$ stands in $\chi=(t-2)^2(t-3)$ | 2 and 1 |
| How many directions in it are kept? | the first kernel, the eigenspace $E_\lambda$ | 1 and 1 |
| After how many weighings is the room empty? | the exponent in the shortest recipe $m$ | 2 and 1 |

The first line comes from the blocks. A room with two dimensions has a block with two rows and only one number $\lambda$, so it gives the factor $(t-\lambda)$ twice. In the same way each room gives one factor for each dimension, and $\chi$ is the product of all of them. The first two lines together say when Oliver would have been right. If in each room all directions are kept, $G_\lambda=E_\lambda$ for each $\lambda$, then the kept arrows alone fill the space, and the machine is **diagonalizable**. Here they do not, because of door $2$. The shortest recipe that gives the zero plate is called the minimal polynomial (Chapter 5). It must make $0$ of each room. In room $2$ the factor $t-3$ is no help, for we saw that $P-3I$ makes $0$ of no push there except $0$. So $t-2$ has to do it alone, and it must stand in $m$ as often as the room needs weighings. That is the third line. Here $m=(t-2)^2(t-3)$, just as long as $\chi$.

![Figure 5. How many dimensions of each room are gone after each weighing. The height at which a line stops is the size of the room, and the place at which it stops is the exponent in m.](figs/05-en.svg)

There is a house without any door. The quarter turn $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ has the characteristic polynomial $t^2+1$, and no real number makes this $0$. If one knows only the real numbers, one stands in a corridor with nothing but wallpaper. With the complex numbers there are two doors, $i$ and $-i$, each with one line behind it. Over the complex numbers each polynomial splits, so there the rooms always fill the space.

## Ten beats, sorted

Behind each door things are simple. Ten beats for the parcel $(1,2,1)$:

- Behind door $3$: $(1,1,1)$ is only tripled, ten times. That gives $3^{10}=59\,049$ in each place.
- Behind door $2$: $(0,1,0)$ is doubled at each beat and throws one $(1,1,0)$ on top. This is the rule of tale 6.1, so there are $2^{10}=1024$ of the one and $10\cdot2^9=5120$ of the other. That makes $(5120,\ 6144,\ 0)$.

Together it is $(64\,169,\ 65\,193,\ 59\,049)$.

![Figure 6. The two parts of the parcel (1, 2, 1) over ten beats, first number only. The scale goes up by factors of ten. At beat 0 the blue number is 0, and such a scale has no place for 0.](figs/06-en.svg)

At four o'clock the last parcel was behind its doors. The postman came up, saw the bare floor, and did not know where to put the post. Only Euclid, the cat, lay between the two doors, black and round and asleep. Nobody could say behind which door he belonged, and nobody had the courage to cut the string.

## The road so far

![Figure 7. The road so far.](figs/07-en.svg)

Behind door $2$, if one leaves the doubling out, there is a machine that does nothing but let things fall until they are gone. Such machines can be quite different from each other, even if they are equally large. Edmund has a catalogue of them. How many different ones are there with four steps, and how do you tell them apart if they all weigh the same?

## The mathematical secret

> **Direct sum.** $V=U\oplus W$ means: each $v\in V$ is $v=u+w$ with $u\in U$ and $w\in W$, and in only one way.
>
> **Generalized eigenspace decomposition.** Let $V$ have finite dimension, and let $\chi_T=(t-\lambda_1)^{a_1}\cdots(t-\lambda_k)^{a_k}$ with different $\lambda_1,\ldots,\lambda_k$ in the field $F$. Then $V=G_{\lambda_1}\oplus\cdots\oplus G_{\lambda_k}$. $T$ takes each $G_{\lambda_i}$ into itself, and $\dim G_{\lambda_i}=a_i$.
>
> **Two consequences.** $T$ is diagonalizable if and only if $G_{\lambda_i}=E_{\lambda_i}$ for each $i$. The exponent of $t-\lambda_i$ in $m_T$ is the number of weighings after which the kernels of $T-\lambda_iI$ stop growing.
>
> **Condition.** $\chi_T$ must split into factors $t-\lambda$ over $F$. Over the complex numbers it always does.

The sign $v\in V$ says that $v$ lies in $V$. $\dim$ is the dimension, $\chi_T$ is the characteristic polynomial and $m_T$ the minimal polynomial of $T$. $E_\lambda$ holds the eigenvectors for $\lambda$ and the vector $0$. The number $a_i$ is called the algebraic multiplicity of $\lambda_i$, and $\dim E_{\lambda_i}$ the geometric one.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Direct sum of rooms | Cut the string, and each part has a door | One studies a large machine room by room |
| Polynomials with the sum 1 | A knife made of the plate itself | The cut always works, not only for nice numbers |
| Size of $G_\lambda$ is the multiplicity in $\chi$ | The room has as many places as the factor has copies | One knows the size before one has weighed |
| $G_\lambda=E_\lambda$ for each $\lambda$ | No arrow in the baskets | The test for a diagonalizable machine |

## Think about it

1. The plate has the rows $1\ 1\ 0$, $0\ 1\ 0$ and $0\ 0\ 4$. Which rooms does it have, and how do you cut the push $(1,1,1)$?
2. The plate has the rows $2\ 0\ 1$, $0\ 2\ 1$ and $0\ 0\ 3$. Its characteristic polynomial is $(t-2)^2(t-3)$, as in the tale. Is this machine diagonalizable?
3. The generalized eigenspaces of a machine with five dials have the dimensions $2$ and $1$, and there are no other eigenvalues in the field. What do you conclude?

::: {.answers}
**Answers.**

1. For $1$: what is left of $(x,y,z)$ is $(y,0,3z)$, and then $(0,0,9z)$. So $G_1$ is the plane $z=0$. For $4$: $G_4$ is the line of $(0,0,1)$. The cut is $(1,1,1)=(1,1,0)+(0,0,1)$.
2. Yes. $(x,y,z)$ less the doubling is $(z,z,z)$, which is $0$ for $z=0$. So already the first weighing finds a whole plane of arrows that keep their direction, and $G_2=E_2$. The line of $(1,1,1)$ is behind door $3$. Together that is everything.
3. $2+1=3$, and this is less than $5$. So the characteristic polynomial does not split over this field. A factor of degree $2$ is left that has no root, as in the quarter turn.
:::

## History notes

**What to write on the door.** The number on a door is called an eigenvalue, but this word has had much company. In 1958 Paul Halmos wrote in a textbook that almost every combination of the adjectives proper, latent, characteristic, eigen and secular with the nouns root, number and value had been used for it, and he himself wrote "proper value". The strangest of these words is "secular". It comes from the astronomers: Laplace and Lagrange met such equations when they asked how the solar system behaves in the long run, over the ages. The post office of the Dark Works would have needed fifteen signs for each door.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (E)", MacTutor, University of St Andrews, with the quotation from P. R. Halmos, "Finite Dimensional Vector Spaces" (1958), p. 102.*
