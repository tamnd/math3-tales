---
title: Boxes below, Boxes above
form: 2
quote: "There is always room for one more box, says the man who does not have to carry it."
by: "Oliver, halfway up the steps of the snow store"
---

Oliver had written a bill. It was the first bill of his life, and it said: *For snow, 39 glasses of milk.* The milkman had written one too, and his said: *For the same snow, 14 glasses.* Each of them had counted twice and made no mistake.

The snow store is a stone house that is dug into the shady side of the slope, a little above the last station of the cable. In winter and spring the people of the valley shovel snow into its rooms, and when summer comes, the snow keeps the milk cold. The milkman of the snow store buys the snow and pays for it in milk, one glass for ten litres. He has a cup on his belt and a grey cat on his doorstep, and the word "about" gives him a stomach ache.

Oliver had filled the smallest room, which is one metre long and one metre wide. He had thrown the snow through a hatch in the north-east corner. There it lay one metre deep, and along the two walls on the other side not a flake had arrived. Alice went round with a measuring rod and found the rule. Let $x$ be the metres straight to the east and $y$ the metres straight to the north, counted from the bare corner in the south-west. At the place $(x,\ y)$ the snow is $xy$ metres deep.

![Figure 1. The snow of the little room, and the flat map of its floor. At the place A, which is (0.5, 0.5), the snow is 0.25 metres deep. Each bent line on the map joins places with the same depth.](figs/01-en.svg)

## Flat lids on a bent heap

A box is no trouble. Its volume is length times width times height. And when a box is cut up, the pieces have the same volume together as the whole: cut the sides of $1$ metre into four quarters each, and $1\times1$ becomes $(\frac14+\frac14+\frac14+\frac14)\times(\frac14+\frac14+\frac14+\frac14)$. Multiply the brackets out, and there are $16$ small products, one for each field, that add up to $1$.

But the top of this snow was bent, like a sheet that somebody lifts at one corner. Alice expected the worst. A box is flat on top, so boxes could never say exactly how much this was, not even a thousand of them.

The two bills had come about like this. Both drew the same net on the floor, four strips to the east and four to the north, so that there were $16$ fields with an area of $\frac1{16}$ square metre. The milkman pushed one box into the snow on each field, as high as the *lowest* snow there, so that no box stuck out. "That much I have certainly received," he said. Oliver put one box over the snow on each field, as high as the *highest* snow there, so that no flake looked out. "That much I have certainly carried," he said, which was true if one counts the air.

![Figure 2. Left: the boxes of the milkman lie inside the snow. Right: the boxes of Oliver cover it. Both stand on the same 16 fields.](figs/02-en.svg)

On each field the snow is lowest in the south-west corner and highest in the north-east corner, because $xy$ grows in both directions. The table is a map of the floor, with the north at the top. Each cell has the lowest and the highest depth, in sixteenths of a metre.

| $y$ | $x$ from $0$ to $\frac14$ | $\frac14$ to $\frac12$ | $\frac12$ to $\frac34$ | $\frac34$ to $1$ |
|---|---:|---:|---:|---:|
| $\frac34$ to $1$ | 0 and 4 | 3 and 8 | 6 and 12 | 9 and 16 |
| $\frac12$ to $\frac34$ | 0 and 3 | 2 and 6 | 4 and 9 | 6 and 12 |
| $\frac14$ to $\frac12$ | 0 and 2 | 1 and 4 | 2 and 6 | 3 and 8 |
| $0$ to $\frac14$ | 0 and 1 | 0 and 2 | 0 and 3 | 0 and 4 |

The first numbers add up to $36$ and the second ones to $100$. Each of them is a height in sixteenths, and it stands on a sixteenth of a square metre:

$$L=\frac{36}{16}\cdot\frac1{16}=\frac9{64},\qquad U=\frac{100}{16}\cdot\frac1{16}=\frac{25}{64}$$

The number $L$ is called a **lower sum**, and $U$ an **upper sum**. A lower sum adds, field by field, the lowest height times the area. An upper sum adds the highest height times the area. A cubic metre has $1000$ litres, so the milkman had boxes for $140.625$ litres and Oliver had boxes for $390.625$. At one glass for ten litres this makes $14$ full glasses against $39$.

The volume of the snow lies between these two numbers.

## The cat loses her place

Between the lid of a lower box and the lid of an upper box there was room, and the cat had moved into it. On this net the room was $\frac{25}{64}-\frac9{64}=\frac14$ cubic metre, or $250$ litres, which is a ballroom for a cat.

Then Alice halved every strip. Look at one field, from $\frac12$ to $\frac34$ in both directions. Its lower box had one lid at $16$ sixty-fourths of a metre. Now four small boxes stand there, and each may rise to the lowest snow of its own quarter, to $16$, $20$, $20$ and $25$. None of them sinks, because the lowest place of a part cannot be lower than the lowest place of the whole. The upper lid was at $36$, and in the same way its four parts come down to $25$, $30$, $30$ and $36$.

![Figure 3. One field before and after the cut, seen from the south-east. The lower lids can only rise, and the upper lids can only sink. The heights are in sixty-fourths of a metre.](figs/03-en.svg)

A net is called **finer** than another one if it keeps all the old lines and has new ones as well. Then each old field is cut into parts, and the same thought holds for each of them. So a finer net never makes the lower sum smaller, and it never makes the upper sum larger.

Alice calculated both sums for several nets. From $1$ strip to $2$, $4$ and $8$, each net is finer than the one before. The net with $100$ strips does not keep the lines of the net with $8$, but its sums can be calculated all the same. With $n$ strips in each direction the lowest heights are a little multiplication table, and its sum is $(0+1+\dots+(n-1))^2$. This gives the two formulas in the last row.

| Strips in each direction | Lower sum | Upper sum | Room for the cat |
|---|---:|---:|---:|
| 1 | 0 | 1 | 1000 litres |
| 2 | 0.0625 | 0.5625 | 500 litres |
| 4 | 0.1406 | 0.3906 | 250 litres |
| 8 | 0.1914 | 0.3164 | 125 litres |
| 100 | 0.245025 | 0.255025 | 10 litres |
| $n$ | $\left(\dfrac{n-1}{2n}\right)^2$ | $\left(\dfrac{n+1}{2n}\right)^2$ | $\dfrac1n$ cubic metre |

The last column is the difference of the two sums. In the last row it is $\frac{(n+1)^2-(n-1)^2}{4n^2}=\frac{4n}{4n^2}=\frac1n$. At $100$ strips all the room under all the lids was ten litres together, and the cat, who has four, got up and looked at the net for a long time.

::: {.verse}
**The Cat between the Lids**

| The cat lay down between the lids,
|     A lid below, a lid above.
| The room was large enough for her,
|     And for a mouse she did not love.
|
| They cut the net, the lower rose,
|     The upper sank a little too.
| They cut again. She pulled her tail
|     Inside and wondered what to do.
|
| They cut once more. She got up, stiff,
|     And as she left she seemed to say:
| "Whatever still lies in between
|     Is just the snow, and it may stay."
:::

## The only number that is left

Which number may stay? It must be at least as large as every lower sum and at most as large as every upper sum. Look at the two formulas: $\frac{n-1}{2n}$ is always below $\frac12$, and $\frac{n+1}{2n}$ is always above it. So their squares have $\frac14$ between them, for every $n$. And no second number can be there too. If another one stood at a distance of one litre from $\frac14$, both would have to fit into every gap, but with $2000$ strips the whole gap is half a litre. For a smaller distance one takes more strips.

![Figure 4. The lower sums come from the left and the upper sums from the right. Only the number 1/4 is between them on every net.](figs/04-en.svg)

There was one more doubt, and it was the milkman's. He and Oliver had used the same net. What if each of them had drawn his own? Could a lower sum on one net be larger than an upper sum on another? Alice laid both nets on the same floor and kept the lines of both. This common net keeps all lines of both, so it is finer than each of the two. Therefore the lower sum of the milkman can only have risen on the way to it, and the upper sum of Oliver can only have sunk. On the common net itself each lower lid is under its upper lid. Put together, this says:

$$0.1406\le0.162\le0.357\le0.4444$$

On the left is the milkman's net with $4$ by $4$ fields, on the right a net of Oliver's with $3$ by $3$, and in the middle are the two sums on the common net, rounded. The argument never used that the height was $xy$. Every lower sum is at most every upper sum, for every heap that has a top and on all nets.

![Figure 5. The net of the milkman, the net of Oliver, and the common net that has the lines of both.](figs/05-en.svg)

So here is what we mean by the volume under a bent top. If there is exactly one number between all lower sums and all upper sums, this number is the **integral** of the height $f$ over the floor $Q$, and we say that $f$ is **integrable** there. Because the floor has two directions, we write two signs and call it a **double integral**:

$$\iint_Q xy\,dA=\frac14$$

The $dA$ recalls the small areas that the heights were multiplied with. In N1, the volume on functions of one variable, a curved area was caught between thin boards below and above. The boards have now become boxes.

To see whether an integral exists, nobody has to know it first. It is enough that the cat can be driven out: for each small amount, however small, there is a net whose upper sum and lower sum differ by less. This is **Riemann's test**. It works in the other direction as well. If one number is the only one between, the lower sums come as near to it as you like, and so do the upper sums, and a common net brings both near at once.

One condition was hidden in all this. The snow had a highest and a lowest depth on each field, or at least a bound that it did not pass. A heap that rises without end over some field has no upper box there, and Oliver could not even begin to count. So these sums are only for heights with a bound. What one can do with the others is told in Tale 10.8.

## One rod for each field

The milkman did not wish to look for the lowest place of every field for the rest of his days. Is it enough to push in one rod anywhere in each field, and to multiply that depth by the area? The depth at any place is at least the lowest one and at most the highest one of its field. So the sum of these products, which is called a **Riemann sum**, lies between $L$ and $U$, wherever the rods go in. On the net with $100$ strips every such sum is within ten litres of the truth.

Alice tried it with the coarse net of $16$ fields and put her rods into the middles. The depths were $1$, $3$, $5$ and $7$ sixty-fourths of a metre in the south row, and in the four rows together they made $16+48+80+112=256$ sixty-fourths, which is $4$ metres. Times $\frac1{16}$ this gives $\frac14$, exactly the volume. So much luck is rare, and we come back to it in Tale 10.7.

![Figure 6. One rod in the middle of each of the 16 fields. The map shows the depths that the rods measure, in sixty-fourths of a metre. Together they are 256.](figs/06-en.svg)

This is how one finds the water in a reservoir. Nobody lifts the lake out. One rows across it on a net of lines, lets down a weight at each crossing, and adds depth times area.

And nothing forces us to stop at two directions. Cut a chest into small crates, to the east, to the north and upwards. Near the bottom the snow is pressed together, and there it has a higher density, which means more kilograms per litre. Take the lowest and the highest density in each crate, multiply by the volume of the crate, and add. Between all these sums is the mass of the snow in the chest, and it is a **triple integral**, written with three signs as $\iiint f\,dV$. The function $f$ is now a density and no longer a height, but the sums are made in the same way. All such integrals, with two, three or more directions, are called **multiple integrals**.

## The road so far

![Figure 7. The road from the floor to the integral.](figs/07-en.svg)

A quarter of a cubic metre is $250$ litres, so Oliver got $25$ glasses. He drank two on the spot, carried the other twenty-three out in a can, and wrote in the milkman's book:

::: {.verse}
**In the Milkman's Book**

| The boxes inside are too small for the snow,
| The boxes that cover it reckon in air.
| Cut finer: the upper lids settle down low,
| The lower ones climb till they nearly are there.
| The volume's between them, whoever designed
| The net on the floor, be it wide, be it small.
| When only one number is left, have it signed,
| For that is the snow in the room, wall to wall.
:::

But the milkman was not happy yet. This heap had been a tame one. Its lowest and its highest places were in the corners, and the gap was $\frac1n$ before one had finished asking. He looked at the next door, which was painted blue and behind which nobody had measured anything. Could Alice promise him, before she opened it, that there is a net good enough for that heap too?

## The mathematical secret

> Let $Q$ be a box in the plane, $Q=[a,b]\times[c,d]$: all places $(x,\ y)$ with $a\le x\le b$ and $c\le y\le d$. Its area is $v(Q)=(b-a)(d-c)$. Let $f$ be a **bounded** function on $Q$: all its values lie between two fixed numbers.
>
> **Net:** a net $P$ cuts both sides of $Q$ into finitely many intervals, and so $Q$ into fields $R$. The areas $v(R)$ of all fields add up to $v(Q)$.
>
> **Lower and upper sum:** let $m_R$ be the largest number with $m_R\le f(x,y)$ everywhere on $R$, and $M_R$ the smallest number with $f(x,y)\le M_R$ everywhere on $R$. Then
>
> $$L(f,P)=\sum_R m_R\,v(R),\qquad U(f,P)=\sum_R M_R\,v(R)$$
>
> **Two nets:** $L(f,P)\le U(f,P')$ for all nets $P$ and $P'$ of $Q$.
>
> **Integral:** if exactly one number $I$ satisfies $L(f,P)\le I\le U(f,P)$ for all nets $P$, then $f$ is **integrable** on $Q$, and $\displaystyle\iint_Q f\,dA=I$.
>
> **Riemann's test:** $f$ is integrable if and only if for each $\varepsilon>0$ there is a net $P$ with $U(f,P)-L(f,P)<\varepsilon$.

How to read the signs: $[a,b]$ is the piece of a line from $a$ to $b$ with both ends. The sign $\times$ between two such pieces makes a rectangle. The sign $\sum_R$ says "add over all fields $R$". The Greek letter $\varepsilon$, called epsilon, stands for a small amount that somebody else may choose. If the snow on $R$ has a lowest and a highest place, $m_R$ and $M_R$ are the depths there. Other names are the infimum and the supremum of $f$ on $R$. In three directions a field is a crate, $v(R)$ is its volume, and the integral is written $\iiint_Q f\,dV$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Lower sum | The milkman's boxes lie inside the snow | A number that is not too large |
| Upper sum | Oliver's boxes cover the snow | A number that is not too small |
| Finer net: old lines stay, new ones are added | Lower lids rise, upper lids sink | Bring the two numbers together |
| Common net | The lines of both nets on one floor | Compare sums of different nets |
| Integral | The only number that is left between the lids | Say what the volume is |
| Riemann's test | The cat is driven out | See that the volume exists before one knows it |
| Riemann sum | One rod in each field | Measure quickly, between $L$ and $U$ |

## Think about it

1. A room of $1$ by $1$ metre is filled with snow that is $0.3$ metres deep everywhere. What are $L$ and $U$ on a net with only one field? What is the integral?
2. Why can the milkman's sum not become larger than Oliver's, even if the milkman uses a million fields and Oliver only one?
3. In the little room the snow is $xy$ metres deep, and the milkman cuts only to the east, into $n$ strips that go through the whole room from south to north. Does the gap go to $0$ when $n$ grows?

::: {.answers}
**Answers.** 1. The lowest and the highest depth are both $0.3$, so $L=U=0.3\times1=0.3$. Only one number lies between them, and the integral is $0.3$ cubic metres. 2. Lay both nets on one floor. On the way to the common net the milkman's sum can only rise, Oliver's can only sink, and there the lower lids are still under the upper ones. 3. No. In each strip the lowest depth is $0$, at the south wall, so $L=0$ for every $n$. The highest depth of a strip is at the north wall, so $U$ stays above the area under the line with the height $x$, which is $\frac12$. One has to cut in both directions.
:::

## History notes

**Kepler and the rod.** In November 1613 the astronomer Johannes Kepler had wine casks put into his house in Linz. Four days later the seller came with a measuring rod. He pushed it slantwise through the filling hole to the bottom of each cask and read the contents from it, without a look at the shape and without calculation. Kepler wondered whether one number could be enough for so many bent shapes. He wrote a book about it, printed in 1615, in which bent solids are put together from very many thin pieces. He found that for the Austrian casks, because of their proportions, the rod was good.

*Source: J. Kepler, dedication of Nova stereometria doliorum vinariorum, Linz 1615, in the translation at artwaste.land, "Kepler's Wine Barrel".*

**The two sums.** The sums that catch an integral from below and from above carry the name of Gaston Darboux. In 1875 he published his way of looking at the integral of Riemann. He defined the upper and the lower sums and called a function integrable if the difference of the two goes to zero when the net becomes finer. So he asked what the two bills of this tale ask: does the gap between them go away?

*Source: MacTutor History of Mathematics, "Jean Gaston Darboux".*
