---
title: Islands Minus Bridges Plus Waters
form: 2
quote: "Ordered: twelve cups of blue. Used: thirteen. The cat walked through one of them."
by: "The painter's account book"
---

The plan of the town came at eight o'clock with the milk boat, rolled up like a carpet. The twelve cups of blue had been standing on the kitchen table since six. Yesterday the painter had only known two numbers, twenty islands and thirty bridges, and from these he had made twelve stretches of water. Now four hands and one cat held the paper flat, and everybody could look.

Each stretch of water gets one cup. Oliver pointed with a dry brush and counted aloud. One in the middle, five round about it, and five more outside these. "Eleven," he said. "One cup too many."

The painter took the twelfth cup, went to the edge of the sheet, and began to paint the open sea.

So twelve was right, and Oliver was angry with himself for a minute. But the riddle was still there. A town with twenty islands and thirty bridges can be drawn in many ways, and this plan had been on the milk boat all night. How can one know the number of its waters before one has seen it?

![Figure 1. The plan of the town, with twenty islands and thirty bridges. Euclid holds the corner.](figs/01-en.svg)

## What does the duck say?

Think of a duck that never swims under a bridge. On the plan an island is only a dot, and the duck can go around it if no bridge is in the way. Two spots belong to the same **water** if this duck can swim from one to the other. The open sea around the town is a water too, for the duck does not care that it has no end. Forgetting the sea is the most common mistake, and it always makes the count too small by one.

The duck needs a plan on which no bridge crosses another one. The letter had promised that. A map that can be drawn without crossings is called **planar**. The drawing that one has may be a tangle, if only a better one is possible. Four islands that are all joined look bad when they stand in a square, because the two long bridges cross. If one moves one island into the middle of the other three, the same six bridges do not cross at all.

![Figure 2. Four islands, all joined, drawn in two ways. On the right no bridge crosses another one, and there are four waters.](figs/02-en.svg)

## The rule of forty years

"I have never understood it," said the painter, "but it has been right for forty years."

He had once written the numbers of his plans under each other, first the islands, then the bridges, then the waters. If one takes the bridges away from the islands and adds the waters, the same number comes out each time.

| Plan | Islands | Bridges | Waters | Islands minus bridges plus waters |
|---|---|---|---|---|
| One island alone | $1$ | $0$ | $1$ | $1-0+1=2$ |
| Two islands with a bridge | $2$ | $1$ | $1$ | $2-1+1=2$ |
| A ring of three | $3$ | $3$ | $2$ | $3-3+2=2$ |
| Four islands, all joined | $4$ | $6$ | $4$ | $4-6+4=2$ |
| A small square inside a large one, corners joined | $8$ | $12$ | $6$ | $8-12+6=2$ |

So yesterday he had looked for the third number. From twenty islands he took away thirty bridges, $20-30=-10$, and from $-10$ up to $2$ it takes $12$ waters.

Alice liked the table, and she did not trust it. The sixth plan could be the first to come out differently, and forty years are only a long list. She wanted to know what holds the number fast.

## A storm on the kitchen table

She drew a small town with five islands, A, C, E, F and K, and six bridges. Four bridges make a square, from A to C, to E, to F and back to A. One more goes across from A to E, and the last one leads from E out to K. The town has three waters, two triangles and the sea.

![Figure 3. Alice's small town with its three waters. Number 3 is the sea.](figs/03-en.svg)

Then she put three cards beside it, one for the islands, one for the bridges and one for the waters, and played storm. In each step the storm takes one bridge, or an island together with its only bridge, and what is left has to stay in one piece.

| The storm takes | Islands | Bridges | Waters | Count |
|---|---|---|---|---|
| nothing yet | $5$ | $6$ | $3$ | $2$ |
| the bridge from A to E | $5$ | $5$ | $2$ | $2$ |
| the bridge from A to C | $5$ | $4$ | $1$ | $2$ |
| K with its bridge | $4$ | $3$ | $1$ | $2$ |
| C with its bridge | $3$ | $2$ | $1$ | $2$ |
| A with its bridge | $2$ | $1$ | $1$ | $2$ |
| E with its bridge | $1$ | $0$ | $1$ | $2$ |

All numbers became smaller, and the count in the last column stood still. The storm had done only two kinds of damage, and Alice looked at each of them.

![Figure 4. The two kinds of damage. Above, a bridge of a ring falls, and two waters become one. Below, an end island goes with its bridge, and the waters stay as they were.](figs/04-en.svg)

**A bridge of a ring.** A ring is a fence for the duck. A duck inside cannot get out, and one outside cannot get in. So the water on one side of the bridge is another one than the water on the other side. When the bridge falls, the two become one. That is one bridge less and one water less. The town stays in one piece, because one can walk around the rest of the ring.

**An end island.** If there is no ring any more, the town is a tree, as in Chapter 11. A tree with at least one bridge has an island with one bridge only. To find it, walk over the bridges without turning back. You never meet an island again, because there is no ring. So each step brings you to a new island, and the islands run out. At some time you must stop, and there you stand at an end. Around the end of this bridge the duck can swim from one side to the other. The same water is on both sides, and no water disappears. That is one island less and one bridge less.

In the count the islands and the waters are added, and the bridges are taken away. So one bridge less makes the count larger by one, and the lost water or the lost island makes it smaller by one. Together nothing happens.

As long as there is a bridge, one of the two kinds is possible. The storm can go on until one island is left, without a bridge, in one sea. There the count is $1-0+1=2$. It never changed on the way, so it was $2$ at the beginning. This holds for each plan in one piece without a crossing, however large it is:

$$\text{islands}-\text{bridges}+\text{waters}=2$$

One thing in this proof we took on trust, namely that a closed line on the paper has an inside and an outside, and that no way leads from one to the other without crossing the line. It looks as if it needed no proof. For lines that are bent in a wild way the proof is long.

::: {.verse}
**The Storm and the Count**

| The storm took a bridge, and two waters were one.
| The storm took an end, and an island was gone.
| It blew until no bridge was left any more,
| And the count on the card was the same as before.
|
| Then nothing was left but one rock in the blue:
| One island, no bridge, and one water, make two.
| So two was the count on the day it began,
| With twenty and thirty and twelve on the plan.
:::

## What the letter had to say

Now one sees why the letter had said so carefully that one can walk from everywhere to everywhere. Without that, twelve would have been a guess. Two rings of three, far away from each other, have six islands, six bridges and three waters, and $6-6+3=3$.

![Figure 5. Two rings that are not joined. The sea has the number 3 and belongs to both. With six islands and six bridges the count is $6-6+3$, which is not two.](figs/05-en.svg)

For a town in several pieces there is a rule too. Build one bridge from the left ring to the right one. The duck can still swim around, so there are three waters as before. But now the town is in one piece, and $6-7+3=2$. Without the new bridge the count is larger by one, and that is the $3$. With three pieces one needs two new bridges, and the count is $2+2=4$. In general $k$ pieces need $k-1$ new bridges, each over a water that lies at both pieces, and the count is $2+(k-1)=k+1$.

It said also that no bridge crosses another one. On the left side of Figure 2 the duck finds five waters, and $4-6+5=3$. The rule does not hold there.

## Two sides of a bridge

The painter had a second way to check a plan before he opened a cup. He goes around each water and counts the bridges that he meets. Each bridge has two sides, and with each side it belongs to one water. So all these numbers together must be twice the number of the bridges. On the plan each water has five bridges around it, even the sea. That is $12\cdot5=60$, and $2\cdot30=60$.

If the same water is on both sides of a bridge, one meets this bridge twice. In Alice's small town the two triangles have three each. On the way around the sea one passes the four outer bridges and goes along the bridge to K and back again. That is six, and $3+3+6=12=2\cdot6$.

![Figure 6. On the left the large plan with numbers in its twelve waters, and number 12 is the sea. On the right the walk around the sea of the small town. It goes along the bridge to K twice.](figs/06-en.svg)

The rule is good for more than towns. Take a football that is sewn from 12 patches with five sides and 20 patches with six. Cut out one patch, pull the hole wide open and lay the rest flat on the floor. The seams are now bridges, the corners are islands, and the patch that you cut out is the open sea. The patches have $12\cdot5+20\cdot6=180$ sides, two at each seam, so there are $90$ seams. Three patches meet at each corner, so there are $180:3=60$ corners. And $60-90+32=2$.

## The road so far

![Figure 7. The way from the twelve cups to the rule.](figs/07-en.svg)

At noon the plan was dry, all but one blue paw next to the harbour. Then a smaller job came. On the meadow behind the school there are three houses and three wells. Each house wants its own path to each well, and no path may cross another one, because the three neighbours do not greet each other. That makes nine paths. The painter took a stick to draw them in the grass and said they would be home for supper. Who would like to guess how many paths they had when it got dark?

## The mathematical secret

> **Planar graph:** a graph that can be drawn in the plane so that two lines meet only at a common dot. Such a drawing cuts the rest of the plane into parts, called **faces**. One of them has no end. It is the **outer face**, and it counts.
>
> **Euler's formula:** for a drawing of a connected graph without crossings, with $v$ dots, $e$ lines and $f$ faces,
>
> $$v-e+f=2$$
>
> **Why:** a line on a ring has two different faces at its sides, so without it $e$ and $f$ become smaller by $1$. Without rings and with $e\ge1$ there is a dot with only one line, and without both $v$ and $e$ become smaller by $1$. In both cases $v-e+f$ stays the same, and at the end it is $1-0+1$.
>
> **Two sides:** let the length of a face be the number of lines on a walk around it, where a line with the face on both sides counts twice. The lengths of all faces of a connected graph together make $2e$.
>
> **Several pieces:** for a graph with $k$ pieces, $v-e+f=1+k$.

On trust we took that a closed line divides the plane into an inside and an outside. This is the theorem of Jordan. The formula also shows that $f=2-v+e$. So all drawings of the same connected graph without crossings have the same number of faces, even if the faces have different shapes.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Planar | One island moves into the middle | Draw a map without crossings |
| A water | The duck that swims under no bridge | Count the faces, with the open sea |
| Islands minus bridges plus waters | Twelve cups before breakfast | Find the third number from the other two |
| The storm | The count on the card stands still | Prove the rule for all plans at once |
| One piece | Two rings in one sea | Know when the count is not two |
| Two sides | Once around each water | All lengths together are $2e$ |

## Think about it

1. A plan in one piece without crossings has ten islands and fifteen bridges. How many cups of blue does the painter need?
2. Oliver says he has drawn a plan in one piece with five islands and four bridges, and he counted two waters. What do you tell him before you have seen the drawing?
3. A sewing master wants to make a football from patches with six sides only, and three patches are to meet at each corner. Take $f$ patches and count the seams and the corners. What does the rule say?

::: {.answers}
**Answers.** 1. $10-15+f=2$, so $f=7$. Seven cups, and one of them is for the sea. 2. That one of his three numbers is wrong, or that a crossing or a second piece has slipped in, because $5-4+2=3$. With five islands and four bridges in one piece there is exactly one water, the sea. The map is a tree. 3. The patches have $6f$ sides, so there are $3f$ seams and $2f$ corners. Then $2f-3f+f=0$, and it has to be $2$. So no such football exists, with whatever number of patches.
:::

## History notes

**A formula in a letter.** In 1750 Leonhard Euler wrote to his friend Christian Goldbach, partly about a quarrel that Goldbach had with a bookseller. In the same letter stood the formula for solids: corners minus edges plus faces is two. Euler published it in 1752 in two papers. In the first he admitted that he had no proof, and in the second he cut the solids into pyramids with four faces. This proof has gaps, for he thought only of solids without dents. In 1813 Antoine-Jean Lhuilier noticed that the number changes when a solid has holes. With one hole it is zero, and with each further hole it becomes smaller by two.

*Source: J. J. O'Connor and E. F. Robertson, "A history of Topology", MacTutor.*

**Alice and the solids of another space.** Alicia Boole was born in Cork in 1860, and her friends called her Alice. She never went to a university. At eighteen she was given a set of small wooden cubes by her brother-in-law, and with them she learned to think in four dimensions. There are six regular solids there, and she found all six. She built cardboard models of their slices, as one can show an apple by its slices. After her marriage she had little money and much work. In 1895 she sent photographs of the models to Pieter Schoute in the Netherlands, who at once wanted to meet her. They worked together for almost twenty years, and in 1914 the University of Groningen gave her an honorary doctorate.

*Source: J. J. O'Connor and E. F. Robertson, "Alicia Boole Stott", MacTutor.*
