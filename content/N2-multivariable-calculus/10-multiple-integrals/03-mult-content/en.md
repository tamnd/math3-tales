---
title: An Edge That Weighs Nothing
form: 2
quote: "I have a rope, a nail and no doubts."
by: "The mason of the round room, before the roof came"
---

The mason who built the third room had owned a rope and no ruler. He had hammered a nail into the ground, tied himself to it with one metre of rope, and put up the wall wherever the rope held him back. So the floor was round. Behind the curved oak door the snow lay one metre deep everywhere, as flat as a table, and it should have been the easiest heap in the whole store. Yet the milkman had never known what to pay for it.

"In the middle my boxes are perfect," he said. "But at the wall every box is half in the snow and half in the stones, and then there is the word 'about' on the bill."

Oliver proposed round boxes. He fetched some milk tins, and for a while they pushed the tins together on the doorstep and looked at the holes between them. The holes had bent edges too, and more of them than before.

Alice left the boxes as they were and changed the floor. She drew a square around the room, two metres by two, with the nail of the mason in the middle as the place $(0,\ 0)$. Inside the room the snow is $1$ metre high. In the corners of the square, where there is no room and no snow, the height is $0$. Now it was a heap on a square floor, and for such a floor she had nets.

![Figure 1. The round room in the square that Alice drew around it, and the map from above. Inside the circle the height is 1 metre, outside it is 0.](figs/01-en.svg)

It was no longer a gentle heap, though. In the blue room the height had no jumps, and therefore Alice had been able to promise that in a fine net the two lids of each field come close together. Here the height jumps by a whole metre at the wall. Take a field through which the edge runs. Its lowest height is $0$ and its highest is $1$. Make the field as small as a flake, and the lowest is still $0$ and the highest is still $1$. What will become of the lower sum and the upper sum when the gaps refuse to get lower? You may guess before you read on.

## Counting the edge fields

They counted. A net with $4$ strips for each metre has $64$ fields on the square, each with an area of $\frac1{16}$. Of these, $32$ lie wholly inside the room, and the edge runs through $28$. So the lower sum is $\frac{32}{16}=2$ cubic metres, and the upper sum is $\frac{32+28}{16}=3.75$. The table shows what finer nets do.

| Strips per metre | Fields inside | Edge fields | Lower and upper sum | Area of the edge fields |
|---:|---:|---:|---|---:|
| 2 | 4 | 12 | 1 and 4 | 3 |
| 4 | 32 | 28 | 2 and 3.75 | 1.75 |
| 16 | 732 | 124 | 2.859 and 3.344 | 0.484 |
| 128 | 50920 | 1020 | 3.108 and 3.170 | 0.062 |

![Figure 2. The same floor with 4 and with 16 strips per metre. Blue fields lie wholly inside the room. The edge runs through the orange ones.](figs/02-en.svg)

The gaps stay one metre high, as Alice had feared. But they stand on less and less floor. The edge fields become more numerous, and at the same time so much smaller that all of them together nearly disappear.

![Figure 3. The pieces between the two lids, with 4 and with 16 strips per metre. Each piece is 1 metre high in both pictures, and only the floor below the pieces shrinks.](figs/03-en.svg)

Will it always go on like this? Send an ant along the edge, from the place that lies straight to the east of the nail to the place that lies straight to the north. On this quarter of the way the ant walks to the west and to the north, and never back. It enters a new field only when it crosses a line of the net. With $k$ strips per metre there are $k-1$ lines of each direction in between, and the ant crosses each of them once. So it visits at most $1+2(k-1)=2k-1$ fields. The whole edge has four such quarters and fewer than $8k$ fields, and each field has the area $\frac1{k^2}$:

$$8k\cdot\frac1{k^2}=\frac8k$$

With a thousand strips per metre, all the edge fields together are smaller than a postcard.

![Figure 4. A quarter of the edge with 8 strips per metre. The ant enters a new field at each of the 14 dots, so it visits 15 fields.](figs/04-en.svg)

Here is the word for such an edge. A set has **content zero** if for each allowed amount $\varepsilon$, however small, one can cover the set with *finitely many* boxes whose volumes add up to less than $\varepsilon$. On a floor the boxes are flat fields, and the volume is their area. So the edge of the round room has content zero, the gap between the two sums becomes as small as one likes, and the room has an exact volume. The snow is $1$ metre high, so this volume has the same number as the area of the floor, and you know that one from school: $\pi\approx3.14$. The room holds $\pi$ cubic metres, and the milkman owed the valley $314$ glasses.

## Who owns the edge?

He took up his pencil and put it down again. Does the snow exactly on the edge belong to the room or to the wall? He did not wish to pay for a wall. Oliver offered to bring him the edge, so that they could see how much it was. He swept along the wall, and he took great care to take nothing from the inside. When he came out, his shovel was empty. The milkman looked at it from both sides and wrote: *Edge, 0 glasses.*

::: {.verse}
**A Bill for the Edge**

| He swept along the curving wall
|     With all the care he had,
| And brought us out no snow at all,
|     And nobody was sad.
|
| Who owns it, then, the room, the stone?
|     We gave it to the cat.
| It now is hers, and hers alone,
|     And has not made her fat.
:::

The sums agree with the shovel. Suppose that the snow were $5$ metres high exactly on the edge. Only the boxes on the edge fields would notice. In the net with $128$ strips the upper sum would grow by $4\cdot0.062\approx0.25$, and in finer nets by less and less, down to nothing. Heights on a set of content zero never change an integral, as long as they have a bound.

## Boards along a bend

Not every room has a mason with a rope. Suppose that an edge follows the curve $y=x^2$ from $x=0$ to $x=1$. Cut the floor below it into $n$ equal strips, and in each strip lay one board over the curve, from its lowest place in the strip to its highest. All the boards are $\frac1n$ wide. Push them sideways, all into one column. Each board begins at the height where the one before it has ended, so they fill the column from $0$ to $1$ without a gap. Together they have the area $\frac1n$.

![Figure 5. Left: 4 boards and 12 boards along the curve y = x². Right of each: the same boards pushed into one column, 1 high and 1/4 or 1/12 wide.](figs/05-en.svg)

| Set on the floor | How one covers it | Total area |
|---|---|---|
| one point | a square with the side $s$ | $s^2$ |
| a straight piece of $1$ metre | one board of the width $s$ | $s$ |
| the edge of the round room | the edge fields | less than $\frac8k$ |
| the curve $y=x^2$ up to $x=1$ | $n$ boards | $\frac1n$ |

The boards work for the curve of every continuous function on a closed piece of the line, also when it goes up and down. A board is the piece between the lowest and the highest place in one strip, and that is just what lies between the two lids. Alice's promise from the blue room says that these pieces together become as small as one likes. In the same way, the surface of a heap without jumps has content zero in space. It is only the skin of the snow.

Now one can say which jumps are harmless. A **jump** is a place at which the height is not continuous: as near to it as one likes there are heights that differ from its own by some fixed amount, as by $1$ metre at the wall. Let a height on a closed box have a bound, say $M$, so that it lies between $-M$ and $M$, and let all its jumps lie in a set of content zero. Cover the jumps with finitely many boxes of a total below $\varepsilon$. On them the two lids are at most $2M$ apart, so they cost less than $2M\varepsilon$.

Make each of these boxes a little wider, so little that the total stays below $\varepsilon$. Then no jump lies on the edge of the covered part, and the rest of the floor can be taken with its whole edge and still has no jump. So on the rest the promise of the blue room holds. **A height with a bound whose jumps have content zero is integrable.**

This gives us the integral over a floor $D$ of almost any shape: draw a box around it, and put $0$ where $D$ is not. A larger box only adds zeros. There are two conditions. The edge of $D$ must have content zero, and then one calls $D$ **Jordan measurable**. And the height on $D$ must have a bound, and its jumps inside $D$ must have content zero too. If one cuts a floor along a line of content zero, the volumes over the two parts add up to the whole.

## The dust

"Then everything thin is harmless," said Oliver, and he looked for something thinner than a line. He found dust. On a floor of one metre by one metre, let the snow be $1$ metre high at each place whose two coordinates are both fractions, such as $(\frac12,\ \frac37)$, and let all other places be bare. Between any two fractions there are more fractions, and also numbers like $\frac{\sqrt2}2$ that are none. So *each* field, however small, has dust in it and bare places too.

![Figure 6. The dust of the fractions, with denominators up to 5, up to 10 and up to 20. The white bands beside the simple fractions fill up later: with all denominators there is no field without dust.](figs/06-en.svg)

Each field has the lowest height $0$ and the highest height $1$. On every net the lower sum is $0$, the upper sum is $1$, and the milkman can look for the price as long as he likes. This heap has no volume. The dust does not have content zero either. Suppose that finitely many boxes, each with its edge, cover all the dust. If they left one place of the floor free, they would leave a small free square around it, and in this square there would be dust. So they leave nothing free. They cover the whole floor, and their areas add up to at least $1$, never to less than a small $\varepsilon$.

But what if *infinitely many* boxes were allowed? One can write the dust as a list, first the places with small denominators, then those with larger ones. Let the first place have a board of the area $\frac\varepsilon2$, the second one of $\frac\varepsilon4$, the third one of $\frac\varepsilon8$, and so on. Every place gets its board, and all of them together have no more than $\varepsilon$.

![Figure 7. Boards for a list without an end. Each one has half the area of the one before, and all of them fit on a strip of the area ε.](figs/07-en.svg)

A set that can be covered so has **measure zero**. Henri Lebesgue proved that a height with a bound is integrable exactly when its jumps have measure zero. The proof belongs to a later volume, and we take it on trust. The dust heap does not contradict him, because it jumps at *every* place of the floor: next to each bare place there is dust, and next to each grain there is a bare place.

## The road so far

![Figure 8. The road from the round room to the rule about jumps.](figs/08-en.svg)

The milkman paid his $314$ glasses. He could now have a volume for each room of the store, and he was not happy, for somebody had to add up the boxes. With $128$ strips per metre there were more than fifty thousand for one small room. On the wall behind him hung a knife as long as a door, and it had a handle at both ends, as if it were meant for two. Could one not cut the snow, instead of building it?

## The mathematical secret

> **Content zero:** a set $Z$ has content zero if for each $\varepsilon>0$ there are *finitely many* boxes $B_1,\dots,B_k$ that cover $Z$, with
>
> $$v(B_1)+\cdots+v(B_k)<\varepsilon$$
>
> The graph of a continuous function on a closed box has content zero.
>
> **Harmless jumps:** let $f$ be a function with a bound on a closed box $Q$. If the places where $f$ is not continuous form a set of content zero, then $f$ is integrable on $Q$.
>
> **Integral over a region:** let $D$ lie in the box $Q$, and let the edge of $D$ have content zero. Let $f$ have a bound on $D$, and let it be continuous on $D$ except in a set of content zero. Let $f_D$ be $f$ on $D$ and $0$ outside. Then $f_D$ is integrable on $Q$, and one writes
>
> $$\iint_Df\,dA=\iint_Qf_D\,dA,\qquad v(D)=\iint_D1\,dA$$
>
> If two such regions $D_1$ and $D_2$ have only a set of content zero in common, then the integral of $f$ over both together is the sum of the two integrals.

How to read the signs: $v(B)$ is the area of $B$ on a floor and the volume of $B$ in space. The letter $D$ below the sign of the integral names the floor on which the heap stands. The edge of $D$ is made of the places that have points of $D$ and points outside $D$ as near as one likes. In $v(D)$ the heap is $1$ high, so its volume has the same number as the area of its floor. In the story, $v(D)=\pi$ for the round room.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Put $0$ outside | The square around the round room | Use nets for a floor of any shape |
| Edge fields | High gaps on less and less floor | See why the jump does no harm |
| Content zero | Finitely many boards, together smaller than any cup | Know which lines one may neglect |
| A curve without jumps | The boards pushed into one column | Check an edge without counting fields |
| The dust | Snow and bare floor in each field | Know that a heap can have no volume |
| Measure zero | Boards of $\frac\varepsilon2$, $\frac\varepsilon4$, $\frac\varepsilon8$ and so on | Read Lebesgue's test |

## Think about it

1. Why does the edge of a triangle have content zero, although two of its sides may lie across the net?
2. Oliver changes the height of the snow at a million places, each time by less than $10$ metres. Why does the milkman not change the bill?
3. What if the snow is $1$ metre high at the places $(\frac12,\ 0)$, $(\frac13,\ 0)$, $(\frac14,\ 0)$ and so on without end, and $0$ elsewhere? Does this heap have a volume?

::: {.answers}
**Answers.** 1. Each side is a straight piece. It is the graph of a continuous function, or it is upright, and then one thin board covers it. Three sets of content zero together have content zero: cover each of them with boards of a total below $\frac\varepsilon3$. 2. A million points can be covered by a million squares as small as one likes, so they have content zero. Heights with a bound on such a set do not count. 3. Yes, its volume is $0$. All these places lie on one side of the floor, which is a straight piece, and one thin board covers it. So there are infinitely many jumps, and still they have content zero.
:::

## History notes

**A function that makes integrals lose their meaning.** In 1829 Peter Gustav Lejeune Dirichlet published a paper on series of sines and cosines in Crelle's journal. On its last pages he asks for which functions one may speak of an integral at all. As a warning he gives an example: let the function have one fixed value when $x$ is a fraction, and another fixed value when it is not. It has a definite value at every place, and yet, he writes, its integrals would lose all meaning. Oliver's dust heap is this function with two directions in place of one.

*Source: P. G. Lejeune Dirichlet, "Sur la convergence des séries trigonométriques", 1829, arXiv 0806.1294.*

**Stores for snow.** In the mountains of Mallorca there are houses that were built for snow. People dug a hole into the ground, some of them round like an egg and some with four corners, paved the floor with stones and lined the hole with a dry stone wall. The wall stood about a metre and a half above the ground and carried a roof of tiles or reed. Openings in the side were there to throw the snow in. When it had snowed, the snow workers had to collect it quickly, for snow was highly prized. Some of the masons thus gave the store a round edge.

*Source: Consell de Mallorca, Serra de Tramuntana, "Snow houses".*
