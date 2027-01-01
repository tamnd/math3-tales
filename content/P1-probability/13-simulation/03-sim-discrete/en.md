---
title: One Throw for Five Places
form: 2
quote: "I have been stirred, sat on and thrown into a corner. Now they have sawn me into two colours."
by: "A walking stick from the umbrella stand"
---

The paper tiger had been made of wrapping paper, so it had stripes on one side and the words *handle with care* on the other. It stood on a tray. Bodmur had painted the five places of the town on it: the garden in the middle, and round it the tea house, the kite loft, the orchard and the ferry.

![Figure 1. The tray. From the garden the tiger stays there with the chance 1/2, and it goes to each of the four other places with the chance 1/8.](figs/01-en.svg)

How a tiger walks they knew from Chapter 12. Its next place depends only on the place where it is now. If it is in the garden, then out of $1000$ such evenings it stays there on about $500$, and it goes to each of the four others on about $125$. The paper tiger should do the same. For each step it gets one fair number from the machine, and no more, because Bodmur had to turn the crank himself.

## Up the staircase

They began with what they had. The curve of yesterday has five jumps here, and each jump is as high as the chance of a place. Lay these heights on top of each other, and you get a staircase. The fair number is a height, and the step in which it lies is the next place.

| Next place | Chance | Heights that belong to it | Questions until one knows |
|---|---:|---|---:|
| garden | 1/2 | 0 to 0.5 | 1 |
| tea house | 1/8 | 0.5 to 0.625 | 2 |
| kite loft | 1/8 | 0.625 to 0.75 | 3 |
| orchard | 1/8 | 0.75 to 0.875 | 4 |
| ferry | 1/8 | 0.875 to 1 | 4 |

For $0.7712$ Bodmur asked: is it below $0.5$? Below $0.625$? Below $0.75$? Below $0.875$? At the fourth question he had it. The tiger goes to the orchard. If a height lies exactly on a border, it belongs to the step above. Yesterday it belonged to the step below. That changes no chance, because a single height has the chance $0$.

![Figure 2. The chances on top of each other. The height 0.7712 lies in the step of the orchard.](figs/02-en.svg)

This is right, and for five places it is quick. On the average it takes $\frac12\cdot1+\frac18\cdot2+\frac18\cdot3+\frac18\cdot4+\frac18\cdot4$ questions, and that is $2.125$. But Bodmur thought of his hotel, which has more rooms than he can count. For a thousand rooms with equal chances he would climb past about five hundred of them each time. It is better to ask always at the middle. Of $1000$ rooms $500$ are then left, then $250$, then $125$, and after ten questions a single one. Could one manage with a single question, however many places there are?

## Sticks from the umbrella stand

Alice fetched five sticks of the same length, one for each place. She called their length $1$. All together they are $5$ long. She wanted to colour them, and each place should get as much colour as its chance demands. Half of the $5$ is $2.5$, so the garden needs the length $2.5$. The other four need $\frac58=0.625$ each.

![Figure 3. On the left the colour that each place needs. On the right the same colour on five sticks of length 1.](figs/03-en.svg)

The garden has too much for one stick and the others have too little. So each of the four gives its own stick the length $0.625$ of its own colour. The gap above it is $0.375$, and the garden fills it. Four such gaps take $1.5$ from the garden, and what it keeps is $1$, just one full stick. Now every stick is full, and no stick has more than two colours.

Oliver wanted to choose the stick with the small machine for the chairs. It shows the numbers from $0$ to $7$. He would divide by five and take the remainder. But the remainders $0$, $1$ and $2$ come from two numbers each, and $3$ and $4$ from only one, $3$ and $4$ themselves. The first three sticks would come up twice as often as the last two. Eight numbers cannot be dealt out fairly to five sticks.

## One number does two things

So they took a fair number and multiplied it by $5$. For $0.7712$ this gives $3.856$. The whole part is $3$, and that is the number of the stick. What is left over, $0.856$, is the height on this stick. The sticks have the numbers $0$ to $4$, and stick $3$ is the one of the orchard. Up to $0.625$ it has the colour of the orchard, and above that the colour of the garden. So the tiger stays in the garden.

| Fair number | Times 5 | Stick | Height | Next place |
|---:|---:|---|---:|---|
| 0.0164 | 0.082 | 0, garden | 0.082 | garden |
| 0.2294 | 1.147 | 1, tea house | 0.147 | tea house |
| 0.7712 | 3.856 | 3, orchard | 0.856 | garden |
| 0.1653 | 0.826 | 0, garden | 0.826 | garden |
| 0.8112 | 4.056 | 4, ferry | 0.056 | ferry |

On the staircase the number $0.7712$ had led to the orchard, and here it leads to the garden. That is no mistake. A single number may land in different places. Only the chances have to agree, and they do.

![Figure 4. The line from 0 to 1 is cut into five equal pieces, and each piece is stretched to a stick.](figs/04-en.svg)

One can see this on the line. It is cut into five pieces of the same length, and each piece is stretched to a stick. So each stick comes with the chance $\frac15$. And in each piece all heights are equally likely. So whoever knows the stick still knows nothing about the height. The garden has the length $2.5$ on sticks which are $5$ long together, and so it comes with the chance $\frac{2.5}{5}=\frac12$. Each other place gets $\frac{0.625}{5}=\frac18$.

## The beds of the cat

"That went well," said Oliver, "because you had four alike." He looked for a harder case and found it on the sofa. Euclid, the cat of the house, has five beds. Out of $100$ naps he takes $28$ in the basket, $28$ on the stove, $28$ on the piano, $8$ in a suitcase and $8$ in a hat. The chance of the basket is $0.28$, so it needs the length $5\cdot0.28=1.4$, like the stove and the piano. Suitcase and hat need $5\cdot0.08=0.4$ each.

The hat has only $0.4$. The basket fills the gap of $0.6$, and it keeps $1.4-0.6=0.8$. Now the basket itself has too little for its stick. Did they do something wrong?

| Stick that is filled | Own colour | Filled up by | Who then keeps |
|---|---:|---|---|
| hat | 0.4 | basket gives 0.6 | basket 0.8 |
| suitcase | 0.4 | stove gives 0.6 | stove 0.8 |
| stove | 0.8 | piano gives 0.2 | piano 1.2 |
| basket | 0.8 | piano gives 0.2 | piano 1 |

![Figure 5. The five sticks for the beds of the cat, one after the other. The last one becomes full by itself.](figs/05-en.svg)

It comes out, and it must. At the start the five heights have the sum $5$. When one stick is full, exactly the length $1$ has been used up, and four unfinished sticks have the sum $4$. After the next one three have the sum $3$, and so on. So the unfinished sticks are always $1$ long on the average. If one of them is shorter than $1$, then another one must be longer, or else the average would lie below $1$. The long one can always fill up the short one. Each time one more stick is finished. If nobody is short any more, nobody is long either, and all are full. With five places this takes at most four cuts.

Each stick is closed as soon as it has got its second colour. So there are never more than two on it.

::: {.verse}
**Five Sticks**

| The short one has a gap on top,
|     The long one has too much.
| So saw the long one, fill the gap,
|     And let the edges touch.
|
| If now the giver is too short,
|     Then it shall get its share:
| As long as one falls short of one,
|     A longer one is there.
|
| And in the end they all are full,
|     And two at most must share:
| The one who owned the stick at first
|     And one with length to spare.
:::

## When it pays

In the evening the machine sent $1000$ paper tigers out of the garden, each for one step. The sticks led $474$ of them back into the garden, and $142$, $142$, $129$ and $113$ to the tea house, the kite loft, the orchard and the ferry. For the garden one expects $500$ with the standard deviation $16$, and for each other place $125$ with the standard deviation $10$. All five counts are less than two standard deviations off.

The sawing has to be done only once, before the first step. After that each step costs one number and one question, for five places and for a million. But if the chances change after each step, one would have to saw again each time, and then the staircase is quicker. For the tiger the sticks pay: it has five places to start from, so one prepares five sets and can let it walk for years.

## The road so far

![Figure 6. From five chances to five sticks.](figs/06-en.svg)

Then the bell rang in the kitchen. Twenty guests wanted hot-water bottles, all between nine and ten. When exactly, Bodmur had written down for years, and the curve of these hours is crooked: it climbs quickly, bends over and runs out slowly towards ten. It has no jumps, so there is nothing to saw. And nobody in the house could read it backwards. How does one find times that follow such a curve?

## The mathematical secret

There are $k$ values with the chances $p_1,\dots,p_k$, and their sum is $1$.

> **The staircase:** take the first place $i$ with $u<p_1+\dots+p_i$. It comes with the chance $p_i$.
>
> **The sticks:** there are always $k$ sticks of length $1$ such that place $i$ has the total length $k\,p_i$ and no stick has more than two colours. At most $k-1$ cuts are enough.
>
> **One throw:** let $j$ be the whole part of $k\,u$. Then
>
> $$\text{stick }j,\qquad\text{height }v=k\,u-j.$$
>
> The stick and the height are independent and uniform. The colour at the height $v$ is the value, and place $i$ comes with the chance $\frac{k\,p_i}{k}=p_i$.

Read $k\,p_i$ as "the length of colour that place $i$ needs if all sticks together are $k$ long". The sticks are counted from $0$, as on the dial. The stick and its height are exactly independent only for an ideal fair number. A machine has finitely many states, and with very many sticks few states are left for each height. For five sticks this does no harm. In books the second colour of a stick is called its *alias*, and the way is called the alias method.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Staircase | Chances on top of each other | To read each list of chances backwards |
| Sticks | One length, at most two colours | To need only one question |
| Average length 1 | If one is short, another is long | To know that the sawing always ends |
| Whole part and rest | Stick and height | To use one number for two choices |
| Remainder of a small dial | Eight numbers for five sticks | A trap: some come more often |

## Think about it

1. Three places have the chances $0.5$, $0.3$ and $0.2$. How long is the colour of each on three sticks? Fill the sticks.
2. The tiger is in the tea house. It goes to the garden, to the kite loft and to the ferry with the chance $\frac13$ each. How does one get its next place from a single fair number, without sawing? Try $u=0.7712$.
3. After the first cut for the cat the basket had $0.8$. Why can the piano not become too short at the end?

::: {.answers}
**Answers.** 1. The lengths are $1.5$, $0.9$ and $0.6$. The third stick gets $0.6$ of its own and $0.4$ of the first place, which keeps $1.1$. The second gets $0.9$ of its own and $0.1$ of the first place, which keeps $1$. 2. Three sticks of one colour each are enough. The whole part of $3u$ is the number of the place, and $3\cdot0.7712=2.3136$ gives number $2$, if one counts from $0$: the ferry. 3. When all other sticks are full, only one is left, and the sum of the unfinished lengths is then $1$. So it is exactly full.
:::

## History notes

**An engineer in Johannesburg.** The way with the sticks was published in September 1977 by Alastair Walker, of the Department of Electrical Engineering at the University of the Witwatersrand in Johannesburg. His paper has four pages. It is called *An Efficient Method for Generating Discrete Random Variables with General Distributions*, and "discrete" means here what our tray means: separate values, each with a chance of its own. Michael Vose later described the sawing with two lists, one for the short and one for the long, so that the preparation takes a time in proportion to the number of values. This form is now the usual one.

*Source: Record of the paper in ACM Transactions on Mathematical Software 3 (3), 1977, pages 253 to 256, crossref.org; Keith Schwarz, Darts, Dice, and Coins: Sampling from a Discrete Distribution, keithschwarz.com.*
