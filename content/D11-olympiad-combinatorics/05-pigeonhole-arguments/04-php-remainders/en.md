---
title: Take Three of Them
form: 2
quote: "I had the right three tickets all along. They were only standing among the others."
by: "A gentleman, at last in his coat"
---

At Jorlisk's counter one pays with three tickets, or one goes home without a coat. The cloakroom belongs to three sisters. Each of them wants to see a ticket with her own eyes, so there must be three. And each wants to have as much as the other two, to the last penny. An old ticket is worth as many pennies as its number says. So the three numbers together must be divisible by $3$. If a single penny is left over, the sisters do not speak to each other for a week, and then Jorlisk has to carry their messages up and down the stairs.

A gentleman stood before the counter with five tickets: $25$, $47$, $64$, $82$ and $104$. He had tried three of them, and the sum left a penny over. He had changed one of the three for another ticket, and two pennies were left. He said that it could not be done with his tickets. Jorlisk answered, without looking up from the coat that she was brushing, that it can be done with any five tickets in the world.

![Figure 1. The five tickets and the rule. One must take exactly three, and their sum must be divisible by 3.](figs/01-en.svg)

Is that true? Think of five whole numbers yourself, perhaps the ages of five people or the numbers of five houses. Equal numbers are allowed. Can you find three of them whose sum is divisible by $3$?

## Oliver adds

Oliver wanted to help the gentleman and went through all choices. For the first ticket there are $5$ possibilities, for the second $4$, for the third $3$. That makes $60$, but each set of three tickets comes up in $3\cdot2\cdot1=6$ orders. So there are $\frac{60}{6}=10$ choices of three.

| Three tickets | Sum | Left over |
|---|---|---|
| 25, 47, 64 | 136 | 1 |
| 25, 47, 82 | 154 | 1 |
| 25, 47, 104 | 176 | 2 |
| 25, 64, 82 | 171 | 0 |
| 25, 64, 104 | 193 | 1 |
| 25, 82, 104 | 211 | 1 |
| 47, 64, 82 | 193 | 1 |
| 47, 64, 104 | 215 | 2 |
| 47, 82, 104 | 233 | 2 |
| 64, 82, 104 | 250 | 1 |

The fourth choice fits: $25+64+82=171=3\cdot57$. The gentleman got his coat, and behind him stood a queue. Each guest had five other tickets. For ten guests that would be a hundred sums, and Oliver asked for the rest of the day.

Meanwhile he looked for boxes. The things are the ten choices, he thought, and the boxes are what is left over: $0$, $1$ or $2$. Ten things in three boxes, so one box has at least four. That is true, and it is no help. For nothing says which box it is. Here it was the box with $1$, and it held six choices. Oliver needs something in the box with $0$. With these boxes the pigeonhole principle only says that some box has at least four, and it does not say which.

![Figure 2. The ten choices of three, sorted by what is left over. The fullest box is the wrong one.](figs/02-en.svg)

## What is left of a number

Alice cut the numbers up into threes. $25$ is $8$ threes, and $1$ is left. $64$ is $21$ threes, and $1$ is left. $82$ is $27$ threes, and $1$ is left. The threes make no trouble for the sisters: each takes her third of them. Only the rest has to be settled, and here it is $1+1+1=3$, one more three.

![Figure 3. Three tickets cut into threes. What is left over makes one more three.](figs/03-en.svg)

What is left when one divides by $3$ is called the **remainder**. It can only be $0$, $1$ or $2$, for from $3$ on one could take away another three. And when one adds numbers, it is enough to add the remainders: the sum is divisible by $3$ exactly when the sum of the remainders is. So Alice no longer needs to know the numbers. A ticket is as good as its remainder, and $104$ must bear it that it counts here as a $2$.

Now the boxes lie before us, and there are three of them. Alice took three saucers from the shelf, wrote $0$, $1$ and $2$ on their edges, and laid each ticket in the saucer of its remainder. The things are the tickets and no longer the choices.

![Figure 4. The tickets of the gentleman in the three saucers. The saucer 0 is empty, and the saucer 1 holds three.](figs/04-en.svg)

In the saucer $1$ lie three tickets, and these are the three that Oliver found. That is the first good kind: **three tickets from one saucer**. With the remainders $0,0,0$ the sum is $0$, with $1,1,1$ it is $3$, with $2,2,2$ it is $6$. All of these are divisible by $3$.

The next in the queue was a lady with $16$, $30$, $47$, $59$ and $82$. Alice laid them in the saucers. One lay in $0$, two in $1$ and two in $2$. Nowhere were there three. But there is a second good kind: **one ticket from each saucer**. The remainders are then $0+1+2=3$. Alice took $30$, $16$ and $47$ and had $93=3\cdot31$.

![Figure 5. The tickets of the lady. No saucer has three, but none is empty, so one takes one from each.](figs/05-en.svg)

## Two doors, and everybody goes through one

Must one of the two kinds always come? Alice asked the saucers only one question: is one of you empty?

If one is empty, then all five tickets lie in two saucers. If each of these had at most two, there would be at most four. So one has at least three, and there is the first kind. If no saucer is empty, one takes one ticket from each, and there is the second kind.

![Figure 6. One question, two answers, and each answer leads to three good tickets.](figs/06-en.svg)

There is no third possibility, for a saucer is empty or it is not. So it works with any five tickets in the world, and Jorlisk was right. The pigeonhole principle was needed behind one door only. Behind the other door one has something in every box, and that is good too.

And this time one even knows which tickets to take. One does not have to go through ten sums; one look at the saucers is enough. The queue was gone before Oliver had sharpened his pencil.

::: {.verse}
**Three Saucers**

| Five tickets and three saucers here.
|     Is one left bare? The rest is clear:
| Two saucers hold the five, and so
|     One holds three tickets. Take and go.
|
| Is none left bare? Then take just one
|     From every saucer, and you're done.
| The rests are nought and one and two:
|     Together three, and three will do.
:::

## Four are too few

A boy came with four tickets, $30$, $51$, $64$ and $82$. Two lie in the saucer $0$ and two in the saucer $1$. The saucer $2$ is empty, and nowhere are there three. Four tickets have only four choices of three, for one leaves out one ticket each time. The sums are $145$, $163$, $176$ and $197$, and none of them is divisible by $3$. Jorlisk gave him his coat all the same and told the sisters nothing.

![Figure 7. Four tickets with the remainders 0, 0, 1, 1. An empty saucer and no saucer with three: here nothing is promised.](figs/07-en.svg)

So five is the smallest number that is always enough. And with other divisors? For the divisor $2$ one takes two tickets and wants an even sum. Here three tickets are enough:

**Among any three whole numbers there are two with an even sum.**

For two of the three are both even or both odd. So the $2$ needs three tickets and the $3$ needs five. One may guess that the $4$ needs seven.

With four saucers the two kinds are no longer enough, for $0+1+2+3=6$ is not divisible by $4$. But one can use the small sentence about three numbers again and again. Lay seven tickets in a row, such as $5$, $8$, $11$, $14$, $17$, $26$, $33$. Among the first three there are two with an even sum: $5+11=16$. This pair leaves the row, and $8$, $14$, $17$, $26$, $33$ stay. Among the first three of these there is again such a pair, $8+14=22$. It leaves the row too. Now $17$, $26$, $33$ stay, and they give $17+33=50$. Now one has three pairs, and their halves are $8$, $11$ and $25$. Among three numbers there are two with an even sum: $11+25=36$. So the two pairs together make $22+50=2\cdot36=72$, and that is divisible by $4$. Nothing in this depends on the seven numbers that we took.

![Figure 8. Seven tickets, three pairs with an even sum, and then two of the three halves. In the end four tickets have the sum 72 = 4 · 18.](figs/08-en.svg)

| One takes | Tickets that are enough | Tickets that fail, by remainders |
|---|---|---|
| 2, divisible by 2 | 3 | 0, 1 |
| 3, divisible by 3 | 5 | 0, 0, 1, 1 |
| 4, divisible by 4 | 7 | 0, 0, 0, 1, 1, 1 |
| 5, divisible by 5 | 9 | 0, 0, 0, 0, 1, 1, 1, 1 |

The last column works for each $n$. Take $n-1$ tickets with the remainder $0$ and $n-1$ with the remainder $1$. Whoever takes $n$ of them has at least one $1$, because there are not enough zeros, and at most $n-1$ ones. So the sum of the remainders lies between $1$ and $n-1$ and is not divisible by $n$. The middle column is $2n-1$, and it too is right for each $n$. We have seen the reason for $2$, $3$ and $4$. For all other numbers you have to take it on trust here; the paper in the history note has a proof.

Where a puzzle has a **sum and a divisor**, think of these boxes. If one only asks what is divisible, numbers may be replaced by their remainders, and there are never more kinds than the divisor says.

## The road so far

![Figure 9. From ten sums to one question.](figs/09-en.svg)

When the last coat was gone, Oliver put the saucers back on the shelf. Alice was still thinking about the seven tickets. There the same small sentence had been used three times and then once more on what it had left. In the cellar, said Jorlisk, she had three crates of the same kind. One goes from the first to the second and from the second to the third, and at the end one is standing in front of the first one again. May one use boxes that one has already used?

## The mathematical secret

> **Remainder.** Each whole number is a multiple of $n$ plus a remainder from $0$ to $n-1$. Two numbers with the same remainder are called **congruent modulo** $n$. In sums one may replace numbers by their remainders if only divisibility by $n$ matters.
>
> **Five tickets.** Among any five whole numbers there are three whose sum is divisible by $3$.
>
> **Why.** If a remainder is missing, three of the five have the same remainder $r$, and $r+r+r=3r$. If none is missing, one takes one of each, and $0+1+2=3$.
>
> **The general theorem** (proved here only for $n=2$, $3$ and $4$). Among any $2n-1$ whole numbers there are $n$ whose sum is divisible by $n$. With $2n-2$ numbers it can fail.

How to read the signs: $n$ is the divisor and at the same time the number of tickets that one takes. The letter $r$ is one of the remainders. For $n=3$ one gets $2n-1=5$ and $2n-2=4$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Remainders as boxes | Three saucers with 0, 1, 2 | Make few kinds out of endlessly many numbers |
| Two good kinds | Three from one, or one from each | Do not give up after the first kind |
| Full or empty | One question to the saucers | Split into two cases that leave nothing out |
| A small sentence, used again | Three pairs out of seven tickets | Get from 2 to 4 |
| The wrong boxes | The fullest box held the sums with 1 | The principle alone does not say which box is full |

## Think about it

1. Why is it allowed to replace $104$ by $2$ when one adds, and would it also be allowed if one asked whether the sum is larger than $200$?
2. What if the sisters had $6$ tickets before them? How many choices of three are there, and do they need all of them?
3. What if one had seven numbers and wanted three whose sum is divisible by $3$, and after that three others with the same property? Does that always work? And with eight?

::: {.answers}
**Answers.** 1. $104$ is $34$ threes and $2$. The threes do not change whether the sum is divisible by $3$. For the question whether the sum is larger than $200$ they matter a great deal, so there one may not leave them out. 2. There are $\frac{6\cdot5\cdot4}{6}=20$ choices. They need none of them: they leave any one ticket aside, and five are enough. 3. With eight it always works: five of them give the first three, then five are left, and these give three more. With seven it can fail. Take the remainders $0,0,0,0,0,1,1$. A good three out of these can only be $0,0,0$. Then $0,0,1,1$ is left, and that has no good three.
:::

## History notes

**Nine numbers and more.** In 1961 Paul Erdős, Abraham Ginzburg and Abraham Ziv of the Technion in Haifa published a short paper with this theorem: from any $2n-1$ whole numbers one can choose $n$ whose sum is a multiple of $n$. They first proved it for prime numbers. Then they showed that it holds for a product if it holds for both factors, just as Alice's two steps with the $2$ give the $4$. They added that N. G. de Bruijn had told them of a similar proof. For $3$ our two good kinds are enough. From the prime number $5$ on, a good choice can also be mixed in other ways, and there the proof has to do more than look for a full saucer or for no empty one.

*Source: P. Erdős, A. Ginzburg, A. Ziv, [Theorem in the additive number theory](https://users.renyi.hu/~p_erdos/1961-25.pdf), Bulletin of the Research Council of Israel 10F, 1961.*

**Four of 1985.** The mathematical olympiad of 1985 asked about $1985$ different whole numbers, none of which has a prime factor greater than $26$. One has to show that four of them have a product that is a fourth power. Here too one does not look at the numbers. One only notes for each of the nine primes up to $26$ whether it occurs an even or an odd number of times. That gives $2^9=512$ boxes. Two numbers from one box have a square as their product. And then, as with the seven tickets, one puts pair after pair aside and uses the same boxes a second time.

*Source: [26th International Mathematical Olympiad, 1985](https://www.imo-official.org/assets/documents/problems/1985/1985_eng.pdf), problem 4.*
