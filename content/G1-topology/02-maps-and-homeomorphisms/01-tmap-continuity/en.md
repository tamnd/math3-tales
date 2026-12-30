---
title: The Postman Who Vanished
form: 2
quote: "I have never been late at number three. I have never been at number three."
by: "The second postman, to the complaints office"
---

In Weyla's house one had to ask before one sat down, because anything might be a model. The footstool was a town hall. The butter dish was a proposal for a swimming bath, and on the first morning Oliver had already put jam on a roof. Weyla was an architect, the sister of Clara the lamp maker, and she had taken in three travellers: Alice, Oliver and Professor Abel. She had her sister's grey hair and clay under her nails, and she spoke so seldom that everybody turned round when she did.

On her long table stood a cup of clay, a ball, a ring, and a doll's house with three rooms. Alice went to the cup at once. She had brought a question about it from the harbour. It was said in Topolia, the country through which they were travelling, that a cup of clay and a ring were the same thing, and that one could go from the one to the other without tearing the clay and without gluing it. How?

Weyla thought about this for a time, wiped her hands, and pointed out of the window. Before one asks how to do a thing without a tear, one ought to know what a tear is. And in the street below, a tear was just going by, with a bag of letters on its shoulder.

## Two men with letters

The street began at a garden gate and ran past six houses. The doors had numbers, because letters need them, but nobody in Topolia had ever thought of numbering the ground between two doors. Oliver did it with the tape measure from home. The gate was $0$, the first house was $1$, and halfway between house 3 and house 4 was $3.5$.

Two postmen worked there. The first went out at noon and walked. At 2 o'clock he was at house 2, where he sat down on the wall and ate his lunch until 3, and after that he hurried, and at 5 o'clock he was at house 6. The second went out at noon as well and walked just as well, but he had bought his shoes from a man with a suitcase. In front of house 2 there is a red tile. When his foot touched it, at 2 o'clock exactly, he went out like a lamp, and in the same moment he stood in front of house 4 and walked on.

![Figure 1. Two postmen in one street. The second one is never seen between house 2 and house 4.](figs/01-en.svg)

At number 3 lived a lady whose letters were all in the bag of the second man. She believed that nobody had ever written to her.

::: {.verse}
**The Lady at Number Three**

| At two o'clock I hear his tread
|     And hurry to the door.
| "He was at Two," the neighbours said,
|     "And now he is at Four."
|
| I never saw him going past,
|     Or met him on the stair.
| He isn't slow, he isn't fast,
|     He simply isn't there.
|
| My aunt may write, my uncle too,
|     There's nothing here for me.
| The post goes out from Number Two
|     And knows no Number Three.
:::

A rule that gives a place for each moment is called a **map**. We write $f:X\to Y$ when each point $x$ of $X$, here a moment of the afternoon, gets one point $f(x)$ of $Y$, here a place in the street. Both men are maps. The first is $h$, and $h(1)=1$. The second is $q$, with $q(1.9)=1.9$ and $q(2)=4$. The difference between them can be heard three doors away. But how does one write it down?

"He jumps," said Oliver. "He is here, and then he is two houses further, and there was no time in between."

That was true, and it used Oliver's tape. Without the tape nobody knows that house 4 is far from house 2. In Topolia a space brings only one thing with it, the list of its **open sets**. The list does not say how far two places are apart. It says what counts as a little room round a place, and we shall see that a tear shows itself by the room that is missing. In a street or in an afternoon, a set is open if each point in it has a little room on both sides that is in the set too. (At the garden gate and at noon there is only one side, and only that one counts.) In a stranger place there may be no sides at all. Then somebody has to write down the list, as Weyla will do for her doll's house. If this map tears something, the list has to notice it.

## Ask who arrives

Alice dipped a brush in blue paint and coloured a piece of the street, from $3.5$ to $4.5$, without its two ends. That is an open set, and she called it $V$. She did not follow anybody. She stood beside her blue piece and asked one question: at which moments is the postman here?

![Figure 2. A blue piece of the street, and the moments that lead into it. A dashed edge does not belong to the set, a solid edge does. The moments of the second postman begin at 2 o'clock sharp, with no room before.](figs/02-en.svg)

The first postman passes the blue piece from 3:45 to 4:15, without the first and the last moment. Each moment in between has some room before it and after it, so this set of moments is open. The second postman is in the blue piece from 2 o'clock to 2:30, without 2:30. But 2 o'clock itself belongs to the set, for at that moment he stands at house 4. A moment earlier, however short you make that moment, he is still beside house 2 and nowhere near the paint. So 2 o'clock has no room before it. The set is not open, and the tear is caught.

The set of all points that $f$ sends into $V$ is the **inverse image** of $V$, written

$$f^{-1}(V)=\{x\in X: f(x)\in V\}.$$

A map $f$ is **continuous** if $f^{-1}(V)$ is open in $X$ for each open set $V$ of $Y$. The small $-1$ does not say that somebody can walk back. It only says that the question is asked from the other end.

One piece of paint is not enough. If Alice colours more, from $1.5$ to $4.5$, the second postman is in the blue from 1:30 to 2:30, which is as open as anybody could wish. Both sides of the tear are in the paint, so nobody sees it. That is why the rule says *each* open set. To convict a postman, one bad piece will do. To acquit him, no piece may be bad.

## Why not follow the man?

It seems a roundabout way of doing it. Oliver wanted to take an open set of moments and look where the postman spends them. So he took the time from 2:15 to 2:45 and ran after the first man, who had torn nothing. He found him on the wall with a sandwich. All these moments go to the one point $2$, and a set with one point in it has no room at all. By Oliver's test, having lunch is a tear.

![Figure 3. The first postman does nothing wrong, and yet the test forwards fails. An open piece of time goes to a single point.](figs/03-en.svg)

So does turning round. Whoever walks up to house 3, finds that he has forgotten a letter and goes back, has reached the places up to $3$ and $3$ itself, and nothing beyond. Forwards, a mere change of mind can give a set an edge.

And there is a better reason for going backwards. Think of the blue piece as a wish: he should be close to house 4. The answer is a piece of time around the moment in which the wish holds. The one who arrives may ask as strictly as she likes, and the one who starts has to find some room. That is what one means by "he does not jump": a small wish about the place, and still a little time in which it is fulfilled.

One can say this for a single point. The map $f$ is **continuous at** $x$ if each open set $V$ around $f(x)$ has an open set $U$ around $x$ that $f$ sends into $V$. The second postman passes at $1$ o'clock and at $3$. His only fault is at $2$. If a map is good at each point, then each point of $f^{-1}(V)$ brings its own small open set $U$. No $U$ sticks out of $f^{-1}(V)$, because $f$ sends all of it into $V$, and no point is missing, because each has brought a $U$. Put together they are exactly $f^{-1}(V)$, and open sets put together are open. So a map that is continuous at each point is continuous, and if it is continuous, then $f^{-1}(V)$ itself is the room that each of its points needs.

## A house where nothing is far

Up to now there was a tape in Oliver's pocket, and a suspicious reader may think that the lists are a tape in disguise. Weyla pushed the doll's house across the table.

It has a kitchen $a$ with the front door, a landing $b$ above it, and an attic $c$. Dolls rent rooms in it, but nobody can live on a landing that he cannot reach. Whoever rents the landing must rent the kitchen too, and whoever rents the attic must take everything. The sets that one can rent are $\varnothing$ (nothing at all), $\{a\}$, $\{a,b\}$ and $\{a,b,c\}$. These four are the open sets. Put two of them together, or keep what two of them share, and you have one of the four again, as a list of open sets requires.

![Figure 4. The doll's house and its four open sets. The kitchen alone can be rented, the landing alone cannot.](figs/04-en.svg)

Three dolls live there, one in each room. A map from the house to itself says where each doll sleeps tonight. Alice tried three nights. For each open set she asked which dolls come to it, and whether their homes are an open set as well.

| Tonight $a$, $b$, $c$ sleep in | who comes to $\{a\}$ | who comes to $\{a,b\}$ | who comes to all | continuous? |
|---|---|---|---|---|
| $b$, $a$, $c$ | $\{b\}$ | $\{a,b\}$ | $\{a,b,c\}$ | no |
| $a$, $a$, $b$ | $\{a,b\}$ | $\{a,b,c\}$ | $\{a,b,c\}$ | yes |
| $a$, $c$, $c$ | $\{a\}$ | $\{a\}$ | $\{a,b,c\}$ | yes |

In the first night, kitchen and landing only change places, as politely as possible. And yet this is a tear, because $\{b\}$ is not on the list. In the last night the doll of the landing goes up to the attic, and nothing is torn. How many stairs the doll climbs does not matter here. The list decides.

There are 27 ways to send three dolls to bed, and 10 of them are continuous. They are those in which no doll passes another on the stairs.

![Figure 5. Two nights in the doll's house. In the first one the arrows cross, and the kitchen is reached by the landing alone.](figs/05-en.svg)

## Oliver saves the postman

Now that Oliver had seen that everything hangs on the lists, he felt sorry for the second postman. He took the list of the afternoon and wrote on it every set of moments that exists. A single moment was open now. So was the time from 2 o'clock to 2:30, with its hard beginning, and the second postman was continuous.

"So he is," said Professor Abel. "And so would he be if he spent each moment in a different town."

He was right. If each set of $X$ is open (the **discrete** topology), there is no map that fails. The same happens at the other end. If the street has only two open sets, nothing and the whole street (the **indiscrete** topology), the answers are "never" and "all afternoon", and both are open. A test that everybody passes has told us nothing about anybody. A map alone is not continuous or torn. It is continuous *from* one list *to* another list.

| Open sets of the afternoon | Open sets of the street | The second postman is |
|---|---|---|
| the usual ones | the usual ones | torn at 2 o'clock |
| all sets | the usual ones | continuous, like any other map |
| the usual ones | only $\varnothing$ and the street | continuous, like any other map |

## The road so far

![Figure 6. How to put a map to the test.](figs/06-en.svg)

Nobody has to colour the street for ever. Each open set of the street is a union of open intervals, and the moments that lead into a union are the union of the moments that lead into its parts. So it is enough to test the intervals, and in general the sets of a **basis**, the small set of building stones of Chapter 1. One can also test with **closed** sets, which are the sets whose rest is open. The street from the gate to house 2, both included, is closed: the rest begins after house 2, and each place in it has room on both sides. Whoever does not arrive in $V$ arrives in the rest, so if one inverse image is open, the other is closed.

Alice painted the rule on the back of the garden gate, where the postmen could read it.

::: {.verse}
**On the Back of the Gate**

| Don't run behind the man who walks:
| He turns, he sits, he eats, he talks.
| Stand where he ends, and paint a space
| With room around its every place,
| Then ask the clock, and let it say
| Which times have brought the man your way.
| Has each such time some room to spare?
| Then in this piece there is no tear.
| But one good piece won't clear them all:
| So try the wide, and try the small.
:::

As for the cup, one word of the question is still open. The first postman spent an hour of moments on one point, and the test did not object. A continuous map must not tear, but it may squeeze and glue as it likes. Whoever forbids glue as well must ask for more, and we shall do so in tale 2.3.

First there was something more urgent. Alice counted what a day in Topolia is made of: people who walk, clocks that turn, dough that rises. Each of them is a map, and each has more open sets than there is blue paint. Must one begin again with every single one?

## The mathematical secret

> Let $X$ and $Y$ be topological spaces and $f:X\to Y$ a map.
>
> **Continuous:** $f^{-1}(V)$ is open in $X$ for each open set $V$ of $Y$.
>
> **Four ways to say it.** These statements hold together or fail together:
>
> 1. $f$ is continuous.
> 2. $f^{-1}(F)$ is closed in $X$ for each closed set $F$ of $Y$.
> 3. $f$ is continuous at each point $x$: each open set $V$ around $f(x)$ has an open set $U$ around $x$ with $f(U)\subseteq V$.
> 4. $f^{-1}(B)$ is open for each set $B$ of a basis of $Y$.
>
> **Two extremes:** if $X$ is discrete or $Y$ is indiscrete, each map $X\to Y$ is continuous.

How to read the signs: $\{x\in X: f(x)\in V\}$ is the set of all $x$ in $X$ for which $f(x)$ is in $V$. The set $f(U)$ is the **image** of $U$, all the places that $f$ reaches from $U$, and $\subseteq$ says "is a part of". Many books say **neighbourhood** in line 3. A neighbourhood of $x$ is any set that contains an open set around $x$. The proof uses that an inverse image respects everything one does with sets:

$$\begin{aligned}f^{-1}\Bigl(\bigcup_i V_i\Bigr)&=\bigcup_i f^{-1}(V_i),\\ f^{-1}\Bigl(\bigcap_i V_i\Bigr)&=\bigcap_i f^{-1}(V_i),\\ f^{-1}(Y\setminus V)&=X\setminus f^{-1}(V).\end{aligned}$$

Here $\bigcup$ puts sets together, $\bigcap$ keeps what they share, and $Y\setminus V$ is everything in $Y$ outside $V$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Inverse image $f^{-1}(V)$ | Alice waits beside the blue paint | Ask who arrives |
| Continuous map | Each arrival leaves some room for the start | Say "no tear" without a tape |
| Not with images | The postman at his lunch | Avoid a test that good maps fail |
| A list is enough | The dolls on the stairs | Test maps where nothing is near or far |
| Continuity at a point | 2 o'clock, and only 2 o'clock | Find the place of the tear |
| Discrete, indiscrete | Oliver saves the postman | See that the lists decide too |

## Think about it

1. Alice paints three other pieces of the street, all without their ends: from $0$ to $1$, from $3$ to $5$, and from $4$ to $6$. Which of them catch the second postman?
2. A shop has only two rooms, $0$ and $1$, and its open sets are $\varnothing$, $\{1\}$ and $\{0,1\}$. There are four maps from the shop to itself. Which are continuous?
3. Test the second postman with a closed set: the street from the gate to house 2, both included. What do you see?

::: {.answers}
**Answers.** 1. Only the second. He is there from 2 o'clock to 3 o'clock, with 2 o'clock itself. In the first piece he is from noon to 1 o'clock without the ends. In the third he is from 2 o'clock to 4 o'clock without the ends, because house 4 does not belong to the paint, so the tear stays unseen. 2. Three of them: the one that leaves everything in its place and the two that send both rooms to one room. The exchange fails, because only $0$ goes to $1$, and $\{0\}$ is not open. 3. He is there from noon up to 2 o'clock, but at 2 o'clock itself he is at house 4. This set of moments is not closed, because its rest is not open: the rest begins with 2 o'clock itself, and 2 o'clock has no room before it there. The tear is caught again.
:::

## History notes

**From one point to all sets.** Felix Hausdorff's book of 1914 gave spaces without a ruler their rules, and in it he defines a continuous map at one point: for each neighbourhood of the place where $a$ arrives there must be a neighbourhood of $a$ whose image lies inside. Two pages later comes a theorem. The map is continuous exactly when each open set of the target has an open inverse image, or each closed set a closed one. So the two ways in which Alice may ask, about 2 o'clock or about the whole blue piece, stand in the same chapter. Many books today begin with the theorem and call it the definition.

*Source: F. Hausdorff, Grundzüge der Mengenlehre, Veit, Leipzig 1914, Chapter IX, § 1, p. 359 and 361.*
