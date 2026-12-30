---
title: The Loads That Need a Fourth
form: 2
quote: "We do not dance. We stack. It is much quieter, until it falls."
by: "The mayor of the village behind the quarry"
---

On Rennagrun's fourth rope hung seven wet socks.

Before he laid a floor, he always stretched a rope round the place where it would be. For thirty years he had owned two ropes. Since the cake he owned four, but the fourth was seldom wanted, and so his wife had put it up behind the shed for the washing. That was sensible on most days. But again and again a load came for which he had to have it, and then he stood on the green with his arms full of socks and did not know where to put them.

"Fifteen tiles last week: socks down. Twenty-three on Monday: socks down," he said. "Seventeen this morning, and I took them down for nothing. If only somebody could tell me *beforehand*."

Oliver, who was holding two of the socks, asked what fifteen and twenty-three had in common. Which loads are not content with three floors?

## Divided by eight

![Figure 1. Three ropes lie ready for three floors. The fourth is behind the shed, and it is in use.](figs/01-en.svg)

In tale 6.1 the remainder by $4$ gave us an answer without trying. By $4$ there is nothing to be seen this time: three squares can leave $0$, $1$, $2$ or $3$. But look at the squares once more, and divide by $8$.

An odd square floor is one tile in the middle and four equal rectangles round it, as we saw in tale 6.1. The two sides of such a rectangle are neighbours, like $2$ and $3$ or $3$ and $4$. One of them is even, so the rectangle has an even number of tiles, and four of them together have a multiple of $8$. So each odd square leaves $1$. An even side is $2k$, and its square is $4k^2$, which leaves $0$ if $k$ is even and $4$ if $k$ is odd.

| Side | Its square | Remainder by $8$ |
|---|---|---:|
| odd | $1,\ 9,\ 25,\ 49,\dots$ | $1$ |
| twice an odd number | $4,\ 36,\ 100,\dots$ | $4$ |
| twice an even number | $0,\ 16,\ 64,\dots$ | $0$ |

A square leaves $0$, $1$ or $4$, and nothing else. Take three of these numbers and try to make $7$. Without a $4$ you come to $3$ at most. With one $4$ you come to $4$, $5$ or $6$. With two of them you are at $8$, and that means $0$ or $1$ again. With three you are at $12$, and that is $4$.

![Figure 2. Eight remainders on a dial. One square stops at 0, 1 or 4. Three squares can stop at each mark except 7.](figs/02-en.svg)

*A load that leaves $7$ when it is divided by $8$ cannot be laid on three floors.* Fifteen and twenty-three leave $7$. Seventeen leaves $1$. Oliver hung one of the socks up again.

## Twenty-eight

On Tuesday came $28$. It leaves $4$, so Rennagrun left the socks where they were. By noon he had tried everything with three ropes, and at one o'clock he went behind the shed.

So $7$ is not the only trap. Why does $28$ need four floors? Suppose that three were enough, $28=x^2+y^2+z^2$. By $4$ each square leaves $0$ or $1$. The sum of the three is a multiple of $4$, and with one, two or three odd squares it would leave $1$, $2$ or $3$. So there is no odd one. All three sides are even, and each floor can be divided into blocks of two by two tiles.

![Figure 3. If a multiple of four lies on three floors, then all the sides are even. Each block of four tiles counts as one large tile, and 28 becomes 7.](figs/03-en.svg)

Now count the blocks instead of the tiles. Then $7$ blocks would lie on three floors, and that is impossible. So $28$ is impossible as well. In the same way $112=4\cdot28$ fails, and $448$ after it, and $60$ because of $15$. A load that is bad for three ropes stays bad if you multiply it by $4$.

This is the rule: take out the factor $4$ as often as you can. If what remains leaves $7$ when it is divided by $8$, the socks must come down. In one formula, these are the loads $n=4^a\,(8b+7)$, where $a$ and $b$ are whole numbers and may be $0$.

## A map with fifteen dark places

Alice did not ask if the rule was right. She asked if it was *all*. We have found loads that cannot do without the fourth floor. Perhaps there are others that fail for some different reason. After all, $21$ once left a perfectly good remainder and still had no two floors. So she made a map.

![Figure 4. The loads from 1 to 100 and the number of floors that they need. The fifteen orange ones need four, and they are exactly those of the rule.](figs/04-en.svg)

| Floors needed | How many loads up to $100$ |
|---:|---:|
| 1 | 10 |
| 2 | 33 |
| 3 | 42 |
| 4 | 15 |

No sixteenth one. This time the obstacle is the only one: *each load that is not of the form $4^a(8b+7)$ lies on three floors.* It is a true theorem, but the map does not prove it, and I will not pretend that this tale does. The proof is much harder than the one for four floors, although the statement looks so similar. You already know one reason. Four squares times four squares are four squares, and so it was enough to lay the primes. For three squares there is no such rule: $3$ and $21$ lie on three floors, and $3\cdot21=63$ leaves $7$ and does not. So it is not enough to lay the primes.

How often do the socks come down? One load in $8$ leaves $7$: these are $7$, $15$, $23$ and so on. Four times these loads are bad as well: $28$, $60$, $92$ and so on. They come at every $32$nd load. The next ones, $112$, $240$, $368$ and so on, come at every $128$th. Together this is

$$\tfrac18+\tfrac1{32}+\tfrac1{128}+\cdots=\tfrac16$$

So it is one load in six.

## Behind the quarry

Behind the quarry there is a village where nobody dances. There they build. Each of them sends a wooden block with the name on the lower side, and Rennagrun's cousin stacks the blocks into *cubes*: $1$ block, or $2\times2\times2=8$, or $3\times3\times3=27$, or $64$. No block may be left over. How many cubes are enough there for every load?

Alice guessed five. Squares need four, and a cube is only a little more than a square. Then the cousin showed her his load of twenty-three.

![Figure 5. Twenty-three blocks. Two cubes with eight blocks, and seven blocks are left, each a cube by itself.](figs/05-en.svg)

The cube with $27$ blocks is too large already. There are only the cubes with $8$ blocks and with $1$. Two eights make $16$, and then seven single blocks are left. That is nine cubes, and each other way needs even more.

Why is $23$ so bad? With one block more, $24=3\cdot8$, three cubes would do. But $23$ has only two eights in it, and $7$ single blocks are left. More than $7$ can never be left, since $8$ would make a cube. And the next cube, $27$, is too large. The same trap is there for each power:

| Power | Pieces that fit | The trap | Pieces needed |
|---|---|---|---:|
| squares | $1$, $4$ | $7=1\cdot4+3\cdot1$ | $4$ |
| cubes | $1$, $8$ | $23=2\cdot8+7\cdot1$ | $9$ |
| fourth powers | $1$, $16$ | $79=4\cdot16+15\cdot1$ | $19$ |

A fourth power is $a\cdot a\cdot a\cdot a$. What one could build from it nobody in the quarry could say. But the question can be asked, and Edward Waring asked it in 1770. He claimed that $9$ cubes and $19$ fourth powers are always enough, and he gave no proof. He was right both times. For the nine cubes Arthur Wieferich published a proof in 1909. There was a mistake in it, and Aubrey Kempner corrected it in 1912. The nineteen fourth powers were proved only in 1986. And in 1909 David Hilbert showed something that holds for *every* power at once: there is always some number of pieces that is enough for all loads. It was called **Waring's problem**. It is not obvious at all. The higher the power, the larger are the gaps between $1$, $2^k$, $3^k$ and so on, and one might fear that the number of single blocks grows without end.

## Enough for all, or enough from some place on

Then the cousin brought out a list that he had kept since he was an apprentice. For each load it said how many cubes he had needed.

![Figure 6. The least number of cubes for each load up to 249. Only 23 and 239 need nine.](figs/06-en.svg)

He had needed nine only twice: for $23$ and for $239$. And it has been proved that there is no third such load, however far you go. Eight cubes are needed by only fifteen loads, and the last of them is $454$. After that seven are always enough.

So there are two questions here, and they are easily mistaken for one. How many cubes are enough for *all* loads? Nine, because of two small loads that behave badly. And how many are enough for all loads *from some place on*? With squares the answer is four both times, since $7$, $28$, $112$ and so on never stop. With cubes nobody knows the second answer. It is at most seven. And it is at least four. This comes from the remainders by $9$:

| Side | Its cube | Remainder by $9$ |
|---|---|---:|
| $3$, $6$, $9$ | $27$, $216$, $729$ | $0$ |
| $1$, $4$, $7$ | $1$, $64$, $343$ | $1$ |
| $2$, $5$, $8$ | $8$, $125$, $512$ | $8$ |

It goes on like this, since $(3k+1)^3=27k^3+27k^2+9k+1$ leaves $1$, and in the same way $(3k-1)^3$ leaves $-1$, that is $8$. So each cube is $0$, $1$ or $-1$ more than a multiple of $9$. Three cubes together are at most $3$ more or $3$ less. A load that leaves $4$ or $5$ is $4$ away from the next multiple of $9$, and so three cubes are not enough for it.

Is the second answer $4$, $5$, $6$ or $7$? In 2015 this was still open. Samir Siksek wrote then that people believe in four, and that the last load that needs more might be $7{,}373{,}170{,}279{,}850$.

Oliver found this shocking. A question about blocks, and nobody can answer it? Professor Abel only asked him how he would like to find out. One cannot try all the loads, and an obstacle that has not been found is no proof that there is none.

But an obstacle that *has* been found saves work. Before a computer looks for three cubes with the sum $n$ for weeks, somebody divides $n$ by $9$. If it leaves $4$ or $5$, the computer may stay switched off. This holds even if negative numbers are allowed, since the cube of a negative number is also $0$, $1$ or $-1$ more than a multiple of $9$.

## The road so far

![Figure 7. Remainders show what cannot be done. Whether everything else can be done is another question.](figs/07-en.svg)

Rennagrun nailed a small board to the shed, beside the fourth rope. The first line is his, and the others are by his wife, who owned the socks:

::: {.verse}
**Rules for the Fourth Rope**

| Three ropes for five in every six,
|     The fourth may keep the washing dry.
| But do not trust to luck or tricks:
|     Here is the rule for you to try.
|
| Divide by four while four goes in,
|     Then ask what eight has left behind.
| If that is seven, then begin
|     To take the socks down. Never mind.
:::

The next load was $92$. Oliver divided by four and got $23$. He divided by eight, went behind the shed without a word, and came back with seven socks and the rope.

By now there were a good many things lying about in the barn: a tray for four, a box of windmills, a bent wheel, an address, a flight of stairs. It was time that somebody tried them all out.

## The mathematical secret

> **Three squares (the obstacle).** If $n=4^a(8b+7)$ with whole numbers $a,b\ge0$, then $n$ is not a sum of three squares.
>
> **Theorem (Legendre, Gauss; without proof here).** Each other whole number $n\ge0$ is a sum of three squares.
>
> **Waring's problem.** For $k\ge2$ let $g(k)$ be the smallest $s$ for which each positive whole number is a sum of $s$ $k$-th powers of whole numbers $\ge0$. Then $g(k)$ is finite for each $k$ (Hilbert, 1909), and $g(2)=4$, $g(3)=9$, $g(4)=19$.
>
> **Large numbers.** Let $G(k)$ be the smallest $s$ that is enough for all numbers from some place on. Then $G(2)=4$ and $4\le G(3)\le7$.

How to read the signs: $4^a$ is $4$ multiplied by itself $a$ times, and $4^0=1$. A $k$-th power is $x^k$, that is $k$ factors $x$. A power may be $0$, so "a sum of nine cubes" means nine or fewer.

The proof of the obstacle is a small descent. If $n$ is a multiple of $4$ and a sum of three squares, then $n/4$ is one as well, by the halves. Do this $a$ times, and $8b+7$ would be a sum of three squares, and this contradicts the remainder by $8$. The lower bounds for $g$ come from the traps: below $3^k$ there are only $1$ and $2^k$, and the number just below the last multiple of $2^k$ needs the most pieces. That nothing needs more than nine cubes or nineteen fourth powers is not proved here.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Squares leave $0$, $1$, $4$ by $8$ | A dial with three marks | See that three floors never leave $7$ |
| Halve three even sides | Blocks of four tiles | Carry the obstacle from $7$ to $28$ |
| $4^a(8b+7)$ | Fifteen dark places on the map | Know when the fourth floor is needed |
| The trap below $3^k$ | Seven single blocks | See where $4$, $9$ and $19$ come from |
| For all, or from some place on | Two bad loads in a long list | Keep two questions apart |
| Remainders by $9$ | A computer that stays off | Do not search where nothing is |

## Think about it

1. Does $240$ need the fourth floor? And $2026$?
2. Continue the table of traps with fifth powers. Which load is it, and how many pieces does it need?
3. Oliver says: "A load that leaves $7$ by $8$ needs four floors. So the load with one tile more surely needs four as well." Look at $8$, $16$, $24$ and $32$. Is he right? And can a load and the next one both need four?

::: {.answers}
**Answers.** 1. $240=4\cdot60=16\cdot15$, and $15$ leaves $7$ by $8$. So yes: socks down. $2026$ is even but no multiple of $4$, so it stays as it is, and it leaves $2$. Three floors are enough, and in fact $2026=45^2+1^2$. 2. Below $3^5=243$ there are only $1$ and $32$. The last multiple of $32$ before $243$ is $224$, so the trap is $223=6\cdot32+31\cdot1$, and it needs $37$ pieces. 3. He is not right. These loads need one, two or three: $16$ is a square, $8=4+4$ and $32=16+16$, and $24=16+4+4$. But two neighbours can both need four, if one of them is a multiple of $4$: $111=8\cdot13+7$ and $112=16\cdot7$.
:::

## History notes

**A very shy man.** Edward Waring studied medicine and became a doctor in 1767, but by 1770 he had given it up. He was very short-sighted and very shy, which is hard on a doctor. He was also a professor of mathematics in Cambridge, and he never gave a lecture. In 1770 he wrote that every whole number is a sum of at most nine cubes, and of at most nineteen fourth powers. He gave no proof and did not say how he had come to it. It took mathematics more than two hundred years until all of this was settled. The proof for nine cubes that Wieferich published in 1909 had a mistake, and Kempner corrected it in 1912. The nineteen came last, in 1986, from Balasubramanian and others.

*Source: MacTutor, "Waring"; MathWorld, "Waring's Problem"; S. Siksek, "Every integer greater than 454 is the sum of at most seven positive cubes", arXiv 1505.00647 (2015).*

**Thirty-three.** If cubes of negative numbers are allowed too, one can ask which numbers are a sum of three cubes. $29=3^3+1^3+1^3$ is quickly done, and $32$ is impossible, since it leaves $5$ by $9$. $33$ leaves $6$, so nothing forbids it. But for 64 years nobody found the cubes. In 2019 Andrew Booker let a large computer work for three weeks, and out came three numbers, $8{,}866{,}128{,}975{,}287{,}528$, $-8{,}778{,}405{,}442{,}862{,}239$ and $-2{,}736{,}111{,}468{,}807{,}040$. Their cubes add up to $33$. Booker jumped for joy in his office. The cousin behind the quarry has asked for a list of the wood.

*Source: J. Pavlus, "Sum-of-Three-Cubes Problem Solved for 'Stubborn' Number 33", Quanta Magazine, 26 March 2019.*
