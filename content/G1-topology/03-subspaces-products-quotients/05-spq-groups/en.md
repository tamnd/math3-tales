---
title: The Kingdom of Symmetries
form: 2
quote: "Repaired by Oliver. Now shows twelve o'clock twice as often, at no extra charge."
by: "Label on a clock without a tip"
---

In the clockmaker's shop it was a quarter past nine, noon and twenty to four, depending on where you stood. The clockmaker had given up asking the clocks. When he wanted to know the time, he leaned out of the window and called to the baker.

The wheel stood in the window. It was a disc of brass, as smooth as a plate, and it turned on a pin. "Give it a turn of 30 degrees," said Möbius, "and then one of 60." Oliver did so. The wheel looked the same as before. Alice had expected that, and she had brought a piece of chalk. She made a dot at the top of the rim and told him to begin again. This time the dot went along, and it stopped a quarter of the way round. So the turn had done something after all, though not to the shape of the wheel. What did it do, and to what?

## Turns can be put together

Alice thought no more about the brass and only about the turns. A turn of 30 degrees and then one of 60 are together one turn, that of 90 degrees. There is a turn that does nothing, the one of 0 degrees. And each turn can be undone, by turning just as far the other way. A collection of things that you can put together in this manner is called a **group**, with one more condition: in a row of three, it does not matter which two you put together first. With 10, 20 and 30 degrees you may do 30 and then 30, or 10 and then 50.

Now look at the chalk dot. Each turn brings it to one place on the rim, and each place on the rim belongs to one turn. So the turns are a circle. They have neighbours, and they have open sets, the neighbourhoods in which each member has some room on all sides. The turns of 29 and 31 degrees are close to the turn of 30, and the turn of 359 degrees is close to the one that does nothing.

![Figure 1. Two turns make one turn. The chalk dot shows each turn as one place on the rim.](figs/01-en.svg)

The turns can do two things, then. They can be put together, and they can be near to each other. Do these two agree? Ask the clockmaker. His hand is not quite steady. When he wants 30 degrees, he gets something between 29 and 31, and when he wants 60, he gets something between 59 and 61. The two together lie between 88 and 92. If somebody asks for a finer result, he only has to be finer in both parts. That is the first condition: the map that sends a pair $(g,h)$ to $gh$ is continuous on the product $G\times G$, where a pair has room if both of its parts have room.

The second condition says the same for undoing. The map that sends $g$ to $g^{-1}$ is continuous. If you were nearly right with the turn, you are nearly right with the way back. A group with open sets that keeps both conditions is called a **topological group**.

## A line with room on one side

Is the second condition not given for free? Oliver thought so, and for the usual line he was right. Professor Abel had come along to have his spectacles mended, and he took the numbers and gave them another list of open sets. In his world the small pieces are the half-open ones, $[a,b)$. The first point is in, and the last one is not. A resident of this world is content if there is some room on the right.

Put two numbers $x$ and $y$ together, that is, add them. If $x$ goes a little to the right and $y$ too, then so does $x+y$. The first condition holds. Now undo. The number that undoes $x$ is $-x$, and when $x$ goes a little to the right, $-x$ goes a little to the left. There nobody has any room. All numbers whose opposite lies in $[0,1)$ form the piece $(-1,0]$, and in it the point 0 has nothing on its right. So that piece is not open, and undoing is not continuous.

![Figure 2. Professor Abel's pieces have room on the right. Undoing turns such a piece over, and then the room is on the wrong side.](figs/02-en.svg)

| World | Two together | Undone | Topological group? |
|---|---|---|---|
| the turns of a wheel | one turn after the other | back by the same angle | yes |
| the line of numbers | $x+y$ | $-x$ | yes |
| the numbers without 0 | $xy$ | $1/x$ | yes |
| steps in the plane | the two steps in a row | the same step backwards | yes |
| the line with pieces $[a,b)$ | $x+y$ | $-x$ | no, undoing fails |

For this small price a topological group gives a great deal. Choose one member $g$ and let it follow all the others: each $x$ goes to $gx$. (Mathematicians write the last move first, so $gx$ is first $x$ and then $g$.) This map is continuous, and so is the way back, which lets $g^{-1}$ follow. So it is a homeomorphism of the whole group, and it brings the member that does nothing to the place of $g$. Whatever you can see near one point, you can see near each other point. The wheel has no first place. The road with the two inns can never be a topological group, whatever you do with it. The blue inn cannot be kept apart from the orange one, but milestone 1 can be kept apart from every other point. So there are two kinds of points on that road, and a group has only one.

## The tape round the wheel

Oliver had a tape in his pocket with the numbers on it, a present from an uncle who measured things. It was long. For this tale we take it as endless on both sides. He laid it round the wheel, and the rim was just as long as the piece from 0 to 1. So 1 came to lie on 0, and then 2 did, and 3, and on the other side $-1$.

Put a finger on 0.3. Under it, one on top of the other, lie 1.3 and 2.3 and $-0.7$ and all other numbers that are a whole number of steps away. The whole numbers are a group, written $\mathbb Z$, and they move the tape: the number $n$ pushes each $t$ to $t+n$. All the places to which a point is brought in this way are called its **orbit**. For the orbit of a planet you may think of a path. Here it is a row of separate dots, and nobody travels from one to the next.

Now let each orbit be one point. That is a quotient, as with the glue. The new world is called the **orbit space**, and here it is written $\mathbb R/\mathbb Z$:

$$\mathbb R/\mathbb Z\;\cong\;S^1$$

The same circle was made some days ago from the string $[0,1]$ and a drop of glue. That circle had a seam, and half a pond at the seam was open on the string but not on the circle. On the tape that cannot happen. Half a pond such as $[0,0.1)$ is not open on the tape either, since the tape goes on to the left of 0. Colour any open piece $U$ of the tape. Which numbers lie on the same places of the rim? The piece $U$, and all its copies, pushed by 1, by 2, by $-1$ and so on. Each copy is open, for a push is a homeomorphism. All of them together are an open set, so the image of $U$ is open in the new world. With orbits it is always so, and for the same reason: the map to the orbit space is an open map.

![Figure 3. The orbit of 0.3 is one place on the rim. A blue piece of the tape and all its copies are one open arc. The numbers run round the rim against the clock, starting at the right.](figs/03-en.svg)

The floor of the shop was laid with square tiles, all alike. The whole steps in two directions form a group as well, written $\mathbb Z^2$. The cat walked across, and at each step Alice looked only at the place within the tile. When the cat left a tile on the right, it came in on the left of a tile that looked just the same. If all equal places are one point, the floor becomes a single tile whose opposite sides are glued: $\mathbb R^2/\mathbb Z^2$ is the torus.

![Figure 4. The orbit of a spot on an endless floor has one point in each tile. One tile with arrows is the whole orbit space.](figs/04-en.svg)

## The clock that lost its tip

The clockmaker let each of the children repair one clock. Oliver chose a clock with only one hand. There was a spike on the end of the hand, and he took it for rust and filed it off. Then he set the clock, carried it home, and put it beside his bed. When he opened his eyes, the hand stood straight up. He came downstairs, sat down at the table, tied on his napkin and asked for lunch. It was six in the morning.

::: {.verse}
**Lunch at Six**

| There was a spike upon the hand.
|     He thought it looked like rust.
| He filed it off, and wiped the stand,
|     And blew away the dust.
|
| At six the hand stood bolt upright.
|     "It's twelve," he said, "it's noon!"
| He tied his napkin, clean and white,
|     And called for fork and spoon.
|
| The Professor came in cap and gown,
|     His candle burning low.
| "The hand is up. The hand is down.
|     And which, we do not know."
|
| A hand that has no tip, they say,
|     Goes round in half the time.
| It shows you twelve four times a day,
|     And all without a chime.
:::

The hand reaches equally far on both sides of the pin. Without the tip you cannot tell the direction $z$ from the opposite direction $-z$. The group behind this has only two members, "do nothing" and "half a turn", and we write them $1$ and $-1$. Each orbit has two points.

| Hours that look alike | 12 and 6 | 1 and 7 | 2 and 8 | 3 and 9 | 4 and 10 | 5 and 11 |
|---|---:|---:|---:|---:|---:|---:|
| Angle of the hand | 0°, 180° | 30°, 210° | 60°, 240° | 90°, 270° | 120°, 300° | 150°, 330° |
| Twice the angle | 0° | 60° | 120° | 180° | 240° | 300° |

Half of the points are gone. Do we now have half a circle, with two ends? Look at the last line of the table. The two ends of a hand are 180° apart, and twice that is a whole round, so twice the angle is the same for both. From 12 to 6 the hand passes through all the positions that we can tell apart. At 6 it has arrived where it started. Twice the angle goes once round, from 0° up to 360°, and no two orbits get the same number. So $S^1/\{\pm1\}$ is a whole circle again, and Oliver's clock goes round it twice as fast.

![Figure 5. Left, the clock without a tip at 2 and at 8. Right, the circle of all positions that can be told apart: six hours, once round.](figs/05-en.svg)

## The pot falls over

Will a group always leave us a good world? While they were packing up, Möbius's pot of glue fell over on the tape. This was a thorough sort of glue. It joined any two numbers that differ by a fraction, and not only by a whole number. The fractions form a group too, the **rational numbers** $\mathbb Q$. What does $\mathbb R/\mathbb Q$ look like?

Take any small piece of the tape, for example the one from 0.50 to 0.51, and any number, for example $\sqrt2=1.41421\dots$ Push the number by the fraction $-0.91$, and it lands at $0.50421\dots$, inside the piece. Fractions lie so close that this works for each number and each piece. So each open piece, however short, has a member of each orbit in it. An open set of the new world is either empty or everything. There are endlessly many points, and nobody can be told from anybody else by a neighbourhood.

![Figure 6. Fractions lie everywhere, so each number can be pushed into the blue piece by a fraction. In the new world the piece is everything.](figs/06-en.svg)

It is the old trouble with the hem. The fractions are not closed in the line: 1.4 and 1.41 and 1.414 are fractions, and they go to $\sqrt2$, which is not one. The whole numbers are closed. When the numbers that push are a closed set of the line, any two points of the new world can be kept apart by neighbourhoods. We state that here without the proof.

| World | What moves it | Orbit of a point | Orbit space |
|---|---|---|---|
| the line | whole steps | 0.3, 1.3, 2.3, $-0.7$ and so on | circle |
| the plane | whole steps in two directions | the same spot on each tile | torus |
| the circle | half a turn | the two ends of a hand | circle |
| the line | all fractions | numbers in every piece, however short | a world with two open sets |

## The road so far

![Figure 7. From a turn of the wheel to the last question of the tailor.](figs/07-en.svg)

So the turn does nothing to the shape of the wheel, and it moves each point of the rim. And all the turns together are a circle again. The clockmaker wiped the chalk off the rim, and the wheel hummed as it ran down:

::: {.verse}
**The Song of the Wheel**

| Turn me thirty, turn me more,
| I am what I was before.
| Every turn can be undone,
| Two together make but one.
|
| Wind a tape around my side,
| Endless long and one thumb wide:
| Nought and one and two and three
| Share a single place on me.
|
| Look at me and you will find
| No first place of any kind.
| What is true of here, I swear,
| Is as true of everywhere.
:::

On the way home Möbius counted the things in his bag. He would travel on tomorrow. There was one thing that he had not shown them yet, he said, because it had cost him a night's sleep when he was an apprentice. For days he had taught them to glue. Now they should take a Möbius strip and cut it in two, all along the middle. How many pieces would there be?

## The mathematical secret

> **Topological group:** a group $G$ with a topology for which $G\times G\to G$, $(g,h)\mapsto gh$, and $G\to G$, $g\mapsto g^{-1}$, are continuous.
>
> **Translations:** for each $g\in G$ the map $x\mapsto gx$ is a homeomorphism of $G$. The neighbourhoods of $g$ are the sets $gN$, where $N$ is a neighbourhood of the neutral element $e$.
>
> **Orbit space:** let $G$ act on a space $X$ by homeomorphisms. The orbit of $x$ is $\{g\cdot x : g\in G\}$, and $X/G$ is the set of all orbits with the quotient topology.
>
> **The orbit map is open:** if $U\subseteq X$ is open, then $q^{-1}(q(U))=\bigcup_{g\in G}g\cdot U$ is open, and so $q(U)$ is open.
>
> **Examples:** $\mathbb R/\mathbb Z\cong S^1$, $\mathbb R^2/\mathbb Z^2\cong S^1\times S^1$, and $S^1/\{\pm1\}\cong S^1$.

How to read the signs: $gh$ is "both together", $e$ is the member that does nothing, and $g^{-1}$ undoes $g$. If the group is written with $+$, these are $g+h$, $0$ and $-g$. That $G$ acts on $X$ means that each $g$ moves the points of $X$ by a homeomorphism, $x$ to $g\cdot x$, that $e$ leaves all points where they are, and that $gh$ moves them as $h$ and then $g$ do. The big sign $\bigcup$ is the union of all copies $g\cdot U$.

The tape is wound by $w(t)=(\cos2\pi t,\sin2\pi t)$. Two numbers land on the same place exactly when their difference is a whole number. The map is continuous, and it sends open pieces to open arcs, so it is a quotient map. For the clock we use the map that doubles the angle, $(\cos a,\sin a)\mapsto(\cos2a,\sin2a)$. It sends only a direction $z$ and its opposite $-z$ to the same place. If you know complex numbers, you can write it as $z\mapsto z^2$.

A hand without a tip is a straight line through the centre. The space of all lines through the centre of a plane is called $\mathbb RP^1$, and we have found that it is a circle. The lines through the centre of our space make $\mathbb RP^2=S^2/\{\pm1\}$. That is the projective plane, which we know as a sheet with arrows.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Group | Two turns make one, and each can be undone | Calculate with movements |
| Topological group | The hand that is not quite steady | Know that small errors stay small, forwards and backwards |
| The line with pieces $[a,b)$ | Room on the wrong side | Remember that both conditions must be tested |
| Translation | The wheel has no first place | Study one point and know them all |
| Orbit | The dots under the finger | Collect the places that a group makes alike |
| Orbit map is open | Copies of a blue piece | Find open sets without looking for seams |
| $\mathbb R/\mathbb Q$ | The pot falls over | Remember that a quotient can lose all neighbourhoods |

## Think about it

1. Let the group $\{1,-1\}$ move the line by $x\mapsto-x$. What is the orbit of 3, what is the orbit of 0, and which world is the orbit space?
2. In the whole numbers with addition, call a set open if it is empty or if it misses only a finite number of points. Undoing is continuous there. Is adding?
3. A clock with one hand has numbers from 1 to 12, but somebody has replaced the hand by a star with three equal spikes at equal angles. How many hours now look alike? How long does the star need until it looks as at the start?

::: {.answers}
**Answers.** 1. The orbit of 3 is $\{3,-3\}$, and the orbit of 0 is 0 alone. Fold the line at 0, and each orbit is one point of the half line $[0,\infty)$. That is the orbit space. 2. No. The set of all numbers without 0 is open. Take $m+n=1$, for example. Around $m$ and $n$ there are open sets $U$ and $V$, and each misses only a finite number of points. So there is a number $k$ in $U$ with $-k$ in $V$, and $k+(-k)=0$ is not allowed. No choice of $U$ and $V$ works. 3. Three hours look alike, for example 12, 4 and 8, because a third of a round is four hours. After four hours the star looks as at the start. The orbit space is a circle once more.
:::

## History notes

**One notion, two names.** The words "topological group" were coined by David van Dantzig. They appear in a paper of 1930 in the journal Fundamenta Mathematicae. In a footnote he says that the notion is essentially the same as that of a "limesgruppe", a limit group, which Otto Schreier had introduced in 1925. Schreier worked in Hamburg. In his first year there he had a post but no salary, and he lived on the support of his parents. He died in 1929 at the age of 28. Of the two names, we use the later one.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter T, and "Otto Schreier", MacTutor History of Mathematics.*
