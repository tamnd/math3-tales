---
title: Boxes That Breed Coins
form: 2
quote: "I put in one coin and got two. Then I put in one coin and got nothing. I blame the second button."
by: "From the notes that hang beside the boxes"
---

Things that nobody has ordered stay on the upper shelf of the workshop for a year. After that Nolbren opens them. On this evening the year was over for a long parcel, and Alice, Oliver and Professor Abel had come to watch. In it were four iron boxes, screwed side by side onto a board.

They are called $A$, $B$, $C$ and $D$, from left to right, and in each lay one brass coin. On the lids were buttons. $A$ and $B$ had a round one and a square one, $C$ had only a round one, and $D$ had none. Alice pressed the round button of $C$. The coin in $C$ was gone, and $D$ now held three. So two had come into $D$ out of nowhere, or at least nobody could say from where.

After half an hour they knew what the buttons do.

| Button | What it does |
|---|---|
| round | One coin of this box is gone for good. Two new coins come into the next box on the right |
| square | One coin of this box is gone for good. The next two boxes on the right exchange their contents |

If a box is empty, its buttons do nothing.

![Figure 1. Four boxes with one coin each. Below: what the round button of A does to this row, and what the square button of B does to another one.](figs/01-en.svg)

The coins are good for nothing, not even on the pier. But a box that makes two coins out of one puts a question into anybody's head. How many coins can one get into the last box, $D$?

Four cups and some dry beans are enough to try it at home. Put one bean in each cup, and write down the largest number that you get in the last one. Oliver wrote his down as well.

## Fifteen

::: {.verse}
**Two Buttons**

| The round one takes one coin away
| And puts two more next door.
| The square one takes one too. You pay,
| And nobody has more.
|
| One coin is gone, two boxes swap
| Whatever they contain.
| Said Oliver, "I think I'll stop
| Before I press again."
:::

So he used the round buttons only. He pressed $A$ once and had $0,3,1,1$. He pressed $B$ three times and had $0,0,7,1$. He pressed $C$ seven times, and there were $15$ coins in $D$ and none anywhere else.

Would another order have given more? He tried $C$ first, and then $B$ first. Each time it was $15$. "I find nothing better," he began, and then he looked at Alice and shut his mouth again.

There is a reason, and it takes the shape of a price list. Let a coin in $D$ be worth $1$. A coin in $C$ can be made into two coins in $D$, so let it be worth $2$. A coin in $B$ is worth $4$, and a coin in $A$ is worth $8$. Each round button takes one coin and gives two that are worth half as much. So the worth of all coins together does not change. At the beginning it is $8+4+2+1=15$, and it stays $15$. In $D$ each coin is worth $1$, so there can never be more than $15$ of them.

![Figure 2. Only round buttons: 15 coins at the end. The worth of a coin is 8, 4, 2 or 1, and the whole worth stays 15.](figs/02-en.svg)

The reason holds for all orders, and the example with $15$ is on the table. Both halves are there. But they are halves for the round buttons only.

## What a swap costs, and what it brings

The square button takes a coin and makes none. Who would press it?

Alice looked at its line in the price list. The swap by $B$ costs one coin in $B$, so $4$. But then the coins of $D$ lie in $C$, and there each is worth $2$ and not $1$. The coins of $C$ lie in $D$ and have lost half their worth. So the swap pays only if it lifts many coins and lowers few: $D$ must hold more than four coins more than $C$.

| Button | The price | What changes in worth |
|---|---:|---|
| round, $A$, $B$ or $C$ | one coin | nothing in all: two coins of half the worth |
| square, $B$ | $4$ | each coin from $D$ gains $1$, each coin from $C$ loses $1$ |
| square, $A$ | $8$ | each coin from $C$ gains $2$, each coin from $B$ loses $2$ |

Take three boxes with $1,3,0$ coins, as a small test. Their coins are worth $4$, $2$ and $1$, so the worth is $4+6=10$. With round buttons one gets $10$ coins into the last box. Now empty the middle box first. This gives $1,0,6$. Then press the square button of the first box. It costs $4$, but six coins move up and gain $1$ each. Now there is $0,6,0$, and the end is $12$ coins.

![Figure 3. Three boxes with 1, 3, 0 coins. With round buttons only, 10 coins come out. With one swap at the right moment, 12.](figs/03-en.svg)

So the swap is a loss that pays, if many coins lie far to the right and few beside it. First let the coins breed, then lift the whole heap one box back, and let it breed again.

## Twenty-eight

With four boxes they now went to work on purpose. The boxes to the right of $A$ hold only one coin each, so a swap by $A$ would bring nothing. Its coin goes to $B$ with the round button, and $B$ has three coins. These three are the workers. One makes coins, and the other two lift.

| What they pressed | $A$ | $B$ | $C$ | $D$ | Worth |
|---|---:|---:|---:|---:|---:|
| start | 1 | 1 | 1 | 1 | 15 |
| $A$ round | 0 | 3 | 1 | 1 | 15 |
| $B$ round | 0 | 2 | 3 | 1 | 15 |
| $C$ round, 3 times | 0 | 2 | 0 | 7 | 15 |
| $B$ square | 0 | 1 | 7 | 0 | 18 |
| $C$ round, 7 times | 0 | 1 | 0 | 14 | 18 |
| $B$ square | 0 | 0 | 14 | 0 | 28 |
| $C$ round, 14 times | 0 | 0 | 0 | 28 | 28 |

![Figure 4. The way to 28. The worth of the coins rises only at the two swaps.](figs/04-en.svg)

Twenty-eight. Is that the largest number? They tried for the rest of the evening and found nothing better, and by now everybody in the workshop knew how much that is worth.

It can be settled here in another way. A program has gone through every position that can come out of $1,1,1,1$ with any buttons in any order. There are $275$ of them, and in none of them does $D$ hold more than $28$ coins. This is a complete answer for these four boxes with these four coins, as long as the program has no mistake. But the list does not tell us why $28$ is the end, and it says nothing about five boxes, or about two coins in the first. Professor Abel wrote the $28$ on the wall of the workshop, and under it, smaller: known from a list.

## A crank on the side

Nolbren had stopped counting long ago. He had noticed something else. "You always do the same piece of work," he said. "Empty the middle box, swap, empty the middle box, swap. I would put a crank on that."

Here is the piece of work alone. Take three boxes in a row, with $3$ coins in the first and nothing in the other two.

| What is done | First | Middle | Last |
|---|---:|---:|---:|
| start | 3 | 0 | 0 |
| first box round | 2 | 2 | 0 |
| middle box round until it is empty | 2 | 0 | 4 |
| first box square | 1 | 4 | 0 |
| middle box round until it is empty | 1 | 0 | 8 |
| first box square | 0 | 8 | 0 |

The first coin starts the work and puts $2$ coins into the middle box. Each further coin pays for one round, and a round doubles the middle number. So after one coin we have $2$, after two coins $4$, and after three coins $2\cdot2\cdot2=2^3=8$. With more coins it goes on in the same way, and after $a$ coins the middle box holds $2^a$.

So Nolbren drew a case around these moves and a crank at its side. He called it the **Small Crank**. It turns $a,0,0$ into $0,2^a,0$. We have looked inside once and know that it works. From now on it is one move, and nobody has to think of what is in it.

![Figure 5. The Small Crank. Left: what happens inside for 3 coins. Right: what one sees from outside.](figs/05-en.svg)

## A crank in the crank

Who can use a button can also use a crank as a button. Take four boxes with $4,0,0,0$ coins, and let the Small Crank stand on the last three.

| What is done | $A$ | $B$ | $C$ | $D$ |
|---|---:|---:|---:|---:|
| start | 4 | 0 | 0 | 0 |
| $A$ round | 3 | 2 | 0 | 0 |
| Small Crank on $B,C,D$ | 3 | 0 | 4 | 0 |
| $A$ square | 2 | 4 | 0 | 0 |
| Small Crank on $B,C,D$ | 2 | 0 | 16 | 0 |
| $A$ square | 1 | 16 | 0 | 0 |
| Small Crank on $B,C,D$ | 1 | 0 | 65,536 | 0 |
| $A$ square | 0 | 65,536 | 0 | 0 |

The rounds look the same as before, only that in the middle of each there is no longer a doubling but a whole Small Crank. It turns $2$ into $2^2=4$, then $4$ into $2^4=16$, and $16$ into $2^{16}=65{,}536$. Put a case around all this, and you have the **Large Crank**. It is a table with a few lines, and it is short only because one line stands for a whole machine.

![Figure 6. The Large Crank. In each round it lets the Small Crank do a complete job.](figs/06-en.svg)

| Coins in the first box | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Small Crank | 2 | 4 | 8 | 16 |
| Large Crank | 2 | 4 | 16 | 65,536 |

If you want to do the last entry by hand, one press each second, it takes $65{,}576$ presses, and you are busy for a little more than $18$ hours. With five coins the Large Crank gives $2^{65{,}536}$ coins. That is a number with $19{,}729$ digits, and there are not so many beans in the world.

Can it go on for ever, then? No. Nothing ever puts a coin into $A$, and each press on $A$ takes one away. So $A$ is pressed only as often as it has coins. Between two presses on $A$, no other button puts a coin into $B$, so $B$ too is pressed only a limited number of times. And between two presses on $A$ or $B$, the same is true for $C$. So there is an end to all pressing, whatever one does.

![Figure 7. The first lines of the table, a case around the whole table, and the case inside the next one. What was proved once is used as one move.](figs/07-en.svg)

Nolbren closed the lids. He had $28$ coins that buy nothing and two drawings of cranks, and he hung the drawings above the bench.

## The road so far

![Figure 8. From single buttons to a machine made of machines.](figs/08-en.svg)

::: {.verse}
**The Case with the Crank**

| A trick of many moves is long
| And hard to keep in mind.
| So look inside, that nothing's wrong,
| Then close the case behind.
|
| Now turn the crank and count it one,
| And build with it some more.
| The second crank is quickly done:
| It has the first in store.
:::

One thing stays on the bench tonight. That $28$ is the largest number, we know only because a program has looked at every position. Can one find out what is best without a list of all cases, even when it is hard to see where the limit comes from?

## The mathematical secret

> **Round buttons only.** Count $8,4,2,1$ for a coin in $A,B,C,D$. This weight never changes, so at most $15$ coins come into $D$ from $(1,1,1,1)$, and $15$ can be reached.
>
> **With swaps.** From $(1,1,1,1)$ one can reach $(0,0,0,28)$. That no position has more than $28$ coins in $D$ was found by going through all $275$ positions.
>
> **Small Crank.** For $a\ge1$: $(a,0,0)\to(0,2^a,0)$. Proof: the first coin gives $(a-1,2,0)$. If $(a-j,2^j,0)$ is reached and $j<a$, empty the middle box to get $(a-j,0,2^{j+1})$, and swap to get $(a-j-1,2^{j+1},0)$.
>
> **Large Crank.** For $a\ge1$: $(a,0,0,0)\to(0,P_a,0,0)$, where $P_1=2$ and $P_{j+1}=2^{P_j}$. The proof is the same, with a Small Crank in each round instead of a doubling.

How to read the signs: $(1,1,1,1)$ is a list of the numbers of coins in the boxes, from left to right. The arrow means "can be turned into". $2^a$ is the product of $a$ twos. $P_a$ is a name for the result of the Large Crank with $a$ coins: $P_1=2$, $P_2=2^2=4$, $P_3=2^4=16$, $P_4=2^{16}=65{,}536$. The letter $j$ counts how many coins have been used.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Worth of a coin | The price list $8,4,2,1$ | Prove that round buttons end with $15$ |
| A loss that pays | One coin gone, a heap lifted | Look at a bad move together with what comes after it |
| Machine with a name | The case with the crank | Use many moves as one |
| A machine in a machine | The Large Crank with the small one inside | Build things that are too long to write down |
| List of all positions | The program with its $275$ positions | Know what is best, but without a reason |

## Think about it

1. Three boxes hold $1,1,1$ coins. How many coins can come into the last box with round buttons only?
2. Write down all positions when the Small Crank is used on $2,0,0$, press by press.
3. In four boxes there are $0,1,2,9$ coins. Does the swap by $B$ raise the worth? And with $0,1,9,2$?

::: {.answers}
**Answers.** 1. $7$, because the coins are worth $4+2+1$, and round buttons do not change this. With swaps one does not get more here either, as one sees by going through the few positions. 2. $(2,0,0)$, $(1,2,0)$, $(1,1,2)$, $(1,0,4)$, $(0,4,0)$. 3. Yes: it costs $4$, nine coins gain $1$ and two lose $1$, so $-4+9-2=3$. With $0,1,9,2$ it is a bad move: $-4+2-9=-11$.
:::

## History notes

**Six boxes and a giant.** At the International Mathematical Olympiad 2010 there were six boxes in a row with one coin each, and the same two moves. The question was whether one can empty the first five boxes and have exactly $2010^{2010^{2010}}$ coins in the last. The answer is yes. In five presses one comes from $(1,1,1,1,1,1)$ to $(0,3,0,0,0,0)$. The Large Crank, used twice, then gives far more coins than are needed, and the square button throws away the ones that are too many: if the next two boxes are empty, the swap changes nothing there, and exactly one coin is gone.

*Source: International Mathematical Olympiad 2010, [Problem 5](https://www.imo-official.org/assets/documents/problems/2010/2010_eng.pdf).*

**Towers have a sign of their own.** Numbers like $2^{2^{2^2}}=65{,}536$ are called power towers. They grow so fast that the usual way of writing soon runs out of paper. In 1976 the computer scientist Donald Knuth published an article in the journal Science about such finite but enormous numbers. In it he used arrows. One arrow means a power, two arrows mean a tower of powers, and three arrows mean that towers are used to build towers. Each arrow is a machine that uses the one before it, as our cranks do.

*Source: E. W. Weisstein, MathWorld, [Knuth Up-Arrow Notation](https://mathworld.wolfram.com/KnuthUp-ArrowNotation.html).*
