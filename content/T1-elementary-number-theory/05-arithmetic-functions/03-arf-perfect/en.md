---
title: The Numbers That Are Their Own Sum
form: 2
quote: "I have been polished every morning since the office was opened. I should like to be leaned on, at least once."
by: "A window at the end of the corridor"
---

At the end of the corridor there is a window that has never been used, and it is the cleanest window in the office. The registrar polishes it herself, every morning, with a soft cloth. A small plate on the glass says: ODD AND PERFECT.

Alice asked who comes to this window. Nobody, whispered the registrar. Nobody had come yesterday either. But one could not know, and it would be most embarrassing if somebody came and the glass was dusty.

![Figure 1. The window at the end of the corridor. The plate says for whom it is kept.](figs/01-en.svg)

The two friends had come because of the number 28. All its smaller divisors together had made 28 again, and Alice wanted to know who else can do this.

## A pair of scales

The clerk at the second counter lent them a pair of scales. The visitor sits down in the left pan. Into the right pan go all its **smaller divisors**, that is, all its divisors except the number itself. Then one looks.

![Figure 2. Three visitors on the scales. On the left the number, on the right its smaller divisors.](figs/02-en.svg)

| Visitor | Smaller divisors | Together | Name |
|---:|---|---:|---|
| 11 | 1 | 1 | deficient |
| 10 | 1, 2, 5 | 8 | deficient |
| 12 | 1, 2, 3, 4, 6 | 16 | abundant |
| 6 | 1, 2, 3 | 6 | **perfect** |
| 28 | 1, 2, 4, 7, 14 | 28 | **perfect** |

If the right pan is lighter, the number is **deficient**. If it is heavier, the number is **abundant**. If the scales stand level, it is a **perfect number**. In the language of the second counter, which adds up all divisors and the number itself as well, a number $n$ is perfect if $\sigma(n)=2n$.

The word was chosen a long time ago by people who were easily moved. It does not mean that 6 is better than 7, or has better manners. It means only that the scales are level.

## Four names on the wall

By the evening Oliver had weighed a great many numbers. A computer in the corner had weighed all the others up to ten thousand, and exactly four of them were perfect: 6, 28, 496 and 8128. He wrote them on the wall, one below the other, stepped back, and saw a law.

The first has one digit, the second two, the third three, the fourth four. And at the end they have 6, 8, 6, 8, like a pair of feet that walk. So the fifth perfect number has five digits and ends in 6. Oliver did not wait for it to come. He made a chair for it.

::: {.verse}
**The Chair for Number Five**

| He made a chair for Number Five
|     With room for digits five,
| And wrote: "We hope that you'll arrive
|     In time for tea, alive."
|
| "The first had one, the second two,
|     The third and fourth kept score.
| So five it is. It must be true!"
|     He listened at the door.
|
| It came at last. The hour was late.
|     It wiped its muddy shoes.
| It had not five of them, but eight,
|     And brought him dreadful news:
|
| "My cousin has not six, but ten,
|     And ends like me," it said.
| So Oliver sat down just then
|     On his own chair instead.
:::

| Place in the list | Perfect number | Digits | Last digit |
|---:|---:|---:|---:|
| 1 to 4 | 6, 28, 496, 8128 | 1, 2, 3, 4 | 6, 8, 6, 8 |
| 5 | 33,550,336 | 8, not 5 | 6 |
| 6 | 8,589,869,056 | 10, not 6 | 6, not 8 |

Four cases had agreed, and it meant nothing. A pattern without a reason is only a row of things that have not gone wrong yet. So Alice did what one does in this office when one wants a reason: she looked into the suitcases.

## What is in a perfect suitcase

| Number | Its 2s | The other block |
|---:|---|---|
| 6 | 2 | $3=4-1$ |
| 28 | 2, 2 | $7=8-1$ |
| 496 | 2, 2, 2, 2 | $31=32-1$ |
| 8128 | six of them | $127=128-1$ |

Some 2s, and one single prime. And this prime is always one less than a number of the row 2, 4, 8, 16, 32, ... Why should this make the scales level? Alice laid out the smaller divisors of 28 as wooden bars. The first ones, without the 7, are 1, 2 and 4. Then come the ones with the 7, which are 7 and 14.

![Figure 3. The bars of 28. The first three make 7. Each grey bar holds everything that was laid before it, and the next divisor is just as long.](figs/03-en.svg)

The three small bars together are $1+2+4=7$. From the last tale we know why: such a row is always one less than the next number in it, and the next number would be 8. And now the 7 comes, which is as long as everything so far. Together they make 14. Now the 14 comes, again as long as everything so far, and together they make 28. Each new divisor doubles what is there, and the last doubling ends at the visitor itself.

With 496 it is the same: $1+2+4+8+16=31$, then 31 comes, and then it goes 62, 124, 248, 496. The other prime must have exactly the size of the small bars together. This is what "one less" is good for. If the small bars are $1,2,4,\ldots,2^{k-1}$, which are $k$ bars, they make $2^k-1$. If $2^k-1$ is a prime, then

$$2^{k-1}\cdot(2^k-1)\quad\text{is perfect.}$$

## Where the chain breaks

Between 7 and 31 one step has been left out. After $1+2+4$ comes $1+2+4+8=15$, and $8\cdot15=120$. Is 120 not perfect? The chain runs without trouble: 15, 30, 60, 120. Oliver put it on the scales, and the right pan hit the table.

![Figure 4. The smaller divisors of 120. The grey ones already make 120. The orange ones exist only because 15 is not a prime.](figs/04-en.svg)

The bars of the chain were all there. But 15 is $3\cdot5$, so the suitcase can pack more bags: 3, 5, 6, 10 and so on up to 40. They bring another 120, and the right pan is twice as heavy as the left. A prime has no smaller bags except 1. This is the condition that carries everything: the second block must be one that cannot be opened.

So for which $k$ is $2^k-1$ a prime? If $k$ is not a prime, there is no hope. For $k=6$ the row 32, 16, 8, 4, 2, 1 can be cut into groups of two. Each group is 3 times something, and so the whole row is 3 times something. Groups of three would give 7 times something. In general, if $k$ is made of equal groups, then the sum of one group divides the whole.

![Figure 5. Six numbers in groups. Because 6 is 2 · 3 and 3 · 2, the number 63 is divided by 3 and by 7.](figs/05-en.svg)

Oliver had learned from his chair, and he did not say that every prime $k$ is good. That was lucky.

![Figure 6. The numbers k from 2 to 13 and below them 2 multiplied by itself k times, less 1. A tick marks a prime.](figs/06-en.svg)

For 2, 3, 5 and 7 it works, and these are the four names on the wall. For 11 it does not: $2^{11}-1=2047=23\cdot89$. For 13 it works again, and gives the visitor with the eight muddy shoes. Primes of the form $2^k-1$ are called **Mersenne primes**. Each one brings a perfect number with it.

## No other even ones

Now somebody could have a second recipe, and even perfect numbers would sit in other rooms of the house. Leonhard Euler proved that there is none. The reason can be seen with one case. Look for a perfect number with exactly two blocks 2 in its suitcase. It is $4\cdot m$, and $m$ is odd.

The numbers 4 and $m$ are strangers, because $m$ is odd, and the second counter allows a cut between strangers. The divisors 1, 2 and 4 make 7. So the sum of all divisors of $4m$ is $7\cdot\sigma(m)$. If the number is perfect, this must be twice $4m$, which is $8m$. So $7\cdot\sigma(m)=8\cdot m$. The left side can be divided by 7, and 8 cannot. So the 7 is in $m$. Write $m=7c$. Then $\sigma(m)=8c$.

![Figure 7. All bags of m together have the length 8c. The bag 7c and the bag c fill it.](figs/07-en.svg)

Now look at the bags of $m$. One is $m=7c$ itself, and another is $c$. These two alone make $8c$, and that is the whole sum. So there is no third bag. But the bag 1 is always there. Therefore $c$ is 1, and $m$ is 7, and 7 has only the bags 1 and 7. The number is 28, and there is no other with two blocks 2. For any other count of 2s one writes $2^k-1$ in the place of 7, and the same two bags fill the pan. So Euclid's recipe gives all the even ones.

## The clean window

And the odd ones? One could think that odd numbers are too light, since they lack the large divisor $n/2$. For a long way it looks like this. All odd numbers up to 943 are deficient. Then comes $945=3\cdot3\cdot3\cdot5\cdot7$, and its smaller divisors weigh 975. So an odd number can be too light, and it can be too heavy. Whether one can be just right, nobody knows. Up to the year 2026 nobody has found an odd perfect number and nobody has proved that there is none. If there is one, it has more than 2200 digits. The registrar was told this, nodded, and breathed on the glass.

There is a second thing that is not known: do the even perfect numbers ever end? For each Mersenne prime there is one, and at the end of 2026 people know 52 of those. Nobody can say whether there will always be another.

What is it good for? A perfect number has never repaired a roof. But the numbers $2^k-1$ can be tested for being a prime much faster than other numbers of the same length. So the largest prime that anybody knows is one of them, and the search for the next one keeps the computers of thousands of volunteers busy at night. And weighing has led to other finds. The number 220 sat on the scales, and its smaller divisors made 284. Then 284 sat down, and its smaller divisors 1, 2, 4, 71 and 142 made 220.

![Figure 8. Each of the two is the sum of the other one's smaller divisors.](figs/08-en.svg)

Two numbers of this kind are called **amicable**. Not everyone can be one's own sum, but one can be the sum of a friend. The registrar gave them two chairs next to each other, and one of the chairs had been made for five digits, so it was rather wide.

## The road so far

![Figure 9. From the scales to the window that nobody has ever used.](figs/09-en.svg)

In the evening the clerk of the second counter hummed while he put the bars away. It was a song about work, and he sang it under his breath, as was the rule:

::: {.verse}
**The Song of the Scales**

| When the one and the two and the four stand in line,
| Then the seven comes in and says, "This half is mine."
| And the heap is made double, and doubled once more,
| Till the pans hang as still as a key in a door.
|
| But if fifteen walks in with a three up his sleeve
| And a five in his boot, you had better not leave:
| He will scatter small change on the pan by the ton,
| And your balance is over before it's begun.
|
| And the window is clean, and the window is wide,
| And there's nobody, nobody, standing outside.
:::

Then he wrote the last sum on its page, closed the book of the second counter, and carried it to a room behind the scales. Through the crack of the door Alice saw shelves up to the ceiling. The book went into a gap between two others, which were much thinner, and the three of them seemed to belong together. The key turned. Where do the books come from?

## The mathematical secret

> **Definition.** A positive integer $n$ is **perfect** if $\sigma(n)=2n$, **abundant** if $\sigma(n)>2n$, and **deficient** if $\sigma(n)<2n$.
>
> **Theorem (Euclid and Euler).** An even number $n$ is perfect if and only if
>
> $$n=2^{k-1}(2^k-1)\quad\text{and }2^k-1\text{ is a prime.}$$
>
> **Mersenne primes.** If $2^k-1$ is a prime, then $k$ is a prime. The converse is false: $2^{11}-1=23\cdot89$.
>
> **Amicable numbers.** $m\ne n$ are amicable if $\sigma(m)=\sigma(n)=m+n$.
>
> **Open questions (2026).** Is there an odd perfect number? Are there infinitely many Mersenne primes?

How to read the signs: $\sigma(n)$ is the sum of all divisors of $n$ and includes $n$ itself, so $\sigma(n)-n$ is what lies in the right pan. "If and only if" says two things: each number of this form is perfect, and each even perfect number has this form. The converse of a sentence is the sentence with its two parts exchanged. For 220 and 284 both sums are $504=220+284$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Perfect, abundant, deficient | Three pairs of scales | Sort numbers by their divisors |
| Euclid's recipe | A bar as long as all bars before it | Make perfect numbers |
| The prime is needed | The orange bars of 120 | Know when the recipe fails |
| $k$ must be a prime | Six numbers in equal groups | Save useless tests |
| Euler's theorem | Two bags fill the pan | Know that no even one is missing |
| Odd perfect numbers | A clean window | Remember what nobody knows |

## Think about it

1. The numbers 2, 4, 8, 16, 32 are never perfect. How much is missing in the right pan, and why always the same?
2. Weigh 12, 18, 24 and 30. All are multiples of 6 that are larger than 6. Why is each of them too heavy?
3. For $k=9$, find a divisor of $2^9-1=511$ without trying numbers one after the other.

::: {.answers}
**Answers.** 1. Always 1. The smaller divisors of 32 are $1+2+4+8+16=31$, and such a row is one less than the next number. 2. If $n=6c$, then $n/2$, $n/3$ and $n/6$ are smaller divisors of $n$, and $\frac12+\frac13+\frac16=1$, so these three already make $n$. As $c$ is larger than 1, the divisor 1 is a further one, and the pan goes down. 3. 9 is three groups of three, so the sum of one group, $4+2+1=7$, divides 511. And $511=7\cdot73$.
:::

## History notes

**Ten mouths and three lines of teeth.** Around the year 100, Nicomachus of Gerasa wrote a book about numbers. For him, abundant numbers were like an animal with ten mouths or nine lips and three lines of teeth, and deficient ones like an animal with a single eye. The perfect ones stood in the middle, where he found virtue and beauty. He also said, without any proof, that the perfect numbers end in 6 and 8 in turn, and that there is one with each number of digits. He knew four of them. For many centuries people took his word for it. Euclid, about 400 years before him, had written less about the perfect numbers and had proved it.

*Source: MacTutor History of Mathematics, J. J. O'Connor and E. F. Robertson, "Perfect numbers".*

**A prime with 41,024,320 digits.** On 12 October 2024 a computer of the search project GIMPS found that $2^{136279841}-1$ is a prime. The man behind it was Luke Durant. Before this, the largest known primes had been found by ordinary home computers for 28 years. This one was found with graphics processors. With it comes a perfect number of more than 82 million digits, which nobody has put on a pair of scales.

*Sources: Great Internet Mersenne Prime Search, "52nd Known Mersenne Prime Discovered", 21 October 2024, and "List of Known Mersenne Prime Numbers"; P. Ochem, "Odd perfect numbers", LIRMM, for the bound of 2200 digits.*
