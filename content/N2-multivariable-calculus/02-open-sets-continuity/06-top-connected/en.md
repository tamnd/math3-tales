---
title: Can They Meet?
form: 2
quote: "We could not see each other for three days. Since we can, we have less to say."
by: "The sheep of the west, about the sheep of the east"
---

A sheep knows only one word, and for three days two of them had been saying it in turns. One lay in the west of the round meadow, at $(-50,\ 0)$. The other lay in the east, at $(50,\ 0)$. Here the numbers count steps to the east and to the north from the middle post, and the fence stands $100$ steps away from it.

Whenever the sheep in the west heard her friend, she got up, looked in the direction of the word, and walked straight ahead. And each time she came back with thistles in her wool. Round the middle post everything is thistles, out to a distance of $20$ steps, and no sheep goes right through them.

"Shouldn't we tell her?" asked Oliver.

The shepherd thought that a sheep has to find out some things for herself. But he let Alice draw a map, on which the thistles do not belong to the meadow. What is left is a ring of grass.

![Figure 1. The ring of grass round the thistles. The straight way is closed, and the way round the north is free.](figs/01-en.svg)

## What a way is

Alice wrote a way for the sheep on the back of the map. A way tells where she is at each moment. Let the time be $t=0$ when she starts and $t=1$ when she arrives. Then a **path** in a set $A$ is a continuous function $\gamma$, gamma, that gives a place $\gamma(t)$ of $A$ for each time $t$ from $0$ to $1$. Here "continuous" means that she nowhere jumps, and "in $A$" means that she stands on grass all the time. Alice took the half circle of radius $50$ round the north side:

$$\gamma(t)=(-50\cos\pi t,\ 50\sin\pi t)$$

| Time $t$ | Her place | Height there |
|---:|---|---:|
| 0 | $(-50,\ 0)$ | -3 |
| 1/4 | $(-35.4,\ 35.4)$ | 0.71 |
| 1/2 | $(0,\ 50)$ | 4 |
| 3/4 | $(35.4,\ 35.4)$ | 4.95 |
| 1 | $(50,\ 0)$ | 3 |

At each time she is $50$ steps from the middle post, and no thistle reaches so far. The heights come from the slope of tale 2.5, $h=\frac{0.6x+0.8y}{10}$. We shall need them soon.

So these two can meet. And it is the same for any two places of the ring. From the first place you go straight outwards or inwards until you are $50$ steps from the middle post, then along the circle, and then straight to the second place. A set in which any two places are joined by a path in the set is called **path-connected**.

The way straight ahead is a path too. From $a$ to $b$ it is

$$\gamma(t)=(1-t)a+tb$$

At the time $0$ this is $a$, at the time $1$ it is $b$, and at the time $\frac12$ it is the place halfway. For the two sheep the halfway place is $(0,0)$, where the thistles are thickest. A set that contains the straight way between any two of its places is called **convex**. The whole round meadow without thistles is convex. If $a$ and $b$ are at most $100$ steps from the post, then by the triangle inequality

$$\lVert(1-t)a+tb\rVert\le(1-t)\cdot100+t\cdot100=100$$

Each convex set is path-connected, for the straight way is a path. The ring shows that the reverse is wrong: it is path-connected, but not convex.

## The height on the way

That evening the two sheep stood side by side at last. They looked at each other for some time, and then each went home to her own grass.

Oliver had walked behind the sheep of the west with his measuring stick. She starts at the height $-3$ and arrives at the height $3$. "Is there a place on the way where the height is $0$?" he asked. He had not noticed one.

There must be one. The height after the time $t$ is $h(\gamma(t))$. This is a function of one number, the time, and it is continuous, because it is a chain of two continuous functions. In N1 a continuous function on an interval takes each value between two of its values. That was the **intermediate value theorem**. So at some time the height is $0$, and at some time it is $1$, and at some time it is $-\frac12$. On the half circle the height $0$ is at $(-40,\ 30)$, since $0.6\cdot(-40)+0.8\cdot30=-24+24=0$.

If she had gone round the south, she would have met the height $0$ at $(40,\ -30)$. A way with a hundred loops would meet it too. So we need not know the way. In a path-connected set a continuous function that has two values also has all values between them.

![Figure 2. Two ways on the map and their heights over the time. Both begin at -3 and end at 3, so both cross the line of the height 0.](figs/02-en.svg)

## The goat on the ridge

Behind the meadow a path runs along a ridge, so narrow that it has only two directions. One morning the goat lay down on it. The sheep that stood on the left of her stayed on the left, and those on the right stayed on the right, until the goat felt hungry in the afternoon.

When she lies down in the meadow, nobody even notices. One takes a step to the side.

![Figure 3. On a line one missing place, here the place of the goat, divides everything. The sheep come no nearer than the arrows show. In the plane one walks round it.](figs/03-en.svg)

The line $\mathbb R$ without the number $0$ is not path-connected. A path from $-1$ to $1$ would have to take the value $0$, by the theorem just now. But for $n\ge2$ the space $\mathbb R^n$ without one place is path-connected: if the straight way runs through the missing place, take a detour over some third place beside it.

::: {.verse}
**Two Sheep**

| A sheep in the west and a sheep in the east
|     Had called for three days, and the word never ceased,
| And neither could see through the thistle and dew
|     The friend that was there, and was calling her too.
|
| They met by the north, on a path like a bow,
|     And stood there, with nothing to say but hello.
| "So this," said the one, "is the face to the call."
|     "I thought," said the other, "you'd surely be tall."
:::

## The brook

In the next night it rained. The brook that runs through the meadow from the north fence to the south fence is otherwise so thin that a sheep walks through it without wetting her knees. In the morning all places with $\lvert x\rvert<10$ lay under water, some of the thistles and the middle post among them. The sheep in the west called, and the sheep in the east answered.

Can they meet now? Oliver looked for a way along the north fence and then along the south fence, and found none. But perhaps he had missed one. Alice proved it with one function. Let $f(x,y)=x$, the steps to the east. In the west $f=-50$, and in the east $f=50$. On each path from one sheep to the other $f$ would have to take the value $0$. But where $x=0$ there is water. So there is no path at all.

![Figure 4. The meadow after the rain. Each path from the west to the east would have to cross the line x = 0, and it is under water.](figs/04-en.svg)

To show that a set is path-connected, one gives the ways. To show that it is not, one looks for a continuous function that skips a value.

| The set | Is the straight way always free? | Is there always some way? |
|---|---|---|
| The round meadow | Yes, it is convex | Yes |
| The ring round the thistles | No | Yes |
| The plane without one place | No | Yes |
| The line without one place | No | No |
| The meadow after the rain | No | No |

## Sheep with hats

Against the rain the shepherd has hats. Before he hands them out, he gives each place of the grass a number, $1$ or $0$. A sheep that stands on a $1$ gets a hat, and a sheep that stands on a $0$ gets none. He chooses the numbers as he likes, but he keeps one rule: round each place there is a small circle in which all the grass has the same number.

The rule says that the function with the values $0$ and $1$ is continuous, for near each place it does not change at all. In a path-connected meadow it is everywhere $1$ or everywhere $0$. If both occurred, then on a path between them the value $\frac12$ would occur too, and this number the shepherd never gives.

After the rain he can give a $1$ to the whole west and a $0$ to the whole east. Round each place of the grass a small circle stays on its own side of the brook, so the rule is kept.

![Figure 5. The numbers of the grass after the rain, and the hats that follow from them. In each small circle the numbers are all alike, and still the two sides differ.](figs/05-en.svg)

A set is called **connected** if each continuous function on it that has only the values $0$ and $1$ is constant. So each path-connected set is connected, and the meadow after the rain is not.

For open sets the reverse is true as well: if an open set is connected, it is path-connected. To see this, choose a place $a$ in the set. Each place that a path from $a$ can reach gets a $1$, and each other place gets a $0$. Now look at the rule of the shepherd.

- Take a place with a $1$. By tale 2.1 a small disc round it lies in the set. One can walk from the place straight to all others in the disc, so they all have a $1$.
- Take a place with a $0$, and again a disc round it in the set. If a path reached some place of the disc, one could walk on straight to the middle, and the middle would have a $1$. So the whole disc has a $0$.

The rule is kept. Since the set is connected, all the numbers are the same, and $a$ itself has a $1$. So every place can be reached.

For sets that are not open this can fail. Take the curve $y=\sin\frac1x$ for $x>0$, together with the post at $(0,0)$. Near the post the curve goes up to $1$ and down to $-1$ endlessly often. The curve alone is path-connected, so all its places have the same number. Each circle round the post contains places of the curve, so the post has this number too, and the set is connected. But no path leads along the curve to the post. Just before its arrival the height of the path would have to stay close to $0$, and the curve would still send it up to $1$ and down to $-1$ again and again.

![Figure 6. The curve together with the post is connected, but no path on it leads to the post.](figs/06-en.svg)

![Figure 7. Round meadow, ring, meadow after the rain: convex, only path-connected, neither of them.](figs/07-en.svg)

## The road so far

![Figure 8. What one asks about two sheep, and what answers it.](figs/08-en.svg)

By the evening the water had gone down again. The two sheep stayed where they were. They called to each other across the thistles, each from her own side, and the shepherd said that this was how they liked it.

Tomorrow is the last day on the mountain. Alice and Oliver now know the meadow by ropes, bells, folds and steps, and they have never seen it. What will be left of all this when the fog lifts?

## The mathematical secret

> **Path:** a path in $A\subseteq\mathbb R^n$ is a continuous $\gamma:[0,1]\to A$. It joins $\gamma(0)$ and $\gamma(1)$.
>
> **Path-connected:** any two points of $A$ are joined by a path in $A$.
>
> **Convex:** for all $a$ and $b$ in $A$ and $0\le t\le1$ the point $(1-t)a+tb$ is in $A$. A convex set is path-connected, and the reverse is not always true.
>
> **Intermediate values:** if $A$ is path-connected, $f:A\to\mathbb R$ is continuous, and $c$ lies between $f(a)$ and $f(b)$, then $f(x)=c$ for some $x$ in $A$.
>
> **Connected:** each continuous function from $A$ to $\{0,1\}$ is constant. Path-connected sets are connected. For open sets in $\mathbb R^n$ the two words mean the same.

How to read the signs: $[0,1]$ is the set of all times from $0$ to $1$, with both ends. The arrow in $\gamma:[0,1]\to A$ says that each time gets a point of $A$. The braces $\{0,1\}$ hold only the two numbers $0$ and $1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Path | The sheep that goes round the thistles | Say exactly what a way is |
| Path-connected, convex | The ring of grass, the whole round meadow | Know if there is a way, and if it is the straight one |
| Intermediate values | The height 0 on every way | Find a value without knowing the way |
| A skipped value | The brook at $x=0$ | Prove that there is no way |
| Hats | 1 in the west, 0 in the east | Show that a set falls into pieces |

## Think about it

1. The two roads $x=0$ and $y=0$ cross at the middle post. Together they are the set with $xy=0$. Is it path-connected? Is it convex?
2. The set of all places with $xy=1$ is a curve with two branches. Show that it is not path-connected.
3. At the goat's post it is $7$ degrees warm, and at the post straight across from it $4$ degrees. The temperature is continuous along the fence. Show that somewhere two posts straight across from each other have the same temperature.

::: {.answers}
**Answers.** 1. It is path-connected: from each place one walks to the middle post and from there to any other place. It is not convex: halfway between $(1,0)$ and $(0,1)$ lies $(1/2,\ 1/2)$, and there $xy=\frac14$. 2. The function $f(x,y)=x$ takes the value $1$ at $(1,1)$ and $-1$ at $(-1,-1)$. The value $0$ it never takes, since $0\cdot y$ is not $1$. 3. For each place of the fence let $g$ be its temperature minus the temperature straight across. At the goat's post $g=3$, and across from it $g=-3$. The fence is a circle, so it is path-connected, and $g$ is continuous. So $g=0$ somewhere.
:::

## History notes

**Digit by digit.** In 1594 Simon Stevin published a pamphlet of six pages with a way to solve equations by trials. One of his examples is $x^3=300x+33\,915\,024$. For $x=100$ the left side is smaller than the right side, and for $x=1000$ it is larger. So he tries $200$, $300$ and $400$, and finds that the change lies between $300$ and $400$. Then he tries the tens and the ones, and comes to $324$. That two continuous sides are equal somewhere between "smaller" and "larger" is the intermediate value theorem. The last known copy of the pamphlet burned with the library of Louvain in 1914, but the text had been printed again in an edition of his works.

*Source: D. J. Struik (editor), "The Principal Works of Simon Stevin", volume II, Amsterdam 1958, pp. 475-476.*

**A village in thirty pieces.** In Baarle the border between Belgium and the Netherlands is not a line with two sides. Twenty-two pieces of Belgium lie there as islands on dry land, and eight Dutch ones as well. Sometimes the border even runs through houses. So nobody can walk from every piece of Belgium to every other without leaving Belgium. The set is not path-connected, and the people who live there cross its edge on the way to the baker.

*Source: "The Bizarre Borders of Baarle", Dutch Genealogy.*
