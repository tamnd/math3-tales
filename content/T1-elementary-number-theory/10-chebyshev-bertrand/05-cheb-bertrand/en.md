---
title: Before the Lantern Goes Out
form: 2
quote: "I have never once gone out on the road. It is embarrassing how well prepared the young man is."
by: "The lantern"
---

The lantern that Tullakarr carries from lamp to lamp has a rule of its own. At stone $n$ it takes oil for $n$ steps, and not a drop more. At the house 7 it is filled for seven steps, and so it burns up to stone 14. At stone 100 it is filled for a hundred, and burns up to stone 200. If there is a house before the light goes out, she can fill it again. If not, she stands in the dark, somewhere between two lamps, with a ladder.

Alice remembered the long empty pieces from the first evening. There are 999 stones in a row without a house, and a million in a row, and as many as one likes. Oliver had remembered them too, and he had packed.

::: {.verse}
**In Case of Dark**

| He packed a candle and a drum,
|     A blanket, thick and green,
| A letter to his aunt, to say
|     How dark the night had been.
|
| He packed a whistle and a rope,
|     A bell, a telephone,
| A ham, a book on how to cope
|     With being quite alone.
|
| He stopped at every stone to see
|     The dark. A window shone.
| He has not used a single thing
|     Except the ham. It's gone.
:::

## The oil and the empty stones

Is there really a danger? The long empty pieces that we know begin at enormous stones. The 999 empty ones come after stone $1000!+1$, and this number has more than two thousand digits. But at such a stone the lantern gets just as enormous an amount of oil. An empty piece is only dangerous if it is longer than the whole road behind you.

So the question is this one. If you stand at stone $n$, is there always a house at one of the stones from $n+1$ to $2n$?

One can do quite a lot with very little work. Start at house 2 and always go to the last house that the lantern can reach.

![Figure 1. The chain of the farthest houses. On this road each stone is drawn smaller than the one before, so that a doubling always has the same length.](figs/01-en.svg)

From 2 one gets to 3, then to 5, 7, 13, 23, 43, 83, 163, 317 and 631. Each number is less than twice the one before. Eleven houses, and the lantern never went out. This helps not only somebody who stands at one of these houses. If you stand at stone 50, take the next house of the chain, which is 83. From 43 the lantern could reach it. You are farther along than 43, so you get more oil and have a shorter way, and you reach it too. In the same way, the chain helps at each stone below 631.

| You stand at | Oil up to | The next house | The next house of the chain |
|---:|---:|---:|---:|
| 10 | 20 | 11 | 13 |
| 50 | 100 | 53 | 83 |
| 100 | 200 | 101 | 163 |
| 600 | 1,200 | 601 | 631 |

Oliver wanted to make the chain longer, and one can. The next house would be 1,259. A man in Paris once checked all stones up to three million. But the road is longer than three million, and longer than each chain that somebody has the patience to write down. For all the other stones we need a reason.

## The house that is not there

How does one prove that something is there, if one does not know where it is? One supposes that it is not there, and then one looks for the damage.

Suppose that you stand at a large stone $n$, and that there is no house from $n+1$ to $2n$. What would be different? You would be in the dark, but this alone is no contradiction. Something else goes wrong, far away from the road. The number in the middle, $\binom{2n}n$, is still there. It is at least $4^n/(2n)$, and it is a product of primes. Think of it as a wall, with the primes as bricks. The height of the wall is its number of digits, or nearly the same, its power of ten. When numbers are multiplied, their powers of ten are added, so each new factor is a brick on top of the others. How high the wall must be, we know. Now let us see who can have delivered the bricks.

![Figure 2. The road up to 2n on the night without a house, and what each part of it gives to the wall.](figs/02-en.svg)

- The houses from $n$ to $2n$ usually bring the most. Tonight there are none.
- The houses from $\frac23n$ to $n$ bring nothing. They are the ones who meet themselves on the stairs and are cancelled, as the four sevens were.
- The houses from $\sqrt{2n}$ to $\frac23n$ come at most once each. So all of them together bring at most the product of all primes up to $\frac23n$, and over this product there is a lid: it is less than $4^{2n/3}$.
- The houses up to $\sqrt{2n}$ may come with a power, but each of them carries at most $2n$. And there are fewer than $\sqrt{2n}$ of them, since stone 1 is empty. Together they bring less than $(2n)^{\sqrt{2n}}$.

Those are all. We found each line of this list in the last two tales. Together they are a bill for the bricks.

## The builder counts the bricks

Take $n=5000$. The wall is at least $4^{5000}/10{,}000$, and that is about $10^{3006}$. The middle houses bring at most $4^{3333.3}$, about $10^{2007}$. The small houses, fewer than a hundred of them with at most $10{,}000=10^4$ each, bring less than $10^{400}$. One on top of the other, they reach less than $10^{2407}$, because $2007+400=2407$. The wall is six hundred digits higher than all the bricks.

The wall is there all the same. So there were other bricks, and they can only have come from the houses between 5,000 and 10,000. There must be such houses. Nobody has seen one of them, and we did not find out where they are. But without them, a number that everybody can work out would be too small.

| $n$ | The wall is at least | Without houses from $n$ to $2n$ it is less than | Result |
|---:|---:|---:|---|
| 400 | $10^{237}$ | $10^{243}$ | no contradiction |
| 512 | $10^{305}$ | $10^{302}$ | bricks are missing |
| 1,000 | $10^{598}$ | $10^{549}$ | bricks are missing |
| 5,000 | $10^{3006}$ | $10^{2407}$ | bricks are missing |

In the first row the bricks would be enough, and the bill proves nothing. (There are houses after stone 400. This proof just cannot see them.) So for the small stones we need the chain, and the chain goes up to 631. From 512 on the bill does the work, so the two parts even overlap a little.

And are bricks missing for each larger $n$? Cut the $4^n$ of the wall into $4^{2n/3}\cdot4^{n/3}$. The middle houses give less than the first factor. So the second one, $4^{n/3}$, is missing, and that is one third of the digits. To fill this hole there are only the small houses, together with the $2n$ by which the wall may be smaller than $4^n$:

$$4^{n/3}<(2n)^{1+\sqrt{2n}}.$$

This would have to be true on a night without a house. But look at the exponents. On the left there is $n/3$, and on the right about $\sqrt{2n}$. If $n$ becomes four times as large, the left exponent becomes four times as large, and the right one only about twice. The $2n$ under the exponent grows too, but four times as large a number has at most one digit more. So once the left side has overtaken, it stays ahead.

![Figure 3. The digits that are missing without the houses from n to 2n, and the digits that the small houses can give. After stone 467 the small houses cannot fill the hole. Here $\log_{10}$ is the logarithm with base 10, because the picture counts digits.](figs/03-en.svg)

So there is a house between $n$ and $2n$ for each $n$, and the lantern never goes out.

![Figure 4. The wall for n = 1000, and the bricks without the houses between 1000 and 2000. The height is the number of digits.](figs/04-en.svg)

## What the lantern knows now

Some small results follow at once. The next prime is always less than twice the last one. There is a prime with one digit, with two digits, with three, and with each number of digits, because from 1,000 one gets to a house before 2,000, and from 10,000 to a house before 20,000. The $k$-th house is not farther out than stone $2^k$.

All this is true, and far too careful. The longest empty way below a million starts at house 492,113, and the next house comes after 114 steps. The lantern had oil for 492,113. Oliver asked whether one could not give it a little less. For example, let it be filled at a square number $m^2$, with oil to the next square and no farther. From 100 to 121 there are five houses, from 121 to 144 there are again some, and nobody has ever found two neighbouring squares without a house between them. Nobody has been able to prove that there always is one, either. This is the **conjecture of Legendre**, and at the end of 2026 it is open. The bill with the bricks is too coarse for it.

![Figure 5. The houses between the squares up to 144. Each piece between two squares has at least two.](figs/05-en.svg)

## The road so far

![Figure 6. The two halves of the proof.](figs/06-en.svg)

The builder of the wall, if there had been one, would have said it like this:

::: {.verse}
**The Builder Reads His List**

| The wall is there. Who paid for it?
|     The builder read his list.
| "The small ones brought a little bit.
|     The sevens bowed, and missed.
|
| The middle ones each brought me one,
|     And then they had to stop.
| And when the work with these was done,
|     There was a hole on top.
|
| And yet the wall is there. You see
|     Its shadow on the ground.
| Some larger brick, it seems to me,
|     Is waiting to be found."
:::

Oliver sat down on his luggage at house 631 and looked almost disappointed. Tullakarr had meanwhile put a bowl on her cart. At each house a little oil is left in the can when the lamp is full, and she asks for it: half a cup at house 2, a third at house 3, a fifth at house 5. The farther out, the less. How many cups will there be in the bowl, if one goes on along the whole road?

## The mathematical secret

> **Bertrand's postulate:** for each integer $n\ge1$ there is a prime $p$ with $n<p\le2n$.
>
> **For $n<631$:** the chain $2,3,5,7,13,23,43,83,163,317,631$.
>
> **For $n\ge512$:** without such a prime we would have
>
> $$\frac{4^n}{2n}\le\binom{2n}n<(2n)^{\sqrt{2n}}\cdot4^{2n/3},\quad\text{so}\quad4^{n/3}<(2n)^{1+\sqrt{2n}},$$
>
> and this is false.
>
> **It follows** that $p_{k+1}<2p_k$ and $p_k\le2^k$, if $p_k$ is the $k$-th prime.

A postulate is a statement that one asks the reader to accept. The name has stayed, although the statement has been a theorem since the middle of the nineteenth century.

Why is the last inequality false for all $n\ge512$? Put $y=\sqrt{2n}$, so that $y\ge32$, and take logarithms. The inequality then says $\frac{\log2}3y^2<2(1+y)\log y$. Divide by $y^2$:

$$\frac{\log2}3<2\Bigl(1+\frac1y\Bigr)\frac{\log y}y.$$

The left side is $0.231$. At $y=32$ the right side is $0.223$, so the inequality is already false there. For larger $y$ the right side becomes only smaller, because $1/y$ falls, and $\frac{\log y}y$ falls too as soon as $y>e$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $n<p\le2n$ | A lantern with oil for $n$ steps | Know that the next prime is not too far |
| Chain of primes | Eleven houses from 2 to 631 | Settle all small cases at once |
| Proof by contradiction | The house that is not there | Show that something exists without finding it |
| Counting the bricks | A wall that is too high for its bricks | See the hole that a missing prime leaves |
| $4^{n/3}$ against $(2n)^{1+\sqrt{2n}}$ | Two curves that cross once | Know that the reason holds for all large $n$ |

## Think about it

1. How can both be true: there are empty pieces as long as you like, and the lantern never goes out?
2. Why does the proof fall apart if one does not know that the primes between $\frac23n$ and $n$ are missing in $\binom{2n}n$?
3. Why can one be sure that there is a prime with exactly 50 digits, although the theorem names none?

::: {.answers}
**Answers.** 1. The length of an empty piece must be compared with the number of the stone where it begins. The pieces become longer, but the stones at which they begin grow far faster. 2. Then these primes could bring bricks too, and the lid would have to go over all primes up to $n$. It would be $4^n$ and not $4^{2n/3}$. This is more than the whole wall, and there would be no contradiction. 3. Between $10^{49}$ and $2\cdot10^{49}$ there is a prime, by the theorem, and all numbers there have 50 digits. The theorem says that a house is there, and not at which stone.
:::

## History notes

**Three million, and then a proof.** In 1845 Joseph Bertrand stated that there is a prime between $n$ and $2n-2$ for each $n$ larger than 3. He had checked it for all numbers below three million, but he had no proof. In 1850 Pafnuty Chebyshev gave the first complete proof. Bertrand's check ends at three million, and a proof covers all numbers. The chain and the wall in our tale differ in the same way.

*Source: J. J. O'Connor and E. F. Robertson, "Joseph Bertrand", MacTutor, and C. Caldwell, "Bertrand's postulate", The PrimePages.*

**A student in Budapest.** The proof with the wall is the work of Paul Erdős. He found it when he was eighteen and a student in Budapest, and it was printed in 1932. It begins with the number $\binom{2a}a$, just as ours does. In the paper he names a short proof that Ramanujan had published in 1919. What Erdős needed was the largest number of a row, a list of who is in it, and a bill for the bricks.

*Source: P. Erdős, "Beweis eines Satzes von Tschebyschef", Acta Scientiarum Mathematicarum (Szeged) 5, 1932, and J. J. O'Connor and E. F. Robertson, "Paul Erdős", MacTutor.*
