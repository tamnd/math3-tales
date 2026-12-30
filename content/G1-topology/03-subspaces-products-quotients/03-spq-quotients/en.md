---
title: Places That Become One
form: 2
quote: "I guard two borders and have one chair. It has always been enough."
by: "The only customs officer of the kingdom"
---

There is a kingdom with two customs houses on the map and one customs officer in the world. He is not overworked. The house in the west and the house in the east are the same house, so when he sits down in one of them, he has sat down in the other.

Möbius had pinned the map of this kingdom to the wall. It was a rectangle, and it had nothing on the back. "Whoever leaves in the east comes in at the same height in the west," Alice read once more. She let a finger walk to the east border and set it down again in the west. On the map her finger had jumped across the whole country. But the officer had seen only one traveller, and he had taken one step through one door. Which of the two is right?

Möbius took the map from the wall, opened his pot of glue, and rolled the paper up until the west border lay on the east border. Now the finger could walk on without a jump. There was no need for a secret passage on the back.

![Figure 1. The two arrows show what is glued to what. After the glue there is one seam, and the two customs houses are one.](figs/01-en.svg)

The glue says which points count as the same. Mathematicians write $x\sim y$ for this. All points that count as one form a **class**. A point in the middle of the kingdom is alone in its class, and the class of the customs house has two points of the map. The classes are the points of the new world, which is written $X/{\sim}$ and is called a **quotient space** of $X$. The map $q$ sends each point of the paper to its class. It does not move anything. It only says where you are.

## The pond at the border

Points alone do not make a world. We need the open sets, the neighbourhoods in which each resident has some room on all sides. At the east border of the map was the half of a round pond, and Oliver put his finger on it. "On the map this half is open," he said. "The border is where the paper stops, and nobody can ask for room outside the paper." That is what we learned from the pair of scissors, and it is right for the paper.

Is it also open in the kingdom? Ask a frog that sits on the border. After the glue, the frog has the west behind it, and there the land is dry. The frog has no room on that side. Only when the other half of the pond lies at the same place on the west border can the frog swim in all directions.

![Figure 2. On the left, half a pond: in the kingdom it is not open. On the right, two halves that meet at the seam: this pond is open.](figs/02-en.svg)

So we have the rule. Take a set $V$ in the new world, and look on the paper for all the points that it was made from. They form the set $q^{-1}(V)$. If this set is open on the paper, then $V$ is open in the new world, and otherwise it is not. The list of these sets is the **quotient topology**.

It is the longest list for which $q$ is continuous, which means that each open set of the new world, looked up on the paper, is open there. With a product we wanted the shortest list, and here we want the longest. That is no whim. The shortest list would have been the empty set and the whole kingdom, and then no two residents could be told apart by a neighbourhood. The glue should join what it joins and nothing more.

A gluing need not be gentle, as you see when Möbius turns the pot over the line of numbers. He glues all numbers below 0 into one point, called "low", and all others, with 0 among them, into one point, called "high". The new world has two points, so we can go through all sets.

| Set in the new world | Made from | Open on the line? | Open in the new world? |
|---|---|---|---|
| empty | nothing | yes | yes |
| low | $x<0$ | yes | yes |
| high | $x\ge0$ | no, 0 has no room on its left | no |
| both | the whole line | yes | yes |

This is the small world from the ice cream shop, with "low" for $a$ and "high" for $b$. Whoever wants a neighbourhood of "high" gets "low" as well. The line is as well-behaved a world as you could wish for, and its quotient is an odd one.

## The string gets its last point back

You may remember a string without its last point that Möbius had laid round a brass ring. It covered the ring once, and still it was not a copy of the ring, because on the string the points 0 and $0.95$ were at the two ends, and on the ring they were neighbours.

Take a string that has both its ends, $[0,1]$, and put a drop of glue on 0 and 1. What is a neighbourhood of the glued point? It must hold a little of the beginning, because 0 was there, and a little of the end, because 1 was there. On the ring it is just the same. The string with this drop of glue is a true copy of the circle, which has the name $S^1$:

$$[0,1]/(0\sim1)\;\cong\;S^1$$

The sign $\cong$ says that the two are homeomorphic: point for point and open set for open set, they agree. A clock does this every day. On a list of hours, 0 and 12 are two entries. On the dial they are one place, and nobody has ever seen the hand jump there.

![Figure 3. A neighbourhood of the glued point is made of a little beginning and a little end. On the ring it is one piece.](figs/03-en.svg)

How can we be sure that nothing else has gone wrong? By a rule that is good for every quotient. Suppose that the kingdom wants a weather map. If somebody writes a temperature at each point of the paper, is this a temperature in the kingdom? Only if the west border and the east border say the same at the same height, or else the officer would have to wear his coat and take it off at once. If they agree, the temperature passes down to the kingdom. And if it was continuous on the paper, it is continuous there, with nothing left to prove, since the open sets of the kingdom were chosen by looking at the paper.

The walk round the ring, $w(t)=(\cos2\pi t,\sin2\pi t)$, is such a map: $w(t)$ is the place that you reach after the part $t$ of one full round. It gives 0 and 1 the same place, and no other two points. So it passes down to a continuous map from the glued string to the ring, one to one and onto. The way back is continuous too. This is because the string has both of its ends, and the proof belongs to the chapter on compact spaces. We borrow it here.

## Four sheets with arrows

Then Möbius cut four equal sheets and drew arrows on their sides. Two sides with the same colour are to be glued, and in such a way that the arrows point the same way. "The same paper four times," he said, "and four worlds."

![Figure 4. The same sheet four times. Two sides of one colour are glued so that their arrows agree. Grey sides stay free.](figs/04-en.svg)

The first sheet is our kingdom, a **cylinder**. On the second sheet, one arrow points up and the other down. You must give the paper a half turn before the arrows agree, and you get a **Möbius strip**. On the third sheet all four sides have partners. Roll it into a tube, then bend the tube until its two ends meet. Paper creases there, but rubber does it well, and you hold a **torus**, the skin of a ring-shaped cake. All four corners of the sheet have become one single point, since the orange glue joins left to right and the blue glue joins top to bottom. The fourth sheet looks almost like the third, but one arrow has been turned about. We shall come to it when Oliver has found the glue.

![Figure 5. The four worlds after the glue. The Klein bottle has to pass through itself, because our room has no space for it: the red ring marks the place.](figs/05-en.svg)

First there was painting to be done. "One side each," said Alice, "that is fair." She took blue for the front of the Möbius strip, and Oliver took orange for the back. They began at the same place, back to back with the paper between them, and went off in opposite directions. On a cylinder they would never have met again. Neither of them crossed an edge. Half way round, they stood nose to nose.

::: {.verse}
**The Painters of the Paper Strip**

| "You take the back, I take the front,"
|     Said Alice. "Fair is fair."
| They both set out with pot and brush
|     And lots of strip to spare.
|
| She never crossed an edge, not once,
|     And nor, he swore, did he.
| So she went on, and he went on,
|     As careful as can be.
|
| Then round the bend there came a brush,
|     And after it a nose.
| "You're on my side!" said both of them,
|     And dripped on both their toes.
|
| They went along the strip again,
|     They turned it, and they tried
| To find the spot where his began.
|     There is no second side.
:::

Half of the paper was still white, and nobody could say whose half it was. Möbius told them that one painter with one pot could have done it all, in two rounds, without crossing an edge. The strip has only one side. It has only one edge as well: run a finger along it, and you come back to the start after two rounds, when you have touched everything that looked like two edges.

![Figure 6. Above, the strip laid flat: what leaves at 1 on the right comes in at 1 on the left. Below, the two rounds of a brush in one line. The painters meet when each has gone half a round, and half of the paper is still white.](figs/06-en.svg)

| Sheet | How it is glued | Edges that are left | Sides for a painter |
|---|---|---:|---:|
| Cylinder | one pair, arrows alike | 2 | 2 |
| Möbius strip | one pair, one arrow turned | 1 | 1 |
| Torus | two pairs, both alike | 0 | 2, inside and outside |
| Klein bottle | two pairs, one arrow turned | 0 | 1 |

Edges belong to the world itself. Sides are counted in a room, as the painter finds them. On the Klein bottle she keeps to her sheet of paper, even where the tube will run through its own wall.

## A world without room

The fourth sheet is a **Klein bottle**, and Oliver meant to have one before supper. He rolled the sheet into a tube. So far it was a torus. But now the arrows on the two ends ran against each other, and however he bent the tube, they did not agree. One end has to come to the other from the inside, and to get inside it must go through the wall. After an hour he had used up the sheet, and there was glue in his hair.

He had made no mistake. It has been proved that nobody can put a Klein bottle into our three dimensions without letting it cross itself. The proof is too long for this book. But is it still a world? Look at what we need for one: a list of points and a list of open sets. The sheet with its arrows gives us both. No glue has to dry for that.

There is even a place where it fits. Draw a figure eight on a sheet of paper, and the line must cross itself. In a room you lift one strand a little over the other, and the crossing is gone. The tube of the Klein bottle does the same with one dimension more. Give each point four numbers, three for the place and one for the hour. Where the tube goes through the wall, let the wall have hour 0 and the tube hour 1. Wall and tube are one surface, so the hour must not jump: it rises little by little along the tube before that place, and falls again after it. Then no two points have the same four numbers.

![Figure 7. The figure eight crosses itself on paper and not in a room. In four dimensions the Klein bottle has the same way out.](figs/07-en.svg)

## The road so far

![Figure 8. From one door in two places to a bottle without room.](figs/08-en.svg)

So the officer is right. The jump was on the paper and never in the kingdom. While Oliver was washing his hair, Möbius cleaned the brush and sang to the pot:

::: {.verse}
**The Song of the Glue Pot**

| Put glue on this and glue on that
|     And press them, one, two, three.
| What were two points a while ago
|     Are one, as you can see.
|
| A frog that lives upon the seam
|     Wants water left and right.
| If half the pond is all there is,
|     It dives, and gets a fright.
|
| Two arrows running side by side
|     Will make a tube, no more.
| Turn one about: the strip has lost
|     The back it had before.
:::

For supper there was soup. Professor Abel had put a second bowl upside down on the first one, rim to rim, to keep it warm. Möbius looked at the two bowls so long that it did not help. Until now he had always glued a sheet to itself. But what if the two edges belong to two different things?

## The mathematical secret

> **Quotient topology:** let $\sim$ be an equivalence relation on a space $X$, and let $q:X\to X/{\sim}$ send each point to its class. A set $V\subseteq X/{\sim}$ is open if and only if $q^{-1}(V)$ is open in $X$. It is the finest topology for which $q$ is continuous.
>
> **Quotient map:** a map $f:X\to Y$ onto $Y$ for which $V$ is open exactly when $f^{-1}(V)$ is open. Then $Y$ is the quotient of $X$ in which points with the same image are glued.
>
> **Maps out of a quotient:** if $g:X\to Z$ is continuous and $g(x)=g(x')$ whenever $x\sim x'$, there is exactly one map $h:X/{\sim}\to Z$ with $h\circ q=g$, and $h$ is continuous.
>
> **Test:** a continuous map from $X$ onto $Y$ that is open or closed is a quotient map.
>
> **Collapse:** $X/A$ is the quotient in which all points of $A$ are one point and nothing else is glued.

How to read the signs: an equivalence relation is a rule of sameness that behaves well. Each point is the same as itself, the order of the two points does not matter, and if $x$ is the same as $y$ and $y$ as $z$, then $x$ is the same as $z$. The set $q^{-1}(V)$ holds all points of $X$ that $q$ sends into $V$. Finest means with the most open sets. A map is open if it sends open sets to open sets, and closed if it sends closed sets to closed sets. The test works because $f$ is onto: then $f$ sends $f^{-1}(V)$ back to $V$ and nothing else.

A sheet with arrows can be written as a word. Start at the lower left corner and go round against the clock. Write $a$ or $b$ for a side whose arrow goes with you, and $a^{-1}$ or $b^{-1}$ for one that goes against you. With $a$ for blue and $b$ for orange, the torus of Figure 4 is $a\,b\,a^{-1}b^{-1}$ and the Klein bottle is $a\,b^{-1}a^{-1}b^{-1}$. If you turn both orange arrows about, the glue does the same work, but now the bottle is called $a\,b\,a^{-1}b$. You may meet it under either name. The word $a\,b\,a\,b$ gives a fifth world, the projective plane: both pairs have a turned arrow, and each point of the rim is glued to the point opposite. It has no room in three dimensions either.

A collapse is what a drawstring does. Take a round cloth, and pull the string along its rim until the whole rim is one point: a disc with its boundary circle collapsed is a sphere, $D^2/S^1\cong S^2$. Here $D^2$ is the cloth, $S^1$ its rim and $S^2$ the skin of a ball, and the small number counts the dimensions.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Class | Two customs houses, one officer | Say which points count as one |
| Quotient topology | The frog on the seam | Know what is open after the glue |
| Quotient $[0,1]/(0\sim1)$ | 0 and 12 on the dial | Make a circle from a string |
| Maps out of a quotient | The weather map | Work on the paper and get a result for the new world |
| Arrows on a sheet | Four sheets | Describe a world without building it |
| Möbius strip | Two painters nose to nose | Remember that sides and edges can be counted wrongly |
| Klein bottle | Glue in the hair | Know that a space needs no room |

## Think about it

1. Glue the whole left half of the string $[0,1]$, that is $[0,\frac12]$, into one point, and nothing else. Which world do you get?
2. On the kingdom's map, let $x$ run from 0 in the west to 1 in the east, and let $y$ be the height. Which of these is a temperature in the kingdom: $x$, or $y$, or $x(1-x)$?
3. How does a small pond round the corner point of the torus look on the sheet?

::: {.answers}
**Answers.** 1. A string again. The left half has shrunk to the first point of the right half. A neighbourhood of that point holds all of the left half and a little of what comes after it, and that is a little of the beginning. 2. The second and the third. For $x$ the officer would have 0 degrees and 1 degree at once. The height $y$ is the same on both borders, and $x(1-x)$ is 0 on both. 3. It is four quarters of a pond, one in each corner of the sheet. With one quarter missing, a frog on the corner point would have no room on that side.
:::

## History notes

**Two finders, one name.** In 1858 two German mathematicians discovered the strip with one side, independently and at almost the same time. One was Johann Benedict Listing, the other was August Ferdinand Möbius. The biography of Möbius in the MacTutor archive says that Listing was the first by any criterion, whether you ask who found it or who published it. Möbius had described it in a memoir for the Academy of Sciences in Paris, and that memoir came to light only after his death. All the same the strip is called after him. Two names could have been glued to it, and the glue took only one.

*Source: MacTutor History of Mathematics, "August Ferdinand Möbius" and "Johann Benedict Listing".*

**A strip in stone.** A Roman villa at Sentinum in Italy had a floor mosaic, dated to the years 200 to 250. It shows Aion, the god of eternal time, who stands in a hoop with the signs of the zodiac on it. In 2016 Julyan Cartwright and Diego González followed this hoop with care. Go round from Aion's foot in one direction, and you arrive above his head on the outer face. Go round in the other direction, and you arrive there on the inner face. So the hoop is a Möbius strip, some sixteen hundred years before Möbius. The mosaic is in the Glyptothek in Munich.

*Source: J. H. E. Cartwright and D. L. González, "Möbius strips before Möbius: topological hints in ancient representations", arXiv 1609.07779, 2016.*
