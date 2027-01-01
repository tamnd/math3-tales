---
title: Until Every Coin Is Tails
form: 2
quote: "Nobody has ever asked me how I wanted to be boiled."
by: "An egg, at the fourth minute"
---

Corbren boils his eggs by three coins. The salt in the air has eaten the hands of every clock on the pier, but it can do nothing to coins.

The coins lie in a row on the window sill above the little stove, and they have places that are counted from the left: 1, 2, 3. Once in a minute a marble comes round on its long way through the hall and rings a bell. Each time it rings, Corbren makes one move.

**Count the coins that show heads. If there are $k$ of them, turn over the coin at place $k$. If no coin shows heads, the egg is done.** There are never more heads than coins, so there is always a coin at place $k$.

![Figure 1. One move. Two coins show heads (H), so the coin at place 2 is turned. Now it shows tails (T).](figs/01-en.svg)

On that day there were to be three eggs, and Professor Abel had asked for a hard one. The day before, Corbren had laid down the coins just as they came out of his pocket, and the professor's egg had run across his notes.

Lay three coins in a row and try it. Does it stop from each start? And how many minutes does it take?

## An egg for six minutes

Alice laid the first coin with tails up and the other two with heads up, $\text{THH}$. The egg went into the water, and they wrote down the coins after each bell.

| Minute | Coins | Heads, $k$ | The heads lie at | Sum of these places, $P$ |
|---:|---|---:|---|---:|
| 0 | THH | 2 | 2, 3 | 5 |
| 1 | TTH | 1 | 3 | 3 |
| 2 | HTH | 2 | 1, 3 | 4 |
| 3 | HHH | 3 | 1, 2, 3 | 6 |
| 4 | HHT | 2 | 1, 2 | 3 |
| 5 | HTT | 1 | 1 | 1 |
| 6 | TTT | 0 | none | 0 |

After six minutes the egg was done. But how could they have known it before? The number of heads does not tell. It begins with $2$, and at the third minute it is $3$, more than at the start. Alice thought that a head far to the right might count for more, and so she added up the places. This sum also falls, rises and falls again, and after three minutes it is larger than it ever was.

So they played all the eight rows that three coins can make. Each of them comes to an end, and together they make one picture, a river with one side arm.

![Figure 2. All eight rows, with one arrow for each move. The number below is the number of minutes until all coins show tails.](figs/02-en.svg)

If one may look at the river, everything is known: $0$, $1$, $2$, $3$, $3$, $4$, $5$ and $6$ minutes, $24$ together. So whoever throws his coins down with his eyes shut waits $24:8=3$ minutes on average. But with four coins there are $16$ rows and with ten coins $1024$, and nobody wants to draw all that for an egg. Can one read off the minutes from the row itself?

## What a single head costs

What they were looking for is a special monovariant: the number of minutes that are left. It falls by **exactly one** with each move, so one can use it as a clock. They knew what this clock had to show. They only did not know how to get it from the coins.

They began with the rows that have one single head. At place 1 it takes $1$ minute, at place 2 it takes $3$ and at place 3 it takes $5$. These are the odd numbers, and the head at place $p$ costs $2p-1$ minutes.

"Then the heads at 2 and 3 take three and five, which is eight," said Oliver.

It was six. So they compared the other rows too.

| Coins | Single heads would take | It really takes | Saved |
|---|---:|---:|---:|
| HHT | $1+3=4$ | 2 | 2 |
| HTH | $1+5=6$ | 4 | 2 |
| THH | $3+5=8$ | 6 | 2 |
| HHH | $1+3+5=9$ | 3 | 6 |

Two heads save two minutes, wherever they lie. Three heads save six, and among three heads there are three pairs: 1 and 2, 1 and 3, 2 and 3. So it looks as if each pair of heads saves two minutes.

Why two? If the head at place 2 is alone, the run is THT, HHT, HTT, TTT. The coin at place 1 is turned up and later down again, and these are two of the three minutes. In THH the head at place 3 counts too, so $k$ is $2$ from the start, and the coin at place 2 is turned at once. The coin at place 1 is left alone, and two minutes are saved. Then the head at place 3 takes its full five.

![Figure 3. What each head costs in minutes, and what the pairs save. Each arc joins a pair and saves two minutes.](figs/03-en.svg)

::: {.verse}
**The Price of Heads**

| A head at Two will cost you three,
|     A head at Three costs five.
| "That's eight," I said. The egg said, "Six,
|     If both of them arrive."
|
| A head alone must pay in full
|     And wait the minutes through.
| But let a pair go arm in arm:
|     The bill goes down by two.
:::

Now this can be written shorter. If $k$ heads have the sum of places $P$, then the single prices $2p-1$ add up to $2P-k$. Each of the $k$ heads forms a pair with each of the $k-1$ others. If one counts like this, each pair is counted twice, and that is just right, because each pair saves two. So $k(k-1)=k^2-k$ minutes are saved:

$$(2P-k)-(k^2-k)=2P-k^2$$

Twice the sum of the places, minus the square of the number of heads. At the start THH this is $2\cdot5-2^2=6$.

## Why it is one less each time

The formula fits eight rows. That is a good reason to believe in it, and it says nothing about a ninth row with four coins. So let us look at the move itself. Let $k$ coins show heads, in a row of any length. The coin at place $k$ is turned, and it shows either heads or tails.

| The coin at place $k$ shows | $2P$ | $k^2$ | $2P-k^2$ |
|---|---|---|---|
| heads, and now tails | falls by $2k$ | becomes $(k-1)^2$, falls by $2k-1$ | falls by 1 |
| tails, and now heads | rises by $2k$ | becomes $(k+1)^2$, rises by $2k+1$ | falls by 1 |

Why do the squares change like that? One can see it with a board of little squares.

![Figure 4. From 3 · 3 to 2 · 2 an edge of 5 squares goes away. From 2 · 2 to 3 · 3 an edge of 5 comes back. In general, the edge between k · k and the next smaller square has 2k − 1 squares.](figs/04-en.svg)

Take $k=3$ and a head at place 3. Then $2P$ falls by $6$. The square is taken away from $2P$, and it falls from $9$ to $4$, so we take away $5$ less than before. Together that is $-6+5=-1$. If there are tails at place 3, then $2P$ rises by $6$, and the square rises from $9$ to $16$, so we take away $7$ more: $6-7=-1$. With any other $k$ it is the same: $-2k+(2k-1)=-1$ and $2k-(2k+1)=-1$. There is no third kind of move.

Here is the run of the first egg once more. $2P$ and $k^2$ go up and down, and the last column only goes down.

| Minute | Coins | $2P$ | $k^2$ | $2P-k^2$ |
|---:|---|---:|---:|---:|
| 0 | THH | 10 | 4 | 6 |
| 1 | TTH | 6 | 1 | 5 |
| 2 | HTH | 8 | 4 | 4 |
| 3 | HHH | 12 | 9 | 3 |
| 4 | HHT | 6 | 4 | 2 |
| 5 | HTT | 2 | 1 | 1 |
| 6 | TTT | 0 | 0 | 0 |

One thing is still missing. Might the number fall past $0$ while there are still heads in the row? No. If there are $k$ heads, then their places are $k$ different whole numbers from 1 on, so their sum is at least $1+2+\cdots+k$. Twice this sum is $k(k+1)$, as one sees in Figure 5. So $2P-k^2$ is at least $k^2+k-k^2=k$. As long as a single head is there, the clock shows at least $1$.

![Figure 5. Two equal stairs 1 + 2 + 3 + 4 fill a rectangle of 4 · 5. So twice the sum 1 + 2 + ... + k is k(k + 1).](figs/05-en.svg)

So the clock falls by one each minute, it shows $0$ only when all coins are tails, and it never stops before. **It shows at the start exactly how many minutes it will take.**

## Four coins and a hard egg

Now Corbren could boil to order. For Alice he laid HTH, which is $2\cdot4-2^2=4$ minutes, and a bell rang when the white was firm and the middle was still soft. The professor wanted ten minutes. Three coins never take more than six, so a fourth coin came out of the tea tin.

![Figure 6. All sixteen rows of four coins with their minutes. In each row the top coin is at place 1. The average is 5, and TTHH takes the longest time, 10.](figs/06-en.svg)

The row TTHH takes $2\cdot(3+4)-2^2=10$ minutes. And how long does one wait for four coins that fall as they like? Look at the prices. Each head costs its $1$, $3$, $5$ or $7$ minutes, and it is there in half of all rows. Each of the six pairs saves its two minutes only if both coins show heads, and this happens in a quarter of all rows. So the average is

$$\tfrac12(1+3+5+7)-\tfrac14\cdot6\cdot2=8-3=5$$

For three coins the same sum gives $4.5-1.5=3$, just as in the river.

## The road so far

The sign for this tale is the question "how long". If it is asked, a number that merely falls is not enough. Look for one that falls by exactly one and is $0$ just at the end. One finds it by writing down the true number of moves for small cases and asking what it is made of.

But there is not always such a clock. Think of a bag with one single ball with a 2, for which one may put in as many balls with a 1 as one likes. From this start there is a run with $1$ move and a run with $101$ moves. No number that is fixed at the start can be right for both. Corbren's coins leave him no choice, and so each row has just one number of minutes.

![Figure 7. How the clock was found, and how it was checked. The last box is the condition that is easily forgotten.](figs/07-en.svg)

The professor's egg came out of the water after ten minutes. It rolled off the table, bounced twice, and remained whole. He was very pleased with it.

Alice collected the coins from the sill. All sixteen rows had run to the same end, and only the time was different. What if a thing could come to rest in many different places? Could one say at the start where?

## The mathematical secret

> **The rule.** In a row of $n$ coins, $k$ coins show heads. If $k\ge1$, the coin at place $k$ is turned over. If $k=0$, it is the end.
>
> **The clock.** Let $P$ be the sum of the places with heads. Each move makes $2P-k^2$ smaller by exactly $1$:
>
> $$-2k+(2k-1)=-1,\qquad +2k-(2k+1)=-1$$
>
> **The floor.** From $P\ge1+2+\cdots+k=\frac{k(k+1)}2$ comes $2P-k^2\ge k$. So the clock shows $0$ only at the end, and at the start it shows the number of moves.
>
> **On average** over all $2^n$ rows it takes $\dfrac{n(n+1)}4$ moves.

The average comes as in the story: half of $1+3+\cdots+(2n-1)=n^2$, minus a quarter of $n(n-1)$, because $\frac{n(n-1)}2$ pairs save two moves each.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A number that falls by exactly one | The bell in each minute | Know when it ends, and not only that it ends |
| Small cases first | A river with eight rows | Find out what the clock must show |
| Price and discount | 1, 3, 5 minutes, and each pair saves two | Build the formula from simple pieces |
| Check both kinds of moves | An edge of little squares | Turn a good guess into a proof |
| Zero only at the end | Two equal stairs | Be sure that the clock does not stop too early |
| One time for each start | The bag with one 2 | See when no such clock can exist |

## Think about it

1. How many minutes does HTHT take? Calculate first, and then play it.
2. Oliver wants an egg for eight minutes, and he has four coins. Which row should he lay?
3. What is the longest time that one can set with ten coins?

::: {.answers}
**Answers.** 1. The heads lie at the places 1 and 3, so it takes $2\cdot4-2^2=4$ minutes: HTHT, HHHT, HHTT, HTTT, TTTT. 2. THTH, because $2\cdot(2+4)-2^2=8$. It is the only one. 3. For a fixed number $k$ of heads the sum of the places is largest if the heads lie at the right end. Then $2P=k(21-k)$, for $k$ places from $10$ downwards have the middle $\frac{21-k}2$. The clock shows $k(21-k)-k^2=k(21-2k)$. For $k=5$ this is $5\cdot11=55$. Four heads give $52$, six heads give $54$, and all other numbers of heads give less. So the longest time is $55$ minutes, with five tails first and then five heads.
:::

## History notes

**The Bank of Bath.** The coins of our tale were a problem of the International Mathematical Olympiad of 2019, which was held in Bath in England. There they belong to the Bank of Bath, each has an H on one side and a T on the other, and a certain Harry turns them over by Corbren's rule. In part (a) one had to show that Harry stops from every start. In part (b) the average number of moves over all $2^n$ starts was asked. The paper gives one example with three coins, and it is in our river too: THT, HHT, HTT, TTT.

*Source: International Mathematical Olympiad, paper of the second day, 17 July 2019, Problem 5, imo-official.org.*
