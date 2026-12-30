---
title: The Way Back from the Echo
form: 2
quote: "I asked the cave who had called. Somebody, it said, times somebody."
by: "Gunnakarr, at breakfast"
---

In the morning gate 5 of the hall of 41 stood open, the straw behind it was eaten, and nobody had seen anything. "It was one of you," said Gunnakarr. He has forty goats, and each has a bell around her neck with a number from 1 to 40. At night they sometimes ring their number into the hall. The hall squares the number and keeps the remainder modulo $41$, and the gate with this remainder opens. So whoever rang had a number whose square leaves $5$.

It was not the first time. The night before it had been gate 2 of the hall of 23.

Oliver took a notebook, for he had read about detectives. He wanted to ask all the goats, one by one. Alice did not want to ask anybody. A gate has two callers, a number and its mirror image. Can one not work out the two suspects from the echo alone?

![Figure 1. The morning in the hall of 41. Gate 5 is open, and the goats have numbers on their bells.](figs/01-en.svg)

::: {.verse}
**The Hearing**

| "It wasn't me," said number one,
| "I opened one, and I was done."
| "It wasn't me," said number two,
| "My gate was four, the whole night through."
|
| "Not I," said three, "I rang for nine."
| Said four, "Sixteen, that gate was mine."
| Thirteen said nothing. She chewed hay
| And looked, politely, the other way.
:::

## The easy half of the halls

Start with the older case, the hall of 23 and the echo $2$. We know from the test of the second tale that a gate $a$ opens if half of the round brings it to $1$. Here half of the round is $11$ steps, so $2^{11}\equiv1\pmod{23}$. Now multiply both sides by $2$:

$$2^{12}\equiv2\pmod{23}.$$

And $12$ is an even number. So $2^{12}$ is the square of $2^6$, and this $2^6$ is a caller. It is $64=2\cdot23+18$. The caller was $18$, or its mirror image $5$. Check it: $18^2=324=14\cdot23+2$. Both goats said that they had been asleep.

![Figure 2. Twelve factors 2 in the hall of 23. Eleven of them make 1, so all twelve make 2. Two equal halves make a square.](figs/02-en.svg)

This is the whole trick. An open gate has the number $a$, and $a$ is $a\cdot1$. In the hall this $1$ is a power of $a$, and with it the number of factors becomes even. It works in the hall $p$ if one more than half of the round, $\frac{p-1}{2}+1=\frac{p+1}{2}$, can be cut in two. These are the halls that leave $3$ by $4$, and there the caller is $a^{(p+1)/4}$.

The trick does not notice if the gate is shut. Take $5$ in the hall of 23. The power $5^6$ is $8$, and $8^2=64$ leaves $18$, which is $-5$ and not $5$. So always square the answer and look.

## A try that is wrong by nine

Now the hall of 41 and the echo $5$. Half of the round is $20$, and one more is $21$. This cannot be cut in two. Oliver put the pencil down, but perhaps a shorter piece of the round will do. Halve the $40$ steps of the whole round as often as it goes: $40$, $20$, $10$, $5$. We stop at $5$, because $5$ is odd. And one more than an odd number is even, so six factors can be cut into two equal halves. Let us act as if $5^5$ were $1$, and take $x=5^3$. Then

$$x^2=5^6=5\cdot5^5.$$

If $5^5$ were $1$, then $x^2$ would be $5$, and $x$ would be a caller. But $5^5=3125=76\cdot41+9$ leaves $9$. So this is what we have:

$$x=5^3=125\equiv2,\qquad x^2=4\equiv5\cdot9\pmod{41}.$$

We wanted $x^2\equiv5$ and got $5\cdot9$. Oliver wanted to rub it out. But a wrong try is worth keeping if one knows by how much it is wrong. This one is wrong by the factor $9$, and the $9$ is the power $5^5$ that we took for $1$. We call it the **error factor**. If we find a number $u$ with $9\cdot u^2\equiv1$, then $x\cdot u$ is a caller, because its square is $5\cdot9\cdot u^2\equiv5$.

| Try | Its square | Error factor |
|---|---|---|
| 2 | 4 | 9 |
| 2 · u | 4 · u · u | 9 · u · u, and this should be 1 |

Have we only changed one riddle for another? No, for $9$ is not any number. Square it: $81\equiv-1$. Square again: $1$. It is back at $1$ after a few squarings, because $9^4=5^{20}\equiv1$. Numbers that do this are rare. After three squarings a number has become its eighth power, and an equation of degree $8$ has at most $8$ solutions modulo a prime. So in this hall there are at most eight numbers whose eighth power is $1$, and $9$ is one of them.

## The gate that never opens helps

To see these numbers in order, we need a gate that is shut. Gate 3 is shut in the hall of 41. Raise $3$ to the same power as before, $3^5=243\equiv38$, and let $38$ walk:

| Step | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Power of 38 | 1 | 38 | 9 | 14 | 40 | 3 | 32 | 27 | 1 |

After $8$ steps it is back at $1$. It is not back earlier, and the reason is that gate 3 is shut. Halfway, after $4$ steps, stands $38^4=3^{20}$, and this is $-1$, because the test gives $-1$ for a shut gate. Suppose that the walk were back at $1$ after fewer than $8$ steps. Then it would go in equal small rounds, and $8$ steps would be a whole number of them. A small round would have $1$, $2$ or $4$ steps, and in each case the walk would stand at $1$ after $4$ steps. But it stands at $-1$ there.

So the walk makes a dial with exactly eight different places. At most eight numbers have the eighth power $1$, and here are eight of them. There are no others, and so the error factor must be on the dial. There it is, on place $2$.

![Figure 3. The dial of eight. The error factor 9 stands at place 2. It needs 6 more steps to come to 1, and the caller gets half of them.](figs/03-en.svg)

From place $2$ to the end there are $6$ steps. Let the try go half of them, $3$ steps. That means: multiply it by $38^3\equiv14$. Then its square goes $6$ steps, and the error factor comes to $1$. The new try is a caller:

$$2\cdot14=28,\qquad28^2=784=19\cdot41+5.$$

The two suspects are $28$ and $41-28=13$. Goat 28 had slept in the village that night. Goat 13, the oldest of all, had a piece of straw in her beard.

What would we have done if the error factor stood on an odd place? Nothing could be cut in half then. But this cannot happen. At place $k$ stands $38^k$, and its fourth power is $(38^4)^k=(-1)^k$. For the error factor the fourth power is $5^{20}\equiv1$, because gate 5 is open. So $k$ is even. The open gate gives the even place, and the shut gate gives the dial.

With an open gate the dial is too small. The test gives $1$ for an open gate, and so its walk is back at $1$ after $4$ steps at the latest. Gate 2 is open here, and $2^5=32$ walks $32$, $40$, $9$, $1$. On this dial $9$ stands at place $3$. One step is missing, and one step cannot be cut in half.

![Figure 4. The walk of 32 has only four places. The error factor stands at place 3, and the one missing step has no half.](figs/04-en.svg)

## When the dial is too large to look at

Eight places can be written down. But if $p-1$ can be halved a hundred times, the dial has more places than there are grains of sand on a beach. Then one does not search for the place. One repairs the try in rounds, and each round brings the error factor nearer to $1$.

Count how many squarings bring the error factor to $1$. For $9$ it is two: first $-1$, then $1$. The last number before the $1$ is always $-1$, because gate 1 has only the callers $1$ and $-1$.

Now we look for a helper on the walk of the shut gate. We want a number $b$ whose square $b^2$ also needs exactly two squarings. The number $38$ needs three, for it goes to $9$, to $-1$ and to $1$. So we take $b=38$, and $b^2\equiv9$ needs two. The new try is $x\cdot b$. Its square is $x^2\cdot b^2$, and so the new error factor is the old one times $b^2$.

Why is the new error factor better? Square it once. The old error factor goes to $-1$, and $b^2$ goes to $-1$ as well. The product goes to $(-1)\cdot(-1)=1$. So the new error factor needs one squaring at most, and the old one needed two. Then we do the same again, with a new $b$. Now $b^2$ must need one squaring, so $b$ must need two, and $38^2\equiv9$ is such a number. We stop when the error factor is $1$.

| Round | Take $b$ | Try $x$ | Error factor | Squarings to 1 |
|---|---|---|---|---|
| start | | 2 | 9 | 2 |
| 1 | 38, and b · b ≡ 9 | 2 · 38 ≡ 35 | 9 · 9 ≡ 40 | 1 |
| 2 | 9, and b · b ≡ 40 | 35 · 9 ≡ 28 | 40 · 40 ≡ 1 | 0 |

![Figure 5. The two rounds. Each one multiplies the try by b and the error factor by b · b. It takes at least one squaring away from the error, and at 0 the caller is found.](figs/05-en.svg)

This is the **Tonelli-Shanks algorithm**. If $p-1$ can be halved $s$ times, then $s-1$ rounds are enough. The error factor is $a^q$, and $q$ is the odd part of $p-1$. After $s-1$ squarings it has become $a$ to half of the round, and for an open gate this is $1$. So it needs at most $s-1$ squarings at the start, and each round saves at least one. In the hall of 41, $s$ is $3$, and there were two rounds. For a prime with hundreds of digits a computer needs a moment.

## A little luck

One thing is still missing. Who tells us a shut gate? By the last tale, gate 2 is shut if $p$ leaves $3$ or $5$ by $8$. But $41$ leaves $1$, and gate 2 is open.

Oliver closed his eyes and pointed at a gate. He meant it as a joke, but this is the method. Half of all gates are shut, and the test of the second tale says in a moment which kind it is. On average one needs two tries. It is like a coin: a hundred throws show heads about fifty times, and that is one time in two throws. To miss twenty times in a row happens about once in a million.

![Figure 6. The forty gates of the hall of 41. Half of them are shut, so a finger on any place finds a shut gate every second time on average.](figs/06-en.svg)

It is a strange place for luck. The question has nothing to do with chance, and the answer at the end is certain, for one can square it. As of December 2026, no proof is known for a method that needs no luck and is fast for every gate in every hall. Mathematicians expect that such a method exists: the first shut gate seems never to be far away. How far is a question for the last tale of this chapter.

## The road so far

![Figure 7. The steps of the tale.](figs/07-en.svg)

::: {.verse}
**Keep the Wrong Try**

| A try that is wrong is a try you should keep,
| It's out by a factor of nine.
| A gate that stays shut, where a goat cannot sleep,
| Will help you to put it in line.
|
| The shut gate's own dial has the nine at place two,
| And six more will bring it to one.
| The caller goes three, which is half, and you're through:
| Now square it, and look: it is done.
|
| And if the great dial's too large to be seen,
| Take some of the trouble away,
| And some of the rest, till the factor is clean.
| (Thirteen has confessed, by the way.)
:::

Gunnakarr gave goat 13 a longer rope and a smaller bell. Then he remembered the hall of 77, higher up, where on some mornings four different goats blame each other for one and the same gate. Four? The size of that hall is $7\cdot11$.

## The mathematical secret

> **Easy primes.** Let $p\equiv3\pmod4$ be a prime and $a$ a quadratic residue modulo $p$. Then $x=a^{(p+1)/4}$ solves $x^2\equiv a\pmod p$.
>
> **Tonelli-Shanks.** Let $p$ be an odd prime, $p-1=2^sq$ with $q$ odd, and let $a$ be a quadratic residue. Put $x=a^{(q+1)/2}$ and $t=a^q$. Then $x^2\equiv a\,t$. Let $z$ be a quadratic nonresidue and $c=z^q$. The powers of $c$ are $2^s$ different numbers, and $t$ is an even power of $c$. If $t\equiv c^{2k}$, then $x\cdot c^{-k}$ is a root of $a$.
>
> **Rounds.** One finds the correction in at most $s-1$ rounds. Each round lowers the number of squarings that bring $t$ to $1$.
>
> **The nonresidue.** Half of the numbers $1,\dots,p-1$ are nonresidues, so a number chosen by chance is one in two tries on average.

Here $c^{-k}$ means: divide by $c^k$ modulo $p$. On the dial it is a walk of $k$ steps backwards. For $41$ we have $s=3$, $q=5$, $c=38$ and $t=9=c^2$, and one step back from the start is place $7$. There stands $27$, and $2\cdot27\equiv13$ is the other suspect.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| One more than half | Twelve factors in two bundles of six | To find the root at once if $p$ leaves 3 by 4 |
| Error factor | A try that is wrong by 9 | To keep a wrong try and repair it |
| The dial of a shut gate | Eight places, and 9 on an even one | To halve the way that is missing |
| Rounds | One squaring less each time | To repair without looking at a large dial |
| Luck | A finger on a gate, eyes closed | To find a nonresidue fast |

## Think about it

1. Gate 2 is open in the hall of 31. Who are its two callers?
2. In the hall of 13 the echo is $3$. The odd part of $12$ is $3$, so the try is $3^2$. What is the error factor?
3. In the hall of 13 the echo is $10$, and the try is $10^2\equiv9$. The error factor is $10^3\equiv12$. Gate 2 is shut, and $2^3=8$ walks $8$, $12$, $5$, $1$. Repair the try.

::: {.answers}
**Answers.** 1. $31$ leaves $3$ by $4$, so take $2^{32/4}=2^8=256\equiv8$. And $8^2=64=2\cdot31+2$. The callers are $8$ and $23$. 2. $3^3=27\equiv1$. The try is right at once: $9^2=81=6\cdot13+3$. 3. The error factor $12$ is at place $2$ of a dial with $4$ places. It needs $2$ more steps, so the caller gets one: $9\cdot8=72\equiv7$. And $7^2=49=3\cdot13+10$.
:::

## History notes

**An old procedure and a new one.** The method of this tale has two names. Alberto Tonelli had found the procedure first, and Daniel Shanks, who lived from 1917 to 1996, changed it so that the error factor is carried along and repaired. Ezra Brown tells this in an article with a title made of numbers. He calls the thing that we call error factor a "fudge factor", a word for a number that one puts in to make a sum come out right. He also tells that by Shanks's count the first try is already right for two thirds of the cases.

*Source: Ezra Brown, "Square Roots from 1; 24, 51, 10 to Dan Shanks", College Mathematics Journal 30, 1999.*

**A root in a signature.** Many computers sign messages with a method called Ed25519. To save space, only one coordinate of a point is sent, with one bit more, and the receiver has to find the other one. This is a square root modulo a prime that leaves $5$ by $8$. The rule from 2017 says: work out one power as a first try. If its square is right, take it. If its square is wrong by the factor $-1$, multiply by $2^{(p-1)/4}$. Otherwise there is no root, and the message is refused. The third case is a shut gate.

*Source: Simon Josefsson and Ilari Liusvaara, "Edwards-Curve Digital Signature Algorithm (EdDSA)", RFC 8032, 2017.*
