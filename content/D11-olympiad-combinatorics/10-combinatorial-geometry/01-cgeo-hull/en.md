---
title: Seven Nails and One String
form: 2
quote: "I was inside all my life, and nobody told me."
by: "The sixth nail"
---

Hadrisk owned eleven balls of string and not one ruler. She was the keeper of the old shooting gallery on the pier, where nobody shot any more. What was left was a long wall of planks with nails in it. "I never measure," she said, and pointed at the nails with a piece of string, because she pointed at everything with a piece of string.

Seven nails stuck out of the wall. For the winter a green cloth was to hang over them, just large enough to cover all seven. So Hadrisk tied a loop in her string, laid it round the nails, and did not pull yet. When she pulled, the loop would become tight, and where it ran, there the cloth would have its hem. "Seven nails," she said to Alice and Oliver. "Which of them will the string touch?"

![Figure 1. The wall of Hadrisk. Seven nails, and no three of them stand in one line. The small numbers count the squares from the lines marked 0.](figs/01-en.svg)

On squared paper the wall is easy to copy. Start at the two lines marked 0 and count the squares, first to the right and then upwards.

| Nail | A | B | C | D | E | F | G |
|---|---:|---:|---:|---:|---:|---:|---:|
| Squares to the right | 0 | 3 | 9 | 7 | 2 | 4 | 7 |
| Squares upwards | 1 | 0 | 1 | 6 | 5 | 3 | 3 |

Take a pencil and say which nails the tight string touches. And then say how you know it without the string.

## Four nails are not enough

"The ones on the outside," said Oliver.

Hadrisk looked friendly and waited, and so he had to say what that means. Outside is where the nails stop, he thought. So he took the nail that is farthest to the left, the one farthest to the right, the highest one and the lowest one. He could read them off the table: A, C, D and B. That was a clear rule, and everybody could check it.

Hadrisk pulled. The string touched A, B, C, D, and it also touched E.

![Figure 2. The string is tight. The four nails of Oliver have a ring round them. E has none, and the string touches it all the same.](figs/02-en.svg)

On this wall a wrong try is not thrown away. Hadrisk wrote a note and pinned it beside the nails: *Farthest left, farthest right, highest, lowest. Broke at E.*

Alice put her head on one side, as one does when one is thinking, and left it there. "From here E is the highest," she said.

She was right. If one leans the head to the left, then "up" no longer points to the ceiling. It points up and to the left, and in this direction no nail is farther away than E. Oliver's rule had been good. It had only asked four directions, and there are many more.

::: {.verse}
**The Tilted Head**

| Stand straight, and D is at the top.
| Now lean your head a bit, and stop.
| No nail has moved to left or right,
| And yet it's E that has the height.
:::

## One line that says yes

Instead of leaning the head one can lay down a line. Hadrisk laid a second string, long and straight, over nail E, so that it went up one square for each square to the right. All six other nails were on the same side of it.

This is the first test. *If a straight line can pass through a nail so that all other nails are on one side, the tight string touches this nail.* The loop has to go round this nail too, and beyond the line there is no other nail that could keep the string away from it. So the string lies against this nail. It also works the other way round. Where the tight string bends round a nail, lay a line against the bend from outside. The whole loop is then on one side of the line, and with it all the other nails.

![Figure 3. A straight line through E. All the other nails are on the shaded side, below the line, so the string touches E.](figs/03-en.svg)

Now try the nail G. Oliver laid the long string through G in eleven ways, and each time there were nails on both sides. "So there's none," he said.

"You've tried eleven," said Alice. "What about the twelfth?"

That is a real difficulty. One line is enough to say yes. But a hundred lines that fail are not enough to say no, because a hundred and one might work. To say no one needs a reason that is good for all lines at once.

## A triangle that says no

Hadrisk laid the string round only three nails, round A, C and D. In this triangle hung G.

Now look at any line through G. It comes into the triangle and goes out again, and so it cuts the triangle into two parts. Each part has at least one of the three corners. So there is a nail on both sides of the line, and it does not matter how the line is turned. This is the second test. *If a nail lies in a triangle of three other nails, the tight string does not touch it.*

![Figure 4. G lies in the triangle ACD. Each line through G has at least one corner on each side. Three of these lines are drawn.](figs/04-en.svg)

With seven nails there are six others, and they make $20$ triangles. One can go through all of them.

| Nail | A line with all others on one side | Triangles of three others that hold it | The string |
|---|---|---:|---|
| A, B, C, D | yes, for each of them | 0 of 20 | touches |
| E | yes, one up and one to the right | 0 of 20 | touches |
| F | none | 8 of 20 | does not touch |
| G | none | 4 of 20 | does not touch |

The two tests never say the same about one nail. A nail in a triangle has no such line, as we have just seen. But could there be a nail for which both are silent?

There is none, and a few more pieces of string show why. Tie one from A to C and one from A to D. The space inside the loop falls into three triangles, ABC, ACD and ADE. A nail that the loop does not touch hangs somewhere inside, so it is in one of the three. It cannot hang exactly on one of the two new strings, because no three nails are in one line. So each nail has exactly one of the two answers, yes by a line or no by a triangle.

![Figure 5. Two strings from A cut the inside into three triangles. Each nail that is not touched lies in one of them. Here F and G are both in ACD.](figs/05-en.svg)

The figure inside the tight string has a name. It is called the **convex hull** of the nails, and the nails that the string touches are its corners. *Convex* means that there is no dent: if you take two points of the figure, the straight way between them stays inside.

## Left and right are enough

"And without pulling?" asked Professor Abel. He had been looking for his glasses, which Hadrisk had hung on nail B.

Hadrisk held the end of a string at A and let the rest hang straight down. The nail that is farthest to the left is always touched, so one can begin there. Then she swung the loose end to the right and upwards, against the clock, until the string lay against another nail. That was B. *Left* and *right* are meant here as for an ant that crawls along the string, away from the nail that is held. For this ant all other nails were now on the left. Hadrisk held the string fast at B and swung the loose end on in the same way until it met C, and again all others were on the left. Then came D, then E, and then she was back at A.

![Figure 6. The first two steps. The string is held at A and turned until it meets B. Then it is held at B and turned until it meets C. The dashed line shows where the string was before the turn. Each time all other nails are on its left.](figs/06-en.svg)

She had wound the string round the nails, and nobody had asked how long anything was or how wide an angle. The only question was: is this nail left of the string, or right of it?

That evening five hooks went into the cloth, for A, B, C, D and E. F and G got none, and the cloth covered them too.

This is good to know whenever something must go round things that stand about without an order: a fence round apple trees, for example, or a net round a heap of stones. The sign is always the same: many points, and no first one among them. Then begin with the outermost ones, for about them one can say something at once.

And where does it give nothing? Hadrisk took G out and put it back one square farther to the left. The string did not notice. It did not move at all. What the loop has inside is hidden from it, be it two nails or two hundred. Whoever wants to know something about them takes the touched nails away and lays a second string round the rest. Here only F and G are left, and the second string is a straight piece from one to the other.

![Figure 7. The second string goes round the nails that are left. With only F and G it lies there and back between the two.](figs/07-en.svg)

## The road so far

![Figure 8. Six steps, from seven nails without an order to a string that one can find with left and right.](figs/08-en.svg)

::: {.verse}
**What the String Says**

| One line with all the rest one way,
| And "touched" is what the string will say.
| Three nails around it, far or near,
| And no such line can pass it here.
|
| One line, one triangle, that's all.
| No ruler ever touched the wall.
| But nails that hang inside the ring
| Are never noticed by the string.
:::

At six o'clock there was a knock. Outside stood a man with a cart and a very long saw. He bought old boards, he said, boards with iron nails or boards with copper nails, but never with both in one piece. Hadrisk had a board with two iron nails and three copper ones. How many straight cuts does one need, if one does not yet know where the nails are?

## The mathematical secret

> Let $S$ be a finite set of points in the plane, at least three, and no three of them in one line. A point $P$ of $S$ is a **corner** of $S$ if some line through $P$ has all other points of $S$ strictly on one side. The **convex hull** of $S$ is the smallest convex figure that holds $S$. It is a polygon, and its corners are the corners of $S$.
>
> **Theorem.** A point $P$ of $S$ is a corner if and only if it lies in no triangle of three other points of $S$.

*Strictly on one side* means that none of the others is on the line. *If and only if* means that both directions hold: the line forbids the triangle, and where no triangle is, there is a line.

Left and right come from one number. For the points $P$, $Q$, $R$ with the coordinates $(p_1,p_2)$, $(q_1,q_2)$, $(r_1,r_2)$ calculate

$$t=(q_1-p_1)(r_2-p_2)-(q_2-p_2)(r_1-p_1).$$

If $t$ is greater than $0$, $R$ lies to the left of the way from $P$ to $Q$. If $t$ is less than $0$, it lies to the right. If $t=0$, the three are in one line. For $A=(0,1)$, $B=(3,0)$ and $G=(7,3)$ it is $t=3\cdot2-(-1)\cdot7=13$, so G is left of the string from A to B.

The condition about three points in one line is necessary. If a nail stands exactly between two others on a straight piece of the tight string, the string touches it but does not bend there. Such a nail has no line with all others strictly on one side, and it does not lie inside a triangle either.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Convex hull | A tight string round all nails | An order for points that have none |
| Corner | A line with all others on one side | To say yes with one line |
| Point in a triangle | Any line through it has a corner on each side | To say no to all lines at once |
| Left and right | The string is turned until it meets a nail | To find the hull without measuring |
| Second string | Take the touched nails away | To see something of the inside |

## Think about it

1. Hadrisk pulls the nail E out of the wall. Which nails does the string touch now?
2. Where can one put an eighth nail so that the string touches it? Is it possible that the string then touches fewer than five nails?
3. Ten nails are in a wall, no three in one line, and the string touches only three of them. In how many triangles of touched nails does each other nail lie?

::: {.answers}
**Answers.** 1. A, B, C and D. The string now goes straight from D to A, and F and G are still in the triangle ACD. 2. Anywhere outside the loop, but not in one line with two others. And yes: a nail far to the left, for example 20 squares to the left of A and 3 squares above it, takes the places of A and E, and then only four nails are touched. 3. In exactly one. There is only one triangle of touched nails, and it holds all others.
:::

## History notes

**A title with a letter missing.** In January 1972 Ronald Graham, who worked at the Bell Telephone Laboratories in New Jersey, sent a note of two pages to a journal. It says in five steps how one finds the convex hull of many points. His steps begin with a point inside and put all others in order round it. Then one goes round and looks at three neighbours at a time. If the middle one cannot be a corner, it is deleted, and one goes back a step. In the printed title a letter is missing, and it reads "An efficient algorith". The steps work all the same, and they are still taught. Like Hadrisk, one goes round and asks at each point only how the string would bend.

*Source: R. L. Graham, [An efficient algorithm for determining the convex hull of a finite planar set](https://mathweb.ucsd.edu/~ronspubs/72_10_convex_hull.pdf), Information Processing Letters 1, 1972, pages 132 and 133.*
