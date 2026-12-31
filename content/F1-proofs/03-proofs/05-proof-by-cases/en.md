---
title: The Fork without a Third Road
form: 2
quote: "I always ask for the third choice. It makes them look under the counter."
by: "A customer of the ropemaker"
---

Where the path divides stood a signpost with two arms, EVEN and ODD, and Oliver had brought a folding chair. He had decided to wait for the third road. A person who does not know if $n$ is even or odd, he said, cannot take the even road and cannot take the odd one, so there must be a road for him. The cat sat down beside him, exactly in the middle.

It was about the platform with $n$ rows and $n+1$ planks in each row. The planks come in bundles of two, and no bundle may be opened. So the number $n(n+1)$ must be even, and the slip of paper with $n$ on it had blown into the river.

If $n$ was even, Alice could lay it with her eyes shut. If $n$ was odd, Oliver could do it. But the order did not say which.

::: {.verse}
**The Third Road**

| He sat before the signpost's arms
|     From breakfast until four.
| "There's Even, and there's Odd," he said,
|     "But surely there is more."
|
| A beetle took the left-hand road,
|     That morning, just at nine,
| The cat went right, and both sat down
|     At the same door to dine.
:::

![Figure 1. The two roads part at the sign, and both end at the same door.](figs/01-en.svg)

## Two halves of a bridge

They tried small platforms first, to see what one might hope for.

| Rows $n$ | Planks $n(n+1)$ | Bundles |
|---:|---:|---:|
| 1 | 2 | 1 |
| 2 | 6 | 3 |
| 3 | 12 | 6 |
| 4 | 20 | 10 |
| 5 | 30 | 15 |
| 6 | 42 | 21 |

Never a plank too many. But nobody at the gorge trusted a table with six rows any more. So Alice told how she would do it, and then Oliver told how he would.

**The even road.** Suppose that $n$ is even, $n=2k$. Then the number of rows is even, and one can lay each bundle over two rows. In numbers: $n(n+1)=2k(2k+1)=2\cdot k(2k+1)$, and $k(2k+1)$ is an integer. So $n(n+1)$ is even.

**The odd road.** Suppose that $n$ is odd, $n=2k+1$. Then each row has $n+1=2k+2$ planks. That is an even number, and so each row can be filled with bundles, one row at a time. In numbers: $n(n+1)=(2k+1)(2k+2)=2\cdot(2k+1)(k+1)$. So $n(n+1)$ is even.

![Figure 2. Four rows of five, and five rows of six. On the left the bundles stand across two rows, on the right they lie inside the rows.](figs/02-en.svg)

Oliver was not satisfied. Alice had used that $n$ is even, and nobody had given her that. He had used that $n$ is odd, and nobody had given him that either. So neither of them had proved what was ordered, he said.

But together they have, if one more thing is true: *each integer is even or odd, and there is no third sort.* Then it does no harm if somebody does not know whether his number is even or odd. One of the two roads is his, and whichever it is, it ends at "$n(n+1)$ is even".

This is called **proof by cases**. One divides all possibilities into a few kinds, proves the claim for each kind, and makes sure that the kinds together leave nobody out. Each case gives something that the order did not contain, a small extra "suppose", and that makes the way easy.

The sentence that there is no third sort carries the whole fork. It is easy to believe, and we take it on trust today. The reason comes in Chapter 8, where one divides by $2$ and looks at what can remain: $0$ or $1$, and nothing else.

## Ten cases, and no eleventh

A man came past with a number that he wanted to sell for a square platform: $4\,444\,447$ tiles. Is it a square number? One could look for the root. One can also look only at the last digit.

Write any natural number as tens and ones, $n=10a+b$, where $b$ is one of the ten digits. The theorem of 3.1, with $10a$ in the place of $a$, gives the square:

$$\begin{aligned}n^2&=100a^2+20ab+b^2\\&=10(10a^2+2ab)+b^2.\end{aligned}$$

The first part is a multiple of $10$ and ends in $0$. So the last digit of $n^2$ is the last digit of $b^2$, whatever $a$ is. For $37$ it is the last digit of $49$, and in fact $37^2=1369$. And for $b$ there are only ten cases.

| Last digit of $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| $b^2$ | 0 | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 | 81 |
| Last digit of $n^2$ | 0 | 1 | 4 | 9 | 6 | 5 | 6 | 9 | 4 | 1 |

No square ends in $2$, $3$, $7$ or $8$. The man took his number away again.

Here Oliver protested, and he had good reason. On the first day they had been told that examples carry nothing, and now ten examples carry everything? On the first day the list had no end, and four rows were only its beginning. Here the list has ten places, *and there is no eleventh*. To look at all the cases is no test any more. It is a proof.

![Figure 3. From the last digit of a number to the last digit of its square. The digits 6 to 9 (orange) only arrive where others have been before, and nothing arrives at 2, 3, 7 and 8.](figs/03-en.svg)

## The one who made no noise

Encouraged by all this, Oliver wrote a proof by cases of his own.

> *For each integer $n$, $n^2>0$.* If $n$ is positive, then $n\cdot n$ is a positive number times a positive number, so it is positive. If $n$ is negative, then $n\cdot n$ is a negative number times a negative number, so it is positive too. Both roads arrive. So $n^2$ is always positive.

There is nothing wrong with the first case, and nothing wrong with the second. Where is the fault?

A case is missing. Between the negative and the positive numbers sits $0$, and nobody had invited it. $0^2=0$, and that is not positive. The claim is false, although two correct proofs stand under it. With the third case it becomes a true one: $n^2$ is never negative, $n^2\ge0$.

![Figure 4. Two good roads, and between them somebody whom nobody asked.](figs/04-en.svg)

So a proof by cases has one plank more than one sees: the plank that says "these are all". Ponver looks at it first. If two kinds overlap, some numbers have two roads, and that does no harm. A gap does.

## What it is good for

One takes cases when the things fall into a few kinds and each kind helps in its own way. It is a poor choice when the kinds have no end, or when all kinds do the same work: then one road would do for all.

And what has been proved at a fork can be used on a straight road. The man with the square platform came back, now with $2021$ tiles. This number ends in $1$, so the last digit says nothing. But there is a second test, for odd squares.

| Odd $n$ | $n^2-1$ | Eights in it |
|---:|---:|---:|
| 3 | 8 | 1 |
| 5 | 24 | 3 |
| 7 | 48 | 6 |
| 9 | 80 | 10 |

Take $n=7=2\cdot3+1$. Then $7^2-1=48=4\cdot3\cdot4$, and $3\cdot4$ is even, so there are eights in it. In the same way, if $n=2k+1$, then $n^2-1=4k^2+4k=4\cdot k(k+1)$. The number $k(k+1)$ is a platform with $k$ rows, and such a platform always has an even number of planks. So $k(k+1)=2m$ for some integer $m$, and $n^2-1=4\cdot2m=8m$. *The square of an odd number is one more than a multiple of $8$.*

Now $2021$: here $2020=8\cdot252+4$ is not a multiple of $8$, so $2021$ is not a square. The fork is not visible in this proof any more. It lies inside, under the plank "$k(k+1)$ is even".

![Figure 5. A square of 5 by 5 is four platforms of 2 by 3 and one tile. Each platform has three bundles of two tiles, so four platforms have 4 · 3 · 2 = 8 · 3 tiles.](figs/05-en.svg)

## The road so far

![Figure 6. What the theorem lies on. Take away the plank on the right, and the two roads carry nobody.](figs/06-en.svg)

At four o'clock Oliver folded up his chair and took one of the two roads. He arrived in good time for cake. That night there was chalk on the signpost:

::: {.verse}
**Nobody Left Out**

| Divide them into kinds, and then
| Go round and count the kinds again.
| To every kind a road is due
| That leads from here the whole way through.
| And is there one who's left outside?
| He does not knock, he has not cried,
| He looks as if he were not here:
| It is the zero, standing near.
:::

Behind the baker's house the bridge went on, and there they found a treasure: forty planks, already laid and numbered from $0$ to $39$. Somebody had tested each of them, and all forty were good. On the last one there was a label, and it said that the planks after it are good too, because by now this is certain. Ponver read the label and looked for his pencil. How many good planks does one need before one can trust the next?

## The mathematical secret

> **Proof by cases.** To prove a statement S, find finitely many cases such that at least one of them holds in every situation. Prove S in each case. Then S is proved.
>
> **Theorem.** For each integer $n$, the number $n(n+1)$ is even.
>
> **Theorem.** The square of an integer never ends in $2$, $3$, $7$ or $8$.

How to read it: in the language of Chapter 1 we know "A or B", and we know "if A, then S" and "if B, then S". Then we have S. "Or" allows both, so the cases may overlap. If one goes through all single things of a finite list, one also says **proof by exhaustion**, because the list is exhausted. (The person sometimes is, too.)

For the last digits we took a natural number $n$. A negative number has the same square as its positive partner, for example $(-7)^2=7^2$, so the second theorem holds for all integers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Proof by cases | Two roads that end at one door | When each kind helps in its own way |
| The cases are all | A sign with no third arm | The plank that carries the fork |
| Proof by exhaustion | Ten digits, and no eleventh | When there are only finitely many things |
| The forgotten case | The quiet zero between two roads | To find a fault that no written line shows |
| Neighbours: $n(n+1)$ | Rows filled with bundles | To know that a product is even |

## Think about it

1. Show that $n^2+3n$ is even for each integer $n$. Which cases do you take?
2. Somebody proves that each square is a multiple of $3$ or one more than a multiple of $3$. "If $n=3k$, then $n^2=3\cdot3k^2$. If $n=3k+1$, then $n^2=3(3k^2+2k)+1$. Done." Who has been forgotten? Is the claim true?
3. The number $1\,234\,568$ is not a square. Why? And what does the last digit tell you about $1\,234\,566$?

::: {.answers}
**Answers.** 1. Take $n$ even and $n$ odd. If $n$ is even, then $n^2$ and $3n$ are both even. If $n$ is odd, both are odd, and two odd numbers make an even one. 2. The numbers $3k+2$ are missing, for example $5$. The claim is still true: $(3k+2)^2=3(3k^2+4k+1)+1$. A true claim can have a proof with a hole. 3. It ends in $8$, and no square does. The second number ends in $6$, and some squares do, so the last digit says nothing. In fact it is not a square either, because it lies between $1111^2=1\,234\,321$ and $1112^2=1\,236\,544$.
:::

## History notes

**Someone who did find a third kind.** Philolaus was a follower of Pythagoras, and he wrote about 425 BC. He said that numbers are of two special kinds, odd and even, with a third one, the even-odd, that comes from a mixture of the two. So Oliver was not the first to wait for a third road. With the definitions of 3.2 a mixture cannot come: no integer is both even and odd, as we saw in 3.4. That no integer is neither, we still take on trust.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", entry "Odd number", MacTutor, University of St Andrews.*

**Many millions of cases.** How many turns does one need for Rubik's Cube, if the cube is as badly mixed as can be? It has $43\,252\,003\,274\,489\,856\,000$ positions. Four people divided them into sets and used the symmetry of the cube, until $55\,882\,296$ sets were left. In 2010 computers had gone through all of them, with an amount of work that one good computer of that time would have done in $35$ years. Each position can be solved in at most $20$ turns, and some really need $20$.

*Source: Tomas Rokicki, Herbert Kociemba, Morley Davidson and John Dethridge, "God's Number is 20", cube20.org.*
