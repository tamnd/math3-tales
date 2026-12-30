---
title: The Answer from the Other Side
form: 2
quote: "We have not been on speaking terms for eleven years, and in all that time he has not once contradicted me."
by: "Quennadom, to the postman"
---

Two hills looked at each other across a valley, and for eleven years neither had said good morning. On the eastern hill grew pears, and among the pears lived Pirrakarr, who plaited rope and believed only what he had seen. On the western hill grew quinces, and there Quennadom kept a bell. Between them lay fog, a field that belonged to both, and a silence that belonged to both as well.

Behind each house lies a stone dial, a round path of marks numbered from $0$. Pirrakarr's dial has seven marks, and so his number is $7$. Quennadom's has eleven, and her number is $11$. A number is walked round a dial step by step until it stops at a mark: on his dial $11$ goes once round and stops at $4$. One morning Quennadom walked all the squares round her dial, looked whether $7$ was among them, and called over the valley, "No!" Pirrakarr looked for $11$ on his dial and called back, "Yes!" The fog swallowed everything except the last word. Each looked once more at the dial behind the house. She still found no, he still found yes, and both shut the door.

"One of us is a liar," said Pirrakarr to Alice and Oliver, eleven years later, and gave them each a pear. "I have looked at my dial again every spring. It is not me."

![Figure 1. Quennadom’s hill in the west, Pirrakarr’s hill in the east. Through the fog comes only the last word.](figs/01-en.svg)

Which of the two had lied?

## Two dials and two questions

On a dial with $p$ marks, a number is called a **square** if it stops where some $x\cdot x$ stops, and $0$ does not count. Alice walked them all. On the dial with seven marks the numbers $1$ to $6$ have the squares $1,4,2,2,4,1$. So $1$, $2$ and $4$ are squares there, and $11$, which stops at $4$, is one of them. On the dial with eleven marks the squares are $1$, $3$, $4$, $5$ and $9$. There is no $7$.

![Figure 2. The two dials. A blue mark is a square. On the left 11 goes round and stops at the blue 4, on the right 7 stops at an empty mark.](figs/02-en.svg)

So nobody had lied. He had answered whether $11$ is a square on a dial with $7$ marks, and she whether $7$ is a square on a dial with $11$ marks. For eleven years each had checked the wrong question.

There is a short sign for such questions, the Legendre symbol. For an odd prime $p$,

$$\left(\frac ap\right)=\begin{cases}1&\text{if }a\text{ is a square on the dial of }p,\\-1&\text{if it is not,}\\0&\text{if }a\text{ stops at }0.\end{cases}$$

It looks like a fraction and is none. Nothing is divided, and what stands below is the dial. Pirrakarr's morning was $\left(\frac{11}7\right)=1$, and Quennadom's was $\left(\frac7{11}\right)=-1$.

::: {.verse}
**Eleven Years**

| She rang her bell and shouted, "No!"
|   He heard it by his wall,
| and looked, and saw a yes, and so
|   he trusts her not at all.
|
| He called his "Yes!" across the dew.
|   She heard it, shook her head,
| and tried it on her dial too,
|   and no was what it said.
|
| So each was sure the other lied,
|   and neither came to tea,
| and both had looked, and both replied
|   as right as right can be.
:::

## A table that is its own mirror

Oliver drew a sensible conclusion. A dial with seven marks has never heard of eleven, and a dial with eleven marks has never heard of seven. So the two answers have nothing to do with each other, and one may as well throw a coin for each.

That can be tested. They took the fourteen odd primes from $3$ to $47$ and asked each about each of the others. The answer to "is $p$ a square on the dial of $q$" went into row $p$ and column $q$, blue for yes and sand for no. If Oliver was right, the colours had to lie about without any order.

![Figure 3. Row p, column q: blue means that p is a square on the dial of q. A ring marks the places where the mirror image has the other colour.](figs/03-en.svg)

They did not. The question for $p$ and $q$ and the question for $q$ and $p$ lie opposite each other across the diagonal, like a face and its reflection. And in most places the reflection has the same colour. There are $91$ pairs of primes in the table, and in $63$ of them the two answers agree. With coins one would expect about $45$.

In $28$ pairs they are opposite, and these are not scattered either. The rows of $5$, $13$, $17$, $29$, $37$ and $41$ have no ring at all. In each of the other eight rows there is a ring wherever two of those eight meet, and nowhere else. What do $5,13,17,29,37,41$ have in common? Each of them leaves $1$ when it is divided by $4$, and the other eight, $3,7,11,19,23,31,43,47$, leave $3$.

| $p$ divided by 4 leaves | $q$ divided by 4 leaves | The two answers |
|:---:|:---:|:---|
| 1 | 1 | the same |
| 1 | 3 | the same |
| 3 | 1 | the same |
| 3 | 3 | opposite |

Seven leaves $3$, and so does eleven. The two keepers had quarrelled over one of the $28$ pairs in which both are right and still say the opposite.

Only now did Professor Abel give the thing its name. When $p$ and $q$ are two different odd primes, the two answers are the same, unless both primes leave $3$ when they are divided by $4$, and then they are opposite. This is the law of **quadratic reciprocity**. "Quadratic" is about squares, and "reciprocity" means that each asks the other. In one line:

$$\left(\frac pq\right)\left(\frac qp\right)=(-1)^{\frac{p-1}2\cdot\frac{q-1}2}.$$

The left side is $1$ when the answers agree and $-1$ when they differ. The right side only asks whether the exponent is even or odd. Take away the mark $0$, and $\frac{p-1}2$ is half of the marks that remain. If $p$ leaves $1$, a multiple of four remains, and its half is even: for $13$ it is $6$. If $p$ leaves $3$, the half is odd: for $11$ it is $5$. A product is odd only if both factors are odd. For $7$ and $11$ the product is $3\cdot5=15$, and $(-1)^{15}=-1$. For $5$ and $11$ it is $2\cdot5=10$, and $(-1)^{10}=1$.

Oliver was ready to believe it for ever. The professor asked him how many primes he had left out. Nearly all of them, Oliver had to say. The next tale begins to look for a reason that holds for those too. First let us see what the law can do.

## Down the stairs

Is $5$ a square on the dial with $41$ marks? One can walk twenty squares. Or one can swap the two numbers and ask whether $41$ is a square on the dial with $5$ marks. Five leaves $1$ when it is divided by $4$, so the answers agree. On the small dial $41$ stops at $1$, which is $1\cdot1$. The answer is yes, on both dials. Indeed $13\cdot13=169=5+4\cdot41$.

Now let us ask something for which nobody would like to walk: is $219$ a square on the dial with $383$ marks?

The number $219=3\cdot73$ is not prime, and the law speaks about primes only. So we ask about $3$ and about $73$ and multiply the two signs. That is allowed, as we know from the Cave of Echoes in the last chapter, but one thing about it is strange: no times no is yes. On the dial with seven marks neither $3$ nor $5$ is a square. Their product $15$ stops at $1$, and that is one.

- For $3$: both $3$ and $383$ leave $3$, so the swap changes the answer to its opposite. On the dial with three marks $383$ stops at $2$, which is no square there. The opposite of no is yes.
- For $73$: it leaves $1$, so the answer stays. On its dial $383$ stops at $18=2\cdot3\cdot3$. The factor $3\cdot3$ is a square on every such dial and gives yes. There remains the question for $2$.

![Figure 4. From 383 down to two small questions. An arrow with a cross changes the answer to its opposite.](figs/04-en.svg)

The law does not answer the last one, because $2$ is not odd. The number $2$ has a rule of its own, and so has $-1$, the mark just before $0$. We met both in the last chapter:

| On the dial of $p$ | 3 | 5 | 7 | 11 | 13 | 17 | The rule |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| Is $2$ a square? | no | no | yes | no | no | yes | yes if $p$ divided by 8 leaves 1 or 7 |
| Is $-1$ a square? | no | yes | no | no | yes | yes | yes if $p$ divided by 4 leaves 1 |

Now $73=9\cdot8+1$, so $2$ is a square there. Yes times yes is yes, and $219$ is a square on the dial with $383$ marks. The law does not say of which number. Oliver looked for it until evening: $169\cdot169=219+74\cdot383$.

## One number and all dials

One can also keep the number and let the dial change. On which dials with a prime number $p$ of marks is $3$ a square?

We swap again and ask about $p$ on the dial of $3$. Divide $p$ by $3$: if it leaves $1$, the answer there is yes, and if it leaves $2$, it is no. Then divide $p$ by $4$: if it leaves $3$, the swap changes the answer. Both remainders are known as soon as one knows what $p$ leaves when it is divided by $12$. So the primes can be put on a clock with twelve hours. A prime greater than $3$ stands at $1$, $5$, $7$ or $11$, since at the other hours each number is divisible by $2$ or by $3$.

![Figure 5. The primes from 5 to 97 on a clock with twelve hours. At one and at eleven o’clock 3 is a square on their dial, at five and seven it is not.](figs/05-en.svg)

| Hour of $p$ | Is $p$ a square on the dial of 3? | Does the swap change it? | Is $3$ a square on the dial of $p$? |
|:---:|:---:|:---:|:---:|
| 1 | yes | no | yes |
| 5 | no | no | no |
| 7 | yes | yes | no |
| 11 | no | yes | yes |

So $3$ is a square on the dial of $97$, which stands at one o'clock, and indeed $10\cdot10=3+97$. On the dial of $101$, at five o'clock, it is not. If the law is true, these four hours answer for all primes greater than $3$.

## The road so far

![Figure 6. The road so far.](figs/06-en.svg)

::: {.verse}
**When Two Primes Ask**

| Two primes are asking, each in turn,
|   "Am I a square with you?"
| Count each in fours, and you will learn
|   if one reply will do.
| If one is left by either prime,
|   the answers will agree.
| They're opposite, and every time,
|   if both are left with three.
:::

Alice proposed that somebody should tell Quennadom that she had been right all the time. It would mean, said Pirrakarr, that he had been right all the time too, and one does not walk through fog for that.

But one thing left the children no peace. How can a dial with seven marks know what happens on a dial with eleven? To find out, one would have to see how a yes or a no is made. So the question for tomorrow is this: is there something on a dial that one can count, and that says yes or no without anybody looking for a square?

## The mathematical secret

> **Square on a dial:** let $p$ be an odd prime. A number $a$ that $p$ does not divide is a **quadratic residue** modulo $p$ if $a\equiv x^2\pmod p$ for some $x$. If there is no such $x$, it is a non-residue. The **Legendre symbol** $\left(\frac ap\right)$ is $1$ for a residue, $-1$ for a non-residue, and $0$ if $p$ divides $a$.
>
> **The law of quadratic reciprocity:** for two different odd primes $p$ and $q$,
> $$\left(\frac pq\right)\left(\frac qp\right)=(-1)^{\frac{p-1}2\cdot\frac{q-1}2}.$$
> So the two symbols are equal, unless $p\equiv q\equiv3\pmod 4$, and then they are opposite.
>
> **The two extra rules:** $\left(\frac{-1}p\right)=1$ exactly when $p\equiv1\pmod4$, and $\left(\frac2p\right)=1$ exactly when $p\equiv1$ or $7\pmod8$.
>
> **An example with one top:** for a prime $p>3$, $\left(\frac3p\right)=1$ exactly when $p\equiv1$ or $11\pmod{12}$.

The sign $a\equiv b\pmod p$ means that $a$ and $b$ stop at the same mark on a dial with $p$ marks. The law is stated here. It is not proved yet.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\left(\frac ap\right)$ | A yes or a no, with the dial below | Asks "is it a square" in one sign, and is no fraction |
| Two questions | Two hills that shout | Shows why both keepers were right |
| The law | A table that is its own mirror | Changes one question into the other |
| Both leave 3 when divided by 4 | The rings in the table | The only case in which the answers are opposite |
| Factor, swap, walk round | A staircase from 383 down | Answers without looking for a square |
| Keep the number, change the dial | A clock with twelve hours | One rule for all primes |

## Think about it

1. Is $29$ a square on the dial of $43$? Say at each step why the answer stays or changes.
2. Why must the question for $23$ and $47$ have two different answers? Which of the two is quick to see?
3. For which primes $p$ is $5$ a square? Why is a clock with five hours enough here, though $3$ needed twelve?

::: {.answers}
**Answers.** 1. No. Divided by $4$, the number $29$ leaves $1$. So the swap changes nothing, and we may ask about $43$ on the dial of $29$. It stops at $14=2\cdot7$. There $2$ is not a square, since $29$ leaves $5$ when it is divided by $8$, and $7$ is one, since $6\cdot6=7+29$. No times yes is no. 2. Both leave $3$ when they are divided by $4$. On the dial of $23$ the number $47$ stops at $1$, and that is a square. So $23$ is not a square on the dial of $47$. 3. For $p=5$ no, since there it stops at $0$. For the others: yes if $p$ divided by $5$ leaves $1$ or $4$. The number $5$ leaves $1$ when it is divided by $4$, so no swap ever changes the answer, and what $p$ leaves there does not matter.
:::

## History notes

**A year of torment.** Carl Friedrich Gauss found the law in March 1795 by trying numbers, as Alice and Oliver did. A table was not enough for him. "For a whole year this theorem tormented me and absorbed my greatest efforts," he wrote later. On 8 April 1796 he had a proof, and he was eighteen. He called the law the golden theorem, came back to it all his life, and published six proofs. Others went on, and one list on the internet has counted $266$.

*Source: review of the English "Disquisitiones Arithmeticae", Canadian Mathematical Bulletin; Warnock, "Investigating Proofs of the Quadratic Reciprocity Law", Georgia College; S. Wright, "Quadratic Residues and Non-Residues: Selected Topics", arXiv 1408.0235.*

**The man whose symbol it is.** Euler had met the law before, and Adrien-Marie Legendre stated it in 1785 in the form that we use. He also invented the symbol, to be able to say it in one short line. His proof had a hole: at one place he needed primes of a certain kind, could not show that there are any, and said so himself. So the symbol carries his name, and the first full proof belongs to a young man of eighteen.

*Source: J. J. O'Connor and E. F. Robertson, "Adrien-Marie Legendre", MacTutor; S. Wright, as above.*
