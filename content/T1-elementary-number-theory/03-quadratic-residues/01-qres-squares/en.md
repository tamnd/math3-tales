---
title: Half of the Gates Stay Shut
form: 2
quote: "I paid the carpenter for twelve squeaks. He still owes me six."
by: "Gunnakarr, in a letter that he did not send"
---

Six of Gunnakarr's twelve gates are as good as new, and he is not proud of it. Gunnakarr is the goatherd of the Bell Hills, long and thin, with a scarf that goes about thirty times around his neck, and at night his goats sleep in a cave. The first hall of the cave is called the hall of 13. It has twelve gates with the numbers from 1 to 12, and behind each gate there is dry straw.

Nobody opens these gates by hand. You call a number into the hall. The cave multiplies the number by itself, throws away as many thirteens as it can, and calls back what is left. Then the gate with that number swings open. Alice called $5$. Five times five is $25$, and one thirteen less is $12$. "Twelve," said the cave, and gate 12 squeaked.

![Figure 1. Alice calls 5. The echo is what is left of 25 when a thirteen is thrown away, and gate 12 opens.](figs/01-en.svg)

But in all the years six of the gates had never opened. The carpenter had oiled their hinges twice and sent two bills. Was it the hinges, or had nobody called the right number yet?

## All twelve calls

One evening Alice and Oliver called all the numbers from 1 to 12, one after another, and wrote down what came back.

| Call | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Echo | 1 | 4 | 9 | 3 | 12 | 10 | 10 | 12 | 3 | 9 | 4 | 1 |

Larger numbers bring nothing new. The call $18$ is one round of $13$ and then $5$, and its echo is the echo of $5$.

Oliver had expected twelve callers at twelve gates, one for each, as one expects one hat on each hook. But read the second row from both ends. It is the same forwards and backwards. Each echo comes two times, and so six gates open for two callers and the other six open for nobody.

![Figure 2. The twelve gates. Under each open gate stand its two callers. The gates 2, 5, 6, 7, 8 and 11 have none.](figs/02-en.svg)

The numbers of the open gates have a name. If $p$ is an odd prime, a remainder other than $0$ that some square leaves when it is divided by $p$ is called a **quadratic residue** modulo $p$. (Modulo $p$ says that we divide by $p$ and look at the remainder only. Residue is only a serious word for what is left over, and quadratic means that a square left it.) The remainders that no square leaves are the **quadratic nonresidues**. So modulo $13$ the residues are $1$, $3$, $4$, $9$, $10$ and $12$. The call $13$ has the echo $0$. There is no gate with the number $0$, and $0$ is neither the one nor the other.

## Why two callers share a gate

Take the callers $5$ and $8$. (A caller is anybody who calls the number, child or goat.) They belong together, because $8=13-5$. Now square $8$ in this form:

$$(13-5)^2=13\cdot13-2\cdot13\cdot5+5^2.$$

The first two pieces are made of thirteens, and the cave throws them away. Only $5^2$ is left. The same happens with every caller $x$ in every hall $p$: the squares of $p-x$ and of $x$ differ only by pieces that contain $p$. On a dial with $13$ places the two callers are mirror images, one as far before the $0$ as the other is behind it. We write $-5$ for $8$, and a square forgets the minus.

![Figure 3. The dial with 13 places. Each line joins the callers x and 13 − x, and on the line stands their echo.](figs/03-en.svg)

So twelve callers come in six pairs, and there can be at most six echoes. The carpenter can keep his oil.

There is still a hole in this. Why can two different pairs not have the same echo? Then even fewer gates would open. Look at $8$ and $5$ once more. Their squares leave the same remainder, so the difference of the squares is made of thirteens. And a difference of two squares can always be written as a product:

$$8^2-5^2=(8-5)\cdot(8+5)=3\cdot13.$$

Now take any two callers $x$ and $y$ with the same echo, $x$ the larger one. Then $13$ divides $(x-y)(x+y)$. And $13$ is a prime. A prime that divides a product divides one of the factors. (This is an old fact about primes. We borrow it here without a proof.) So $13$ divides $x-y$ or $x+y$. It cannot divide $x-y$, which is a number from $1$ to $11$. So it divides $x+y$. This sum is less than $26$, and so it is exactly $13$. The other caller can only be the mirror image.

Two callers for each open gate, and never more: twelve callers open exactly six gates. We used nothing about $13$ except that it is an odd prime. In the hall of 7 three gates open, in the hall of 19 there are nine, and in every hall $p$ it is one half of the $p-1$ gates. To find them, it is enough to call the first half of the numbers.

![Figure 4. The gates of seven halls. In each row exactly half of the circles are full.](figs/04-en.svg)

::: {.verse}
**The Carpenter's Bill**

| For oil on the hinge of the gate number two,
| For oil on the hinge of the five,
| For pushing and pulling (it would not go through),
| For getting home barely alive,
|
| For six silent gates and a night in the cold:
| Nine crowns, and the oil can is dry.
| But no one had called what would make them unfold,
| And no one will, hard as they try.
:::

## The hall where a gate has four callers

What if the size of the hall is no prime? A little higher on the hill is the hall of 15, and $15$ is $3\cdot5$. There gate 4 opens for $2$ and for its mirror image $13$. It also opens for $7$ and for $8$.

Try the argument on $7$ and $2$. The product is $(7-2)(7+2)=5\cdot9=45$, and $15$ divides it. But $15$ divides neither the $5$ nor the $9$. It takes a $5$ out of one factor and a $3$ out of the other. A prime cannot do that, because it does not come in pieces.

| Hall | Callers that share no divisor with the size except 1 | Gates that they open | Callers for each of these gates |
|---|---|---|---|
| 13 | 1 to 12 | 1, 3, 4, 9, 10, 12 | 2 |
| 15 | 1, 2, 4, 7, 8, 11, 13, 14 | 1, 4 | 4 |

In the hall of 15 these eight callers open only two of the eight gates with their own numbers. That is a quarter and not a half. The other six callers, $3$, $5$, $6$, $9$, $10$ and $12$, share a $3$ or a $5$ with the size. They open the gates 6, 9 and 10, two callers for each, and we leave them aside.

![Figure 5. Eight callers in the hall of 15. Four go to gate 1 and four to gate 4, and the gates 2, 7, 8, 11, 13 and 14 get nobody. The gates that share a divisor with 15 are not in the picture.](figs/05-en.svg)

## What happens when gates are multiplied

Back in the hall of 13, Oliver wanted to know if a gate can tell something about another one. Gate 3 opens and gate 4 opens. What about gate $3\cdot4=12$? The caller of $3$ is $4$, and the caller of $4$ is $2$. Then $4\cdot2=8$ is a caller of $12$. So **open times open is open**: multiply the callers.

Gate 3 opens and gate 2 does not. What about gate 6? For this we must be able to divide. Modulo $13$ one can divide by $4$, because $4\cdot10=40$ leaves $1$: to divide by $4$, multiply by $10$. Now suppose that somebody could open gate 6. Divide his number by $4$, the caller of $3$. Then the echo $6$ is divided by the echo $3$, and $2$ comes out. We would have a caller for gate 2. But gate 2 has no caller. So **open times shut is shut**.

And shut times shut? Oliver was sure that two bad things make a very bad one. Let us multiply all twelve numbers by $2$, a shut one. (Every other shut one would do as well.) No two results are the same, because one can divide by $2$ again. So the twelve numbers only change places. Open times shut is shut, so the six open ones land on six shut places. There are only six shut places, and now all of them are taken. For the six shut numbers only the open places are left over.

![Figure 6. All numbers of the hall of 13 are doubled. The open ones fill all the shut places, and so the shut ones must go to the open places.](figs/06-en.svg)

So **shut times shut is open**, for example $2\cdot5=10$, and $10$ is the echo of $6$. This rule lives on the word "half". In the hall of 15 the open numbers are too few to fill the shut places, and there $2$, $7$ and $2\cdot7=14$ are all shut.

Now double again and again, from $1$ on: $1$, $2$, $4$, $8$, $3$, $6$, $12$, $11$, $9$, $5$, $10$, $7$, and with the next step you are back at $1$. This round visits all twelve numbers. A number that can do this is called a **primitive root**, and every prime has one. (The reason is longer, and we only borrow the fact.) Each step is a multiplication by a shut number, and so the gates are open, shut, open, shut, all the way around. The gates that open are the even steps.

![Figure 7. The round of the powers of 2 modulo 13. The even steps are the open gates.](figs/07-en.svg)

## What is it good for?

Gunnakarr sometimes puts his goats in a square, as many in each row as there are rows. He wondered if such a flock could walk through a passage in rows of thirteen and have five goats left over at the end. One can try $9$ goats, then $16$, then $25$, and one can get old over it. But the number $5$ belongs to a shut gate. No square leaves the remainder $5$, however large it is. In signs, with $x$ goats in each row of the square and $y$ full rows of thirteen, the equation $x^2-13y=5$ has no answer in whole numbers. The six open numbers settle a question about endlessly many flocks.

## The road so far

![Figure 8. The steps of the tale.](figs/08-en.svg)

::: {.verse}
**Six Pairs**

| The caller at five has a double at eight,
| They stand on two sides of the ring,
| And both of them ask for the very same gate,
| For minus is no serious thing.
|
| The prime that divides what two factors have made
| Must live in the one or the other.
| So nobody comes, neither goat, man nor maid,
| But five and his mirror-made brother.
|
| Six pairs for six gates, and the others stay tight
| Till all of the hills are worn low.
| It is not the hinges. The carpenter's right.
| Now pay him, and let the man go.
:::

The hall of 13 is small, and six calls are enough. Higher up there is a hall with more than a million gates, and Gunnakarr has only one voice. Can one hear whether a gate ever opens, without calling through half of the hall?

## The mathematical secret

> **Quadratic residue.** Let $p$ be an odd prime, and let $a$ be a number that $p$ does not divide. If $x^2\equiv a\pmod p$ has a solution, then $a$ is a quadratic residue modulo $p$. If it has none, then $a$ is a quadratic nonresidue.
>
> **Exactly half.** Among $1,2,\dots,p-1$ there are exactly $\frac{p-1}{2}$ residues and $\frac{p-1}{2}$ nonresidues. Each residue has exactly two roots, $x$ and $-x$. The residues are the remainders of $1^2,2^2,\dots,\left(\frac{p-1}{2}\right)^2$.
>
> **Products.** Residue times residue is a residue. Residue times nonresidue is a nonresidue. Nonresidue times nonresidue is a residue.
>
> **Order.** If $g$ is a primitive root modulo $p$, then $g^k$ is a residue exactly when $k$ is even.

The sign $x^2\equiv a\pmod p$ says that $x^2$ and $a$ leave the same remainder when they are divided by $p$, and $-x$ is the same place on the dial as $p-x$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Residue | A gate that some square opens | To say which equations $x^2\equiv a$ have an answer |
| Two roots | Mirror images on the dial | To see that half of the calls are enough |
| Exactly half | Twelve callers, six gates | To know how many without knowing which |
| Products of gates | Six shut places that are filled | To find out about a gate from its factors |
| Where it breaks | Four callers at one gate of the hall of 15 | To ask first if the size is a prime |

## Think about it

1. Make three calls in the hall of 7. Which gates open?
2. In the hall of 17 the call $6$ opens gate 2. Who else opens it? Does gate 8 open?
3. In the hall of 15, find all callers of gate 1. Where does the argument with the prime go wrong for $4$ and $1$?

::: {.answers}
**Answers.** 1. The calls $1$, $2$ and $3$ have the echoes $1$, $4$ and $2$, so the gates 1, 2 and 4 open. 2. The mirror image $11$, because $17-6=11$. And $8=2\cdot2\cdot2$ is a product of open gates, so gate 8 opens. 3. The callers are $1$, $4$, $11$ and $14$. The product $(4-1)(4+1)=3\cdot5$ is divisible by $15$, but the $3$ is in one factor and the $5$ in the other.
:::

## History notes

**Where the word comes from.** Jeff Miller collects the first uses of mathematical words. The term quadratic residue, he writes, was introduced by Leonhard Euler in a paper of 1754 and 1755. The term non-residue is found in a paper by Euler of 1758 and 1759, but Miller adds that it may be older. So it is possible that the shut gates got their name some years after the open ones. Half of the numbers had to wait for a word that says what they are not.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (Q)", MacTutor History of Mathematics.*

**A wall that scatters the echo.** In the 1970s Manfred Schroeder published two papers on walls that spread sound in all directions. In one of the designs the wall has narrow wells side by side, and their depths follow the squares: take $0$, $1$, $2$ and so on, square, and keep the remainder. For $7$ the row is $0$, $1$, $4$, $2$, $2$, $4$, $1$. Such walls are used in concert halls and theatres, where they make an unwanted echo weaker and keep the sound in the room. The row is the same forwards and backwards from the second place on, as in the cave.

*Source: Yifan Zhu and others, "Ultra-thin Acoustic Metasurface-Based Schroeder Diffuser", arXiv 1701.08908, 2017.*
