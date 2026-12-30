---
title: The Same Law on Another Day
form: 2
quote: "Wood does not care who is right. That is why I like to talk to it."
by: "Quennadom, splitting logs"
---

Quennadom ties her firewood in bundles of three, and what cannot be tied goes into the stove first. Alice and Oliver had come to her with a chord. It was the chord of $5$, that is,

$$g=\zeta-\zeta^2-\zeta^3+\zeta^4.$$

Here $\zeta$ is an arrow of length $1$ rotated by a fifth of a round, the squares $1$ and $4$ have a plus sign, and the others have a minus sign. The day before, in the cave, they had multiplied $g$ by itself and found $g^2=5$. Now they wanted $g^3$, in order to hear what the number three had to say about it.

Alice needed one line: $g^3=g^2\cdot g=5g$. Oliver had begun without thinking. He had written down three brackets and started to multiply them, and as he takes one term from each bracket, he needed $4\cdot4\cdot4=64$ products. The table was too small for them. Quennadom had wood.

So Oliver cut sticks, one for each product, with three notches on each. The first notch says which term comes from the first bracket, $1$, $2$, $3$ or $4$, and the next two say the same for the second and the third. When Alice arrived with her one line, sixty-four sticks were lying on the kitchen floor.

Was that an afternoon thrown away, if the answer was known already?

![Figure 1. Quennadom's kitchen. Twenty bundles of three are tied, and four sticks are left, one of them in her hand.](figs/01-en.svg)

## Bundles of three

Quennadom looked at the sticks, not at the chord. She took up a stick with the notches $1,1,2$. With the last notch moved to the front that is $2,1,1$, and she looked for such a stick. After one more such shift it is $1,2,1$. She found that one too and tied all three together. The three products are equal, since the order of the factors does not matter. With sixty sticks it went like this, and they made twenty bundles.

Four sticks could not be tied. On them all three notches are the same, $1,1,1$ and $2,2,2$ and $3,3,3$ and $4,4,4$. A shift does not change such a stick, and there is only one of each. So Quennadom opened the door of the stove.

::: {.verse}
**What Goes into the Stove**

| She tied her sticks in threes, in threes,
|   she tied them with a bow,
| and sixty sticks lay down with ease
|   in bundles, in a row.
|
| But four were left, and none would do
|   to tie up with the rest.
| "Then in the stove with all of you,"
|   said she. "The odd burn best."
|
| "Oh no!" cried Alice. "Leave those be!
|   The bundles you may burn.
| These four will tell us, wait and see,
|   what we have come to learn."
:::

What was so valuable about them? The four single sticks are the products of three equal terms. A term with a minus sign keeps it, because minus times minus times minus is minus. Together they are

$$\zeta^3-\zeta^6-\zeta^9+\zeta^{12}.$$

This is a chord they knew. Each voice $a$ sings the part of $3a$, and we saw yesterday what happens then. The chord stays as it is if $3$ is a square on the dial with five marks, and changes to its opposite if it is not. The number $3$ is none there, so the four sticks make $-g$.

![Figure 2. A stick and its shifts make one bundle. A stick with equal notches stays alone.](figs/02-en.svg)

## Two accounts of one thing

Now there are two accounts of $g^3$, and they must agree. The short one is Alice's: $g^3=5g$. The long one is from the kitchen floor. Each bundle is three times one arrow, with plus or minus. So all bundles together are $3X$, where $X$ is a sum of twenty arrows with signs, and

$$5g=-g+3X.$$

Which arrows are in $X$ we need not know. To get rid of $g$, multiply everything by $g$ once more. Because $g^2=5$, this gives

$$5\cdot5=-5+3Y,\quad\text{or}\quad5\cdot(5+1)=3Y,$$

where $Y$ is again made of arrows. Three divides the right side, so it divides $5\cdot(5+1)$. It does not divide $5$, so it divides $5+1$.

Of course everybody knows that three divides $6$. But look at where this $+1$ came from. It is the minus sign of $-g$, and that said: $3$ is no square on the dial with five marks. With a plus sign it would be $5\cdot(5-1)=20$, and three does not divide $20$. So the sign of $3$ for $5$ decides where $5$ stands on the dial with three marks: at $-1$, which is $2$, or at $1$. There $1$ is the only square. Hence $5$ is no square on the dial of $3$.

What was known is the answer of the dial of $5$ about $3$. What is new is the answer of the dial of $3$ about $5$. The sticks give the first and the short account gives the second. As both speak of the same number $g^3$, the two answers must agree. Oliver's afternoon was not thrown away.

![Figure 3. The cube of the chord, calculated in two ways.](figs/03-en.svg)

## Seven notches

Now the chord of $3$, and the power $7$. The chord has two arrows, $g=\zeta-\zeta^2$, and here $\zeta$ is a third of a round. From the cave we know that $g^2=-3$.

- **The short account.** $g^7=(g^2)^3\cdot g=(-3)^3g=-27g$. On the dial with seven marks $-27$ stops at $1$, for $-27=1-28$. Euler's test says what this means: a number to the power $3$ stops at $1$ on this dial if it is a square there, and at $-1$ if not. So $-3$ is a square on the dial of $7$. It is, for it stops at $4$.
- **The sticks.** There are $2^7=128$ sticks with seven notches. Two are single, $1,1,1,1,1,1,1$ and $2,2,2,2,2,2,2$. The other $126$ make $18$ bundles of seven. The single ones are $\zeta^7-\zeta^{14}$, and as three steps are a full round here, that is $\zeta-\zeta^2$, the chord itself. So $7$ is a square on the dial of $3$.
- **The comparison.** $-27g=g+7X$. Both signs are plus, and what is left over, $-28g$, is seven times something.

## With any two primes

Let $p$ and $q$ be different odd primes, and let $g$ be the Gauss sum of $p$. We know that $g^2$ is $p$ if $p$ leaves $1$ when it is divided by $4$, and $-p$ if it leaves $3$. For this number with its sign one writes $p^*$, read "p star". So $5^*=5$ and $7^*=-7$. The symbol $\left(\frac ap\right)$ is the sign of $a$ on the dial of $p$ and no fraction. Take $g$ to the power $q$.

- **The short account.** The number $q-1$ is even, so $g^q=g\cdot(g^2)^{\frac{q-1}2}=(p^*)^{\frac{q-1}2}g$. By Euler's test the power stops at the sign $\left(\frac{p^*}q\right)$ on the dial of $q$. So it is this sign plus a multiple of $q$, as $-27$ was $1-28$.
- **The sticks.** Each stick has $q$ notches. A stick and its shifts make a bundle of $q$, and the sticks with equal notches remain. These make the chord in which $a$ sings the part of $qa$, and that is $\left(\frac qp\right)g$. The bundles are $q$ times a sum of arrows.
- **The comparison.** So $\left(\frac{p^*}q\right)g$ and $\left(\frac qp\right)g$ differ by $q$ times a sum of arrows. Multiply by $g$. Then the number $\left(\left(\frac{p^*}q\right)-\left(\frac qp\right)\right)p^*$ is $q$ times a sum of arrows as well.

The bracket is a difference of two signs, so it is $0$, $2$ or $-2$. Suppose it is $2$ or $-2$. Then $q$ divides $2p$. But $q$ is an odd prime and not $p$, so it does not. The bracket is $0$, and the signs are equal:

$$\left(\frac{p^*}q\right)=\left(\frac qp\right).$$

Here the professor cleared his throat. We know that $2p$ is $q$ times a sum of arrows. Must it then be $q$ times a whole number? It must, he said, but this needs a proof, and we take it on trust from him. For $3$ and $5$ we may look for ourselves: from $30=3Y$ we get $Y=10$.

## Where the exception went

This law has no exception, and the old one had one. Where has it gone? Ask the dial with $11$ marks about $7$, and it says no. Ask it about $7^*=-7$, which stops at $4$. It says yes, for $4$ is a square, and so does the dial with $7$ marks about $11$.

| $q$ | Is $7$ a square for $q$? | Is $-7$ a square for $q$? | Is $q$ a square for $7$? |
|:---:|:---:|:---:|:---:|
| 3 | yes | no | no |
| 5 | no | no | no |
| 11 | no | yes | yes |
| 13 | no | no | no |

The last two columns agree in each row. The second column differs from them at $3$ and $11$, the primes that leave $3$ when they are divided by $4$, for there $-1$ is no square and the minus sign changes the answer. So the two laws say the same, and the exception is now in the star.

![Figure 4. The dial with eleven marks. The mirror takes 7 to its opposite number 4, and 4 is a square.](figs/04-en.svg)

## A bundle of two

Quennadom wanted to know if one might also tie in fours. She cut a stick with the notches $1,2,1,2$. After one shift it was $2,1,2,1$, and after two shifts it was the old stick again. This is a bundle of two, and it cannot be tied with the others.

With five notches this cannot happen. Suppose a stick comes back after two shifts. Then its first notch is equal to the third, the third to the fifth, the fifth to the second and the second to the fourth. So all five are equal, and it is a single stick. It is the same for every prime $q$ and every number $d$ of shifts from $1$ to $q-1$, because steps of $d$ reach every place on a dial with $q$ marks. With four marks, steps of two reach only half of the places.

![Figure 5. Four notches can come back after two shifts. With five notches, steps of two reach every place.](figs/05-en.svg)

## Why prove it twice?

Pirrakarr's field had been enough. The law is not truer today than it was the day before yesterday.

| | The field | The chord |
|:---|:---|:---|
| What is counted | Trees on two sides of a rope | Sticks in bundles of $q$ |
| Why two dials meet | They share a field | They give two accounts of $g^q$ |
| The exception | An odd number of trees | The minus sign in $p^*$ |
| What it needs | A pencil | Arrows, and one fact on trust |

The difference shows when one asks something new. Which numbers are cubes on a dial, and is there a law for them too? The field has no answer, because it knows only even and odd. The chord can be sung with three kinds of signs instead of two, and it does lead to such a law. That was one reason why Gauss kept looking for more proofs of a theorem he had already proved.

## The road so far

![Figure 6. The road so far.](figs/06-en.svg)

::: {.verse}
**Two Proofs**

| One proof walked out across the land
|   and planted, tree by tree.
| One stayed at home with sticks in hand
|   and tied them, three by three.
|
| They came by roads that do not meet,
|   they knocked, and at the door
| each saw that someone's muddy feet
|   had stood there just before.
:::

In the evening the twenty bundles were burning, and the four sticks lay on the shelf beside the quinces. Quennadom sent her regards to the eastern hill, and said that they were not meant for anybody.

The bundle of two still lay on the floor. About a dial with four marks, or with fifteen, this law says nothing. But people ask. If somebody wants to know quickly whether $2$ is a square for $15$, may one use the law and hope for the best?

## The mathematical secret

> **The number with its sign:** for an odd prime $p$ let $p^*=\left(\frac{-1}p\right)p$, that is, $p$ if $p$ leaves $1$ when it is divided by $4$, and $-p$ if it leaves $3$. The Gauss sum $g$ of $p$ has $g^2=p^*$.
>
> **Two accounts of a power:** let $q$ be an odd prime different from $p$. Then, up to $q$ times a sum of arrows $\zeta^a$ with integers in front,
> $$\begin{gathered}g^q=(p^*)^{\frac{q-1}2}g\equiv\left(\frac{p^*}q\right)g,\\ g^q\equiv\sum_{a=1}^{p-1}\left(\frac ap\right)\zeta^{aq}=\left(\frac qp\right)g.\end{gathered}$$
>
> **The law of quadratic reciprocity, short form:**
> $$\left(\frac{p^*}q\right)=\left(\frac qp\right).$$

The sign $\equiv$ means here that the two sides differ only by $q$ times such a sum. The symbol $\left(\frac ap\right)$ is $1$ if $a$ is a square on the dial of $p$, $-1$ if not, and it is never a fraction.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A power as sticks | One notch for each bracket | Shows all products of $g^q$ |
| Bundles of $q$ | One stick and its shifts | Takes away all products except $p-1$ |
| Single sticks | The four in front of the stove | They are $\left(\frac qp\right)g$ |
| Two accounts | $5g=-g+3X$ | Ties the dial of $p$ to the dial of $q$ |
| $p^*$ | $-7$ instead of $7$ | Takes the exception out of the law |
| $q$ is prime | The stick $1,2,1,2$ is a bundle of two | Without it the bundles are not complete |

## Think about it

1. The chord of $3$ is $g=\zeta-\zeta^2$. Oliver takes it to the power $5$. How many sticks are there, how many bundles of five, and how many single sticks?
2. Go on with $p=3$ and $q=5$. What is $3^*$, and where does $(3^*)^2$ stand on the dial with five marks? What does this say about $5$ on the dial with three marks?
3. Write down $13^*$, $19^*$ and $29^*$. For which of these primes is the star not needed?

::: {.answers}
**Answers.** 1. There are $2^5=32$ sticks. Two are single, $1,1,1,1,1$ and $2,2,2,2,2$, and the other $30$ make six bundles. 2. $3^*=-3$, and $(-3)^2=9$ stands at $4$, that is, at $-1$. So the short account has the sign $-1$, and the account in sticks must have it too. The number $5$ is no square for $3$. A look at the dial confirms it, for $5$ stands at $2$. 3. $13^*=13$, $19^*=-19$, $29^*=29$. For $13$ and $29$ the star changes nothing. They leave $1$ when they are divided by $4$.
:::

## History notes

**One more proof, in the margin.** Gotthold Eisenstein, to whom we owe the field with the rope, died in October 1852, at the age of twenty-nine. A month later his parents wrote to Gauss. They sent him their son's copy of Gauss's book on numbers, for which, they said, the boy had had no other name than "my Gauss". It was full of notes and had sheets put in between the pages. On one of them stands a proof of the law of reciprocity that had never been printed, dated 26 January 1845. It uses neither trees nor sticks, but the function called tangent. The proof with the rope was already in print when he wrote this one down.

*Source: F. Lemmermeyer, "Ein Brief von Eisensteins Eltern an Gauss", arXiv 2101.04519, 2021.*
