---
title: Inside, Outside or On the Fence
form: 2
quote: "I stand behind the fence. Which side is behind, the other sheep and I have never settled."
by: "A sheep, in a statement to nobody"
---

The village charges the shepherd one penny a month for each animal inside his meadow, and of all his animals only the goat costs nothing. She owes this to the place where she likes to sit.

The clerk of the village wanted the list of the animals by noon. The shepherd had written it the evening before: seventeen sheep and one goat, each of them with her place. In the night the goat ate the list. So Alice and Oliver, who had come up the mountain for a week, were given two pencils and asked to write a new one.

There was a difficulty. A fog lay on the meadow, and it was so thick that you could see a sheep only after you had bumped into her. Nobody could see the fence at all. And how do you find out whether an animal is inside, when you cannot see what she is inside of?

The shepherd was a calm man, and he had been asked this before, mostly by sheep. He took a rope from its nail.

## A rope for each sheep

The meadow is round. A post stands in the middle, and the fence runs round it at a distance of $100$ steps. Alice marked each place with two numbers: how many steps it lies to the east of the middle post, and how many to the north. West and south got a minus sign. The distance to the middle post came from Pythagoras, as in Chapter 1: for the sheep at $(-30,\ 40)$ it is $\sqrt{30^2+40^2}=50$ steps.

The shepherd gave Oliver one end of the rope and made him stand beside this sheep. He himself took the other end, pulled the rope tight, and walked once round the two of them. He met no fence. By itself this only told him that the fence was not near, for a person outside can also walk round without meeting it. But the sheep bite the grass short inside the fence, and outside it reaches to your knees. The shepherd looked down at his boots and saw short grass. So the whole round patch of grass that the rope had swept lay in the meadow, and the sheep could take a small step in any direction she liked and still be at home.

"Then she is inside," said the shepherd, and Alice wrote her down.

At the third sheep he took a rope of $10$ steps and walked into the fence. So this rope was too long. With a rope of $4$ steps he came round without any trouble.

| Sheep | Her place | Steps to the middle post | Room up to the fence | A rope that works |
|---|---|---:|---:|---:|
| 1 | $(-30,\ 40)$ | 50 | 50 | 40 |
| 2 | $(64,\ -48)$ | 80 | 20 | 15 |
| 3 | $(-57,\ -76)$ | 95 | 5 | 4 |
| 4 | $(79.2,\ 59.4)$ | 99 | 1 | 1/2 |

![Figure 1. The map that the shepherd carried in his head. Each circle is a rope that works. The circle of sheep 4 is so small that it stands on the right once more, twenty times as large.](figs/01-en.svg)

Oliver was cold, and he proposed to use the rope of half a step for all the others, since it was sure to be short enough. He was unlucky with the very next sheep. She had leaned towards the grass outside until she was $99.9$ steps from the middle post, and her room was one tenth of a step. No single rope is short enough for every place in the meadow. But each place has a rope of its own, and that is all the shepherd asks for.

A **set** is any collection of places, and mathematicians call each place a **point**. This meadow, without the line of its fence, is a set of a special kind. A set is **open** if round each of its places there is some circle whose whole disc lies in the set. The circle may be as small as you like, and each place may have a different one. The disc without its rim, with the middle $a$ and the radius $r$, is written $B(a,r)$ and called an **open ball**. In a flat meadow it is only a disc, but the same words work in space, where it is a real ball.

The word has nothing to do with doors. From each point of an open set you can take a small step in any direction and still be in the set. This is what we shall need in Chapter 4, where the height of a place is compared with the heights all round it.

## Why there is always a rope

Five sheep are not the whole meadow, and nobody can walk round endlessly many places before noon. We need a reason that covers them all.

Take sheep 2. She is $80$ steps from the middle post, so she has $20$ steps to spare. Choose any place at less than $20$ steps from her. If you go from the post to the sheep and then on to this place, you walk less than $80+20=100$ steps. And the straight way from the post to the place is not longer than this detour, because no detour is ever shorter than the straight way. That was the **triangle inequality** of Chapter 1. So the place is less than $100$ steps from the post, and it lies in the meadow.

![Figure 2. The way over the sheep is shorter than 100 steps, and the straight way is not longer than that.](figs/02-en.svg)

Nothing here depends on the number $80$. If a place $a$ lies at the distance $\lVert a\rVert$ from the post, and this is less than $100$, then its room is $r=100-\lVert a\rVert$. Each place $x$ in the disc $B(a,r)$ satisfies

$$\lVert x\rVert\le\lVert a\rVert+\lVert x-a\rVert<\lVert a\rVert+r=100$$

So the round meadow without its fence is open. No sheep will ever turn up in it who has no rope.

## The goat has no rope

The goat was sitting on a fence post, at $(60,\ 80)$. Her distance to the middle post is $\sqrt{60^2+80^2}=100$ steps exactly. The shepherd tried a rope of $10$ steps, then one of $1$ step, and then a piece of string as long as a finger.

| Rope | A place in the disc, nearer to the middle | Its distance | A place in the disc, farther out | Its distance |
|---|---|---:|---|---:|
| 10 | $(57,\ 76)$ | 95 | $(63,\ 84)$ | 105 |
| 1 | $(59.7,\ 79.6)$ | 99.5 | $(60.3,\ 80.4)$ | 100.5 |
| 1/10 | $(59.97,\ 79.96)$ | 99.95 | $(60.03,\ 80.04)$ | 100.05 |

However short the rope, half of it towards the middle post leads into the meadow, and half of it the other way leads out. A place with this property is on the **edge** of the set: each disc round it, small or large, contains places of the set and places outside. The edge of a set $A$ is written $\partial A$. (In Chapter 4 the same bent d will mean something quite different.)

![Figure 3. The post of the goat through three magnifying glasses. However near one looks, there is grass on both sides of the fence. The fence only looks straighter.](figs/03-en.svg)

Then a voice said "baa" at $(75,\ 100)$. This is $125$ steps from the middle post, so by the same detour argument a rope of $20$ steps round her touches neither the meadow nor its fence. That sheep belonged to somebody else.

So each place in the world is of just one kind. It has a rope that stays in the meadow, or a rope that stays outside, or no rope that stays on one side. The village charges for the first kind only, and its rules have no word for the third.

::: {.verse}
**The Goat on the Fence**

| A sheep inside can take a step
|     Whichever way she will.
| A sheep outside can take one too
|     And be outside there still.
|
| But draw a ring around the goat,
|     The smallest ever drawn.
| It holds a blade that's in the field
|     And one that's on the lawn.
|
| "So which am I?" the goat inquires,
|     "Come, tell me, out or in?"
| The shepherd reads the village rules:
|     "There's no such word therein."
:::

## Who owns the line?

Does the goat belong to the meadow? No rope can answer that. The grass directly under the fence belongs to the meadow or it does not, and this is a matter for the paper that was signed. On our maps a dashed line means "without its fence", and a full line means "with its fence". The edge is the same circle in both cases. Only the owner of the edge is different.

A set is **closed** if it contains its whole edge. One can say the same from the other side: a set is closed if everything outside it is open. For if the set owns its whole edge, a place outside is not on the edge, so it has a rope that stays outside, as the strange sheep has. And if every place outside has such a rope, no place outside can be on the edge.

![Figure 4. The same edge twice. On the left it does not belong to the meadow, on the right it does. The sheep outside has a rope in both pictures.](figs/04-en.svg)

If the fence belongs to the meadow, the goat sits in the meadow and still pays nothing, since she is in the set and not inside it. She has no rope, so the meadow with its fence is not open. Now you might think that every set is either open or closed. But some sets are neither, and some are both.

| Set | Which part of its edge it owns | Open? | Closed? |
|---|---|---|---|
| The round meadow without its fence | none | yes | no |
| The round meadow with its fence | all of it | no | yes |
| An endless strip between two hedges that owns only the right one | one line of two | no | no |
| A country without end | there is no edge | yes | yes |
| A single post, seen as one place | all of it: the post is its own edge | no | yes |

In numbers, the strip is the set of all places $(x,\ y)$ with $0<x\le10$. A sheep at $x=10$ is in it and has no rope. A sheep at $x=0$ is not in it, and she has no rope either.

![Figure 5. The strip is neither open nor closed. The two sheep on its hedges have no rope.](figs/05-en.svg)

The set with no places at all, written $\varnothing$, has no edge either, so it is open and closed as well.

## The largest inside, the smallest cover

Each set, however untidy, comes with two tidy ones. Leave out all places that are on the edge, and what remains is the **interior** $\operatorname{int}A$: all places that have a rope in $A$. Or add the whole edge, and you have the **closure** $\overline A$.

The interior is open. For if a place has a rope in $A$, then each place in the disc of this rope has a shorter rope in the same disc, as in the round meadow, and so the whole disc belongs to the interior. The closure is closed, because what lies outside it is the interior of the outside of $A$, and that is open.

The interior is also the largest open set that lies in $A$, because each place of an open set in $A$ has a rope in that set, and so a rope in $A$. For the same reason, applied to the outside, the closure is the smallest closed set that contains $A$. A set is open if it is its own interior, and closed if it is its own closure.

![Figure 6. A meadow that owns only the southern half of its fence, with its interior, its closure and its edge. Below, the same for a path that is as thin as a line. The white dot is the end that the path does not own.](figs/06-en.svg)

Oliver was fond of the path in the lower row. It is as thin as a line, and its eastern end is missing. Its interior is empty, because each disc round a place on it has places beside the path. A penny for each animal inside would never bring in a penny here, although a whole flock could stand on it in single file.

## Many meadows

The shepherd dreams of having more meadows. If he puts together two open meadows, or endlessly many, the result is open again: each place lies in at least one of them, and there it has a rope.

With the part that two meadows have in common, one must be a little careful. If a place has the rope $3$ in one meadow and the rope $1$ in the other, the shorter rope is good for both. This works for two meadows and for two hundred, because among finitely many ropes there is a shortest one. Among endlessly many there may be none. Take the open discs round the middle post with the radii $1$, $\frac12$, $\frac13$, $\frac14$ and so on. A place that is $0.3$ steps from the post is lost at the fourth disc, because $\frac14<0.3$, and every other place is lost at some disc too. Only the post itself lies in all of them, and a single post is not open.

![Figure 7. All these discs are open, and together they have only one place in common.](figs/07-en.svg)

For closed sets, look at the outsides, which are open. A place is outside the common part of some closed sets if it is outside at least one of them. So the outsides are put together, and the result is open. Hence what closed sets have in common is always closed. A place is outside two closed sets together if it is outside both. So now the outsides have a common part, and this is open for finitely many. Hence finitely many closed sets together are closed. Endlessly many together need not be: the discs with their rims and with the radii $\frac12$, $\frac23$, $\frac34$ and so on fill the open disc of radius $1$, and not one of them reaches its rim.

And if the shepherd's rope swept squares instead of circles? Each circle has a smaller square in it, and each square has a smaller circle in it. So a place that has a square has a circle too, and the other way round. The same places are inside, and the same places are on the edge.

## The road so far

![Figure 8. Five questions of the morning and what became of them.](figs/08-en.svg)

At noon the new list was ready: seventeen sheep inside, one goat on the edge, and one stranger outside. Not once had anybody seen the fence and the middle post at the same time. Each answer took one place, one rope, and a look at the grass, and nobody had to see farther than his own boots.

In the evening the goat left her post and went for a walk. From somewhere in the fog came the sound of her bell, and after a while it came again, a little nearer. How can you say that something is coming to a certain place, if you never see it arrive? That is the next tale.

## The mathematical secret

> **Open ball:** $B(a,r)=\{x:\lVert x-a\rVert<r\}$ with $r>0$.
>
> **Open set:** $U$ is open if for each $a\in U$ there is an $r>0$ with $B(a,r)\subseteq U$.
>
> **Closed set:** $A$ is closed if its outside $\mathbb R^n\setminus A$ is open.
>
> **Edge:** $a\in\partial A$ if each ball $B(a,r)$ contains points of $A$ and points outside $A$.
>
> **Interior and closure:** $\operatorname{int}A=A\setminus\partial A$ and $\overline A=A\cup\partial A$. So $A$ is open exactly when $A=\operatorname{int}A$, and closed exactly when $A=\overline A$.
>
> **Putting together:** any union of open sets is open, and so is the common part of finitely many. Any common part of closed sets is closed, and so is the union of finitely many.

How to read the signs: $\mathbb R^n$ is the set of all points with $n$ numbers, so the meadow lies in $\mathbb R^2$. The sign $\lVert x-a\rVert$ is the distance from $a$ to $x$. The braces $\{x:\dots\}$ mean "all $x$ for which this is true". The sign $\in$ says "is in", $\subseteq$ says "lies completely in", $\cup$ puts two sets together, and $\setminus$ takes the second set away from the first.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Open set | Each sheep has a rope of her own | One can take a small step in every direction |
| Edge | The goat on her post | Find the places where every rope has both sides |
| Closed set | The full line on the map | Know that the edge belongs to it |
| Interior, closure | Edge taken away, edge added | Make a tidy set from an untidy one |
| Triangle inequality | The way over sheep 2 | Prove it for all places at once |
| Discs 1, 1/2, 1/3 and so on | Only the post is left | Remember that endlessly many ropes may have no shortest one |

## Think about it

1. The shepherd takes the middle post out of the open disc of radius $1$. Is the rest still open? Which rope has the place $(0.3,\ 0.4)$?
2. Take all places with two whole numbers, which are the corners on squared paper without end. Is this set open or closed?
3. Between any two different numbers there is a fraction, and there is also a number that is not a fraction. What is the edge of the set of all places $(x,\ y)$ for which $x$ and $y$ are both fractions?

::: {.answers}
**Answers.** 1. Yes. The place is $0.5$ steps from the middle and $0.5$ steps from the rim, so each rope up to $0.5$ avoids both. In general the rope is the smaller of the two distances. 2. Closed and not open. No disc round a corner consists of corners only. And round each other place there is a disc that stops before the nearest corner. 3. The whole plane. Each disc, wherever it lies, contains places of the set and places outside. The interior is empty, and the closure is everything.
:::

## History notes

**A closed set and an open ball.** Georg Cantor used the words "ensemble fermé", closed set, in a paper in French that is dated 4 March 1884. The word for the other kind came later. In 1899 René Baire distinguished a "sphère fermée" from a "sphère ouverte", a closed ball and an open one, and he called a region of space open if a ball round each of its points stays in it. Dave L. Renfro believes that this is the first appearance of the term.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", entries on closed sets and open sets, MacTutor.*

**On the line is in.** In football the question of the goat was settled on paper too. The first law of the game says of the lines on the field: "These lines belong to the areas of which they are boundaries." A foul on the line of the penalty area therefore counts as a foul in the penalty area. In the words of this tale, the penalty area is a closed set.

*Source: The International Football Association Board, "Laws of the Game", Law 1.*
