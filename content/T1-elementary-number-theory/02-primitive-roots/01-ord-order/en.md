---
title: When Is the Dancer Home?
form: 2
quote: "Whoever is not on stone 1 may smell the soup, but may not eat it."
by: "House rules of the dance school, rule 4 of 4"
---

At Lennadom's dance school you get your soup only on stone 1. Lennadom is the mistress of the school, a lady so tall and straight that new pupils sometimes hang their hats on her by mistake, and she says that a hungry dancer never forgets where home is.

The yard of the school is a dial with thirteen stones, numbered from 0 to 12. Everybody begins on stone 1. Each dancer has a number sewn on the back, and it never changes. At each beat of the drum the dancer multiplies the number of the stone underfoot by the number on the back, and goes to that stone. If the result is too large, full rounds of thirteen are thrown away.

Dancer 5 showed Alice and Oliver how it goes. First beat: $1\cdot5=5$, stone 5. Second beat: $5\cdot5=25$, and $25-13=12$, stone 12. Third beat: $12\cdot5=60$, and $60-52=8$, stone 8. Fourth beat: $8\cdot5=40$, and $40-39=1$. He was home. He bowed and got his soup.

![Figure 1. The way of dancer 5. After four beats he is back on stone 1. The cat Euclid sleeps on stone 0, where no dancer ever comes.](figs/01-en.svg)

After $k$ beats the 1 has been multiplied $k$ times by the number $a$ on the back. This product is written $a^k$, so dancer $a$ then stands on stone $a^k$, when all full rounds are thrown away. The number of beats until he is home for the first time is called the **order** of $a$ modulo 13. "Modulo 13" only says that one throws away thirteens. One writes

$$\operatorname{ord}_{13}(5)=4.$$

The order is not a command here. It is a time: how long does it take until the first soup?

## The cook wants a list

The cook of the school does not care for dancing, but she must know when to bring which plate. So Alice followed all twelve dancers with a piece of chalk.

| Dancers | Their way | Steps until home |
|---|---|---:|
| 1 | 1 | 1 |
| 12 | 1, 12 | 2 |
| 3 and 9 | dancer 3: 1, 3, 9 | 3 |
| 5 and 8 | dancer 5: 1, 5, 12, 8 | 4 |
| 4 and 10 | dancer 4: 1, 4, 3, 12, 9, 10 | 6 |
| 2, 6, 7 and 11 | dancer 2: 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7 | 12 |

Oliver had expected that a large number runs home quickly, or at least slowly. But 12 needs two steps and 11 needs twelve. The number on the back does not tell the time, at least not at first sight.

Something else is strange in the last column. It has 1, 2, 3, 4, 6 and 12 in it. Nobody needs five steps, or seven, eight, nine, ten or eleven. The cook had laid out one spoon for each number of steps from 1 to 12, and half of the spoons were never used.

![Figure 2. One square for each step until home. At the beats 5, 7, 8, 9, 10 and 11 nobody comes home for the first time.](figs/02-en.svg)

Why does nobody need five? Before we can answer this, there is a more urgent question. Alice could not sleep because of it.

## The road that runs into a ring

There are only thirteen stones, so a dancer who goes on and on must some day come to a stone where he has been before. From there on everything repeats. But who says that it is stone 1? Alice drew what she was afraid of: a road that leads away from home, and then a ring in which the poor man goes around until the soup is cold. The road before the ring we shall call the **tail**.

![Figure 3. On the left, what Alice fears. On the right, the end of the tail from near: two arrows arrive at the same stone.](figs/03-en.svg)

Look at the place where the tail meets the ring. Two arrows arrive there, one from the tail and one from the ring. So two different stones, times the same number, would give the same stone. Can this happen?

For dancer 5 it cannot, because his step can be undone. Since $5\cdot8=40$, and 40 is 1 after three rounds, a step "times 5" is taken back by "times 8". If he stands on a stone and wants to know where he came from, he multiplies by 8 and gets one stone, and not two.

Now follow him until, for the first time, some stone comes again. Suppose that he had once arrived at this stone from another one. Now he arrives at it a second time. Both times he came from the same stone, for "times 8" gives only one. But then that stone has come twice too, and it came again earlier. This cannot be, because we took the first stone that comes again. So the first time he did not arrive there at all. He began there. The stone is stone 1, the way has no tail, and dancer 5 is home.

The numbers that can be undone are called **units**, and the number that undoes a unit is its inverse. Chapter 1 has shown how to find them: the number $a$ is a unit modulo $n$ exactly when $a$ and $n$ have no common divisor except 1. Thirteen is a prime, so each stone from 1 to 12 is a unit.

What happens to somebody who cannot be undone? In the back yard there is a dial with only twelve stones. There dancer 2 went 1, 2, 4, 8. Then came $16-12=4$. After that he went from 4 to 8 and from 8 to 4. The numbers 2 and 12 have the divisor 2 in common, so each stone that he reaches is even, and 1 is odd.

![Figure 4. Dancer 2 on the dial with twelve stones. Two arrows arrive at stone 4, and none leads back to 1.](figs/04-en.svg)

So each unit has an order, and only units have one. For if somebody comes home, say $a^k$ is 1, then his step can be undone: $a$ times $a^{k-1}$ is 1.

::: {.verse}
**The Soup Rule**

| The soup is hot, the drum is loud,
| And Five steps lightly through the crowd.
| He takes four steps, he makes his bow:
| "One bowl of soup, and quickly now!"
|
| Poor Two went out where twelve stones lie
| And saw his spoon and saucer dry.
| From four to eight, from eight to four:
| He'll never pass the kitchen door.
:::

## A thousand beats

On holidays the drum does not stop. Whoever comes home goes on dancing, and the round begins again. Where is dancer 5 after 1000 beats?

Nobody has to dance for this. Dancer 5 is home at the beats 4, 8, 12 and so on. He has a little clock of his own with four hours: the stones are counted by thirteens, his beats by fours. Now $1000=250\cdot4$, so he is at home. Dancer 3 is home every three beats, and $1000=333\cdot3+1$. After 333 rounds he has taken one step more, and he stands on stone 3.

![Figure 5. Dancer 5 needs two dials. On the stones one throws away thirteens. On his step clock one throws away fours.](figs/05-en.svg)

People mix these two clocks up all the time. On the stones 13 is the same as 0. In the exponent it is not. After 0 beats dancer 5 is still on stone 1, so $5^0$ is 1. But $5^{13}$ is stone 5, because $13=3\cdot4+1$.

The step clock gives a rule for every beat $m$. Divide $m$ by the order $d$, so that $m=qd+r$, and the rest $r$ is smaller than $d$. The $q$ full rounds change nothing, and the dancer stands on the stone $a^r$. If $r$ is 0, he is home. If not, he is away, for $d$ was the first time and $r$ is smaller. So a dancer is home exactly at the multiples of his order.

## Why nobody needs five

Now to the cook's spoons. Dancer 5 has a ring of four stones: 1, 5, 12, 8. What do the other eight stones do all day?

Let him begin on stone 2, for once. He goes to $10$, then to $50-39=11$, then to $55-52=3$, and then $15-13=2$. That is again four stones. Stone 4 has not been visited yet. From there he goes to 7, to 9, to 6 and back to 4.

![Figure 6. The multiplication by 5 cuts the twelve stones into three rings with four stones each. No stone is left over.](figs/06-en.svg)

Three rings, each with four stones, and together they are all the twelve stones. This is no luck.

| Question | Answer for dancer 5 | Why it holds for each unit |
|---|---|---|
| Can two rings share a stone? | No | A step can be undone, so no stone has two arrows coming in |
| Can one ring be shorter than another? | No, each has 4 stones | From stone $s$ he is on $s\cdot5^k$ after $k$ beats. That is $s$ exactly when $5^k$ is 1, for $s$ can be undone too |
| Is a stone left out? | No | Each unit lies on a ring: let him begin there |

So the twelve stones are cut into rings of equal size, and the size is the order. Rings of 1, 2, 3, 4, 6 or 12 stones fit into twelve. Rings of five do not: two stones would be left over with no ring to go to. So nobody needs five steps, and the fifth spoon stays clean.

Nothing in this depends on 13. Take any dial with $n$ stones, and count its units. Their number is written $\varphi(n)$, with a Greek letter that is read "phi". A unit cuts these $\varphi(n)$ stones into rings of equal size, so **the order of each unit divides $\varphi(n)$**. And at beat number $\varphi(n)$ each of them is home.

The rule does not promise the opposite. The back yard with twelve stones has the units 1, 5, 7 and 11. Four units, so four steps would be allowed. But $5^2=25$, $7^2=49$ and $11^2=121$ are all 1 there, and nobody needs more than two. Which divisors really occur is a new question.

## Several steps at one beat

One more question, because we shall need its answer in almost every tale. What happens if a dancer takes several steps at one beat?

Dancer 2 needs twelve steps. If he takes three at a time, he is home after four beats, for $4\cdot3=12$. If he takes five at a time, he meets these hours of his step clock: 5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7 and 0. That is every hour.

Why every hour? After $m$ beats he has taken $5m$ steps, and he is home only when 12 divides $5m$. Now $12=2\cdot2\cdot3$, and the 5 has no 2 and no 3 in it. So $m$ must bring them all, and he needs twelve beats. Until then no hour comes twice, for his way has no tail. Twelve beats and twelve different hours: these are all the hours there are. The jump of three is different. It brings the 3 itself, so $m$ has to bring only $2\cdot2=4$.

This is the **jump rule**. If the jump and the number of hours have no common divisor except 1, the jumper meets every hour. If they have one, he is home earlier: the order is divided by the greatest common divisor. Jumps of three on twelve hours need $12:3=4$ beats.

## The road so far

![Figure 7. From the first bow to the clean spoons.](figs/07-en.svg)

::: {.verse}
**Rings of Equal Size**

| If your step can be undone,
| You will come home to number one.
| Count the beats until you do:
| That's the clock that goes with you.
|
| Take the full rounds off again,
| Count the steps that still remain.
| Rings of equal size, you'll find,
| Leave no lonely stone behind.
:::

In the evening the cook counted plates. One dancer had needed one step, and one had needed two. Then two had needed three, two four, two six, and four had needed twelve. She said that somebody must have planned this. Alice looked at the row 1, 1, 2, 2, 2, 4 on the kitchen slate. If nobody had planned it, where did it come from?

## The mathematical secret

> **Order.** Let $a$ and $n$ have no common divisor except 1. The order $\operatorname{ord}_n(a)$ is the smallest $k\ge1$ with $a^k\equiv1\pmod n$. It exists, because $a$ has an inverse modulo $n$.
>
> **The step clock.** If $d=\operatorname{ord}_n(a)$, then
>
> $$\begin{gathered}a^m\equiv1\pmod n\iff d\mid m,\\a^i\equiv a^j\pmod n\iff i\equiv j\pmod d.\end{gathered}$$
>
> **Rings of equal size.** The order of $a$ divides $\varphi(n)$, the number of units modulo $n$. So $a^{\varphi(n)}\equiv1\pmod n$ for each unit $a$.
>
> **The jump rule.** $\operatorname{ord}_n(a^k)=d/\gcd(k,d)$, where again $d=\operatorname{ord}_n(a)$. So if $\gcd(k,d)=1$, then $a^k$ has the same order as $a$.

Read $a\equiv b\pmod n$ as "$a$ and $b$ are the same stone on the dial with $n$ stones". The upright stroke $d\mid m$ says that $d$ divides $m$. The double arrow means "exactly when". The sign gcd stands for the greatest common divisor.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Order | The first plate of soup | Says when a power is 1 again |
| Unit | A step that can be taken back | Without it nobody comes home |
| Step clock | A second dial with $d$ hours, for the beats | Finds $5^{1000}$ in one line |
| Rings | Twelve stones, three rings of four | The order can only be a divisor of $\varphi(n)$ |
| Jump rule | Five hours at a time meet all twelve | Turns one known order into many |

## Think about it

1. How many steps does dancer 2 need on a dial with 7 stones? Where is he after 100 beats?
2. A dial with 11 stones has the ten units 1 to 10. Which orders are possible there? Dancer 3 has one of them. Which?
3. On a dial with 15 stones dancer 3 sets off from stone 1. What happens to him, and which part of the reason fails?

::: {.answers}
**Answers.** 1. His way is 1, 2, 4 and then $8-7=1$, so he needs three steps. $100=33\cdot3+1$, so he stands on stone 2. 2. Only the divisors of 10 are possible: 1, 2, 5 and 10. The way of dancer 3 is 1, 3, 9, 5, 4 and then $12-11=1$, so his order is 5. 3. He goes 1, 3, 9, 12, 6 and then $18-15=3$. He walks around a ring without stone 1. Since 3 and 15 have the divisor 3 in common, times 3 cannot be undone, and stone 3 has two arrows: one from 1 and one from 6.
:::

## History notes

**No room for the proof.** On 18 October 1640 Pierre de Fermat wrote to Bernard Frenicle de Bessy about the powers of a number. Each prime, he said, always divides one of the powers minus 1, and the exponent of that power divides the prime minus 1. Once the first such power is found, all those whose exponents are multiples of the first do the same. That is the soup at beat 4, and then at 8, 12 and 16. How he knew it he did not say. "I would send you the proof," he added, "if I did not fear being too long." The rings of equal size in this tale are a proof.

*Source: D. Pengelley, "How did Fermat discover his theorem?", 2025, arXiv:2502.11165, with translations from the "Oeuvres de Fermat", volume 2.*
