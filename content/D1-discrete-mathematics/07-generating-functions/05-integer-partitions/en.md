---
title: Only Odd Coins, or No Coin Twice
form: 2
quote: "I paid with a warm coin, and he asked me what it had been before."
by: "From the diary of a washing customer"
---

On the lid of the cash box were two notes, and they did not agree.

The first said: "Pay with odd coins only." It was from the laundress's grandfather. The second said: "Never put down the same coin twice." It was from her grandmother. The laundress honours both of them. On one pay day she follows the first note, and on the next pay day the second.

The mint of the town strikes a coin for every whole number of pence: $1$, $2$, $3$, $4$ and so on. This Thursday the soap maker came with a bill of $6$ pence, and Alice and Oliver were sent for the money.

Oliver was glad that it was grandmother's turn. She allows all the even coins too, he said, so she must leave more ways to pay. Alice thought of grandfather, who lets you put down the same coin as often as you like. Which note leaves more ways to pay a bill?

## All ways to pay

We say first what a way to pay is. Only the coins count, and not the order in which they lie on the table. A $5$ and a $1$ is the same payment as a $1$ and a $5$. Without any note there are eleven ways to pay $6$ pence.

![Figure 1. The eleven ways to pay 6 pence, with the largest coin first.](figs/01-en.svg)

To write a whole number as a sum of positive whole numbers, without regard to the order, is called a **partition** of the number. One meets partitions wherever a thing is split into parts and only the sizes of the parts matter. Here a partition is a payment, and the terms of the sum are the coins. The number of partitions of $n$ is written $p(n)$. So $p(6)=11$.

How does one know that none is missing? One hangs up a line for each kind of coin. With pennies alone each bill can be paid in exactly one way, so the line of the coin $1$ is the line of ones. With twos alone one can pay $0,2,4,6,\dots$ pence, each in one way. The coin $k$ alone pays $0,k,2k,3k,\dots$, and its line is

$$1+x^k+x^{2k}+x^{3k}+\cdots=\frac1{1-x^k}.$$

A payment with ones and twos is a heap of ones and a heap of twos, and the sizes add up. So the two lines are multiplied, as on Monday. On peg $6$ of the product hangs a $4$. The payment can have zero, one, two or three twos, and the rest is paid in ones.

![Figure 2. The line of the coin 1, the line of the coin 2, and their product: the ways to pay with ones and twos.](figs/02-en.svg)

Each further coin brings one more factor. This can be done in a table, and it takes one addition for each card. Take the coin $3$ and the bill of $6$ pence. Either the payment has no $3$ in it. Then it stands already in the row above, where there are $4$. Or it has a $3$. Then take one $3$ away, and there is a payment of $3$ pence with the coins $1$, $2$, $3$, and these stand in the same row, three pegs to the left. There are $3$. Together that makes $4+3=7$.

| Coins | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1, 2 | 1 | 1 | 2 | 2 | 3 | 3 | 4 |
| 1, 2, 3 | 1 | 1 | 2 | 3 | 4 | 5 | 7 |
| 1 to 4 | 1 | 1 | 2 | 3 | 5 | 6 | 9 |
| 1 to 5 | 1 | 1 | 2 | 3 | 5 | 7 | 10 |
| 1 to 6 | 1 | 1 | 2 | 3 | 5 | 7 | 11 |

There is a coin for every number, so there are endlessly many factors. Can one multiply so many lines? The coin $7$ is too large for a bill of $6$ pence, and its line begins $1+x^7$. It changes nothing on the pegs before $7$. So each peg changes only during the first few multiplications, and then its card stays as it is. These final cards make the line of all payments, and one writes it as

$$\frac1{(1-x)(1-x^2)(1-x^3)(1-x^4)\cdots}.$$

A small program fills the table up to $100$ pence in a moment, and it finds $p(100)=190\,569\,292$.

## A tray of buttons

The soap maker did not want more than two coins, because he had a hole in one pocket. In how many ways can one pay $6$ pence with at most two coins?

The laundress took a tray. For each coin she laid a row of buttons, as many as the coin is worth, with the longest row on top. Then she walked round the tray and read it by columns. Now each column is a coin. The buttons are the same, so the sum is the same. If there were at most two rows, then each column has at most two buttons, and only ones and twos are left.

It works in the other direction too. Lay a payment of ones and twos on the tray and read it by columns: then there are at most two coins. And whoever reads by columns twice has the first payment again. So each payment on one side belongs to exactly one on the other side. The payments that use only ones and twos are in the table, and there are $4$.

![Figure 3. Above: the payments with at most two coins. Below: the same trays, read by columns. Now no coin is larger than 2.](figs/03-en.svg)

## The two notes

Now for the notes. Under grandfather's note only the lines of the coins $1,3,5,7,\dots$ are multiplied. Under grandmother's note a coin $k$ lies on the table once or not at all. Its line is $1+x^k$, and all these lines are multiplied. Alice wrote out the payments of $6$ pence for both.

![Figure 4. The payments of 6 pence under the two notes.](figs/04-en.svg)

Four and four. For the other small bills she counted too.

| Bill in pence | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Only odd coins | 1 | 1 | 2 | 2 | 3 | 4 | 5 | 6 |
| No coin twice | 1 | 1 | 2 | 2 | 3 | 4 | 5 | 6 |

Oliver suspected that the grandparents had talked to each other. But since Wednesday he no longer took eight cards for a reason. Is it so for all bills?

Look at one bracket. $(1+x^k)(1-x^k)=1-x^{2k}$, since the two middle terms cancel. So

$$1+x^k=\frac{1-x^{2k}}{1-x^k}.$$

Write this for the coins $1$ to $6$ under each other, and multiply. Above stand the brackets with $2,4,6,8,10,12$. Below stand the brackets with $1,2,3,4,5,6$. The brackets with $2$, $4$ and $6$ stand above and below, and they cancel:

$$(1+x)(1+x^2)\cdots(1+x^6)=\frac{(1-x^8)(1-x^{10})(1-x^{12})}{(1-x)(1-x^3)(1-x^5)}.$$

![Figure 5. The brackets with a red cross stand above and below, and they cancel. Below, only odd ones are left.](figs/05-en.svg)

If one divides $1$ by the part below, one gets grandfather's line for the coins $1,3,5$. The part above is $1$ and then nothing until peg $8$, so multiplying by it changes no card before peg $8$. For a bill of at most $6$ pence no coin above $6$ is needed. So for each of these bills both notes allow the same number of ways.

For a larger bill $n$ one takes the coins $1$ to $n$ in place of $1$ to $6$. Each even bracket below also stands above, and the two cancel. This uses up all the even numbers to $n$. So a bracket that is left above has a power of $x$ greater than $n$, and it changes nothing on the pegs from $0$ to $n$. Therefore **for each bill the two notes allow the same number of ways**.

## The little oven

The soap maker was not content. He could see that there are four payments on each side, but which one belongs to which? The brackets do not say.

The laundress opened the oven in which she heats her irons. If two equal coins lie side by side, she said, melt them into one. Two threes give a six, and two sixes would give a twelve. The value stays the same and the number of coins gets smaller, so this comes to an end. It ends when no two coins are equal, and then grandmother is content.

She showed it with $15$ pence in odd coins: $5+3+3+1+1+1+1$. The two threes became a $6$. The four ones became two twos, and the twos became a $4$. The $5$ was alone and stayed cold. In the end $6+5+4$ lay on the plate.

![Figure 6. Equal coins melt in pairs until all are different. The coins from the oven are orange. The saw cuts them in halves until all are odd.](figs/06-en.svg)

The way back uses the saw. Cut each even coin into two halves, and cut again until all pieces are odd. The $6$ gives two threes, the $4$ gives four ones, and we have the old payment. That is no luck. Ones become only ones, twos, fours, eights and so on, and threes become only threes, sixes, twelves. Nothing gets mixed. How the ones end is certain too, whatever pairs you choose first. If their number is odd, exactly one $1$ is left over, and if it is even, none is. After that the same holds for the twos, and so on. So sawing and melting undo each other, and each payment of grandfather has exactly one partner at grandmother's.

::: {.verse}
**The Little Oven**

| Two threes went in to melt as one.
|     A six came out, still red.
| Four ones made twos, and when that's done
|     The twos make four instead.
|
| The five had no one like itself.
|     It stayed as cold as stone.
| Now count the coins upon the shelf:
|     Each value stands alone.
:::

## The road so far

![Figure 7. From one coin to two notes.](figs/07-en.svg)

The soap maker received his $6$ pence as one single coin, and he blew on it before he put it into the good pocket. Oliver wrote a third note and laid it on the other two:

::: {.verse}
**Two Notes**

| One note says: take the odd alone,
|     As many as you please.
| One says: take any coin you own,
|     But never two of these.
|
| So different, and yet they tie
|     On each and every bill.
| The brackets cancel. That is why.
|     The oven shows it still.
:::

Two equal coins can change places, and nobody will notice. But on Friday the crew of the ferry was to bring its shirts, and each of them has a name sewn into the collar. What becomes of the line when no two things on it are alike?

## The mathematical secret

> **Partition of a number:** a way to write $n$ as a sum of positive whole numbers, where the order does not matter. $p(n)$ is the number of partitions of $n$, and $p(0)=1$. The numbers begin $1,1,2,3,5,7,11,15,22,30,42$.
>
> **Euler's product:** $\displaystyle\sum_{n\ge0}p(n)\,x^n=\frac1{(1-x)(1-x^2)(1-x^3)\cdots}$. The factor $\dfrac1{1-x^k}$ stands for the parts equal to $k$. The card on peg $n$ no longer changes after the factor with $k=n$.
>
> **Different parts:** if each part may come at most once, the factor for $k$ is $1+x^k$.
>
> **Odd and different:** for each $n$ there are as many partitions of $n$ into odd parts as into different parts.
>
> **Rows and columns:** for each $n$ and $m$ there are as many partitions of $n$ into at most $m$ parts as into parts that are at most $m$.

The parts are the coins of the story. To read a factor, open it as a line: $\frac1{1-x^3}=1+x^3+x^6+\cdots$ says "no three, one three, two threes, and so on".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Partition of $n$ | A payment, the order does not count | Say what is counted |
| $\frac1{1-x^k}$ | Any number of coins $k$ | Build the line coin by coin |
| Table | The card above plus the card $k$ pegs to the left | Calculate $p(n)$ quickly |
| Endless product | Coin $7$ is too large for a bill of $6$ | Know why nothing goes wrong |
| $1+x^k=\frac{1-x^{2k}}{1-x^k}$ | Brackets above and below cancel | Show that two counts are equal |
| Melt and saw | The little oven | Show who belongs to whom |
| Tray | Rows read as columns | Change the number of coins into the largest coin |

## Think about it

1. Write down the five payments of $7$ pence with odd coins and the five with no coin twice.
2. What comes out of the oven for $3+3+3+1+1$, and what comes from the saw for $12+5$?
3. A country has only coins of $1$, $5$ and $10$. Which factors has the line of its payments, and in how many ways can one pay $10$ there?

::: {.answers}
**Answers.** 1. Odd: $7$, $5+1+1$, $3+3+1$, $3+1+1+1+1$ and seven ones. No coin twice: $7$, $6+1$, $5+2$, $4+3$, $4+2+1$. 2. Two threes make a $6$ and one three is left, and the ones make a $2$: $6+3+2$. The saw cuts $12$ into four threes, and the $5$ stays: $5+3+3+3+3$. 3. The line is $\frac1{(1-x)(1-x^5)(1-x^{10})}$. For $10$ there are four ways: $10$, $5+5$, $5$ with five ones, and ten ones.
:::

## History notes

**Euler on unequal parts.** Leonhard Euler gave the partitions of numbers a chapter of their own in his *Introduction to the Analysis of the Infinite*. There he multiplies the brackets $1+x$, $1+x^2$, $1+x^3$ and so on, and he shows that a number has as many partitions into unequal parts as into odd ones. In the same chapter he asks which weights a merchant needs. With one weight each of $1$, $2$, $4$, $8$ and so on, one can weigh every whole number, and in one way only.

**A long table.** Percy MacMahon published the numbers of partitions of the first $200$ whole numbers. The table was used. Srinivasa Ramanujan looked at its numbers and guessed new properties of $p(n)$, and he proved some of them. Together with Godfrey Hardy he also found a formula that gives $p(n)$ nearly.

*Source: L. Euler, "Introductio in analysin infinitorum", vol. 1, Chapter 16, translated by Ian Bruce. J. J. O'Connor and E. F. Robertson, "Percy Alexander MacMahon" and "Srinivasa Aiyangar Ramanujan", MacTutor History of Mathematics.*
