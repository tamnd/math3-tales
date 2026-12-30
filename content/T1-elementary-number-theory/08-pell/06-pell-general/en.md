---
title: One Too Few Is Another Question
form: 2
quote: "I am a busy man. I read the first half of everything and guess the rest."
by: "The eldest cousin, in a letter that he had not finished reading either"
---

The eldest cousin came up the hill with a wheelbarrow, and in the wheelbarrow was paper. He had never put much trust in towers and wheels, and for eleven days he had been calculating in his room whenever nobody needed him. He had tried the side $1$ for the small fields on one sheet, the side $2$ on the next, and so on, and on sheet $3{,}805$ he had found it. The large field must be $29{,}718$ metres long. He asked for his inheritance and for something to eat.

The notary calculated: $29{,}718^2=883{,}159{,}524$ on one side and $61\cdot3{,}805^2=883{,}159{,}525$ on the other. Then she read out the will, twice. The large field shall be larger by one square metre. The cousin's field was smaller by one. He had read the will only once, and quickly.

![Figure 1. The same difference with two small fields. On the left there is one square metre too many, on the right there is one too few.](figs/01-en.svg)

He did not think that it mattered. One more or one less, he said, was all the same. Oliver agreed with him. If there is always an answer for one too many, then there will always be one for one too few. Is that so? And is a wheelbarrow of correct sums that answer the wrong question good only for the stove?

## Three fields say no

In our words the cousin has found a pair with the miss $-1$. His equation is $x^2-dy^2=-1$, and it is called the **negative Pell equation**.

Alice wanted to try it with fewer fields. For two it works at once: $1-2=-1$ and $49-50=-1$. For three she tried the small sides from $1$ to $20$, and nothing came. Then she asked what would be left over if one laid the large square out in threes.

The miss $-1$ means $x^2+1=3y^2$. So $x^2+1$ has to be a multiple of $3$. Now each whole number is a multiple of $3$, or one more, or two more. That makes three cases and no fourth:

| $x$ leaves on division by 3 | $x^2$ leaves | $x^2+1$ leaves |
|---:|---:|---:|
| 0 | 0 | 1 |
| 1 | 1 | 2 |
| 2 | 1 | 2 |

A $0$ would have to stand in the last column, and there is none. So no large field fits, not with $20$ metres and not with a hundred million. All $x$ are in these three lines.

And the same three lines forbid $6$, $15$ and each multiple of $3$, since then $x^2+1$ would again have to be a multiple of $3$. With $4$ it goes the same way. A square leaves $0$ or $1$ on division by $4$, and $3$ would be needed. With $5$ however it does not go this way: $2^2+1=5$.

![Figure 2. Blue are the remainders that a square can leave. The orange frame is the remainder that we need. For 3, 4 and 7 it is empty.](figs/02-en.svg)

Which primes forbid it? The question is for which primes $p$ there is a square $x^2$ such that $p$ divides $x^2+1$. Then $x^2$ is one less than a multiple of $p$, and one says that it leaves the remainder $-1$. For $5$ this is $4$, for $13$ it is $12=25-13$. An earlier tale about the remainders of squares has told us: there is such a square for each prime that leaves $1$ on division by $4$, and for no prime that leaves $3$. So a number of fields is **forbidden** if $4$ divides it, or a prime such as $3$, $7$, $11$ or $19$ that leaves $3$. For those numbers the question is settled for ever.

For one too many there is no such objection. The pair $(1,\ 0)$ satisfies that equation always, so no remainder can speak against it.

## No objection is not yet a yes

Alice drew a board with the numbers up to $100$. She crossed out the squares and the forbidden ones, and twenty-one numbers were left over. Nothing speaks against them, said Oliver, so they are allowed. He began to look for the pairs, and he found one for $2$, for $5$, for $10$, for $13$. For $34$ he found none, and it grew dark.

![Figure 3. The numbers up to 100. Orange: there is an answer with one too few. White with a line: forbidden by a remainder. Grey: squares. 34 stands alone, blue in a thick frame.](figs/03-en.svg)

One can ask the tower. At the end of each round it has the miss $1$ or $-1$, and nowhere else. And the misses in the tower change their sign from floor to floor, beginning below zero. So everything hangs on the number of floors in one round:

![Figure 4. The misses of 29 and of 34, floor by floor, for two rounds. A round of 29 has five floors, a round of 34 has four.](figs/04-en.svg)

For $29$ a round has five floors. Below, above, below, above, below: the fifth floor is below zero, and there stands $-1$ with the pair $(70,\ 13)$. For $34$ a round has four floors. The fourth is above zero, and so is the eighth and the twelfth. Each round ends above. And since the tower shows all answers for $1$ and for $-1$, there is none for $34$.

**There is an answer with the miss $-1$ if the length of the round is odd, and in no other case.** The length of the round is the period that we know from the tower. The remainder test cannot see this. It can say no, but it can never say yes.

| What we find out about $d$ | What follows for the miss $-1$ | Example |
|---|---|---|
| $4$ or a prime with remainder $3$ divides it | There is no answer | 3, 7, 12, 60 |
| No such divisor, but an even period | There is no answer either | 34 |
| An odd period | There are endlessly many answers | 2, 13, 29, 61 |

For the primes that leave $1$ on division by $4$ the period is always odd. $61$ is such a prime. The handbook has the proof, and we take it on trust.

::: {.verse}
**One Too Few**

| "One more, one less, it's all the same,"
|     He said, and wheeled his load.
| "It's not," the lady said, and came
|     To meet him on the road.
|
| "Three fields? Then no." "But if I try?"
|     "Try all you like. It's no."
| "And thirty-four?" She gave a sigh.
|     "The tower tells me so."
|
| "And sixty-one?" "Your sum is right,
|     But not the thing we need."
| "Eleven days!" "It takes one night
|     To learn, my dear, to read."
:::

## What the wrong paper is worth

It was the middle cousin who took a sheet from the wheelbarrow before the stove got it. He squared the pair. Misses multiply, and $(-1)\cdot(-1)=1$:

$$(29{,}718+3{,}805\sqrt{61})^2=1{,}766{,}319{,}049+226{,}153{,}980\sqrt{61}$$

There was the giant, out of one multiplication. A pair for one too few always gives a pair for one too many, and the way back is closed for $34$ and for most other numbers.

It is even the smallest giant that one gets. Let $\eta$ be the number behind the smallest pair with the miss $-1$, and $\varepsilon$ the seed for the miss $1$. These two letters are read eta and epsilon. First, $\eta$ is smaller than $\varepsilon$. Otherwise divide $\eta$ by $\varepsilon$. The result $\gamma$, gamma, is above $1$ and has the miss $-1$, so its mirror picture is $-1/\gamma$, between $-1$ and $0$. The sum of the two and their difference are both above $0$. So $\gamma$ belongs to a pair with $x$ and $y$ above $0$, and this pair would be smaller than the smallest. So $\eta^2$ is smaller than $\varepsilon^2$. But $\eta^2$ has the miss $1$, so it is a power of $\varepsilon$, and below $\varepsilon^2$ there is only $\varepsilon$ itself.

![Figure 5. The ruler for 61. The answers with one too few stand exactly half way between the answers with one too many.](figs/05-en.svg)

So the giant $1{,}766{,}319{,}049$ comes from a square, and the cousin's number with its five digits is half as long.

## Seven square metres and two families

The youngest cousin did not want one square metre too many. He wanted seven, for a dog kennel, and he had only two small fields. So he needed $x^2-2y^2=7$.

He found $(3,\ 1)$ quickly, for $9-2=7$. The seed for two fields is $(3,\ 2)$, with the number $3+2\sqrt2$ and the miss $1$. If one marries an answer to the seed, its miss does not change, for $7\cdot1=7$. So a whole family grows out of $(3,\ 1)$: first $(13,\ 9)$, then $(75,\ 53)$. The youngest thought that this was all. But the notary, who likes to look twice, pointed to $(5,\ 3)$. $25-18=7$. It is an answer, and it is not in the family. It has a family of its own, with $(27,\ 19)$ and $(157,\ 111)$. How many more are there?

We do what we did with the stranger. We divide by the seed, $5.83$ times smaller each time, until the number lies in a window that is just one step wide. This time let the window begin at $\sqrt7$, which is about $2.65$, and end at $15.42$. Its end is $5.83$ times its beginning. A family that comes from the right in such steps cannot jump over the window, and it cannot step into it twice. So each family has exactly one member there. Now we look into the window. Its numbers $x+y\sqrt2$ are at least $\sqrt7$, so the mirror picture $x-y\sqrt2$, which is $7$ divided by them, lies between $0$ and $\sqrt7$. The difference of the two is $2y\sqrt2$, about $2.83\,y$. It is not below $0$ and it is less than $15.42$. Now $15.42/2.83$ is about $5.45$, so $y$ is at most $5$. We can try them all:

| $y$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| $7+2y^2$ | 7 | **9** | 15 | **25** | 39 | 57 |

There are two squares, and so there are two families, and no third one.

![Figure 6. All answers of the equation with 7 on the ruler. Each family has one member in the window.](figs/06-en.svg)

It is the same for each number that one may put on the right side. The window is finite, so there are finitely many families. There may be one or two or many more, and there may be none. If the youngest had asked for three square metres, only $y=0,1,2,3$ would have to be tried. $3+2y^2$ is then $3$, $5$, $11$, $21$, and there is no square among them. An empty window means that there is no answer anywhere.

## The road so far

![Figure 7. From a wrong reading to all right sides.](figs/07-en.svg)

The eldest cousin was given soup. His last sheet was filed with the will, and the other $3{,}804$ went into the stove. The notary put a note on the wheelbarrow:

::: {.verse}
**For the Wheelbarrow**

| First ask by threes and then by fours:
| One no, and you may shut the doors.
| But if no number says you nay,
| You have no yes yet, anyway.
|
| So count the floors till they repeat.
| If odd, a minus one you meet,
| And if you square it, there will be
| The smallest plus for all to see.
|
| For seven, search the window through.
| It's one step wide, and that will do.
| Then step by step from those in there
| You reach the answers everywhere.
:::

While she was filing the sheet she turned the will over. Nobody had done this before, not even she. On the back there was more writing, in the old farmer's hand, and it did not speak of fields. It spoke of cows. "Is there a question," it began, "that sounds quite small and needs a giant?"

## The mathematical secret

> **Theorem.** Let $d>0$ be a whole number that is not a square, and let $\varepsilon$ be the fundamental solution of $x^2-d\,y^2=1$.
>
> **1.** The equation $x^2-d\,y^2=-1$ has a solution in whole numbers if and only if the period of $\sqrt d$ has odd length. If $\eta$ is its smallest solution with $x,y>0$, then $\eta^2=\varepsilon$.
>
> **2.** If $4$ divides $d$, or a prime that leaves $3$ on division by $4$, then $x^2-d\,y^2=-1$ has no solution. The converse is false, as $d=34$ shows.
>
> **3.** Let $N\neq0$. Each solution $x+y\sqrt d>0$ of $x^2-d\,y^2=N$ is $\beta\,\varepsilon^n$ with one whole number $n$ and one solution $\beta$ in the window
>
> $$\sqrt{|N|}\le\beta<\varepsilon\sqrt{|N|}$$
>
> The window contains only finitely many solutions, one for each family.

How to read the signs: $\eta$, eta, and $\beta$, beta, are again numbers of the form $x+y\sqrt d$. "If and only if" says two things: with an odd period there is a solution, and without one there is none. $|N|$ is $N$ without its sign. The solutions with $x+y\sqrt d<0$ are the same ones with both signs changed.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ask for remainders first | An empty orange frame | Prove "no answer" for all numbers in a few lines |
| The parity of the round | Below, above, below | Decide each case for one too few |
| No objection is not a yes | The lonely 34 | Do not trust a test that can only say no |
| Square the answer for $-1$ | The marks half way | Get the smallest answer for $+1$ with half the digits |
| A window one step wide | One member of each family | Find all answers for any right side |

## Think about it

1. Why has $x^2-12y^2=-1$ no answer? Give two different reasons.
2. For $17$ the round has one single floor. What does this say about the miss $-1$? Find the smallest pair, and make from it the smallest pair with the miss $1$.
3. Somebody finds one answer of $x^2-2y^2=N$ for some number $N$. How many has he then found? And can he be sure that he knows them all?

::: {.answers}
**Answers.** 1. $x^2+1$ would have to be a multiple of $12$, so of $3$ and of $4$. Neither is possible: a square and $1$ leaves $1$ or $2$ on division by $3$, and $1$ or $2$ on division by $4$. 2. One is odd, so there is an answer: $4^2-17\cdot1^2=-1$. The square of $4+\sqrt{17}$ is $33+8\sqrt{17}$, and $33^2-17\cdot64=1$. 3. Endlessly many, since he can multiply by the powers of $3+2\sqrt2$. But he knows only one family. For the others he has to look through the window.
:::

## History notes

**How often is the answer yes?** Take the numbers $d$ against which no remainder speaks. For what part of them does the equation with $-1$ have an answer? In 1993 Peter Stevenhagen, a Dutch mathematician, gave a formula for this and predicted about $58$ of each hundred. He did not expect to see a proof soon. It came in 2022, by Peter Koymans and Carlo Pagano. On our small board it was twenty out of twenty-one, so the board does not tell what happens among large numbers.

*Source: J. Cepelewicz, "Mathematicians Crack a Simple but Stubborn Class of Equations", Quanta Magazine, 10 August 2022.*

**Frenicle's three hundred and thirteen.** When Frenicle asked for an answer with $313$ fields, Brouncker sent him two numbers with $16$ and $17$ digits. We can now see from where such a pair comes. $313$ is a prime that leaves $1$ on division by $4$, so one too few is possible as well. The smallest pair for that is $(126{,}862{,}368,\ 7{,}170{,}685)$, and if one squares it, one gets the two numbers of Brouncker's letter. We have calculated this ourselves. The source tells only what he sent.

*Source: MacTutor, "Pell's equation", for the letter.*
