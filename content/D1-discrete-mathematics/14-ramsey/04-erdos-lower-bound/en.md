---
title: A Good Plan That Nobody Has Seen
form: 2
quote: "All the cards are printed, madam. You have only to throw away the wrong ones."
by: "The printer, beside 32 768 cards"
---

The printer had not known which plan was wanted, so he had printed all of them.

It was the fourth Thursday, and the boxes stood from the dining table to the stairs. The town hall had asked for a plan for the city ball, and the fear at the ball was the old one: too many of a kind. The hostess wanted to practise first with six guests and the fear of four of a kind. A plan for six guests has 15 lines, and each line is red or blue. So there are $2\cdot2\cdots2$, fifteen times the factor 2, and that is $2^{15}=32\,768$ plans. The printer had made one card for each of them, and no two cards were alike.

Is there a good card among them, a card without four of a kind? For six guests one could draw such a plan at the table. But at the ball nobody will be able to draw a plan or to turn over all cards. So the hostess made a rule for this evening: nobody may search for a good card. Alice and Oliver must find out whether there is one, and they must do it with the lids closed.

## The stamp

The hostess had a rubber stamp that showed a broken fork. Oliver proposed to mark the bad cards with it, one group of guests after the other. The lids stay closed, so this happens in thought only. We need not see the cards that get a stamp. It is enough to know how many there are.

Take the group A, B, C, D. It has six lines. On how many cards are all six of them red? The six lines are fixed then, and the other nine may be red or blue. That gives $2^9=512$ cards. On another 512 cards all six are blue. So this group is one of a kind on $512+512=1024$ cards, and each of these gets one stamp.

![Figure 1. The group A, B, C, D has six lines. If they are all red, the nine grey lines are still free, so there are 512 such cards.](figs/01-en.svg)

The letters of the guests did not matter in this count. So each group of four brings 1024 stamps. And how many groups of four are there? We choose 4 of 6 guests, which can be done in $\binom64=15$ ways. When all groups have had their turn, the number of stamps is

$$15\cdot1024=15\,360.$$

Now compare. There are 32 768 cards, and there are only 15 360 stamps. Even if each stamp fell on a card of its own, no more than 15 360 cards would have one. At least

$$32\,768-15\,360=17\,408$$

cards have no stamp at all. On such a card no group of four has one colour. So good plans exist, and all lids are still closed.

![Figure 2. The cards and the stamps, drawn to the same scale. The stamps cannot reach all cards.](figs/02-en.svg)

It is the old rule of the pigeons, read backwards. If there are more holes than pigeons, some hole stays empty.

A card can have more than one stamp. The card with only red lines has all fifteen of them. So the number of bad cards is smaller than the number of stamps. A small program has gone through all cards of this example, against the rule of the house, and it found 10 284 bad ones. For our reason this number is not needed.

![Figure 3. Three of the cards: one without a stamp, one with a single stamp for the group A, B, C, D, and the one with fifteen stamps.](figs/03-en.svg)

::: {.verse}
**The Cards and the Stamps**

| The cards were thirty thousand strong,
|     The stamps not half as many.
| So some were clean. It can't be wrong,
|     Though no one looked at any.
|
| "Which one is clean?" the printer cried.
|     The hostess shook her head.
| "I know that there are some inside,
|     And that's enough," she said.
:::

## Shares are easier

For a larger party nobody can print the cards, but we can calculate with shares. One group gets its stamp on 1024 of 32 768 cards. That is a share of $\frac1{32}$. We can see this without the cards, too. The six lines of the group can be coloured in $2^6=64$ ways, each equally often, and 2 of the 64 have one colour. And $\frac2{64}=\frac1{32}$. The other lines have no influence, so the share is $\frac1{32}$ for each group of four in a party of any size.

So here is the rule for each party. Add the shares of all groups. If the sum is less than 1, there are fewer stamps than cards, and a good plan exists.

| Guests | We fear | Groups | Share of one group | Sum of the shares |
|---:|---|---:|---|---|
| 6 | 4 of a kind | 15 | $2/2^6=1/32$ | $15/32$ |
| 7 | 4 of a kind | 35 | $2/2^6=1/32$ | $35/32$ |
| 11 | 5 of a kind | 462 | $2/2^{10}=1/512$ | $462/512$ |
| 32 | 10 of a kind | 64 512 240 | $2/2^{45}=1/2^{44}$ | about $1/272\,695$ |

With seven guests the sum is above 1. Now there are more stamps than cards, 2 293 760 on 2 097 152 cards. Does this mean that no good card exists? No, because many stamps can lie on the same card. The count simply says nothing. We know from the second Thursday that good plans exist for up to 17 guests.

The last row is the most surprising one. The party is larger and so is the group that we fear, and the sum has become tiny. A group of ten has 45 lines, and for 45 lines it is a rare thing to have one colour. There is only about one stamp for 272 695 cards. So if somebody draws a card with closed eyes, he has a good plan almost always.

## The city ball

The mayor had invited the whole city and the towns around it, and everybody had accepted. That made 1 048 576 guests, which is $2^{20}$. The fear at the ball was forty of a kind. Can the hostess promise the town hall that a good plan exists?

First the share of one group. Forty guests have $\frac{40\cdot39}2=780$ lines. So the share is $2/2^{780}=1/2^{779}$.

Then the number of groups. We choose the forty guests one after the other. Each time there are at most $2^{20}$ possibilities, so we get at most $(2^{20})^{40}$ lists. Forty times twenty factors 2 are 800 factors 2, so this is $2^{800}$. But the same forty guests stand in many lists, one for each order, and there are $40!=1\cdot2\cdot3\cdots40$ orders. So there are at most $2^{800}/40!$ groups.

Now add up the shares, by multiplying the two:

$$\frac{2^{800}}{40!}\cdot\frac1{2^{779}}=\frac{2^{21}}{40!}$$

The top is $2^{21}=2\,097\,152$. The bottom is a product, and its first ten factors alone give 3 628 800. So the sum is less than 1. In fact it is tiny, since $40!$ has 48 digits. So there are very few stamps for so many cards, and nearly all plans are good.

![Figure 4. The count for the ball. The enormous powers of 2 cancel each other almost completely, and the 40! below the line decides.](figs/04-en.svg)

The hostess wrote to the town hall that a good plan exists. It was the shortest letter of the season.

The same count works for other numbers. At the ball the fear was 40 of a kind and the party had $2^{20}$ guests, and 20 is half of 40. So for $k$ of a kind we take $2^{k/2}$ guests. If $k$ is odd, this means the square root of $2^k$, and we take the whole number just below it.

| | The ball | Any $k$ |
|---|---:|---:|
| Guests | $2^{20}$ | $2^{k/2}$ |
| Lists of $k$ guests, at most | $2^{40\cdot20}=2^{800}$ | $2^{k\cdot k/2}$ |
| Share of one group | $2/2^{780}$ | $2/2^{k(k-1)/2}$ |
| Sum of the shares, at most | $2\cdot2^{20}/40!$ | $2\cdot2^{k/2}/k!$ |

In the last row 780 of the 800 factors 2 are gone, and 20 are left. In the same way $k(k-1)/2$ of the $k\cdot k/2$ factors are gone, and $k/2$ are left. Is the sum always below 1? For $k=3$ the top is $\sqrt{32}$, about 5.66, and the bottom is 6. For $k=4$ we have 8 and 24. If $k$ grows by 2, the top is doubled. The bottom gets two more factors, and each of them is at least 4. So the bottom stays larger, and a party of this size is never enough to force $k$ of a kind:

$$R(k,k)>2^{k/2}\qquad(k\ge3)$$

## And where is the plan?

"Would you kindly send it?" the town hall wrote back.

Alice tried to draw one. The best plan that she could explain in one sentence used clubs. All members of a club know each other, and members of different clubs are strangers. If we fear four of a kind, three clubs with three members each are allowed. Four friends would have to be in one club, and a club has only three members. Four strangers would have to come from four clubs, and there are only three.

![Figure 5. Three clubs of three. The nine guests have no four friends and no four strangers.](figs/05-en.svg)

In general $k-1$ clubs with $k-1$ members give a good plan for $(k-1)^2$ guests, and everybody can see that it is good. For small numbers this is better than the count. (For four of a kind the count with shares gave 6 guests, and the short formula $2^{k/2}$ gives only 4.) But look how it goes on.

| We fear | Clubs: a plan that can be shown | Count: a good plan exists for |
|---|---:|---:|
| 4 of a kind | $3^2=9$ guests | $2^2=4$ guests |
| 10 of a kind | $9^2=81$ guests | $2^5=32$ guests |
| 20 of a kind | $19^2=361$ guests | $2^{10}=1024$ guests |
| 40 of a kind | $39^2=1521$ guests | $2^{20}=1\,048\,576$ guests |

![Figure 6. The clubs and the count. From 16 of a kind on, the count is ahead.](figs/06-en.svg)

Oliver had another idea. If nearly all plans are good, one can throw a coin for each line. The plan that comes out is good, almost certainly. But the town hall wants a plan that is certainly good. For that somebody would have to test all groups of forty, and their number has 193 digits. No quick way to do this is known.

There are better rules than the clubs, and one of them was found as late as 2023. But at the end of 2026 we know of no quick rule that writes down such plans for all $k$, for as many guests as the count allows, together with a proof that they are good. We know of no proof that it is impossible, either. So the letter stayed as it was. Good plans for the ball exist, and nearly every plan is one of them. But the town hall got no plan that is known to be good.

## The road so far

![Figure 7. More cards than stamps.](figs/07-en.svg)

The printer carried his boxes home. The hostess was tired of pairs of guests, and she turned to her china. It was numbered, and each plate had a red or a blue rim. On such plates there are no pairs and no lines, only numbers. Can numbers make trouble all by themselves? That is the next story.

## The mathematical secret

> **Theorem (Erdős, 1947).** Let $n$ and $k$ be such that
> $$\binom nk\cdot\frac2{2^m}<1\quad\text{with}\quad m=\binom k2.$$
> Then the lines of $K_n$ can be coloured red and blue without $k$ points that have one colour on all their lines. So $R(k,k)>n$.
>
> **Proof.** Let $N$ be the number of all colourings. A group of $k$ points has $m$ lines, so it has one colour in $N\cdot2/2^m$ colourings. Each bad colouring is counted for at least one group. So there are at most $\binom nk\cdot N\cdot2/2^m$ bad ones, and this is less than $N$. At least one colouring is not bad.
>
> **Consequence.** For $k\ge3$ we have $R(k,k)>2^{k/2}$, because $n\le2^{k/2}$ gives
> $$\binom nk\cdot\frac2{2^m}\le\frac{n^k}{k!}\cdot\frac2{2^m}\le\frac{2^{1+k/2}}{k!}<1.$$
>
> **A plan that can be shown.** $R(k,k)>(k-1)^2$, with $k-1$ clubs of $k-1$ points.

How to read the signs: $\binom nk$ is the number of groups of $k$ among $n$ points, and $\binom k2=\frac{k(k-1)}2$ is the number of lines in one group. $k!$ is the product of all whole numbers from 1 to $k$. In the last step we use $\frac{k\cdot k}2-\frac{k(k-1)}2=\frac k2$. If the sum is 1 or more, the theorem says nothing.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Count the bad ones | A stamp for each group on each bad card | Show that something good is left |
| Counting too much is allowed | A card with fifteen stamps | Get by with a simple count |
| Share of one group | 2 of 64 ways to colour six lines | Calculate without printing the cards |
| The count for all $k$ | A million guests and forty of a kind | See how fast the Ramsey numbers grow |
| Existence without an example | The letter to the town hall | Know that a thing exists before one has it |
| Clubs | Three clubs of three | Have a plan that one can show |

## Think about it

1. Five guests, and we fear four of a kind. How many cards are there, how many stamps, and how many cards are clean at least?
2. Five guests, and now we fear three of a kind. What does the sum of the shares say? Is there a good plan?
3. Oliver says: "For seven guests there are more stamps than cards, so each card has a stamp." Where is the mistake?

::: {.answers}
**Answers.** 1. Five guests have 10 lines, so there are $2^{10}=1024$ cards. There are 5 groups of four, and each brings $2\cdot2^4=32$ stamps. That makes 160 stamps, and at least 864 cards are clean. 2. There are 10 groups of three, each with the share $2/2^3=1/4$. The sum is $10/4$, so the count says nothing. The ring and the star are a good plan all the same. 3. The stamps need not lie on different cards. A card with many stamps leaves others clean.
:::

## History notes

**One hundred dollars for a rule.** Paul Erdős printed this proof in 1947. For many problems he offered prizes out of his own pocket, and here he offered 100 dollars. One gets them for a rule that writes down a good plan for each $k$, and that multiplies the number of guests by at least $c$ whenever $k$ grows by 1. Here $c$ is a fixed number larger than 1, and 1.01 would do. Peter Frankl and Richard Wilson found plans that are made from sets. Their number of guests grows faster than $k^2$, $k^3$ or any other fixed power of $k$, but not as fast as the prize demands. A survey of 2015 by David Conlon, Jacob Fox and Benny Sudakov said that an answer seemed to be a long way off. In 2023 Xin Li found a rule with still more guests for large $k$. In December 2026 he wrote that these are the best plans known that can be written down, and they do not reach the goal either.

*Source: D. Conlon, J. Fox and B. Sudakov, "Recent developments in graph Ramsey theory", in Surveys in Combinatorics 2015, arXiv:1501.02474, and X. Li, arXiv:2303.06802 (2023) and arXiv:2611.32086 (2026).*
