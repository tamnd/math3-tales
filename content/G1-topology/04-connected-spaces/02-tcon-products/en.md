---
title: The Organ with Endless Stops
form: 2
quote: "I have checked five rods, and I trust the rest. There are rather a lot of them."
by: "The kind inspector, going home at four"
---

The builder of the chapel organ had been paid by the rod, and nobody had written into the contract when he had to stop. So the row of rods runs along the wall, leaves the chapel by a hole that was made for it, crosses the garden, and has not ended yet at the horizon. Each rod, or stop, as organists say, can be pushed down or pulled up to any height, and the sound changes with it. The King sat on the bench and played with both hands and one elbow. Alice liked it, and the pigeons did not.

He had seen by now that a kingdom cannot be cut. But an organ is not a kingdom. He wanted to put each way of setting the rods either under Music or under Noise, so that both names were used and a small slip of the hand never turned the one into the other. Two rods, he admitted, might give trouble. But here there was no end of rods, and with so much space to choose from, should there not be a cut somewhere?

## A setting is one point

Give each rod a number for its height, $0$ in the middle, more when it is pulled up and less when it is pushed down. A **setting** tells the height of all rods at one moment. With two rods a setting is a pair such as $(1,2)$, and a pair is one point of a plane. So all the settings together are a space, and the hand of the King, when it moves the rods, takes a walk in it.

![Figure 1. The setting of an organ with a row of rods that does not end. The number under each rod is its height.](figs/01-en.svg)

| Rods | A setting | The space of all settings |
|---|---|---|
| $1$ | $x_1$ | the line $\mathbb R$ |
| $2$ | $(x_1,x_2)$ | the plane $\mathbb R\times\mathbb R$ |
| $3$ | $(x_1,x_2,x_3)$ | the space of a room |
| an endless row | $(x_1,x_2,x_3,\dots)$ | nobody has a drawing of it |

A space that is made in this way, one place from each of several spaces, is called their **product**. The spaces that go into it are its factors. Here each factor is a line, but a factor can be any space.

The King's two names are the flags that we met in the map room. Each resident had a red or a blue flag, and round each resident there was a little room in which all flags had his colour. A country is **connected**, in one piece, if this rule allows only one colour. Now the residents are settings, blue is Music and red is Noise. The question is whether the product is connected.

## One rod at a time

Begin with two rods. The setting $(-1,1)$ is Music. What is $(2,3)$? Do not touch the second rod, and pull the first one up from $-1$ to $2$. The settings that you pass are the points of a level line in the plane, which is a line like any other. A line is connected, so the flag at its end is the flag at its beginning. Now leave the first rod alone, and pull the second from $1$ to $3$. This is an upright line, and again the flag stays the same. So $(2,3)$ is Music, and so is every other setting.

![Figure 2. From one setting of two rods to another. First only the first rod moves, then only the second. The dashed edge belongs to an open rectangle, a small room round a setting.](figs/02-en.svg)

What did we use? That the first factor is in one piece, and that the second one is. And one thing more, which is easy to miss. A connected line permits only one colour if the flags keep the rule on this line. But the flags of the King keep it in the plane, where the rooms are flat pieces. Do they keep it on the level line too? Yes, because a small room round a setting contains a rectangle, and a rectangle cuts a stretch out of the level line. All its flags agree, so those on the stretch agree.

Nowhere did it matter that a rod moves on a line. If both factors are connected, one changes the first place, then the second, and the flag stays the same both times. So the product of any two connected spaces is connected.

It holds for lists too. Take two rods of a cheap sort. Each has only the two places $H$ and $C$, the hall and the cupboard from the map room, and the open sets are $\varnothing$, $\{H\}$ and $\{H,C\}$. The product has four settings. In a product of two spaces the open sets are the boxes, an open set of the first times an open set of the second, and whatever can be put together from boxes. Here there are five boxes: $\varnothing$, $\{HH\}$, $\{HH,HC\}$, $\{HH,CH\}$ and all four settings. The third and the fourth together give one more open set, and that makes six.

| Two rods | Number of open sets | The open sets | A cut |
|---|---|---|---|
| both of the sort $H$, $C$ | $6$ | $\varnothing$, $\{HH\}$, $\{HH,HC\}$, $\{HH,CH\}$, $\{HH,HC,CH\}$, all four | none, since each of them except $\varnothing$ contains $HH$ |
| one of the sort $H$, $C$ and one switch | $9$ | among them $\{H0,C0\}$ and $\{H1,C1\}$ | switch off, switch on |

![Figure 3. On the left two rods of the cheap sort. The red bubble in the form of an L is put together from two boxes. On the right one of the rods is a switch, and the settings fall into two open parts.](figs/03-en.svg)

In the second line one chooses an open set of the rod for "off" and another for "on". There are three to choose from each time, so that makes $3\cdot3=9$. This line is a warning. A switch has the two places $0$ and $1$, and each of them alone is open. It is in two pieces, and one switch is enough to cut the whole organ: Music is "off", and Noise is "on". You cannot hide a factor in two pieces among good ones. If the product is connected, and has at least one setting in it, then each factor is connected. To see it, look at one rod only. The map that sends a setting to the height of this rod is continuous. Each place of the rod occurs in some setting: take the setting that we have, and put this rod there. So the factor is the image of the whole product, and the image of a connected space is connected.

::: {.verse}
**One Rod at a Time**

| The first rod rose, the rest stood still.
|     The flag stayed as before.
| The second followed with a trill,
|     Then third and fourth and more.
|
| With ten I finished before tea,
|     With ninety, late in May.
| But with the endless row I'd be
|     Here still on Judgment Day.
:::

## The rods that are never reached

With three rods, or a thousand, the method is the same and only takes longer. With the endless row it has a hole, and Alice found it. Begin with silence, where all rods are at $0$. After ten steps ten rods have been moved, after a thousand steps a thousand. At each moment only finitely many rods are away from $0$. The setting $(1,1,1,\dots)$, with each rod at $1$, is never reached. Let $D$ be the set of all settings with only finitely many rods away from $0$. Each setting in $D$ has the flag of silence. For the others we know nothing.

Oliver said that the King would have his cut there. But is it possible for $D$ to be blue while a setting outside $D$ is red? The setting $(1,1,1,\dots)$ has a little room of its own colour. So all depends on this: is there somebody of $D$ in that room?

We must say what a room is when there are infinitely many rods. In the **product topology** it is given by an inspector with a short list. He writes down finitely many rods, and for each of them how far it may be from where it should be. The other rods he does not look at. His list may have three rods or three million, but it ends.

![Figure 4. The inspector looks at the rods 1, 3 and 6 only, and there he has put open gates round the height 1. Alice moves these three rods and leaves the rest at 0.](figs/04-en.svg)

Alice read the list upside down from the other side of the desk. If he looks at the rods $1$, $3$ and $6$, she puts these three at height $1$ and leaves the rest at $0$. That is a setting in $D$, and it passes. It works for each list, because each list is finite. So each room round $(1,1,1,\dots)$ has somebody of $D$ in it, and the room has only one colour. In the map room we said: a place that has somebody of a connected set in each of its rooms gets the flag of that set. So $(1,1,1,\dots)$ is blue. For any other setting she copies the heights of the rods on the list, whatever they are, and passes in the same way. So the whole organ has one colour. **A product of connected spaces is connected**, however many factors there are.

## A stricter inspector

The King was sorry about this, and dismissed the inspector. The new one was a man of principle. He looks at each rod, all the way to the horizon and on, and for each he has a gate of its own. A room is now everything that passes all the gates. This is called the **box topology**.

And now the King can have his cut. Call a setting Music if it has a ceiling, which means one number $M$, the same for all rods, so that no rod is further than $M$ from the middle, upwards or downwards. The setting $(1,1,1,\dots)$ has the ceiling $1$. The setting $(1,2,3,\dots)$ has none, and is Noise. Let the gates allow each rod to move by less than $1$. If there was a ceiling $M$, then $M+1$ is a ceiling after the move. If there was none, there is none afterwards, for if $M$ were a ceiling after the move, $M+1$ would have been one before. So round each setting there is a room with only one colour, and both colours occur. The organ is cut.

![Figure 5. Two settings and the gates of the strict inspector. A setting with a ceiling keeps one, and a setting without a ceiling does not get one.](figs/05-en.svg)

He was delighted, for about a minute. Then he wished to raise all rods together, evenly, by a rope. Let the gate of rod $n$ reach from $-\frac1n$ to $\frac1n$, without the two ends. When the rope has lifted each rod to the height $0.15$, the first six rods are inside, because $\frac16$ is more than $0.15$. Rod $7$ is out, because $\frac17$ is less. At the height $0.01$ it is rod $100$ that is out, for its gate ends exactly there. However little you lift, some rod is out of its gate at once. So for the strict inspector this most gentle of movements is a jump, and not continuous. The kind inspector has a finite list, and among finitely many gates there is a smallest one. Whoever lifts by less than that stays inside.

![Figure 6. The rope has lifted all rods to 0.15. The gates become smaller, and rod 7 is the first one outside.](figs/06-en.svg)

| | Short list (product topology) | Every rod (box topology) |
|---|---|---|
| What makes a room | finitely many gates | a gate at each rod |
| Alice's settings in $D$ | get into every room | get into some rooms only |
| The organ | connected | cut: ceiling or no ceiling |
| All rods lifted evenly | continuous | a jump |

With finitely many rods there is no difference between the two, for then every list is finite. For an endless row it is the kind inspector whom mathematicians have engaged. With him a movement of the whole organ is continuous exactly when each rod by itself moves continuously, and that is what one wants of an organ. The reason is again the short list. Each rod on it needs some time to leave its gate. There are finitely many such times, and until the shortest of them is over, all the rods on the list are inside.

What is all this good for? A robot's arm has six joints or more, and each can take any angle between two limits. Say that there are six. One position of the arm is one point in the product of six intervals, so all the positions together are connected, and nobody has to draw a space with six directions to know it. And anything about the arm that small movements never change is the same for all positions. If on the other hand a table stands in the way, some positions are forbidden, and what is left is no longer a product. Then it may be in pieces, and one has to look.

## The road so far

![Figure 7. From two rods to an endless row.](figs/07-en.svg)

With the short list there is one colour, and this rests on three facts. One rod at a time never changes the flag. One rod at a time comes into every room, though it does not come to every setting. And a flag cannot differ from the flags in its room.

::: {.verse}
**The Strict Inspector**

| He set a gate at every rod,
|     Each smaller than before.
| The King then gave the rope a nod:
|     Up by a hair, no more.
|
| The first ones passed with room to spare,
|     The ninetieth, just so,
| And then came one for which that hair
|     Was much too far to go.
:::

The King signed the decree about ceilings all the same, and then, to show what he meant by Noise, he set the first rod at $1$, the second at $2$, the third at $3$. The twentieth went through the roof. When the dust had settled, one could see the sea through the hole, and in the sea a great many islands. Here is land that is in pieces already. How does one count the pieces, and what is a piece?

## The mathematical secret

> **Products.** For spaces $X_i$, where $i$ runs through an index set $I$, the product $\prod_{i\in I}X_i$ is the set of all families $(x_i)$ with $x_i\in X_i$. In the product topology the sets $\prod U_i$ form a basis, where each $U_i\subseteq X_i$ is open and $U_i\neq X_i$ for only finitely many $i$.
>
> **Theorem.** A product of connected spaces is connected in the product topology. If a product that is not empty is connected, then each $X_i$ is connected.
>
> **The box topology** permits $U_i\neq X_i$ for all $i$. With it $\mathbb R\times\mathbb R\times\mathbb R\times\cdots$ is not connected: the bounded sequences are an open and closed set.

The sign $\prod$ means "take one from each", as in the row of rods. The index set $I$ holds the numbers of the rods, and a family $(x_i)$ is a setting. A basis is a list of open sets from which all the others can be put together. The open sets $U_i\neq X_i$ are the gates, and "only finitely many" is the short list. A bounded sequence is a setting with a ceiling.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Product | One setting of all rods is one point | Treat many numbers as one place |
| Two factors | First one rod, then the other | Know that plane, cube and box are in one piece |
| The set $D$ | Only finitely many rods moved | Get into each room without an endless walk |
| Product topology | The inspector with a short list | All rods move continuously, so the organ does |
| Box topology | The inspector of every rod | See what breaks when the list does not end |
| Converse | One switch cuts the whole organ | Look for the factor that is in two pieces |

## Think about it

1. An organ has four rods of the ordinary kind and one switch. How many pieces has the space of its settings? And with two switches?
2. Let the strict inspector allow each rod to be less than $\frac12$ away from $1$. Is there a setting in $D$ that passes?
3. The rope lifts all rods to the height $0.3$. The gate of rod $n$ reaches from $-\frac1n$ to $\frac1n$. Which is the first rod outside?

::: {.answers}
**Answers.** 1. Two pieces, "off" and "on". For each place of the switch the four rods give a connected space. With two switches there are four pieces, one for each pair of places. 2. No. In $D$ all rods but finitely many are at $0$, and $0$ is $1$ away from $1$. So $D$ is not in every room of the box topology, and here the proof breaks. 3. Rod $4$, because $\frac13$ is more than $0.3$ and $\frac14$ is less.
:::

## History notes

**The short list met with mistrust.** Andrei Tikhonov, born in 1906, published his first paper in 1925, when he was in the middle of his studies in Moscow. By 1926 he had found the topology of the product that is named after him. The older topologist Pavel Aleksandrov remembered later "with what mistrust he met Tikhonov's proposed definition". How could such enormous neighbourhoods be any good, he had asked himself, when they differ from the whole space in only finitely many coordinates? They were good exactly for this reason. A neighbourhood that looks at finitely many rods lets a walk with finitely many moves come in, and the organ stays in one piece.

*Source: J. J. O'Connor and E. F. Robertson, "Andrei Nikolaevich Tikhonov", MacTutor History of Mathematics Archive.*
