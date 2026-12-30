---
title: Doubling Instead of Walking
form: 2
quote: "I was at four hundred and twelve. Then somebody asked me whether I took sugar."
by: "Oliver, over a cold cup"
---

The table on the upper floor has ninety-seven chairs and one salt cellar, and both numbers are the fault of Domgrun's grandfather. He wanted no quarrel over the salt. So he made a rule. *After each great feast the count begins anew. On evening 0 the salt stands before chair 1. Whoever has it passes it on the next evening to the chair with three times his number, counted round the table.*

The salt goes from $1$ to $3$, $9$, $27$ and $81$. Three times $81$ is $243$, which is two rounds and $49$, so on evening $5$ it is at chair $49$. After $k$ evenings it stands on $3^k$ modulo $97$, where $3^k$ is the product of $k$ threes.

![Figure 1. The table with ninety-seven chairs and the first five moves of the salt.](figs/01-en.svg)

The last great feast was yesterday, so tonight is evening $0$. The next one is on evening $1000$. Domgrun wants the soup to be carried first to the guest who will have the salt then. The cards with the names are written today, and so she needs the number of his chair by tea time. Oliver sharpened a pencil and began to multiply by three. Is there a way to evening $1000$ that does not go through all the evenings before it?

## The evening in the middle

Suppose that somebody knew the chair of evening $500$, and let it be $a$. From there it is another $500$ evenings, and these multiply by $3^{500}$ once more. So the chair of evening $1000$ is $a\cdot a$. Alice wrote this down and had only half the way left. Evening $500$ comes from evening $250$, and that from evening $125$.

The number $125$ is odd. But evening $124$ comes from evening $62$, and then one more passing on is to be done by hand: square and multiply by three. In this way Alice went down to evening $1$, where the salt is at chair $3$, and then up again with numbers.

One step, slowly. On evening $3$ the salt is at chair $27$. Evening $6$ is twice as far, so its chair is $27\cdot27=729$. That is seven rounds and $50$, for $7\cdot97=679$. Evening $7$ is one more passing on: $3\cdot50=150$, and this is chair $53$. All the other steps go like this one.

| Evening | 1 | 3 | 7 | 15 | 31 | 62 | 125 | 250 | 500 | 1000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Step | | $a^2\cdot3$ | $a^2\cdot3$ | $a^2\cdot3$ | $a^2\cdot3$ | $a^2$ | $a^2\cdot3$ | $a^2$ | $a^2$ | $a^2$ |
| Chair $a$ | 3 | 27 | 53 | 85 | 44 | 93 | 48 | 73 | 91 | 36 |

![Figure 2. Fourteen products to evening 1000. Each arrow is a squaring, and a blue disc is one more passing on, times three.](figs/02-en.svg)

There are nine squarings and five products with $3$, so fourteen products in place of $999$. The method is called **repeated squaring**. The evening is doubled each time, and the chair is squared. Oliver, who had looked over her shoulder, had doubled the chair as well and come from $91$ to $85$. But five hundred more evenings do not carry the salt on by $91$ chairs. They multiply it.

The numbers stay small because one goes back to the table after each product. A chair is at most $96$, so a square is at most $9216$. Without this one would have to write down $3^{1000}$, which has $478$ digits, and divide it at the end.

::: {.verse}
**Halves**

| He went from chair to chair all day
|     And wrote down every one.
| She halved the way, and halved the way,
|     And halved it, and was done.
|
| Four hundred steps and twelve he had
|     When somebody poured tea.
| The way is long, but not so bad
|     When half of it goes free.
:::

## Domgrun and her weights

Domgrun trusts no result that has been found in one way only. She has a pair of scales with the weights $1,2,4,8$ and so on, each twice the one before, and each just once. She put $1000$ on the scales: $512+256+128+64+32+8$. Then she squared nine times and got the chairs of these evenings.

| Evening | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Chair | 3 | 9 | 81 | 62 | 61 | 35 | 61 | 35 | 61 | 35 |

![Figure 3. The weights that make 1000, and the chairs that belong to them. The product of the six chairs is the chair of evening 1000.](figs/03-en.svg)

The product of the six is $62\cdot35\cdot61\cdot35\cdot61\cdot35$. And $61\cdot35=2135=22\cdot97+1$ is on chair $1$. So two pairs fall out, and $62\cdot35=2170=22\cdot97+36$ is left. That is chair $36$ again. This way also has nine squarings and five products.

How long does such a way get? With each doubling of the evening only one or two products are added.

| Evening | Walking | Doubling |
|---:|---:|---:|
| 100 | 99 | 8 |
| 1000 | 999 | 14 |
| 1 000 000 | 999 999 | 25 |
| 1 000 000 000 | 999 999 999 | 41 |

There is a trap in the shortcut that suggests itself next. Whole rounds may be left out, so why not make the $1000$ smaller first? Oliver took off ten rounds of $97$, kept evening $30$, and found chair $47$. But only the chairs go in rounds of $97$. By Fermat's little theorem $3^{96}$ is $1$, so the salt is back after $96$ evenings, and evenings may be left out in rounds of $96$. This leaves evening $40$, and there the salt is at $36$.

## Locks and tests

The lock called RSA, which is used for letters on the internet, needs such powers with an exponent of perhaps $600$ digits. How many weights would Domgrun need for that? Ten doublings make $1024$, so ten weights do for about three digits, and some $2000$ weights do for all. That makes at most $4000$ products. A computer does them before you have found your glasses.

Even a prime test comes out of it that is quicker than Wilson's. If $n$ is an odd prime, $2^{n-1}$ leaves $1$ at $n$. For $91$ Alice found $2^{90}\equiv64$ in nine products. So $91$ is not a prime, and she knew it without having seen a divisor. In the other direction one must be careful: $2^{340}$ does leave $1$ at $341$, and $341=11\cdot31$. Who fails the test is no prime. Who passes it may be one.

## The way back

"I want the salt before my own chair at the feast," said Domgrun, "and I sit on chair $1$." Then it must start on another chair $x$, with $36x\equiv1\pmod{97}$. This is the inverse of $36$. It was not too late, for the salt had not started yet. Trying could take ninety-six products. Alice took Euclid's algorithm of the rope tale and wrote below each remainder how many times $36$ it is, up to rounds.

| Remainder | 97 | 36 | 25 | 11 | 3 | 2 | 1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| times $36$ | 0 | 1 | $-2$ | 3 | $-8$ | 27 | $-35$ |

The $25$ is $97-2\cdot36$, so $-2$ times $36$. The $11$ is $36-25$, so $1-(-2)=3$ times. What is done above is done below as well. This is called the **extended Euclidean algorithm**. At the end $1$ is $-35$ times $36$, and $-35$ is chair $62$.

![Figure 4. The two rows go down together. Each number is the last but one, less the last one times the number below.](figs/04-en.svg)

This too is quick, for a remainder is less than half of the last but one. Take $36$ after $97$: it is less than half, and the next one, $25$, is smaller still. Take $25$ after $36$: it is more than half, so it goes in only once, and what is left is less than half. Domgrun carried the salt cellar to chair $62$ and told nobody.

## The road so far

![Figure 5. From one salt cellar to a way with fourteen products.](figs/05-en.svg)

At tea Oliver was at evening $412$ and chair $16$. He drank with one hand. At a quarter to twelve at night he came to evening $1000$ and to chair $36$, so all three had the same number, and he had a list on forty sheets.

::: {.verse}
**The Salt**

| To one, to three, to nine it goes,
|     And on, night after night.
| The man on five sees, down the rows,
|     The salt go out of sight.
|
| And seven looks, and ten looks too,
|     Each evening, for their share.
| The soup is hot, the salt is due
|     On any other chair.
:::

The list knew something that the fourteen products did not. On evening $48$ the salt was at chair $1$ again, and from there everything repeated itself. It sees $48$ chairs, half of the $96$ that are not chair $0$, and chair $62$ is one of them. The guests on $5$, $7$ and $10$ have been eating soup without salt since the days of the grandfather.

![Figure 6. The ninety-seven chairs, written in rows. The filled ones get the salt. There are forty-eight of them, and forty-eight others wait. Chair 0, with a dashed edge, is left out of the count.](figs/06-en.svg)

Forty-eight and forty-eight: can that be chance? Why did the salt visit only half of the chairs?

## The mathematical secret

> **Repeated squaring.** Let $e=2f$ or $e=2f+1$. Then $a^e=(a^f)^2$ or $a^e=(a^f)^2\cdot a$. After each product one takes the remainder modulo $n$.
>
> **The cost.** Let $e$ have $L$ binary digits, and let $s$ of them be $1$. Then $L-1$ squarings and $s-1$ products with $a$ are enough, at most $2\log_2e$ together.
>
> **Smaller exponents.** If $\gcd(a,n)=1$ and $e\equiv e'\pmod{\varphi(n)}$, then $a^e\equiv a^{e'}\pmod n$. The exponent may be reduced modulo $\varphi(n)$, and in general not modulo $n$.
>
> **The inverse by Euclid's algorithm.** Begin with the pairs $(n,0)$ and $(a,1)$. From two pairs $(r,c)$ and $(r',c')$ make $(r-qr',\,c-qc')$, where $q$ is the whole quotient of $r$ and $r'$. For each pair $r\equiv ca\pmod n$. When $r=1$, its $c$ is the inverse of $a$.

How to read the signs: $a^e$ is said "a to the power e", and $e$ is the exponent. Binary digits are the digits $0$ and $1$ when one counts in twos. For $1000$ they are $1111101000$, which says what weights are on the scales. The number $\log_2e$ says how often one must double to get from $1$ to $e$. A dash as in $e'$ makes a second name out of the first.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Repeated squaring | The evening in the middle | Reach large powers in few steps |
| Binary digits | Domgrun's weights | See which squares are needed |
| Remainder after each product | Never beyond $9216$ | Keep the numbers small |
| Exponent modulo $\varphi(n)$ | Evenings in rounds of 96 | Shorten the exponent without a mistake |
| Euclid with a second row | The salt starts at chair 62 | Find an inverse without trying |

## Think about it

1. Find $3^{45}$ modulo $101$. The halves are $45,22,11,5,2,1$. How many products do you need?
2. Find the inverse of $7$ modulo $20$ with the two rows.
3. The two dials can be joined step by step too. A number leaves $2$ at $3$, $3$ at $5$ and $2$ at $7$. Begin with $2$, add threes until it is right at $5$, and then add fifteens until it is right at $7$.

::: {.answers}
**Answers.** 1. The chairs are $3$, then $9$, $41$, $94$, $49$ and $32$, for the exponents $1,2,5,11,22,45$. These are five squarings and three products with $3$, eight in all. 2. The remainders are $20,7,6,1$, and below them stand $0,1,-2,3$. So the inverse is $3$, and $3\cdot7=21$. 3. $2$, $5$, $8$: the number $8$ is right at $3$ and at $5$. Then $8$, $23$: the number $23$ is right at $7$ too, for $23=3\cdot7+2$. Fifteens change nothing at $3$ and at $5$.
:::

## History notes

**Is there a shorter way?** Repeated squaring takes six products to $x^{15}$. Five are enough: $x^2$, $x^3$, $x^6$, $x^{12}$ and $x^{15}$, for $15=12+3$. Such a row of exponents, where each is the sum of two earlier ones or twice an earlier one, is called an addition chain. A guess of 1937 names a number of steps that is always enough for $2^n-1$, and in 2005 Neill Clift reported that it holds for all $n$ below $5{,}784{,}689$. A sharper guess says that fewer steps are never enough. He refuted this one on 1 July 2024.

*Source: Achim Flammenkamp, "Shortest Addition Chains", web page.*

**Seventeen products.** Everybody who locks a letter with RSA has to raise to a public exponent. Often it is $65{,}537$. The number looks chosen by chance, but in binary digits it is $10000000000000001$, for it is $2^{16}+1$. Domgrun would need two weights only. That makes sixteen squarings and one more product. Dan Boneh pointed out in 1999 that this costs $17$ products, against roughly $1000$ for an exponent chosen at random.

*Source: Dan Boneh, "Twenty Years of Attacks on the RSA Cryptosystem", Notices of the American Mathematical Society 46, 1999.*
