---
title: Land without a Hole
form: 2
quote: "One room, no corners, and the stove stands in the middle. In this house people always find each other, only it can take some rounds."
by: "An estate agent in front of a round house"
---

Alice was holding a slip of paper that nobody had lost.

It had been lying under the empty table. Sevlumma's list did not know it, and for a thing without an owner there is no drawer. On the slip stood only $y^2\,dx+2xy\,dy$. In the mill it gave $2y\,dy\wedge dx+2y\,dx\wedge dy$, so 0. Everything that has come out of the mill gives 0 the second time. So perhaps the slip had come out of the mill too, and somewhere there was a height whose slopes it told.

How does one find the height if one has only the slopes? And is there always one?

## Straight out from the hut

Alice wanted to know the height at the place $(2,3)$. She set the height at the hut, at $(0,0)$, to 0, went straight to the place and added up what the slip says on the way.

At the time $t$, from 0 to 1, one is at $(2t,3t)$. There the slip reads $9t^2\,dx+12t^2\,dy$. The way goes by $(2,3)$, so the slip gives $9t^2\cdot2+12t^2\cdot3=54t^2$ for each unit of time. Together this is $\int_0^154t^2\,dt=18$.

With any place $(x,y)$ it goes the same way. One is at $(tx,ty)$, and the bites are $t^2y^2\cdot x+2t^2xy\cdot y=3xy^2\,t^2$, together

$$h(x,y)=\int_0^13xy^2\,t^2\,dt=xy^2.$$

At $(2,3)$ this is 18 again. And the slopes of $xy^2$ are $y^2$ and $2xy$, which is exactly what the slip says. The owner was found.

![Figure 1. Land that is seen whole from one place. To each place leads a straight way out from the hut, and it stays in the land.](figs/01-en.svg)

## Why it always works there

Was this luck? One walked only on straight ways from the hut. The slip, however, speaks of steps in all directions, also of those across.

Oliver drew two places close to each other, $P$ and $Q$, and the hut $O$. That is a thin triangle. Its edge goes from $O$ to $P$, from there the small step to $Q$, and home again. By the sentence on the label the sum over this edge is what the machine makes of the slip, added up over the inside, so it is 0. The way out to $P$ gives $h(P)$, and the way home from $Q$ gives $-h(Q)$:

$$h(P)+(\text{small step from }P\text{ to }Q)-h(Q)=0.$$

So for the small step the slip gives $h(Q)-h(P)$, the climb. That holds for each small step in each direction, and this is what it means that the slip tells the slopes of $h$. With numbers: from $(2,3)$ to $(2.1,3)$ the slip gives $9\cdot0.1=0.9$, and $2.1\cdot9-18=0.9$ too.

![Figure 2. The thin triangle. Because its inside gives 0, the small step is the difference of the two ways out.](figs/02-en.svg)

For this reason one needs two things. The slip must give 0 in the mill, and the whole triangle must lie in the land. The second is sure if one place sees all others, so if the straight way from it to each place never leaves the land. Such land is called **star-shaped**. It need not be round and may have as many spikes and bays as it likes.

::: {.verse}
**The Slip without a Name**

| I do not know who wrote you down,
|     Nor what you're meant to be.
| The mill says nought, and that is why
|     I'll take you out with me.
|
| We start at home, we go straight on,
|     We add up bite by bite,
| And where we stop, the sum we hold
|     Has told us of the height.
:::

## The stairs to the attic

Meanwhile Professor Abel carried blankets to the attic. In the hut a spiral staircase leads up there, round a thick post, and on the plan of the house it is only a round spot. At one point he called out where he was. Oliver looked at the plan, stood at just that place, and the professor was not there. He stood one floor higher, with his slippers over Oliver's head.

Alice turned this into a calculation. The form of the turn round the post is an old acquaintance, from the string on the pole in Chapter 12:

$$d\theta=\frac{-y\,dx+x\,dy}{x^2+y^2}.$$

In the mill it gives 0, at each place except at the post itself, where it is not there at all. She went once round the post and added up after each quarter.

| After | no step | a quarter | half a round | three quarters | one round |
|---|---:|---:|---:|---:|---:|
| Sum, rounded | $0$ | $1.57$ | $3.14$ | $4.71$ | $6.28$ |

At the end she stands at the place where she began. A height would have to have one number there, and she has two, 0 and $2\pi$. So for this form there is no height on the land round the post. Around a closed way a height gives the sum 0, and here it gives $2\pi$. So the name $d\theta$ promises too much: on the whole land round the post there is no height $\theta$ that the mill could have ground.

![Figure 3. Left the staircase, right its plan. On the stairs each place has one height. On the plan one place has many.](figs/03-en.svg)

Where does the proof break? Nobody sees the whole land, whichever place he chooses, because the post hides what is behind it. And a triangle with the post inside is not land all through. A string that is laid round the post cannot be pulled together to one point without leaving the land. This is what we mean here by a **hole**.

If one puts up a fence from the post straight to the west, as far as the land goes, all is well again. Now the place $(1,0)$ to the east of the post sees all others, nobody can go round any more, and the angle becomes a proper height, from $-\pi$ on the one side of the fence to $\pi$ on the other. So near each single place the calculation was right. It fails only when one takes the whole land, because there one can go round the post.

![Figure 4. With a fence from the post to the west the angle is a height again. On the two sides of the fence it differs by 2π.](figs/04-en.svg)

## A hole in space

"And if I cut a hole in space?" asked Oliver. "Only as large as a small ball."

One can go round a ball as well. Then a ball is missing from space, as the post is missing from the plan. But a string that is tied round a ball can be pushed off over the top, and then it is pulled together. In space without a ball each form for one step that gives 0 in the mill has a height after all. That we take on trust here.

But a whole globe round the missing ball cannot be pulled together to one point, because the missing ball is in the way. This is a hole of another kind. The source from Chapter 15, which sends $4\pi$ through each globe round it, is a form for *two* steps. Outside the middle nothing arises, so the mill gives 0. If it had come out of the mill, the sum over the globe would be a sum over the edge of the globe. This edge is empty, and the sum would be 0 and not $4\pi$. So this form did not come out of the mill either, and it finds the hole that no string finds.

![Figure 5. A string round the missing ball slips off over the top. A globe round it stays where it is.](figs/05-en.svg)

| Land | Test | Sum | What it finds |
|---|---|---:|---|
| star-shaped | each closed way, each globe | $0$ | nothing |
| plane without a place | once round | $2\pi$ | a hole for strings |
| space without a place | a globe round it | $4\pi$ | a hole for globes |

In star-shaped land there is nothing to find for any number of steps. Each form that gives 0 in the mill is there made by the mill. This is the **Poincaré lemma**. For one step we have just seen the reason. For more steps one goes straight out from one place as well and adds up on the way, but the calculation has more letters and much work with signs. We take it on trust.

So closed forms can find holes. One takes all closed forms of the land and counts two of them as the same if their difference has come out of the mill. On the land round the post each closed form for one step is then the same as a number times $d\theta$. That too we take on trust. So one number is left over, and the land has one hole. With two posts there would be two numbers. How one counts like this in any land is told in volume G4 about manifolds.

![Figure 6. The picture from Tale 16.4 once more. The ring is no longer empty. In star-shaped land it disappears.](figs/06-en.svg)

## The road so far

![Figure 7. From a slip without an owner to a count of holes.](figs/07-en.svg)

Sevlumma wrote $d(xy^2)$ on the slip and put it into the drawer with the heights. Then there was nothing left on her list.

They sat down at the empty table. Two questions had brought them up here. *When one may go in every direction, how does a thing change from here?* One can answer it with one table of slopes, which says for each small step what comes of it. And *when all the small changes are added, what do they give together?* They give what one sees at the edge. In between lay fifteen chapters, and from each of them something had been on this table tonight.

::: {.verse}
**The Table Is Empty**

| The bell is in, the chalk is in,
|     The bowls are on the shelf.
| The mountain has no drawer here,
|     It stands there by itself.
|
| We asked it how it changes here
|     With every step we take,
| And then we added step to step
|     To see what sum they make.
|
| What goes on inside, field or net,
|     The edge of it will say,
| Unless a hole is in the land.
|     Then look another way.
:::

It was getting light outside. The night had been long enough for a whole chapter, and nobody had to leave before noon. What does one do with a table on which, for the first time this year, there is room?

## The mathematical secret

> **Star-shaped:** an open set $U\subseteq\mathbb R^n$ is star-shaped if there is a place $\mathbf c$ in $U$ whose straight way to each place of $U$ lies in $U$.
>
> **Poincaré lemma:** let $U$ be star-shaped, $k\ge1$, and $\omega$ a smooth $k$-form on $U$ with $d\omega=0$. Then there is a smooth $(k-1)$-form $\eta$ on $U$ with $d\eta=\omega$.
>
> **For one step,** with $\mathbf c=\mathbf 0$ and $\omega=\sum_i a_i\,dx_i$: $\displaystyle h(\mathbf x)=\int_0^1\sum_i a_i(t\mathbf x)\,x_i\,dt$ gives $dh=\omega$.
>
> **The turn:** on the plane without the origin $d\theta=\dfrac{-y\,dx+x\,dy}{x^2+y^2}$ is closed and not exact, because $\displaystyle\oint d\theta=2\pi$ once round.

Such an $h$ is also called a potential of $\omega$, as in Chapter 12. Closed means $d\omega=0$, and exact means $\omega=d\eta$ for some $\eta$, as in Tale 16.4. Each exact form is closed. The lemma says the converse, but only for land of this kind. The sign $\oint$ stands for the sum over a closed way. That a land is not star-shaped does not yet mean that it has a hole: two bays round a corner can also hide from each other. The lemma then says nothing, and one must look by other means.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Walk straight out | From the hut to the place, adding up on the way | Find the height from the slopes |
| Thin triangle | Two ways out and one small step | Know why the height is right |
| Star-shaped | One place sees all others | Know when the lemma may be used |
| $d\theta$ | The spiral staircase on a flat plan | A closed form without a height |
| The fence | A cut from the post to the west | Get a height back on less land |
| Closed, but not exact | A string round the post, a globe round the ball | Find holes |

## Think about it

1. Find a height for $(2x+y)\,dx+x\,dy$ by walking straight out from $(0,0)$.
2. Is land in the form of the letter L star-shaped? And in the form of the letter U?
3. Alice walks twice round the post and then once back. Which sum does she get for $d\theta$? And which one on a round that does not go about the post?

::: {.answers}
**Answers.** 1. In the mill it gives $dy\wedge dx+dx\wedge dy=0$. At $(tx,ty)$ the bites are $(2tx+ty)x+tx\cdot y=t(2x^2+2xy)$, and $\int_0^1t\,dt=\frac12$, so $h=x^2+xy$. 2. The L yes, for from the corner where the two bars meet one sees both bars. The U no, because no place sees into both upright bars up to the ends, if they are long. All the same it has no hole. 3. $4\pi-2\pi=2\pi$. On a round that does not go about the post, 0.
:::

## History notes

**The climber.** In 1931 Georges de Rham defended his thesis in Paris. Élie Cartan, who had written down the machine $d$ in 1899, headed the jury. The thesis proved what Cartan had stated: a closed form that gives 0 on every closed thing is exact, and how many others there are is told by the holes. De Rham was also a mountaineer, and as a student he spent his summers on climbs of the greatest difficulty. The lemma is named after Poincaré, but Hans Samelson found its proof earlier, in Volterra's notes of 1889.

*Source: J. J. O'Connor and E. F. Robertson, "Georges de Rham", MacTutor History of Mathematics; H. Samelson, "Differential Forms, the Early Days; or the Stories of Deahna's Theorem and of Volterra's Theorem", The American Mathematical Monthly 108 (2001), pp. 522 to 530.*
