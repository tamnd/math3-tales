---
title: A Stain of Paint
form: 2
quote: "It is a spot. I have seen spots twice as large that were very well behaved."
by: "The sign painter, on his way to the door"
---

The sign painter said that he had spilt nothing worth a word. After that he talked about it for a quarter of an hour. The blue stain in front of the stove lay across four tiles, and no brush and no soap would take it away. Jorlisk walked round it twice, with pins in her mouth, and took a liking to it. It had the shape of no animal, she said at last, so nobody could take offence. She would have a mat of just this shape for the front door, and the painter should write WELCOME on it, as a punishment.

With thin paper and a pencil she took the pattern of the stain, out to the last bulge. A trial mat was cut, and there the trouble began. At the front door lie the same square tiles as at the stove, and a tack goes in only where four tiles meet, because there is wood under the corner. Everywhere else it bends. Oliver fixed the trial mat with one tack. The first guest stepped on it, the mat turned round the tack like the hand of a clock, and the gentleman stood in the street again with his face to the sea. He had been made welcome and sent home in one movement.

So the mat needs two tacks. One may push it over the floor as far as one likes, to the side, up and down. One may not turn it, or the word WELCOME will stand on its head. Can the mat be pushed so that it covers two corners of tiles at the same time?

![Figure 1. The stain on the tiles in front of the stove. The dots are corners where four tiles meet, and here the stain covers only one of them.](figs/01-en.svg)

If you like, cut a piece of any crooked shape out of thin paper and lay it on squared paper whose large squares are smaller than your piece. Push it about without turning it. Are there always two corners under it?

## Nowhere as wide as a tile

One thing was known about the stain: it is larger than a tile. Each side of a tile is $20$ cm long, so a tile has the area $20\cdot20=400$ square centimetres. The pattern paper is printed with small squares of one centimetre, and Alice counted those that lie wholly in the stain.

![Figure 2. The stain on paper with squares of one centimetre. The coloured squares lie wholly in it. The numbers say how many there are on each tile.](figs/02-en.svg)

| Tile | Small squares wholly in the stain |
|---|---|
| upper left | 199 |
| upper right | 46 |
| lower left | 25 |
| lower right | 166 |
| all together | 436 |

The crooked rest at the edge was not counted at all, and there are already $436$, more than $400$.

Then it is simple, said Oliver. Something larger than a tile must somewhere be as wide as a tile. One looks for this place and pushes the mat until two corners that lie side by side are under it. He took the ruler and looked for the widest place. It measures $18$ cm. He tried from top to bottom and found $19$ cm. Two neighbouring corners are $20$ cm apart.

![Figure 3. The widest place from side to side and the longest from top to bottom. Both are shorter than the side of a tile.](figs/03-en.svg)

That is where his thought breaks. A shape can be larger than a tile and still be too narrow in each of the two directions, if it lies slantwise. Oliver had thought only of corners side by side. Two corners may also lie a tile to the side and a tile down from one another, or two to the side and one down. There is no end of such pairs, and he cannot try them one after the other for each crooked shape in the world.

## Endlessly many points

Alice asked herself what goes into which box. The things should be the points of the stain. And two points are good if one comes from the one to the other by whole tiles, so many to the side and so many up or down. When does that happen? When both points lie at the same place in their tiles, for example both $11$ cm from the left side and $7$ cm from the upper side. So the box of a point is its **place in its tile**. It does not matter which tile.

These are good boxes, like the six hooks for the seven tickets: each point has one, and two points in one box are what one wants. A point on a joint would have two places, one at the right side of its tile and one at the left side of the next. So it counts only to the tile on its right or below it. But now comes the question whether there are more things than boxes. The stain has endlessly many points. A tile has endlessly many places. And a stain as small as a button has endlessly many points too, though nobody would promise anything about it. Counting does not help here.

What one has instead of a number is the **area**. Alice cut the pattern along the joints. Four pieces came out, one from each tile. Then she took a frame of the size of one tile and laid the pieces in it, one on the other, each just as it had lain in its own tile, without turning it.

![Figure 4. The pattern cut along the joints: four pieces, each in the frame of its tile.](figs/04-en.svg)

All four pieces lie in one frame of $400$ square centimetres. Together they have at least $436$. If no two of them lay on one another anywhere, they would lie side by side, and then their areas together would be at most the area of the frame. They are not. So somewhere paper lies on paper. This is the pigeonhole principle with areas: if the pieces together are larger than the box, they cannot lie in it in a single layer.

She held the frame to the window. Where one sheet lay, the light was yellow. Where two lay, it was brown, and there she put a needle through.

![Figure 5. The four pieces in one frame, held to the light. The dark part is double. The needle goes through two pieces, 11 cm from the left side and 7 cm from the top.](figs/05-en.svg)

::: {.verse}
**What the Needle Said**

| Four scraps of paper went to bed
|     Upon one tile. "Move up," they said.
| But all of them outgrew the square,
|     And some found others lying there.
|
| Where two lay double, I went through,
|     A needle, and one hole made two.
| Now spread the pattern out: you see
|     Whole tiles between them. Thanks to me.
:::

Then the pieces went back to their places. One hole is now in the upper left tile, $11$ cm from its left side and $7$ cm from its top. The other is in the lower right tile, and there too it is $11$ cm from the left side and $7$ cm from the top. So from one hole to the other it is exactly $20$ cm to the side and $20$ cm down: one tile and one tile.

![Figure 6. The pattern laid out again. Both holes are 11 cm from the left side of their tile and 7 cm from its top, so whole tiles lie between them.](figs/06-en.svg)

## Two holes, two tacks

The mat was as good as fixed. One pushes it until the first hole lies over a corner. Then the second hole lies whole tiles away from a corner, and there is a corner too. Nothing was turned, and WELCOME stands upright. So the sentence about the two points of the stain and the sentence about the two corners under the mat are one and the same.

![Figure 7. The mat at the front door, pushed until the first hole lies over a corner. The second one then lies over a corner too.](figs/07-en.svg)

The argument never asked what the stain looked like. It may be a star, a snake or a heap of splashes that do not touch each other. It may lie across four tiles or across forty. Only one thing was used: its pieces are together larger than one tile.

That there is a double place follows from $436>400$, before anybody lays the pieces on one another. Where it is, only the frame at the window shows.

| | Coats | Stain |
|---|---|---|
| What is shared out | 41 coats | pieces with at least 436 square centimetres |
| Where it goes | 40 hooks | one tile of 400 square centimetres |
| How one measures | by counting | by area |
| What follows | two coats on one hook | two points at the same place in their tiles |

With more paint one gets more. Suppose that no place in the frame had more than two layers. Two full layers cover the area of two tiles, so all pieces together would be at most as large as two tiles. If the stain is larger than that, some place has three layers. Three points of the stain then lie whole tiles apart from each other, and the mat can have three tacks.

## When nothing is promised

If the area is smaller than a tile, it can go well and it need not. A thin slanting streak from one corner to the next one covers two corners and has hardly any area. A stain like a button never does.

And if it is exactly one tile? Take the tile itself, but leave out the right side and the lower side. That takes away no area, because a line has none. Two points in it are always less than $20$ cm apart from side to side, and less than $20$ cm from top to bottom. So they cannot be whole tiles apart. Wherever one pushes this mat, it covers exactly one corner. So the bound cannot be made better: more than one tile is enough, and one tile is not.

![Figure 8. Left: a tile without its right and its lower side has the area of one tile and covers one corner only. Right: a thin streak with a small area covers two.](figs/08-en.svg)

The sign for this kind of boxes: a puzzle speaks of endlessly many points, *whole steps make no difference* to it, and it says something about a size. Then one lays everything on one box and compares areas. With lengths it works as well, on a line in place of a floor.

## The road so far

![Figure 9. From the stain to the two tacks.](figs/09-en.svg)

The painter wrote WELCOME on the mat in blue letters and a good deal of blue beside them, and nobody said a word about it. Alice kept the frame. She had thrown away something for each point, she thought: in which tile it lay. Only the rest had counted, the $11$ and the $7$. Just then a man stood at the counter who wanted to pay and was adding up tickets on his fingers. Does one always need to know a whole number, or is it sometimes enough to know what is left of it?

## The mathematical secret

> **Areas in place of numbers.** If pieces with a total area greater than $A$ lie in a region with the area $A$, then two of the pieces overlap.
>
> **The lemma of the stain.** If a stain on a floor of tiles with the side $1$ has an area greater than $1$, then it has two different points $(x,y)$ and $(x',y')$ for which $x-x'$ and $y-y'$ are whole numbers.
>
> **The same again.** One can push the stain, without turning it, so that it covers two corners of tiles.
>
> **The bound is exact.** With the area $1$ it can fail: the tile without its right and its lower side.

How to read the signs: $x$ says how far a point lies to the right, and $y$ how far down, measured in tiles. The stroke in $x'$ and $y'$ is no calculation. It only marks the second point, so that one can tell the two apart. In the story one hole is at $x=1.55$ and $y=1.35$, the other at $x'=0.55$ and $y'=0.35$, because $11$ cm are $0.55$ of a tile and $7$ cm are $0.35$. So $x-x'=1$ and $y-y'=1$. Corners of tiles are the points for which $x$ and $y$ are both whole numbers; they are called **lattice points**. The letter $A$ is the area of the region in which everything has to find room.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Area in place of a count | 436 square centimetres in a frame of 400 | Use the pigeonhole principle with endlessly many points |
| The place in the tile | 11 cm from the left, 7 cm from the top | Forget the whole tiles and keep the rest |
| Cut and lay on one another | Four pieces at the window | Bring all boxes into one box |
| Push in place of search | The mat with two tacks | Turn two points into two corners |
| The bound is exact | The tile without two sides | Know that one tile is not enough |

## Think about it

1. Why must the pieces not be turned before one lays them on one another?
2. What if the stain consists of three separate splashes, each as large as half a tile? Does the lemma still hold?
3. What if one has a stripe on a long ribbon, in several parts, with a total length of more than $1$ metre? What can one say about two of its points?

::: {.answers}
**Answers.** 1. The needle has to hit the same place in two tiles, equally far from the left side and from the top. If a piece is turned, its hole comes back to another place, and then the two holes need not be whole tiles apart. 2. Yes. The splashes have together one and a half tiles, and that is more than one. One cuts all three along the joints and lays all pieces in one frame. The two points may lie in two different splashes. 3. Two of its points are a whole number of metres apart. One cuts the ribbon into metres and lays them on one another. The parts are together longer than one metre, so two of them overlap.
:::

## History notes

**A mathematician from the sawmill.** The lemma about the stain is named after Hans Blichfeldt. He was born in Denmark in 1873 and came to America at fifteen. For four years he worked as a labourer on farms and in sawmills, and later as a surveyor, and his colleagues marvelled at the sums that he could do in his head. They talked him into studying mathematics. He began at Stanford in 1894, and there he later became a professor. In 1914 he published the principle under the title "A New Principle in the Geometry of Numbers". The proof in this tale needs only two things: cut a shape along straight lines and lay the pieces on one another.

*Source: MacTutor, University of St Andrews, [Hans Frederick Blichfeldt](https://mathshistory.st-andrews.ac.uk/Biographies/Blichfeldt/); for the title of the paper [Wolfram MathWorld, Blichfeldt's Theorem](https://mathworld.wolfram.com/BlichfeldtsTheorem.html).*

**Shapes that answer questions about numbers.** Hermann Minkowski had begun with the geometry of numbers in 1890. He put questions about whole numbers on a floor of corners and looked at which shapes must cover one. The first $240$ pages of his book on it appeared in 1896. His best known theorem speaks of a shape without dents that looks the same after half a turn round a corner: if it is larger than four tiles, it covers a second corner. One gets it from the lemma of the stain, and the workshop of this chapter shows how.

*Source: MacTutor, University of St Andrews, [Hermann Minkowski](https://mathshistory.st-andrews.ac.uk/Biographies/Minkowski/).*
