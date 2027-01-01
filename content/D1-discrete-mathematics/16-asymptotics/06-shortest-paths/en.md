---
title: The Shortest Way to Each Island
form: 2
quote: "My soup was on all six islands before the first boat had left."
by: "The cook of the harbour kitchen, with an empty pot"
---

Six islands had ordered soup, and they had ordered it hot. Six rowers stood ready with a pot each, and all of them were to start from the harbour at the same moment. Each of them needed a way of his own, the shortest one to his island, for soup gets cold by the minute and does not care who is to blame.

On the pilot's desk lay the chart, carved into a wooden board. The ways on the water were grooves in it, and beside each groove stood the minutes.

| Way | Minutes | Way | Minutes |
|---|---:|---|---:|
| harbour to A | 7 | C to D | 3 |
| harbour to B | 3 | C to E | 5 |
| harbour to D | 14 | D to E | 4 |
| A to B | 2 | D to F | 6 |
| A to C | 4 | E to F | 2 |
| B to C | 5 | | |

![Figure 1. The harbour H and the six islands with their ways. Only the lines and the minutes count, not the drawing.](figs/01-en.svg)

"To A you take the way to A," said Oliver. That sounds hard to argue with, and it is wrong. The way straight to A takes 7 minutes, and by B it takes $3+2=5$. In Chapter 10 we counted only bridges. The shortest way was the one with the fewest, and it was enough to go outwards from the start, one bridge at a time. As soon as the ways have lengths, a way with more pieces can be shorter.

One could try all the ways. But we know by now what becomes of work in which one tries everything.

## The soup runs

Oliver wanted to show with the ladle how he meant it, and the largest pot fell over. The soup ran over the edge of the desk, on to the board, into the hole that was the harbour, and from there into all three grooves at once.

Nobody wiped it up, since Alice had cried "Leave it!" and got out her watch. The soup ran in all the grooves at the same speed, one minute of the chart in one second. After 3 seconds it was at B. There it did not stop, of course, but ran on into the grooves from B. After 5 seconds it reached A, and it came from the side of B, while the soup in the long groove from the harbour was still on its way.

![Figure 2. The soup after 5 seconds. It has reached B and A, and in three grooves it is still on its way.](figs/02-en.svg)

An island gets wet for the first time when the soup arrives there by the shortest way, because the soup takes all ways at once. So one needs no more than a list of the moments at which an island gets wet. Can one make this list without soup?

## The nearest open island

One can, and it is enough to think of the moments at which something happens. Alice hung up a board with one number for each island: the best time that is known *so far*. An island is **settled** when its number is final, and otherwise it is open. In each round she did two things.

1. Take the open island with the smallest number and settle it.
2. Look at all ways from it to open islands. If one gets there faster by this way than by the number on the board, write the new number, and beside it the island one comes from.

| Round | Settled | A | B | C | D | E | F |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | harbour, 0 | 7 | 3 | ? | 14 | ? | ? |
| 2 | B, 3 | 5 | | 8 | 14 | ? | ? |
| 3 | A, 5 | | | 8 | 14 | ? | ? |
| 4 | C, 8 | | | | 11 | 13 | ? |
| 5 | D, 11 | | | | | 13 | 17 |
| 6 | E, 13 | | | | | | 15 |
| 7 | F, 15 | | | | | | |

In the second round the 7 of A becomes $3+2=5$. In the third, C could also be reached by A, in $5+4=9$ minutes, but there is already an 8, and so it stays. The number of D begins with 14, the straight way, and sinks to $8+3=11$. F first gets 17 and then 15.

![Figure 3. Four of the seven rounds. Settled islands are blue, open ones grey, and the thick lines show from where one comes. From round 5 to round 6 the number of F sinks from 17 to 15.](figs/03-en.svg)

If one goes back from F along the notes, one finds E, C, B and the harbour. That is the way for the sixth rower, 15 minutes, by way of three islands. This way of working is called **Dijkstra's algorithm**.

## Why the number is final

"Perhaps there is still a shorter way to B," said Oliver after the first round. "We have not even looked at most of the chart."

This is the heart of the matter. Alice had looked at three ways of eleven and called the 3 at B final. How can she know that?

Take any other way from the harbour to B. It must leave the harbour. If it goes to A first, 7 minutes are gone before it has got anywhere else, and if it goes to D first, even 14. The rest of the way may be short, but it cannot give back a minute. So each other way takes at least 7 minutes, and B with its 3 is final.

In a later round it is the same. At the beginning of round 4, the harbour, B and A are settled, and on the board stand C with 8 and D with 14. Take any way to C, however cunning. It starts among the settled places and ends at an open one, so somewhere it comes to an open island for the *first* time. Up to there it has passed settled islands only, and for such ways the board already has the best number. If this first open island is C, the way has at least 8 minutes. If it is D, then 14 are gone already, and to go on from D costs something more or at best nothing. No way to C is below 8.

![Figure 4. Any other way to C crosses the border at a first open island. The number there is not smaller than the one at C.](figs/04-en.svg)

The reason did not need these numbers. The first open island on the way has at least the number of the island that we settle, because we take the smallest. And what comes after it has no negative length.

One thing was used here: that for ways over settled islands the board really has the best number. This is so at the start, and each round takes care of it, since the ways from the new settled island are looked at. But what about a way that passes the new island and then goes back into the settled land? Say C is new, and the way goes from C back to A and only then out. By C it is at A after $8+4=12$ minutes, and A was settled long ago with 5. It is always like this: an older settled island has a number that is not larger than that of the new one, so nothing is gained by coming back to it.

::: {.verse}
**"Perhaps There Is a Shorter Way"**

| Perhaps there is a shorter way.
| It has to leave the settled land,
| And where it leaves, you have to pay
| At least as much as here at hand.
|
| The rest may be one minute more,
| Or nothing, if the crossing's free,
| But minutes that have gone before
| Are not returned to you at sea.
:::

## The ferryman who pays

Where exactly would the reason break? At the place where the rest gives back something. With minutes this does not happen, but with money it can. To A the crossing costs 2 pence, to B 3 pence. And from B to A there is an old ferryman who is so lonely that he gives each passenger 2 pence, but only in this direction.

![Figure 5. Ways that cost pence. The arrow from B to A pays you 2.](figs/05-en.svg)

The method takes the smaller number and settles A with 2. That is wrong, because by B it costs only $3-2=1$. The first open island on this way was B, and up to there the way had cost more than 2, but then came a piece with a length below zero. For such ways there are other methods, and they need more work. If the ferryman paid in both directions, there would not even be a cheapest way, since Oliver would go back and forth until the old man had nothing left.

## Not the map of the cables

In Chapter 11 the islands were joined by the cheapest net of cables, the net that joins everything and has the smallest sum. Such a net is called a **minimum spanning tree**. If one chooses it from the eleven ways here, one gets the ways 2, 2, 3, 3, 4 and 4, together 18. Why not send the soup along the cables?

| Island | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| Shortest way | 5 | 3 | 8 | 11 | 13 | 15 |
| Along the cables | 5 | 3 | 9 | 12 | 16 | 18 |

The settled ways also make a net without a ring, that is, a tree. Its sum is 20, so as a net of cables it would be too dear. But for each single island it gives the shortest way, and the other tree does not.

![Figure 6. Left the ways of the soup, right the cheapest net. They share four lines.](figs/06-en.svg)

## How long it takes

Say there are $n$ places and $m$ ways. In each round one looks for the smallest open number, with at most $n$ looks, and there are $n$ rounds. Each way is looked at no more than twice, once from each end. That is $O(n^2)$, since there are at most $\frac{n(n-1)}2$ ways.

For a road map with a million towns this would be $10^{12}$ steps, mostly to look for the smallest number. Therefore one keeps the open numbers in a **heap**. That is a tree in which each place has at most two below it, and no number is larger than the numbers below it. So the smallest lies on top. If one takes it away or puts in a new one, one has to repair only a single way between top and bottom, and in a heap of a million this has about 20 steps. The work becomes $O((n+m)\log n)$. With three million roads that is about $4\,000\,000\cdot20=80\,000\,000$ steps, up to a fixed factor, and no longer $10^{12}$.

## The road so far

![Figure 7. From the spilled soup to the two trees.](figs/07-en.svg)

::: {.verse}
**Two Trees**

| The man with cables wants the sum
| Of all the lines he buys kept small.
| The cook asks when each pot will come,
| And wants the shortest way for all.
|
| One map, two questions and two trees:
| Four lines in both, the others not.
| The net costs less, but over these
| The last pot will not be so hot.
:::

The cook had to cook again. But now each rower knew his way, and a quarter of an hour after they had left, the last pot stood on the table of F, still hot. In the evening the pilot herself went out. She does not go to one island. She has to go to all of them, to each one once, and then home before dark. With so many shortest ways on the board, can this be difficult?

## The mathematical secret

> In a graph whose lines have lengths that are not negative, the **distance** from a start to a place is the length of the shortest way there.
>
> **Dijkstra's algorithm:** the start has the number 0. In each round
>
> 1. settle the open place $u$ with the smallest number $D(u)$ (places without a number wait),
> 2. for each line from $u$ to an open place $v$ of length $w$: if $v$ has no number yet, or if $D(u)+w<D(v)$, then $D(v)$ becomes $D(u)+w$, and one notes that one comes from $u$.
>
> It ends when no open place has a number.
>
> **Why it is right:** each other way to $u$ has a first open place $y$. Up to there it has at least the length $D(y)\ge D(u)$, and the rest is not negative.
>
> The notes give a **tree of shortest ways**. In general it is not the minimum spanning tree.
>
> For $n$ places and $m$ lines, $O(n^2)$ steps are enough, and with a heap $O((n+m)\log n)$.

How to read the signs: $D(v)$ is the number that stands on the board at the place $v$, and at the end it is the distance. In the table the sign ? means that no way is known yet. A place that never gets a number cannot be reached from the start.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Distance with lengths | The soup in the grooves | More pieces can be shorter |
| Settle the nearest | The board with one number for each island | To find all distances in one go |
| The first open island | The border on the chart | To prove that a number is final |
| Negative length | The ferryman who pays | To know when the method fails |
| Heap | The smallest number on top | For maps with millions of places |

## Think about it

1. A new channel makes the way from B to C only 1 minute long. Which numbers change, and in which order are the islands settled?
2. All ways take 1 minute. In which order does the method settle the islands, and what does this remind you of?
3. Each way becomes 2 minutes longer, because each rower stops for a rest. Do the shortest ways stay the same? Try it with A.

::: {.answers}
**Answers.** 1. B 3, C 4, A 5, D 7, E 9, F 11. All but A and B change, and C is now settled before A. 2. First A, B and D with 1, then C, E and F with 2, in any order among equal numbers. That is the search in Chapter 10, which goes outwards bridge by bridge. 3. No. To A it takes 9 straight and $5+4=9$ by B, so now both are equally good. With 3 minutes more each, the straight way would win. A way with many pieces suffers more.
:::

## History notes

**A program for visitors.** In 1956 a new computer had to be shown to the public, and Edsger Dijkstra was looking for a problem that everybody understands. He took a somewhat reduced road map of the Netherlands and had the machine find the shortest route between two cities. He chose 64 cities, so that 6 bits were enough for the number of a city, since $2^6=64$. The method was printed in 1959, in a short paper, together with a method for the cheapest net.

*Source: MacTutor History of Mathematics, biography of Edsger Wybe Dijkstra.*

**Still something new.** In April 2025, 66 years after that paper, Ran Duan and four others published a method that beats the time of Dijkstra's algorithm on maps with few roads. It needs $O(m\log^{2/3}n)$ steps for $m$ one-way roads. Here $\log^{2/3}n$ is the logarithm to the power $\frac23$, which is less than the logarithm itself for large $n$. Here too no length may be negative. They write that it is the first such result.

*Source: R. Duan, J. Mao, X. Mao, X. Shu, L. Yin, Breaking the Sorting Barrier for Directed Single-Source Shortest Paths, arXiv 2504.17033, 2025.*
