---
title: A Whole Step at Once
form: 2
quote: "x is out today. Please leave your number at the door."
by: "Slate at the house of the stair keeper"
---

At the foot of the harbour stair stands the keeper's house, and next to its door hangs a slate. The keeper had written step $4$ of the stair on it. The steps count from $0$ at the top, and the stones of step $4$ say $1$, $4$, $6$, $4$ and $1$. But on the slate they stood in one line, with letters between them:

$$1+4x+6x^2+4x^3+x^4$$

"What is $x$?" asked Oliver.

"Out," said the keeper. "Put in what you like."

Alice had come with a question. She wanted to add up a whole step without looking at its stones. Now she looked at the slate for a while and thought that it might already hold the answer, if one only put the right number in.

## Four rowers write a formula

In F1 Chapter 7 the two had multiplied out powers such as $(a+b)^4$. The line on the slate is of the same kind. It is $(1+x)^4$, a product of four brackets. The rowers from the quay can show why the stones of step $4$ appear in it. Give each of the rowers A, B, C and D one bracket $(1+x)$. If a rower stays on the quay, he takes the $1$ out of his bracket. If he goes in the boat, he takes the $x$. Then all four multiply what they have taken.

![Figure 1. The crew BD takes x twice, so it gives x². Six crews do that, and so x² gets the number 6.](figs/01-en.svg)

A crew of two always gives $x^2$, whoever they are. There are $6$ such crews, so in front of $x^2$ stands $6$. In the same way each number of the step finds its place. This is the **binomial theorem**, and it holds for each step of the stair and for each number $x$:

$$(1+x)^4=1+4x+6x^2+4x^3+x^4.$$

The short left side is equal to a whole step, whatever one puts in for $x$.

## One

Alice wiped every $x$ off the slate and wrote a $1$ in its place. On the right nothing was left but the stones. On the left stood $(1+1)^4$.

$$1+4+6+4+1=2^4=16$$

This is the number of all crews out of four rowers, from the empty boat to the full one. It is $2\cdot2\cdot2\cdot2$, because each rower goes or stays. The sum of a step was known already. Now Alice tried other numbers.

## Minus one

"And if one takes away every second stone?" asked Alice, and she wrote $-1$. Then $x^2$ and $x^4$ become $1$, and $x$ and $x^3$ become $-1$. On the left stands $(1-1)^4$, and that is $0$.

$$1-4+6-4+1=0$$

So there are as many crews with an even number of people as with an odd number, $8$ of each kind. Such a sum with changing signs is called an **alternating sum**.

Oliver wanted to see this on the quay, and the keeper needed only rower D for it. If D is in the boat, he climbs out. If he is on the quay, he climbs in. Either way the crew gets one person larger or smaller, so an even crew becomes an odd one and an odd crew becomes an even one. If he does it twice, everything is as before. So the $16$ crews are joined in $8$ pairs, and in each pair one crew is even and one is odd.

![Figure 2. Rower D climbs in or out. In each pair one crew is even (blue) and one is odd (orange).](figs/02-en.svg)

"Then it is $0$ on each step," said Oliver. On nearly each step. On the top step stands a single $1$, and there is nothing to take away from it. No rower is there who could climb in or out. The pairs need at least one rower, so the rule begins at step $1$.

What happens if one stops too early? On step $6$ the alternating sum begins with $1-6+15$, and that is $10$. This number is a stone too. It lies on step $5$, and the rule of adding says why. Each stone on step $6$ is the sum of the two above it:

$$1-(1+5)+(5+10)=10.$$

The $1$ cancels the $1$, and the $5$ cancels the $5$. Only the $10$ is left.

![Figure 3. The alternating sum on step 6 stops at 15. Each stone splits into the two above it, and all but the 10 cancel.](figs/03-en.svg)

::: {.verse}
**x Is Out**

| x went out to buy some bread.
| "Put a number here," x said.
| One came first, and by the door
| Stood sixteen crews, no less, no more.
| Minus one came next, and they
| All in pairs were swept away.
| Two brought benches, left and right:
| Eighty-one ways to sit that night.
:::

## Two, and ten

With $x=2$ the left side is $3^4=81$. What do the $81$ count? Suppose that the boat has two benches, one on the left and one on the right, both long enough for everyone. Now each person in the boat also chooses a bench. A crew of two can do that in $2\cdot2=4$ ways.

| People in the boat | Crews | Ways to choose the benches | Together |
|---|---|---|---|
| $0$ | $1$ | $1$ | $1$ |
| $1$ | $4$ | $2$ | $8$ |
| $2$ | $6$ | $4$ | $24$ |
| $3$ | $4$ | $8$ | $32$ |
| $4$ | $1$ | $16$ | $16$ |

The last column has the sum $81$. But one can also ask each rower at once: quay, left or right? Four rowers with three answers each give $3\cdot3\cdot3\cdot3=81$.

With $x=10$ the slate shows a small trick. The line becomes $1+40+600+4000+10\,000$, and this is $14\,641$. You read the stones $1$, $4$, $6$, $4$, $1$ as the digits of $11^4$. Oliver tried the next step at once and expected $1\,5\,10\,10\,5\,1$. But a digit cannot be larger than $9$. The right one of the two tens leaves a $0$ and carries a $1$ to the left. There the other ten becomes $11$. It leaves a $1$ and carries a $1$ too, and so the $5$ becomes a $6$. The result is $11^5=161\,051$. The equation is still right, but the digits no longer look like the stones.

![Figure 4. Step 4 can be read as a number. On step 5 two stones are too large for one digit and must carry.](figs/04-en.svg)

| Put in | Short side for step $4$ | What the sum counts |
|---|---|---|
| $1$ | $2^4=16$ | all crews |
| $-1$ | $0^4=0$ | even crews minus odd crews |
| $2$ | $3^4=81$ | crews on two benches |
| $10$ | $11^4=14\,641$ | nothing on the quay, but it is easy to write |

## How large is a crew?

The $16$ crews were on the quay again. How large is one of them on average? For that one adds up the sizes of all crews and divides by $16$.

The sizes can be added without a list. Let each crew choose a helmsman from its own people. A crew of $k$ can do this in $k$ ways, so the number of all pairs of crew and helmsman is exactly the sum of all sizes. Now begin with the helmsman. There are $4$ rowers for the rudder, and each of the other three goes or stays as he likes, which gives $2\cdot2\cdot2=8$ ways. So the sum is $4\cdot8=32$, and you can check it from the stones: $0\cdot1+1\cdot4+2\cdot6+3\cdot4+4\cdot1=32$. The average is $\frac{32}{16}=2$, half of the four rowers.

![Figure 5. The sixteen crews by size. The board balances at 2.](figs/05-en.svg)

With $n$ rowers one gets half of $n$ in the same way. But are most crews near this middle? For $100$ rowers one can calculate it: about $96$ of every $100$ crews have between $40$ and $60$ people. The sum has $21$ stones of step $100$, and it was done by a machine. If one draws a step far down, with a bar for each stone, the tops of the bars follow a curve in the form of a bell. The reason comes in P1 Chapter 11. Here we take it on trust.

## The road so far

![Figure 6. The same four questions to step 3. The answers are 8, 0, 27 and 1331.](figs/06-en.svg)

In the evening the keeper wiped the slate clean and wrote step $3$ on it, $1+3x+3x^2+x^3$. Each question that Alice had put to step $4$ can be put to this step as well.

The crews crowd round the middle. So Oliver guessed that the stone in the middle of a step is the largest one. He was even ready to bet that with a hundred rowers more than half of the crews have exactly fifty people. The first is only a guess so far. Would you take the bet?

## The mathematical secret

> **Binomial theorem.** For each whole number $n\ge0$ and each number $x$ we have
>
> $$(1+x)^n=\binom n0+\binom n1x+\binom n2x^2+\dots+\binom nnx^n.$$
>
> On step $0$ the right side is only the stone $1$, for every $x$. For $x=-1$ the left side is then $0^0$, and in this formula it means $1$. That is the top step, where nobody can climb in or out.
>
> **Whole step.** With $x=1$ the sum of step $n$ is $2^n$.
>
> **Alternating sum.** For $n\ge1$ we have
>
> $$\binom n0-\binom n1+\binom n2-\dots+(-1)^n\binom nn=0.$$
>
> So the numbers at even places and the numbers at odd places both have the sum $2^{n-1}$.
>
> **An alternating sum that stops early.** For $n\ge1$ and $0\le m<n$ we have
>
> $$\binom n0-\binom n1+\dots+(-1)^m\binom nm=(-1)^m\binom{n-1}m.$$
>
> **Sum of all sizes.** For $n\ge1$ we have
>
> $$1\binom n1+2\binom n2+\dots+n\binom nn=n\,2^{n-1}.$$
>
> **Average.** A crew out of $n$ rowers has $\frac n2$ people on average, if all $2^n$ crews count equally.
>
> The sign $\binom nk$ is the number of crews of $k$ out of $n$ rowers. The factor $(-1)^m$ is $1$ for even $m$ and $-1$ for odd $m$. The average is the sum of all sizes divided by the number of crews: $\frac{n\,2^{n-1}}{2^n}=\frac n2$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Binomial theorem | Each rower takes $1$ or $x$ from a bracket | It holds a whole step in one formula |
| Put in $1$ | All crews stand on the quay | It adds up a step |
| Put in $-1$ | Rower D climbs in or out | It compares even and odd |
| Put in $2$ | Two benches | It counts crews when each person in the boat also chooses one of two benches |
| Average | Each crew chooses a helmsman | It adds up the sizes without a list |

## Think about it

1. On step $5$ the alternating sum is $1-5+10-10+5-1$. Why can you see here at once that it is $0$, without any rower who climbs in or out? And why does this not help on step $4$?
2. What changes if the boat has four benches? What is the sum of $\binom6k\,4^k$ over all $k$ from $0$ to $6$?
3. Why does the pairing with rower D also work if it is done with rower A instead? Are the pairs the same?

::: {.answers}
**Answers.** 1. The step reads the same from both sides, and here a stone and its mirror stone have opposite signs: $1$ and $-1$, $-5$ and $5$, $10$ and $-10$. They cancel. On step $4$ the mirror stones have the same sign, for example $1$ and $1$, and the $6$ has no partner. There one needs the climbing rower or the $(1-1)^4$. 2. Each rower has five answers: the quay, or one of four benches. Put $x=4$ into the line for step $6$, and you get $5^6=15\,625$. 3. It works with every rower, because the size of the crew always changes by one. But the pairs are others. With D the crew AB has the partner ABD, and with A it has the partner B. Each time there are $8$ pairs of an even and an odd crew.
:::

## History notes

**Powers by adding.** Abu Bakr al-Karaji worked with powers of sums about a thousand years ago. He calculated $(a+b)^3$ and $(a+b)^4$, and he described how each column of numbers comes from the column before it: put the one at the beginning, and then add the neighbours. His description goes on up to $(a+b)^5$. The text is known because al-Samawal quoted it later. The numbers in his columns are the stones of the harbour stair, and with them one writes down a power without multiplying.

*Source: MacTutor, "Abu Bekr ibn Muhammad ibn al-Husayn Al-Karaji", https://mathshistory.st-andrews.ac.uk/Biographies/Al-Karaji/*
