---
title: Two Odd Piles
form: 2
quote: "I have never lost a sock. I have only lost its brother."
by: "The washerman of the gorge"
---

On the second morning Oliver would not take off his jacket. He walked past the breakfast table like somebody who has swallowed a ruler, and when he sat down, something knocked against the bench. Alice did not laugh, because she could not get up herself. She was sitting on a plank of her own.

Ponver had asked for planks in pairs. The way over the gorge has two planks side by side, one for the left foot and one for the right, and a single plank lets one foot walk while the other one swims. Oliver had counted his pile and got three pairs and one plank that belonged to nobody. He had counted again, and it was still there. So he had hidden it. Alice had four pairs and one plank too many, and she was just as much ashamed, and each of them thought it was a fault of their own.

Ponver held out one hand to the left and one hand to the right. After a while the two planks came to light. He laid them next to each other on the ground, and there lay a pair.

So $7$ planks and $9$ planks were $16$, and $16$ are eight pairs with nothing left over. Was that luck? Or does it always end like this when two piles are odd?

::: {.verse}
**The Spare Plank**

| I had one plank without a mate,
|     I hid it in my sleeve.
| I stood up very tall and straight
|     And asked if I might leave.
|
| My neighbour, too, stood straight and tall
|     And would not bend her arm.
| One spare is awkward, after all.
|     Two spares do no one harm.
:::

![Figure 1. Oliver has three pairs and a spare. Alice has four pairs and a spare.](figs/01-en.svg)

## What is odd about odd

One cannot build with the word "odd" as long as it is only a feeling about a number. So Ponver looked it up on the rock, where the definitions are.

- A number is **even** if it is two times an integer: $n=2k$.
- A number is **odd** if it is two times an integer and one more: $n=2k+1$.

An integer is a whole number, and it may also be $0$ or negative. The letter $k$ is simply the number of pairs. Whoever says "seven is odd" must therefore be able to name a $k$. It is $3$, because $7=2\cdot3+1$. Such a number that one can put on the table is called a **witness**.

| Number | Written with pairs | The witness $k$ | Name |
|---:|---|---:|---|
| 16 | $2\cdot8$ | 8 | even |
| 7 | $2\cdot3+1$ | 3 | odd |
| 0 | $2\cdot0$ | 0 | even |
| $-3$ | $2\cdot(-2)+1$ | $-2$ | odd |

Two rows of this table surprise people. An empty pile is even: it has no pairs, but it has no spare plank either, and the definition asks for nothing else. And $-3$, a pile of three planks that one still owes, is odd, because $-4+1=-3$. A half is not a witness. It is true that $7=2\cdot3\tfrac12$, but $3\tfrac12$ is not an integer, so this says nothing about pairs.

![Figure 2. Six has three pairs. Seven has three pairs and a spare. Zero has no pair and no spare.](figs/02-en.svg)

## From both ends

Oliver tried a few sums, and they all behaved.

| Two odd numbers | Sum | Pairs in the sum |
|---|---:|---:|
| 7 and 9 | 16 | 8 |
| 3 and 5 | 8 | 4 |
| 1 and 1 | 2 | 1 |
| 21 and 13 | 34 | 17 |

He knew by now what Ponver would ask, and he asked it himself before the others could. What does it lie on? Not on this table. It has four rows, and the claim speaks of all odd numbers: *if $m$ and $n$ are odd, then $m+n$ is even.*

Alice looked across to the far bank, and she could not see how to get there. Nobody sees the whole way from the edge. So Ponver does two small things first, and he does them every time.

**On the near bank he writes out what is given.** The number $m$ is odd. By the definition there is an integer $k$ with $m=2k+1$. The number $n$ is odd too, so there is an integer $j$ with $n=2j+1$.

**On the far bank he writes out what is wanted.** The sum $m+n$ is to be even. By the definition this means that it must be two times some integer. So the question is only: *which* integer?

After these two things the gorge is not so wide any more. On one side there are two equations, and on the other side an empty place waits for an integer. Between them there is school arithmetic:

$$\begin{aligned}m+n&=(2k+1)+(2j+1)\\&=2k+2j+2\\&=2(k+j+1).\end{aligned}$$

The number $k+j+1$ is an integer, since $k$, $j$ and $1$ are. There is the witness, and so $m+n$ is even. For the two piles we have $k=3$ and $j=4$, and $3+4+1=8$ is the number of pairs on the ground. One can even see why there is a $1$ in it: it is the pair that was made of the two spares.

![Figure 3. The two piles together. All pairs stay pairs, and the two spares make one more.](figs/03-en.svg)

This way is called a **direct proof**. One starts with what is given, goes step by step, and arrives at what is wanted. The writing begins at the near bank. The *thinking* may begin on both sides, and it mostly does.

![Figure 4. First write out both banks. Then only the middle is missing.](figs/04-en.svg)

## One letter too few

Oliver liked it so much that he wrote a proof of his own, and he had found a shorter one. It needed only one letter.

> The numbers $m$ and $n$ are odd. So $m=2k+1$ and $n=2k+1$. Then $m+n=4k+2=2(2k+1)$, and this is even.

The last line is right, and each equation can be checked. Ponver put seven planks on the left side and seven planks on the right side, and Oliver's plank held. Then he put seven on the left and nine on the right, and it broke in the middle.

Read it again before you go on. Where is the fault?

It is in the second sentence. It says that $m$ is $2k+1$, and it says that $n$ is $2k+1$, with the same $k$. So it says that $m$ and $n$ are the same number, and nobody has given us that. For $7$ the $k$ is $3$ and for $9$ it is $4$, and one letter cannot be both. What Oliver really proved is a smaller sentence: an odd number and *the same* odd number make an even one. This is true, but it is not the sentence on the plank.

![Figure 5. One letter for two piles. If k is 3, then Alice's fourth pair is not in the proof.](figs/05-en.svg)

The witness for $m$ and the witness for $n$ come from two different piles, and nobody knows if they are equal. So each of them gets its own letter. If they are equal by chance, then nothing goes wrong.

## The tray

There was a tray with biscuits for the afternoon, $5$ rows with $7$ in each. Oliver had become careful. For sums, he said, two odd numbers make an even one, so for products it will be the same. Alice paired the biscuits with her finger.

![Figure 6. Five rows of seven biscuits. Everything finds a partner except the last one.](figs/06-en.svg)

The first four rows are two double rows, and there each biscuit has a partner above it or below it. In the fifth row three pairs lie side by side, and then one biscuit is alone. It was $35=2\cdot17+1$. The guess was wrong, and the picture also says what is right: *odd times odd is odd.* Now the same two things on the two banks. Given are $m=2k+1$ and $n=2j+1$. Wanted is an integer that shows that $mn$ is odd.

Two brackets with two parts each give four products, because each part of the one meets each part of the other. On the tray $5\cdot7=(4+1)(6+1)$, and the four products are $4\cdot6=24$, $4\cdot1=4$, $1\cdot6=6$ and $1\cdot1=1$, together $35$. With letters they are $4kj$, $2k$, $2j$ and $1$.

$$\begin{aligned}mn&=(2k+1)(2j+1)\\&=4kj+2k+2j+1\\&=2(2kj+k+j)+1.\end{aligned}$$

The witness is $2kj+k+j$. On the tray $k=2$ and $j=3$, and that gives $12+2+3=17$ pairs and one biscuit, which the cat was given. So $2003\cdot2005$ is odd, and one need not multiply to know it. And if both numbers are the same, we have a corollary that we shall want tomorrow: **the square of an odd number is odd.**

When does one choose the direct way? When one can calculate with what is given, as one can with $2k+1$. When the given thing gives nothing to hold, it is better to look for another way.

## The road so far

![Figure 7. What the claim lies on. The definition of "odd" is used on the near bank, and the definition of "even" on the far bank.](figs/07-en.svg)

In the evening eight pairs lay over the gorge, and Oliver had taken his jacket off. Ponver was knocking in the last nail, in this beat:

::: {.verse}
**From Both Banks**

| First write out what the words contain,
| Then write the goal, and write it plain.
| Now look: the gap that was so wide
| Is one short plank from side to side.
| And give to every number there
| A letter that it need not share:
| When two must answer to one name,
| We soon believe they are the same.
:::

Then came an order that looked quite harmless. A square platform was to be laid, as many tiles long as it is wide, and the tiles came out in pairs, with none left over. Now the builder wants to know if one side also has an even number of tiles. Oliver wrote out the near bank: $n^2=2k$. He wanted $n$, so he needed the number whose square is $2k$, and there he stood with the root $\sqrt{2k}$ in his hand. What can one build on a thing like that?

## The mathematical secret

> **Definition.** An integer $n$ is **even** if $n=2k$ for some integer $k$. It is **odd** if $n=2k+1$ for some integer $k$.
>
> **Theorem.** Let $m$ and $n$ be odd integers. Then $m+n$ is even and $mn$ is odd. So $n^2$ is odd too.
>
> **Direct proof of "if P, then Q".** Assume P. Write out what P means. Go on with steps that are allowed, until Q stands there.

How to read it: "for some integer $k$" means that there is at least one such integer, and the one we show is the witness. "Assume P" means that we take P as given while we build. We do not claim that P is true for all numbers. If a number is not odd, the theorem says nothing about it.

Is each integer either even or odd, and never both? Everybody expects it, but the definitions do not say so. That no number is both is proved in 3.4. That there is no third sort is proved in Chapter 8, where one divides with a remainder.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Even and odd | Pairs, or pairs and a spare | To have an equation with which one can calculate |
| Witness | The number that one can put on the table | To show that "there is one" |
| Direct proof | Write out both banks, then the middle | When one can calculate with what is given |
| Two letters | Two piles, two numbers of pairs | To avoid saying that two things are equal |
| Odd plus odd, odd times odd | Two spares on the ground, one biscuit on the tray | To know the last plank without counting |

## Think about it

1. Show with letters that an even number and an odd number make an odd number. How many letters do you need?
2. Somebody writes: "Let $m$ be even and $n$ odd, so $m=2k$ and $n=2k+1$. Then $m+n=4k+1$. So the sum is always one more than a multiple of $4$." Test it with $2$ and $3$, then with $2$ and $5$. Which line is wrong?
3. Can seven odd numbers make $100$ together?

::: {.answers}
**Answers.** 1. Two letters: $m=2k$ and $n=2j+1$. Then $m+n=2(k+j)+1$, and $k+j$ is an integer. 2. For $2$ and $3$ the sum is $5=4+1$, and it fits. For $2$ and $5$ it is $7$, and it does not. The first line is wrong, because it uses the same $k$ for both, so it speaks only about an even number and the number after it. 3. No. Take six of them in three groups of two. Each group has an even sum, so the six are even together. The seventh is odd, and by question 1 the whole sum is odd. But $100$ is even.
:::

## History notes

**Luck with odd numbers.** In Shakespeare's play "The Merry Wives of Windsor" the fat knight Falstaff has been thrown into the river once and beaten once. In the fifth act he agrees to a third meeting, and he comforts himself with arithmetic: "I hope good luck lies in odd numbers." People say, he adds, that "there is divinity in odd numbers, either in nativity, chance, or death." The third meeting goes badly too. In the forest he is pinched by children who are dressed as fairies.

*Source: William Shakespeare, "The Merry Wives of Windsor", act 5, Project Gutenberg, eBook 1517.*

**Spares, two at a time.** The ninth book of Euclid's *Elements* has a row of small theorems about even and odd numbers. Proposition 22 says: if as many odd numbers as we please are added together, and there is an even number of them, then the sum is even. Euclid does what Ponver did. He takes one unit away from each odd number, so that even numbers are left. The units that he took away are even in number, and so the whole is even. He writes no letter for the number of pairs, because he draws the numbers as lines.

*Source: David E. Joyce, "Euclid's Elements", Book IX, Proposition 22, Clark University.*
