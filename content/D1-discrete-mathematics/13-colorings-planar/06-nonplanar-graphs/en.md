---
title: Three Houses and Three Wells
form: 2
quote: "Dear neighbours, whoever moved my well during the night, please bring it back. It did not help."
by: "Note on a garden gate"
---

The three houses on the meadow are called A, C and E, and the three wells have the numbers 1, 2 and 3. The people in A have not spoken to the people in C since the affair with the ladder. The people in E do not speak to either of them, so as not to be unfair. Each family wants to go to each well, because at one the water is soft, at another it is cold, and at the third one hears the news. And on the way nobody wants to meet anybody.

So the painter needs nine paths, from each house one to each well, and no path may cross another one. A path may be as long and as crooked as it likes. He scratched the first lines in the grass with his stick, Oliver walked behind him with a bag of white sand, and Alice had a pencil and the back of an old bill. It was two in the afternoon.

At first the work was a pleasure. After five paths they had a rest. Is it possible to put the other four in as well?

![Figure 1. Three houses and three wells on the meadow behind the school. No path has been drawn yet.](figs/01-en.svg)

## Eight and never nine

At four o'clock there were eight paths. Only well 1 had no path from E yet, and there was no way left. Oliver raked the sand together and began again with another house. Alice tried it on paper, with paths that went all around the meadow. The painter tried it with his eyes shut, because it had not worked with them open.

| Who | Paths drawn | What was still missing |
|---|---|---|
| Oliver with the sand | $8$ | from E to well 1 |
| Alice on paper | $8$ | from A to well 3 |
| Oliver once more | $8$ | from C to well 2 |
| The painter | $8$ | from A to well 1 |

By now it was getting dark. "It does not work," said Oliver. Alice was not sure that he might say so. There are endlessly many crooked paths, and nobody can try them all. All that they knew was that they had not found a way.

![Figure 2. Oliver's first attempt. Eight paths, four patches of grass, and the ninth path is missing. The large patch outside is number IV.](figs/02-en.svg)

## A plan that nobody has seen

Yesterday the painter had known the number of the waters before he saw the plan. Alice remembered that, and she turned the question round. Suppose somebody has done it. Somewhere there is a meadow with all nine paths, and no path crosses another one. What would it look like?

The houses and wells are the islands, six of them, and the paths are the nine bridges. One can walk from everywhere to everywhere, so the plan is in one piece. By 13.5 islands minus bridges plus waters is two. Here the waters are patches of grass, and the whole meadow outside is one of them. So there would be

$$2-6+9=5$$

patches of grass. She did not know what they would look like, but there would have to be five.

Now walk around one of these patches, along the paths. Each path leads from a house to a well or from a well to a house. So on the way house and well take turns, and when one comes back to the beginning, the number of paths is even. Can it be two? Then one goes out on a path and comes straight back along the other side of the same path. That is the whole walk only if the meadow has no more than this one path. But it has nine. So there are at least four.

![Figure 3. Around a patch of grass. Two or three paths are impossible, and with four it works: house, well, house, well.](figs/03-en.svg)

Then came the count with the two sides, which the painter always makes. Five patches with at least four paths each make at least $5\cdot4=20$ sides. But each path has two sides, and nine paths have only $2\cdot9=18$. Twenty sides are needed, and eighteen are there.

So the meadow with the nine paths does not exist. **Nobody can draw nine paths from three houses to three wells without a crossing.** This reason speaks about all paths at once, even about the ones that nobody has tried.

The eight paths can be checked in the same way. They make $2-6+8=4$ patches, which need at least $16$ sides, and there are $16$. So each patch has exactly four paths around it. Each house and each well has at least two paths, so there is no dead end where one would have to turn back. In four steps one therefore meets two different houses and two different wells, and each of these houses has a path to each of these wells. If E and well 1 were on the same patch, they would be joined already. So no patch lies at both of them, and the ninth path has to cross another one somewhere.

::: {.verse}
**The Ninth Path**

| Three houses, three wells, and the grass in between,
| And eight little paths are well drawn on the green.
| The ninth starts at home, and it looks for a way,
| And comes to a path, and it stands there today.
|
| Five patches need twenty good sides all in all,
| And nine paths have eighteen, however they crawl.
| So build a small footbridge, for one or for two,
| And say to the neighbour: "Good morning to you."
:::

## How many bridges are too many?

The count works on other maps too. Take five islands, all joined to one another. They have ten bridges. Without crossings there would be $2-5+10=7$ waters. A walk around a water needs at least three bridges, so $7\cdot3=21$ sides are needed. But ten bridges have only $20$. So one cannot draw five islands, all joined, without a crossing.

Now the same with letters. Suppose that a map in one piece with $v\ge3$ islands and $e$ bridges is drawn without crossings, and that it has $f$ waters. Between two islands there is one bridge at most. A walk of two steps around a water would go out and back on the only bridge of the map. But a map in one piece with three islands has at least two bridges. So each walk has at least three steps, and all waters together need at least $3f$ sides. There are $2e$, so $3f\le2e$. For $f$ we put in what 13.5 says, $f=2-v+e$:

$$\begin{aligned}3(2-v+e)&\le2e\\6-3v+3e&\le2e\\6-3v+e&\le0\\e&\le3v-6\end{aligned}$$

First the bracket was multiplied out, then $2e$ was taken away on both sides, and at the end $6-3v$ went to the other side.

A map in several pieces has even fewer bridges, because one can still add some to join the pieces. So this limit holds for all maps with at least three islands that can be drawn without crossings.

Five islands may have $3\cdot5-6=9$ bridges, and nine are possible.

![Figure 4. Five islands with nine bridges. The tenth, from the island in the middle to the one below, would have to cross another one.](figs/04-en.svg)

On the meadow there is no ring of three, because house and well take turns. On each map without a ring of three a walk around a water has at least four steps. Then in the same way $4f\le2e$, and this gives the sharper limit $e\le2v-4$. For the houses and wells it says $2\cdot6-4=8$.

| Map | Islands | Bridges | Limit $3v-6$ | Without crossings? |
|---|---|---|---|---|
| Four islands, all joined | $4$ | $6$ | $6$ | yes, see 13.5 |
| Corners and edges of a cube | $8$ | $12$ | $18$ | yes, the small square in the large one in 13.5 |
| Five islands, all joined | $5$ | $10$ | $9$ | no |
| Three houses, three wells | $6$ | $9$ | $12$ | no |

Look at the last line. The limit $12$ has nothing against nine paths, and still it does not work. The limits speak in one direction only. If a map has too many bridges, it cannot be drawn. If it does not have too many, one knows nothing yet.

## Only two troublemakers

There are endlessly many maps that cannot be drawn without crossings. In 1930 Kazimierz Kuratowski proved that each of them has one of our two inside it, the five islands or the houses with the wells. Sometimes one has to look twice, because on the paths there may be other small islands that one passes. We take this theorem on trust.

![Figure 5. The two troublemakers, on the left the five islands and on the right the houses and wells. The small islands on the way change nothing.](figs/05-en.svg)

People who make circuit boards know both of them well. The wires are printed on the board as thin lines of copper, and two that touch make a short circuit. If a plan has one of the two inside it, one layer is not enough, and the wire has to go through a hole to the other side of the board.

## An island with at most five bridges

There is one more result that we shall need in the next tale. The number of bridges at an island is its degree. Twelve islands without crossings have at most $3\cdot12-6=30$ bridges, and these have $60$ ends. If each of the twelve islands had six bridges, there would have to be $72$ ends. So one island has at most five.

It is the same for each number of islands. Add the degrees of all islands. Each bridge has two ends, so the sum is $2e$, and this is at most $6v-12$. That is less than $6v$. If each of the $v$ islands had six bridges or more, the sum would be at least $6v$. So **each map without crossings has an island with at most five bridges**.

## The road so far

![Figure 6. The way from the eighth path to the two troublemakers.](figs/06-en.svg)

They came too late for supper. The next morning the painter knocked together a small footbridge out of the door of his shed, and it carried the path from E over another one to well 1. Up on it one can see into both kitchens, and since then there has been a good morning now and again. The shed has no door now, so everybody can count the buckets inside. Five, and in forty years he has never needed a sixth for a map without crossings. Has he been lucky so far, or is there no such map anywhere that needs six?

## The mathematical secret

> **Two graphs that are not planar:** $K_5$ has five dots, all joined to one another. $K_{3,3}$ has three houses and three wells, and each house is joined to each well. Neither can be drawn in the plane without a crossing.
>
> **Limits:** let $G$ be a planar graph with $v\ge3$ dots and $e$ lines, and at most one line between two dots. Then
>
> $$e\le3v-6$$
>
> If $G$ has no ring of three dots, then even $e\le2v-4$.
>
> **Why:** if $G$ is connected, there are $f=2-v+e$ faces. Each has length at least $3$, without triangles at least $4$, and all lengths together are $2e$.
>
> **A dot with few lines:** each planar graph has a dot of degree at most $5$, because all degrees together are $2e\le6v-12<6v$.
>
> **Theorem of Kuratowski (on trust):** a graph is planar if and only if no part of it is a $K_5$ or a $K_{3,3}$, where further dots may lie on the lines of this part.

For $K_5$ we have $10>9$, and for $K_{3,3}$ we have $9>8$. The first limit alone is not enough for $K_{3,3}$, because $9\le12$. If a map has only one or two dots, there is nothing to prove about crossings, and no dot has more than one line.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Suppose somebody has done it | The meadow that nobody has seen | Find out what would have to be true |
| Count the patches first | Five patches of grass | Use the rule of 13.5 without a drawing |
| Count the sides twice | Twenty needed, eighteen there | Prove that it cannot be done |
| Limits $3v-6$ and $2v-4$ | Too many bridges | Throw out maps that are too full |
| One direction only | $9\le12$, and still no | Do not take a limit for a promise |
| At most five bridges | One island in each map | Paint maps, in the next tale |

## Think about it

1. Four houses and two wells, and each house gets a path to each well. What does the limit say? Try to draw it.
2. The ten islands in 13.4, a ring of five with a star inside, have $15$ bridges, and there is no ring with fewer than five islands. The drawing there had crossings. Could one avoid them?
3. Professor Abel says that he can put three houses, three wells and all nine paths on his coffee mug, without a crossing. He is right. How does he do it, and why is this no mistake in our proof?

::: {.answers}
**Answers.** 1. There are $6$ dots and $8$ paths, and $2\cdot6-4=8$, so the limit does not forbid it. It does not promise it either, but one can draw it: put one well on the left, one on the right and the four houses in a column between them. 2. No. Without crossings there would be $2-10+15=7$ waters, each with at least five bridges around it. That makes $35$ sides, but there are only $30$. 3. The mug has a handle. He draws eight paths on the side of the mug so that one end of the handle stands on the patch with E and the other end on the patch with well 1. The ninth path goes over the handle, above the other paths. Our proof is about the flat meadow. It uses the rule "the count is two", and on a mug with a handle this rule does not hold.
:::

## History notes

**Water, gas and electricity.** The Englishman Henry Dudeney invented puzzles for newspapers and magazines. In a book of 1917 he wrote that some old puzzles never leave the world in peace, and that he had received an extraordinary number of letters about this one. He called it "Water, Gas, and Electricity", with three houses that want pipes from three works, and he said that it was much older than electric light and even older than gas. Then he admitted that in the strict sense there is no solution. For those who insisted he had a trick: the owner of the first house allows the water company to lay the pipe for another house straight through his own house.

*Source: H. E. Dudeney, "Amusements in Mathematics", 1917, puzzle 251 and its solution, Project Gutenberg.*

**The engineer who became something else.** Kazimierz Kuratowski was born in Warsaw in 1896, when Poland was on no map. He wanted to become an engineer, and in October 1913 he went to Glasgow. In the list of the mathematics class he stands as Casimir Kuratov, perhaps because he was afraid that nobody could manage his name. At the end of the year he won the class prize in mathematics. He became one of the leading mathematicians of Poland, first of all in topology, the study of shapes without measuring. The theorem on the two graphs that cannot be drawn is from 1930.

*Source: J. J. O'Connor and E. F. Robertson, "Kazimierz Kuratowski", MacTutor.*
