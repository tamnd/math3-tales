---
title: Four Squares Are Always Enough
form: 2
quote: "I play for the cake. Give the cake a floor of its own, and I shall play in tune."
by: "The second fiddle of the band"
---

Rennagrun bit into the cake and found a letter.

It came from the village of seven, like the cake. They had written it on good paper and baked it in the middle, so that it could not get lost. *Dear floor layer,* it said, *the custom gives a floor to the dancers and a floor to the band, because both need one. We have talked it over. With us the cake needs a floor as well, for the table. And so does Grandmother, who wants to look on from her chair. We remain seven.*

Rennagrun read it aloud, and then he said sorry to the paper, because he had bitten off a corner of it. He took seven tiles from the cart. Four of them made a floor for the dancers. One was for the band, one for the cake, one for Grandmother. He stood up and counted the tiles on the cart. There were none.

"And the villages after them?" asked Alice, who had her eye on the rest of the cake. "Are four floors enough for *everybody*?"

## The largest floor first

![Figure 1. The load of seven on four floors: 4 + 1 + 1 + 1.](figs/01-en.svg)

The new rule is this. A load $n$ may be laid as four square floors, $n=a^2+b^2+c^2+d^2$. A floor may be empty, so whatever fits on two floors fits on four. The village of eleven can come back, since $11=9+1+1+0$, and now the baker has a place.

Oliver went to work at once, and he had a method. Lay the largest floor that is possible, then the largest one from what is left, and so on. This went well for quite some time. Then came twenty-three.

![Figure 2. The load of twenty-three. Whoever begins with the largest floor needs five of them. Four are enough if one begins with nine.](figs/02-en.svg)

He laid sixteen, then four, and then he had three single tiles and only two floors. But $23=9+9+4+1$. So a greedy method can fail where another one succeeds, and nobody can tell from a failure whether it was the load or the method.

| Load | Four floors |
|---:|---|
| $7$ | $4+1+1+1$ |
| $15$ | $9+4+1+1$ |
| $23$ | $9+9+4+1$ |
| $28$ | $25+1+1+1$ |
| $1001$ | $961+36+4+0$ |

Alice tried twenty more, and each one went. She thought that the small loads were perhaps the lucky ones, and that somewhere, at a hundred thousand or so, a load would come that needs a fifth floor. You cannot know that from trying. Whoever tries all loads up to a million still knows nothing about the next one.

## Four sides times four sides

With two floors it helped to know the factors of a load. The product rule of tale 6.3 made one good load from two. Is there a rule like that for four floors? There is, and Leonhard Euler wrote it down in 1748. How he came upon it is not told here. It is called **Euler's identity**:

$$\begin{gathered}(a^2+b^2+c^2+d^2)(w^2+x^2+y^2+z^2)=\\(aw+bx+cy+dz)^2+(ax-bw+cz-dy)^2\\{}+(ay-bz-cw+dx)^2+(az+by-cx-dw)^2\end{gathered}$$

It looks like an accident in a printing house. But it can be checked by hand, and you need to look at only two kinds of pieces.

![Figure 3. The four new sides. In each row there are four products, and each of the sixteen products occurs once.](figs/03-en.svg)

If you square the four rows and add, then first each of the sixteen products comes squared, like $a^2w^2$. Together these are the left side. Then there are the mixed pieces. In the first row, for example, there is $2\cdot aw\cdot bx$. In the second there is $2\cdot ax\cdot(-bw)$. These are the same four letters with the opposite sign, and they cancel. It is the same with all the others.

So a product of two loads on four floors is again a load on four floors. The loads $0$ and $1$ are squares themselves, every other number is a product of primes, and $2=1+1+0+0$. *If we can lay the odd primes, we can lay everything.*

Would three floors do? They do not even have such a rule. $3=1+1+1$ and $21=16+4+1$, but for $3\cdot21=63$ no three squares are enough, as you can check by trying them all. For two floors there is a rule of this kind, for three there is none, and for four there is one again.

## Eight guests and seven chairs

So let $p$ be an odd prime. To find four squares for $p$ at once is hard. It is much easier to find them for *some multiple* of $p$. We do it with chairs, as in tale 6.1.

Take $p=7$. The first four guests carry the numbers $x=0,1,2,3$, and each one sits down on the chair with the remainder of $x^2$. Four more guests carry $y=0,1,2,3$. Where do they sit? We want $x^2+y^2+1$ to be a multiple of $7$. This is so exactly when $x^2$ and $-1-y^2$ leave the same remainder. So the guest $y$ sits down on the remainder of $-1-y^2$. To a negative number one adds $7$ until it is no longer negative. For $y=3$ this gives $-10+14=4$.

![Figure 4. Seven chairs for the prime 7. The blue guests sit on the remainder of the square, the orange ones on the remainder of −1 − y². On chair 2 and on chair 4 two guests meet.](figs/04-en.svg)

Two guests of the same row never share a chair. If $7$ divided $x^2-x'^2=(x-x')(x+x')$, it would have to divide one of the brackets. But both are smaller than $7$, and neither is $0$, since $x$ and $x'$ are different and lie between $0$ and $3$. So there are eight guests, four of each kind, and seven chairs. Somebody from the first row must sit with somebody from the second. Here it even happens twice. Take chair $4$, with $x=2$ and $y=3$:

$$2^2+3^2+1^2+0^2=14=2\cdot7$$

For each odd prime $p$ it goes the same way. The numbers run from $0$ to $\tfrac{p-1}2$, that is $\tfrac{p+1}2$ guests in each row and $p+1$ in all. A pair on one chair gives $x^2+y^2+1^2+0^2=m\cdot p$. And $m$ is smaller than $p$, since $x$ and $y$ are both less than $\tfrac p2$, so that the sum is less than $\tfrac{p^2}2+1$, and this is less than $p^2$.

## An even multiple is cut in half

Now we have a multiple, but we want $p$ itself. Rennagrun looked at the four floors for fourteen, $9+4+1+0$, and he did not see how to get seven from them. Half of nine tiles is no floor. But two floors together can be halved. Take two sides $a$ and $b$ that are both odd or both even. Then half of their sum and half of their difference are whole numbers, and

$$\left(\tfrac{a+b}2\right)^2+\left(\tfrac{a-b}2\right)^2=\tfrac{a^2+b^2}2$$

The sides $3$ and $1$ become $2$ and $1$. The sides $2$ and $0$ become $1$ and $1$. And $4+1+1+1=7$, exactly the floors that the village had asked for.

![Figure 5. Two pairs of floors are halved. Nine and one become four and one, four and zero become one and one.](figs/05-en.svg)

Do we always find such pairs? If the total is even, then the number of odd sides is even: none, two or four. So one can always pair odd with odd and even with even.

## An odd multiple gets smaller too

If $m$ is odd and not $1$, cutting in half does not work. Take $21=3\cdot7$, with the floors $16+4+1+0$, so that $m=3$ and the sides are $4,2,1,0$. This time replace each side by its remainder by $3$, but take the *nearest* one, and allow minus signs: $1,-1,1,0$. These are small numbers. Their squares add up to $3=3\cdot1$. This is again a multiple of $m$, because each small number leaves the same remainder as its side.

Now use Euler's identity. Put $a,b,c,d=4,2,1,0$ and $w,x,y,z=1,-1,1,0$ into it. The four new sides are $3$, $-6$, $3$ and $3$, and the sum of their squares is $21\cdot3=63$. Each one can be divided by $3$. What is left are the sides $1,-2,1,1$, and

$$1^2+2^2+1^2+1^2=7$$

Does this always work? Write the multiple as $m\cdot p$, and the sum of the squares of the small numbers as $m\cdot r$. Here $m=3$, $p=7$ and $r=1$.

- All four new sides are multiples of $m$. The first side is $4\cdot1+2\cdot(-1)+1\cdot1+0\cdot0=3$. Here $1$ leaves the same remainder as $4$, and $-1$ the same as $2$. So the side leaves the same remainder as $4\cdot4+2\cdot2+1\cdot1+0\cdot0=21$, that is $0$. In letters, $aw+bx+cy+dz$ leaves the same as $a^2+b^2+c^2+d^2=mp$. In the same way the second side leaves the same as $ab-ba+cd-dc=0$, the third as $ac-bd-ca+db=0$, and the fourth as $ad+bc-cb-da=0$.
- So one may divide each side by $m$. The sum of the squares is then divided by $m\cdot m$. In the example $21\cdot3$ is divided by $9$, and $7$ remains. In letters, $mp\cdot mr$ is divided by $m\cdot m$, and $r\cdot p$ remains.
- And $r$ is smaller than $m$, since each small number lies between $-\tfrac m2$ and $\tfrac m2$. Its square is less than $\tfrac{m^2}4$, and four such squares together are less than $m^2$.

Can it happen that $r=0$? Then all the remainders would be $0$, so $m$ would divide all four sides, $m^2$ would divide $mp$, and $m$ would divide the prime $p$. But $m$ lies between $1$ and $p$. So it does not happen.

Thus each multiple leads to a smaller one, until $m=1$. Such steps, in which a positive whole number gets smaller each time and so must come to an end, are called a **descent**. Here it is for $67$, where the chairs have given $26^2+23^2+1^2+0^2=1206$:

| Multiple | $m$ | The four sides |
|---:|---:|---|
| $1206$ | $18$ | $26$, $23$, $1$, $0$ |
| $603$ | $9$ | $13$, $13$, $12$, $11$ |
| $335$ | $5$ | $18$, $3$, $1$, $1$ |
| $134$ | $2$ | $8$, $6$, $5$, $3$ |
| $67$ | $1$ | $7$, $4$, $1$, $1$ |

![Figure 6. The descent for 67. An even m is cut in half, an odd one is replaced by a smaller r, and at 1 the prime is laid.](figs/06-en.svg)

And so it is certain. *Each whole number from $0$ on is a sum of four squares*, and no load needs a fifth floor. Joseph-Louis Lagrange was the first who published a proof of it, in 1770.

## The locked box

Who needs this, apart from Rennagrun? Imagine that you have locked a number in a box. It may be a bid at an auction. The others have a right to know that it is not negative, but you do not want to show it. So you find four sides with $n=a^2+b^2+c^2+d^2$ and lock them up as well.

![Figure 7. Four locked sides show that a locked number is not negative. The number and the sides stay secret.](figs/07-en.svg)

There are locks, made of large numbers, with which one can check from outside that the boxes fit together, without opening one of them. A sum of squares is never negative, and so the others are content. And the theorem tells us that the four sides can be found for each number that is not negative.

## The road so far

![Figure 8. A multiple is found with the chairs, and the descent makes the prime from it.](figs/08-en.svg)

The village of seven danced until midnight. Grandmother sat on her tile and beat time with a spoon, and at the end she sang, to the tune of whatever the second fiddle was playing:

::: {.verse}
**Grandmother's Tile**

| Four for dancers in a square,
|     One tile for the fiddle,
| One for cake, and one my chair,
|     The cake is in the middle.
|
| Bring a thousand, bring them all,
|     Tiles in every number.
| Four square floors will hold the ball,
|     And I shall have my slumber.
:::

But late at night, when Rennagrun rubbed his knees, he began to count. Four floors are four times kneeling down. Often one of them had stayed empty, and with the village of thirteen it had been two. If he knew beforehand which loads really need the fourth floor, he could spare himself something. Which ones are they?

## The mathematical secret

> **Euler's identity.** For all numbers $a,b,c,d,w,x,y,z$ the product $(a^2+b^2+c^2+d^2)(w^2+x^2+y^2+z^2)$ is equal to
> $$\begin{gathered}(aw+bx+cy+dz)^2+(ax-bw+cz-dy)^2\\{}+(ay-bz-cw+dx)^2+(az+by-cx-dw)^2.\end{gathered}$$
>
> **Theorem (Lagrange, 1770).** For each whole number $n\ge0$ there are whole numbers $a,b,c,d$ with $n=a^2+b^2+c^2+d^2$.
>
> **The number of ways (Jacobi).** Let $r_4(n)$ be the number of all $(a,b,c,d)$ with this sum, where order and sign count. For $n\ge1$
> $$r_4(n)=8\sum_{d\mid n,\ 4\nmid d}d.$$

How to read the signs: $\sum$ means to add up. Below it stands what is added: all $d$ that divide $n$ and are not divisible by $4$. For $n=7$ this is $8\,(1+7)=64$. You can check it: the side $2$ can stand in four places, and each of the four sides can have two signs, and $4\cdot16=64$. The formula itself is not proved here. It would give a second proof of the theorem, since the sum is at least $1$.

Where was it needed that $p$ is a prime? Twice. The chairs need it so that nobody in a row shares one, and the descent needs it so that $r$ is not $0$. For a number that is not prime, Euler's identity puts the parts together.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Four floors | Dancers, band, cake, Grandmother | Lay each load, whatever number it has |
| Euler's identity | A table of sixteen products | Make the odd primes enough |
| Two rows of guests | Eight guests, seven chairs | Find a multiple of $p$ |
| Even multiple | Half the sum, half the difference | Halve $m$ |
| Odd multiple | The nearest remainders | Make a smaller $r$ from $m$ |
| Descent | Stairs that end at $1$ | Know that one arrives |

## Think about it

1. Halve $26^2+23^2+1^2+0^2$ yourself. Which sides go together?
2. Lay $77$ on four floors, from $7=4+1+1+1$ and $11=9+1+1+0$ and with Euler's identity.
3. Why is the descent not simply possible with two squares, for the prime $7$?

::: {.answers}
**Answers.** 1. The odd sides $23$ and $1$ go together, and the even ones $26$ and $0$. This gives $12,11$ and $13,13$, and $144+121+169+169=603$. 2. With $a,b,c,d=2,1,1,1$ and $w,x,y,z=3,1,1,0$ the four rows give $6+1+1+0=8$, $2-3+0-1=-2$, $2-0-3+1=0$ and $0+1-1-3=-3$. So $64+4+0+9=77$. 3. Because one cannot begin. For two squares one needs a multiple $m\cdot7=x^2+y^2$ with $m<7$. By tale 6.3, $7$ would divide $x$ and $y$, and then the sum would be a multiple of $49$.
:::

## History notes

**Proof lost, as usual.** In 1621 Claude Gaspard Bachet brought out the *Arithmetica* of Diophantus. He noticed that Diophantus names no condition when he divides a number into four squares. So he concluded that there is none. Fermat had a proof by descent, or so he said, and he kept it to himself. Euler could not finish it. A paper that he wrote in 1751 stops just short of the goal, with squares of fractions. In 1770 Lagrange in Berlin finished it, and he used Euler's identity for it. Bachet, by the way, had also written a book of puzzles, with card tricks and river crossings. No cake occurs in it.

*Source: MathWorld, "Lagrange's Four-Square Theorem"; Euler Archive, E242; MacTutor, "Bachet" and "Lagrange".*

**Not negative, but how much?** In 2003 Helger Lipmaa described how the theorem of Lagrange can be used to prove that a locked number is not negative. He was thinking of voting by computer and of auctions, where someone must show that his number is a permitted one and still wants to keep it to himself. For this one must be able to find the four squares fast, and the paper gives a method.

*Source: H. Lipmaa, "On Diophantine complexity and statistical zero-knowledge arguments", ePrint 2003/105 (Asiacrypt 2003).*
