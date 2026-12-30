---
title: The Box of Bent Letters
form: 2
quote: "I changed nothing that matters. I only sat down."
by: "The piano, in its own defence"
---

The piano had suffered, said the carter, but the letters were safe. He opened the box. In it lay seven pieces of wire, and each of them looked as if a piano had sat on it for three days.

Together they had been the word TOPOLIA, one wire for each letter, for the gate of the palace. Now there was no corner in the right place and no line that was straight. The King asked which of them was the T. Oliver turned one of them round and round. "It may be an L," he said, "or a snake." Nothing had been cut, that much the carter could swear, and nowhere had wire been joined to wire. But what can one still count on a letter that has lost its form?

## The King's sugar tongs

![Figure 1. The seven letters after the journey. Nothing is cut and nothing is joined, they are only bent.](figs/01-en.svg)

Oliver was for measuring, but it was no use. A bent wire has other angles and another height. Alice tried to put the wires next to a printed page, and each of them looked a little like everything. All that one sees at first sight of a letter was gone.

Then the King lent them his sugar tongs. They were very fine tongs, for a very small sugar, and could take a single point out of a wire, and no more than that. Alice took one of the wires and tried them at a place where three arms met. The wire fell in three pieces. Then she put the point back and took one out in the middle of an arm: two pieces. She took the last point at the end of an arm, and there was still one piece.

![Figure 2. The same wire three times. The number of pieces depends on the place where one point is missing.](figs/02-en.svg)

Bending does not change these numbers. Before the piano sat on it, this wire had a place whose loss leaves three pieces, and afterwards it has one too. The bending gives each place of the old letter one partner on the bent wire, and no place on either side is left over or has two partners. And it is continuous in both directions, since nothing is cut and nothing is joined. Such a map is called a **homeomorphism**. To cut a wire is none: at the cut, places that were neighbours are suddenly far apart. Something that stays the same under each homeomorphism is called an **invariant**. The number of pieces is an invariant, and so is the number that the tongs find.

::: {.verse}
**What the Piano Left**

| The piano sat for three whole days
|     Upon the letters all.
| It bent them in a hundred ways,
|     The large ones and the small.
|
| Their corners went, their feet, their height,
|     No stroke was left in line.
| But take a point from each tonight
|     And count the parts. They're fine.
:::

## Why the numbers survive

Let $X$ be the bent wire and $Y$ the letter as it was. The homeomorphism $h$ gives each place of $X$ its partner in $Y$. Now take the place $p$ out of $X$, and its partner $h(p)$ out of $Y$. The other places keep their partners, and $h$ is still continuous in both directions. So the two remainders are homeomorphic as well. And a homeomorphism carries pieces to pieces: a continuous map takes something in one piece to something in one piece, and the way back does so too. So both remainders have the same number of pieces.

![Figure 3. A homeomorphism carries the place p to its partner h(p), and what is left on one side to what is left on the other.](figs/03-en.svg)

With this Alice went through the alphabet of the gate.

| Letter | One piece is left | Two pieces are left | Three pieces are left |
|---|---|---|---|
| T | at the $3$ ends | at all other places | where the arms meet |
| L, I | at the $2$ ends | at all other places | nowhere |
| O | everywhere | nowhere | nowhere |
| P | on the loop, and at the end of the tail | on the rest of the tail, and where it meets the loop | nowhere |
| A | on the loop, and at the $2$ feet | on the rest of the legs, and where they meet the loop | nowhere |

So a wire with a place for the number three must be the T. The two wires which never fall apart are the two O's. A wire for which exactly two places leave one piece is L or I. That leaves P and A, and there the tongs are silent at first. On either letter there are infinitely many places that leave one piece, and infinitely many that leave two.

But one may ask more. Take out **all** places at once that leave two pieces. A homeomorphism carries these to the same places on the other side, so here too the remainders must fit. Of the P remain the loop without the joint and the point at the end of the tail, $2$ pieces. Of the A remain two parts of the loop and two feet, $4$ pieces. So they are different. Now the box can be read: the wires 1 to 7 in Figure 1 are O, T, A, then L or I, then P, then again L or I, and O.

![Figure 4. P and A when all places are taken out that leave two pieces. The dotted lines are taken out, and so are the joints, which are drawn as white circles. Two pieces remain of the P, four of the A.](figs/04-en.svg)

And L and I? With the tongs one can go on as long as one likes and will find no difference, because there is none. An L is an I with a bend, and Topolia does not see a bend. The same numbers do not prove that two things are the same. Here it is proved by the bending itself.

## The thread and the tablecloth

When the letters lay in a row again, the King had a bigger question. He had to number his places. If the land were a line, each place could have a single number, and neighbours would have numbers close together. Could one not straighten the plane into a line?

Counting the points does not forbid it. There are exactly as many points in a square as in a segment. A place in the square has two numbers, say $0.27$ and $0.83$. Mix their digits in turn, $2$, $8$, $7$, $3$, and one has the single number $0.2873$, from which both can be read back. With some care this can be made into an exact pairing. (The care is for numbers that can be written in two ways: $0.4999\ldots$ with nines for ever is the same number as $0.5$.) But it tears. The places $(0.4999,0)$ and $(0.5,0)$ are neighbours, and their numbers are $0.4090909$ and $0.5$.

Is there a better pairing, one that is continuous in both directions? Alice took the thread from her sewing box and the cloth from the table. Take one point out of a thread that is endless on both sides. It falls in two, everything to the left and everything to the right. Now take a point out of an endless tablecloth. One walks round the hole, and it is still in one piece. If $h$ were a homeomorphism from the line to the plane, the line without $p$ and the plane without $h(p)$ would have equally many pieces. But they have $2$ and $1$. **The line and the plane are not homeomorphic.**

![Figure 5. The thread without one point falls in two pieces. In the cloth one walks round the hole.](figs/05-en.svg)

Would it help the King to ask for less? Suppose he numbers only a crumb of the land, a tiny disc. He asks for two things: the number changes without a jump, and no two places get the same one. The disc is in one piece, so its numbers fill an interval without gaps. Now take out one place whose number lies inside the interval and not at an end. There is such a place, since the disc has infinitely many places, and at most two of them can have an end number. The disc without this place is still in one piece, but its numbers now have a gap in the middle. A continuous map cannot do that to something in one piece. So each way to give single numbers to the places of a crumb jumps somewhere, or it gives a number twice.

![Figure 6. A crumb of the cloth and its numbers. The disc without one place is in one piece, the interval without the number of this place is not.](figs/06-en.svg)

That is why a map needs two numbers for each place if neighbours shall stay neighbours, and why house numbers along one line never keep all neighbours together. One slider cannot steer a pen to each place of a sheet, if each position of the slider is to have its own place and each place its own position, without jumps in either direction.

## Where the tongs are silent

The tongs can fail to see a difference that is there. A ring and the Greek letter $\theta$, a ring with a bar, both stay in one piece whichever point one takes. Here two points help. A ring without two points always has two pieces. On the $\theta$ take one point from the upper bend and one from the lower one, and the bar still holds all together.

![Figure 7. Two points out of a ring leave two pieces. Two points out of a theta can leave one piece.](figs/07-en.svg)

The plane and the space round us are a harder case. Without one point both are in one piece, without two points as well, and without any finite number of points. They are not homeomorphic, but to see it one has to count something other than pieces: one looks at loops round the hole and asks whether they can be drawn together. That is a tool for a later book.

| Pair | What one takes out | Pieces left | What follows |
|---|---|---|---|
| T and L | the best single point | $3$ and at most $2$ | not the same |
| P and A | all places that leave two pieces | $2$ and $4$ | not the same |
| ring and $\theta$ | two points | always $2$, and sometimes $1$ | not the same |
| line and plane | one point | $2$ and $1$ | not the same |
| L and I | what you like | no difference | nothing yet, but bending shows: the same |
| plane and space | finitely many points | $1$ and $1$ | nothing: one needs loops |

So the method works in one direction. If a number differs, the case is closed: no bending in the world leads from the one to the other. If all numbers agree, this test does not tell the two things apart, and more one does not know.

## The road so far

![Figure 8. From the bent letters to the plane that is no line.](figs/08-en.svg)

::: {.verse}
**Thread and Tablecloth**

| One point is out. The thread's in two,
|     One left and one right part.
| The cloth has lost a point there too
|     And did not come apart.
|
| So pull and press and twist and bend
|     Until your hair is grey:
| You'll get no cloth from thread, my friend,
|     Whatever pianos weigh.
:::

In the evening the sign hung over the gate. The letters were still crooked, and the King was very pleased with it. Only Professor Abel stood in front of it for a long time with his head on one side. It was quite possible, he said, that the L and the I had changed places and that the sign read TOPOILA. Nobody in the whole country could prove him wrong. Now the tongs lie on the kitchen table, next to a candle, a string and a pot of tea. Who wants to try them?

## The mathematical secret

> **Invariant.** If $h:X\to Y$ is a homeomorphism and $p\in X$, then $h$ restricts to a homeomorphism from $X\setminus\{p\}$ to $Y\setminus\{h(p)\}$. So these two spaces have the same number of components. The same holds if one removes more points of $X$ and their partners in $Y$.
>
> **Theorem.** The line $\mathbb R$ is not homeomorphic to $\mathbb R^n$ for any $n\ge2$. More exactly: no open subset of $\mathbb R$ which is not empty is homeomorphic to an open subset of $\mathbb R^n$ with $n\ge2$.

The sign $X\setminus\{p\}$ is read "X without p". $\mathbb R$ is the line and $\mathbb R^2$ the plane. In $\mathbb R^n$ each place has $n$ numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Invariant | What the piano could not change | Show that two things are different |
| Take one point out and count | The sugar tongs | Tell letters apart, without looking at their form |
| Take a whole sort of places out | P leaves $2$ pieces, A leaves $4$ | If single points do not help |
| Line and plane are different | Thread and tablecloth | Know why a map needs two numbers, if neighbours shall stay neighbours |
| Equal numbers do not prove "the same" | L and I, plane and space | Know when to look for another tool |

## Think about it

1. At the bottom of the box lay a Y, an X and an exclamation mark as well, all of wire, and joined wherever lines meet. Which of them is the same as a letter of TOPOLIA, as far as bending goes?
2. A segment has both its ends, a second one has only the left end. Are they homeomorphic?
3. Is a circle homeomorphic to the surface of a ball?

::: {.answers}
**Answers.** 1. The Y is a T: three arms from one place. The X is new, since its middle leaves $4$ pieces. The exclamation mark consists of two pieces even before the tongs come, so it is none of them. 2. No. In the first there are two places that leave one piece, in the second only one. 3. No. Take two points out of each. The circle falls in two pieces. On the ball one walks round both holes, and it stays in one.
:::

## History notes

**I see it, but I don't believe it.** In January 1874 Georg Cantor asked his friend Richard Dedekind in a letter whether the points of a square can be paired with the points of a segment. The answer seemed to be so plainly "no", he wrote, that a proof appeared almost unnecessary. In 1877 he found that the answer is yes. "I see it, but I don't believe it!" he wrote to Dedekind. His pairing was not continuous, and he said so himself. In 1879 Eugen Netto showed that such a pairing cannot be continuous. In 1890 Giuseppe Peano found a continuous curve through all points of the square, and it has to visit some of them more than once. Whoever wants to straighten the plane must tear it or double it.

*Source: J. J. O'Connor and E. F. Robertson, "Georg Cantor" and "Giuseppe Peano", MacTutor History of Mathematics Archive.*
