---
title: The Staircase and the Hill
form: 2
quote: "I never throw a mistake away. I put it in a crate with the others and see how high it gets."
by: "Oliver, sweeping up after Mrs Rood"
---

Oliver could not bear leftovers. Wherever Mrs Rood hung a sheet over one of Alice's boards, a piece of cloth stuck out beyond the board, and at the end of the day these pieces lay all over the meadow. He had brought a crate for them. It turned out to be the most useful thing on the cart.

The second meadow on the list of the Road Office is called the Stair Meadow. Its road is $60$ metres long, and the river has bitten three steps out of the land. For the first $20$ metres the meadow is $10$ metres deep, then $25$ metres, and from the $45$th metre on it is $40$ metres deep. At a step itself the larger depth counts. Alice lays her boards inside, Mrs Rood hangs her sheets outside, and nobody may sign unless they win the bet: for each difference that Professor Abel names, there must be posts for which the sheets cover less than this much more than the boards. Then there is one area between them all, and it is called the integral. At the steps the edge jumps. Can the bet be won here?

## The crate

They put a post every ten metres, and Oliver picked up the leftover pieces. In most strips the board and the sheet are the same. Only the strip from $10$ to $20$ and the strip from $40$ to $50$ have a step in them or at their end, and there a piece of $15$ metres sticks out.

| Strip | Board | Sheet | Leftover height |
|---|---:|---:|---:|
| 0 to 10 | 10 | 10 | 0 |
| 10 to 20 | 10 | 25 | 15 |
| 20 to 30, 30 to 40 | 25 | 25 | 0 |
| 40 to 50 | 25 | 40 | 15 |
| 50 to 60 | 40 | 40 | 0 |

Each piece is as wide as a strip, $10$ metres. Oliver pushed them sideways into his crate, without lifting them, and they lay on top of each other without a gap. For the first piece begins at $10$ metres and ends at $25$, and the second begins just there. The full crate was $10$ metres wide and $30$ metres high. So the doubt is $300$ square metres.

![Figure 1. The leftover pieces of the Stair Meadow, pushed sideways into a crate. It is as wide as one strip and as high as the way from the first depth to the last.](figs/01-en.svg)

Now look at what the crate is made of. In this meadow the depth never falls on the way from the gate to the far end. So in each strip the board is as deep as the land at the left post and the sheet as deep as at the right post, and where one piece ends, the next one begins. This is so for each number of strips. The crate always reaches from the first depth to the last, from $10$ to $40$ metres, and no higher. Only its width changes, because it is the width of a strip.

| Equal strips | Width of the crate | Height of the crate | Doubt |
|---:|---:|---:|---:|
| 6 | 10 | 30 | 300 |
| 60 | 1 | 30 | 30 |
| 600 | 0.1 | 30 | 3 |

With $n$ strips the crate has $30\cdot\frac{60}n=\frac{1800}n$ square metres. If the professor names one square metre, $1801$ strips are enough. If he names less, she takes more. The bet is won. We did not need any formula for the river, only this: **if the depth never falls, or never rises, all the leftover pieces fit into one crate, and more strips make it as narrow as you like.** If it never rises, one goes along the road from the other end. Such a side is called **monotone**.

![Figure 2. The crate for 6, 12 and 24 strips. Its height stays, its width goes to zero.](figs/02-en.svg)

The steps did no harm at all. There may even be infinitely many of them. Here is a corner of land one metre long that Mrs Rood keeps for visitors. From $\frac12$ to $1$ it is one metre deep, from $\frac13$ to $\frac12$ it is half a metre deep, from $\frac14$ to $\frac13$ a third of a metre, and so on towards the gate. At the gate itself the depth is $0$. It has no first step: whichever step you stand on, there are more of them nearer to the gate. But the depth never falls, and it lies between $0$ and $1$. So with $n$ strips the crate is one metre high and $\frac1n$ wide, and the bet is won here too.

![Figure 3. A staircase with infinitely many steps. They get lower and narrower towards the left, and all the leftover pieces together still fit into one crate.](figs/03-en.svg)

## The hill

The third place on the list is the garden across the road. It is $60$ metres long, and at $x$ metres from its left end it is $\frac{x(60-x)}{100}$ metres deep. On the plan its edge looks like a hill: the depth rises from $0$ to $9$ metres and falls back to $0$. In six strips the leftover pieces are $5,3,1,1,3$ and $5$ metres high.

One crate no longer works, because on the way back the pieces would lie over the old ones. Oliver fetched a second crate, one for the way up and one for the way down. Each is $9$ metres high.

With six strips a post stands exactly at the turn. With five strips it does not: the third strip goes from $24$ to $36$ metres, and the turn at $30$ is inside it. The depth is $8.64$ metres at both ends of this strip and $9$ in the middle. So a gap of $0.36$ metres is free in the crate for the way up, and as much in the crate for the way down. The leftover piece is $0.36$ metres high and needs only one of the two gaps. If the two gaps are not equal, the piece is as high as the larger one, and it fits there. So a turn inside a strip does no harm. A side that turns twice needs three crates, one that turns ten times needs eleven, and as long as the number of turns is finite, the bet is won.

![Figure 4. The garden with six strips needs two crates, one for the rising side and one for the falling side. Each is 9 metres high.](figs/04-en.svg)

But water makes ripples. Think of an edge that goes up and down again and again, each ripple shorter and lower than the one before, infinitely many of them on the last metre before the gate. Say that the ripples are $\frac12$, $\frac13$, $\frac14$ of a metre high and so on. The second and the third together are more than half a metre high, the next four are too, the next eight again, and this does not end. The crates for them would make a pile higher than any tower. Such crates do not tell us that the doubt is small, so we need another reason. It looks at each single piece.

![Figure 5. An edge with infinitely many ripples near the gate. The crates for them would make a pile without end, but near the gate the ripples get lower and lower.](figs/05-en.svg)

## Every piece is low

Take the garden once more, and look at how steep its edge is. The depths at two places $x$ and $y$ differ by

$$\frac{y(60-y)}{100}-\frac{x(60-x)}{100}=(y-x)\cdot\frac{60-x-y}{100}.$$

Here $x+y$ lies between $0$ and $120$, so the fraction lies between $0.6$ and $-0.6$. On one metre of road the depth changes by at most $60$ centimetres. So in a strip of width $w$ the sheet is at most $0.6\,w$ metres deeper than the board.

The professor names one square metre. Alice thinks: the strips together are $60$ metres wide. If each leftover piece is lower than $\frac1{60}$ of a metre, then all of them together have less than $60\cdot\frac1{60}=1$ square metre. So she makes the strips narrower than $\frac1{36}$ of a metre, because $0.6\cdot\frac1{36}=\frac1{60}$. That takes more than $2160$ strips.

![Figure 6. The leftover pieces of the garden for twelve strips. Each of them is lower than the bar on the right, so together they have less than the bar's height times 60 metres.](figs/06-en.svg)

With two crates of $9$ metres the doubt is at most $2\cdot9\cdot\frac{60}n=\frac{1080}n$, and more than $1080$ strips would have been enough. The new way needs twice as many, but it does not ask where the edge goes up or down. It asks only this: whatever height one names, there is **one width of strip that serves for the whole meadow**, so that no leftover piece is higher.

When is there such a width? The edge must be continuous, which means that it has no jump: at each single place the depth changes as little as you like if you go only a short way. But how short may differ from place to place. A steep place asks for a narrow strip, a flat place is content with a wide one. We need a width that is good for all places together. Chapter 6 has a theorem about this. If the edge is continuous at each place of the road, **with both ends included**, then for each height one width serves everywhere. This is called uniform continuity. We take the theorem on trust here and do not prove it again.

![Figure 7. The same height named at a steep place and at a flat place. The steep one needs a narrow strip, and the narrow strip serves for the flat one too.](figs/07-en.svg)

So the bet is won for each continuous edge, ripples or not. The professor names a difference. Alice divides it by the length of the road. This gives a height, the theorem gives a width, and she cuts strips of that width or a little less. All the pieces are lower than this height, and together they have less than the difference that he named.

And if an end is missing? The fourth place on the list is a marsh. At $x$ metres from its gate the way from the road to the water is $\frac1x$ metres: one metre at $1$, ten metres at $0.1$, a hundred at $0.01$. Everywhere after the gate the edge is continuous. But at the gate itself $\frac1x$ has no value, and near it no width serves. In the first strip there is no greatest depth, however narrow it is, so no sheet is long enough. Mrs Rood wrote "not for sale" beside it.

::: {.verse}
**Oliver's Crate**

| Whatever hung over the edge of a board
| He pushed to the side, and he piled it and stored.
| It rose from the depth at the gate to the last,
| And there it was full, and the sorting was past.
|
| Now cut every strip into ten, if you will:
| The crate becomes thinner, its height will stand still.
| The steps in the river might jump as they please,
| They fitted inside, and he shut it with ease.
|
| But hills that go up and come down as they run
| Need two of his crates in the place of the one.
| And ripples past counting? He knelt on the ground
| And measured how low was each piece that he found.
:::

## The road so far

![Figure 8. Two reasons, and each of them is enough. The left one puts all the pieces in one crate, the right one measures each piece by itself.](figs/08-en.svg)

The first page of the list was done. Then the baker came along the road. He did not want a whole meadow, only the first thirty metres of Professor Abel's. Behind him came the miller with a paper. On it the professor had promised him the garden across the road, and he had not bought it yet. If a meadow is cut up and sold, do the areas of the pieces make the area of the whole? And how does one count land that is owed?

## The mathematical secret

> **Monotone functions.** If $f$ never falls on $[a,b]$, or never rises there, then $f$ is integrable on $[a,b]$. For $n$ equal pieces
>
> $$U(f,P_n)-L(f,P_n)=\frac{(b-a)\,|f(b)-f(a)|}n.$$
>
> **Continuous functions.** If $f$ is continuous on the closed interval $[a,b]$, then $f$ is integrable on $[a,b]$.
>
> **The reason for the second line.** Let $\varepsilon>0$. There is a $\delta>0$ so that for all $x,y$ in $[a,b]$
>
> $$|x-y|<\delta\quad\text{gives}\quad|f(x)-f(y)|<\frac\varepsilon{b-a}.$$
>
> For equal pieces narrower than $\delta$, each $M_k-m_k$ is less than $\frac\varepsilon{b-a}$, and so $U(f,P)-L(f,P)<\varepsilon$.

How to read the signs: $P_n$ is the partition into $n$ equal pieces, $L$ and $U$ are its lower and upper sum. $m_k$ and $M_k$ are the infimum and the supremum of $f$ on the piece with the number $k$. $\varepsilon$ is the difference that is named, $\delta$ the width that answers it.

Two theorems of Chapter 6 stand behind the second part, and here they are taken on trust: a continuous function on a closed interval takes its smallest and its largest value on each piece, and it is uniformly continuous (the theorem of Heine and Cantor). The monotone case needs neither of them.

There are more integrable functions than these. If $f$ is bounded and has jumps at finitely many places only, and is continuous elsewhere, one puts a post on each side of each jump, so close together that these few strips have hardly any area. On the rest $f$ is continuous. So $f$ is integrable.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Monotone functions are integrable | All leftover pieces in one crate | Win the bet without a formula |
| Jumps can be harmless | A staircase without a first step | Not to fear a jump |
| Finitely many turns | One crate for each way up or down | Most curves of daily life |
| Continuous functions are integrable | Every piece lower than one bar | Curves with any number of ripples |
| The closed interval | A marsh without a greatest depth at the gate | See where the theorem ends |

## Think about it

1. The depth is $\sqrt x$ for $x$ from $0$ to $4$. How many equal strips make the doubt less than a thousandth?
2. A side rises, falls and rises again, each time by $5$ metres. How high are all the crates together, and what is the doubt at most for strips of width $w$?
3. The marsh $\frac1x$ is cut off at $0.01$ and sold only from there to $1$. Is the bet won now?

::: {.answers}
**Answers.** 1. The depth rises from $0$ to $2$, so the crate has $2\cdot\frac4n=\frac8n$ square units. This is less than $\frac1{1000}$ for more than $8000$ strips. 2. Three crates of $5$ metres make $15$ metres, and the doubt is at most $15\,w$. If a strip holds a turn, its leftover piece fits into one of the gaps that the strip has in the crates. 3. Yes, and for two reasons. From $0.01$ to $1$ the depth only falls, from $100$ metres to $1$. And it is continuous there with both ends.
:::

## History notes

**Newton's crate.** In the first book of the *Principia*, Isaac Newton draws a curve with inscribed and circumscribed parallelograms on equal bases. In Lemma II he adds up the differences between them, and he gets one rectangle. It has the width of one base and the sum of all the heights. This rectangle, he writes, "becomes less than any given space" when its width is made smaller and smaller. So the figure inside, the figure outside and the curved figure between them become equal in the end. In Lemma III he allows unequal widths, and he takes the greatest of them as the width of the rectangle.

*Source: I. Newton, "The Mathematical Principles of Natural Philosophy", translated by A. Motte, New York 1846, Book I, Section I, at Wikisource.*
