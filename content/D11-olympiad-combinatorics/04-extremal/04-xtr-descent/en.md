---
title: Thirty and Eight
form: 2
quote: "I always buy a little too much cloth. It saves me from finding out how much I needed."
by: "The sailor, at the sailmaker's"
---

The sailor's two old sails were squares. The big one measured $30$ hands along each side and the small one $8$. That is $30\cdot30+8\cdot8=964$ little squares of cloth, each one hand long and one hand wide.

A hammock, as he understands the word, is as long as the big sail and as wide as the small one. It takes $30\cdot8=240$ little squares, and one more goes with it as a patch. Anybody who has slept in his hammocks knows what the patch is for. That makes $241$, and $4\cdot241=964$. So he got four hammocks with four patches, and nothing was left over. He sews pieces together as he needs them, so only the number of little squares counts.

![Figure 1. The two sails, and one hammock with its patch. The cloth of the sails is enough for exactly four of them.](figs/01-en.svg)

Such a thing does not happen often. Let the sails have $a$ and $b$ hands along their sides, both whole numbers. Then the cloth is $a^2+b^2$, one hammock with its patch is $ab+1$, and if you divide the first by the second, there is mostly a rest. With $5$ and $3$ there are $34$ squares of cloth for hammocks of $16$, and $2$ remain.

During a long winter the sailor had once gone through all pairs of sails up to $120$ hands, which are $7260$ pairs. Six of them left no rest, and this is his list.

| Big sail | Small sail | Cloth | Hammock and patch | How many |
|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | 2 | 1 |
| 8 | 2 | 68 | 17 | 4 |
| 27 | 3 | 738 | 82 | 9 |
| 30 | 8 | 964 | 241 | 4 |
| 64 | 4 | 4112 | 257 | 16 |
| 112 | 30 | $13\,444$ | 3361 | 4 |

In the last column stand $1$, $4$, $9$, $16$ and no other numbers. They are all square numbers, and nobody had asked for squares. Is the number of hammocks always a square if there is no rest? You can check a line or two by hand. Then look for a rule in the first two columns before you read on.

## Half an explanation

Oliver had one quickly. $8$ is $2\cdot2\cdot2$, and $27$ is $3\cdot3\cdot3$, and $64$ is $4\cdot4\cdot4$. So let the big side be the cube of the small side, $a=b^3$. Then the cloth is $b^6+b^2$, and this is $b^2$ times $b^4+1$. But $b^4+1$ is the hammock with its patch. So there are $b^2$ hammocks, a square number, and here this is no accident.

That is a good proof, and it covers four lines of the list. But $30$ is not the cube of $8$, and $112$ is not the cube of $30$, and the square is there all the same. In these two lines the two numbers seem to have nothing to do with each other.

The Professor thought that $7260$ pairs were enough.

"In my trade one stops at three," he said, "and calls it experience."

But they are only the pairs up to $120$, and there are more sails than that. We want a reason that holds for each pair that leaves no rest, without a list of them. The method for it has the name **infinite descent**, and it begins with no more than two of the six lines.

## Who else could stand beside the eight?

Alice put the whole question aside and asked a smaller one. Suppose that the small sail stays $8$ and the result stays $4$. Which big sails are possible then? We know that $30$ is one. Write $x$ for the side of the big sail.

$$x^2+64=4\cdot(8x+1)$$

On the right stands $32x+4$. Take $4$ and $x^2$ away on both sides. Then $60=32x-x^2$, and this is

$$x\cdot(32-x)=60.$$

You can see this on a strip of cloth that is $32$ hands long. Cut it into two pieces whose product is $60$. The cut at $30$ does it, for $30\cdot2=60$. But the two pieces may change places, because $2\cdot30$ is $60$ as well. So if $x=30$ is right, then $x=2$ is right too.

![Figure 2. A strip of 32 hands, cut into 30 and 2. If one piece fits beside the 8, the other one fits as well.](figs/02-en.svg)

So the pairs $30$, $8$ and $8$, $2$ give the same result, and the second pair is smaller. We call $2$ the **partner** of $30$. The two together make $32$, which is $4\cdot8$, so you find the partner by $4\cdot8-30=2$.

## Down the stair

What works once can be tried again. Keep the $4$ and keep the $2$, and send the $8$ away. Its partner is $4\cdot2-8=0$. So the next pair is $2$ and $0$. That means a small sail of no size at all. The sailor had once had such a one, after a storm.

![Figure 3. The stair from 30 and 8. Each step keeps the result 4. On the last step one sail has the side 0.](figs/03-en.svg)

On this last step the sum is easy. The cloth is $2^2+0^2$. The hammock has the width $0$, so only the patch remains, and that is $1$. So the result is $2^2$, and you can see that it is a square. But the result is the same on each step. So it was a square at the top as well, only there you could not see it.

::: {.verse}
**The Stair of the Sails**

| Keep hold of eight, keep hold of four,
|     And ask who else would do.
| The thirty left, and through the door
|     There came a smaller two.
|
| Now keep the four and keep the two,
|     And send the eight away.
| Its partner is a nought. All through
|     The four has come to stay.
|
| Below the nought there is no stair,
|     And there the sum is plain:
| The four is two times two down there,
|     And so on top again.
:::

## The same for each pair

Does the stair go down from each pair that leaves no rest? Let the sides be $a$ and $b$, where $a$ is at least as large as $b$ and $b$ is at least $1$. Let $k$ be the number of hammocks. It is a whole number, and we do not know yet that it is a square. All the cloth is used, so

$$a^2+b^2=k\cdot(ab+1).$$

On the right stands $kab+k$. Take $k$ and $a^2$ away on both sides. Then $b^2-k=kab-a^2$, and this is

$$a\cdot(kb-a)=b^2-k.$$

With $k=4$ and $b=8$ it is the strip again: two pieces that together make $kb$, with the product $b^2-k$. They may change places. So the other piece $c=kb-a$ solves the same equation as $a$, and this means $c^2+b^2=k\cdot(cb+1)$. It is the partner of $a$, and $b$, $c$ is a new pair with the same $k$. But it is a step down only if three things are in order.

| What must be checked | Why it is so |
|---|---|
| $c$ is a whole number | $c=kb-a$, and $k$, $b$ and $a$ are whole |
| $c$ is not negative | If $c$ were $-1$ or less, $cb+1$ would be $0$ or less. But $k$ times $cb+1$ is $c^2+b^2$, and this is more than $0$ |
| $c$ is smaller than $b$ | $a\cdot c=b^2-k$ is less than $b^2$, and $b^2$ is at most $a\cdot b$ |

![Figure 4. The checks for 30 and 8. The partner must be one of the whole numbers from 0 to 7, and here it is the 2.](figs/04-en.svg)

So from each pair we get a smaller pair of whole numbers from $0$ up. If $c$ is not $0$, we do the same again. Each new number is at least $1$ smaller than the one before. So after $b$ there can be at most $b$ steps, and the stair ends.

"Somebody always stands on the bottom step," said the sailor. "On my ship it was the cook."

It can end only at $0$, because from every other number there is a step down. And at $0$ the pair is some number $r$ with $0$, so $k=r^2$. If there is no rest, the number of hammocks is a square.

| From the list | The stair | Result |
|---|---|---:|
| 27 and 3 | 27, 3, 0 | $3^2$ |
| 64 and 4 | 64, 4, 0 | $4^2$ |
| 30 and 8 | 30, 8, 2, 0 | $2^2$ |
| 112 and 30 | 112, 30, 8, 2, 0 | $2^2$ |

Now you also see what Oliver had found. In his pairs, such as $27$ and $3$, the partner of the big number is $0$ at once.

This was infinite descent: make a smaller case from each case, until the numbers have no room left. The name is a little unfair, because a stair of whole numbers always ends. You can also say it as in the earlier tales of this chapter. Suppose that some $k$ were not a square. Among all pairs of sails with this $k$ take one with the smallest small sail. There is one, because among whole numbers from $1$ up there is always a smallest. Its partner is not $0$, or else $k$ would be a square. So the step leads to two real sails again, and the small one is smaller than the smallest. That cannot be.

## A stair without a last step

Where did we need whole numbers? Let the sails have $6\frac12$ and $\frac12$ hands along their sides. The cloth is $42\frac14+\frac14=42\frac12$, and the hammock with its patch is $3\frac14+1=4\frac14$. The result is exactly $10$. No rest, and $10$ is not a square number.

The partner of $6\frac12$ is $10\cdot\frac12-6\frac12=-1\frac12$. So the step leads below $0$, and the second check has failed. Its reason holds only for whole numbers, where the first number below $0$ is $-1$. Here $c\cdot b$ is only $-\frac34$, and with $1$ more it is still positive. And even if a stair of fractions stays above $0$, it need not end. You can go from $1$ to $\frac12$, to $\frac14$, to $\frac18$, and there is always one more step.

![Figure 5. On the left the steps are whole numbers, and the stair must end. On the right each step is half as high as the one before, and there is no last one.](figs/05-en.svg)

## The road so far

![Figure 6. Keep two of the three numbers, find the partner, check three things, and read the result at the bottom.](figs/06-en.svg)

Think of this method when a question is about whole numbers and one solution leads to another one of the same kind. If the new one is always smaller, go down as far as you can. There it is easy to check.

The four hammocks were to hang on the wall behind the mast, where there are three red hooks and three blue ones. Oliver took a string from each red hook to a blue one, to see how it would look, and two of the strings crossed. That will not do for people who want to sleep. There are only six ways to join the three red hooks with the three blue ones. Is there always one without a crossing, and can we find it without trying all six?

## The mathematical secret

> **The claim.** Let $a$ and $b$ be whole numbers, both at least $1$. If
>
> $$k=\frac{a^2+b^2}{ab+1}$$
>
> is a whole number, then $k$ is a square number.
>
> **The step.** Let $a\ge b$. The partner $c=kb-a$ is a whole number with $0\le c<b$, and the pair $b$, $c$ gives the same $k$.
>
> **The end.** Whole numbers from $0$ up cannot fall for ever. So we come to a pair $r$, $0$, and there $k=r^2$.
>
> **Infinite descent.** If each solution in whole numbers from $0$ up led to a smaller one of the same kind, there would be no solution at all. If the step is possible only above $0$, each solution leads down to $0$.

How to read the signs: $k$ is how many hammocks there are. That $a$ and $c$ are partners means that their sum is $kb$ and their product is $b^2-k$. Both numbers fit beside $b$, because $x\cdot(kb-x)$ does not change if $x$ and $kb-x$ change places.

## Alice's notebook

| What I do | At the sails | Take care |
|---|---|---|
| Keep some numbers and ask for the others | 4 and 8 stay, and 30 may change | Ask for all solutions, not only for the known one |
| Look for a partner | The sum is 32 and the product is 60 | It must be of the same kind: whole and not negative |
| Show that it is smaller | $c<b$ | Smaller is not enough for fractions |
| Go down to the end | At 0 you can read the square | Say why the stair cannot end earlier |

## Think about it

1. Sails of $240$ and $27$ hands leave no rest. How many hammocks do they give, and what does the stair look like?
2. Use the stair upward: after $0$, $2$, $8$, $30$, $112$, what is the next number? Which rule gives it?
3. Suppose that $\sqrt2$ were a fraction $\frac ab$ of whole numbers, where $a$ and $b$ are at least $1$, and take the one with the smallest $b$. Check that $\frac{2b-a}{a-b}$ would also be $\sqrt2$. Why is this a contradiction?

::: {.answers}
**Answers.** 1. The cloth is $57\,600+729=58\,329$, and $240\cdot27+1=6481$. The result is $9$. The partner of $240$ is $9\cdot27-240=3$, and the partner of $27$ is $9\cdot3-27=0$. The stair is $240$, $27$, $3$, $0$, and $9=3^2$. 2. The sum of two partners is $4$ times the number between them. So the next number is $4\cdot112-30=418$. 3. We have $a^2=2b^2$. Then $(2b-a)^2=4b^2-4ab+a^2=6b^2-4ab$, and $2(a-b)^2=2a^2-4ab+2b^2=6b^2-4ab$ as well. So the new fraction has the square $2$, and it is positive, because $\sqrt2$ lies between $1$ and $2$, and so $a$ lies between $b$ and $2b$. For the same reason $a-b$ is a whole number between $0$ and $b$. So there would be a smaller denominator than the smallest one.
:::

## History notes

**A problem from Canberra.** The question of the hammocks is the sixth problem of the International Mathematical Olympiad of 1988, which was held in Canberra. There it has no cloth in it: "Let $a$ and $b$ be positive integers such that $ab+1$ divides $a^2+b^2$. Show that $\frac{a^2+b^2}{ab+1}$ is the square of an integer." It was the last problem of the second day. The word "positive" and the word "integers" are the two things that the checks of the stair need.

*Source: 29th International Mathematical Olympiad, Canberra 1988, problems of the second day, imo-official.org, opened on 1 January 2027.*

**Fermat's unfinished stair.** In 1659 Pierre de Fermat sent a report of his discoveries about numbers to Christiaan Huygens, through Pierre de Carcavi. In it he described a method that he called infinite descent. His example was this: each prime number that is one more than a multiple of $4$ is the sum of two square numbers. If one such prime were not the sum of two squares, he said, there would be a smaller one that is not, and so on. He did not tell how to find the smaller prime. Leonhard Euler filled in the missing steps later.

*Source: J. J. O'Connor and E. F. Robertson, MacTutor History of Mathematics, "Pierre de Fermat", opened on 1 January 2027.*
