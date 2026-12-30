---
title: The Sea Between Black and White
form: 2
quote: "I have nothing against the black and nothing against the white. I am complaining about the place where they meet."
by: "The customer, by letter, because of the stairs"
---

The customer had sent the map back for the second time. It showed two islands in an empty sea, one as black as coal and one as white as chalk, and on it was pinned a note: *There is an edge in it.* Victor read the note with a brush between his teeth. He painted all the maps of Topolia, and he did it on the top floor of an old house with a hundred and four stairs. A customer who came to complain had no breath left to do it with, so most of them wrote.

The order had sounded harmless. The sea should hold all the greys from black to white, and a finger that travelled over the map should never cross an edge, not on the water and not at a shore. Oliver had solved it before he sat down. He mixed one good grey, half black and half white, and painted the whole sea with it.

How must one paint the sea, if no finger may find an edge?

## A finger on the map

Professor Abel gave numbers to the paints. Black is $0$, white is $1$, and the greys are the numbers between them, the paler the larger. Then Victor laid a finger on the black island and moved it slowly to the right. He read out $0$, and $0$, and $0$, and at the shore all at once $\frac12$. On the water it stayed at $\frac12$. At the white shore it leapt to $1$. The map had come back with one edge, and Oliver had given it two.

![Figure 1. The map with Oliver's grey, and under it the shade that the finger reads on its way.](figs/01-en.svg)

He did not give up at once. Ten greys in ten stripes, he said, and the leaps would be small. They would be, but there would be eleven of them.

What the customer wanted has a name. A painting is **continuous** if near places have near shades, and one can say this exactly. Point at any place, and say how much the shade may change, $\frac1{100}$ for example. Then there must be some room around that place, on all sides, where the shade changes by less than that. The room may be tiny, but it must be there. At the black shore of Oliver's map there is no such room. However small you draw it, the shade in it changes by $\frac12$.

So Victor was looking for a function, a rule that gives each place $x$ of the map one number $f(x)$ from $0$ to $1$. It had to give $0$ on the whole black island, $1$ on the whole white one, and be continuous everywhere, at the shores too.

## The trail of a cat

While they talked, Euclid the black cat stepped into the black paint. Nobody saw it, because on him it did not show. He walked across the map from the black island to the white one, and each print was a little paler than the one before. The trail had no edge anywhere on the water. Alice, who had been drawing the two islands in her notebook, put her pencil down and asked for a ruler.

In Topolia nobody owns one. This one came from home, in Oliver's pocket. It said that the prints lost one sixteenth of their black for each centimetre:

| Distance from the black shore | 0 cm | 4 cm | 8 cm | 12 cm |
|---|---:|---:|---:|---:|
| Shade of the print | 0 | 1/4 | 1/2 | 3/4 |

And after $12$ centimetres came the white shore. The last print was at $\frac34$, the island was at $1$, and there was the edge again.

![Figure 2. The trail of the cat fades evenly, but it reaches the white shore with the shade 3/4.](figs/02-en.svg)

A paw that loses one twelfth for each centimetre would arrive white, just in time. But that number belongs to this strait. In a strait of three centimetres the same paw would come to the white shore with $\frac14$, and further on there will be a sea that is too narrow for every such number. The paint on a paw shows how far the cat has come. It does not show how far he still has to go.

## Two distances

So Alice measured both. Call the black island $A$ and the white one $B$. The **distance** $d(x,A)$ of a place $x$ from an island is the length of the shortest way to it, and on the island itself it is $0$. Victor put four paper boats on the sea and numbered them. Each boat has two distances. Boat 2, for example, has $4$ centimetres to black and $8$ to white. Of these $12$ centimetres the black part is $4$, a third, so its water gets the shade $\frac13$. This works for boats 1, 3 and 4 as well, and it is one formula for the whole map:

$$f(x)=\frac{d(x,A)}{d(x,A)+d(x,B)}.$$

| Boat | To black | To white | Shade |
|---|---:|---:|---:|
| 1 | 2.2 cm | 14.7 cm | 0.13 |
| 2 | 4 cm | 8 cm | 0.33 |
| 3 | 7.8 cm | 5.9 cm | 0.57 |
| 4 | 11.6 cm | 2.7 cm | 0.81 |

![Figure 3. Four boats and their two distances. The line to the nearest shore is the one that counts.](figs/03-en.svg)

On the black island the upper number is $0$, and the shade is $0$. On the white island $d(x,B)$ is $0$, the fraction has the same number above and below, and the shade is $1$. Victor painted until the evening. The bays and capes gave no trouble, for the formula asks only how far they are.

![Figure 4. The finished sea. Under it the shade along the same path as in Figure 1.](figs/04-en.svg)

It also gives a sea that nobody had expected. Far outside, a thousand centimetres from black and a thousand and ten from white, the shade is $0.498$. From there the two islands look nearly the same distance away, so the ocean at the end of the world is a middle grey, and Oliver's good paint was not wasted.

## Why no edge can be left

A finger that moves by one centimetre changes its distance from an island by at most one centimetre. Suppose the island were three centimetres nearer after the step. Then one could take the step first and go on from there, and this whole way would be shorter than the old shortest way. That cannot be.

What is the worst that a step can do to the shade? It goes straight away from black and straight towards white. For boat 2 the distances $4$ and $8$ become $5$ and $7$. The sum stays at $12$, and the shade goes from $\frac4{12}$ to $\frac5{12}$. A step of length $t$ changes the shade there by at most $\frac t{12}$, and in general by at most

$$\frac t{d(x,A)+d(x,B)}.$$

On this map the sum is nowhere less than $12$. The way from black to the boat and on to white leads from one island to the other, and the strait is $12$ centimetres wide. A step of a millimetre therefore changes the shade by $\frac1{120}$ at most. The customer allows $\frac1{100}$? Then a millimetre of room is enough at each place, at the shores as well as on the open water.

::: {.verse}
**What the Boatman Answered**

| I asked a boatman, "Is it dark
| Or pale, the water where you float?"
| He lit his lamp and made a mark
| Of two small numbers in his boat.
|
| "It's four to black and eight to white,
| So I have one part out of three.
| Ask not the water, dark or bright.
| Ask how far off the islands be."
:::

## An island without a shore

All of this hangs on one thing: the sum under the line must never be $0$. Oliver wanted to see it happen. He asked Victor for a small strait, then a smaller one, and at last he pushed the white island against the black one until they touched. They must not share a point, so he took the shore away from the black island. It kept all its land but lost the thin line at its rim.

Now look at the place where they touch. It belongs to the white island, so its shade must be $1$. But the black island comes as near to it as one likes. No way to it is the shortest now, so one takes the number down to which the lengths go. This is $0$, and the formula says $\frac00$. The formula is not to blame. On the left of this place everything is black, however near one looks, and no paint in the world gets from $0$ to $1$ in no room at all.

![Figure 5. On the left the black island has lost its shore and touches the white one. On the right two closed sets come nearer and nearer and never touch.](figs/05-en.svg)

A set that contains all the points to which it comes arbitrarily near is **closed**. A closed set has its shore. If both distances of a place are $0$, then the place belongs to both closed islands, and that cannot be, since they have no common point. So the two conditions are these: the islands are closed, and they do not meet.

Is a strait of some fixed width needed too? The right side of Figure 5 shows that it is not. A straight road runs to the right without end, and a coast comes down towards it, $\frac1x$ above the road after $x$ kilometres. After $10$ kilometres the gap is at most $0.1$, after a thousand it is at most $0.001$, and it never closes. The road is black, the coast is white, and between them the sum is small but nowhere $0$. The painting becomes steeper and steeper, and no paw that fades at a fixed speed could make it. The finger needs shorter and shorter steps, but at each place there is some room.

## Read from the outlines

At the end Victor did something that belongs to his trade. He drew a thin outline through all the places with the shade $\frac12$, one through $\frac14$ and one through $\frac34$. Weather maps have such lines for warmth, and walking maps have them for height.

Let $U_{1/4}$ be all places that are darker than $\frac14$. It is the black island with a belt of dark water. Around each of its places there is some room that is still darker than $\frac14$, because the painting is continuous. A set with this property, some room around each of its places, is **open**. In the pictures an open set has a dashed edge, since its edge does not belong to it. The black island lies in $U_{1/4}$, this lies in $U_{1/2}$, and this lies in $U_{3/4}$.

![Figure 6. The outlines of 1/4, 1/2 and 3/4. On the side of the black island, everything before a dashed line is darker than its number.](figs/06-en.svg)

| Boat | In $U_{1/4}$? | In $U_{1/2}$? | In $U_{3/4}$? | So the shade is |
|---|---|---|---|---|
| 1 | yes | yes | yes | less than 1/4 |
| 2 | no | yes | yes | 1/4 or more, less than 1/2 |
| 3 | no | no | yes | 1/2 or more, less than 3/4 |
| 4 | no | no | no | 3/4 or more |

Three outlines already tell a quarter from a quarter. With an outline for each number, the paint is not needed at all. The outlines with larger numbers than the shade contain the place, and the others do not.

The rule of the two distances works for other things than paint. If one weather station reports $10$ degrees and another $22$, and nothing is known between them, one can give a village the share that boat 2 has, one third of the way, and guess $14$ degrees. With more stations one does the same, and near ones count more than far ones.

## The road so far

![Figure 7. The road from one flat grey to the outlines.](figs/07-en.svg)

::: {.verse}
**The Trail of the Cat**

| The cat walked out as black as night,
| His prints grew pale behind.
| He never asked how far the white
| Was still for him to find.
|
| Two numbers, one for either shore,
| And one part out of three:
| Then there is no edge any more
| On land or on the sea.
:::

The customer kept the map. In the evening Professor Abel wiped the ruler clean, and he did not give it back to Oliver. He put it into a drawer, turned the key and put the key into his waistcoat. "And tomorrow we paint without it," he said. Victor looked at the map. The distances had made the paint, and the paint had made the outlines. But if nobody can measure, there are no distances. Can one begin at the other end, with the outlines?

## The mathematical secret

> **Two closed sets in a metric space.** Let $X$ be a space with a distance $d$, and let $A$ and $B$ be closed sets that are not empty and have no common point. Then the function
>
> $$f(x)=\frac{d(x,A)}{d(x,A)+d(x,B)}$$
>
> is continuous from $X$ to $[0,1]$. It is $0$ exactly on $A$ and $1$ exactly on $B$. For each $r$ with $0<r\le1$ the set $U_r=\{x:f(x)<r\}$ is open and contains $A$, and if $r<s$, then $\overline{U_r}\subseteq U_s$.

How to read the signs. $[0,1]$ is the set of all numbers from $0$ to $1$, with both ends. $d(x,A)$ is the greatest number that is not larger than any distance from $x$ to a point of $A$. For a closed island on paper it is the length of the shortest way. The curly brackets collect all $x$ for which the condition after the colon is true. A line over a set, $\overline{U_r}$, means its **closure**: the set together with all the points to which it comes arbitrarily near. The sign $\subseteq$ says that the left set lies in the right one, or is equal to it. The last statement holds because the points of $\overline{U_r}$ have at most the shade $r$, and $r$ is less than $s$. If one of the two sets is empty, no formula is needed: paint everything in the colour of the other.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Continuous: near places, near shades | A finger that finds no edge | To say exactly what "no edge" means |
| $d(x,A)$, the distance from a set | A boat and its nearest shore | It changes by at most the length of the step |
| The share $\frac{d(x,A)}{d(x,A)+d(x,B)}$ | One part in three | A painting that is black on $A$ and white on $B$ |
| $A$ and $B$ closed, no common point | The island that lost its shore | The sum of the distances is never $0$ |
| The sets $U_r$, darker than $r$ | Outlines with numbers | One can read the painting from them |

## Think about it

1. A boat is $6$ centimetres from black and $18$ from white. What is its shade? Where are the boats with the shade $\frac12$?
2. The islands are now two single points of a line, $A$ at $0$ and $B$ at $1$. What shade has the place $x$ between them? What shade has the place $-1$?
3. The black island is the interval from $0$ to $1$ without its right end, and the white one is the interval from $1$ to $2$ with both ends. Why is there no painting of any kind that is $0$ on the first, $1$ on the second and continuous?

::: {.answers}
**Answers.**

1. The shade is $\frac6{24}=\frac14$. A boat with the shade $\frac12$ has the same distance from both islands.
2. Between them the distances are $x$ and $1-x$, their sum is $1$, and the shade is $x$ itself. At $-1$ the distances are $1$ and $2$, so the shade is $\frac13$. The sea on the far side of the black island gets paler too.
3. The place $1$ is white and must have the shade $1$. In each room around it, however small, there are places just to the left of $1$, and they are black. So the shade changes by $1$ in each room, and the painting is not continuous.
:::

## History notes

**The captain with the lines.** In September 1699 the astronomer Edmond Halley sailed out to explore the shores of the Atlantic, and he came back a year later. A compass needle does not point exactly to the north, and the error is not the same in each place. Halley published charts of this variation of the compass. They were the first charts with lines through the places where this error is the same. A sailor could find his line and read the number on it. Victor's outlines with $\frac14$, $\frac12$ and $\frac34$ are lines of the same kind, only that they carry a shade of grey.

*Source: J J O'Connor and E F Robertson, Edmond Halley, MacTutor History of Mathematics Archive, University of St Andrews, mathshistory.st-andrews.ac.uk.*
