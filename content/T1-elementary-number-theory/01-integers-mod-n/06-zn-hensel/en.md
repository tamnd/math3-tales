---
title: From Seven to Forty-Nine
form: 2
quote: "The key is quite safe. It hangs in the pantry, and nobody can get into the pantry."
by: "A line in the household book of Domgrun, the cook"
---

The key of the pantry hung on its nail. This could be seen through the keyhole, and Oliver, Alice and Domgrun had each looked twice. The nail was on the inner side of the door, and the door was shut.

There was a second lock for such days. It had four wheels, each with the digits $0$ to $6$. Domgrun had forgotten the number. The maker of the lock, who knew cooks, had scratched a rule under it. *Multiply my number by itself, and at 2401 it leaves 2.*

With seven digits on each wheel, one counts in sevens. The wheel on the right counts for ones, the next one for sevens, then come forty-nines, and the wheel on the left counts for three hundred and forty-threes. That makes $7\cdot7\cdot7\cdot7=2401$ numbers $x$, and the lock wants $x^2\equiv2\pmod{2401}$. Oliver began with $0000$ and went on to $0001$. Supper was in two hours. Can one find such a number wheel by wheel?

## One wheel, then the next

Alice looked only at the wheel on the right. If $x^2$ leaves $2$ at $2401$, it leaves $2$ at $7$ as well, because $7$ divides $2401$. And at $7$ only the last wheel counts. There the answers are $3$ and $4$, as with the guest who wanted cake in the last tale. She set the last wheel to $3$.

Now the second wheel. With digit $t$ on it, the last two wheels show the number $3+7t$. There are seven such numbers, and she squared them all at $49$.

| Second wheel $t$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Number $3+7t$ | 3 | 10 | 17 | 24 | 31 | 38 | 45 |
| Its square at $49$ | 9 | 2 | 44 | 37 | 30 | 23 | 16 |

![Figure 1. The seven numbers that end in the digit 3, and what their squares leave at forty-nine. Only one of them leaves 2.](figs/01-en.svg)

One number is right, and it is $10$, for $100=2\cdot49+2$. So the second wheel stands on $1$. The four wheels ask four small questions of seven tries each, in place of one question with $2401$ tries. To carry an answer from $7$ to $49$, and from there to $343$, is called **lifting** it. The seven numbers in the table are the *lifts* of $3$. A lift that is an answer again is a *child* of the old answer, so $3$ has the one child $10$. **Hensel's lemma** says when this goes on so well. A lemma is a small theorem that helps to prove larger ones.

::: {.verse}
**The Key Inside**

| The key was hanging in its nook,
|     The pantry door was closed.
| Outside of it there stood a cook
|     More hungry than composed.
|
| They did not try two thousand ways.
|     They set the last wheel right,
| And then its neighbour. Work for days
|     Was over before night.
:::

## Two strips and a corner

In the table the squares go down by $7$ from one number to the next: $9$, then $2$, then $44$, which is $-5$. If one knew why, one could save even the seven tries. Draw a square with the side $3+7t$ and cut it.

![Figure 2. A square with the side 3 + 7t. The large white corner is 49 times t times t, and at forty-nine it is nothing. Two strips remain, each 3 times 7t.](figs/02-en.svg)

$$(3+7t)^2=9+2\cdot3\cdot7t+49t^2$$

The corner $49t^2$ is made of whole rounds at $49$, so it falls away. What remains has no $t^2$ in it. The lock wants $9+42t\equiv2$, which is $7+42t\equiv0\pmod{49}$. Everything here is a multiple of $7$. If $7+42t=49k$, then $1+6t=7k$. So one divides by $7$, and the modulus is divided too, as with the glued drum:

$$1+6t\equiv0\pmod7$$

This is a question with one step, like those of the bell rope. Since $6$ is a unit at $7$, it has exactly one answer, $t=1$.

Domgrun looked at the clock, and then at Oliver, who had come to $0016$.

The third wheel goes in the same way. Take $10+49t$. Its square at $343$ is $100+20\cdot49t$, for the corner $49^2t^2$ is a multiple of $343$. Subtract $2$ and divide by $49$, and $2+20t\equiv0\pmod7$ is left, with $t=2$. The number is now $10+2\cdot49=108$.

Now the fourth wheel, with the number $108+343t$. At $2401$ its square is $108^2+2\cdot108\cdot343t$, and the corner falls away again. Here $108^2=11664$. Take away the $2$, and $11662=34\cdot343$ is left. After division by $343$ the question is $34+216t\equiv0\pmod7$. Both $34$ and $216$ leave $6$ at seven, so it is $6+6t\equiv0$, and $t=6$. The number is $108+6\cdot343=2166$.

| Wheels | At | Question for $t$ at $7$ | $t$ | Number so far |
|---:|---:|---|---:|---:|
| 1 | 7 | $x^2\equiv2$ | | 3 |
| 2 | 49 | $1+6t\equiv0$ | 1 | 10 |
| 3 | 343 | $2+20t\equiv0$ | 2 | 108 |
| 4 | 2401 | $34+216t\equiv0$ | 6 | 2166 |

At each wheel the number in front of $t$ is twice the number found before, $6$, $20$, $216$, and at $7$ it is $6$ each time, since the last digit does not change any more. So each step has one answer, and it can go on for as many wheels as you like.

![Figure 3. The two ways to open the lock. From the last digit 3 there is one way to the left, and from the last digit 4 there is one too.](figs/03-en.svg)

Alice turned the wheels to $6213$, and the lock opened. Oliver had come to $0032$. If he had gone on, he would have reached $0454$, which is the way from the digit $4$ and also opens. The two numbers are $2166$ and $235$. Together they are $2401$, the whole lock, for if $x$ is an answer, $-x$ is one.

## A rule that never opens

Domgrun wanted another rule on the lock at once, one that nobody had seen. The professor proposed $x^2\equiv7$. Alice looked for the last digit and found $0$.

"Then it will never open again," said Oliver, who had finished with turning wheels. "If the square has a seven in it, the number has one, and then the square has two."

He was right. A number with the last digit $0$ is $7t$, and its square $49t^2$ is $0$ at $49$, for each $t$. It is never $7$. The answer $0$ is right at $7$ and cannot be lifted. With the rule $x^2\equiv0$ it would be the other way round: all the seven numbers $0,7,14,\dots,42$ are right at $49$, and any thief gets in.

The strips show what has gone wrong. For the answer $3$ the two strips together are $2\cdot3$ times $7t$. For the answer $0$ they are $2\cdot0$ times $7t$. They have no width at all, and so turning the wheel changes nothing. Then either all seven digits are right or none is.

Now it can also be said why four guests came for two plates. At $2$, the question $x^2\equiv1$ has the answer $1$. The strips together are $2\cdot1$ times $2t$, and the factor $2\cdot1$ is $0$ at $2$. It is the same for each odd number. So turning the wheel changes nothing, and each answer has two children or none.

![Figure 4. The answers of the question about the cake at 2, 4, 8 and 16 chairs. Each number has two children or none. From eight chairs on there are four answers.](figs/04-en.svg)

In the row of eight chairs $3$ and $5$ have no children, while $1$ and $7$ have two each. So there are four answers at sixteen chairs too.

## The bill for the floor

On a shelf in the pantry, under the jam, lay the bill for the floor of the great hall. The hall is square and laid with square tiles. The first part of the number of tiles was gone, under a red spot. The end could be read: $041$. How many tiles are in a row?

This is $x^2\equiv41\pmod{1000}$. The tale of the two dials splits it, for $1000=8\cdot125$ and the two parts have no common divisor.

At $125$ one starts at $5$, where $x^2\equiv1$ has the answers $1$ and $4$. Lift the $1$. The square of $1+5t$ is $1+10t$ at $25$, and it has to be $41$, so $10t\equiv40$ and $t=4$. That is $21$. The square of $21+25t$ is $441+42\cdot25t$ at $125$. This minus $41$, divided by $25$, gives $16+42t\equiv0\pmod5$, with $t=2$. That is $71$. The $4$ leads in the same way to $-71$, which is $54$.

At $8$ the square has to be $1$, and all odd numbers do that. Now the two sides are joined. The number $71$ is odd, so it is right at both. The next one is $54+125=179$. That would be $32{,}041$ tiles, and the hall is not a field. Oliver went and counted along the wall: $71$. The bill was for $5041$.

Any modulus can be treated so. Split it into powers of primes, find the answers at each prime by trying, lift them, and put them together again. The trying is done with small numbers only.

## The road so far

![Figure 5. From a shut door to a number without an end.](figs/05-en.svg)

The professor had not come in for the jam. He sat on the stairs with the old lock and a box of spare wheels from the workshop, and he was putting one after the other on the left. After $6213$ came $16213$, then $216213$. Each new wheel had one right digit, and the old ones never moved. When the box was empty he had nine, and he asked whether there was a second box.

![Figure 6. The lock of the professor after nine wheels. Read as a number in sevens, its square leaves 2 for as many wheels as there are.](figs/06-en.svg)

A row of digits that ends on the right and goes on to the left without end is a number of a new kind, a **7-adic number**. Its square is $2$, on all wheels at once. No fraction $r/s$ can do that. If $r^2=2s^2$, the factor $2$ would be in the left side an even number of times and in the right side an odd number of times.

::: {.verse}
**One More Wheel**

| He put a wheel on at the side,
|     And then another one.
| The box was empty, and he sighed,
|     For he was far from done.
|
| The right-hand wheels all kept their place,
|     The left-hand ones came new.
| The number runs an endless race,
|     And yet its square is two.
:::

For a lock with a thousand wheels he would have to take a thousand steps. Alice thought of the long table upstairs, with ninety-seven chairs. There the salt moves on every evening, always to three times its place, and Domgrun would like to know where it will be on evening $1000$. Must one take each step of a long way?

## The mathematical secret

> **Lifting.** Let $p$ be a prime, $k\ge1$, and let $f$ be a polynomial with $f(a)\equiv0\pmod{p^k}$. The numbers $a+p^kt$ with $t=0,1,\dots,p-1$ are the lifts of $a$ to $p^{k+1}$.
>
> **The strips.** $f(a+p^kt)\equiv f(a)+p^kt\cdot f'(a)\pmod{p^{k+1}}$.
>
> **Hensel's lemma.** If $p$ does not divide $f'(a)$, exactly one lift of $a$ is a root modulo $p^{k+1}$. Its $t$ is the answer to $f(a)/p^k+t\,f'(a)\equiv0\pmod p$. So the root can be lifted to each power of $p$, and in one way.
>
> **Without strips.** If $p$ divides $f'(a)$, all $p$ lifts are roots when $f(a)\equiv0\pmod{p^{k+1}}$, and otherwise none is.

How to read the signs: $f'(a)$ is said "f prime of a" and says how many times $p^kt$ the strips contain together. For $x^2$ it is $2a$, for $x^3$ it is $3a^2$, for $x^m$ it is $m\,a^{m-1}$, a fixed number has $0$, and for a sum one adds. In Analysis the same rule is called the derivative. The power $p^k$ is the product of $k$ factors $p$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Lifting | One wheel after the other | Go from $p$ to $p^2$, $p^3$ and on |
| Two strips and a corner | The corner falls away | Turn a square into a question with one step |
| $f'(a)$ is a unit | One right digit on each wheel | Know that there is one lift |
| $f'(a)$ is $0$ | The rule that never opens | Expect all children or none |
| 7-adic number | The professor on the stairs | Have all wheels at once |

## Think about it

1. A lock has three wheels with the digits $0,1,2$ and the rule $x^2\equiv7\pmod{27}$. The last digit is $1$. Find the other two.
2. A lock has wheels with the digits $0$ to $4$, and its rule is $x^2\equiv2$. How many wheels must you try?
3. For which $x$ from $0$ to $107$ is $x^2\equiv1\pmod{108}$? Use $108=4\cdot27$.

::: {.answers}
**Answers.** 1. At $9$: $(1+3t)^2\equiv1+6t\equiv7$, so $6t\equiv6\pmod9$, and after division by $3$, $2t\equiv2\pmod3$ and $t=1$. The number is $4$. At $27$: $(4+9t)^2\equiv16+72t\equiv7$, so $9+72t\equiv0\pmod{27}$ and $1+8t\equiv0\pmod3$, thus $t=1$. The number is $13$, on the wheels $111$, and $169=6\cdot27+7$. 2. Only one. At $5$ the squares are $0,1,4,4,1$, and none is $2$. An answer for more wheels would give one for the last wheel. 3. At $4$ the answers are $1$ and $3$. At $3$ they are $1$ and $2$, each has one lift, and at $27$ they are $1$ and $26$. Together there are four: $1$, $53$, $55$ and $107$.
:::

## History notes

**A book in a second-hand shop.** Kurt Hensel came to his new numbers in 1897, by way of a method that Weierstrass had for functions: he wrote numbers as endless rows of powers of a prime. In 1913 he published a book on number theory. A student named Helmut Hasse found a copy at an antiquarian's in Göttingen, bought it, and was so taken by it that he moved to Marburg in 1920 to study with its author. In October of that year he found out when certain equations with squares have fractions as answers: exactly when they have answers among all of Hensel's numbers and among the real ones. So one can look at each prime by itself, and at the real numbers, and then one knows about the fractions.

*Source: J. J. O'Connor and E. F. Robertson, "Kurt Hensel" and "Helmut Hasse", MacTutor History of Mathematics Archive.*
