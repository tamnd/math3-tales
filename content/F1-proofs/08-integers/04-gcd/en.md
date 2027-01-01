---
title: The Longest Rod That Fits Both
form: 2
quote: "Lost: 414 fingers of good cord. The finder is asked to get off it."
by: "A note beside the basket of the cat"
---

The new gate in the mason's wall was a success, apart from the hole on each side of it. On the left, between the old wall and the gatepost, $252$ fingers of wall were missing. On the right, between the other post and the rock, it was $198$. The mason wanted to close both gaps with stones that all had the same length, and he wanted only whole stones, because a stone that is cut at the last moment is always cut on the wrong side. The stones had to be as long as possible too. Each joint between two stones eats lime and lets in the wind. In his sums he leaves the joints out, for he makes each stone a hair shorter than the rod.

"Rod 1 fits both gaps," he said. "But a wall of stones one finger long is called gravel."

Which is the longest rod that fits both gaps, and how does one find it?

![Figure 1. The new gate. One rod must fit both gaps without a rest.](figs/01-en.svg)

Oliver knew how. You try them all. A rod that is longer than $198$ fingers cannot fit the gap on the right, so only $198$ rods are left, and each has to be tried in both gaps. That makes $396$ trials. He took rod 1 under his arm and went off.

::: {.verse}
**Oliver's List**

| He took the first rod from the pile by the door.
| At ninety-nine rods there were ninety-nine more.
| The sun had gone down, and the last rod of all
| Was exactly as long as a gap in the wall.
:::

## The piece that sticks out

Alice did not touch a rod. She stretched a cord across the left gap and cut it off, and then a second one across the right gap. She laid the two cords on the grass, side by side, with their left ends together. The long one stuck out by $252-198=54$ fingers.

She did not know the rod yet. But she knew something about it. If a rod fits both cords, it also fits the difference of the two, as we saw in 8.2. So **it fits the piece that sticks out**. And it works the other way round as well. If a rod fits the short cord and the piece that sticks out, it fits the two of them in one row, and that row is the long cord.

So the rods that fit $252$ and $198$ are exactly the rods that fit $198$ and $54$. The long cord is no longer needed. Alice cut it where the short one ended, kept the piece of $54$, and dropped the other one.

![Figure 2. The first cut. The same rods fit the two cords above and the two cords below.](figs/02-en.svg)

The cat Euclid caught it before it touched the ground, and carried it to his basket.

Now the question was the same as before, only with shorter cords. So Alice did the same again: lay the long one beside the short one, cut, keep the short one and what sticks out. In the second cut the piece of $144$ is longer than the short cord of $54$. So in the next line it is the long cord.

| Cut | Long cord | Short cord | Sticks out | The cat gets |
|---:|---:|---:|---:|---:|
| 1 | $252$ | $198$ | $54$ | $198$ |
| 2 | $198$ | $54$ | $144$ | $54$ |
| 3 | $144$ | $54$ | $90$ | $54$ |
| 4 | $90$ | $54$ | $36$ | $54$ |
| 5 | $54$ | $36$ | $18$ | $36$ |
| 6 | $36$ | $18$ | $18$ | $18$ |

After six cuts she held two cords of $18$ fingers, and nothing stuck out any more. Which is the longest rod that fits both of them? It is $18$ itself. And because the rods have stayed the same with each cut, $18$ is also the longest rod for the two gaps.

A number that divides both $a$ and $b$ is called a **common divisor** of the two. The largest of them is their **greatest common divisor**, for short $\gcd(a,b)$. So $\gcd(252,198)=18$. The way with the scissors is called **Euclid's algorithm**, after a man who wrote it down about $2300$ years ago. The cat has the same name, and believes that the man was called after him.

![Figure 3. All six cuts. Blue is what Alice keeps, grey is what the cat gets.](figs/03-en.svg)

## Two halves of one reason

The reason has two halves, and each does its own work.

**On the way down** nothing gets lost. Each rod that fits both gaps also fits the next piece, and the next, down to $18$. A rod that fits $18$ is not longer than $18$. So no rod longer than $18$ fits both gaps. But does $18$ fit them? This half does not say so.

**On the way up** nothing false is added. $18$ fits $18$ and $36$. So it fits $36+18=54$. So it fits $3\cdot54+36=198$. So it fits $198+54=252$. One can try it with the pieces that the cat has. Each of them is a whole number of rods.

![Figure 4. The way up. A rod of 18 fits the last two cords, and so it fits each cord from which they were cut.](figs/04-en.svg)

Professor Abel came by at noon and wanted to try it too. He took cords of $8$ and $3$ fingers and cut $3$ away twice, so $2$ were left. Then he went on with $8$ and $2$, because it was a pity, he said, to throw away the best cord. Rod 2 fits both, and he took it for the answer. But rod 2 does not fit $3$. The right pair is $3$ and $2$, the short cord and the rest, and only rod 1 fits these. The way up needs the short cord, because without it nobody can put the long one together again.

![Figure 5. After the cut, the short cord has to stay. Whoever keeps the long one forgets the 3.](figs/05-en.svg)

## Three cuts are one division

In cuts 2, 3 and 4 the same $54$ was taken away from $198$, until less than $54$ was left. We know this from 8.3. It is loading carts, and one line does it: $198=3\cdot54+36$. So one replaces the long cord at once by the remainder.

| Long | Short | Goes in | Remainder | As an equation |
|---:|---:|---:|---:|---|
| $252$ | $198$ | $1$ | $54$ | $252=1\cdot198+54$ |
| $198$ | $54$ | $3$ | $36$ | $198=3\cdot54+36$ |
| $54$ | $36$ | $1$ | $18$ | $54=1\cdot36+18$ |
| $36$ | $18$ | $2$ | $0$ | $36=2\cdot18+0$ |

The short number and the remainder of one line are the two numbers of the next line. When the remainder is $0$, one stops. Each rod fits $0$, so for $18$ and $0$ the longest rod is $18$. **The last remainder that is not $0$ is the answer.** If the first division already comes out even, the short number is the answer.

And must a remainder of $0$ come at some time? Each remainder is smaller than the one before it, and all are whole numbers that are not below $0$. Such a row cannot go down for ever, by Rule 8 from the board in 8.1. Sometimes it goes all the way down to $1$. From $21$ and $13$ one gets $8,5,3,2,1$ and then $0$. Only rod 1 fits there, and the mason would have to build with gravel.

## Why it is so quick

For $252$ and $198$ one can wait until Oliver is back. With two numbers of $50$ digits nobody would live long enough to try all rods. And the scissors?

The remainder is always **less than half of the long cord**. There are two cases. If the short cord is at most half as long as the long one, the remainder is smaller still, because it is smaller than the short cord. If the short cord is longer than half, it goes in once, and less than half sticks out.

![Figure 6. Both cases. The orange remainder never reaches the middle of the long cord.](figs/06-en.svg)

Now follow the remainder $54$ in the table above. It comes from the first line, where the long cord is $252$. In the second line it is the short cord, and in the third it is the long one. It is always so: two lines later the remainder is the long cord. So after two divisions the long cord is less than half as long.

How often can one halve a number of $50$ digits? It is smaller than $10^{50}$. Since $10$ is less than $16=2^4$, this is less than $2^{4\cdot50}=2^{200}$. If one halves it $200$ times, less than $1$ is left, and the only such number here is $0$. So at most $2\cdot200=400$ divisions are enough. A computer needs less time for that than you need to say "gcd".

Shortening a fraction is the same task. In $\frac{198}{252}$ one looks for the longest rod that fits above and below. It is $18$, and since $198=11\cdot18$ and $252=14\cdot18$, the fraction is $\frac{11}{14}$. For the wall this means $11$ stones on the right and $14$ on the left, $25$ in each row.

Oliver came back in the evening with two lists. The rods $1,2,3,6,9$ and $18$ were in both. The longest one was $18$, as Alice had known since the morning. The cat was asleep on $414$ fingers of cord.

## The road so far

![Figure 7. The method rests on two facts: the rods stay the same, and the cords become shorter.](figs/07-en.svg)

To find something that fits two things, one may replace the longer one by what sticks out. The numbers become small, and the rods that fit stay the same.

::: {.verse}
**What the Cat Took**

| Lay short beside long, and then cut where it ends.
| The short and the rest are the next pair of friends.
| A rod that fits both of them fits the new two.
| When nothing sticks out, then the answer's in view.
|
| The cat has the cuttings, and sleeps on the lot.
| The rod fits them too, if he likes it or not.
:::

Out of $252$ and $198$ Alice has made $54$, then $36$, then $18$, and she has done nothing but take one length away from another. What else could one make from two lengths, if one may add them and take them away as often as one likes?

## The mathematical secret

> **Definition.** Let $a$ and $b$ be integers, not both $0$. The **greatest common divisor** $\gcd(a,b)$ is the largest integer that divides both $a$ and $b$. One also sets $\gcd(0,0)=0$.
>
> **Euclid's step.** If $a=qb+r$, then $a$ and $b$ have the same common divisors as $b$ and $r$. So
>
> $$\gcd(a,b)=\gcd(b,r).$$
>
> **Euclid's algorithm.** Let $a\ge0$ and $b\ge0$. As long as $b$ is not $0$, replace the pair $a,b$ by the pair $b,\ a\bmod b$. This stops after at most $b$ divisions, and then the first number is $\gcd(a,b)$.

How to read the signs: $\gcd(252,198)=18$ is read "the gcd of 252 and 198 is 18". There is always a largest common divisor, because $1$ is a common divisor and none is larger than $\lvert a\rvert$, if $a$ is not $0$. Signs do not matter, so $\gcd(-252,198)=18$ too. For $0$ and $0$ each number is a common divisor, and there is no largest one. That is why the value $0$ is agreed there. In the step, $a-qb=r$ is the way down and $qb+r=a$ is the way up. The first remainder is below $b$, and each of the others is smaller than the one before. So $0$ comes after at most $b$ divisions.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Common divisor | A rod that fits both gaps | Measure two things with one measure |
| Euclid's step | Keep the short cord and what sticks out | Make the numbers small, keep the question |
| Way down, way up | Nothing is lost, nothing false is added | Know that the answer is right |
| Halving | The remainder does not reach the middle | Know that it is quick |

## Think about it

1. What happens if one starts the algorithm with the smaller number first, with $198$ and $252$?
2. Oliver found six rods that fit both gaps: $1,2,3,6,9,18$. They are exactly the rods that fit $18$. Why is that no accident?
3. In a third gap $120$ fingers are missing. How does one find the longest rod for all three gaps, without starting again?

::: {.answers}
**Answers.** 1. The first line is $198=0\cdot252+198$. The next pair is $252$ and $198$, so the first division only changes the order. 2. The rods stay the same with each step, down to the pair $18$ and $0$. Each rod fits $0$, so only those that fit $18$ are left. This holds for any two numbers: the common divisors are the divisors of the greatest one. 3. A rod that fits the first two gaps is a rod that fits $18$. So one looks for the longest rod for $18$ and $120$: $120=6\cdot18+12$, $18=1\cdot12+6$, $12=2\cdot6+0$. It is rod 6.
:::

## History notes

**The scissors of Euclid.** The cutting stands at the start of Book VII of Euclid's Elements, in the first two propositions. The smaller number is taken away again and again from the larger one. There are two propositions where we need one, because for the Greeks a unit was not a number, so the end at $1$ was a case of its own. In Book X Euclid does the same with lengths that are not counted in whole units. If the piece that is left never measures the one before it, he says, the two lengths have no common measure at all. Then the scissors never stop.

*Source: Euclid, Elements, VII.1, VII.2 and X.2, with the guide of D. E. Joyce, Clark University.*

**The slowest pair.** How long can Euclid's algorithm take? Gabriel Lamé answered this in 1844: the number of divisions is never more than five times the number of digits of the smaller number. The worst pairs are neighbours in the row $1,2,3,5,8,13,21,\dots$, in which each number is the sum of the two before it. There the short cord goes in only once in each line but the last, so as little as possible is cut away. The row has the name of Fibonacci, and Lamé's proof is often called its first practical use. With $21$ and $13$ you have seen such a pair.

*Source: MacTutor, "Gabriel Lamé"; A. Bogomolny, "Lamé's Theorem", Cut the Knot; E. W. Weisstein, "Euclidean Algorithm", MathWorld.*
