---
title: A Cave Made of Caves
form: 2
quote: "Two bowls for each gate, four goats at one gate. The mistake is in the goats."
by: "Oliver, under his sum"
---

Salt is dear in the Bell Hills, and Gunnakarr does not buy a bowl too many. In front of each gate that opens he puts two bowls of salt, because a gate has two callers: a number and its mirror image. One number rings, the hall squares it and keeps the remainder, and the gate with this remainder opens. Two callers, two bowls, and nobody pushes.

In the hall of 77 there was trouble. The goats of two herds sleep there, and their bells have the numbers from 1 to 76. On Monday, goats 13 and 64 stood in front of gate 15, each with her nose in a bowl, and that was as it should be, for $13+64=77$. Behind them stood goats 20 and 57, and they had rung for gate 15 as well. All four had done it correctly. How can one gate have four callers, and how many bowls does one need in such a hall?

![Figure 1. Gate 15 in the hall of 77. Four goats have opened it, and there are two bowls.](figs/01-en.svg)

::: {.verse}
**Two Bowls**

| "Two bowls for each gate," said the man with the salt.
| "If more of them come, it is somebody's fault."
| Then four of them came, and they stood in a row,
| And none of the four had a reason to go.
|
| Thirteen and her mirror, and twenty with hers,
| Eight horns and four beards and a number of furs.
| The rule is all right in a hall that is prime.
| Go back to the shop, sir, while there is still time.
:::

## One call, two halls

Oliver checked his sum. In the first tale we saw why a gate has no more than two callers, and the reason used a prime: a prime that divides a product divides one of the factors. But $77=7\cdot11$ is not a prime. So the reason does not hold here. This does not yet explain the four.

Alice put her ear to the wall. The hall of 77 is one large room, but it sounds like two. If $77$ divides a number, then $7$ divides it and $11$ divides it. And if $7$ and $11$ both divide a number, then $77$ divides it, because $7$ and $11$ have no common divisor except $1$. So the question about $77$ falls into two small questions:

$$x^2\equiv15\pmod{77}\quad\text{means}\quad x^2\equiv1\pmod7\;\text{ and }\;x^2\equiv4\pmod{11}.$$

For $15$ leaves $1$ by $7$, and $4$ by $11$. In the hall of 7 gate 1 has the callers $1$ and $6$. In the hall of 11 gate 4 has the callers $2$ and $9$. Now a goat must be right in both halls at once. She can choose freely on each side, and that makes $2\cdot2=4$ ways.

| | leaves 2 by 11 | leaves 9 by 11 |
|---|---|---|
| **leaves 1 by 7** | 57 | 64 |
| **leaves 6 by 7** | 13 | 20 |

Can two goats make the same choice? No. Their numbers would differ by a multiple of $77$, and from $0$ to $76$ there is no room for that. And each choice has a goat, for there are $7\cdot11=77$ choices and $77$ numbers. This is the **Chinese remainder theorem** for $77$. We borrow it for all other sizes. So there are these four goats and no fifth.

![Figure 2. The numbers from 0 to 76. The row is the remainder by 7, the column the remainder by 11. The two full rows and the two full columns cross in four places.](figs/02-en.svg)

This is what we mean by a cave made of caves. A call into the hall of 77 is a call into the hall of 7 and into the hall of 11 at the same time.

## One shut side is enough

Four callers, or two, or how many? Take gate 5. In the hall of 11 it opens, for $4$ and $7$. In the hall of 7 gate 5 is shut. A goat for gate 5 in the hall of 77 would have to be right on both sides, and on one side nobody is right. So nobody comes.

![Figure 3. Gate 5 in the hall of 77. One of its two sides is shut, and so it stays shut.](figs/03-en.svg)

A gate of the hall of 77 opens only if both sides open. We look only at the $60$ gates whose numbers have no common divisor with $77$. On each side half of the gates open, and so a quarter open here, $15$ gates, with four callers each. This is what happened in the hall of 15 in the first tale, where gate 4 had four callers and gate 1 too.

Now we can count the bowls. In front of the $15$ gates stand $15\cdot4=60$ goats. The other $16$ goats have numbers that $7$ or $11$ divides. Take goat 14. In the hall of 7 her number is $0$, and there only $0$ has the square $0$, so on this side she has no second choice. In the hall of 11 she is $3$, and there are two choices. So her gate, which is gate 42, has $1\cdot2=2$ callers, $14$ and $63$. The $16$ goats stand two by two in front of $8$ more gates. Together that makes $60+16=76$ bowls, one for each goat. Alice pointed out that he could have had this without a sum, for each goat opens one gate and has one mouth.

For gates whose number has no common divisor with the size it goes on like this. With three different odd primes there are eight callers or none, with four primes sixteen or none. The numbers of callers on the sides are multiplied.

## The same prime twice

And the hall of 25? Oliver took it for two halls of 5, and expected four callers. But the reason with the two sides needed two numbers without a common divisor, and $5$ and $5$ have one. A number that $5$ divides, and $5$ divides once more, need not be divisible by $25$.

So look at one example. Who calls gate 24, which is the last gate, $-1$? In the hall of 5 the callers of $-1$ are $2$ and $3$. A caller in the hall of 25 must also be right in the hall of 5. So he is $2$ or $3$ there, and for $2$ there are five candidates, $2+5t$:

| $t$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Candidate $2+5t$ | 2 | 7 | 12 | 17 | 22 |
| Its square modulo 25 | 4 | 24 | 19 | 14 | 9 |

![Figure 4. The caller 2 in the hall of 5 has five candidates above him in the hall of 25. Exactly one of them, 7, opens gate 24.](figs/04-en.svg)

Exactly one is right, $7$, and its mirror image is $18$. It is no accident. The square is $(2+5t)^2=4+20t+25t^2$, and modulo $25$ the last piece vanishes. Each step of $t$ adds $20$, and in five steps we meet $4$, $24$, $19$, $14$ and $9$. These are all the numbers below $25$ that leave $4$ by $5$, and $24$ is one of them. So each caller goes up to the hall of 25 in exactly one way.

The next floor is the hall of 125. Above $7$ stand the candidates $7+25t$, and the middle piece of the square is $350t$. Modulo $125$ each step adds $100$, and again five steps meet five different numbers. So exactly one candidate is right, $57$ for gate 124, and it goes on like this from floor to floor. This is called **lifting** a root, and the rule behind it is known as Hensel's lemma. For a power of an odd prime there are two callers or none, as for the prime itself, if the prime does not divide the number of the gate.

## Two is different

With the prime $2$ the lifting breaks. Take the caller $1$ of gate 1 in the hall of 4 and lift him to the hall of 8. There are two candidates, $1$ and $1+4=5$. If the lifting worked as before, one of them would open gate 1 and the other gate 5. But $5^2=25$ leaves $1$ by $8$, just as $1^2$ does. Both open gate 1, and nobody opens gate 5. The reason is the middle piece of $(1+4t)^2=1+8t+16t^2$. It has a factor $2$ of its own, and so it is $8t$ and vanishes modulo $8$. A step of $t$ changes nothing.

Now look at the whole hall of 8. Every odd number is $2m+1$, and its square is $4m(m+1)+1$. One of the two neighbours $m$ and $m+1$ is even. So $8$ divides $4m(m+1)$, and every odd square leaves $1$. The callers $1$, $3$, $5$ and $7$ all stand at gate 1, and the gates 3, 5 and 7 have nobody.

![Figure 5. The callers of gate 1 in the halls of 2, 4, 8, 16 and 32. From 8 on there are four. The grey fields only make counting easier.](figs/05-en.svg)

From the hall of 8 on it stays like this: an odd gate opens exactly if its number leaves $1$ by $8$, and then it has four callers. In the hall of 32 these are the gates 1, 9, 17 and 25. (A program checked this for the halls up to 128. For all the larger ones we take it on trust here.)

So here are the bowls, for gates whose number has no common divisor with the size.

| Part of the size | Callers if it opens | When does it open? |
|---|---|---|
| a power of an odd prime $p$ | 2 | if the gate opens in the hall of $p$ |
| 2 | 1 | always |
| 4 | 2 | if the gate leaves 1 by 4 |
| 8, 16, 32, ... | 4 | if the gate leaves 1 by 8 |

Multiply over all the parts. For $120=8\cdot3\cdot5$ gate 1 needs $4\cdot2\cdot2=16$ bowls.

## Callers with an equation

Goat 6 of the hall of 11 came with a slip of paper. On it stood $x^2+3x+1\equiv0$, and she wanted to know if she solves it, and who else does. This is no plain square, but one can make a square of it. Multiply by $4$ and add what is missing:

$$4(x^2+3x+1)=(2x+3)^2-5.$$

So $2x+3$ must be a caller of gate 5, and these are $4$ and $7$. From $2x+3\equiv4$ we get $2x\equiv1$. One cannot cut $1$ in two, but in this hall $1$ is the same as $12$, and so $x=6$. From $2x+3\equiv7$ we get $2x\equiv4$ and $x=2$. It was goat 6 and goat 2.

![Figure 6. The square with the side 2x + 3 has four pieces. Without the 5 small squares it is 4 times the equation.](figs/06-en.svg)

This is called **completing the square**. It works for each $ax^2+bx+c\equiv0$ in the hall of an odd prime $p$ that does not divide $a$. Multiply by $4a$, and the same picture gives

$$4a(ax^2+bx+c)=(2ax+b)^2-(b^2-4ac).$$

So the gate to ask is $D=b^2-4ac$. For the slip of goat 6 this is $9-4=5$. If the gate opens, there are two solutions, if it stays shut, there are none, and if $D\equiv0$, there is one. So in such a hall every equation of degree two is a question about a gate.

## What four goats can give away

Back at gate 15, Alice looked at goats 13 and 57. Both squares leave $15$, so $77$ divides $57^2-13^2=(57-13)(57+13)=44\cdot70$. But $77$ divides neither $44$ nor $70$. So its prime factors are spread over the two: the greatest common divisor of $44$ and $77$ is $11$, and that of $70$ and $77$ is $7$. This works for large numbers too, because Euclid's old method finds a greatest common divisor quickly. Two callers of one gate that are no mirror pair **break the number into factors**.

![Figure 7. The four callers of gate 15. The two mirror pairs have the sum 77. Any other two of them have a difference that gives a factor of 77.](figs/07-en.svg)

For $77$ nobody needs this. But take the product of two secret primes with hundreds of digits each. As of December 2026, no fast method is known for finding the two factors with an ordinary computer. So there is also none known for finding all four callers of a gate, for such a method would give the factors. Whoever knows the two primes finds the callers easily: on each side with the method of the last tale, and then put together. One can keep a secret in such a hall, and people do.

Gunnakarr bought one bowl for each goat and painted the bell numbers on them. He did not ask how many goats fit in front of gate 1 in the hall of 120.

## The road so far

![Figure 8. The steps of the tale.](figs/08-en.svg)

::: {.verse}
**The Thin Wall**

| One call, and it rings in the hall number seven,
| The same call is heard in the hall of eleven,
| And only if both of them open a door
| Will anyone enter, and then there are four.
|
| A prime that is odd, when you square it, stays tame:
| Each caller moves up, and the count is the same.
| But two is peculiar. In eight you will see
| Four callers for one, and nobody for three.
|
| And if you know four that have rung for one gate,
| Take two (not a pair), and subtract, and then wait:
| The number is broken. So hide, if you're wise,
| A secret in two primes of very great size.
:::

Now we know who calls, and how many. But if one walks along the gates of a hall of a prime and only listens, open, open, shut, open, it sounds like a coin that somebody throws. Is there any order in it, and how long can one walk before the first gate stays shut?

## The mathematical secret

> **Different parts.** Let $n=p_1^{k_1}\cdots p_r^{k_r}$ with different primes, and let $d$ have no common divisor with $n$. Then the number of solutions of $x^2\equiv d\pmod n$ is the product of the numbers of solutions modulo the parts $p_i^{k_i}$.
>
> **Odd parts.** For an odd prime $p$ that does not divide $d$, $x^2\equiv d\pmod{p^k}$ has two solutions if $d$ is a quadratic residue modulo $p$, and none if it is not.
>
> **Parts with 2.** Let $d$ be odd. Modulo $2$ there is one solution. Modulo $4$ there are two if $d\equiv1\pmod4$, and none if not. Modulo $2^k$ with $k\ge3$ there are four if $d\equiv1\pmod8$, and none if not.
>
> **Every quadratic equation.** Let $p$ be an odd prime that does not divide $a$, and $D=b^2-4ac$. Then $ax^2+bx+c\equiv0\pmod p$ has exactly $1+\left(\frac Dp\right)$ solutions.
>
> **Roots and factors.** If $x^2\equiv y^2\pmod n$, but $x\not\equiv y$ and $x\not\equiv-y$, then the greatest common divisor of $x-y$ and $n$ is a factor of $n$ that is neither $1$ nor $n$.

The Legendre symbol $\left(\frac Dp\right)$ is $1$, $-1$ or $0$, and it is not a fraction. The sign $\not\equiv$ means that the two numbers do not leave the same remainder.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two sides | Two rows and two columns cross four times | To count the callers modulo a product |
| One shut side | Gate 5 of the hall of 77 | To see at once that there is no solution |
| Lifting | Five candidates above 2, and one is right | To go from $p$ to its powers |
| The prime 2 | Four odd goats at gate 1 | To be careful with even sizes |
| Completing the square | A square with the side $2x+3$ | To solve every quadratic equation |
| Two callers, no pair | 57 − 13 = 44 and 77 share 11 | To break a number into factors |

## Think about it

1. How many callers has gate 1 in the hall of 35? Find them, and get a factor of $35$ from two of them.
2. Does $x^2+x+1\equiv0$ have solutions in the hall of 7? Find them.
3. The callers of gate 2 in the hall of 7 are $3$ and $4$. Lift $3$ to the hall of 49.

::: {.answers}
**Answers.** 1. Four: $1$, $6$, $29$ and $34$. The callers $6$ and $1$ are no pair, and $6-1=5$ is a factor of $35$. 2. $D=1-4=-3\equiv4$, and gate 4 has the callers $2$ and $5$. From $2x+1\equiv2$ we get $x=4$, and from $2x+1\equiv5$ we get $x=2$. 3. $(3+7t)^2=9+42t+49t^2$. For $t=1$ this is $100=2\cdot49+2$. So the caller is $10$.
:::

## History notes

**Heads or tails by telephone.** In 1981 Manuel Blum described how two people can toss a coin on the telephone although they do not trust each other. In his story a different Alice and a man called Bob have just divorced, live in different cities and want to decide who gets the car. One of them makes a large number out of two secret primes, and square roots modulo this number take the place of the coin. A root that is no mirror image of the other gives away the factors, and so nobody can turn the coin over later. All this is safe as long as factoring is hard. It is the four goats, but with a car.

*Source: Manuel Blum, "Coin Flipping by Telephone: A Protocol for Solving Impossible Problems", 1981.*
