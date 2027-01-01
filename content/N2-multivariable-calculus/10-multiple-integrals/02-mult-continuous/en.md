---
title: The Milkman Names a Cup
form: 2
quote: "A thimble is a bucket that has learned to be careful."
by: "The milkman of the snow store, polishing"
---

On a shelf beside the blue door stood a bucket, a jug, a cup, an egg cup and a thimble. They belonged to the milkman, who buys the snow of the valley and pays for it in milk, and they were his manners. To a stranger he forgave a mistake of a bucket. To a friend he forgave a jug. To himself he forgave a thimble, and he slept badly.

![Figure 1. The five measures on the shelf, all drawn to the same scale. Each one is a mistake that somebody may be allowed to make.](figs/01-en.svg)

Behind the blue door was a room with a floor of one metre by one metre, full of snow, and nobody had measured it yet. In the little room next door Alice had caught the snow between two sums. On each field of a net one puts a box as high as the lowest snow of the field and a box as high as the highest. The boxes below make the lower sum, those above make the upper sum, and the volume lies between them. But there the heap had been easy. Here the milkman wanted a promise before he opened the door.

"I shall name a mistake," he said, "and you will tell me how many strips to draw, so that your two sums are not further apart than that."

"Draw a thousand strips each way," said Oliver, who liked large numbers. "Then name any mistake you like."

The milkman took down the thimble, and Oliver said that he had meant ten thousand. The milkman bent down and looked for something smaller than a thimble. They went on like this for some time.

## Who speaks second

In this game the one who speaks second wins. If the net comes first, the milkman can always find a smaller cup, and no net is good enough for all cups. If the cup comes first, Alice may look at it and choose her net for just this cup. That is all that Riemann's test asks for: for each allowed mistake there must be a net whose upper sum and lower sum differ by less. Mathematicians write the allowed mistake as $\varepsilon$, the Greek letter epsilon. It is always named first, and by somebody else.

::: {.verse}
**The Game of the Cups**

| "A thousand strips!" the boy began.
|     "Now name your cup!" he cried.
| The milkman named a smaller one,
|     And smaller, till he sighed.
|
| "Turn round the game," said Alice then.
|     "You name the cup, and stay.
| I choose the net when I have heard
|     Which cup it is today."
|
| He named the bucket, jug and cup,
|     The thimble, last of all.
| The bucket's net was coarse and quick,
|     The thimble's mesh was small.
:::

What could Alice know about a room that she had not seen? Only one thing. Nobody had been in there with a spade. The snow had fallen softly through the roof, so its top had no steps and no cracks. In the language of the second chapter, the height $f$ was a **continuous** function: if you stay near enough to a place, the height stays as near to the height of that place as you like.

## A thin layer on the floor

Look at a single field. Its box below and its box above differ by the highest minus the lowest height in the field. Suppose that the net is so fine that in *every* field this difference is at most $h$. Now take out the piece between the two lids of each field and put it down on the floor of its own field. Each piece is at most $h$ high. All the pieces together lie inside one thin layer of the height $h$ over the whole floor.

![Figure 2. Left: in each field, the piece between the lid below and the lid above. Right: the same pieces stand on the floor, and all of them fit under one flat plate of the height h.](figs/02-en.svg)

So the whole gap is at most $h$ times the area of the floor:

$$U-L\le h\cdot v(Q)$$

On a floor of one square metre a gap of ten litres is a layer of one centimetre. If the milkman names the bucket, it is enough to find strips so narrow that in no field the height changes by more than one centimetre. The number of fields does not matter at all. A finer net has more pieces, but they stand on smaller pieces of the same floor.

Then the milkman opened the door. The snow was lowest in the south-west corner, one decimetre, and it rose towards the north-east. Alice measured and found the height $e^{x+y}$ decimetres at the place that is $x$ metres straight to the east and $y$ metres straight to the north. In the corner opposite it was $e^2\approx7.39$ decimetres.

![Figure 3. The snow behind the blue door and the map of its floor. The lines join places of the same height, in decimetres. At A the height is about 2.72.](figs/03-en.svg)

How much can the height change inside one field? The number $x+y$ is between $0$ and $2$, and there the curve $e^t$ rises by less than $7.4$ for each unit of $t$. With $n$ strips in each direction, $x+y$ grows by at most $\frac2n$ inside a field. So the height changes by less than $7.4\cdot\frac2n=\frac{14.8}n$ decimetres. One decimetre of snow on this floor is $100$ litres, and the promise is a gap of less than $\frac{1480}n$ litres.

| The milkman names | Strips in each direction | Gap that Alice promises | Gap that they found |
|---|---:|---:|---:|
| a bucket, 10 litres | 150 | 9.9 litres | 3.9 litres |
| a jug, 1 litre | 1500 | 0.99 litres | 0.39 litres |
| a cup, 0.2 litres | 7500 | 0.197 litres | 0.079 litres |

The third column is $1480$ divided by the number of strips. The last column was calculated elsewhere from all the fields. It is smaller, because most of the floor is not as steep as the worst corner. So fewer strips would have done as well, but Alice had promised only what she could know in advance.

## One step length for the whole floor

Alice had used something that she had not said aloud. She had taken *one* width of strips for *all* fields. But "no jumps" only speaks about one place at a time. Near each place there is a step length that keeps the change of the height small, and it may be another one at each place. Is there always one that is good for all places together?

Most people would say yes, and there is a heap that says no. Think of a shed without a west wall. Its floor begins just after $x=0$, and the place $x=0$ itself does not belong to it. The snow rises towards the missing wall, and at $x$ it is $\frac1x$ metres high. There is no jump anywhere. (The heap has no upper boxes at the missing wall either, because its height has no bound. Here we look only at the steps.) How far may one walk to the west before the height has changed by one metre?

| Start at $x$ | Height there | Step to the west until the height is 1 metre more |
|---|---:|---:|
| $1$ | 1 | $\frac12$ |
| $\frac12$ | 2 | $\frac16$ |
| $\frac14$ | 4 | $\frac1{20}$ |
| $\frac18$ | 8 | $\frac1{72}$ |
| $\frac1{100}$ | 100 | $\frac1{10100}$ |

You can check the third row: $\frac14-\frac1{20}=\frac4{20}=\frac15$, and there the height is $5$. Every start has its own step, but the steps shrink without end, and no single step length is good for the whole floor.

![Figure 4. The heap with the height 1/x. Each orange piece is the step after which the height is one metre more. Towards the missing edge the steps shrink to nothing.](figs/04-en.svg)

If one step length is good for all places, we call the function **uniformly continuous**: for each allowed change $\varepsilon$ there is one length $\delta$ (delta) such that any two places closer than $\delta$ have heights that differ by less than $\varepsilon$. The blue room is safe, and the reason is its edge. A floor to which its whole edge belongs, such as the square with all four sides, is called **closed**. It is never like the shed.

Here is why. Suppose no step length were good enough for some $\varepsilon$. Then for each of the lengths $\frac1{10}$, $\frac1{100}$, $\frac1{1000}$ and so on there would be a bad pair: two places that are closer than this length, with heights that differ by $\varepsilon$ or more. Cut the floor into four quarters. One of them has endlessly many of these pairs, or at least the first place of each. Cut this quarter into four again, and go on. The quarters shrink down to one single place $p$. It belongs to the floor, for even if the quarters press against a wall, the wall is part of a closed floor.

Now look at the surroundings of $p$. The height does not jump at $p$, so close to $p$ all heights differ from the height of $p$ by less than $\frac\varepsilon2$, and from each other by less than $\varepsilon$. But the first places of endlessly many bad pairs lie as close to $p$ as we like. The distance inside the pairs goes down to $0$, from $\frac1{10}$ to $\frac1{100}$ and on. So in the later pairs the second place is close to $p$ as well. Then both heights differ by less than $\varepsilon$, and the pair is not bad. That cannot be. In the shed the bad pairs crowd around the missing wall, and there is no place $p$ of the floor there.

![Figure 5. If there were bad pairs for each step length, they would crowd around one place p of the floor. The dashed squares are the quarters that one chooses one after another. On the right the third quarter, enlarged.](figs/05-en.svg)

Such a floor, closed and bounded, is called **compact**. On it a continuous height also has a highest and a lowest place, which Chapter 2 has shown. So Alice's promise holds for every room of this kind, before anybody opens the door: **a continuous function on a closed box is integrable**. Whether a small jump would spoil everything is another question, and it is waiting behind the next door.

## Four rods

The milkman had gone to fetch the chalk for $7500$ strips, and Oliver did not wish to wait for him. He drew only two strips in each direction and pushed one rod into the middle of each of the four fields. They showed $e^{0.5}\approx1.65$, twice $e\approx2.72$, and $e^{1.5}\approx4.48$. Each field has the area $\frac14$:

$$\frac14\,(1.65+2.72+2.72+4.48)\approx2.89$$

![Figure 6. Four fields, and a rod in the middle of each one. The heights are in decimetres.](figs/06-en.svg)

With more digits it is $2.892$, or $289$ litres. The true volume is $(e-1)^2\approx2.952$, or $295$ litres. We take this number on trust here, and Tale 10.4 finds it with one cut of a knife. Four rods had missed it by about six litres.

Was it luck that he had chosen the middles? A sum with one rod in each field, a Riemann sum, always lies between the lower and the upper sum, and so does the true volume. Therefore the two differ by no more than the gap. When the fields shrink, the gap shrinks, and it does not matter where the rods stand:

| Strips in each direction | Rods in the lowest corners | Rods in the middles | Rods in the highest corners |
|---:|---:|---:|---:|
| 2 | 1.754 | 2.892 | 4.768 |
| 10 | 2.669 | 2.950 | 3.260 |
| 100 | 2.923 | 2.952 | 2.982 |

So the choice of the places only decides how fast one gets there.

## Five rules on the back of the door

On the back of the blue door the milkman had nailed a board with the rules of the store, and Alice asked why they are true. The reason for the first one is in the rods. In some field a rod goes through the new snow $g$ and the old snow $f$ below it, and it shows $f+g$. Times the area of the field this is the old part plus the new part. Add all fields: the Riemann sum for $f+g$ is the Riemann sum for $f$ plus the one for $g$, on every net, as long as the rods stand in the same places. When the fields shrink, the three sums come to the three integrals. The other rules follow in the same way. For the fourth one takes nets in which the wall is one of the lines.

| Rule | In the store |
|---|---|
| $\iint(f+g)=\iint f+\iint g$ | New snow on old snow: the volumes add up |
| $\iint cf=c\iint f$ | Twice as high everywhere, twice as much snow |
| If $f\le g$ everywhere, then $\iint f\le\iint g$ | Nowhere higher, so not more snow |
| If $Q$ is cut into $R$ and $S$, then $\iint_Qf=\iint_Rf+\iint_Sf$ | A thin wall through the room changes nothing |
| If $m\le f\le M$, then $m\,v(Q)\le\iint_Qf\le M\,v(Q)$ | At least the flat layer $m$, at most the flat layer $M$ |

![Figure 7. Three of the rules, seen from the side: a layer on a layer, a heap of twice the height, and a wall.](figs/07-en.svg)

The last rule gives a quick test for the blue room. Its height is between $1$ and $7.39$, so the snow must be between $100$ and $739$ litres, and anybody who reports $800$ litres has made a mistake. And a pit below the level of the floor has a negative height and counts as minus. If one fills the pits with their own mirror image, so that every height $f$ becomes $|f|$, the total can only grow. This is why $\left|\iint f\right|\le\iint|f|$.

## The road so far

![Figure 8. The road from the allowed mistake to the promise.](figs/08-en.svg)

The milkman came back with the chalk and was a little disappointed to hear that it was over. He wrote the promise on the inside of the cupboard, where he keeps the things that are true in every weather:

::: {.verse}
**In the Cupboard**

| First comes the cup, and then comes the net.
| No other order has worked for us yet.
| One width of the strips must be good for the floor,
| From the wall on the left to the foot of the door.
| The gaps in the fields lie as thin as a sheet,
| So measure wherever you put down your feet.
:::

The next door was made of oak, and it was curved. Behind it, the milkman said, the snow was one metre deep everywhere, as flat as a table, and yet no net would ever fit the room. Its floor was round. Along its edge the snow does not rise or sink. It stops. What are our boxes worth in a field where half of the floor is missing?

## The mathematical secret

> Let $Q$ be a closed box and $f$ a **continuous** function on $Q$.
>
> **Uniform continuity:** for each $\varepsilon>0$ there is one $\delta>0$ such that $|f(\mathbf x)-f(\mathbf y)|<\varepsilon$ for all places $\mathbf x$, $\mathbf y$ of $Q$ that are closer together than $\delta$.
>
> **Continuous functions are integrable:** if each field of the net $P$ has a diagonal shorter than this $\delta$, then
>
> $$U(f,P)-L(f,P)\le\varepsilon\,v(Q)$$
>
> **Riemann sums:** take one place $\mathbf x_R$ in each field $R$ of such a net. Then
>
> $$\left|\sum_Rf(\mathbf x_R)\,v(R)-\iint_Qf\,dA\right|\le\varepsilon\,v(Q)$$
>
> **Rules:** for integrable $f$ and $g$, the sum, the multiples and $|f|$ are integrable, and the five rules of the table hold.

How to read the signs: $|a-b|$ is the distance between two numbers. The letters $\mathbf x$ and $\mathbf y$ in bold are places on the floor, each with two coordinates. Two places of one field are at most as far apart as its diagonal is long, and this is why the diagonal appears. In the story $h$ was the allowed change in one field, and here it is $\varepsilon$. To keep the gap below a cup $c$, choose $\varepsilon$ smaller than $c$ divided by the area $v(Q)$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| First $\varepsilon$, then the net | Who speaks second wins | Say what "as exact as you like" means |
| The thin layer | All the gaps under one flat plate | See that the number of fields does no harm |
| Uniform continuity | One width of strips for the whole floor | Promise before one has looked |
| A floor with its edge | The bad pairs crowd around a place $p$ | Know why the promise can be kept |
| Riemann sum | Rods anywhere, one in each field | Calculate an integral by measuring |
| The five rules | The board on the back of the door | Take heaps apart and put them together |

## Think about it

1. Why is it not enough that each place of the floor has its own good step length?
2. On a floor of $1$ by $1$ metre the snow is $x+2y$ metres high. How many strips in each direction keep the gap below $0.05$ cubic metres?
3. The height is continuous and nowhere negative, and at one single place it is $1$ metre. Can the volume be $0$?

::: {.answers}
**Answers.** 1. The net has one width for all fields. If the step lengths shrink towards $0$ from place to place, no width is small enough for all of them, as in the shed without a west wall. 2. Inside one field $x$ and $y$ grow by at most $\frac1n$ each, so the height changes by at most $\frac1n+\frac2n=\frac3n$. This must be below $0.05$, so $n$ must be larger than $60$, and $61$ strips are enough. 3. No. The height does not jump, so it is above half a metre in some small square around the place, or beside it if the place is at the wall. A box of half a metre fits in there, and the volume is at least as large as this box.
:::

## History notes

**The one who asked for the same step.** Eduard Heine was born in Berlin in 1821, the eighth of nine children of a banker, and later taught in Halle. He gave the idea of uniform continuity its own place in mathematics. In 1872 he proved that a continuous function on a closed piece of the line always has it. Dirichlet had already proved this in his lectures of 1862, but they were printed only in 1904. Heine told his students that textbooks are not enough and that they must read the original papers. His idea is the one width of strips that is good for the whole floor.

*Source: MacTutor History of Mathematics, "Heinrich Eduard Heine".*

**Riemann's own sums.** The sums with one rod in each field have the name of Bernhard Riemann. Before he was allowed to lecture in Göttingen he had to write a second dissertation, and he worked on it for thirty months. Its subject was how to write functions as sums of sines and cosines. For this he needed to know which functions have an integral at all, and he gave the conditions. They are the ones that we call Riemann integrability today, and the gap of this tale is one way to state them.

*Source: MacTutor History of Mathematics, "Georg Friedrich Bernhard Riemann".*
