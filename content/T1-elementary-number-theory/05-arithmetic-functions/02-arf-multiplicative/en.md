---
title: Ask the Parts, Then Multiply
form: 2
quote: "Cut along the dotted line, by all means. But first ask me where the dots are."
by: "The number 12, to a boy with scissors"
---

On Tuesday the queue at the Office of Divisors was so long that its end stood in the duck pond. The number 2520 was in the water up to the knees, with its suitcase on its head, and a duck was sitting on the suitcase.

At the counters nobody hurried. Each large visitor opened a large case, and the clerk packed bag after bag to see which divisors there were. The registrar walked up and down in her felt slippers and looked unhappy, as far as one can do that in a whisper.

Oliver had thought about it all night. The heavy visitors were the trouble. So one should cut each of them into two light ones, send the halves to two clerks, and put the two answers together. He had brought the garden scissors.

![Figure 1. The queue of the office on Tuesday. Oliver has an idea and a pair of scissors.](figs/01-en.svg)

It was a good idea. It was also a bad idea, and it took him until lunch to find out which it was on which occasion.

## A cut that goes well

The number 12 was the first who agreed to be cut. Its suitcase holds the blocks 2, 2 and 3. Oliver put 2 and 2 into one case and the 3 into another, so that $12=4\cdot3$. One clerk packed the bags of 4, which are 1, 2 and 4. A second clerk packed the bags of 3, which are 1 and 3.

And now? A bag of 12 may hold some 2s and perhaps a 3. So it is one bag of the first clerk and one bag of the second, tipped together. Each bag from the left can meet each bag from the right, so there are not $3+2$ bags but $3\cdot2=6$. That is the correct answer for 12, and nobody has opened the large suitcase.

$$\tau(12)=\tau(4)\cdot\tau(3)=3\cdot2=6$$

This is why the answers are multiplied and not added. Whoever owns three hats and two coats can go out in six ways.

## A cut that goes wrong

Oliver was so pleased that he cut 12 once more, because the scissors were still warm. This time he took $12=2\cdot6$. The clerk of 2 reported 2 bags, the clerk of 6 reported 4 bags, and Oliver multiplied and announced that 12 had 8 divisors.

The number 12 turned pale. In all its life it had never had more than six.

![Figure 2. Each cell is one bag from the left number times one bag from the top number. On the left each divisor of 12 appears once. On the right the orange ones appear twice.](figs/02-en.svg)

The picture shows what had happened. With the parts 2 and 6, both clerks had a block 2 on the desk. The bag 2 was packed by the first clerk, who took the 2 and left the other desk empty. It was packed a second time by the clerk of 6. In the end nobody can see from which desk a 2 has come. The bag 6 was counted twice in the same way. With the parts 4 and 3 this cannot happen: if you see a 2 in a bag, it came from the first desk, and if you see a 3, it came from the second. Each bag shows by itself how it was made, so it is counted once.

What spoils the cut is not the size of the parts. It is a prime that both of them have. The scissors may go only between strangers, which are two numbers without a common prime. The word for this in the books is coprime.

::: {.verse}
**The Boy with the Scissors**

| He cut a twelve in two and six
|     And sent them to be weighed.
| Said two, "I had a pair of bags."
|     Said six, "And four I made."
|
| "Then eight!" the boy said, very proud.
|     The twelve let out a sigh:
| "A 2 is here, a 2 is there,
|     And who is who? Not I!
|
| So cut me where the kinds divide,
|     My 2s all in a row,
| And put the 3 in its own case,
|     And six is what you'll owe."
:::

## A rule with a name

A counter where the cut between strangers works is called **multiplicative**. If $f$ is the question of the counter, this means: $f(1)=1$, and

$$f(m\cdot n)=f(m)\cdot f(n)\quad\text{for strangers }m\text{ and }n.$$

Why must the number 1 get the answer 1? Because 1 is a stranger to everybody, one may always cut $n=1\cdot n$, and then $f(n)=f(1)\cdot f(n)$. As soon as one $f(n)$ is different from 0, the factor $f(1)$ has to be 1.

The numbers must be strangers, and the smallest case shows what happens if they are not. The number 4 has three divisors, and $\tau(2)\cdot\tau(2)=4$. A few counters are so easy-going that every cut is allowed, also between equal blocks. They are called **completely multiplicative**. The first little window, which says 1 to everybody, is one of them, and so is the second, which gives each number back to itself. The clerk who counts all the blocks and stamps plus or minus, $\lambda$, is one too: when two suitcases are tipped together, no block gets lost, and an odd count and an odd count make an even one, just as minus times minus makes plus.

## The lamps in a grid

Does the third counter allow the cut? It asks how many of the lamps from 1 to 12 belong to strangers of 12. A lamp must have no 2 in its number and no 3. Alice did not hang the lamps in a ring this time. She put each number into a grid, by its remainder when it is divided by 4, and its remainder when it is divided by 3.

![Figure 3. The numbers 1 to 12, sorted by two remainders. A column is blue if its remainder is a stranger of 4, and a row is orange if its remainder is a stranger of 3. A lamp is on where the two cross.](figs/03-en.svg)

There are 12 numbers for 12 cells, and no cell gets two of them. For two numbers in one cell would have a difference that can be divided by 4 and by 3, and so by 12, and between 1 and 12 there is no room for this. Whether a number is even can be seen from its remainder at 4, and whether it can be divided by 3 can be seen from its remainder at 3. So the lit lamps are the crossings of 2 good columns with 2 good rows, and $\varphi(12)=\varphi(4)\cdot\varphi(3)=2\cdot2=4$. The same grid works for any two strangers $m$ and $n$, with $m$ columns and $n$ rows. If $m$ and $n$ had a common prime, the grid would have empty cells and crowded ones.

And the stamps? If all blocks are different on both desks, and the desks have no block in common, then all of them are different, and the signs multiply. If one desk has two equal blocks, its $0$ makes the product $0$, as it should. So $\mu$ is multiplicative too.

## Cut until nothing can be cut

If one cut is good, more cuts are better. The number 360 can be cut twice, and then each case holds only one kind of prime: $360=8\cdot9\cdot5$. Here the scissors must stop. One more cut would go between two equal blocks.

![Figure 4. The suitcase of 360 in three parts. In each row the three light answers are multiplied.](figs/04-en.svg)

A multiplicative counter is therefore known completely when one knows its answers for the **prime powers** 2, 4, 8, ..., 3, 9, 27, ..., 5, 25, ... Everything else is multiplication. For a prime power each question is easy, as the case has only one kind of block. The divisors of 8 are 1, 2, 4 and 8, so there are four of them. The strangers of 9 are all the numbers up to 9 except every third one, so $\varphi(9)=9-3=6$.

Only the sum looks like work. Must one add up $1+2+4+8$? With four numbers one may do it. With forty it is a sad way to spend a morning. Alice wrote the row down and then the same row doubled.

![Figure 5. The row S and the doubled row 2S. The grey blocks appear in both.](figs/05-en.svg)

If you double each block, you get nearly the same row again. Only the 1 at the front is gone, and a 16 has come at the end. So the difference is $16-1$. But the doubled row minus the row is one row. Therefore $1+2+4+8=15$. With 3 it goes like this: three times the row minus the row is two rows, and so $1+3+9$ is half of $27-1$, which is $13$. For the prime $p$ it is one row fewer than $p$ rows, and one divides by $p-1$.

## The rectangle

The sum of the divisors allows the cut as well, and the reason can be laid on the floor with tiles. The registrar chose the visitor 72, which is $8\cdot9$. Alice made a rectangle whose upper side is cut into the pieces 1, 2, 4 and 8, the bags of 8, and whose left side is cut into 1, 3 and 9, the bags of 9.

![Figure 6. The twelve divisors of 72 as twelve tiles. The number on a tile is its area. The lower row is 9 times as high as the upper one.](figs/06-en.svg)

Each tile is a bag of 72, and its area is the number on the bag. All tiles together are the sum of the divisors. But a rectangle does not care for tiles: its area is one side times the other, $15\cdot13=195$. In this way one adds twelve numbers with one multiplication.

Now comes the best part. The sides need not be cut into the bags themselves. Alice took for each bag $d$ the answer of the third counter, $\varphi(d)$. For 1, 2, 4, 8 these are 1, 1, 2, 4, and for 1, 3, 9 they are 1, 2, 6. The tile of the divisor $d$ has the area $\varphi(d)$, since the third counter allows the cut. And the sides had the lengths 8 and 9.

![Figure 7. The same twelve divisors. The sides are now cut into the values of φ, and the whole rectangle has the area 72.](figs/07-en.svg)

The strangers of all the divisors of 72, added up, made 72. This is no accident of one number. The bags of 8 bring $1+(2-1)+(4-2)+(8-4)$, and each piece takes away what the piece before had put down, until only 8 is left. The same happens for each prime power, and the rectangle does the rest. So for every number $n$ the values $\varphi(d)$ of all its divisors add up to $n$.

There is a rule behind both rectangles. Take any multiplicative counter $f$, and ask for the sum of $f(d)$ over all divisors $d$ of $n$. This is a new question, and so a new counter. It is multiplicative again, because the tiles of $m\cdot n$ always form a rectangle, with the bags of $m$ on one side and those of $n$ on the other.

## Who allows the cut?

| Counter | A cut between strangers | A cut between any two |
|---|---|---|
| $\tau$, $\sigma$, $\varphi$, $\mu$ | multiply | goes wrong |
| $\lambda$ and the three small windows | multiply | multiply |
| $\omega$, kinds of primes | add | goes wrong |
| $\Omega$, all blocks | add | add |
| $\Lambda$, one kind only | goes wrong | goes wrong |

The two bells do something of their own. If two suitcases without a common prime are tipped together, the bells ring first for one and then for the other. Such counts are added. And $\Lambda$ is of no use for cutting at all: it hears 2, and it hears 3, but for 6 it says $0$. So look at the question first, and bring the scissors afterwards.

So the queue moved. The registrar's clerks now kept a list of the prime powers on the desk.

| Prime power | Its bags | $\tau$ | $\sigma$ | $\varphi$ |
|---:|---|---:|---:|---:|
| 4 | 1, 2, 4 | 3 | 7 | 2 |
| 8 | 1, 2, 4, 8 | 4 | 15 | 4 |
| 9 | 1, 3, 9 | 3 | 13 | 6 |
| 5 | 1, 5 | 2 | 6 | 4 |
| 7 | 1, 7 | 2 | 8 | 6 |

Any other visitor is a row of multiplications from this list. When 360 came again, one of the clerks had 72 in the book already, with the sum 195, and 5 with the sum 6. He wrote 1170 without opening anything. A computer that needs the answers for all numbers up to a million does it like this: it takes each number apart into a smaller one that it has met before and one prime.

But there is one visitor against whom scissors do not help. The number 8633 stood at the counter for a long time, and no one could see where to cut. It is $89\cdot97$. Whoever knows this has the answers in a moment, and whoever does not know it has to search. With two primes of several hundred digits, the search would last longer than the office. Secret messages are protected in this way.

## The road so far

![Figure 8. The rule grows from a cut in 12 to a rule for all numbers.](figs/08-en.svg)

At five o'clock the number 2520 came to the counter, with wet socks. It was cut into 8, 9, 5 and 7 and was served in one minute. The duck went home on foot. Oliver was allowed to hang his scissors on a nail in the office, and next to the nail there is a card:

::: {.verse}
**How to Use These Scissors**

| Never cut between two brothers:
| Leave the 2s beside the others.
| Snip where kind from kind is parted,
| And you'll finish what you started.
| Ask each part, and multiply:
| Every bag will pass you by
| Once, not twice, and in its place,
| Like a tile that knows its space.
| But for bells you add instead.
| Hang us up, and go to bed.
:::

The last visitor of that day was 28. It was cut into 4 and 7, and the second counter wrote $7\cdot8=56$. The clerk looked at the number, then at the visitor, then at the number again. For 56 is exactly twice 28. One of the divisors of 28 is 28 itself, and so all the others together, $1+2+4+7+14$, must make 28 as well. Can a number be its own sum?

## The mathematical secret

> **Definition.** An arithmetic function $f$ is **multiplicative** if $f(1)=1$ and $f(mn)=f(m)f(n)$ whenever $\gcd(m,n)=1$. It is **completely multiplicative** if $f(1)=1$ and this holds for all $m$ and $n$.
>
> **Prime powers are enough.** If $n=p_1^{a_1}\cdots p_r^{a_r}$ with different primes, then $f(n)=f(p_1^{a_1})\cdots f(p_r^{a_r})$.
>
> **Divisors of a product.** If $\gcd(m,n)=1$, each divisor of $mn$ is $d_1d_2$ with $d_1\mid m$ and $d_2\mid n$ in exactly one way.
>
> **Sums stay multiplicative.** If $f$ is multiplicative, so is $F(n)=\displaystyle\sum_{d\mid n}f(d)$.
>
> **Values.** $\tau(p^a)=a+1$, $\ \sigma(p^a)=\dfrac{p^{a+1}-1}{p-1}$, $\ \varphi(p^a)=p^a-p^{a-1}$ for $a\ge1$.
>
> **Sum of the strangers.** $\displaystyle\sum_{d\mid n}\varphi(d)=n$.

How to read the signs: $\gcd(m,n)$ is the greatest common divisor, and $\gcd(m,n)=1$ says that $m$ and $n$ are strangers. The prime power $p^a$ is a suitcase with $a$ blocks $p$. The large letter $F$ is the new counter, which adds the answers of the old counter $f$ over all divisors $d$ of $n$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Multiplicative | One bag from each desk | Get a large answer from small ones |
| Coprime parts | The 2 that came from two desks | Know where the cut is allowed |
| Prime powers | A case with one kind of block | The only answers one must work out |
| Sum of a row | The row and its double | Add $1+p+\cdots+p^a$ at once |
| Sums over divisors | A rectangle of tiles | Make new multiplicative counters |
| $\sum\varphi(d)=n$ | The sides 8 and 9 | Check a list of strangers |

## Think about it

1. Find the number of divisors, the sum of the divisors and the number of strangers of $200=8\cdot25$ from two light suitcases.
2. Oliver cuts $36=6\cdot6$ and says that 36 has $4\cdot4=16$ divisors. What is the correct cut, and which answer does it give?
3. A new clerk writes for each visitor the number $2$ multiplied by itself as many times as there are kinds of primes, so 1 gets 1, 12 gets 4 and 30 gets 8. May this visitor be cut between strangers? May one cut everywhere?

::: {.answers}
**Answers.** 1. For 8 the answers are 4, 15 and 4. For 25 they are 3, $1+5+25=31$ and $25-5=20$. So 200 has 12 divisors, their sum is $15\cdot31=465$, and it has 80 strangers. 2. $36=4\cdot9$, and $3\cdot3=9$ divisors. In the cut $6\cdot6$ both desks have a 2 and a 3. 3. Between strangers yes: the kinds are added, and so the 2s are multiplied. Not everywhere: 4 has only one kind and gets 2, but $2\cdot2$ would give 4.
:::

## History notes

**A cube and its smaller divisors.** On 3 January 1657 Pierre de Fermat set a problem for other mathematicians. Find a cube which becomes a square when all its smaller divisors are added to it. His example was $7^3=343$: the sum $1+7+49+343$ is $400=20^2$. John Wallis first answered that the number 1 does it. Frenicle was astonished that experienced people could offer him 1 as a solution, and for the third time. Then Wallis set to work. He wrote down the sum of the divisors for the cube of each prime below 100 and searched for products that are squares. He could do this because the sum of the divisors allows the cut between strangers.

*Source: L. E. Dickson, "History of the Theory of Numbers", volume 1, 1919, chapter II, pages 54 and 55.*
