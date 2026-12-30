---
title: The Keeper Counts the Wrong Halves
form: 2
quote: "That bell has never seen anybody in its life. It has an excellent opinion of all of us."
by: "Quennadom, about the bell in the fog"
---

On Quennadom's hill the fog is so thick that a visitor has to take his own shoes on trust. That is why there is a bell. Her dial is a round path of eleven stones, numbered from $0$ to $10$, and over stone $0$, the gate, hangs a rope. Whoever comes round to the gate, or past it, brushes the rope, and the bell rings once. So Quennadom can sit in her kitchen among the quinces and know how often somebody has gone round, though not who it is, nor where he will come to a stop.

The far half of the path, the stones $6$ to $10$, lies in a marsh. Whoever stops at $1$ to $5$ comes back with clean shoes, and whoever stops at $6$ to $10$ does not.

Alice and Oliver had come across the valley with one question from yesterday: can one count something on a dial, and know from it whether a number is a square there, without looking for a square? Quennadom said that she never did it in any other way. For the number $7$ she sends a walker out five times, with steps of seven stones, and counts the strokes of the bell. Alice, who had been given a brush and stood at the door, was counting something else.

![Figure 1. The path of eleven stones. The bell hangs over stone 0, and the far half lies in a marsh.](figs/01-en.svg)

What can a bell and a brush know about squares?

## Five walks in the fog

Oliver walked. The first walk was one step of seven, the second two steps, and so on up to five, and each walk began again at $0$. Five is half of the ten stones that are not the gate. The third walk, for example, is $21$ stones long. It passes the gate once, uses up eleven stones for that, and has ten left. So it stops at $10$, in the marsh.

| Walk | Length | Strokes of the bell | Stops at | Shoes |
|:---:|:---:|:---:|:---:|:---|
| 1 | 7 | 0 | 7 | muddy |
| 2 | 14 | 1 | 3 | clean |
| 3 | 21 | 1 | 10 | muddy |
| 4 | 28 | 2 | 6 | muddy |
| 5 | 35 | 3 | 2 | clean |

In the kitchen the bell had rung seven times. At the door there had been three pairs of muddy shoes. "Seven," said Quennadom. "Three," said Alice. Each looked at the other as one looks at somebody who cannot count.

::: {.verse}
**A Walker in the Fog**

| He cannot see the stone ahead,
|   he cannot see his knees.
| "It's seven on," the lady said,
|   "and seven more, then, please."
|
| The bell goes once, the bell goes twice:
|   he's been here, that is plain.
| The marsh is cold and far from nice,
|   and here's the marsh again.
|
| The lady counts what she can hear,
|   the girl what she can see.
| So one says seven, loud and clear,
|   the other, only three.
:::

## What the mud knows

Let us begin with the mud, since we have an older friend there. A stone in the marsh can be named in two ways. Stone $7$ is seven stones after the gate, or four stones before it, and so we may write $-4$ for it. In this way the five walks end at

$$-4,\quad3,\quad-1,\quad-5,\quad2.$$

Leave out the signs, and there are the numbers $4,3,1,5,2$. We call them the **ways home**, because they are the shortest ways back to the gate. Each number from $1$ to $5$ appears once.

![Figure 2. The ways home are the numbers 1 to 5 in another order. Orange arrows come from muddy walks.](figs/02-en.svg)

That is no luck. Suppose that two walks $k$ and $l$ had the same way home, say $3$. If both stop at $3$, the difference of their lengths is a full number of rounds. If one stops at $3$ and the other at $-3$, the sum is. So $11$ would divide $7\cdot(k-l)$ or $7\cdot(k+l)$. But $11$ is prime and does not divide $7$, and $k-l$ and $k+l$ are smaller than $11$ and not $0$.

Now multiply the five walks. On a dial one may multiply the lengths, or the stones where the walks stop. Both products come to the same stone.

- The lengths give $7\cdot14\cdot21\cdot28\cdot35$, that is, $7^5$ times $1\cdot2\cdot3\cdot4\cdot5$.
- The stones give $(-4)\cdot3\cdot(-1)\cdot(-5)\cdot2$. These are the numbers $1$ to $5$ again, with three minus signs: $-1$ times $1\cdot2\cdot3\cdot4\cdot5$.

May one cancel the product $1\cdot2\cdot3\cdot4\cdot5=120$? The first number minus the second is $(7^5+1)\cdot120$, and that is a full number of rounds, so $11$ divides it. But $11$ is prime and divides none of the numbers $1$ to $5$. So it has to divide $7^5+1$, and $7^5$ stops at $-1$. One can check this by walking. $7^2=49$ stops at $5$. $7^4$ stops where $5\cdot5=25$ does, at $3$. And $7^5$ stops where $3\cdot7=21$ does, at $10$, one stone before the gate.

That is the answer, because of Euler's test from the last chapter. On eleven marks it asks for the fifth power of a number. For $3$, which is a square, $3^5=243=22\cdot11+1$ stops at $1$. For $2$, which is none, $2^5=32=3\cdot11-1$ stops at $-1$. In general $a^{\frac{p-1}2}$ stops at $1$ if $a$ is a square on the dial of $p$, and at $-1$ if it is not. Each muddy walk brings one minus sign. So an even number of muddy walks means a square, and an odd number means none. This is Gauss's lemma. There were three pairs of muddy shoes, so $7$ is no square on eleven marks.

## What the bell knows

And the bell? It said seven, and Oliver thought that one of the two must have miscounted. So he walked again, with other steps.

| Steps of | Strokes | Muddy walks | Is it a square on the dial with 11 marks? |
|:---:|:---:|:---:|:---|
| 3 | 2 | 2 | yes, $5\cdot5=3+2\cdot11$ |
| 5 | 4 | 2 | yes, $4\cdot4=5+11$ |
| 7 | 7 | 3 | no |
| 9 | 10 | 2 | yes, $3\cdot3$ |

The two counts need not be equal, but in each row they are both even or both odd. But why should a bell, which has not seen one shoe, keep in step with the mud?

Alice stopped looking at how large the numbers were. She asked about each of them only whether it is even or odd. Take the third walk. Its length is $21=11\cdot1+10$, one round and ten stones.

- The length $21=7\cdot3$ is odd or even just as the number of the walk, $3$, is, because the step $7$ is odd.
- The rounds, $11\cdot1$, are odd or even just as the number of strokes, $1$, is, because the dial has an odd number of marks.
- If the shoes are clean, the place where the walk stops is itself the way home. If they are muddy, the way home is $11$ minus the place, here $11-10=1$. Because $11$ is odd, taking a number from $11$ makes an even number odd and an odd one even. So each muddy walk brings one change.

Put together, for each walk: the number of the walk is even or odd just as **strokes + way home + 1 if the shoes are muddy**.

![Figure 3. The five walks in even and odd. In each row the first and the last cell have the same colour, though not the same number.](figs/03-en.svg)

Now add the rows. On the left stand the numbers of the walks, $1+2+3+4+5=15$. On the right stand all the strokes, all the muddy walks and all the ways home, and the ways home also make $15$. Take $15$ away on both sides. Then *strokes and muddy walks together make an even number*. Here they are $7+3=10$.

Nothing in this was special about $7$ and $11$. We needed three things: a prime number of marks, so that each way home appears once, a step that this prime does not divide, and an odd step. (With steps of $33$ on eleven marks each walk stops at the gate, and nothing can be learnt.) Professor Abel said that this is **Eisenstein's lemma**: an even number of strokes means a square, an odd number means none.

## A walker who takes even steps

Oliver was so pleased with the bell that he wanted to try the shortest question of all. Is $2$ a square on this dial? He walked $2$, $4$, $6$, $8$ and $10$ stones. The bell was silent, and zero is an even number. So $2$ was a square, and he went to look for its root. He looked for quite some time.

![Figure 4. Steps of two. No walk comes round to the bell, but three walks end in the marsh.](figs/04-en.svg)

Alice pointed to his shoes. Three pairs had been muddy, and three is odd: $2$ is no square. The mud works for each step, the bell only for odd ones. Our reason breaks in the first of the three points above. With an even step each length is even, whether the number of the walk is even or not.

## Dots below a line

So why does one use the bell at all, if the mud can do more? Because the strokes can be written down without any walking. The walk $k$ has the length $7k$, and the bell rings once for each full eleven in it. One divides and drops the rest. For this there is a sign, two brackets with feet: $\lfloor x\rfloor$ is the largest whole number that is not greater than $x$. So $\bigl\lfloor\frac{28}{11}\bigr\rfloor=2$, and the number of strokes in all five walks is

$$\Bigl\lfloor\tfrac7{11}\Bigr\rfloor+\Bigl\lfloor\tfrac{14}{11}\Bigr\rfloor+\Bigl\lfloor\tfrac{21}{11}\Bigr\rfloor+\Bigl\lfloor\tfrac{28}{11}\Bigr\rfloor+\Bigl\lfloor\tfrac{35}{11}\Bigr\rfloor=0+1+1+2+3=7.$$

So we can count on a dial that nobody has built. Is $3$ a square on the dial with $101$ marks? There would be $50$ walks. Up to walk $33$ the length is at most $99$, and there is no stroke. From walk $34$, of length $102$, up to walk $50$, of length $150$, there is one stroke each. These are $17$ walks. Seventeen is odd, so $3$ is no square there.

The strokes can also be drawn. On her slate Quennadom puts one dot above the number of the walk for each stroke. No dot lies above the slanted line on the slate, whose height at $k$ is exactly $\frac{7k}{11}$ rounds.

![Figure 5. One dot for each stroke of the bell. Above walk k the dots fill the whole numbers below the line.](figs/05-en.svg)

## The road so far

![Figure 6. The road so far.](figs/06-en.svg)

::: {.verse}
**Even and Odd**

| The mud says three, the bell says more,
|   and neither of them lied.
| We never asked them for the score,
|   but only for the side:
| if even, then the step's a square,
|   if odd, then it is not.
| With even steps, though, have a care:
|   the mud is all you've got.
:::

Quennadom hung the slate on its nail. Then she remarked, to nobody in particular, that a certain person on the other hill must have a slate as well. He would walk on seven marks with steps of eleven, and his dots would lie below a line of his own.

Oliver laid her slate on its side. Then he put it straight again and looked out of the window, to where the common field had to lie under the fog. What would happen if both hills planted their strokes in one field?

## The mathematical secret

> **The floor:** $\lfloor x\rfloor$ is the largest integer that is not greater than $x$.
>
> **Gauss's lemma:** let $p$ be an odd prime, $h=\frac{p-1}2$, and let $p$ not divide $a$. If $\mu$ of the numbers $a,2a,\ldots,ha$ leave a remainder greater than $\frac p2$ when they are divided by $p$, then $\left(\frac ap\right)=(-1)^\mu$.
>
> **Eisenstein's lemma:** if $a$ is also odd, then
> $$\left(\frac ap\right)=(-1)^T\qquad\text{with}\qquad T=\sum_{k=1}^{h}\Bigl\lfloor\frac{ka}p\Bigr\rfloor.$$
>
> **Why:** $ka=p\lfloor\frac{ka}p\rfloor+r_k$, and the ways home, $r_k$ or $p-r_k$, are the numbers $1$ to $h$ in some order. So $T+\mu$ is even.

The symbol $\left(\frac ap\right)$ is no fraction. It is $1$ if $a$ is a square on the dial of $p$, and $-1$ if it is not. The Greek letter $\mu$ ("mu") counts the muddy walks and $T$ the strokes. The sign $\sum$ tells us to add the strokes of all walks from $k=1$ to $k=h$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Muddy walks $\mu$ | Shoes from the far half | Even: a square. Odd: none |
| Ways home | The numbers 1 to $h$, shuffled | The reason why half of the walks are enough |
| Strokes $T$ | A bell that sees nobody | Gives the same answer by division alone |
| Even or odd only | Two people who count 7 and 3, and are both right | Compares counts that are not equal |
| The step must be odd | A silent bell and muddy shoes | Tells when the bell may be asked |
| Dots below a line | Quennadom's slate | Makes a picture of a sum |

## Think about it

1. A walker takes steps of $9$ on a dial with $13$ marks. How many walks are there, how many strokes, how many muddy walks? Why did you know the answer to "is $9$ a square" before you began?
2. A step of $18$ stops at the same stones as a step of $7$ on the dial with eleven marks, because $18=7+11$. What do the mud and the bell say now? Which of them is wrong, and why?
3. On a path with $9$ stones somebody walks with steps of $3$. Where do the four walks stop, and which part of our reason falls down?

::: {.answers}
**Answers.** 1. There are six walks. The strokes are $0+1+2+2+3+4=12$. The walks stop at $9,5,1,10,6,2$, so two are muddy. Both counts are even, and they had to be, for $9=3\cdot3$ is a square on each dial, as long as $3$ does not divide the number of marks. 2. The mud says three as before, for it only asks where a walk stops. The bell now rings $k$ times more in walk $k$, and that is $15$ more in all, so it says $22$. The bell is wrong: the step $18$ is even. 3. They stop at $3$, $6$, $0$ and $3$. The ways home are $3$, $3$, $0$ and $3$, and not $1$ to $4$ in another order. The number $9$ is not prime, and it shares the factor $3$ with the step.
:::

## History notes

**Two days after a letter.** In 1807 Carl Friedrich Gauss learned that Monsieur LeBlanc, who had been writing him letters about numbers for three years, was a woman called Sophie Germain. On 30 April he sent her a long answer. In it stood, without a proof, the lemma about the far half. Twelve days later he told his friend Olbers that the letter had led him back to the question, and that "only two days later" he had found "a new, very neat, and short proof" of the law. It rests on the lemma of the muddy shoes, and he printed it in 1808.

*Source: R. Laubenbacher and D. Pengelley, "Voici ce que j'ai trouvé: Sophie Germain's grand plan to prove Fermat's Last Theorem", arXiv 0801.1809.*
