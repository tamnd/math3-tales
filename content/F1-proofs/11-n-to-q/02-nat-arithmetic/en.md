---
title: Three Plus Two, with Reasons
form: 2
quote: "I went two doors from three and three doors from two, and both times I met the same dog."
by: "The postman of the new street"
---

Oliver had three nails in his left pocket and two in his right pocket, and on Tuesday morning he paid them into the store of the clerk of the works. He wrote $3+2$ on the slip. She took the nails and gave the slip back. The 3 was in order, and so was the 2, because both had been built on Monday from an empty box. But between them stood a little cross which nobody had delivered.

So on this plain there were numbers and no sums. All that they had was the street of Monday: a first house, house $0$, and an arrow from each house to the next one. Three rules came with it. No two houses share a next house, house $0$ is not the next house of any house, and there are no houses but those that one reaches from $0$ step by step.

Oliver put his hands into his empty pockets. What must one say to a street, so that it can add?

## Plus in two lines

Alice wrote $s(3)$ for the next house after house $3$. The letter $s$ is short for "successor", and $s(3)=4$. Then she remembered the bread of Monday. An endless street had been fed with two lines, one for house $0$ and one for "the next house". Perhaps plus could be had in the same way. To add $2$ to $3$ is to start at house $3$ and to go two steps. So she needed one line for no step at all, and one line for one step more:

$$\begin{aligned}m+0&=m\\ m+s(n)&=s(m+n)\end{aligned}$$

The first line says: who goes no step stays where he is. The second line says: to go one step more than $n$ steps, go the $n$ steps, and then one more. Here is what the two lines make of Oliver's slip, and of the same slip read backwards.

| Three plus two | Two plus three |
|---|---|
| $3+0=3$ | $2+0=2$ |
| $3+1=s(3+0)=s(3)=4$ | $2+1=s(2+0)=s(2)=3$ |
| $3+2=s(3+1)=s(4)=5$ | $2+2=s(2+1)=s(3)=4$ |
| | $2+3=s(2+2)=s(4)=5$ |

![Figure 1. The two walks. They start at different houses, they have different lengths, and they end at the same door.](figs/01-en.svg)

There was the $5$, and each step of it had a reason. In the same way the two lines fill a whole table of sums. The first column is given by the first line, and each other cell is the next number after the cell on its left.

![Figure 2. The table of sums. The column under 0 comes from the first line. Each arrow is one use of the second line.](figs/02-en.svg)

## Oliver has checked it

Oliver was pleased that $3+2$ and $2+3$ gave the same. He had known it since he was four years old, and now he had checked it. He looked at the table and checked nine more pairs. For him the matter was settled: in a sum the order does not count.

The clerk of the works asked him where he had read that. The two walks in Figure 1 are different walks. One starts at $3$ and has two steps, the other starts at $2$ and has three. The table shows that they meet for a few pairs. It is silent about $58+71$, and there are pairs that nobody will ever try.

Professor Abel had listened from an upturned bucket. He said nothing against it. He only asked Alice to change one word in the second line: *for one step more, go **two** doors on.* She wrote a small circle for this new sum:

$$\begin{aligned}m\circ0&=m\\ m\circ s(n)&=s(s(m\circ n))\end{aligned}$$

These two lines are as good as the old ones. Like the two lines for the bread, they give each pair of numbers one result, and that was the thing which we took on trust in 11.1. And now look at the slip of Oliver.

![Figure 3. The rule with double steps. From house 3 two double steps lead to 7, and from house 2 three double steps lead to 8.](figs/03-en.svg)

| | With plus | With $\circ$ |
|---|---:|---:|
| 3, then 2 | $3+2=5$ | $3\circ2=3+2+2=7$ |
| 2, then 3 | $2+3=5$ | $2\circ3=2+2+2+2=8$ |

So a sum that is made of two lines may well care about the order. If plus does not care, there must be a reason for it, and the reason must be in its own two lines.

## Three chains of lamps

They looked for the reason with the lamps of Chapter 7. To show something for all numbers $n$, one shows it for $0$, and one shows that each number hands it on to the next one. So there is one lamp for each $n$, and together they make a chain. Three chains were needed, one after the other.

**The first chain: $0+n=n$.** This looks like the first line of plus, but that line has the $0$ on the right: no steps, so one stays. Here the $0$ is on the left: one starts at the very first house and goes $n$ steps. For $n=0$ it holds, since $0+0=0$ by the first line. And if $0+4=4$, then $0+5=s(0+4)=s(4)=5$. The same words work for each $n$: if $0+n=n$, then

$$0+s(n)=s(0+n)=s(n).$$

![Figure 4. The chain of lamps for 0 + n = n. The first lamp burns because of the first line, and each lamp lights the next one because of the second line.](figs/04-en.svg)

**The second chain: $s(m)+n=s(m+n)$.** If one starts one house further on, one arrives one house further on. Compare two rows of the table of sums:

| $n$ | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| $3+n$ | 3 | 4 | 5 | 6 |
| $4+n$ | 4 | 5 | 6 | 7 |

At $n=0$ the lower row is one ahead, because it starts one house further on. With each step both rows go one house on, so the lower row stays one ahead. In signs: suppose that the lamp of $n$ burns, so that $s(m)+n=s(m+n)$. Then

$$s(m)+s(n)=s(s(m)+n)=s(s(m+n))=s(m+s(n)).$$

The first and the last step are the second line of plus, and the middle step is the lamp of $n$. For $m=3$ and $n=2$ this is $4+3=s(4+2)=s(6)=s(3+3)$. So the lamp of $s(n)$ burns too.

**The third chain: $m+n=n+m$.** Take $m=3$ first. For $n=0$ the claim is $3+0=0+3$. The left side is $3$ by the first line of plus, and the right side is $3$ by the first chain. Now suppose that the lamp of $n$ burns, so that $3+n=n+3$. Then

$$3+s(n)=s(3+n)=s(n+3)=s(n)+3.$$

The first step is the second line of plus. The middle step is the lamp of $n$. The last step is the second chain, read from right to left. So the lamp of $s(n)$ burns too. Nothing here needs the number $3$, and the same lines work for each $m$.

And the double steps? There the first chain breaks at once: $0\circ0=0$, but by the new second line $0\circ1=s(s(0\circ0))=s(s(0))=2$, and not $1$. So this proof is no proof for $\circ$, as it should be.

## What the swap is good for

The postman of the new street had to calculate $2+97$. Oliver offered to walk it. He started at house $2$, and Alice waited a moment, looked at the slip, turned it round, and started at house $97$.

::: {.verse}
**Two Ways to Ninety-Nine**

| He started out from number two
|     To walk the ninety-seven.
| He counted doors, as walkers do,
|     And sat down at eleven.
|
| She turned the slip and read it so:
|     From ninety-seven, two.
| He still had eighty-eight to go
|     When she called out, "I'm through!"
|
| Each sum may start at either door:
|     The proof says that they meet.
| Start at the door whose plate shows more,
|     And you will spare your feet.
:::

Every child who counts on from the larger number uses the third chain. It is allowed because it has been proved for all pairs, also for $2$ and $97$.

In the afternoon the clerk of the works got two more things for her store, and both were made of plus. **Times** has two lines again: $m\cdot0=0$, and $m\cdot s(n)=m\cdot n+m$. So $2\cdot3$ is three walks of two steps, one behind the other, from house $0$.

![Figure 5. Two times three: three walks of two steps each, from house 0. The numbers under the street are 2 times 1, 2 times 2 and 2 times 3.](figs/05-en.svg)

And **is at most** needs no lines at all. We say $m\le n$ if some walk leads from $m$ to $n$, that is, if $n=m+k$ for some number $k$. So $3\le5$, because $5=3+2$. And $3\le3$, because the walk may have no steps. That times does not care about the order either can be proved with lamps as well. The handbook does it in Section 11.2, and here we take it on trust.

## The road so far

![Figure 6. What lies on what. The swap lies on the first and the second chain, and they lie on the two lines of plus.](figs/06-en.svg)

Oliver got his slip back with a stamp on it. He was still thinking of the walks. Forward one could go from each house as far as one wanted. He stood at house $2$ and tried to go five steps back, and after two steps he stood at house $0$ with one foot in the air.

Behind him the cat Euclid was sitting in front of the fish shop. He had two fish in his dish. On the door hung a slip which said that he owed five. Which house number has a cat like that?

## The mathematical secret

> In a Peano system, plus and times are defined by recursion. For all $m$ and $n$ in $\mathbb N$:
>
> $m+0=m$ and $m+s(n)=s(m+n)$,
>
> $m\cdot0=0$ and $m\cdot s(n)=m\cdot n+m$.
>
> **Lemma.** $0+n=n$ and $s(m)+n=s(m+n)$.
>
> **Theorem.** $m+n=n+m$.
>
> **Order.** $m\le n$ means that $n=m+k$ for some $k$ in $\mathbb N$.
>
> **Cancelling.** If $k+m=k+n$, then $m=n$.

How to read the signs: in a definition by recursion the first line speaks about $0$ and the second about "the next one". With $n=0$ the second line gives $m+1=s(m+0)=s(m)$, so "the next one" and "plus one" are the same from now on.

Cancelling has a chain of its own, with one lamp for each $k$. For $k=0$ it says that $m=n$ if $0+m=0+n$, and this follows from the first chain. From $k$ to $s(k)$, the second chain turns $s(k)+m=s(k)+n$ into $s(k+m)=s(k+n)$. No two houses share a next house, so $k+m=k+n$, and the lamp of $k$ says $m=n$. We need this in tale 11.3.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Plus in two lines | A walk from house $m$ with $n$ steps | Build sums from "next" |
| The table of sums | Each cell is the next after its left neighbour | Fill the sums one by one |
| The double steps | 7 at one end and 8 at the other | See that a sum may care about the order |
| Zero on the left | A walk from the first house | The first chain of the proof |
| The swap | Two walks, one door | Choose the shorter walk |
| Times and "at most" | Walks one behind the other | Build more without new material |

## Think about it

1. Show from the two lines alone that $2+2=4$. How often do you use each line?
2. A new rule has the lines $m\star0=0$ and $m\star s(n)=s(m\star n)$. What are $3\star2$ and $2\star3$?
3. You want to show with the lamps that $0\cdot n=0$ for all $n$. What is the case $n=0$, and what does the step say?

::: {.answers}
**Answers.** 1. $2+2=s(2+1)$, $2+1=s(2+0)$ and $2+0=2$. So $2+2=s(s(2))=s(3)=4$. The second line is used twice and the first line once. 2. The result is always the second number, since the walk starts at $0$ and has $n$ steps. So $3\star2=2$ and $2\star3=3$, and this rule does care about the order. 3. The case $n=0$ is $0\cdot0=0$, the first line of times. The step says: if $0\cdot n=0$, then $0\cdot s(n)=0\cdot n+0=0+0=0$.
:::

## History notes

**A book without two times two.** In 1930 Edmund Landau published *Grundlagen der Analysis*, a book that builds the numbers from Peano's rules in 301 numbered theorems. In his preface he says that the multiplication table does not occur in it, not even $2\cdot2=4$, but he recommends this as an exercise. He also tells of an accident with plus. His assistant Grandjot gave the lectures from Landau's notes and brought them back with an objection: the sum $x+y$ had not been defined properly. Grandjot was right. That one may define a sum by two lines needs a proof of its own. Dr Kalmár in Szeged supplied a short one at the last minute.

*Source: E. Landau, prefaces to "Foundations of Analysis" (1930, English edition 1951), MacTutor History of Mathematics, University of St Andrews.*
