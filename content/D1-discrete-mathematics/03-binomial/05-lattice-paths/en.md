---
title: Always Ahead
form: 2
quote: "I do not mind losing. I mind losing after an hour of leading."
by: "A candidate for the harbour council"
---

The one who was voted on slept through the whole vote. He lay on the top stone of the harbour stair, rolled up in the sun, and exactly this was the question: may the cat Euclid sleep on the stair? Ten people of the harbour had thrown their slips into the keeper's bucket. Six had written yes and four had written no.

So the result was known. But an old rule of the harbour says that every slip must still be read aloud, one after the other. The keeper stirred the bucket and drew. Oliver, who had learned to bet something smaller than a lunch, put a button on the step. Six to four is a clear win, he thought. So yes will probably lead from the first slip to the last.

## The vote walks down the stair

The tide was as low as it is only once a year, and the stair stood dry down to step $10$. Alice wanted to see the reading, so she used the stair for it. She stood next to the cat on the top stone. At each yes she hopped down to the right, and at each no she hopped down to the left. The keeper read out:

$$\text{yes, yes, no, yes, no, no, yes, no, yes, yes.}$$

![Figure 1. The reading as a way down the stair. The dashed line is the line of the ties.](figs/01-en.svg)

From the top stone one can draw a line straight down through the middle of the stair. If Alice stands to the right of it, yes is ahead. If she stands on it, there is a tie. Yes was ahead at the start, but after the sixth slip Alice stood on the line, with three yes and three no. After the eighth slip she stood there again. Oliver's button was gone.

Was that bad luck again? Each way down with six hops to the right and four to the left is one order of reading, and there are $\binom{10}4=210$ of them. If the bucket is stirred well, all these orders are equally likely. A good order is one in which yes is ahead after every slip. How many of the $210$ are good? This is the **ballot problem**.

## Three against two

The keeper swept a stone clean, and Alice drew a smaller vote on it with chalk, three yes and two no. There are only $\binom52=10$ orders of reading, and one can draw them all.

![Figure 2. All ten orders for three yes and two no. The small arrows are the slips: to the right for yes, to the left for no. The lines between the rows join pairs. The next part explains them.](figs/02-en.svg)

Only two orders are good: yes, yes, yes, no, no and yes, yes, no, yes, no. All others touch the line. Some do so because the first slip is a no: then yes is behind at once, and since yes wins in the end, Alice must come back over the line. There are $4$ of these. Others begin with a yes and are caught up later. There are $4$ of these too.

Four and four. Is this an accident? With six to four one would have to draw $210$ pictures to find out. The orders with a no at the start are easy to count: the other nine slips are six yes and three no, and that gives $\binom93=84$ orders. The orders which begin well and turn bad later are the difficult ones. No formula from the earlier chapters counts them directly.

## The fold

Professor Abel had drawn the reading of the morning on thin paper. Now he took the scissors. He cut from the right edge of the paper straight to the stone of the first tie, and there he stopped. The part above the cut was now a flap. He folded it over to the left, along the line of the ties. The paper was so thin that one could see the way through it. Everything below the cut stayed where it was.

![Figure 3. On the left the cut goes from the edge to the first tie. On the right the flap is folded over the line. Now the way begins with a no, and it ends at the same stone.](figs/03-en.svg)

On the paper there was a new way down. In the folded part every hop to the right had become a hop to the left, and every hop to the left had become a hop to the right. The way still held together, because the fold happened on a stone of the line, and such a stone stays in its place. And it still ended at the same stone, with six yes and four no. But now it began with a no.

So a difficult order turns into an easy one. Can one go back? Take any order that begins with a no. At first yes is behind, and in the end it is ahead. The lead changes by just one with each slip, so it cannot jump over the tie. Somewhere the way must meet the line for the first time. Up to there it lies on the left side. Cut from the left edge this time and fold the flap to the right, and you get an order that begins with a yes and meets the line.

This makes pairs. Each order that begins with yes and meets the line has exactly one partner among the orders that begin with no, and none is left over on either side. So there are $84$ of the difficult orders too. The trick is called the **reflection principle**, because the line works like a mirror.

$$210-84-84=42,\qquad \frac{42}{210}=\frac15.$$

Oliver would have won his button in one reading out of five.

![Figure 4. The 210 orders of a vote with six to four.](figs/04-en.svg)

::: {.verse}
**The Vote for the Cat**

| Six said yes and four said no.
| "Read them out," they said, "but slow."
| Yes went first, and yes was glad,
| Until it lost the lead it had.
| Fold the paper on the line:
| No goes first, and that is fine.
| All the while the cat, on top,
| Heard neither step nor slip nor hop.
:::

## Sixty against forty

There is an even shorter way to say it. Among ten slips four are a no, and each slip has the same chance to be drawn first. So in $\frac4{10}$ of all orders no comes first. The fold gives just as many again. Bad are therefore $\frac8{10}$ of all orders, and good are $\frac2{10}$.

Nothing in this depends on the ten. With sixty yes and forty no, no comes first in $\frac{40}{100}$ of the orders, $\frac{80}{100}$ are bad, and again $\frac15$ is left. Only the share of the votes counts, and not how many people vote.

| Yes to no | No comes first | Bad orders together | Always ahead |
|---|---|---|---|
| $3$ to $2$ | $\frac25$ | $\frac45$ | $\frac15$ |
| $6$ to $4$ | $\frac4{10}$ | $\frac8{10}$ | $\frac15$ |
| $60$ to $40$ | $\frac{40}{100}$ | $\frac{80}{100}$ | $\frac15$ |
| $9$ to $1$ | $\frac1{10}$ | $\frac2{10}$ | $\frac45$ |

So one takes the share of the no away from $1$, twice. With six to four this is $1-\frac4{10}-\frac4{10}=\frac{6+4-4-4}{10}=\frac{6-4}{10}$. In general, if yes wins,

$$1-2\cdot\frac{\text{no}}{\text{all}}=\frac{\text{yes}-\text{no}}{\text{all}}.$$

It is the difference of the votes divided by the sum of the votes. Even with nine to one the winner is not always ahead in one reading out of five.

## Never behind

"And if a tie is not so bad?" asked Alice. Yes may then stand on the line, but never to the left of it. For three to three, with the tie also at the end, how many readings are there in which yes is never behind?

One extra slip helps. Read out a yes before all the others. Then the lead is always one larger than before, and never behind becomes always ahead. The vote is now four to three, with $\binom73=35$ orders, and yes is always ahead in $\frac{4-3}{4+3}=\frac17$ of them. All of these begin with a yes, because otherwise yes would be behind at once. So one can take the first yes away again, and $35:7=5$ readings are left.

![Figure 5. The five readings of three to three in which yes is never behind, drawn on squared paper. A yes goes to the right, a no goes up, and no way crosses the line of the ties.](figs/05-en.svg)

On squared paper the same picture stands on its side. A yes is one step to the right and a no is one step up. Mathematicians call this a **lattice path**. The line of the ties runs through the corners of the squares, and the fold swaps right and up. With equal votes, the number of readings in which yes is never behind is called a **Catalan number**.

| Yes to no | All orders | Yes never behind |
|---|---|---|
| $1$ to $1$ | $2$ | $1$ |
| $2$ to $2$ | $6$ | $2$ |
| $3$ to $3$ | $20$ | $5$ |
| $4$ to $4$ | $70$ | $14$ |
| $5$ to $5$ | $252$ | $42$ |

Each number in the middle column stands in the middle of an even step. Divide it by $2$, $3$, $4$, $5$ and $6$ from top to bottom, and you get the Catalan number. The secret shows that the extra slip leads to the same result.

## The road so far

![Figure 6. Four yes and one no. In three of the five orders yes is always ahead, and (4 − 1)/(4 + 1) is 3/5.](figs/06-en.svg)

The professor folded the flap back. The cut and the crease stayed in the paper. Alice tried the rule on one more vote, four yes and one no. There are only five orders, for the one no can come first, second, third, fourth or last.

The cat was allowed to stay. In the meantime he had moved one stone down, out of the shade. Alice looked at the numbers of the day, $210$, $84$ and $42$, and all of them were even. On the edges of the stair stand nothing but ones, and these are odd. Which stones are odd, and which are even? Can one know this without knowing the number on the stone?

## The mathematical secret

> **Definition.** A **lattice path** goes along the lines of squared paper, and each step goes to the right or up. There are $\binom{a+b}b$ lattice paths with $a$ steps to the right and $b$ steps up.
>
> **Reflection principle.** Take the ways that start right of a line, end right of it and meet the line on the way. (In the vote the start is the stone after a first yes.) Fold the part up to the first meeting. This gives a bijection from these ways to all ways that start at the mirror point of the start and have the same end.
>
> **Ballot problem.** Let $a>b\ge0$. A vote has $a$ yes and $b$ no, and all orders of reading are equally likely. The chance that yes is ahead after every slip is
>
> $$\frac{a-b}{a+b}.$$
>
> **Never behind.** For $a\ge b\ge0$, the number of orders in which yes is never behind is
>
> $$\frac{a+1-b}{a+1+b}\binom{a+1+b}b=\frac{a-b+1}{a+1}\binom{a+b}b.$$
>
> **Catalan numbers.** For $a=b=n$ this is
>
> $$C_n=\frac1{n+1}\binom{2n}n.$$
>
> In the ballot problem the mirror point of the start is the stone after a first no. A **bijection** is a matching in which none is left over on either side, as in Chapter 1. The two sides of the formula for never behind are equal because $\binom{a+1+b}b=\frac{a+1+b}{a+1}\binom{a+b}b$, and this follows from the formula of Chapter 2. For $a=b=3$ the left side is $\frac17\cdot35=5$ and the right side is $\frac14\cdot20=5$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Order of reading as a way | A yes hops right, a no hops left | It turns a lead into a side of a line |
| Reflection principle | Cut to the first tie and fold the flap over | It counts ways that touch a line |
| Ballot problem | Four slips of ten can come first and spoil it, and the fold doubles this | It gives the chance to be always ahead |
| Extra slip | Read a yes before all others | It turns never behind into always ahead |
| Catalan numbers | $1$, $2$, $5$, $14$, $42$ | They count readings that end in a tie, with yes never behind |

## Think about it

1. In a vote with $7$ to $3$, what is the chance that yes is always ahead? And how many of the $\binom{10}3=120$ orders is that?
2. Why does one fold only the part up to the first tie, and not the whole way?
3. With six to four there are $42$ good orders. With five to five there are also $42$ orders in which yes is never behind. Can you find out why with two single slips?

::: {.answers}
**Answers.** 1. The chance is $\frac{7-3}{7+3}=\frac25$, and this is $48$ of the $120$ orders. Check it: no comes first in $\binom92=36$ orders, and $120-36-36=48$. 2. If one folds the whole way, the end moves to the mirror side too. Then there are four yes and six no, and this is another vote. The part after the tie must stay, so that the result stays. And it must be the first tie, so that one knows on the way back where to fold. 3. In a good order for six to four the first slip is a yes. Take it away, and an order of five to four is left in which yes is never behind. In an order for five to five in which yes is never behind the last slip must be a no, because yes would be behind just before a last yes. Take it away, and again an order of five to four is left in which yes is never behind. So both numbers count the same orders.
:::

## History notes

**A more direct method.** Joseph Bertrand set the ballot problem in 1887 and solved it at once. He remarked that so simple a result could probably be proved by a more direct method. In the same issue of the journal of the Paris academy Désiré André gave such a proof. The reflection method is often said to be his, but it is not what he did. He cut a bad order just before the slip that brings the tie, and he put the two pieces together again the other way round. The new order begins with a no and has the same votes. That is a bijection too, and there is no mirror in it.

*Source: Marc van Leeuwen, "Some simple bijections involving lattice walks and ballot sequences", https://arxiv.org/abs/1010.4847*
