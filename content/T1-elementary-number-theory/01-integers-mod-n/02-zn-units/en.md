---
title: Who Can Be Undone
form: 2
quote: "It is my coat. I know it by the button that is not there."
by: "a gentleman, to a heap of four coats"
---

Karrdom looks after the ropes of all the bells, and he is as broad as two coats. When he comes in from the rope loft it gets dark in the entrance hall of the tower. That evening twelve wet guests were standing there, with tickets from $0$ to $11$, and in the middle stood a round coat stand with twelve hooks, also from $0$ to $11$.

Two people who arrive one after the other should not fight with their sleeves at the same place. So Karrdom had a rule for coats. *Multiply your ticket by 5 and hang your coat on that hook. After hook 11 comes hook 0 again.* Guest $1$ went to hook $5$ and guest $2$ to hook $10$. Guest $3$ came to $15$, which is hook $3$. Everybody had room, and at the end there was one coat on each hook.

Then a lady pointed at hook $8$ and asked who was dripping on her shoes. Karrdom put his hand on his belt, which has eleven knots in it, and thought slowly. The rule leads from the guest to the hook. Is there also a rule that leads from the hook back to the guest?

## The way back from hook eight

"Divide by five," said Oliver. But eight fifths is not a hook. Alice tried it with the few steps she had. Hook $5$ belongs to guest $1$, and if she multiplied $5$ by $5$ again, she got $25=2\cdot12+1$. That is place $1$. The second multiplication had undone the first one. She did the same with hook $8$: $5\cdot8=40=3\cdot12+4$. The coat belonged to guest $4$.

It is no accident of the number $8$. Whoever multiplies by $5$ twice has multiplied by $25$, and $25\equiv1\pmod{12}$. So each guest comes back to his own ticket. Two numbers $a$ and $b$ with $ab\equiv1\pmod n$ are called **inverse** to each other. A number that has an inverse is called a **unit** modulo $n$. A unit is a multiplication that can be undone, and to undo it one multiplies once more.

The way back does not have to be the same number. At seven places, $3\cdot5=15\equiv1$, so there $5$ undoes $3$. A second way back cannot exist. Suppose that $b$ and $c$ both undo $a$, and look at the product $b\cdot a\cdot c$. If one begins with $b\cdot a$, which is $1$, then $c$ is left. If one begins with $a\cdot c$, which is $1$ too, then $b$ is left. It is one and the same product, and so $b\equiv c$.

## Three heaps

Oliver found $5$ a tiring number. He proposed $4$ for the next evening, because it is smaller and one has less to walk.

![Figure 1. The coat stand under two rules. The hooks are in the circles, and the tickets of the coats stand outside.](figs/01-en.svg)

| Ticket | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Hook, times 5 | 0 | 5 | 10 | 3 | 8 | 1 | 6 | 11 | 4 | 9 | 2 | 7 |
| Hook, times 4 | 0 | 4 | 8 | 0 | 4 | 8 | 0 | 4 | 8 | 0 | 4 | 8 |

There were three heaps with four coats each, and nine empty hooks. Karrdom said "hm", and that took him some time. On hook $8$ hung the coats of the guests $2$, $5$, $8$ and $11$. No rule could tell from the number $8$ which of the four was meant. The multiplication by $4$ had thrown this away. One gentleman found his own by a missing button. The other three went on looking.

::: {.verse}
**The Lost Coat**

| I hung my coat by number four,
|     The number seemed so fine,
| And when I came to ask once more
|     Four hung there, just like mine.
|
| For four had put them on a pile,
|     Four dripping coats, one hook.
| By five it takes a little while,
|     But I know where to look.
:::

## The step that reaches hook one

Why does $5$ work and $4$ not? Karrdom took a rope and tied it from hook to hook, always the same number of hooks further, until he was back at $0$.

![Figure 2. A rope from hook to hook at twelve hooks. With steps of 5 it touches all twelve. With steps of 4 or 3 it closes early and misses hook 1.](figs/02-en.svg)

An inverse of $a$ is a number of steps, each $a$ hooks long, that ends on hook $1$. So the whole question is whether the rope touches hook $1$. The steps of $4$ go from a multiple of four to a multiple of four, and a round of $12$ is a multiple of four as well. They never leave the hooks $0,4,8$. In the same way, if $a$ and $n$ share a divisor $d$ greater than $1$, all steps stay on the multiples of $d$, and hook $1$ is not one of them.

The number $5$ shares no divisor with $12$ except $1$. If two guests $j$ and $k$ met on one hook, $12$ would divide $5\cdot(j-k)$. By the rule of the first return, from the round table of the last tale, $12$ would then divide $j-k$, and the two would be one guest. Therefore all twelve hooks are used, and hook $1$ is among them. This argument asks only that $a$ and $n$ have no common divisor except $1$. Then $a$ is a unit, and otherwise it is not.

Small numbers are no better than large ones. At twelve hooks $2$, $3$ and $4$ are lost, and $11$ is a unit: it is one hook back, and $11\cdot11=121\equiv1$.

## A one or a nought

Alice looked for the units in the multiplication table of the twelve hooks. She marked each $1$ and each $0$.

![Figure 3. Products at twelve hooks. The rows of 1, 5, 7 and 11 have one 1 and no 0. All other rows have a 0 and no 1.](figs/03-en.svg)

In each row she found the one or the other, but never both. A number that makes $0$ with another number, neither of them being $0$, was called a zero divisor at the round table of the last tale. So each hook except $0$ is a unit or a zero divisor, and it is never both. If $ab\equiv0$ and $a$ can be undone, undo it, and $b\equiv0$ is left. If $a$ is not a unit, it shares a divisor $d>1$ with $n$. Then $n/d$ steps of $a$ make whole rounds, as three steps of $4$ do here.

The number of units modulo $n$ is written $\varphi(n)$ and said "phi of $n$". Oliver expected that at a large coat stand nearly all steps are good. He counted.

| Hooks $n$ | 7 | 8 | 10 | 12 | 20 | 29 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Units $\varphi(n)$ | 6 | 4 | 4 | 4 | 8 | 28 | 8 |

At $29$, a prime number, all steps except $0$ are good. One hook more, and only eight are left, because $30$ is divisible by $2$, $3$ and $5$ and loses the multiples of all three.

## Four coats change places

Units stay among themselves. Whoever multiplies by one unit and then by another can go back: he undoes the last one first, as one takes off the coat before the jacket. So a product of units is a unit. Karrdom hung only the coats $1,5,7,11$ on their own hooks and then moved each of them by the rule times $5$.

![Figure 4. The four units at twelve hooks, and where the rule times 5 sends them. The same four hooks are used.](figs/04-en.svg)

The coats went to $5,1,11,7$. These are the same four hooks in a new order. So the product of the four numbers is the same before and after:

$$(5\cdot1)\cdot(5\cdot5)\cdot(5\cdot7)\cdot(5\cdot11)\equiv1\cdot5\cdot7\cdot11\pmod{12}$$

On the left there are four extra fives. The product $1\cdot5\cdot7\cdot11$ is a unit, so one can undo it on both sides, and what remains is $5^4\equiv1$. With another modulus and another unit $a$ the same thing happens to $\varphi(n)$ coats. This is **Euler's theorem**: $a^{\varphi(n)}\equiv1\pmod n$ for each unit $a$. If the number of hooks is a prime $p$, then all $p-1$ hooks except $0$ are units, and it says $a^{p-1}\equiv1\pmod p$. This case has a name of its own, **Fermat's little theorem**.

Karrdom had a use for it at once. In the rope loft a clockwork turns a wheel with thirty notches, and he has to write the notch in his book. The wheel stood at notch $1$ when he took up his work, and each evening it goes on to seven times the notch of the day before. This was $2026$ evenings ago. For most of that time there has been a beam before the numbers, and the book is empty. Now $\varphi(30)=8$, so eight evenings change nothing. Since $2026=8\cdot253+2$, only two evenings count, and $7^2=49\equiv19$. Oliver crept under the beam with a candle. It was notch $19$.

The theorem names a number of steps after which one is certainly home. One may be there earlier. At the wheel, four evenings are enough, since $7^4\equiv19\cdot19=361\equiv1\pmod{30}$. And without a unit there is no promise. At twelve hooks the powers of $2$ are $2,4,8,4,8$ and so on, and $1$ never comes.

How does one find the number that undoes another? So far only by trying: multiply by $1$, $2$, $3$ and so on until a $1$ comes. At twenty hooks this is soon done. Alice did it on the wall, so that Karrdom need not. Her plan joins $3$ with $7$, because $3\cdot7=21$, and $13$ with $17$, because $13\cdot17=221=11\cdot20+1$. For a stand with ninety-seven hooks one would like a quicker way. There is one, and the seventh tale has it.

![Figure 5. At twenty hooks there are eight units. A line joins each number with its inverse. The numbers with a ring undo themselves.](figs/05-en.svg)

## The road so far

![Figure 6. From the coat stand to Euler's theorem.](figs/06-en.svg)

::: {.verse}
**The Way Back**

| Some steps will call at every hook,
|     And so they come to one.
| There you can read, as in a book,
|     How all of it's undone.
|
| And some step over what you seek
|     And come back round to nought.
| You may go on for half a week
|     And not find what you sought.
:::

Oliver did not want his rule to have been good for nothing. Suppose, he said, that somebody asks for the coats on hook $8$. Then there are four answers. And whoever asks for a coat on hook $6$ can be told at once that there is none. Which questions can a step answer that cannot be undone, and how many answers does it give?

## The mathematical secret

> **Units.** A whole number $a$ is a unit modulo $n$ if there is a $b$ with $ab\equiv1\pmod n$. Then $b$ is the inverse of $a$. It is written $a^{-1}$, and modulo $n$ there is only one.
>
> **Which numbers are units.** $a$ is a unit modulo $n$ exactly when $\gcd(a,n)=1$.
>
> **Unit or zero divisor.** For $n\ge2$, each class except $0$ is a unit or a zero divisor, and never both.
>
> **Counting.** $\varphi(n)$ is the number of units among the $n$ classes. Products and inverses of units are units. A set with exactly one number from each class of units is called a reduced residue system.
>
> **Euler's theorem.** If $\gcd(a,n)=1$, then $a^{\varphi(n)}\equiv1\pmod n$.
>
> **Fermat's little theorem.** If $p$ is a prime and does not divide $a$, then $a^{p-1}\equiv1\pmod p$.

How to read the signs: $a^{-1}$ is said "the inverse of $a$". Here it is a whole number, or its class, and never a fraction. The sign $\gcd(a,n)$ is the greatest common divisor. The Greek letter $\varphi$ is said "phi", and $\varphi(p)=p-1$ for a prime $p$, so that Fermat's theorem is a case of Euler's.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Unit | One coat on each hook | Know which multiplication can be undone |
| Inverse | The second step times 5 | Go back without a division |
| Greatest common divisor 1 | The rope that touches hook 1 | Test for a unit |
| Zero divisor | Three heaps of coats | See that something was lost |
| $\varphi(n)$ | Eight good hooks of thirty | Count the units |
| Euler's theorem | Four coats on the same four hooks | Shorten a very large power |

## Think about it

1. Which number undoes the multiplication by $7$ at ten hooks? And by $4$ at nine hooks? What about $6$ at nine hooks?
2. At twenty hooks, which hook is $3^{402}$?
3. Each letter of a message gets a number from $0$ to $25$, and one multiplies all numbers by $9$ modulo $26$. How does the friend read the message? Why should one not multiply by $13$?

::: {.answers}
**Answers.** 1. $7\cdot3=21\equiv1\pmod{10}$, so it is $3$. $4\cdot7=28\equiv1\pmod9$, so it is $7$. The numbers $6$ and $9$ share the divisor $3$, so nothing undoes $6$ there. 2. $\varphi(20)=8$ and $402=8\cdot50+2$, so it is $3^2=9$. 3. $9\cdot3=27\equiv1\pmod{26}$, so the friend multiplies by $3$. But $13$ and $26$ share the divisor $13$. Then each even number goes to $0$ and each odd one to $13$, and nobody can read a message with two letters.
:::

## History notes

**A name that came late.** For the number $\varphi(n)$ the letter alone is not a comfortable name. In 1846 E. Prouhet called it *indicateur* in a French journal. In 1879 J. J. Sylvester wrote: "The so-called (phi) function of any number I shall here and hereafter designate as its (tau) function and call its Totient." So he wanted to change the letter as well as the name. The letter tau did not win, and this book writes phi. But the totient has stayed as an English word. The totient of $12$ is $4$: it is the number of steps with which Karrdom can hang up coats and still find them.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor History of Mathematics Archive.*

**Twelve notes in a ring.** In Western music an octave is divided into twelve half-steps of the same size. After twelve of them the names of the notes begin again, as the hooks do. A perfect fifth is seven half-steps. If one goes up by fifths, again and again, one comes to all twelve notes before the first one returns, and musicians draw this as the circle of fifths. A perfect fourth is five half-steps, and going up by fourths gives the same circle in the other direction. The steps $7$ and $5$ are units at twelve. A step of four half-steps would give only three notes, one for each of Oliver's heaps.

*Source: "Music Theory Online", EarMaster, chapters 4.1, 4.5 and 4.7.*
