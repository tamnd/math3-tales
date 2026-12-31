---
title: Forty Good Planks
form: 2
quote: "My umbrella has never let in a drop. I carry it only when the sky is blue."
by: "The watchman of the gorge"
---

For the opening of plank number $40$ Oliver had painted a banner and prepared a speech. The speech was about trust. It lasted from plank $0$ to plank $39$, for he walked while he spoke, and at the words "and so, dear friends, for ever" he put his foot on the next one.

On each of these planks the same sentence is burnt, only with another number. On plank $n$ it says: *$n^2+n+41$ is a prime number.* So plank $0$ says that $41$ is a prime, and plank $1$ says that $43$ is one. A **prime number** is a whole number greater than $1$ that is divided only by $1$ and by itself. Somebody had tested the first forty sentences, and each of them is true.

Alice had tied a rope round Oliver before the speech. He now hung below the deck, turning slowly, and he had not let go of the banner. FORTY GOOD PLANKS, it said, AND THE REST AS GOOD.

What was the matter with plank number $40$?

::: {.verse}
**The Opening**

| Plank zero held, plank one held too,
|     Plank two was strong and dry.
| He walked as far as thirty-nine
|     And held his banner high.
|
| "If forty hold," he told the crowd,
|     "The next will hold as well."
| The next one was not listening.
|     It opened, and he fell.
:::

![Figure 1. The planks up to 39 hold. Plank 40 does not, and it had been praised in the same speech.](figs/01-en.svg)

## One against forty

While he was being pulled up, Alice calculated what stood on the plank.

$$40^2+40+41=40\cdot40+40+41=40\cdot41+41=41\cdot41.$$

So the number is $1681=41\cdot41$, and $41$ divides it. It is not a prime. The sentence on the plank is false, and in this place a false sentence carries nobody.

| $n$ | $n^2+n+41$ | Prime? |
|---:|---:|---|
| 0 | 41 | yes |
| 1 | 43 | yes |
| 2 | 47 | yes |
| 10 | 151 | yes |
| 20 | 461 | yes |
| 39 | 1601 | yes |
| 40 | $1681=41\cdot41$ | no |

![Figure 2. Forty rows of forty tiles, one more column of 40, and one more row of 41. Together they make a square of 41 by 41.](figs/02-en.svg)

Oliver was back on the deck and rather proud of his rope. Forty against one, he said. In every vote that would be a victory, and one exception only shows how good the rule is.

It would be so, if the label had said "mostly". But it said that *all* planks are good, and that is a claim about each single one. Such a claim breaks at the first thing for which it is false, and then it is broken completely, however many good planks stand around the hole. A thing like that is called a **counterexample**. To prove a claim about all numbers one needs a proof. To refute it one needs a single number, and the patience to find it.

This is the pleasant side of the word "all". In 3.4 we had to go to great trouble to show that something can *never* happen. Here one line of arithmetic was enough.

## Who may count as a counterexample?

Oliver took to it at once. Now he wanted to break something himself. On the next plank he read: *If a number is odd and greater than $1$, then it is a prime.* False, he cried, just look at $4$!

But $4$ has nothing to do with it. The plank promises something for odd numbers, and $4$ is not odd. So the plank says nothing about it. We know this from Chapter 1: "if P, then Q" is false in one case only, when P is true and Q is false.

| Number | Odd? | Prime? | What it does to the claim |
|---:|---|---|---|
| 7 | yes | yes | keeps the promise |
| 4 | no | no | was promised nothing |
| 2 | no | yes | was promised nothing |
| 9 | yes | no | breaks it |

So a counterexample must do two things. It must **keep the "if" and break the "then"**. The number $9$ is odd and greater than $1$, and $9=3\cdot3$. That was the end of the plank, and Oliver had found it alone.

![Figure 3. Four rooms for four numbers. Only one of the rooms is dangerous for the claim.](figs/03-en.svg)

## The proof on the back

Then Alice turned the label over, and there was a proof on the back.

> Let $n$ be a natural number and $N=n(n+1)+41$. By 3.5 the first part is even, and $41$ is odd. So $N$ is odd, and $2$ does not divide it. Now divide by $3$. The part $n(n+1)$ leaves the remainder $0$ or $2$, and $41$ leaves $2$. Together that makes $2$ or $4$. So $N$ leaves $2$ or $1$, and $3$ does not divide it. In the same way one sees that $5$, $7$, $11$ and the other primes up to $37$ never divide $N$. So no prime divides $N$ except $N$ itself. So $N$ is a prime.

That is a serious piece of work, and the claim is false. So one line must be wrong. Plank $40$ tells us which one. There $N=1681$, and the prime that divides it is $41$.

Read slowly up to $37$. All of that is right. Take $n=4$, for example: $4\cdot5=20$ leaves the remainder $2$ and $41$ leaves $2$, that makes $4$, and $4$ leaves $1$. In fact $61$ leaves $1$. In general $n$ itself leaves $0$, $1$ or $2$, and then $n(n+1)$ leaves the same as $0\cdot1=0$, $1\cdot2=2$ or $2\cdot3=6$, so $0$, $2$ or $0$. For $5$ there are five remainders to try, for $37$ there are thirty-seven, and a computer has gone through all of them for this book. The bad line is the one after it: "So no prime divides $N$ except $N$ itself". The primes *up to $37$* do not divide it. About $41$ nobody had said a word. It is the old fault from the fork: a case was left out.

A counterexample is good for more than breaking things. It walks through the proof and stops at the line that lies on nothing.

And the rest of the proof can be saved, if one asks only about the $N$ that are smaller than $1681$. Suppose that such an $N$ is not a prime.

| Step | What follows | It lies on |
|---|---|---|
| 1 | $N=ab$, and $a$ and $b$ are greater than $1$ | $N$ is not a prime |
| 2 | one of them is smaller than $41$ | else $N\ge41\cdot41=1681$ |
| 3 | a prime up to $37$ divides this one | on trust until Chapter 9 |
| 4 | the same prime divides $N$ | step 1 |
| 5 | impossible | no prime up to $37$ divides $N$ |

So every $N$ below $1681$ is a prime. For $n=39$ we have $1601$, which is still below. For $n=40$ we have $1681$ itself.

So the forty good planks were no luck. They *had* to be good, and now we know the reason. The reason ends at plank $39$, and about the planks after it, it says nothing at all. Number $40$ breaks and number $41$ breaks, but number $42$ is good again, for $1847$ is a prime. Ponver scraped the label clean and wrote the true sentence on it: *for each $n$ from $0$ to $39$, $n^2+n+41$ is a prime.*

![Figure 4. The value for each plank. Below the line at 41 times 41 a number that is not a prime would need a small divisor, and there is none.](figs/04-en.svg)

## Where to look

A counterexample need not be large or strange. Most of them live near the door, where people pass without looking. This is Alice's list of suspects:

| Suspect | A claim about it | What happens |
|---|---|---|
| zero | Twice a whole number is more than the number | $2\cdot0=0$ |
| a negative number | A sum is larger than its first part | $5+(-3)=2$ |
| a fraction below $1$ | $x^2$ is at least $x$ | $\left(\tfrac12\right)^2=\tfrac14$ |
| two unlike things | If $mn$ is even, then $m$ and $n$ are both even | $2\cdot3=6$ |
| two well-known numbers | $\sqrt{a^2+b^2}=a+b$ | $\sqrt{3^2+4^2}=5$, not $7$ |

And one looks at the numbers that are written in the claim itself. In $n^2+n+41$ there is a $41$, and for $n=41$ all three parts are multiples of it: $41\cdot41+41+41=41\cdot43$. Whoever puts $41$ in first needs no rope.

![Figure 5. The suspects on the number line. In each box stands what the claim says about them, and it is false.](figs/05-en.svg)

If one searches for a long time and finds nothing, what does one know then? Not much. Perhaps the claim is true, and it is time to look for a proof. Often the search helps with that too, because one begins to see *why* nothing breaks it.

But one sort of sentence cannot be broken so cheaply. "There is a fraction with the square $2$" does not fall because $\tfrac75$ fails. Here one would have to show that *each* fraction fails, and that was the hard work of 3.4.

| The claim says | To prove it | To refute it |
|---|---|---|
| for all things | one proof that fits each of them | one counterexample |
| there is a thing | one witness | a proof that none will do |

## The road so far

![Figure 6. "Not for all" lies on one plank only. On the right the smaller claim lies on two reasons.](figs/06-en.svg)

The banner was too good to throw away. Alice cut off the second half, and FORTY GOOD PLANKS now hangs just before plank $40$. Under it Professor Abel wrote what he thinks of the word "all":

::: {.verse}
**A Heavy Word**

| "For all" is quite a heavy word.
| It takes in every single bird.
| If one sits mute, with folded wing,
| You cannot say that all birds sing.
| So say how far your word will go:
| "These forty sing" is good to know.
:::

Behind plank $40$ Ponver had laid other boards, with better sentences on them, and they led to the far bank. There stands the toll house. It has one small window with a grille, and behind the grille sits a clerk who reads proofs. Oliver wished to hand in the best one they had, the one of the third day, about the even square. Everybody had checked it. What could a clerk find in it that so many eyes had not seen?

## The mathematical secret

> **Counterexample.** The statement "for all $x$, $P(x)$" is false as soon as there is one $x$ for which $P(x)$ is false. For "for all $x$, if $P(x)$, then $Q(x)$", a counterexample is an $x$ with $P(x)$ true and $Q(x)$ false.
>
> **Theorem.** The statement "for all natural numbers $n$, $n^2+n+41$ is a prime" is false. A counterexample is $n=40$.

How to read it: $P(x)$ is short for a sentence about $x$, for example "$x$ is odd", and $Q(x)$ for another one, "$x$ is a prime". The first line is the rule of Chapter 2 for "not". The opposite of "for all $x$, $P(x)$" is "there is an $x$ with not $P(x)$". So one proves the opposite with a witness, and a counterexample is that witness. It does not matter how it was found. One only has to check it.

The theorem about the planks from $0$ to $39$ has two proofs. Somebody had tested all forty, and that is a proof by cases. The saved proof on the back also gives the reason.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Counterexample | One plank that opens | To refute a claim about all things |
| Keep the "if", break the "then" | The room with the $9$ in it | To know which things count |
| Suspects | Zero, a negative number, a half | To know where to look first |
| The broken line | A counterexample that walks through a proof | To find the fault in a proof |
| A saved claim | The banner that was cut in two | To keep what is true |

## Think about it

1. "If $p$ is a prime, then $2^p-1$ is a prime." It is right for $2$, $3$, $5$ and $7$, where one gets $3$, $7$, $31$ and $127$. Try $p=11$. (A hint: $23$.)
2. "If $4$ divides a product $mn$, then $4$ divides $m$ or $4$ divides $n$." Is $m=3$, $n=5$ a counterexample? Find one that is.
3. For which numbers $x\neq0$ is the claim "$\tfrac1x\le1$" true? Start with a counterexample, and then save the claim.

::: {.answers}
**Answers.** 1. $2^{11}-1=2047=23\cdot89$. So $11$ keeps the "if" and breaks the "then". 2. No: $4$ does not divide $15$, so the "if" is not kept. But $m=n=2$ works, and so do $2$ and $6$: $4$ divides $12$, and it divides neither $2$ nor $6$. 3. For $x=\tfrac12$ the left side is $2$. The claim fails for all $x$ between $0$ and $1$. It is true for $x\ge1$ and also for all negative $x$, because then $\tfrac1x$ is negative.
:::

## History notes

**The forty planks of Euler.** In 1774 a short letter by Leonhard Euler was printed in Berlin, in the volume of the Academy for the year 1772. It remarks that $41-x+x^2$ gives a prime number for each whole number $x$ from $0$ to $40$. If one puts $n+1$ in the place of $x$, one gets $n^2+n+41$, the number on our planks. So the sentence was true from the beginning, because it said how far it goes.

*Source: Leonhard Euler, letter to Bernoulli (E461), Nouveaux Mémoires de l'Académie royale des sciences de Berlin for 1772, pages 35 and 36, The Euler Archive.*

**Five good numbers.** Pierre de Fermat looked at the numbers $2^n+1$ where $n$ is a power of $2$. For $n=1$, $2$, $4$, $8$ and $16$ he had checked that they are primes, and he believed that this never ends. He had long been dead when Euler looked at the next one, $2^{32}+1=4\,294\,967\,297$. It is divisible by $641$.

*Source: J. J. O'Connor and E. F. Robertson, "Prime numbers", MacTutor, University of St Andrews.*
