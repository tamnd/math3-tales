---
title: A Knock That Wakes Everything
form: 2
quote: "Knock and it shall be opened unto you. Knock twice and I shall take the knocker off."
by: "The caretaker of a house with thin walls"
---

ONE KNOCK PER VISITOR, says a notice over the bench in the pattern store. The pattern maker put it up after a school class had been to see her. A knock sets the dials of a machine to some numbers, an arrow, and after that it is hands off: the machine beats, and one may only write down what the dials show. On the bench stood the machine that doubles its first dial and triples its second one at each beat. Oliver chose his place as one chooses a melon, with his ear on the brass. Then he knocked on dial 1.

The dials showed $(1,0)$, then $(2,0)$, then $(4,0)$. Dial 2 went on sleeping. His knock was used up.

Now it was Alice's turn. Can one knock wake the whole machine?

## With both hands

Alice pushed both dials at the same moment. The pattern maker looked at the notice. It said one knock, she admitted, and not one hand.

The dials showed $(1,1)$, then $(2,3)$, then $(4,9)$. The first two arrows do not lie on one line, and that is enough for the whole plane. Each arrow $(a,b)$ is a mixture of them:

$$(a,b)=(3a-2b)\,(1,1)+(b-a)\,(2,3)$$

For the arrow $(1,0)$ this is $3\,(1,1)-(2,3)$. In the language of the slips from section 7.1, where an $x$ stands for one beat, it is the recipe $3-x$, applied to Alice's knock. So from her one knock the slips reach every arrow. From Oliver's knock they reach only the arrows $(a,0)$.

![Figure 1. Oliver's knock stays on the axis of dial 1. Alice's knock leaves its line with the first beat.](figs/01-en.svg)

| | Oliver: $(1,0)$ | Alice: $(1,1)$ |
|---|---|---|
| Knock | $(1,0)$ | $(1,1)$ |
| After one beat | $(2,0)$ | $(2,3)$ |
| After two beats | $(4,0)$ | $(4,9)$ |
| Reached by mixtures | a line | the plane |

Everything that recipes can make out of a knock $v$ is called the **cyclic subspace** of $v$. We shall say the room of the knock, for it is a room in the old sense: the machine never leads out of it. If the room of a knock is the whole space, the machine itself is called **cyclic**. This does not mean that it goes round in circles. This one doubles and triples and never comes back.

## Where the room stops growing

The third arrow brings nothing new. In a plane there is no place for a third direction, so $(4,9)$ must be a mixture of the first two. The formula above gives $3\cdot4-2\cdot9=-6$ and $9-4=5$:

$$(4,9)=-6\,(1,1)+5\,(2,3)$$

Oliver, who had time now, hoped for later beats. Perhaps the room only rests for a while and then goes on growing? It cannot. Let the second beat be a mixture of the knock and the first beat, and let the machine beat once more on both sides. Then the third beat is a mixture of the first and the second one, and the second one is old already. The same goes for each later beat. The room of a knock gains one dimension with each beat, until for the first time a beat is a mixture of the earlier ones. From there on it gains nothing.

![Figure 2. The arrow (4, 9) is made of the two before it: five copies of (2, 3) and six copies of (1, 1) backwards.](figs/02-en.svg)

As a slip, the mixture says $x^2=-6+5x$. So $x^2-5x+6$ makes $\mathbf 0$ out of Alice's knock, and no shorter recipe does. In 7.1 the same recipe emptied every parcel of this machine.

## A plate that one can read

Alice now took her two arrows as the new dials. The new dial 1 counts copies of the knock $v$, and the new dial 2 counts copies of the arrow after one beat. What does the plate look like on these dials? A column of a plate says what becomes of one dial. After one beat the first arrow has become the second one, so the first column is $0,1$. The second arrow becomes $(4,9)$, and that is $-6$ of the first and $5$ of the second.

$$\begin{pmatrix}2&0\\0&3\end{pmatrix}\quad\text{is now}\quad\begin{pmatrix}0&-6\\1&5\end{pmatrix}$$

There is nothing to calculate here. The recipe is $x^2-5x+6$, and its numbers stand in the last column from top to bottom, with the other sign: $-6$ and $5$. Elsewhere stands a $1$ below the diagonal, which means "go on to the next arrow", and the rest is $0$.

![Figure 3. How to read the plate. The one passes the arrow on, and the last column is the recipe with the signs turned round.](figs/03-en.svg)

Such a plate is called the **companion matrix** of its recipe. A companion is somebody who goes along with you. From the plate one gets the recipe, and from the recipe the plate. The recipe is even the minimal polynomial and the characteristic polynomial of its plate at the same time. For our plate we can check the second one: $\det(xI-C)=x\,(x-5)+6=x^2-5x+6$.

Why is it so for every recipe $p$? It makes $\mathbf 0$ of the knock on the new dial 1. Then it makes $\mathbf 0$ of each later beat as well, for one may apply $p$ first and let the machine beat afterwards. But these beats are all the new dials, so $p$ makes $\mathbf 0$ of everything. A shorter recipe cannot do it even for the knock, because until then only new arrows appear. So $p$ is the minimal polynomial. It divides the characteristic polynomial, as we know from Chapter 5. Both have the number of dials as their degree, and both begin with the coefficient $1$. So they are equal.

::: {.verse}
**The Companion**

| Each dial hands the arrow on
| To the dial that stands next.
| Behind the last the line is gone,
| And it looks round, perplexed.
|
| It gives a share to each before,
| To some it gives a debt.
| The column on the right side says
| How much each one will get.
:::

## Two rules for knocking

The pattern maker put a machine with three dials on the bench. For the first two dials it had a stair with two steps, as in Chapter 6: at each beat the first dial becomes twice itself plus the second one. The third dial is tripled.

$$A=\begin{pmatrix}2&1&0\\0&2&0\\0&0&3\end{pmatrix}$$

Oliver knocked on dials 1 and 2 and got $(1,1,0)$, $(3,2,0)$, $(8,4,0)$. On dial 3 there was a zero, and it stayed there. The room is a plane, for $(8,4,0)=4\,(3,2,0)-4\,(1,1,0)$. Alice knocked on all three.

| Beat | Oliver's knock | Alice's knock |
|---|---|---|
| 0 | $(1,1,0)$ | $(1,1,1)$ |
| 1 | $(3,2,0)$ | $(3,2,3)$ |
| 2 | $(8,4,0)$, a mixture | $(8,4,9)$, still new |
| 3 | $(20,8,0)$ | $(20,8,27)$, a mixture |

The determinant of Alice's first three arrows is $-1$, so they are independent and reach the whole space. The next one is a mixture:

$$(20,8,27)=7\,(8,4,9)-16\,(3,2,3)+12\,(1,1,1)$$

Her recipe is $x^3-7x^2+16x-12=(x-2)^2(x-3)$, and the companion matrix has the last column $12,-16,7$. The number $2$ stands twice on the diagonal of $A$, and still one knock was enough.

![Figure 4. The room of a knock, beat by beat. Oliver's stops at two dimensions, and Alice's reaches three.](figs/04-en.svg)

So Oliver made himself two rules. Do not leave out a dial. Then, if need be, knock again somewhere else. The second rule he did not say very loudly, because of the notice. The first one is stricter than it need be. Dial 1 of this machine gets something from dial 2 at each beat, so $(0,1,1)$ wakes it too: the next beat is $(1,2,3)$. But dials 2 and 3 get nothing from the others. Whoever leaves out one of them will not wake it.

## The machine that nobody can wake

The next machine looked like a present. It has two dials, and both are doubled at each beat. Oliver knocked on $(1,1)$ and got $(2,2)$ and $(4,4)$. He asked for one more try and got it, and took $(1,3)$. The dials showed $(2,6)$. He tried $(5,-2)$. By then the pattern maker had taken down the notice. She wanted to see how long he would go on.

This plate makes out of each arrow twice that arrow. So the first beat is already a mixture of the knock. The room is a line, wherever one knocks, and no line is a plane.

![Figure 5. Doubling both dials. Each knock has its own line, and no beat leaves it.](figs/05-en.svg)

The recipe $x-2$ makes $\mathbf 0$ of each arrow here. It has degree $1$, and the space has $2$ dimensions. In general the minimal polynomial makes $\mathbf 0$ of every knock. So no room of a knock has more dimensions than the degree of the minimal polynomial. If one knock wakes the whole machine, the minimal polynomial therefore has as high a degree as there are dimensions. That it also works the other way round, we take on trust here. In section 7.5 the reason will fall into our lap.

## A plate made to order

A customer brought a recipe and no machine: each number is the sum of the two before it, $1,1,2,3,5,8$ and so on. As a slip, two beats are one beat plus standing still, so $x^2=x+1$, and the recipe is $x^2-x-1$. The plate for it can be written down at once, a one below the diagonal and $1,1$ in the last column. On this machine $(a,b)$ becomes $(b,a+b)$.

![Figure 6. The plate of the recipe x² - x - 1. After a knock on dial 1, dial 2 runs through 1, 1, 2, 3, 5, 8.](figs/06-en.svg)

After a knock on dial 1 the dials show $(1,0)$, $(0,1)$, $(1,1)$, $(1,2)$, $(2,3)$, $(3,5)$, $(5,8)$. So for every recipe in which the highest power of $x$ has the coefficient $1$ there is a machine, and it is made without any roots.

A warning goes with it. On the machine of Alice's first knock the dials show $1024$ and $59049$ after ten beats. The late beats all point almost in the direction of dial 2. In exact numbers any two neighbours still make a basis. In a computer that rounds, two such arrows are hard to tell apart. There one takes away from each new beat the part that lies along the earlier ones, before one goes on.

![Figure 7. The directions of the knock and of the first five beats, all drawn with the same length. They crowd together.](figs/07-en.svg)

## The road so far

![Figure 8. From one knock to a plate that one can read.](figs/08-en.svg)

::: {.verse}
**One Knock Per Visitor**

| Knock one dial only, and one may awake.
| Knock all, and look on at the beats that they make.
| Each new one is room that was not there before,
| Until one is mixed, and the room grows no more.
|
| But twice upon each is a machine with a lock:
| Its beats stay in line with whatever you knock.
| One knock was enough for the two and the three.
| How many it takes, is there some way to see?
:::

For $2$ and $3$ one knock does it, for $2$ and $2$ one needs two. For a plate of nine numbers Oliver would like to know it before he goes to bed. Must one try knocks all night, or can one read from the plate how many it needs?

## The mathematical secret

> Let $T\colon V\to V$ be linear and $v\neq\mathbf 0$. The **cyclic subspace** of $v$ is $Z(v)=\{\,p(T)v : p\in F[x]\,\}$, the span of $v,Tv,T^2v,\dots$
>
> Let $d$ be the first number for which $T^dv$ is a mixture of $v,Tv,\dots,T^{d-1}v$, so that $p(T)v=\mathbf 0$ for a polynomial $p=x^d+a_{d-1}x^{d-1}+\dots+a_1x+a_0$. Then:
>
> 1. The vectors $v,Tv,\dots,T^{d-1}v$ are a basis of $Z(v)$.
> 2. In this basis the matrix of $T$ on $Z(v)$ is the **companion matrix**
>
> $$C(p)=\begin{pmatrix}0&0&\cdots&0&-a_0\\1&0&\cdots&0&-a_1\\0&1&\cdots&0&-a_2\\\vdots&&\ddots&&\vdots\\0&0&\cdots&1&-a_{d-1}\end{pmatrix}.$$
>
> 3. The minimal polynomial and the characteristic polynomial of $C(p)$ are both $p$.

How to read the signs: $v$ is the knock and $T^2v$ is the arrow after two beats. The set $Z(v)$ is the room of the knock. The number $d$ is its dimension. The dots stand for more rows and columns of the same kind: ones directly below the diagonal, and in the last column the coefficients of $p$ from the constant one down, each with the other sign. For $d=1$ and $p=x-2$ the matrix is just the number $2$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Cyclic subspace | The room of one knock | What one start can reach |
| First mixture | The beat that brings nothing new | One knows when to stop |
| Companion matrix | Pass it on, and the last one shares out | A plate for each recipe, without roots |
| Cyclic machine | Alice's two hands | One arrow tells all about the machine |
| No waking knock | Both dials doubled | The minimal polynomial has too small a degree |

## Think about it

1. On the machine with $2$ and $3$, knock on $(1,2)$. What are the first two beats? Write the second one as a mixture of the knock and the first beat.
2. Write down the companion matrix of $x^3-2x+5$. Mind the coefficient that is not there.
3. A machine doubles dials 1 and 2 and triples dial 3. Can one knock wake it?

::: {.answers}
**Answers.** 1. $(2,6)$ and $(4,18)$. Again $(4,18)=-6\,(1,2)+5\,(2,6)$. 2. The coefficients from the constant one are $5,-2,0$, so the last column is $-5,2,0$. The two ones stand below the diagonal, and the rest is $0$. 3. No. The recipe $(x-2)(x-3)$ makes $\mathbf 0$ of each arrow. It has degree $2$, so no room of a knock has more than two dimensions.
:::

## History notes

**Out of the rut.** Aleksei Krylov was a Russian naval officer and shipbuilder. In a speech he once asked the officers in the hall to support his "fight against the rut in shipbuilding", and got an official reprimand for it. In 1931 he published a method for the equation from which one gets the frequencies of vibrations. Up to three unknowns this equation is easy to set up, he wrote, but for more than five "this is completely unrealisable in a direct way". So he looked for methods that avoid multiplying out the determinant. The handbook has named the list $v,Tv,T^2v,\dots$ after him. It is what Alice wrote down after her knock.

*Source: MacTutor History of Mathematics, "Aleksei Krylov".*
