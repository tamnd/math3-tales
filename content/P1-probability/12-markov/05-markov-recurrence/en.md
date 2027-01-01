---
title: Does It Come Back?
form: 2
quote: "I always come home. Only please do not ask me to say when."
by: "A carrier pigeon, about its work"
---

The moth had left the lamp beside the tower door, and now it was at the next one. The small girl stood under the first lamp, held her brother's hand and did not want to go to bed before the moth was back.

On the left the street followed the river out of the town. On the right it ran past the last houses and into the woods. Nobody there had seen its end, on either side.

Alice watched for some minutes and wrote down a supposition. The moth rests at a lamp for the length of a breath. Then it flies to one of the two lamps next to it, to each with the chance $\frac12$, whatever it has done before. Such a walk, with the same chance for each neighbour, is called a **random walk**.

![Figure 1. The moth is one lamp away from home. Will it come back?](figs/01-en.svg)

The brother was sure that it would come back, because it had no reason to go away. Oliver said that it had no reason to come back either. What do you think: is the return certain, or only likely?

## A window at lamp 4

An endless street is hard to think about, so Alice gave it an end. "Suppose there is an open window at lamp 4," she said, "and a moth that gets there flies in and stays."

Our lamp has the number 0, and the moth is at lamp 1. What is the chance that it gets to the window before it comes home? The method is the one from the board with the cake. Each lamp has a number, and after one flight the moth is at one neighbour or at the other, with $\frac12$ each. So the number of a lamp is the mean of the two numbers beside it. At home it is $0$ and at the window it is $1$.

If each number lies in the middle between its neighbours, then all steps from lamp to lamp are equal. Four equal steps lead from $0$ to $1$:

| Lamp | 0 | 1 | 2 | 3 | 4 |
|---|:---:|:---:|:---:|:---:|:---:|
| chance of the window before home | 0 | 1/4 | 1/2 | 3/4 | 1 |

From lamp 1 the chance is $\frac14$. With the window at lamp 10 it is $\frac1{10}$, and with the window at lamp 100 it is $\frac1{100}$.

![Figure 2. Equal steps from 0 to 1. From lamp 1 the window at lamp 4 is reached first with the chance 1/4.](figs/02-en.svg)

Could the moth fly to and fro between home and the window for ever? For the window at lamp 4, three flights in a row towards home are enough from each lamp in between. Such a run has the chance $\frac18$. In each new group of three flights the moth gets this chance again, so it is still between the two after many groups with at most $\frac78\cdot\frac78\cdot\frac78\cdots$, and this goes to $0$. For the window at lamp 100 one takes groups of 99 flights. The chance of such a run is tiny, but it is not $0$, and that is enough.

Now take the window away again. A moth that never comes home must at some time pass lamp 100, apart from a chance of $0$. So it never comes home with a chance of at most $\frac1{100}$. It must also pass lamp 1,000, and so the chance is at most $\frac1{1000}$. It goes on like this. The only number from $0$ upwards that is below all of these is $0$ itself.

The return is certain: its chance is $1$. From the lamp on the other side it is the same in the mirror. A place to which a walk comes back with the chance $1$ is called **recurrent**.

## Certain, but when?

"Then I'll wait here," said the small girl.

Alice was glad that she had asked for the time as well. Let $k$ be the mean number of flights until the moth is at home or at the window. It is $0$ at both ends, and between them it is one flight more than the mean of the two neighbours. For the window at lamp 4 the numbers $3,4,3$ fit, for $3=1+\frac12\cdot0+\frac12\cdot4$ and $4=1+\frac12\cdot3+\frac12\cdot3$. For the window at lamp $N$ the number of lamp $i$ is $i\cdot(N-i)$, and at lamp 1 this makes $N-1$.

Without the window the moth flies at least as long, for a moth that would have stopped at the window now has to go on. So the mean time until it is home is at least $9$, as a window at lamp 10 shows. A window at lamp 100 shows that it is at least $99$, and one at lamp 1,000 that it is at least $999$. It is larger than every number. The moth comes back for certain, and the mean waiting time is infinite!

How can both be true? Alice let the rule run flight after flight, as in tale 12.2, and took out each moth as soon as it was home:

| Flights since it left home | 2 | 10 | 100 | 1,000 | 10,000 |
|---|:---:|:---:|:---:|:---:|:---:|
| chance that it has not been back yet | 0.500 | 0.246 | 0.080 | 0.025 | 0.008 |

The last line does go down to $0$. But from $0.080$ to $0.008$ it takes a hundred times as many flights. Of a thousand moths about 25 have not been back after a thousand flights. These few stay away for so long that they push the mean above every number.

Oliver found all this hard to believe and wanted to test it himself. He took a coin and set out from our lamp, heads towards the river, tails towards the woods, one lamp for each throw. Murloda had promised soup at eight, at the foot of the tower.

![Figure 3. Meanwhile Alice threw a coin 200 times and drew the walk on paper. It is at home seven times, the last time after 134 throws.](figs/03-en.svg)

## Count the visits

The brother wanted to know what happens if the moth may also fly across. In the old town the streets cross each other. Think of an endless net of streets with a lamp at each crossing. At each lamp there are four directions, and each has the chance $\frac14$. There is much more room to get lost.

A window at one lamp is no help here, as the moth can fly round it. Alice needed another test, and she found it by counting visits. Say that the chance of a return is $\frac13$. Let $r$ be the mean number of returns. With $\frac13$ there is a first return, and then everything starts afresh with $r$ more on average. So $r=\frac13(1+r)$, which gives $r=\frac12$. For any other chance $f$ below $1$ it is $r=f(1+r)=f+f\,r$. Take $f\,r$ away on both sides, then $(1-f)\,r=f$, so $r=\frac{f}{1-f}$, a finite number. But if the return is certain, then there is always one more, and the number of returns is infinite.

So it is enough to know the mean number of returns. And that is a sum: one adds the chance to be at home after 1 flight, after 2, after 3, and so on.

On the street, four flights to the left (L) or to the right (R) can go in $2\cdot2\cdot2\cdot2=16$ ways, all with the same chance. The moth is at home again if two of them go left and two right: LLRR, LRLR, LRRL, RLLR, RLRL, RRLL. These are 6 ways, so the chance is $\frac6{16}=\frac38$. For two flights it is $\frac24=\frac12$, and for six it is $\frac{20}{64}=\frac5{16}$. After an odd number the moth is never at home.

The net is easier than it looks, for one can let two coins decide on each flight. Two coins fall in four ways, one for each direction. If one gives out the directions well, the moth is at home exactly when both coins have shown heads as often as tails. (How this is done stands behind the story.) Each coin alone is a moth on a street! And the two coins know nothing of each other, so the chances of the street are multiplied:

$$\tfrac12\cdot\tfrac12=\tfrac14,\qquad\tfrac38\cdot\tfrac38=\tfrac9{64},\qquad\tfrac5{16}\cdot\tfrac5{16}=\tfrac{25}{256}$$

These numbers are never below $\frac14,\frac18,\frac1{12},\frac1{16}$ and so on, as the handbook proves. And the sum $\frac14\left(1+\frac12+\frac13+\frac14+\cdots\right)$ has no bound: $\frac13+\frac14$ is more than $\frac12$, the next four terms together are more than $\frac12$, then the next eight, for ever. So the mean number of returns is infinite, and on the net too the moth comes back for certain.

![Figure 4. Four directions in the net, and six in space.](figs/04-en.svg)

## One direction more

"But it can also fly up," said the small girl. "And down."

So there are six directions, with $\frac16$ each, and a lamp above each lamp and below it. Is the return still certain? Alice worked out the mean number of returns for all three moths:

| Number of flights | 10 | 100 | 1,000 | 10,000 |
|---|:---:|:---:|:---:|:---:|
| street | 1.71 | 7.04 | 24.25 | 78.79 |
| net | 0.62 | 1.32 | 2.05 | 2.78 |
| space | 0.32 | 0.45 | 0.50 | 0.51 |

The first line runs away. The second one gains about $0.7$ each time that there are ten times as many flights. The third one hardly moves any more. A table with an end cannot prove this. But George Pólya proved in 1921 that the sum in space is finite, and the handbook gives a sketch of the reason.

![Figure 5. The mean number of returns. Each mark on the lower line stands for ten times as many flights as the one before. The line of the street leaves the picture after 24 flights.](figs/05-en.svg)

In space the sum comes to rest at about $0.516$. We take this value on trust. From $\frac f{1-f}=0.516$ we get $f\approx0.34$. So about two moths out of three never come back. A place to which the return is not certain is called **transient**.

::: {.verse}
**Three Moths**

| The first one had a street to try,
|     And home, though late, it came.
| The second had a net to fly
|     And came home all the same.
|
| The third could also rise and fall
|     Among the lamps all night.
| Such moths may not come home at all.
|     For them we leave a light.
:::

## The road so far

![Figure 6. Above, the street with a window. Below, the test that also works on the net and in space.](figs/06-en.svg)

At five minutes to eight Oliver came along the street with his hands in his pockets and stopped under our lamp. He held himself to be a proof.

Alice asked about the last four lamps. He admitted that there he had not looked at the coin. The soup had been ready.

::: {.verse}
**Oliver's Coin**

| The coin said left, the coin said right,
|     I went where I was sent.
| The coin knew nothing of the night
|     Nor what the soup had meant.
|
| Four lamps from home I put it back.
|     My nose knew where to go.
| A moth can lose or find the track.
|     With soup you simply know.
:::

When they looked up, a moth was sitting on the first lamp. Nobody could say if it was the same one. The small girl had no doubt, and she let herself be carried to bed.

![Figure 7. The first lamp at eight o'clock.](figs/07-en.svg)

Alice was still thinking of the tiger. It has only five places, and from each it can get to each other one. It is back in the garden after two and a half nights on average, while for the moth there is no such number. For the moth the chance to be at home sinks to $0$ as time goes by. For the tiger the chance of the garden had come to rest near $0.4$. Are there weights for the five places that stay as they are, night after night? Murloda put the pot away and looked at the sky. It would rain tomorrow, she said, and she had forty beans.

## The mathematical secret

> A place $i$ of a chain is **recurrent** if the chain that starts at $i$ comes back to $i$ with the chance $1$. It is **transient** if this chance $f_i$ is less than $1$.
>
> **The test by visits.** The place $i$ is recurrent exactly if
>
> $$\sum_{n=1}^{\infty}P^n(i,i)=\infty.$$
>
> If $i$ is transient, the sum is $\frac{f_i}{1-f_i}$, the mean number of returns.
>
> In a class either all places are recurrent or all are transient. A class that is not closed is transient. A finite closed class is recurrent.
>
> **Pólya's theorem.** The walk that goes to each neighbour with the same chance is recurrent on the street and on the net, and transient in space.
>
> A recurrent place is **positive recurrent** if the mean time until the return is finite, and **null recurrent** if this mean is infinite.

How to read the signs: $P^n(i,i)$ is the chance to be at $i$ again after $n$ steps, though perhaps not for the first time. $f_i$ is the chance of at least one return at any time. The sum adds over all numbers of steps, and $=\infty$ says that it grows above every number.

The sum is the mean number of returns, since means may be added (Chapter 4). In the tale we proved the return on the street. For the net we took one estimate from the handbook, and for space the whole result. The tiger's five places are positive recurrent. The moth on the street is null recurrent. So is the moth on the net, but we have not shown that.

**The two coins for the net.** Heads and heads means east, tails and tails west, heads and tails north, tails and heads south. Write $E,W,N,S$ for the numbers of flights. The first coin is balanced if $E+N=W+S$, the second if $E+S=W+N$. At home we have $E=W$ and $N=S$, so both coins are balanced. If both are balanced, add the two equations: $2E+N+S=2W+N+S$, so $E=W$, and then $N=S$.

**Why a class has one answer for all its places.** Let $i$ and $j$ be in one class. From $i$ the chain can go to $j$, make any way back to $j$ there, and return to $i$. So if the sum is infinite for $j$, it is infinite for $i$ too. If a class is not closed, the chain can leave it and never come back. And if a closed class has only finitely many places, at least one of them must be visited again and again without end, so that one is recurrent, and then all are.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Recurrent | The moth on the street | A return that is certain |
| Transient | The moth that can also fly up and down | A walk that can get lost |
| Give the street an end | An open window at lamp 4 | From lamp 1 the chance is $\frac1N$ |
| Count the visits | $r=\frac f{1-f}$ | Decide without following one walk |
| Infinite mean time | Soup at eight, and the moth still out | A certain return may have no mean time |

## Think about it

1. The window is at lamp 3, and the moth is at lamp 1. How likely is it that it gets to the window before it comes home? How many flights does it need on average until it is at one of the two?
2. Which fields of Oliver's first board are recurrent, and which are transient? The fields are gate, stairs, pond, boat and cake.
3. A cat comes back to a certain chair with the chance $\frac34$, and after each return everything starts afresh. How many returns are there on average?

::: {.answers}
**Answers.** 1. The chance is $\frac13$, for three equal steps lead from $0$ to $1$. The mean is $1\cdot(3-1)=2$ flights. Check: from lamp 1 and from lamp 2 it is $2$, and $2=1+\frac12\cdot0+\frac12\cdot2$. 2. Pond and boat form a finite closed class, and the cake is a closed class alone, so these three are recurrent. Gate and stairs are transient: from the gate the coin may lead into the pond, and from there nobody returns to the gate or to the stairs. 3. From $r=\frac34(1+r)$ we get $\frac14r=\frac34$, so $r=3$.
:::

## History notes

**A question on a net of streets.** George Pólya was born in Budapest and taught in Zürich when he published his theorem in 1921. The article in the Mathematische Annalen has a title that speaks of streets: "Über eine Aufgabe der Wahrscheinlichkeitsrechnung betreffend die Irrfahrt im Straßennetz", a problem of probability about wandering in a network of streets. He showed that the walker gets back to the start with the chance $1$ in one and in two dimensions, but not in three or more.

*Source: MacTutor, "George Pólya". G. Pólya, Mathematische Annalen 84 (1921), 149-160.*

**The number 0.3405.** This is the chance that the moth in space comes back at all, more exactly about $0.340537$. The mean number of its returns is the $0.516$ of the tale. George Watson computed the integral behind both numbers in 1939. For a walk in four dimensions the chance of a return is smaller, about $0.1932$.

*Source: E. W. Weisstein, "Pólya's Random Walk Constants", MathWorld.*
