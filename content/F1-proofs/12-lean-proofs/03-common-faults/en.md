---
title: Six Ways to Fall off a Bridge
form: 2
quote: "Found in the ditch: eleven hats, all of them certain."
by: "The keeper's book of lost property"
---

You put your page into a wooden frame at the near end, and the bridge built itself from what you had written. Each line became a plank. A line that stood on something lay firm, and a line that stood on nothing looked exactly the same until you stepped on it. The keeper explained this on the first evening, behind the gatehouse, while Oliver was already taking off his jacket.

The ditch was not deep, but it was wet. The near bank was called *given*. The far bank was called *claim*. A proof that is in order takes you from the one to the other, and on that evening the banks belonged to the lemma: given is that $n^2$ is even, and the claim is that $n$ is even.

![Figure 1. The footbridge. It begins at what is given, it ends at the claim, and each plank lies on the one before.](figs/01-en.svg)

The page of the afternoon was in Alice's pocket. But Oliver thought that its proof took a long way round by the odd numbers, and that there had to be a shorter one. He had written three.

## Three pages by Oliver

His first page said: *Let n be even. Then n = 2k with a whole number k. So n² = 4k², and this is even.*

Each line was right. The planks looked very good. Only when he put his foot on the first one did he see that they were nailed to the far bank. From over there one could have walked on them as far as one liked. On his own side the last plank ended in the air, and it tipped up like a spoon. That cost him the first of his three pairs of dry socks.

What had gone wrong? He had been asked for a way from "$n^2$ is even" to "$n$ is even". He had built one from "$n$ is even" to "$n^2$ is even". This is the **converse**, the same road in the other direction, and it is another claim. Alice tried his page with $4$ in place of $2$. If $4$ divides $n$, then $4$ divides $n^2$: that is true, and the page proves it without any trouble. But the road back is closed, since $4$ divides $36$ and does not divide $6$.

![Figure 2. Oliver's first page. A good bridge, begun on the wrong bank.](figs/02-en.svg)

A cousin of this fault starts from the claim itself, works on it until something true comes out, and is satisfied. But false things lead to true ones quite often. From $-1=1$ you get $1=1$, if you square both sides.

The second page was longer. It said that $4$, $16$, $36$ and $64$ are even squares, that they belong to $2$, $4$, $6$ and $8$, and that these are even. It went on like this for forty lines. Now there were stones in the ditch in place of planks, and each stone was firm. Oliver walked over all forty. Behind the last one there was water, and no far bank in sight, because the numbers go on.

That forty numbers say nothing about the next one he had heard in the morning. Now he had the wet socks to go with it. The keeper told him about another row of stones. Take $n^2+n+41$, put in $0$, $1$, $2$ and so on, and ask each time if a **prime** comes out, that is, a number larger than $1$ that only $1$ and the number itself divide.

| $n$ | $n^2+n+41$ | A prime number? |
|---:|---:|---|
| 0 | 41 | yes |
| 1 | 43 | yes |
| 2 | 47 | yes |
| 3 | 53 | yes |
| up to 39 | 1601 | yes, all of them |
| 40 | 1681 | no, $41\cdot41$ |

Forty stones hold and the next one breaks. For $n=40$ the number is $40\cdot40+40+41$, that is $40\cdot41+41$, and so $41\cdot41$. One example can knock down a claim about all numbers. Examples can hold such a claim up only if there are finitely many cases and you have tried every one of them. (It is different with a claim that there is some number of a kind. There one example is enough.)

![Figure 3. Two rows of stones. Behind the last of Oliver's forty squares there is water. In the row of the keeper forty stones hold, and the stone for 40 breaks.](figs/03-en.svg)

The third page was short again, and Oliver was sure of it. *If n² is even, then n is even, because n times n can be even only if n is even.*

This time two planks hung in the middle of the ditch, and each of them lay on the other. Nothing touched a bank. They held each other up for as long as nobody came, and then Oliver came. "Because" had introduced the claim once more, in other clothes. To say that $n\cdot n$ can be even only if $n$ is even is to say that if $n^2$ is even, then $n$ is even. This is a **circle**. A short one is easy to see. In a long one there are pages between the claim and its return, and you must follow each "because" back until you reach a bank.

![Figure 4. A circle. Each plank lies on the other, and none of them lies on a bank.](figs/04-en.svg)

## Three hats from the ditch

Oliver sat on the bank in the keeper's slippers. The keeper brought out the box of lost hats. People had come this way before, and many of them had kept their page in the hat.

The tall hat said: *If x is smaller than y, then x² is smaller than y².* This holds for $2$ and $5$, and for $0$ and $7$. It fails for $-3$ and $1$, since $9$ is larger than $1$. The page had multiplied both sides of $x<y$ by $x$, as if the sign $<$ always stayed the same. But a negative number turns it round: multiply $-3<1$ by $-3$, and you get $9>-3$. The owner had thought of numbers, and by numbers he meant the ones he liked. This is the **missing case**. It is nearly always the same few that are missing: $0$, $1$, a negative number, the prime $2$, a box with nothing in it.

![Figure 5. The missing case. On the right of 0 the order stays. The number -3 lands beyond 1.](figs/05-en.svg)

In the second hat there was a claim with a crown on it: *There is a number that is larger than every number.* And the proof: *Take any number n. Then n + 1 is larger.* That is correct, but it gives each number its own larger one. The claim wants a single number for all of them, and this number would have to be larger than itself. The keeper did not argue. He pointed at the box. For each head in the kingdom there is a hat that fits, and for all that there is no hat that fits each head. Only the order of the words has changed. Chapter 2 was about this: "for each there is one" is a smaller promise than "there is one for each".

![Figure 6. Four heads and four hats. Each head has its hat. No hat is for all heads.](figs/06-en.svg)

The last hat was a small one, and its page proved that $2=1$. *Let a = b. Then a² = ab. Take b² from both sides: a² − b² = ab − b². Write each side as a product: (a + b)(a − b) = b(a − b). Cancel a − b. So a + b = b. With b = 1 this says 2 = 1.*

The products are right. Multiply out $(a+b)(a-b)$, and you get $a^2-ab+ab-b^2$, which is $a^2-b^2$. So Alice led an example down the page, as in tale 12.1, and she took $a=b=3$. The line before the last step says $6\cdot0=3\cdot0$, which is right. The next line says $6=3$. So the plank breaks at the word *cancel*. To cancel is to divide, and here one divides by $a-b$, which is $0$. The letters had hidden it well.

![Figure 7. The step that breaks, with a = b = 3. Both sides are 0, and nothing follows about 6 and 3.](figs/07-en.svg)

::: {.verse}
**The Box of Lost Hats**

| The first one started from the end,
|     The next had tried a few,
| The third one leaned upon himself
|     And fell before he knew.
|
| The fourth forgot the minus signs,
|     The fifth had swapped a word,
| The sixth divided by a nought,
|     And splash was all they heard.
|
| So put six questions to your page
|     Before your hat gets wet.
| The ditch is cold. The box is large,
|     And is not filled up yet.
:::

## Six questions

Oliver's socks hung on the fence in a row, and he made a list of what each pair had taught him, with the three hats below.

| Fault | What the page does | Ask your page |
|---|---|---|
| Converse | Starts at the claim, or proves the way back | Do I start at what is given? |
| Example | Tries some of endlessly many cases | Did I speak of any $n$, or of a few? |
| Circle | Uses the claim to prove the claim | Does each "because" end on a bank? |
| Missing case | Forgets $0$, negative numbers, the prime $2$ | Which kinds are there, and where is each? |
| Swapped order | Has one for each, and claims one for all | On what does my chosen thing depend? |
| Division by $0$ | Cancels something that may be $0$ | Why is it not $0$? |

One thing must be said for the wet pages. A fault in a proof does not make its claim false. All three pages of Oliver were about the lemma, and the lemma is true. When a bridge breaks, there may still be a far bank. If you want to show that a claim is false, you need a case in which it fails, as $-3$ and $1$ did for the tall hat.

Then Alice took the page of the afternoon out of her pocket, and they put the six questions to it first. It starts at a fraction that is supposed to have the square $2$, and at an odd $n$ in the lemma. It speaks of any such number. The lemma is proved without the claim. Each whole number is even or odd, and there is no third kind. A fraction may have a minus sign, and the page says why the sign can be dropped. The number $c$ is chosen after $a$ and only for this $a$. And the page says that $b$ is not $0$.

She laid it into the frame, and the planks came. She went over first, then the cat, and then Oliver in the slippers.

## The road so far

![Figure 8. Six ways to fall off a bridge.](figs/08-en.svg)

From the other side of the ditch they could see the back wall of the gatehouse, and in it a very small window with a light behind it. Oliver asked if they might now show the page to the gate.

The gate does not read by itself, said the keeper. A clerk reads for it, who sits behind the small window, and to chalk and to paper he always says no, because he does not know the words that people use. They had told him "it's right" more often than anybody could count, and "it's easy" too, and he had never understood either. How does one say "so" to such a reader? That is the next story.

## The mathematical secret

> **Six common faults.** Let the claim be "if $P$, then $Q$".
>
> 1. *Converse.* The proof starts at $Q$ and reaches $P$, or starts at the claim and reaches something true.
> 2. *Example.* Some cases are checked, and the claim is about all.
> 3. *Circle.* The proof uses the claim, or something that was proved with it.
> 4. *Missing case.* The cases do not cover everything.
> 5. *Order of the quantifiers.* From $\forall x\,\exists y$ one may not conclude $\exists y\,\forall x$.
> 6. *Division by $0$.* From $xz=yz$ one gets $x=y$ only if $z\neq0$.
>
> A fault shows that the proof is not a proof. A **counterexample** shows that the claim is false.

How to read the signs: $\forall x\,\exists y$ says "for each $x$ there is a $y$", and this $y$ may change with $x$. $\exists y\,\forall x$ says "there is one $y$ for all $x$". The sign $\neq$ says "is not equal to".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Converse | A bridge begun on the far bank | Start at what is given |
| Examples | Forty stones and no far bank | Do not take a test for a proof |
| Circle | Two planks that lie on each other | Follow each reason back to a bank |
| Missing case | $-3$, which lands beyond $1$ | Write down all kinds first |
| Swapped order | A hat for each head, no hat for all | Ask on what a thing depends |
| Division by $0$ | Six times $0$ is three times $0$ | Say why a number is not $0$ |

## Think about it

1. "Each prime number is odd, because an even number $2k$ can be divided by $2$ and so is not prime." The claim is false. Which case is missing?
2. "$x^2=4x$. Divide by $x$. So $x=4$." What did the page lose, and how does one write it without a fault?
3. "For each lock in the town there is a key that opens it, so there is a key that opens all the locks." Which fault is this? Draw two locks and two keys that show it.

::: {.answers}
**Answers.** 1. The case $2k=2$. The number $2$ can be divided by $2$, and it is prime all the same, because a prime may be divided by itself. 2. It lost $x=0$, for which both sides are $0$. Write: either $x=0$, or $x\neq0$ and then $x=4$. So there are the two solutions $0$ and $4$. 3. The order of the quantifiers is swapped. Key $1$ opens only lock $1$, and key $2$ opens only lock $2$. Each lock has its key, and neither key opens both.
:::

## History notes

**Eleven years without a splash.** How many colours does one need so that no two neighbouring countries on a map have the same colour? In 1879 Alfred Kempe published a proof that four are enough. In 1890 Percy Heawood showed that there was a fault in it. Kempe told the London Mathematical Society himself about the mistake, and said that he could not repair it. The claim was not refuted by this: Heawood had found a hole in the proof and not a map that needs five colours. In the same paper he proved that five colours are always enough. The claim about four colours was proved in 1976 by Kenneth Appel and Wolfgang Haken, with about 1200 hours of computer time.

*Source: J. J. O'Connor and E. F. Robertson, MacTutor History of Mathematics, "The four colour theorem" and "Percy John Heawood".*
