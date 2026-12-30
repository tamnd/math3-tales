---
title: The Dance and the Clock
form: 2
quote: "I strike what I am told to strike. Complaints are taken at the key."
by: "The clock on the wall"
---

Two things go around in the dance school every evening, and until now nobody had asked them if they knew each other.

One is the hand of the clock on the wall. It has twelve hours, 0 to 11, because the school writes 0 at the top where others write 12, and it adds one hour each time. The other is dancer 2 on the dial with thirteen stones. He starts on stone 1, multiplies by 2 at each beat, throws away full rounds of thirteen, and after twelve beats he is home. One of them adds. The other one multiplies. But both have twelve places, and both come back to the beginning.

In the hall hangs the lock with the two round plates, and Oliver still had the silver key. He put the twelve stones on the left plate and the twelve hours on the right plate. Then he pushed the plates together so that each place of one touched a place of the other. He did it as tidily as he could: 1 beside 1, 2 beside 2, and so on up to 11. Stone 12 was left over, and hour 0 was left over, and he put these two together with a bad conscience.

The key did not turn. It creaked.

## What the two dances have in common

Before one can say why, one must look at what each of them can do.

| | The clock | The dance |
|---|---|---|
| The things | the hours 0 to 11 | the stones 1 to 12 |
| How two of them make a third | add, throw away twelves | multiply, throw away thirteens |
| The one that changes nothing | hour 0 | stone 1 |
| How one undoes 5 | with 7, for $5+7=12$ | with 8, for $5\cdot8=40=3\cdot13+1$ |

The table has the same four lines on both sides. A collection of things with such a rule is called a **group**: two of its things always make a third one of the same collection, one thing changes nothing, each one can be undone, and in $a\cdot b\cdot c$ it does not matter which pair one takes first. That is all. In everyday life a group is a few people who stand together. Here it is not enough to stand together. Without the rule there is no group.

Each condition does some work. If one took stone 0 to the other twelve, it would no longer be a group. For 0 times anything is 0, and nobody can undo this. That is why the cat Euclid sleeps there undisturbed.

## Not equal beside equal, but nothing beside nothing

Now Oliver's mistake can be seen. In his position hour 1 lies beside stone 1. If one lets the hand go on by one hour twice, it is at 2. If one multiplies by stone 1 twice, one is still at 1. The clock has moved and the dance has not, so the plates cannot go around together. Stone 1 looks like the 1 of the clock, but it does the work of the 0. "You have put equal names together," said Professor Abel, who had come because of the creaking. "Ask them what they do."

![Figure 1. On the left Oliver's position: hour 1 beside stone 1. On the right the position in which the key turns: hour 0 beside stone 1, hour 1 beside stone 2.](figs/01-en.svg)

So the thing that does nothing must lie beside the thing that does nothing: hour 0 beside stone 1. And then? If hour 1 lies beside stone 2, everything else is settled. One hour further on the clock must be one doubling on the dial, so hour 2 gets stone 4, hour 3 gets stone 8, hour 4 gets stone 3, and hour $k$ gets the stone $2^k$. This is the list of beats from the dressing room, on which the index stood.

Alice tested it. Hours 3 and 4 make hour 7. The stones beside them are 8 and 3, and $8\cdot3=24$ is 11. Beside hour 7 lies stone 11. It does not matter if one first adds and then goes over to the stones, or first goes over and then multiplies. It must be so for every pair of hours, because $i$ doublings and $j$ doublings are $i+j$ doublings.

Oliver put the key in again. It turned with the click that Alice likes. Two groups whose plates fit together like this, each thing beside exactly one other, are called **isomorphic**. The long word is Greek and means "of the same shape".

Then something happened that is not in any book. The plates had taken hold of each other, and the clock on the wall was connected to the lock. It began to strike the stones and not the hours.

::: {.verse}
**The Clock That Struck the Stones**

| At one o'clock the clock struck two,
| At two o'clock struck four,
| At three it struck, as doublers do,
| Eight times and not one more.
|
| At four it struck a modest three.
| The cook let fall her spoon.
| "But three is past! I've had my tea!
| It will be breakfast soon."
:::

## One clock for many dials

A group is called **cyclic** if one of its things, taken again and again, gives all the others. Such a thing is a **generator**. On the clock hour 1 is one. On a dial a generator is what we have called a primitive root. The key can be put in with each of them: 2, 6, 7 and 11 are the four generators on thirteen stones, so there are four positions in which it turns, and four lists.

Whoever has a generator has a clock. If its order, the number of steps until home, is $m$, then one counts its steps, and the group is a clock with $m$ hours. Therefore two cyclic groups with the same finite number of things are always isomorphic. The units of the dial of 5 are 1, 2, 4, 3, in the order of dancer 2. The units of the dial of 10 are 1, 3, 9, 7, in the order of dancer 3. The names are different, but both are the clock with four hours. What one knows about the one, one knows about the other. At hour 2 there is the only one who is home after two steps: 4 on the dial of 5, and 9 on the dial of 10.

![Figure 2. In the middle the clock with four hours. On the left the units of 5 beside it, on the right the units of 10. Equal places do equal things.](figs/02-en.svg)

## Four things that are no clock

Oliver concluded that four things are always a clock with four hours, and he laid on the dial of 8. Its units are 1, 3, 5 and 7. It was the dial on which he had used the butter, and the key refused again.

There is a way to see it without a key. One counts how many of the four have which order.

| Four things | Order 1 | Order 2 | Order 4 |
|---|---:|---:|---:|
| the clock with four hours | 1 | 1 | 2 |
| the units of 5 | 1 | 1 | 2 |
| the units of 10 | 1 | 1 | 2 |
| the units of 8 | 1 | 3 | 0 |

If two plates fit together, then things that lie side by side need equally many steps. On the dial of 8 nobody needs four steps, so there is nobody to lie beside hour 1.

But the units of 8 are not a mess either. They are like two light switches. Let 3 mean "press the left one", and 5 "press the right one". Then 7 is both, because $3\cdot5=15$ is 7, and 1 is none. Whoever presses the same switch twice has done nothing.

![Figure 3. The units of 8 as two switches. A yellow lamp is on. Pressing twice leads back to 1.](figs/03-en.svg)

On 16, 32 and all the later floors of the tower of two the units are one switch and one clock. The clock goes 1, 5, 25 and so on, and the switch changes to the other side of 0. For any dial, one takes one foot for each prime power, and the units are a row of such clocks beside each other, with switches as clocks with two hours. The bell for all of them, Carmichael's function, is the least common multiple of the numbers of their hours. The units are one single clock exactly when this bell rings only after as many beats as there are units.

## The rings inside a clock

Look at the clock with twelve hours again. Whoever goes in steps of three hours visits 0, 3, 6 and 9. That is a small clock inside the large one. In the same way there is one ring of six, one of three, one of two, and the hour 0 alone. For each divisor $d$ of 12 there is one ring with $d$ hours, and exactly $\varphi(d)$ hours go around on just this ring. This is the head count of the cloakroom again: $1+1+2+2+2+4=12$. Since all cyclic groups are clocks, one has to count only once.

![Figure 4. The six rings in the clock with twelve hours. Orange are the hours that go around the whole ring when they are repeated.](figs/04-en.svg)

And this can be turned round. When we proved that each prime dial has a primitive root, we used only one thing: an equation $x^d=1$ has at most $d$ solutions there. This is true wherever one can add, subtract, multiply, and undo each number except 0. Such a world of numbers is called a **field**. The argument stays the same, too. For each $d$ there are at most $\varphi(d)$ things of order $d$. All these places together are just as many as there are things, so no place may stay empty, also not the one for the full round. Therefore finitely many nonzero numbers of a field that form a group under multiplication are always one clock. The dial of 8 is no field, for 2, 4 and 6 cannot be undone there, and $x^2=1$ has four solutions in place of two.

One such field are the complex numbers, the points of a plane. To multiply by a point of the circle with radius 1 is to turn around the middle. The twelve solutions of $z^{12}=1$ are twelve corners at equal distances, and to multiply by the first one after 1 is to turn by one twelfth. That is the dial of the clock itself. Oliver could have hung it on the wall.

![Figure 5. Twelve corners on the circle. At each corner stand its hour and, outside, the stone that belongs to it on the dial of thirteen. Turning by one twelfth is doubling.](figs/05-en.svg)

## The road so far

![Figure 6. From two plates to one clock.](figs/06-en.svg)

::: {.verse}
**Two Dances**

| One adds an hour, one multiplies,
| One climbs the wall, one sweeps the floor.
| They look as different to the eyes
| As half a dozen and a door.
|
| But turn the key, and hand in hand
| They walk one ring from place to place.
| And he who does not understand
| Has looked too long upon the face.
:::

At midnight the clock struck once, because hour 0 lies beside stone 1, and everybody thought that it was one o'clock and went to bed. In the yard the feast had left some things behind: a pack of cards, a ball of thread, a piece of chalk and two trays. Alice picked up the cards and began to deal them. Can one see the dance in one's own hands, too?

## The mathematical secret

> **Group.** A group is a set with a rule that makes one element out of two, such that $(ab)c=a(bc)$, there is an element $e$ with $ea=ae=a$, and each $a$ has an inverse. It is **cyclic** if one element $g$, a **generator**, has all elements as its powers.
>
> **Primitive roots.** A primitive root modulo $n$ is a generator of the group $(\mathbb Z/n\mathbb Z)^\times$ of the units. This group is cyclic exactly for $n=2,4,p^k,2p^k$ with an odd prime $p$.
>
> **The index is an isomorphism.** If $g$ is a primitive root, then the units with multiplication and the numbers modulo $\varphi(n)$ with addition fit together:
>
> $$g^i\longleftrightarrow i,\qquad g^i\cdot g^j=g^{i+j}.$$
>
> **Clocks everywhere.** All cyclic groups with $m$ elements are isomorphic, and each has exactly $\varphi(d)$ elements of order $d$ for each divisor $d$ of $m$. Each finite group of nonzero elements of a field under multiplication is cyclic.

$\mathbb Z/n\mathbb Z$ is the dial with $n$ stones, and the small cross marks that only the units are taken. The number of elements of a group is called its order too. That is the same word for a second thing: a cyclic group of order 12 has a generator of order 12. The bell $\lambda_C(n)$ is called the exponent of the group.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Group | Four lines that fit the clock and the dance | One proof for many things |
| Isomorphism | Two plates that turn together | Turning times into plus and back |
| Nothing beside nothing | Hour 0 beside stone 1 | Finding the right position |
| Cyclic group | One clock for the dials of 5 and 10 | Knowing one means knowing all |
| Units of 8 | Two light switches | Four things need not be a clock |
| Groups in a field | Twelve corners on a circle | Why each prime dial has a sweeper |

## Think about it

1. The units of 7 and the units of 14 are both a clock with six hours. Take dancer 3 on both dials. Which unit of 14 lies beside the 6 of the dial of 7?
2. Are the units of 12, which are 1, 5, 7 and 11, a clock or two switches?
3. On a clock with twelve hours, which hours visit all the others when they are repeated? What do they have to do with the dancers 2, 6, 7 and 11?

::: {.answers}
**Answers.** 1. On 7 dancer 3 goes 1, 3, 2, 6, 4, 5, on 14 he goes 1, 3, 9, 13, 11, 5. The 6 is at hour 3, and there lies 13. 2. Two switches: $5^2=25$, $7^2=49$ and $11^2=121$ are all 1 on this dial, so three of them have order 2, and $5\cdot7=35$ is 11. 3. The hours 1, 5, 7 and 11, which have no common divisor with 12. Beside them lie the stones 2, 6, 11 and 7, the four generators.
:::

## History notes

**A definition that came too early.** In 1854 Arthur Cayley wrote two papers in which a group is simply a set of things with a multiplication, given by a table, and nobody has to say what the things are. This was far ahead of its time, and it made little impression. Cayley came back to it in 1878 with four papers, and by then the time was ripe for it. The school had the same trouble on a small scale: the right position of the plates was in the lock already on the evening with the butter, and only now did somebody ask what it means.

*Source: J. J. O'Connor and E. F. Robertson, "The development of group theory", MacTutor History of Mathematics Archive.*

**When the clock got its name.** The groups were older than the word for them. The collection "Earliest Known Uses of Some of the Words of Mathematics" finds "cyclical group" in a text by Cayley from 1891, and "cyclic group" in a book by J. Harkness and F. Morley from 1898. The word comes from the Greek word for a circle. Gauss had worked with powers of a primitive root almost a hundred years before that, and had no need of the word. One can go around a yard for a long time before somebody writes on the gate what one is doing there.

*Source: "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor History of Mathematics Archive.*
