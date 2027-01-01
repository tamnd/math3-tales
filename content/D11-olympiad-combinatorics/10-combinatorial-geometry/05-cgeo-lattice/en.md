---
title: Measure without a Ruler
form: 2
quote: "Nobody has ever asked me how large I am. They ask for syrup."
by: "A waffle"
---

Oliver said that it looked like a waffle iron, and Hadrisk said that he was welcome to get a waffle out of it. The new lamps burned in the store room, and on a table under them lay a board full of nails. They stood in rows and columns, and from each nail to the next one it was always equally far. On the board Hadrisk, who mends sails and has never owned a ruler, had stretched a piece of sailcloth.

It was a patch for a sail. The sailmaker on the other side of the harbour cuts new cloth by the field, and one **field** is the small square between four neighbouring nails. So he wanted a number. But this patch was hung at a slant, and not one of its edges ran along the nails. "How many fields is it?" asked Alice. "And how does one find out without a ruler?"

![Figure 1. The slanted patch, seen from above. Four nails are under the cloth, drawn full, and four are on its edge, drawn as rings.](figs/01-en.svg)

All the patches in this tale have straight edges, and at each corner there is a nail. Draw the slanted patch on squared paper, with the corners of the paper squares as nails. How many fields has it, and how sure are you?

## One field for each nail

"Four," said Oliver. "Four nails are under the cloth, and each nail stands for one field." He tried it at once on the smallest patch there is, a single field. Under it there is no nail at all, and so it had 0 fields. Hadrisk pinned a note to the wall: *One field for each nail inside. Broke at the smallest patch.*

Then the nails on the edge must count too. But if they count as much as the others, the single field gets 4. Alice ran a finger along an edge. "The cloth lies only on one side of these nails," she said. "So they count half." They took five patches whose fields one can count by eye.

![Figure 2. Five patches whose fields one can count by eye. A full nail is inside, a ring is on the edge.](figs/02-en.svg)

| Patch | Nails inside | Nails on the edge | Inside and half the edge | Fields |
|---|---:|---:|---:|---:|
| 1 | 0 | 4 | 2 | 1 |
| 2 | 0 | 6 | 3 | 2 |
| 3 | 2 | 10 | 7 | 6 |
| 4 | 0 | 6 | 3 | 2 |
| 5 | 0 | 12 | 6 | 5 |

Wrong five times, and each time by the same amount. The sum is always one field too large. So let us take one away at the end. For the slanted patch this gives 4 inside, 2 for half of the edge, minus 1, and that is 5 fields.

Is it true? The slanted patch fits into a box of 3 by 3 fields. What is left over in the box is four right triangles. Each of them is half of a rectangle of 2 by 1 fields, so each has 1 field. And 9 minus 4 is 5.

![Figure 3. The slanted patch in its box of nine fields. Each of the four triangles is half of two fields.](figs/03-en.svg)

::: {.verse}
**The Patch**

| Each nail below the cloth is one,
| The nails along the edge are half.
| And one comes off when all is done.
| The cat looks on and will not laugh.
:::

Six patches fit. But why should the seventh fit? And what is this 1 that has to go?

## One nail for each field

With a rectangle one can see where the 1 comes from. Let each field point to the nail at its upper right corner. Then no two fields point to the same nail. Which nails are pointed at? All the nails inside. And on the edge those at the top and those on the right, but not the upper left corner and not the lower right one.

These two corners cut the edge into two halves of the same length. If we walk from the one corner to the other, along the top and down on the right, we meet half of the edge nails and one more, because we meet both ends. Without the two ends it is half of the edge nails, less one. This is the 1.

So for each rectangle the rule is right, however large it is. In a rectangle of 4 by 3 fields there are 6 nails inside and 14 on the edge, and 6 and 7 minus 1 is 12.

## The seam

Most patches are no rectangles. But Hadrisk can sew. She laid two patches side by side, so that they had one whole edge in common, and sewed them together along this edge.

![Figure 4. Two patches with a common edge, and the patch after sewing. On the seam are four nails: the two ends, and two between them.](figs/04-en.svg)

Count with your finger in the picture.

| | Left patch | Right patch | Sewn together |
|---|---:|---:|---:|
| Nails inside | 7 | 5 | 14 |
| Nails on the edge | 8 | 9 | 11 |
| By the rule | 10 | 8.5 | 18.5 |

And 10 and 8.5 are 18.5. But 7 and 5 are not 14, and 8 and 9 are not 11. What has happened on the seam?

Take the two nails between the ends. Before, each of them was on the edge of the left patch, where it counts half, and on the edge of the right patch, where it counts half again. That makes one. Now it is inside, and there it counts one. Nothing has changed.

Now the two ends of the seam. Each of them also counted half and half. But after sewing it is still on the edge, and it counts only one half. So from the two ends together we get 1 less than before.

And the 1 at the end? Before, it was taken away twice, once for each patch, and now only once. So here we get 1 more than before.

| | In the two patches | In the sewn patch | Change |
|---|---:|---:|---:|
| Each nail between the ends | a half and a half | 1 | 0 |
| The two ends together | 2 | 1 | 1 less |
| The 1 at the end | taken away twice | taken away once | 1 more |

One less and one more, and it comes out even. It does not matter how many nails are on the seam. What the rule says for the left patch and what it says for the right patch add up to what it says for the whole. The fields add up too. So if the rule is right for two of the three patches, then it is right for the third one as well.

This works forwards, when one sews, and backwards, when one cuts something off.

## From patch to patch

![Figure 5. Four steps: a rectangle, a right triangle as half of it, any triangle in its box, and any patch cut into triangles.](figs/05-en.svg)

The rule is right for rectangles. Cut a rectangle from corner to corner. Then there are two right triangles, and by half a turn of the board the one goes onto the other, nails onto nails. So the rule gives both the same number. Together the two numbers give the whole rectangle, so each is half of it, as it should be.

Any other triangle one puts into its box. Mostly only right triangles are left over, at most three. Cut them off one after the other. The rule is right for what was there before the cut and for the piece that falls off, so it is right for the rest. In the end only the triangle is there.

But if two corners of the triangle lie in opposite corners of the box, a small rectangle can be left over as well. Then the order matters.

![Figure 6. A triangle that leaves a small rectangle over. First half of the box is cut away. Then the pieces 1, 2 and 3 lie beside the triangle. Last comes the seam with its bend.](figs/06-en.svg)

First cut the box along the long side of the triangle. What stays is a right triangle with 6 fields, and for it the rule is right. Beside our triangle it holds two right triangles and the small rectangle. Sew these three together, each time along a whole edge. So the rule is right for this piece too, and it has 3.5 fields. Now only one seam is left, the one between this piece and our triangle, and it has a bend.

Does the bend do any harm? No. At the bend there is a nail, and it lies between the two ends of the seam. It counted half and half, and after sewing it is inside and counts one. So the table of the seam stays as it was, and the rule is right for our triangle: 6 less 3.5 is 2.5. Count the nails, 2 inside and 3 on the edge. It fits.

And any patch at all? It is a room with corners. Since the evening with the lamps we know that each such room can be cut into triangles, with strings from corner to corner. Sew them together again, and with each seam the rule stays right. So it is right for all patches with nails at their corners.

"Then do this one," said Hadrisk. She took the nails A, B, C, D and E in the places where they hang on her wall, and pulled the string tight round them, as on the first day.

On the edge are the five corners, and one more nail between E and A, so six. Oliver counted the nails inside. "Thirty-two," he said, "and half of six, minus one. Thirty-four."

"Thirty-six," said Hadrisk. "Two are under the cat."

![Figure 7. The string round A, B, C, D and E on the board with the rows of nails. The lines from B to E and from C to E cut it into three triangles.](figs/07-en.svg)

They lifted Euclid up, and there were 34 nails inside. Alice tested it with three triangles. ABE has 7 fields, BCE has 15.5 and CDE has 13.5, and together that is 36.

You recognise the method by corners that all lie on the points of a grid. Then you may count instead of measuring. If a patch is round, the count is only a good guess. Foresters use it so, with rows of dots on the map of a wood.

## Three tents

Does it work in space too? There the grid points stand in rows, in columns and in layers one above the other. Hadrisk had once tried it with tents on four pegs. Three pegs stood at three corners of a field on the ground. The tip of the fourth was above the fourth corner, one layer up, or two, or five.

![Figure 8. Three tents on four pegs each. No other grid point is in them or on them. The fourth peg is 1, 2 and 5 layers up.](figs/08-en.svg)

Each time there are four grid points on the outside and none inside. But the tents hold one sixth, two sixths and five sixths of a small cube, and higher up they hold as much as one likes. The counts are the same and the sizes are not. So for tents there is no rule from these two counts alone.

## The road so far

![Figure 9. Six steps, from a slanted patch to a rule for all patches.](figs/09-en.svg)

::: {.verse}
**The Seam**

| A half on the left and a half on the right
| Made one nail inside when the seam was drawn tight.
| The ends stayed outside in the wind and the sun,
| And what they had lost was no more than a one.
|
| One less at the ends, and one more at the last:
| The needle went on, and the sum still held fast.
| It sewed up a box, it sewed triangles too,
| And after each seam the old counting was true.
:::

When the sail was mended, Hadrisk blew out the lamps, except for one. She gave them a flat cork board, a box with pins and a rubber band to take home. "No hammer," she said and looked at Oliver. What can one find out with a board, a few pins and a rubber band, when nobody holds the other end of the string?

## The mathematical secret

> **Pick's theorem.** A point of the plane is a **lattice point** if both its coordinates are whole numbers. A **lattice polygon** is a polygon whose corners are lattice points.
>
> Let $I$ be the number of lattice points inside a lattice polygon, and $B$ the number of lattice points on its edge, with the corners. Then the **area** of the polygon is
>
> $$A=I+\frac B2-1.$$

The unit of area is one field. The letter $I$ stands for *inside* and $B$ for *boundary*, which is another word for the edge. For the slanted patch $I=4$ and $B=4$, so $A=4+2-1=5$.

The seam in signs: let a cut from edge to edge, straight or with bends at lattice points, divide the polygon into two lattice polygons, and let $k$ lattice points be on the cut, with its two ends. Then

$$I=I_1+I_2+(k-2),\qquad B=B_1+B_2-2k+2.$$

If one puts this into the formula, $k$ drops out, and it remains $A=A_1+A_2$.

The two cases of the box are all there are. The triangle touches all four sides of its box and has only three corners, so one of them lies in a corner of the box. Each of the two sides that do not meet there needs a corner too. Either one corner serves both, and it lies opposite, or the two others share them, and then only right triangles are left over.

For a rectangle of $a$ by $b$ fields $I=(a-1)(b-1)$ and $B=2a+2b$, and $(a-1)(b-1)+(a+b)-1=ab$.

The tents have the corners $(0,0,0)$, $(1,0,0)$, $(0,1,0)$ and $(1,1,r)$, and the volume $\tfrac r6$. That no other lattice point is in them or on them, a small program has tested for $r$ up to 39. For all $r$ it is an exercise in the handbook.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Count inside, half of the edge, minus one | Full nails, rings, and one taken away | To find an area without measuring |
| Where the 1 comes from | Each field points to its upper right nail | To see the rule in a rectangle |
| Seam | Half and half make one, and only the ends stay outside | To carry the rule from two patches to the third |
| From small to large | Rectangle, right triangle, triangle, patch | To show it for all patches and not only for six |
| Tents | The same four pegs, always higher | To see where counting is not enough |

## Think about it

1. A patch has 10 fields, and there are 6 nails on its edge. How many nails are inside?
2. A triangle has nails only at its three corners, and no other nail inside or on the edge. How many fields has it? Draw two such triangles that look different.
3. A patch of 3 by 3 fields has a hole: the field in the middle is cut out. Nails on the edge of the hole count as edge nails. What does the rule say, and what is right?

::: {.answers}
**Answers.** 1. Eight, for 8 and 3 minus 1 is 10. 2. Half a field, for 0 and one and a half minus 1 is a half. One such triangle is half of a single field. Another one has its corners at $(0,0)$, $(3,1)$ and $(5,2)$: it is long and thin and has half a field all the same. 3. There are 0 nails inside and 12 and 4 on the edge, so the rule says 7. Right is 8. To sew a ring one needs two seams at the last step, so four ends and not two. This makes 2 less at the ends and only 1 more at the last.
:::

## History notes

**Georg Pick and the eight pages.** The rule was found by Georg Pick, who was born in Vienna in 1859 and taught in Prague. He printed it there in 1899, in a paper of eight pages, and for a long time few people noticed it. That changed when Hugo Steinhaus put it into his book of mathematical pictures, which was read in many countries. Pick played in a string quartet, and he was among those who brought Albert Einstein to Prague in 1911. In July 1942 he was taken to the concentration camp of Theresienstadt, and he died there two weeks later, at the age of 82. Today the rule is called Pick's theorem.

*Source: J. J. O'Connor and E. F. Robertson, [Georg Alexander Pick](https://mathshistory.st-andrews.ac.uk/Biographies/Pick/), MacTutor History of Mathematics, University of St Andrews.*
