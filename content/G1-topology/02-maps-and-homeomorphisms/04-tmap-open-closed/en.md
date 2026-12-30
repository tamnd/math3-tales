---
title: Three Stamps and Eight Compartments
form: 2
quote: "I have been examined and found to be open. On the left ear."
by: "Euclid, after crossing the ink pad"
---

Weyla had three rubber stamps and a box with eight compartments, and Oliver bet his supper that by evening no compartment would be empty. That was bold, for there was plum tart that night. The professor bet against him, since he too was fond of plum tart.

The stamps bore the letters C, O and K, and they were meant for maps. A map may get all three, or some, or none at all. Each stamp says yes or no, so there are $2\cdot2\cdot2=8$ ways to be stamped, and for each way the box had a compartment.

## What the stamps mean

The first stamp we know. **C** stands for *continuous*: every open set at the place of arrival has an open inverse image.

The second stamp answers the question that Alice had taken to bed. It looks the other way. One paints an open set at the *start*, and looks at its **image**, that is, at all the points where the painted points arrive. If the image of every open set is open, the map is an **open map** and gets an **O**.

The third stamp does the same with closed sets. If the image of every closed set is closed, the map is a **closed map** and gets a **K**. (The C was taken, and at the beginning of "closed" one hears a K. Closed means that the rest is open, as ever.)

| Stamp | One chooses | One looks at | It has to be |
|---|---|---|---|
| C, continuous | an open set $V$ at the arrival | the inverse image $f^{-1}(V)$ | open |
| O, open map | an open set $U$ at the start | the image $f(U)$ | open |
| K, closed map | a closed set $F$ at the start | the image $f(F)$ | closed |

"Open" and "closed" are ill-chosen words for maps, as they already were for sets. A map that is not open need not be closed, and a map can be both.

## The dolls move about

For a beginning Alice fetched the doll's house of tale 2.1. It has a kitchen $a$, a landing $b$ and an attic $c$, and its open sets are $\varnothing$, $\{a\}$, $\{a,b\}$ and the whole house. The closed sets are what remains in each case: the whole house, $\{b,c\}$, $\{c\}$ and $\varnothing$. In each room there lives a doll, and a map tells each doll where to sleep tonight. We write it as a row of three letters: $aab$ means that the dolls of $a$ and $b$ sleep in the kitchen and the doll of $c$ on the landing.

First everybody may sleep in one room. These are three constant maps, and so all three get a C. But look at the images. If all sleep in the kitchen, the row is $aaa$. The empty set has an empty image. The sets $\{a\}$, $\{a,b\}$ and the whole house have dolls in them, and all these dolls go to the kitchen, so the image is $\{a\}$ three times. This is open and not closed, and with closed sets one gets the same $\{a\}$, so the stamps are C and O. If all sleep in the attic, each image is $\{c\}$, closed and not open: C and K. And if all sleep on the landing, the image is $\{b\}$, which is neither. The map $bbb$ gets a C and nothing else.

![Figure 1. Everybody in one room. All three maps are continuous, but the room decides about the other two stamps.](figs/01-en.svg)

Three compartments had been filled before the tea was cold. The house has $27$ such maps, for each of three dolls has three beds to choose from. The children tested them all. The identity $abc$, where everyone stays at home, got all three stamps. The map $aba$, where the doll of the attic goes down to the kitchen, got only an O: the images of $\{a\}$, $\{a,b\}$ and the house are $\{a\}$, $\{a,b\}$ and $\{a,b\}$. But who sleeps in the kitchen now? The dolls of $a$ and $c$, and $\{a,c\}$ is not open. In the map $cbc$ the doll of the kitchen goes up instead, and this one got only a K. Fifteen maps got nothing at all. The cat Euclid, who had walked across the ink pad, got an O on the left ear.

![Figure 2. The box. In each compartment one of its maps is drawn. The first compartment of the lower row is still empty.](figs/02-en.svg)

All 27 maps had been stamped, seven compartments were full, and one was not. It belonged to the maps that are open and closed, but *not* continuous. The house cannot fill it. The image of the whole house would have to be open and closed at once, and in our list only the empty set and the house itself are both. So every room gets a doll. The open set $\{a\}$ then goes to an open set with one room, and $\{a,b\}$ to one with two rooms, and everybody stays at home. But that is $abc$, and it is continuous. The professor asked in a friendly voice what kind of plums they were.

## Why the images are less obedient

How can O and K come apart at all? With C we may test open sets or closed sets, and the answer is the same. With images this does not work, and the dolls show the reason. The set $\{a\}$ and its remainder $\{b,c\}$ have no room in common. But in $aaa$ the image of the one is $\{a\}$, and the image of the other is $\{a\}$ too. Points that are different at the start can meet at the arrival, and so the image of the remainder is not the remainder of the image. An inverse image cannot do this: each doll sleeps in one bed only, and is either in the painted part or in the rest.

One thing the images do keep. If one throws several sets together and then sends them off, one gets the same as if one sends them off one by one and throws the images together. So for the stamp O it is enough to test a basis, that is, small open sets out of which all the others are put together.

## The wire that never arrives

On the wall Alice drew a cross of two lines, with numbers on both. Weyla took a wire and bent it so that at each place $x$ it has the height $y=\frac1x$. In other words, $x\cdot y=1$. For the places left of $0$ it runs below the line in the same way. Now let every point of the wall go straight up or down to the horizontal line. This map is called a **projection**. It forgets the height, $p(x,y)=x$, and is continuous.

Is it open? A small open rectangle on the wall goes to an open interval on the line, and all open sets on the wall are put together from such rectangles. So the projection gets an O.

![Figure 3. On the left an open rectangle goes to an open interval. On the right the closed wire goes to the whole line without 0.](figs/03-en.svg)

And closed? The wire is a closed set. Whoever is not on it has a little room around him without any wire. Its image is the set of all places over which, or under which, there is wire.

| Place $x$ | 1 | 1/2 | 1/10 | 1/100 | 0 |
|---|---:|---:|---:|---:|---|
| Height of the wire | 1 | 2 | 10 | 100 | no wire |

As near to $0$ as one likes, there is wire. At $0$ itself there is none. The image is the line without $0$, and it is not closed, for its remainder $\{0\}$ is not open. Where the wire comes close to $0$ it has fled upwards, and the projection does not see this. So: C and O, but no K.

::: {.verse}
**The Wire**

| I come to nought, I come to nought,
|     I creep along to meet it,
| And yet by nought I can't be caught:
|     I climb, and so I cheat it.
|
| My image, flat upon the line,
|     Lies near it, left and right,
| And has one hole, so small and fine,
|     Where I climb out of sight.
:::

## A line folded in two

The map $f(x)=x^2$ from the line to the line folds the line in two at $0$. It is continuous. The open interval from $-1$ to $1$ goes to all the numbers from $0$ up to $1$, *with* $0$ and without $1$. Below $0$ there is no room, for no square is negative, and so the image is not open. No O.

![Figure 4. The interval from −1 to 1 has no end points. Its image has one, the place 0, where the line was folded.](figs/04-en.svg)

But it is closed, and here yesterday's work pays. On the right half, from $0$ on, squaring is a homeomorphism from this half to itself, and the root is the way back. Homeomorphisms carry closed sets to closed sets. What is closed in the half line is closed in the whole line too, for its rest only gains the places left of $0$ and stays open. The same holds for the left half. So cut a closed set at $0$, send both parts, and put the two images together: two closed sets, and together they are closed. The stamps are C and K.

Alice found an even simpler map with these two. She took the piece $[0,1]$ of the line, with both end points, and let each of its points go to the same point of the line. In tale 2.2 a set was open in a part if an open set of the whole cuts it out of the part. So the whole piece is open in itself, but not in the line. If one takes $(0,1)$ without its ends instead, one gets a C and an O, and no K.

## The eighth compartment

It was a quarter to seven. The plum tart was already on the table. Oliver looked sadly at the brass, which Weyla had bent to a circle yesterday and which now lay straight again. Then he looked at it once more.

The map $w$ had bent the strip $[0,1)$ to a circle, and it was a bijection: each point has one partner. Oliver's candidate was the way back $w^{-1}$, which straightens the circle. That it is *not* continuous we know, for at the seam it tears. And where does it send an open set of the circle? He took an arc around the seam, from $\frac78$ over the seam to $\frac18$, without its ends, and straightened it. One piece of it landed at the end of the strip, between $\frac78$ and $1$. The other landed at the beginning, from $0$ to $\frac18$, with $0$. Both are open in the strip. This is no accident. The arc lands exactly on those points of the strip that $w$ bends into the arc. So its image under $w^{-1}$ is its inverse image under $w$. Now $w$ is continuous, and therefore the inverse image of each open set is open, and that of each closed set is closed.

![Figure 5. An open arc around the seam falls into two pieces, and both are open in the strip. The first one contains 0, and before 0 there is no strip.](figs/05-en.svg)

Open, closed and not continuous: the eighth compartment was full, and Oliver ate two pieces of tart. It was the first bet of his life that he had won, and he told everybody the reason, which is that for a bijection there are always two views of one thing. An image under the way there is an inverse image under the way back. Therefore, if $f$ is a continuous bijection, it is all one whether we ask for an O, or for a K, or for a continuous way back. So Alice's question had been a good one: for a homeomorphism the open sets must fit in both directions. The test is a bijection with two stamps, C and O. The bijection must not be forgotten: the projection has both stamps, and it is no homeomorphism.

| Map | C | O | K |
|---|:-:|:-:|:-:|
| each homeomorphism | yes | yes | yes |
| projection of the wall to a line | yes | yes | no |
| squaring, on the whole line | yes | no | yes |
| bending the strip to a circle, $w$ | yes | no | no |
| straightening the circle, $w^{-1}$ | no | yes | yes |

## The road so far

![Figure 6. Three questions, and what the answers are good for.](figs/06-en.svg)

::: {.verse}
**The Box**

| One stamp asks where the guests came from,
| Two stamps ask where the guests will go.
| A map may please them all, or some,
| Or none: each stamp says yes or no.
|
| When two have spoken, even so
| The third may still go either way,
| Unless each guest, both to and fro,
| Has his own bed: then O means K.
:::

While they were still at table, a letter was pushed under the door. It was damp and smelled of the sea. The writer had read in the newspaper that in this house one could get maps tested, and asked for help. There were maps enough on his island, he wrote. But a stamp needs open sets, and those he did not have. What does one do when there are maps, but nobody has ever written the list?

## The mathematical secret

> Let $f:X\to Y$ be a map between topological spaces.
>
> **Open map:** for each open set $U$ in $X$ the image $f(U)$ is open in $Y$. It is enough to test the sets $U$ of a basis.
>
> **Closed map:** for each closed set $F$ in $X$ the image $f(F)$ is closed in $Y$.
>
> **Independence:** of the three properties continuous, open and closed, none follows from the other two, and all eight combinations occur.
>
> **For bijections:** if $f$ is a continuous bijection, the following say the same: $f$ is a homeomorphism, $f$ is open, $f$ is closed. The reason is one line, with $g=f^{-1}$ for the way back:
>
> $$g^{-1}(U)=f(U).$$

How to read the signs: $f(U)$ is the set of all points $f(x)$ with $x$ in $U$. Images keep unions, $f(U_1\cup U_2)=f(U_1)\cup f(U_2)$, but of a common part one only knows that $f(U_1\cap U_2)$ lies in $f(U_1)\cap f(U_2)$. The set of all points $(x,y)$ of the wall is called $\mathbb R^2$, and it has the open rectangles as a basis. The projection is the map $p:\mathbb R^2\to\mathbb R$ with $p(x,y)=x$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Open map | Paint at the start and look at the arrival | Carry room along to the other side |
| Closed map | The same with closed sets | See whether an edge gets lost |
| Images are less obedient | All dolls in the kitchen | Know why O and K are two stamps |
| Open, not closed | The wire that never gets to 0 | Take care with projections |
| Closed, not open | The line, folded at 0 | Take care with folds |
| Continuous bijection with an O or a K | Oliver's supper | Recognise a homeomorphism without the way back |

## Think about it

1. In the doll's house, which stamps does the map $bbc$ get, where the doll of the kitchen moves to the landing and the others stay at home?
2. Look at $f(x)=x^2$ again, but let the place of arrival be only the half line of all numbers from $0$ on. Is $f$ an open map now?
3. Two open maps are put in a row, first $f$ and then $g$. Is $g\circ f$ open? And if $f$ gets the stamp C and $g$ the stamp O?

::: {.answers}
**Answers.** 1. C and K. The inverse images of the open sets are $\varnothing$, again $\varnothing$ for $\{a\}$, then $\{a,b\}$ and the house, all open. The images of the closed sets $\{c\}$, $\{b,c\}$ and the house are $\{c\}$, $\{b,c\}$ and $\{b,c\}$, all closed. But the image of $\{a\}$ is $\{b\}$, and it is not open. 2. Yes. The interval from $-1$ to $1$ still goes to the numbers from $0$ to $1$ with $0$ and without $1$, but this set is open in the half line, because there nothing is missing below $0$. The stamp belongs to the map together with both lists. 3. Yes: $f(U)$ is open, so $g(f(U))$ is open. In the second case the row may lose either stamp. Take for $f$ the map $bbb$ and for $g$ the identity: together they give $bbb$, which has a C and no O. Take for $f$ the identity and for $g$ the map $aba$: together they give $aba$, which has an O and no C.
:::

## History notes

**"Note well."** In his book of 1914 Felix Hausdorff explains continuous maps by open sets and by closed sets. Straight after it he warns the reader. The condition does *not* say, he writes, that a closed set at the start must have a closed image at the arrival, but the other way round. In the words of this tale: the stamp C is not the stamp K. Ask first in which direction you are looking.

*Source: F. Hausdorff, Grundzüge der Mengenlehre, Veit, Leipzig 1914, p. 361.*
