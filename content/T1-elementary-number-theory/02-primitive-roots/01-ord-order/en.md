---
title: When Is the Dancer Home?
form: 2
quote: "Whoever is not on stone 1 may smell the soup, but may not eat it."
by: "House rules of the dance school, rule 4 of 4"
---

At Lennadom's dance school you get your soup only on stone 1. Lennadom is the mistress of the school, a lady so tall and straight that new pupils sometimes hang their hats on her by mistake, and she has thought about the rule for a long time. A hungry dancer, she says, never forgets where home is.

The yard of the school is a dial with thirteen stones, numbered from 0 to 12. Everybody begins on stone 1. Each dancer has a number sewn on the back, and it never changes. At each beat of the drum the dancer multiplies the number of the stone underfoot by the number on the back, and goes to that stone. If the result is too large, full rounds of thirteen are thrown away.

Dancer 5 showed Alice and Oliver how it goes. First beat: $1\cdot5=5$, stone 5. Second beat: $5\cdot5=25$, and $25-13=12$, stone 12. Third beat: $12\cdot5=60$, and $60-52=8$, stone 8. Fourth beat: $8\cdot5=40$, and $40-39=1$. He was home. He bowed and got his soup.

![Figure 1. The way of dancer 5. After four beats he is back on stone 1. The cat Euclid sleeps on stone 0, where no dancer ever comes.](figs/01-en.svg)

After $k$ beats dancer $a$ stands on the stone with the number $a^k$, less all full thirteens. The number of beats until he is home for the first time is called the **order** of $a$ modulo 13, and one writes

$$\operatorname{ord}_{13}(5)=4.$$

The word has two everyday meanings, and neither helps here. The order is not a command, and it is not a place in a queue. It is a time: how long does it take until the first soup?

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

Oliver had expected that a large number runs home quickly, or slowly, or at least that a large number does something. But 12 needs two steps and 11 needs twelve. The number on the back does not tell the time, at least not at first sight.

Something else is strange in the last column. It has 1, 2, 3, 4, 6 and 12 in it. Nobody needs five steps. Nobody needs seven, eight, nine, ten or eleven. The cook had laid out a spoon for each beat, and half of the spoons were never used.

![Figure 2. One square for each step until home. At the beats 5, 7, 8, 9, 10 and 11 nobody comes home for the first time.](figs/02-en.svg)

Why does nobody need five? Before we can answer this, there is a more urgent question, and Alice could not sleep because of it.

## The road that runs into a ring

There are only thirteen stones, so a dancer who goes on and on must some day come to a stone where he has been before. From there on everything repeats. But who says that it is stone 1? Alice drew what she was afraid of: a road that leads away from home, and then a ring in which the poor man goes around until the soup is cold, and the school is closed, and the drum has a hole.

![Figure 3. On the left, what Alice fears. On the right, the neck of the drawing from near: two arrows arrive at the same stone.](figs/03-en.svg)

Look at the neck of her drawing, the place where the road meets the ring. Two arrows arrive there, one from the road and one from the ring. So two different stones, times the same number, would give the same stone. Can this happen?

For dancer 5 it cannot, because his step can be undone. Since $5\cdot8=40$, and 40 is 1 after three rounds, a step "times 5" is taken back by "times 8". If dancer 5 stands on a stone and wants to know where he came from, he multiplies by 8 and gets one stone, and not two. So the stone that comes again first has no neck. It has nothing before it on the road, and that is stone 1. The way of dancer 5 is a ring, and home is on it.

The numbers that can be undone are called **units**, and the number that undoes a unit is its inverse. In Chapter 1 the units were found: $a$ is one modulo $n$ exactly when $a$ and $n$ have no common divisor except 1. Thirteen is a prime, so each stone from 1 to 12 is a unit.

What happens to somebody who cannot be undone? In the back yard there is a dial with only twelve stones, and there dancer 2 went off happily: 1, 2, 4, 8. Then came $16$, less twelve, which is 4. After that he went from 4 to 8 and from 8 to 4. The numbers 2 and 12 have the divisor 2 in common, so each stone that he reaches is even, and 1 is odd. Professor Abel took a sandwich out to him in the evening.

![Figure 4. Dancer 2 on the dial with twelve stones. Two arrows arrive at stone 4, and none leads back to 1.](figs/04-en.svg)

So only units have an order, and each unit has one. Whoever has a step that can be undone comes home.

::: {.verse}
**The Soup Rule**

| The soup is hot, the drum is loud,
| And Five steps lightly through the crowd.
| He takes four steps, he makes his bow:
| The first who may be eating now.
|
| Poor Two went out where twelve stones lie
| And saw his spoon and saucer dry.
| From four to eight, from eight to four:
| He'll never pass the kitchen door.
:::

## A thousand beats

On holidays the drum does not stop. Whoever comes home goes on dancing, and the round begins again. Where is dancer 5 after 1000 beats?

Nobody has to dance for this. Dancer 5 is home at the beats 4, 8, 12 and so on. He has a little clock of his own with four hours, and while the stones are counted by thirteens, his beats are counted by fours. Now $1000=250\cdot4$, so he is at home and has eaten 250 plates of soup. Dancer 3 is home every three beats. $1000=333\cdot3+1$, so he has done 333 rounds and one step more, and he stands on stone 3.

![Figure 5. Dancer 5 needs two dials. On the stones one throws away thirteens. On his step clock one throws away fours.](figs/05-en.svg)

These are two different clocks, and people mix them up all the time. On the stones 13 is the same as 0. In the exponent it is not: $5^0$ is stone 1, but $5^{13}$ is stone 5, because $13=3\cdot4+1$.

The step clock gives a rule for every beat $m$. Divide $m$ by the order $d$, so that $m=qd+r$, and the rest $r$ is smaller than $d$. The $q$ full rounds change nothing, and the dancer stands on the stone $a^r$. If $r$ is 0, he is home. If $r$ is not 0, he is not home, for otherwise he would have been home after $r$ beats already, and $d$ was the first time. So a dancer is home exactly at the multiples of his order, and at no other beat.

## Why nobody needs five

Now to the cook's spoons. Dancer 5 has a ring of four stones: 1, 5, 12, 8. What do the other eight stones do all day?

Let him begin somewhere else, for once. From stone 2 he goes to $10$, then to $50-39=11$, then to $55-52=3$, and then $15-13=2$. That is again four stones. Stone 4 has not been visited yet. From there he goes to 7, to 9, to 6 and back to 4.

![Figure 6. The multiplication by 5 cuts the twelve stones into three rings with four stones each. No stone is left over.](figs/06-en.svg)

Three rings, each with four stones, and together they are all the twelve stones. This is no luck.

| Question | Answer for dancer 5 | Why it holds for each unit |
|---|---|---|
| Can two rings share a stone? | No | A step can be undone, so no stone has two arrows coming in |
| Can one ring be shorter than another? | No, each has 4 stones | From stone $s$ he is on $s\cdot5^k$ after $k$ beats. That is $s$ exactly when $5^k$ is 1, for $s$ can be undone too |
| Is a stone left out? | No | Each unit lies on a ring: let him begin there |

So the twelve stones are cut into rings of equal size, and the size is the order. Rings of three, four or six fit into twelve. Rings of five do not. If somebody needed five steps, he would cut the twelve stones into rings of five, and two stones would be left over with no ring to go to. This is why the drawer is full of clean spoons.

Nothing in this depends on 13. Take any dial with $n$ stones, and count its units. Their number is written $\varphi(n)$, with a Greek letter that is read "phi". A unit cuts these $\varphi(n)$ stones into rings of equal size, so **the order of each unit divides $\varphi(n)$**. And at beat number $\varphi(n)$ each of them is home, some for the first time and some for the hundredth.

The rule does not promise the opposite. The back yard with twelve stones has the units 1, 5, 7 and 11. Four units, so four steps would be allowed. But $5^2=25$, $7^2=49$ and $11^2=121$ are all 1 there, and nobody needs more than two. Which divisors really occur is a new question.

Two small things follow from the step clock, and we shall use them later.

| Somebody does this | What happens | Example |
|---|---|---|
| Takes $k$ steps at one beat | The order $d$ becomes $d$ divided by the greatest common divisor of $k$ and $d$ | Dancer 2 needs 12. In threes that is dancer $2^3=8$, who needs 4. In fives it is dancer 6, and he still needs 12, because 5 and 12 share nothing |
| Dances on two dials at once, whose sizes have no common divisor | He is home on both at the least common multiple of the two orders | Dancer 2 needs 3 steps on the dial of 7 and 10 on the dial of 11, so he needs 30 on the dial of 77 |

## The road so far

![Figure 7. From the first bow to the clean spoons.](figs/07-en.svg)

::: {.verse}
**Rings of Equal Size**

| If your step can be undone,
| You will come home to number one.
| Count the beats until you do:
| That's the clock that goes with you.
|
| Throw full rounds of it away.
| Only what is left will stay.
| And your ring must fit, you'll find,
| With no lonely stone behind.
:::

In the evening the cook counted plates. One dancer had needed one step, and one had needed two. Then it went on: two with three steps, two with four, two with six, and four with twelve. She said that somebody must have planned this. Alice looked at the row 1, 1, 2, 2, 2, 4 on the kitchen slate. If nobody had planned it, who had?

## The mathematical secret

> **Order.** Let $a$ and $n$ have no common divisor except 1. The order $\operatorname{ord}_n(a)$ is the smallest $k\ge1$ with $a^k\equiv1\pmod n$. It exists, because $a$ has an inverse modulo $n$.
>
> **The step clock.** If $d=\operatorname{ord}_n(a)$, then
>
> $$a^m\equiv1\pmod n\iff d\mid m,\qquad a^i\equiv a^j\pmod n\iff i\equiv j\pmod d.$$
>
> **Rings of equal size.** The order of $a$ divides $\varphi(n)$, the number of units modulo $n$. So $a^{\varphi(n)}\equiv1\pmod n$ for each unit $a$.
>
> **Jumps and pairs.** $\operatorname{ord}_n(a^k)=d/\gcd(k,d)$. If $m$ and $n$ have no common divisor except 1, then $\operatorname{ord}_{mn}(a)=\operatorname{lcm}(\operatorname{ord}_m(a),\operatorname{ord}_n(a))$.

Read $a\equiv b\pmod n$ as "$a$ and $b$ are the same stone on the dial with $n$ stones". The upright stroke $d\mid m$ says that $d$ divides $m$. The double arrow means "exactly when". The signs gcd and lcm stand for the greatest common divisor and the least common multiple.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Order | The first plate of soup | Says when a power is 1 again |
| Unit | A step that can be taken back | Without it nobody comes home |
| Step clock | A second dial with $d$ hours, for the beats | Finds $5^{1000}$ in one line |
| Rings | Twelve stones, three rings of four | The order can only be a divisor of $\varphi(n)$ |
| Jumps | Several steps at one beat | Turns one known order into many |

## Think about it

1. How many steps does dancer 2 need on a dial with 7 stones? Where is he after 100 beats?
2. A dial with 11 stones has the ten units 1 to 10. Which orders are possible there? Dancer 3 has one of them. Which?
3. On a dial with 15 stones dancer 3 sets off from stone 1. What happens to him, and which part of the reason fails?

::: {.answers}
**Answers.** 1. His way is 1, 2, 4 and then $8-7=1$, so he needs three steps. $100=33\cdot3+1$, so he stands on stone 2. 2. Only the divisors of 10 are possible: 1, 2, 5 and 10. The way of dancer 3 is 1, 3, 9, 5, 4 and then $12-11=1$, so his order is 5. 3. He goes 1, 3, 9, 12, 6 and then $18-15=3$. He walks around a ring without stone 1. Since 3 and 15 have the divisor 3 in common, times 3 cannot be undone, and stone 3 has two arrows: one from 1 and one from 6.
:::

## History notes

**No room for the proof.** On 18 October 1640 Pierre de Fermat wrote to Bernard Frenicle de Bessy about the powers of a number. Without fail, he said, each prime measures one of the powers less one, and the exponent of that power divides the prime less one. Once the first such power is found, all those whose exponents are multiples of the first do the same. That is the soup at beat 4, and then at 8, 12 and 16. How he knew it he did not say. "I would send you the proof," he added, "if I did not fear being too long." The reader of this tale has seen a proof, and it was three rings long.

*Source: D. Pengelley, "How did Fermat discover his theorem?", 2025, arXiv:2502.11165, with translations from the "Oeuvres de Fermat", volume 2.*
