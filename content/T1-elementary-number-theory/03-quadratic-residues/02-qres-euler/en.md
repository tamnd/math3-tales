---
title: A Test Before the Rain
form: 2
quote: "Ten calls a day, and none of them for the goats."
by: "The doctor in the valley"
---

The doctor had to unwind the scarf first. That took a quarter of an hour, and then he looked into Gunnakarr's throat and wrote on a piece of paper: ten calls a day, not one more. Gunnakarr put the paper into his hat and climbed back to the cave.

There, in the hall of 101, stood the goats in front of gate 5, and above the hill stood a cloud. We know the rule of this cave: the hall squares the number that you call, and the echo is the remainder after division by $101$. If the echo is $5$, gate 5 opens. If no number has the echo $5$, the gate stays shut for ever, and then the goats must go down to the village now, before the rain. But fifty numbers may have to be tried, and the doctor allows ten. How can one find out if a gate ever opens, without finding its caller?

![Figure 1. The goats wait in front of gate 5 in the hall of 101. The cloud does not.](figs/01-en.svg)

::: {.verse}
**What the Doctor Wrote**

| The doctor looked into his throat with a light
| And followed the scarf to its end.
| "Ten calls in a day, and not one in the night,
| And a spoonful of honey, my friend."
|
| "But sir, there are fifty to call for one gate!"
| "Then call for five days," said the man.
| "The cloud," said a goat, "is not going to wait."
| So somebody needed a plan.
:::

## Half of a round

Alice took a small hall to think with, the hall of 11. Its gates run from 1 to 10. An old fact helps here. If one multiplies by the same number $a$ again and again modulo a prime $p$, then after $p-1$ steps one is back at $1$. This is **Fermat's little theorem**: if the prime $p$ does not divide $a$, then $a^{p-1}\equiv1\pmod p$. (The sign $\equiv$ together with the words $\pmod p$ says that both sides leave the same remainder when they are divided by $p$.) We borrow this theorem, and its proof is not told here. In the hall of 11 that means ten steps.

Where is it after five steps, halfway? Take $3$. The power $3^5$ is $243=22\cdot11+1$, and so $3$ is at $1$ already. Take $2$. The power $2^5$ is $32=2\cdot11+10$, and so $2$ is at $10$. Alice worked out all ten.

| Gate $a$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $a^5$ modulo 11 | 1 | 10 | 1 | 1 | 1 | 10 | 10 | 10 | 1 | 10 |
| Does it open? | yes | no | yes | yes | yes | no | no | no | yes | no |

![Figure 2. The powers of 3 and of 2 modulo 11. After ten steps both are at 1. After five steps one is at 1 and the other is at 10.](figs/02-en.svg)

Oliver looked at the second row and expected a trick. Why only $1$ and $10$? A power might stop anywhere. But let us call the halfway number $y$. Its square is $a^{10}$, and that is $1$. So $y$ is a caller of gate 1, and gate 1 has exactly two callers, $1$ and its mirror image $10$. On a dial with $11$ places $10$ stands where $-1$ stands. So halfway there are only two stops: $1$ and $-1$.

And the two rows agree in each of the ten places. Where the gate opens stands $1$, and where it does not stands $10$, that is $-1$. This is the test that we need: **raise the number of the gate to half of the round and see where it stops**. It is called **Euler's criterion**.

## Why the test cannot be wrong

Ten places that agree are a good reason to ask why. They are not yet a proof, for the next hall could behave otherwise.

The first half of the reason is short. Suppose that gate $a$ opens, and call its caller $b$. Then $a\equiv b^2$, and

$$a^5\equiv(b^2)^5=b^{10}\equiv1\pmod{11}.$$

One step of $a$ is as long as two steps of $b$, because $a$ is $b^2$. So the caller has gone the whole round when the gate has gone half of it, and each open gate stops at $1$.

But this does not yet help the goats. A shut gate might stop at $1$ too, by accident, and we would wait in the rain for nobody. Here we need a second fact about primes: modulo a prime, an equation of degree $5$ has at most $5$ solutions. (The degree is the highest power of the unknown in the equation. For degree $2$ we saw it in the last tale: no gate has more than two callers. The fact for all degrees is borrowed, and its proof is not told here.) Think of the equation $x^5\equiv1\pmod{11}$ as a bench with five seats. The hall has five open gates, and each of them stops at $1$. So $1$, $3$, $4$, $5$ and $9$ sit down, and the bench is full. The shut gates $2$, $6$, $7$, $8$ and $10$ find no seat. They cannot stop at $1$, and the only other stop is $-1$.

![Figure 3. The bench of the equation x⁵ ≡ 1 modulo 11. The five open gates fill it.](figs/03-en.svg)

In the hall $p$ each number changes, and the steps stay. The round has $p-1$ steps, and halfway is $\frac{p-1}{2}$. The bench has $\frac{p-1}{2}$ seats. And in the last tale we counted the open gates: exactly half, $\frac{p-1}{2}$. It fits to the last seat, in each hall whose size is an odd prime.

## The rain test

Now the hall of 101. Half of the round is $50$, and we need $5^{50}$. That looks like fifty multiplications. But look what the cave does with a call: it squares it and gives back the remainder. So the cave does the squaring for us, and with squares one gets to $50$ in a few steps. Gunnakarr called $5$, and the echo was $25$. He called $25$, and the echo was $19$. He called each echo back into the cave:

| Call | 5 | 25 | 19 | 58 | 31 |
|---|---|---|---|---|---|
| Echo | 25 | 19 | 58 | 31 | 52 |
| This is | $5^2$ | $5^4$ | $5^8$ | $5^{16}$ | $5^{32}$ |

After five calls he had $5^{32}$. Now $50$ must be put together from the exponents $1$, $2$, $4$, $8$, $16$ and $32$. This works for every number: take away the largest one that fits, and go on with the rest. From $50$ take $32$, from $18$ take $16$, and $2$ is left. So $50=32+16+2$, and Alice multiplied three of the echoes with a pencil and threw away the hundred-and-ones:

$$5^{50}=5^{32}\cdot5^{16}\cdot5^2\equiv52\cdot31\cdot25\equiv97\cdot25\equiv1\pmod{101}.$$

Halfway, the $5$ stands at $1$. The gate opens for somebody. The goats could stay.

![Figure 4. Five calls make the powers of 5 with the exponents 2, 4, 8, 16 and 32. The three full boxes give the power with the exponent 50.](figs/04-en.svg)

This way of making a high power is called **repeated squaring**. With each call the exponent doubles, and so a hall that is a thousand times larger costs only about ten calls more.

| Size of the hall | Numbers to try at most | Calls for the test | Multiplications with a pencil |
|---|---|---|---|
| 11 | 5 | 2 | 1 |
| 101 | 50 | 5 | 2 |
| 1 000 003 | 500 001 | 18 | 7 |

For a hall whose size has a hundred digits the test needs at most 331 calls. That is 34 days under the doctor's rule, and to try half of the numbers would take longer than there have been doctors.

What does the test not tell? It does not tell who the caller is. The goats knew that somebody could open gate 5, and it began to rain, and nobody knew the number. Oliver has a healthy throat. He started at $1$ and was hoarse at $45$, because $45^2=2025=20\cdot101+5$. Then gate 5 opened, and the rain stopped.

## A small sign on each gate

Gunnakarr did not want to test the same gate two times, so he asked for signs. For an odd prime $p$ write

$$\left(\frac{a}{p}\right)=\begin{cases}1&\text{if gate }a\text{ opens},\\-1&\text{if it stays shut},\\0&\text{if }p\text{ divides }a.\end{cases}$$

This is the **Legendre symbol**. It looks like a fraction, but it is not one. Nothing is divided here, and one may not reduce it or turn it over. It is a question with a prime below and the number of a gate above, and the answer is $1$, $-1$ or $0$.

![Figure 5. The signs of the hall of 11. The number 0 has no gate, and its sign is 0.](figs/05-en.svg)

With the sign, the test is one line: $\left(\frac{a}{p}\right)\equiv a^{(p-1)/2}\pmod p$. And there is more in this line. The power of a product is the product of the powers, $(ab)^{(p-1)/2}=a^{(p-1)/2}\cdot b^{(p-1)/2}$, and so

$$\left(\frac{ab}{p}\right)=\left(\frac{a}{p}\right)\left(\frac{b}{p}\right).$$

In the last tale we needed half a page to see that shut times shut is open. Here it is only $(-1)\cdot(-1)=1$. And large numbers become small. Does gate 12 open in the hall of 13? Because $12=2\cdot2\cdot3$, the sign of $2$ comes two times. It is $-1$ here, but two times $-1$ gives $1$, and two times $1$ would give $1$ too. What stays is the sign of $3$, and $4^2=16$ has the echo $3$. So gate 12 opens.

![Figure 6. Gate 12 in the hall of 13. The two signs of 2 make 1 together, and only the sign of 3 counts.](figs/06-en.svg)

So one does not need to know all gates. The signs of the primes and of $-1$ are enough, because each whole number except $0$ is made of them by multiplication.

## What if the size is no prime?

Try the test in the hall of 15. Half of the round would be $7$, and $2^7=128=8\cdot15+8$. The number $2$ stops at $8$. That is neither $1$ nor $-1$, and in the hall of a prime no gate can stop there.

One can be annoyed about it, or one can turn it around. The test has just told us that $15$ is not a prime, and it did not look for a factor. For a number with hundreds of digits this is a great thing, for there nobody can try the factors one by one. Only the other direction is a trap. In the hall of 341 the number $2$ stops politely at $1$, and yet $341=11\cdot31$.

![Figure 7. Halfway stops for 2. In the hall of 11 it stops at −1. In the hall of 15 it stops at 8, and this shows that 15 is no prime.](figs/07-en.svg)

## The road so far

![Figure 8. The steps of the tale.](figs/08-en.svg)

::: {.verse}
**Halfway**

| Half of the round, and you stop at a door
| That says one, or says minus one.
| Five seats for five squares, and never one more:
| They sit, and the seating is done.
|
| So all of the others walk on to the end,
| Where minus one waits for them all.
| One sign on each gate is enough now, my friend,
| And nobody calls through the hall.
|
| Square it, and square it, and halfway you know
| If somebody ever will come.
| But who it will be, and which number will go?
| On that the good test will stay mum.
:::

Each new hall still needs its own test. But there are two gates that Gunnakarr asks about in every hall. One is the last gate, because behind it there is grass. The other is gate 2, because the goats like the number. Is there an answer for all halls at once?

## The mathematical secret

> **Euler's criterion.** Let $p$ be an odd prime that does not divide $a$. If $a$ is a quadratic residue modulo $p$, then $a^{(p-1)/2}\equiv1\pmod p$. If $a$ is a quadratic nonresidue, then $a^{(p-1)/2}\equiv-1\pmod p$.
>
> **Legendre symbol.** $\left(\frac{a}{p}\right)$ is $1$ for a residue, $-1$ for a nonresidue and $0$ if $p$ divides $a$. It depends only on the remainder of $a$ modulo $p$, and $x^2\equiv a\pmod p$ has exactly $1+\left(\frac{a}{p}\right)$ solutions.
>
> **Products.** $\left(\frac{ab}{p}\right)=\left(\frac{a}{p}\right)\left(\frac{b}{p}\right)$ for all whole numbers $a$ and $b$.
>
> **Sum.** The symbols of $1,2,\dots,p-1$ have the sum $0$.

One reads $\left(\frac{a}{p}\right)$ as "the Legendre symbol of $a$ modulo $p$", or shorter as "$a$ over $p$". The sum is $0$ because half of the signs are $1$ and half are $-1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Half of the round | Two stops, 1 and −1 | To test a gate without its caller |
| The full bench | Five seats for five open gates | To see why a shut gate cannot stop at 1 |
| Repeated squaring | Each echo is called back into the cave | To reach a high power in a few steps |
| Legendre symbol | A small sign on each gate | To multiply signs in place of testing again |
| A wrong stop | 2 stands at 8 in the hall of 15 | To show that a number is not a prime |

## Think about it

1. In the hall of 17, half of the round is $8$. Find $3^8$ with three squarings. Does gate 3 open?
2. In the hall of 19 the gates 2 and 3 are shut. What about gate 6? Find a caller.
3. The sign of $18$ modulo $11$ is the sign of another number that is smaller than $11$. Which one? What is the sign?

::: {.answers}
**Answers.** 1. The squares are $9$, then $81\equiv13$, then $169\equiv16$. So $3^8\equiv-1$, and gate 3 stays shut. 2. The sign is $(-1)\cdot(-1)=1$, so gate 6 opens. A caller is $5$, because $25=19+6$. 3. $18\equiv7$, and by the table of the tale $7^5\equiv10\equiv-1$, so the sign is $-1$.
:::

## History notes

**The wrong face.** The symbol is named after Adrien-Marie Legendre, who lived from 1752 to 1833. For a long time his biographies showed one and the same portrait. But it is the portrait of Louis Legendre, a politician who had been a sailor for ten years and then a butcher in Paris. The mathematician was found at last in a sketchbook from 1820, in which Julien-Léopold Boilly had drawn 73 caricatures of members of the Institut de France. He is on a page with Fourier. For the face there was no quick test. For a gate there is one, and its answer is written with a symbol that carries his name.

*Source: Gérard P. Michon, "The True Face of Adrien-Marie Legendre", numericana.com, 2007.*

**A test for primes.** In 1977 Robert Solovay and Volker Strassen published a way to test whether a large number is a prime. They compare the halfway stop of a number that is chosen by chance with its symbol. The symbol can be worked out in another way too, and that way also takes a size that is not a prime. If the large number is not a prime, then at least half of the choices show it. So after many choices without a complaint one can be almost certain. The wrong stop in the hall of 15 shows the same thing in a small case.

*Source: MacTutor History of Mathematics, "Volker Strassen".*
