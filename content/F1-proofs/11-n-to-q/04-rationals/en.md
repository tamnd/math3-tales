---
title: The Half Fare
form: 2
quote: "A ticket for nobody, for no money? I have looked in the book. We never sold one."
by: "The conductor of the new tram"
---

"One coin a ride, children half fare," said the conductor. Oliver held up his coin and asked for the half of it. The conductor looked at the coin, and then at his little punch, which made a neat round hole in tickets and in nothing else.

The street was no help. House $0$ is too small for the half of $1$, and house $1$ is too large, and there is nothing between them. If one doubles $0$, one gets $0$. If one doubles $1$, one gets $2$. And this was Thursday morning, the first run of the first tram, with a queue behind them.

Alice took Oliver by the sleeve and put his coin on the counter, for both of them together. The conductor thought about it, and wrote on the ticket: *1 coin for 2 children.*

Had they found the half after all, without cutting anything?

## One coin for two, three coins for six

Behind them stood the whole village school, six children with three coins. They got a ticket with *3 coins for 6 children*, and at once there was a quarrel. A boy said that $3$ and $6$ are larger than $1$ and $2$, and so the school had paid more.

![Figure 1. Two tickets. One coin belongs to each two children, in both groups.](figs/01-en.svg)

As a group they had. But the board speaks of the fare for one child. Three groups of two children, each with one coin, are six children with three coins. So each child of the school pays just what Oliver and Alice pay. All these tickets have one and the same fare:

| Children | 2 | 4 | 6 | 8 | 10 |
|---|---:|---:|---:|---:|---:|
| Coins | 1 | 2 | 3 | 4 | 5 |

We write $(a,b)$ for the ticket *a coins for b children*. How do we see that two tickets have the same fare, if we cannot divide? On Wednesday they had put two pages on the same debt. Now they put two tickets on the same number of children. Take $(2,5)$ and $(1,2)$, and send ten children. With the first ticket, ten children are two groups of five, and they pay $2\cdot2=4$ coins. With the second they are five groups of two, and they pay $1\cdot5=5$. So the fares are different, and $(2,5)$ is the cheaper one.

For $(a,b)$ and $(c,d)$ one sends $b\cdot d$ children. They pay $a\cdot d$ coins with the first ticket and $b\cdot c$ coins with the second. So the test is this:

> $(a,b)$ and $(c,d)$ have the same fare if $a\cdot d=b\cdot c$.

For our two tickets, $1\cdot6=2\cdot3$. This is the plan of Wednesday once more, with "times" in the place of "plus". And the number is again the whole class, all the tickets with this fare together. We write $\frac12$ for the class of $(1,2)$, and also $\frac36$, since it is the same class. A number that is made in this way is a **rational number**, and most people say **fraction**. As dots on squared paper, the tickets of one fare lie on one ray that starts at the corner.

![Figure 2. Each dot is a ticket, with the children to the right and the coins upwards. The ticket (3, 6) lies 6 steps to the right and 3 steps up. The tickets with the same fare lie on one ray.](figs/02-en.svg)

## The ticket for nobody

Oliver had filled in a ticket of his own: *0 coins for 0 children*. He thought that this was honest, and that it could do no harm.

The conductor tested it against $(1,2)$. He got $0\cdot2=0\cdot1$, so it had the same fare. He tested it against $(1,3)$, and got $0\cdot3=0\cdot1$. The same again. He tested it against the ticket of the driver's aunt, who had paid five coins for one person. The same.

::: {.verse}
**Nought for Nought**

| There was a ticket, nought for nought,
|     For no one, and for free.
| It had the fare, so Oliver thought,
|     Of one for two, or three.
|
| It had the fare of five for one,
|     And one for five as well.
| If that one counts, the fares are done,
|     And nothing's left to tell.
|
| The man looked at it, front and back,
|     And tore it at the door.
| A ticket travels on this track
|     With one child, or with more.
:::

"The same fare" must pass on, or there are no classes. But if $(1,2)$ is the same as $(0,0)$, and $(0,0)$ is the same as $(1,3)$, then $(1,2)$ would have to be the same as $(1,3)$. And $1\cdot3$ is not $2\cdot1$. One bad ticket would glue all fares together into one. In the picture it sits in the corner, where all the rays start.

![Figure 3. The ticket 0 for 0 sits in the corner. Each ray starts there, so it would belong to all fares.](figs/03-en.svg)

And *5 coins for 0 children*? This ticket has the same fare as no good ticket, but it is no fare either. It does not say what one child pays, for however many such groups travel, there is never a child in them. And it brings the bad ticket back. If one adds the fare $(5,0)$ to itself by the good rule that comes below, the result is $(0,0)$. So the lower number of a ticket is never $0$. The upper number may be $0$, because $(0,2)$ is a free ride for two, and that is a fare like others.

## A trip with two trams

The first tram went as far as the pond. A second one went on from there to the station, and it had its own fare: *1 coin for 3 children*. What does a child pay for the whole trip?

Oliver added in the way that lay nearest: $1+1$ coins for $2+3$ children, and so $\frac25$. Alice asked him to put it on the board beside the fare to the pond. Two coins for five is cheaper than one for two, as we have seen. The whole trip would cost less than its first part.

There was something else. The village school had another ticket for the first tram, say $(2,4)$. With this ticket, the way of Oliver gives $2+1$ coins for $4+3$ children.

| Ticket to the pond | Ticket to the station | Oliver's way |
|---|---|---|
| $(1,2)$ | $(1,3)$ | $(2,5)$ |
| $(2,4)$ | $(1,3)$ | $(3,7)$ |

Is $(2,5)$ the same fare as $(3,7)$? We have $2\cdot7=14$ and $5\cdot3=15$, so it is not. The same two fares have given two results. So Oliver's way is not a sum of fares, because it depends on the paper. (It does answer something else: if two children take the one tram and three others take the other one, five children have paid two coins.)

The good way is to send the same children on both trams. Six children pay $3$ coins to the pond, and $2$ coins from there to the station. That is $5$ coins for $6$ children.

$$\frac12+\frac13=\frac{1\cdot3+2\cdot1}{2\cdot3}=\frac56$$

![Figure 4. The same six children ride on both trams. They pay 3 coins and 2 coins.](figs/04-en.svg)

Now show $(2,4)$. Then twelve children travel, and they pay $2\cdot3=6$ and $4\cdot1=4$ coins. That is $(10,12)$, and it is the same fare as $(5,6)$, because $10\cdot6=12\cdot5$. It is so with each other ticket. If a ticket has $k$ times as many coins for $k$ times as many children, then the sum has $k$ times as many coins for $k$ times as many children too. The proof for all pairs is in the secret.

![Figure 5. The results of Oliver's way are at two places, and both lie left of 1/2. The good way lands at one place.](figs/05-en.svg)

## Times, and the ticket turned round

A product answers a question with two prices, one after the other. The fish shop gives $2$ fish for $3$ coins. The tram takes $1$ coin for $2$ children. How many fish is a ride worth? Six children need $3$ coins, and that is $2$ fish. So it is $2$ fish for $6$ children: upper times upper, lower times lower.

$$\frac23\cdot\frac12=\frac{2\cdot1}{3\cdot2}=\frac26$$

And now turn Oliver's ticket round. *2 children for 1 coin* says how many children one coin takes. Again we put the two prices one after the other. One coin takes two children, and these two children need one coin. So each coin comes out as one coin, and the product should be $1$. The rule agrees: $\frac12\cdot\frac21=\frac22=1$. In the same way each fraction $\frac ab$ other than $0$ has a turned ticket $\frac ba$, and their product is $1$. The free ride has none. Turned round, it would have a $0$ below.

The whole numbers have not been lost. Three coins for each child is the fare $\frac31$, and we write $3$ for it. So $\frac21$ is the old $2$, and now the question of the morning has an answer. Twice $\frac12$ is $\frac21\cdot\frac12=\frac22=1$, so $\frac12$ is the half of $1$.

## The ticket in the middle

On the way back Oliver wanted to know which fare comes next after $\frac12$. He proposed $\frac23$, and then he saw that Alice was smiling.

With six children these are $3$ and $4$ coins, and no whole number lies between. But with twelve children they are $6$ and $8$ coins, and $7$ lies between. So $\frac7{12}$ is a fare between the two. This always works. Bring two different fares to the same number of children, and double it. The numbers of coins are then at least two apart, and one more fits between.

![Figure 6. Between 1/2 and 2/3 there is a middle ticket. Between 1/2 and that ticket, which is 14/24 on the lowest line, there is one again.](figs/06-en.svg)

So no fraction is the next one after $\frac12$. There is no smallest one above $0$ either, because the middle between $0$ and that one would be smaller. On the street each house had a next one. Among the fractions none has.

## The road so far

![Figure 7. What lies on what. The fractions lie on pairs of whole numbers and debts, and on a lower number that is not 0.](figs/07-en.svg)

Euclid had ridden along on the roof the whole day, without a ticket. The conductor gave him one at the last stop, *0 coins for 1 cat*, and punched it.

There a man was measuring the ground for the new railway. He would put a sleeper under each fraction, he said, and under nothing else. Oliver looked along the line of pegs. Between any two of them another one was standing, and he could not see a gap. Will a rail lie well on that?

## The mathematical secret

> For pairs of integers with a second number that is not $0$, let $(a,b)\sim(c,d)$ mean $ad=bc$. This is an equivalence relation. The class of $(a,b)$ is the **rational number** $\frac ab$, and the set of all of them is $\mathbb Q$. The operations
>
> $\frac ab+\frac cd=\frac{ad+bc}{bd}$ and $\frac ab\cdot\frac cd=\frac{ac}{bd}$
>
> are well defined. If $\frac ab\ne0$, then $\frac ab\cdot\frac ba=1$.
>
> **Order.** If $b>0$ and $d>0$, then $\frac ab\le\frac cd$ means $ad\le bc$.
>
> **In the middle.** If $x<y$, then $x<\frac{x+y}2<y$.
>
> **Lowest terms.** Each rational number has exactly one pair $(a,b)$ with $b>0$ and $\gcd(a,b)=1$.

How to read the signs: in $ad$ the sign for "times" is left out. $\gcd(a,b)$ is the largest number that divides both, as in Chapter 8. No fare on the tram was below $0$, but the same rules work for pairs of integers, so the numbers of a pair may also be debts: $\frac{-1}2$ and $\frac1{-2}$ are the same fraction, since $(-1)\cdot(-2)=2\cdot1$.

Why is the sum well defined? Let $(a,b)\sim(p,q)$, so $aq=bp$. We compare $(ad+bc)\cdot qd$ and $bd\cdot(pd+qc)$. The first is $aq\cdot d^2+bq\cdot cd$, and the second is $bp\cdot d^2+bq\cdot cd$. They agree, because $aq=bp$. For the other ticket it goes in the same way.

Why does "same fare" pass on? Let $ad=bc$ and $cf=de$. Then $adf=bcf=bde$, so $d\cdot(af-be)=0$. A product of integers is $0$ only if a factor is $0$. Since $d\ne0$, we get $af=be$. Here one sees again what the ticket $(0,0)$ would do. And $(5,0)+(5,0)$ would be $(5\cdot0+0\cdot5,\ 0\cdot0)=(0,0)$.

The lowest terms are taken on trust here. The proof with Chapter 8 is in Section 11.4 of the handbook.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A fraction as a class | 1 for 2, 3 for 6 | Have a half without cutting |
| The cross products | The same number of children | Compare without dividing |
| No $0$ below | The ticket in the corner | Keep the fares apart |
| The good sum | The same six children on both trams | Add fares, and not tickets |
| The turned ticket | 2 children for 1 coin | Solve $2x=1$ |
| The middle ticket | Double the number of children | Know that no fraction is next |

## Think about it

1. Which is cheaper for a child, $3$ coins for $7$ children or $4$ coins for $9$ children?
2. Calculate $\frac12+\frac14$ with the rule. Then calculate it with $(2,4)$ in the place of $(1,2)$. Is the result the same fraction?
3. Find a fraction between $\frac25$ and $\frac37$.

::: {.answers}
**Answers.** 1. Send $63$ children. They pay $3\cdot9=27$ coins or $4\cdot7=28$ coins. So $3$ for $7$ is cheaper. 2. The first way gives $\frac{1\cdot4+2\cdot1}{2\cdot4}=\frac68$. The second way gives $\frac{2\cdot4+4\cdot1}{4\cdot4}=\frac{12}{16}$. It is the same, because $6\cdot16=96=8\cdot12$. Both are $\frac34$. 3. With $70$ children the fares are $28$ and $30$ coins, so $\frac{29}{70}$ lies between them. There are others, for example $\frac5{12}$, since $2\cdot12<5\cdot5$ and $5\cdot7<12\cdot3$.
:::

## History notes

**Loaves for ten men.** About 1650 BC the scribe Ahmes copied a roll of papyrus that was then some 200 years older. Today it is called the Rhind papyrus. It is about six metres long, it has 87 problems, and 81 of them use fractions. In the first six problems, 1, 2, 6, 7, 8 and 9 loaves are divided between 10 men. The scribes had signs for $\frac23$ and for fractions with a $1$ on top. They wrote the others as sums of different fractions of this kind, and for twice $\frac15$ they had $\frac13+\frac1{15}$. The roll contains a table that gives the double of $\frac1n$ for each odd $n$ from 5 to 101.

*Source: J. J. O'Connor and E. F. Robertson, "Egyptian mathematics" and "Mathematics in Egyptian papyri", MacTutor History of Mathematics, University of St Andrews.*
