---
title: The Numbers That Share Nothing
form: 2
quote: "I was shortened, and now I am number one of one."
by: "Letter 360 of 360"
---

Oliver had the best handwriting in the room, and so he also had the ink on his cuffs.

There were $360$ letters that evening. Each of them was to have a label, from "letter 1 of 360" to "letter 360 of 360", so that never again could one be lost without a gap in the numbers. But the ink was running low. The night sorter held the bottle up to the lamp and said that it would do for a hundred labels of this length and no more.

Then Oliver had his idea. Letter $90$ of $360$ is a fraction, and fractions can be shortened. "Letter 1 of 4" says the same and needs hardly any ink. Letter $75$ becomes $5$ of $24$. And no two letters can get the same label by this, because two different fractions of $360$ never have the same value.

For the short labels a pencil would do. The ink was only for the long ones, those that cannot be shortened and must still say "of 360". Letter $7$ of $360$ is one of them, and so is letter $89$. Everything now depended on how many such stubborn labels there are.

![Figure 1. Oliver, 360 labels, and not much ink.](figs/01-en.svg)

Will the bottle last? Guess first. How many of the $360$ labels cannot be shortened?

## A dozen labels

Oliver tried it with twelve letters. Letter $2$ of $12$ becomes $1$ of $6$, letter $3$ becomes $1$ of $4$, and letter $12$ of $12$ becomes $1$ of $1$.

![Figure 2. Twelve labels before and after. Four of them have to stay as they are.](figs/02-en.svg)

A label $k$ of $n$ can be shortened when there is a number greater than $1$ that divides both $k$ and $n$. If there is none, then $k$ and $n$ share nothing but the $1$, and they are called **coprime**. We count the numbers $k$ from $1$ to $n$ that are coprime with $n$. This number is written $\varphi(n)$ and called the **totient** of $n$. The sign $\varphi$ is Greek and is read "phi". So $\varphi(12)=4$, for the four labels $1$, $5$, $7$ and $11$.

What we want to know is $\varphi(360)$.

## Sixteen out of twelve

Now for a rule. The divisors of $12$, apart from $1$, are $2$, $3$, $4$, $6$ and $12$. All multiples of these can be shortened. So Oliver counted what he had to strike out:

| Divisor of 12 | Its multiples up to 12 | How many |
|---:|---|---:|
| 2 | 2, 4, 6, 8, 10, 12 | 6 |
| 3 | 3, 6, 9, 12 | 4 |
| 4 | 4, 8, 12 | 3 |
| 6 | 6, 12 | 2 |
| 12 | 12 | 1 |

These are $16$ labels struck out of $12$. "Then the bottle will last for ever," said Oliver.

Alice picked up label $12$. It had been struck out five times, once for each divisor. We know this kind of trouble, and we know a rule for it. But we can save some work first. Every multiple of $4$ is already a multiple of $2$, and every multiple of $6$ or $12$ is too. The divisors $4$, $6$ and $12$ strike out nothing that $2$ and $3$ have not struck out before.

![Figure 3. The strokes of the five divisors. The rows of 4, 6 and 12 bring nothing new.](figs/03-en.svg)

This is always so. A **prime** is a number greater than $1$ that only $1$ and the number itself divide, such as $2$, $3$, $5$, $7$ and $11$. Every number greater than $1$ is a multiple of at least one prime. So if some number greater than $1$ divides both $k$ and $n$, a prime does so too. When $6$ divides both, for example, $2$ also divides both. Therefore only the primes that divide $n$ matter. For $12$ these are $2$ and $3$. Let us call it a fault of $k$ if $2$ divides it, and another fault if $3$ divides it. Of the numbers up to $12$, $6$ have the first fault, $4$ the second, and the multiples of $6$ have both, which are $2$. The numbers without a fault are

$$12-6-4+2=4$$

One small thing makes the counting easy. If $d$ divides $n$, there are exactly $\frac nd$ multiples of $d$ from $1$ to $n$, and nothing is left over at the end.

## Three hundred and sixty labels

The primes of $360$, that is, the primes that divide it, are $2$, $3$ and $5$, for $360=2\cdot2\cdot2\cdot3\cdot3\cdot5$. A number that is a multiple of $2$ and of $3$ is also a multiple of $6$, and if $5$ divides it too, it is a multiple of $30$. In the same way every number that several different primes divide is a multiple of their product. We take this on trust from the volume T1. For numbers that are not primes it can be false: $12$ is a multiple of $4$ and of $6$, and not of $24$.

| Divided by | How many up to 360 | Together |
|---|---|---:|
| 2, 3, 5 | $180$, $120$, $72$ | 372 |
| 6, 10, 15 | $60$, $36$, $24$ | 120 |
| 30 | $12$ | 12 |

With the rule of 5.2 we get

$$\varphi(360)=360-372+120-12=96$$

There are $96$ stubborn labels, and the ink is enough for $100$. Oliver dipped his pen. There would even be enough for four mistakes.

## Each prime takes its share

Let us look at $96$ once more. Of the $360$ numbers, $2$ strikes out a half, and $180$ stay. Now comes $3$. There are $120$ multiples of $3$, but half of them are even and have gone already, so $3$ finds only $60$. That is one third of $180$. It leaves $120$. And $5$? Of its $72$ multiples $36$ are even and $24$ are multiples of $3$, and $12$ are both, so it finds $72-36-24+12=24$. That is one fifth of $120$, and $96$ stay.

![Figure 4. Two takes a half, three takes a third of the rest, five takes a fifth of what is still there.](figs/04-en.svg)

Each prime takes exactly its own share of what it finds. The order does not matter. If $5$ comes first, it takes $72$ of the $360$, then $3$ takes $96$ of the $288$, then $2$ takes $96$ of the $192$, and again $96$ stay. To see why, we multiply out two brackets:

$$\left(1-\frac12\right)\left(1-\frac13\right)=1-\frac12-\frac13+\frac16$$

On the right stands the rule of 5.2: take away the halves and the thirds, and give back the sixths. Now comes a third bracket. Each of the four terms is taken once times $1$ and once times $-\frac15$, and this makes eight:

$$\left(1-\frac12\right)\left(1-\frac13\right)\left(1-\frac15\right)=1-\frac12-\frac13-\frac15+\frac16+\frac1{10}+\frac1{15}-\frac1{30}$$

Multiply this by $360$, and you get $360-180-120-72+60+36+24-12$. These are the numbers of our table, each with its right sign. So the long sum is a short product:

$$\varphi(360)=360\cdot\frac12\cdot\frac23\cdot\frac45=96$$

For every $n$ it goes in the same way, with one bracket for each prime that divides $n$. It is important that the prime divides $n$. Up to $100$ there are $33$ multiples of $3$, and $67$ numbers stay. That is not $100\cdot\frac23$, which is about $66.67$. The number $3$ does not divide $100$, and so something is left over at the end.

::: {.verse}
**Letter Ninety Speaks**

| They wrote me ninety on the list,
|     Three hundred sixty strong.
| They took away what no one missed,
|     And I am not so long.
|
| By two, by three, by three, by five
|     They cut me to the core,
| And one of four is still alive
|     Worth all I was before.
|
| Next door is number eighty-nine.
|     No scissors cut him through.
| He takes up all the label's line
|     And half the next one too.
:::

## The cat in column seven

Oliver laid the finished labels on the floor to dry, thirty in a row and twelve rows, one below the other. He had left the ink bottle open. Euclid put one paw into it, thought it over, and walked away straight across the labels, from the first row to the last. He made twelve paw prints. When Oliver looked, he had stepped on $7$, $37$, $67$, and so on down to $337$, and each of these was a label that cannot be shortened.

"He knows the way," said Oliver. But Alice found the reason. One row down means $30$ more. The number $30$ is a multiple of $2$, of $3$ and of $5$, so adding it changes nothing about the faults. In each column either all twelve are stubborn or none is. The first row has $\varphi(30)=8$ stubborn numbers, and $12\cdot8=96$.

![Figure 5. The 360 labels in twelve rows of thirty. The 96 stubborn ones stand in eight columns, and somebody has walked down one of them.](figs/05-en.svg)

So the share depends only on which primes divide $n$. How often they do it does not matter.

| $n$ | Its primes | Brackets | $\varphi(n)$ |
|---:|---|---|---:|
| 30 | 2, 3, 5 | $\frac12\cdot\frac23\cdot\frac45$ | 8 |
| 360 | 2, 3, 5 | $\frac12\cdot\frac23\cdot\frac45$ | 96 |
| 100 | 2, 5 | $\frac12\cdot\frac45$ | 40 |
| 101 | 101 | $\frac{100}{101}$ | 100 |

## One letter more

The $96$ long labels were written. The ink stood a finger's breadth above the bottom. Then the flap of the letter box went, and one more letter fell in.

Now there were $361$. What does one letter more matter, thought Oliver, one label or two. Then he looked for the primes of $361$. It is not divided by $2$, by $3$ or by $5$, nor by $7$, $11$, $13$ or $17$. But $361=19\cdot19$. The only prime is $19$, and it strikes out no more than one number in nineteen:

$$\varphi(361)=361\cdot\frac{18}{19}=342$$

Now $342$ labels would have to be written in full, and there was ink for four. The night sorter looked at the late letter for some time. Then he opened the flap and put it out again, for the next post.

![Figure 6. 361 labels in a square of 19 by 19. Only the last column can be shortened.](figs/06-en.svg)

## The road so far

![Figure 7. From twelve labels to one letter too many.](figs/07-en.svg)

Oliver washed his cuffs, and while he did so he made up a rhyme, so that he would not forget it:

::: {.verse}
**What the Primes Take**

| Two came first and took a half
|     Of all the labels there.
| Three came next and took a third
|     Of what was left to share.
|
| Five came last and took a fifth
|     Of all that still remained.
| Had five come first and two come last,
|     No label had been gained.
|
| So ninety-six were left to write,
|     With ink for just four more,
| And Euclid signed a dozen, too,
|     While walking to the door.
:::

The next post was a sack of a thousand letters, and by mistake it had been put on the boat before anybody had looked at it. The night sorter could still ask questions across the water by lamp. But each answer took its time, and the boat left at six. A sum of taking away and giving back that nobody can finish, is it worth anything at all?

## The mathematical secret

> Two whole numbers are **coprime** if no number greater than $1$ divides both of them. The **totient** $\varphi(n)$ is the number of whole numbers from $1$ to $n$ that are coprime with $n$.
>
> **Only primes count:** $k$ and $n$ are coprime exactly when no prime divides both of them.
>
> **The product:** $\varphi(n)=n\left(1-\dfrac1p\right)\left(1-\dfrac1q\right)\cdots$, with one bracket for each of the different primes $p$, $q$ and so on that divide $n$.
>
> **One prime only:** $\varphi(p)=p-1$ for a prime $p$. The powers of a prime have the same share, for example $\varphi(361)=361-19$.

How to read the signs: $\varphi(n)$ is read "phi of $n$". There is only one bracket for a prime, even if it divides $n$ several times. The three dots stand for the brackets of the other primes. For $n=1$ there is no prime and no bracket, and $\varphi(1)=1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Coprime | A label that cannot be shortened | Recognize fractions in their shortest form |
| Only primes matter | Label 12, struck out five times | Keep the list of faults short |
| $\varphi(360)=96$ | A bottle with ink for a hundred | Know the size before you begin |
| The sum is a product | Each prime takes its share of the rest | Calculate in one line |
| Only which primes, not how often | A cat walks down column seven | Go from 30 to 360 |

## Think about it

1. How many of the labels "letter 1 of 210" to "letter 210 of 210" cannot be shortened? Use $210=2\cdot3\cdot5\cdot7$.
2. A sorting room with too much ink would like every label but the last to be written in full. For which numbers of letters is this so?
3. Someone says: "Up to $50$ one third of the numbers are multiples of $3$, so $50\cdot\frac12\cdot\frac23$ numbers are neither even nor multiples of $3$." How many are there in truth, and where is the mistake?

::: {.answers}
**Answers.** 1. $210\cdot\frac12\cdot\frac23\cdot\frac45\cdot\frac67=48$. 2. For the primes. If $n$ is a prime, no number from $1$ to $n-1$ shares a divisor with it, so $\varphi(n)=n-1$. If $n$ is greater than $1$ and not a prime, then it has a divisor between $1$ and $n$, and the label with that number can be shortened too. 3. There are $25$ even numbers, $16$ multiples of $3$ and $8$ multiples of $6$, so $50-25-16+8=17$ numbers stay. The product is about $16.67$, which cannot be a number of labels. The mistake is that $3$ does not divide $50$, so the multiples of $3$ are not exactly one third.
:::

## History notes

**The name came late.** The word totient was made up by James Joseph Sylvester, who liked to give new names to things. In 1879 he wrote in the American Journal of Mathematics that he would from then on call the "so-called" phi function of a number its totient. He also wanted another Greek sign for it, the tau. The word has stayed in English, and the tau has not. The formula with the brackets is still written with phi.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor.*

**A question of 1932.** If $n$ is a prime, then $\varphi(n)=n-1$. The number $\varphi(n)$ then divides $n-1$, for it is the same number. In 1932 Derrick Henry Lehmer asked whether this can also happen when $n$ is not a prime and greater than $1$. He showed that such a number would have to be odd and could not be divided twice by the same prime. So $361$ is out of the question. Nobody has found such a number, and nobody has shown that there is none.

*Source: "Lehmer's Totient Problem", Wolfram MathWorld.*
