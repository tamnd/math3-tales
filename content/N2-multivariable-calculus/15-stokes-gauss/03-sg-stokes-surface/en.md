---
title: Nets Sewn Together
form: 2
quote: "My seams are first class. I only wish that one of them were a door."
by: "Oliver, from inside his own work"
---

Oliver had sewn himself into a bag, and he had done it carefully.

He had found two nets in the hut of the stream warden. One was flat, and the other was a half ball, and both fitted the same hoop. So he laid the flat one on the kitchen floor, pulled the half ball over his head, and sewed the two together all along the hoop. He did it from the inside, because there one can hold the needle better. The seam was small and even. When he had tied the last knot, he looked for the way out.

While he waited for somebody to find the scissors, he thought about labels. In the last tale the labels of all meshes together gave the flow of the curl through a net. How large would this sum be for his bag, if one hung it in the stream? The warden had found $\pi$ for the half ball and $\pi$ for the flat net. So for the bag, he thought, it must be $2\pi$.

![Figure 1. Oliver sits in his bag. The half ball is above him, the flat net is under him, and the seam runs along the old hoop.](figs/01-en.svg)

To see what was wrong with this, we go back to the evening before.

## Four nets for one hoop

It had begun with the bell net of the last tale, when the knot gave way and it hung down through its hoop like a sock. The warden had then tried everything that fits on a hoop of one metre, always at the same place of the stream, in the field $\mathbf F=(z,x,y)$ with the curl $(1,1,1)$. She chose the upper side each time, so the arrow $\mathbf n$ pointed upwards. That means on each of these nets a walk round the hoop against the clock, as seen from above. The curl through each net was taken from the labels at the meshes, for very fine nets.

| Net on the hoop | Area in square metres | Lowest and highest place | Flow of the curl |
|---|---:|---:|---:|
| flat | $3.14$ | $0$ and $0$ | $\pi$ |
| bell, standing | $5.33$ | $0$ and $1$ | $\pi$ |
| bell, hanging like a sock | $5.33$ | $-1$ and $0$ | $\pi$ |
| half ball | $6.28$ | $0$ and $1$ | $\pi$ |

![Figure 2. Four nets, cut through the middle and seen from the side. All of them end at the same hoop.](figs/02-en.svg)

The flat net can be checked in the head. The part of $(1,1,1)$ along $\mathbf n=(0,0,1)$ is $1$, and the area is $\pi$. For the others there is a reason that needs no labels. By Stokes's theorem the number for a net is the sum of the water along its hoop. The hoop is the same and the way round is the same, so there is only one sum for all four.

This is useful when the net that one has is difficult and another net on the same hoop is easy. Below the mill the field is $(yz,\ xz+x,\ xy)$. Its curl is

$$(x-x,\ y-y,\ (z+1)-z)=(0,0,1).$$

How large is its flow through the half ball? Nobody has to calculate on a ball. Through the flat net it is $1$ times the area, $\pi$, so through the half ball it is $\pi$ too. But look first whether the field is good on both nets. In the pond with the hole it is not, and there this exchange is not allowed.

## Four pieces from an envelope

There is a gap in this. In the last tale the theorem was for one piece of net that can be laid out as one rectangle. The half ball had come from Edmund & Sons by post, in an envelope, as four pieces with the remark that assembling them was a pleasure. Each piece is a quarter of it and has three threads as its edge: a quarter of the hoop, one seam up to the top, and another seam down again.

Take the seam in the east and walk it up from the hoop to the top. It is a quarter of a circle. At the angle $a$ above the hoop the place is $(\cos a,0,\sin a)$, and one walks in the direction $(-\sin a,0,\cos a)$. The water there is $(z,x,y)=(\sin a,\cos a,0)$, so along the way it is $-\sin^2a$. From $0$ to a right angle the average of $\sin^2a$ is $\frac12$, and the way is $\frac\pi2$ long. So this seam gives $-\frac12\cdot\frac\pi2=-\frac\pi4$.

The other threads go the same way. We count in quarters of $\pi$, so the seam in the east is $-1$. The seams in the north and in the west give $+1$ on the way up, the seam in the south gives $-1$, and each quarter of the hoop gives $+1$. Walking down, a seam gives the opposite number.

| Piece | Hoop | Seam up | Seam down | Together |
|---|---:|---:|---:|---:|
| 1, from east to north | $1$ | north, $+1$ | east, $+1$ | $3$ |
| 2, from north to west | $1$ | west, $+1$ | north, $-1$ | $1$ |
| 3, from west to south | $1$ | south, $-1$ | west, $-1$ | $-1$ |
| 4, from south to east | $1$ | east, $-1$ | south, $+1$ | $1$ |
| all four | $4$ | $0$ | $0$ | $4$ |

![Figure 3. The four pieces from above, drawn a little apart. Each seam is walked up for one piece and down for its neighbour.](figs/03-en.svg)

The last line says it. Every seam stands in the table twice, with opposite signs, and only the hoop is left: $4$ quarters of $\pi$, which is $\pi$.

Alice did not quite believe a table that came out so well, and looked for a second way to the numbers $3,1,-1,1$. Here the curl is $(1,1,1)$ at every place. So one only has to look at a piece from the east, from the north and from above, and add the areas of the three shadows. A shadow counts plus if the arrows $\mathbf n$ point towards the one who looks, and minus if they point away. Each shadow is a quarter of a disc, with the area $\frac\pi4$. The arrows of piece 1 point to the east, to the north and upwards, which makes $1+1+1=3$. Those of piece 3 point to the west, to the south and upwards, which makes $-1-1+1=-1$. It agreed. With a curl that changes from place to place, this short way is not open.

So the theorem holds for every net that is sewn from such pieces, if on each seam the two walks run in opposite directions. That means that the arrows $\mathbf n$ of neighbours stand on the same side of the cloth. Can every decent net be cut into such pieces? For the nets in this chapter we can see the cuts. For all others we take it on trust here. The proof needs the tools of a later volume, G4.

## Where the hoop has gone

Now to Oliver. In his bag the hoop is a seam as well. For the half ball with $\mathbf n$ upwards it is walked against the clock. So for the flat net below it must be walked with the clock, or the two nets do not fit together. By the right hand, the arrow of the flat net then points down. Seen from the bag, both arrows point outwards.

![Figure 4. At the seam the two walks must be opposite. Then both arrows point out of the bag.](figs/04-en.svg)

The half ball gives $\pi$ and the flat net gives $-\pi$. Together that is $0$. When Oliver had added $\pi+\pi$, he had counted one net from outside and the other from inside.

And it does not depend on his bag. A closed bag has seams only, whatever pieces it is made of, and each seam falls out. So for every good field the flow of its curl through a closed bag is $0$.

::: {.verse}
**No Way Out**

| He sewed the net from end to end,
|     He sewed it tight and neat,
| And when the final knot was tied,
|     His work was quite complete.
|
| He looked about him for an edge,
|     And then he looked once more.
| A bag that is a bag all round
|     Has neither hoop nor door.
:::

## The last seam

When he was free again, Oliver wanted to make something without any danger. There were five square nets left. He sewed them one after the other into a strip, which was to be a belt for Euclid. While he threaded the needle for the last seam, Euclid lay down on the end of the strip, rolled over on his other side and took the net with him. So the last square lay with its back up, and the belt was closed with a half twist.

Alice drew the walks on it. She began with one square, against the clock, and gave each next square the walk that is opposite on the common seam. That went well four times. At the fifth seam, where the last square meets the first, both walks ran in the same direction.

![Figure 5. Five squares in a belt. Without a twist all five seams fit. With a half twist the last seam is walked twice in the same direction.](figs/05-en.svg)

Could one not turn the walk of the last square round? Then the last seam fits, but the fourth one does not. Each time one repairs a seam in this way, the fault moves on to another one. In the belt without a twist one can choose an outer side and an inner side. Here one comes from one side to the other by going round once. This belt, which mathematicians call a **Möbius band**, has no two sides. So nobody can say what "through it" means, and the theorem says nothing about it.

That this is more than a question of words, one can see at the pond with the hole. There the curl is $0$ at every place beside the hole. Lay both belts round the hole, at a distance from it. The belt without a twist has two edges, one further out or higher than the other, and with one chosen side they are walked in opposite directions. The sum is $2\pi-2\pi=0$, as it must be. The belt with the half twist has one single edge. It goes round the hole twice before it closes, and the sum along it is $4\pi$.

| Belt round the hole | Edges | Sum along the edge | Curl at each place |
|---|---|---:|---:|
| no twist | two | $2\pi-2\pi=0$ | $0$ |
| half twist | one, twice round | $4\pi$ | $0$ |

![Figure 6. The two belts round the hole. Where the belt is blue, we see its back. With a half twist there is only one edge, and one comes back to the start after two rounds.](figs/06-en.svg)

Somebody who used the theorem here without looking for two sides would get $4\pi=0$.

## The road so far

![Figure 7. From four nets on one hoop to a belt without sides.](figs/07-en.svg)

Euclid did not wear the belt. But he liked the bag, and so the warden mended it, this time from outside. Then she hung it in the stream to see whether the seam would hold. Of the curl one knew the answer before, for through a closed bag its flow is $0$. But the water itself goes in and out through all the meshes. What can such a skin tell about the inside?

## The mathematical secret

> Let $S$ be a net made of finitely many pieces as in the last tale, with a side $\mathbf n$ that fits from piece to piece. Let $\partial S$ be its edge, walked with the head on the side of $\mathbf n$ and $S$ on the left. Let $\mathbf F$ have continuous first partial derivatives on an open region around $S$.
>
> **Stokes's theorem:** $$\oint_{\partial S}\mathbf F\cdot d\mathbf r=\iint_S\operatorname{curl}\mathbf F\cdot\mathbf n\,dS.$$
>
> **Same edge, same number:** if two such nets have the same edge, walked in the same direction, and $\mathbf F$ is good in this way on both of them, then the flow of its curl is the same through both.
>
> **No edge, no sum:** for a closed net, $\iint_S\operatorname{curl}\mathbf F\cdot\mathbf n\,dS=0$.
>
> **Without two sides** the theorem does not apply.

The edge $\partial S$ may consist of several closed curves, as in the belt. Then one adds the sums along all of them, each in its own direction. A surface on which the sides can be chosen to fit is called **orientable**. What we have taken on trust is that a general surface with an edge can be cut into pieces.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Same hoop, same number | The flat net and the half ball | Take the net on which the sum is easy |
| Seams fall out | Four pieces from an envelope | Carry the theorem from one piece to a whole net |
| A closed bag gives $0$ | Oliver looks for the door | Know the curl through a closed skin without a calculation |
| Two sides are needed | Euclid's belt | Notice when the theorem may not be used |

## Think about it

1. Somebody bends the hoop. Its height is now sometimes above $0$ and sometimes below, but seen from straight above it is still the round circle with radius $1$. What is the sum along it in the field below the mill, whose curl is $(0,0,1)$?
2. From a closed bag in some good field one cuts out a small lid. The flow of the curl through the lid, counted outwards, is $0.3$. What is it through the rest of the bag, and in which directions does one walk round the cut for the two parts?
3. Oliver closes a strip of five squares after turning its end by a whole turn, so two half twists. Do all five seams fit?

::: {.answers}
**Answers.** 1. It is $\pi$ again. Take any net on the bent hoop. For the curl $(0,0,1)$ one only counts the shadow of each mesh from above, and all shadows together make the disc with the area $\pi$. 2. The whole bag gives $0$, so the rest gives $-0.3$. Lid and rest have the cut as their common edge, and with both arrows outwards they walk it in opposite directions. 3. Yes. Each half twist turns the walk of the last square over once, and after two of them it is as before. This belt has two sides and two edges, and the theorem can be used.
:::

## History notes

**Twice in one year.** In 1858 August Möbius studied a question about solids with flat faces, which the Academy in Paris had asked. On the way he found surfaces with only one side. He wrote about them for the Academy, but the text was discovered only after his death. In the same year Johann Benedict Listing in Göttingen found the band as well, and neither of them knew of the other. Listing was a little earlier, and he was also the first to print it. Still it is named after Möbius. Another word of Listing's has stayed: in a letter of 1836 he called his new subject "topology".

*Source: J. J. O'Connor and E. F. Robertson, "August Ferdinand Möbius" and "Johann Benedict Listing", MacTutor History of Mathematics.*
