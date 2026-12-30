---
title: Two Small Dials, One Large One
form: 2
quote: "He asked me what day it was, and I gave him a two and a three. I believe he had hoped for breakfast."
by: "Professor Abel, in his travelling coat"
---

Oliver woke up hungry and did not know for how long he had slept. He had lain down on the morning of day $8$, after a night with a drum, only for an hour or so. Now the light was wrong, his shoes had been moved, and there was a cobweb between them. He went down to the kitchen. In front of the door stood Professor Abel with a suitcase and looked up at the wall.

In this tower the days are counted from the last feast, which was on day $0$. No one writes the count down, because two bells keep it. Under the first bell is a small dial with $3$ places, numbered $0$, $1$, $2$. Under the second is one with $4$ places, from $0$ to $3$. Each night at twelve both hands move on by one place, and after the last place comes $0$ again.

Now the first hand stood on $2$ and the second on $3$. "I have to leave on day twelve," said the professor. "How many days do I still have?" Day twelve was still to come, because the coach had not been there yet. But can two such small dials know the number of a day?

## Four days, three days, one day

Alice came up from the garden and took one dial at a time. If the first hand is on $2$, it is day $2$, $5$, $8$ or $11$. If the second hand is on $3$, it is day $3$, $7$ or $11$. Only day $11$ is in both lists. So there was one more day, and the professor put his suitcase down. Oliver counted on his fingers how many suppers there had been since day $8$.

![Figure 1. The two dials above the kitchen door, and the days that each of them allows. Only day 11 is allowed by both.](figs/01-en.svg)

In the signs of the first tale, they had looked for an $x$ with

$$x\equiv2\pmod3,\qquad x\equiv3\pmod4$$

That there was a day in both lists could have been good luck. Alice drew a table with three rows for the first dial and four columns for the second, and wrote each day into its cell.

| First dial | second on 0 | second on 1 | second on 2 | second on 3 |
|---|---:|---:|---:|---:|
| on 0 | 0 | 9 | 6 | 3 |
| on 1 | 4 | 1 | 10 | 7 |
| on 2 | 8 | 5 | 2 | 11 |

![Figure 2. The walk of the days through the table. Each day goes one cell down and one cell to the right. A dark arrow leaves the table, and the walk comes in again on the opposite side.](figs/02-en.svg)

Each cell got exactly one day. The reason is short. Suppose that two days stand in the same cell. Then the first hand has made whole rounds between them, so their distance is $3\cdot k$. The second hand has made whole rounds too, so $4$ divides $3\cdot k$. Now $3$ and $4$ have no common divisor except $1$. By the rule of the first return from the first tale, $4$ then divides $k$, and so the distance is a multiple of $12$. But among the days $0$ to $11$ no two are $12$ apart. So twelve days need twelve different cells, and there are exactly twelve.

This is the **Chinese remainder theorem**. If $m$ and $n$ have no common divisor except $1$, two dials with $m$ and $n$ places know as much as one dial with $m\cdot n$ places.

::: {.verse}
**What Two Can Tell**

| One hand is round when three are gone,
|     The other needs one more.
| Ask one alone: it just goes on
|     And cannot tell the score.
|
| But ask them both, and ask them well,
|     And write down what they show:
| Of twelve long days the two can tell
|     The one you want to know.
:::

## Two helpers

Lists are good at $3$ and $4$. With larger dials they get long, and one would like to calculate the day. Alice noticed day $4$, on which the dials show $1$ and $0$, and day $9$, on which they show $0$ and $1$. These two are enough for all the others.

Take day $4$ twice. The first dial then shows $2\cdot1=2$, and the second $2\cdot0=0$. Take day $9$ three times. That gives $0$ on the first dial and $3$ on the second. Added up, the dials show $2$ and $3$, and this is what was on the wall. And the day is $2\cdot4+3\cdot9=35$. It is a little late, but $35$ is $11$ and two rounds of twelve.

![Figure 3. The helpers of the dials 3 and 4. Day 4 moves only the first hand from zero, and day 9 moves only the second. Two of the one and three of the other show 2 and 3.](figs/03-en.svg)

This works because adding goes dial by dial. Whoever goes on by four days and then by nine days has moved each hand by the sum of the places. And helpers can always be found. The first one has to be a multiple of $4$ so that the second hand is on $0$. Among the numbers $4,8,12$ one looks for the one that leaves $1$ at three places. It must exist, because $4$ is a unit modulo $3$: some multiple of it comes to $1$.

## The dials in the corridor

"Upstairs there is another pair," said Oliver. "They have $4$ and $6$ places." They all went up, and the dials showed $1$ and $2$. Alice was already ruling a table.

"Don't," said Oliver, with a bun in his mouth. "One of them has stopped."

He was right, and he had not calculated anything. After an odd number of days a hand that began at $0$ stands on an odd place, if its dial has an even number of places. Both dials do. So on each day the two places are both even or both odd. A $1$ beside a $2$ can never happen while both bells are going.

![Figure 4. Dials with 4 and 6 places. Only twelve of the twenty-four cells are ever visited. The cell of 1 and 2 stays empty, and day 11 is in the cell of 3 and 5.](figs/04-en.svg)

The numbers $4$ and $6$ share the divisor $2$. After $12$ days both hands are back on $0$, since $12$ is a multiple of both, and the walk begins again although half of the cells are empty. The smallest number above $0$ that is a multiple of both is called their **least common multiple**.

With other dials the shared divisor may be $3$, as at $6$ and $9$ places. Then the two hands always leave the same remainder at three. The places $1$ and $4$ *agree* on the divisor $3$, because both leave $1$. The places $1$ and $5$ do not, and no day shows them.

If the places do agree, there is exactly one day in each round of the least common multiple. One can count it in the corridor. Two days in the same cell are at least $12$ apart, so twelve days need twelve cells. Exactly half of the $24$ cells have places that agree, and that is twelve. So each of these is used, and none twice. For the places $3$ and $5$ it is day $11$.

## The guest book

The professor wanted to know something else. He had been in this tower once before, and he found his name in the old guest book. In those days there had still been four bells, with $3$, $4$, $5$ and $7$ places, and beside each name stood four small numbers. Beside his stood $2,1,0,6$.

No two of the numbers $3,4,5,7$ share a divisor except $1$. So the four dials together count $3\cdot4\cdot5\cdot7=420$ days, and each dial has its helper. For the first one Alice took the product of the other three, $4\cdot5\cdot7=140$. That leaves $2$ at three places, so she doubled it, and $280$ leaves $1$. For the second, $3\cdot5\cdot7=105$ leaves $1$ at once. For the third, $3\cdot4\cdot7=84$ leaves $4$ at five places, and four times that, $336$, leaves $1$. For the last, $3\cdot4\cdot5=60$ leaves $4$ at seven places, and twice that, $120$, leaves $1$.

| Dial | 3 | 4 | 5 | 7 |
|---|---:|---:|---:|---:|
| Helper | 280 | 105 | 336 | 120 |
| Place in the book | 2 | 1 | 0 | 6 |
| Contribution | 560 | 105 | 0 | 720 |

![Figure 5. The four dials of the guest book. Together they repeat only after 420 days.](figs/05-en.svg)

The sum is $1385=3\cdot420+125$. He had been there on day $125$ of the old count. "Or on day $545$," he said, and that was right too. After $420$ days all four hands are where they were, and the book cannot tell the one from the other. "I remember a plum cake. That does not help, I suppose."

This is how computers sometimes do sums with very large whole numbers. They keep only the remainders at several small primes, calculate at each prime alone, and put the answer together at the end. If one knows that the answer is smaller than the product of these primes, only one number fits.

## The line under his name

Under his name the professor had once begun a line in small letters: *which numbers undo themselves at 15?* After it stood $1$ and $14$, and then a blot. "The coach had come," he said.

Such a number has $x\cdot x\equiv1$. Alice looked at the two dials with $3$ and $5$ places and saw that multiplying also goes dial by dial. The places of a product depend only on the places of the factors, and that was the corner of the dumplings in the first tale. So a question about $15$ falls into a question about $3$ and one about $5$.

At three places $x^2\equiv1$ is true for $1$ and $2$. At five places it is true for $1$ and $4$. Each of the two can be put together with each of the two, and this gives four cells. The professor took his pencil and wrote $4$ and $11$ over the blot.

![Figure 6. The numbers 0 to 14 in the table of 3 and 5. The eight units are coloured. The four with a ring have the square 1.](figs/06-en.svg)

The units can be counted in the same way. What undoes a number at $15$ undoes it on both dials, because the product then shows $1$ and $1$. And if each place has its own number that undoes it, the table joins these two to one number, which does it at $15$. So one has to count the pairs of places that can be undone. There are $2$ good places at three and $4$ at five, so there are $2\cdot4=8$ units. With $\varphi(n)$ for the number of units, $\varphi(mn)=\varphi(m)\varphi(n)$ if $m$ and $n$ have no common divisor except $1$. Without this condition it goes wrong: $\varphi(8)=4$, but $\varphi(2)\varphi(4)=1\cdot2=2$.

## The road so far

![Figure 7. From two dials to everything dial by dial.](figs/07-en.svg)

It was the evening of day $11$. The professor could stay to supper, and Oliver ate for the eighth, the ninth and the tenth as well.

::: {.verse}
**Only for an Hour**

| He lay down on the eighth, he said,
|     To rest an hour or so.
| Three suppers passed him in his bed
|     And no one let him know.
|
| But two small hands went on at night,
|     One place and then one more,
| And had the whole of it in sight
|     Above the kitchen door.
:::

One thing went on troubling Alice while they ate. At school a question with $x^2$ has two answers, or one, or none. At $15$ she had found four of them, $1$, $4$, $11$ and $14$, and each was right. Is there any rule for how many answers a question may have?

## The mathematical secret

> **Chinese remainder theorem.** Let $\gcd(m,n)=1$. For all $a$ and $b$ the system $x\equiv a\pmod m$, $x\equiv b\pmod n$ has exactly one answer modulo $mn$.
>
> **Helpers.** If $e\equiv1\pmod m$, $e\equiv0\pmod n$ and $f\equiv0\pmod m$, $f\equiv1\pmod n$, then $x\equiv ae+bf\pmod{mn}$.
>
> **More dials.** The same is true for several moduli if no two of them have a common divisor greater than $1$.
>
> **Common divisor.** Let $d=\gcd(m,n)$. The system has an answer exactly when $a\equiv b\pmod d$. The answer is then one class modulo the least common multiple of $m$ and $n$.
>
> **Dial by dial.** Let $\gcd(m,n)=1$. The map $x\mapsto(x\bmod m,\ x\bmod n)$ keeps sums, products and units. So $\varphi(mn)=\varphi(m)\varphi(n)$. If $N(k)$ is the number of answers of an equation such as $x^2\equiv1$ modulo $k$, then $N(mn)=N(m)N(n)$.

How to read the signs: $x\bmod m$ is the remainder of $x$ after division by $m$. The arrow $\mapsto$ is said "goes to", and the pair after it is the cell of the table. A map that takes each member of one set to a different member of another, so that none is left out, is called a *bijection*. Because this one also keeps sums and products, the two sides are the same ring in two forms of writing.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Chinese remainder theorem | Twelve days in twelve cells | Join two remainders to one number |
| Helpers | Day 4 and day 9 | Calculate the answer instead of searching |
| Dials with a common divisor | The 1 beside the 2 in the corridor | See that a clock has stopped |
| Least common multiple | Day 125 or day 545 | Know after how long everything repeats |
| Dial by dial | The table of 3 and 5 | Cut a question about 15 into two small ones |

## Think about it

1. Two dials have $4$ and $5$ places and show $3$ and $2$. Find the day below $20$, first with lists and then with the helpers $5$ and $16$.
2. A lamp has two dials with $6$ and $10$ places. Can they show $1$ and $4$? Can they show $1$ and $3$, and on which days?
3. How many $x$ from $0$ to $20$ have $x^2\equiv1\pmod{21}$? Find them.

::: {.answers}
**Answers.** 1. The lists are $3,7,11,15,19$ and $2,7,12,17$, so it is day $7$. With the helpers, $3\cdot5+2\cdot16=47=2\cdot20+7$. 2. The numbers $6$ and $10$ share the divisor $2$, so both places must be even or both odd. $1$ and $4$ never happen. $1$ and $3$ happen on day $13$, and again each $30$ days, because $30$ is the least common multiple. 3. At three places the answers are $1$ and $2$, at seven places they are $1$ and $6$. That makes four: $1$, $8$, $13$ and $20$.
:::

## History notes

**An unknown number of things.** The oldest question of this kind that we know is Problem 26 in the third chapter of a book by the Chinese author Sun Zi. Some objects are counted in threes, and $2$ are left over. In fives $3$ are left over, and in sevens $2$. How many are there? The answer in the book is $23$, and it gives the rule as well: take $70$, $21$ and $15$ for each one that is left over, add, and take away multiples of $105$. These three numbers are the helpers for $3$, $5$ and $7$. Of Sun Zi himself nothing is known, and historians do not agree in which century he lived.

*Source: J. J. O'Connor and E. F. Robertson, "Sun Zi", MacTutor History of Mathematics Archive.*

**From the calendar makers.** In 1247 Qin Jiushao gave a method for any number of dials, and also for dials whose numbers share a divisor. He wrote his book in the time of mourning for his mother. Somebody who knew him called him as violent as a tiger or a wolf. All the same he did not say that the method was his own. He had learned it, he wrote, from the experts for the calendar at the Board of Astronomy in Hangzhou, and he added that they used the rule without understanding it. So here too somebody had wanted to count days.

*Source: J. J. O'Connor and E. F. Robertson, "Qin Jiushao", MacTutor History of Mathematics Archive.*
