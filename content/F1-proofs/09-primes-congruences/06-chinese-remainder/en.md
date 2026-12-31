---
title: The Guards Who Would Not Be Counted
form: 2
quote: "Whoever is missing, step forward!"
by: "The captain of the guards, every evening"
---

One waits until they are hungry, thought the postmistress, and then one counts them at the pot. The guards came on Friday when it was already dark, and she stood in the kitchen door with a ladle in her hand and began.

::: {.verse}
**The Count**

| She raised the spoon and called out one.
|     A guard called thirty-three.
| She started over. From the stairs
|     He called out two with glee.
|
| They sang the numbers up and down
|     And ran from place to place.
| A guard is proud from boot to crown
|     And smiles into your face.
:::

It is an old custom of the troop. An enemy who knows how many guards there are knows too much, and so each of them helps to spoil the count. After the third attempt the ladle was bent. One thing only was certain. On his arrival the captain had asked how many beds there were for the night. In the attic there are 105, from the time when the mail coaches stopped here. "More than we need", the captain had said, and a guard does not lie. So there were fewer than 105.

For the soup this was not enough. Whoever fills too many bowls has nothing for Sunday, and whoever fills too few has a hungry man with a sword in the house.

## What the lantern shows

The guards are proud of one thing more than of their secret, and that is their rows. If somebody calls "By threes!", they stand in rows of three before one can blink. The yard was dark. The lantern beside the door lit up only the last row, the one that is not always full.

By threes, 2 stood in the last row. By fives there were 3. Then the captain had them do it by sevens, because it looks so fine, and there were 2.

![Figure 1. What the lantern shows. How many full rows stand in the dark, nobody knows.](figs/01-en.svg)

| Rows of | In the last row | Possible numbers |
|---:|---:|---|
| 3 | 2 | 2, 5, 8, 11, 14, ... |
| 5 | 3 | 3, 8, 13, 18, 23, ... |
| 7 | 2 | 2, 9, 16, 23, 30, ... |

Oliver had looked only at the first two lines. He found the 8 in both and wanted to put out eight bowls. That was well calculated. Eight guards do leave 2 by threes and 3 by fives. But the yard sounded like more than sixteen boots.

Alice wished to know which other numbers would show the same two last rows. She did what she always does and began with the smallest.

## Fifteen boxes for fifteen numbers

She drew a table. Each line stands for a remainder by threes, and each column for a remainder by fives. That makes $3\cdot5=15$ boxes. Then she wrote each number from 0 on into its box. The 0 leaves 0 and 0, the 1 leaves 1 and 1. The 3 leaves 0 by threes and 3 by fives. So it went on, always one step down and one to the right, and whoever steps out at an edge comes in again at the other side.

![Figure 2. The numbers from 0 to 14, sorted by their two remainders. Each box has got one number.](figs/02-en.svg)

At 14 all the boxes were full. None was empty, and none had two numbers. Is that luck? Suppose that two numbers sit in the same box. They leave the same remainder by threes, so their difference is a multiple of 3 (tale 9.4). They leave the same remainder by fives, so this difference is also a multiple of 5. A number with 3 and 5 in its recipe is a multiple of 15 (tale 9.3). So the difference is 0, or 15, or still more. Two numbers from 0 to 14 cannot be 15 apart. So the difference is 0, and the two are the same number. No box gets two numbers.

The rest goes as with the six letters in the morning. If fifteen numbers sit in fifteen boxes, and never two in one, then no box is empty.

From 15 on the round begins again. So the 8 shares its box with 23, 38, 53, 68, 83 and 98, always 15 further. Those are seven numbers under 105, and all seven show the same two last rows. Which of them stood in the yard?

## The third row decides

There was still the row of sevens. Alice divided the seven numbers by 7.

![Figure 3. Seven numbers fit the first two rows. By sevens each of them leaves something else.](figs/03-en.svg)

Seven numbers, and seven different remainders. The reason is the same. If two of them left the same remainder by sevens, their difference would be a multiple of 3, of 5 and of 7, and so of 105. But two different numbers below 105 are less than 105 apart. Only one of the seven leaves 2. It is 23.

So the postmistress put out 23 bowls. She put them on the long table without a word, and the guards sat down, and no bowl was left and no guard. The captain, who was one of the 23, looked at the bowls for a long time. Nobody had pointed a finger at his men. He asked for the recipe, and by that he meant the soup.

The professor had the name for what had happened. The question is old and comes from China, and so it is called the **Chinese remainder theorem**. If the row lengths have no common divisor but 1, two by two, then the last rows fix the number, as long as it is smaller than their product. And each choice of last rows occurs. The words "smaller than the product" are needed. A troop of 128 would show the same three last rows as 23. Without the word of the captain one could not have been certain.

## The number that is built

Next year the guards will come again, and there may be more or fewer. The postmistress did not wish to write a table with 105 boxes. She asked if one could calculate the number straight from the three last rows.

For this one needs a number that only the threes notice. It must leave 1 by threes and nothing by fives and by sevens. If it is to leave nothing there, it is a multiple of 35. The 35 itself leaves 2 by threes. Twice 35 is 70, and that leaves 1. The number for the fives must be a multiple of $3\cdot7=21$, and 21 itself leaves 1 by fives. The number for the sevens must be a multiple of $3\cdot5=15$, and 15 itself leaves 1 by sevens.

| Number | By threes | By fives | By sevens |
|---:|---:|---:|---:|
| 70 | 1 | 0 | 0 |
| 21 | 0 | 1 | 0 |
| 15 | 0 | 0 | 1 |

Now one can build. By threes 2 are wanted, so one takes the 70 twice. By fives 3 are wanted, so one takes the 21 three times. By sevens 2 are wanted, so one takes the 15 twice. None disturbs the others, for each leaves nothing by the two other row lengths.

$$2\cdot70+3\cdot21+2\cdot15=140+63+30=233.$$

This number shows the right last rows, but it is not below 105. One may take away 105 without any row noticing it, because 105 is a multiple of 3, of 5 and of 7. So 233 becomes 128, and 128 becomes 23.

![Figure 4. The number 233 is made of three parts. Take away 105 twice, and 23 is left.](figs/04-en.svg)

On the kitchen wall there is now a line in chalk: 70, 21, 15, and take away 105.

## By fours and by sixes

Oliver would have liked larger rows, since then the captain has to give fewer orders. By fours and by sixes, and $4\cdot6=24$ boxes. He tried to find a troop with 1 in the last row by fours and 2 by sixes. He found none. There is none. A number that leaves 1 by fours is odd, and a number that leaves 2 by sixes is even.

![Figure 5. Rows of four and of six. Half of the 24 boxes stay empty, and in the others two numbers meet.](figs/05-en.svg)

And there is a second fault. The numbers 1 and 13 leave 1 by fours and 1 by sixes. Their difference is 12, and into 12 go both the 4 and the 6. The step from "4 goes into it and 6 goes into it" to "24 goes into it" is false. The 2 that sits in both had been counted twice. By fours one learns whether the number is odd, and by sixes one learns it again. The 3 and the 5 have no common divisor except 1, and so nothing is asked twice.

## Three small clocks in place of a large one

One can also say it with clocks. A clock with 105 hours is hard to build and hard to read. Whoever has three small clocks with 3, 5 and 7 hours knows as much. Each hour of the large clock is one position of the three small ones, and each position belongs to one hour.

![Figure 6. The hour 23 on the clock with 105 hours is the same as 2, 3 and 2 on the three small ones.](figs/06-en.svg)

This works in both directions. If two numbers stand at the same hour on each of the small clocks, then they stand at the same hour on the large one too. One can look at a large clock by looking at its small ones, one after the other.

## The road so far

![Figure 7. What lies on what. All the others lie on this, that no box gets two numbers. By fours and sixes this fails, so that box stands apart.](figs/07-en.svg)

::: {.verse}
**Three Small Questions**

| By threes, by fives, by sevens stand,
|     And show who's left behind.
| Three little numbers in my hand
|     Are all I need to find
|
| How many guards have come to eat,
|     As long as they are few:
| Below a hundred five there fits
|     One number, never two.
|
| By four and six I do not ask.
|     They ask one question twice:
| Is it an even troop or odd?
|     Once only would suffice.
:::

At sunrise a cart brought an iron box, and 23 men with drawn swords walked around it. The captain opened it before everybody's eyes. In it lay a card that was to be hung on the wall of the post office, so large that one could read it from the street. On it stood the numbers 3233 and 17, and below them the words "Everyone may shut". What can one shut with two numbers?

## The mathematical secret

> **Chinese remainder theorem.** Let $m\ge1$ and $n\ge1$ be integers with $\gcd(m,n)=1$. For all integers $a$ and $b$ there is exactly one $x$ among $0,1,\dots,mn-1$ with
>
> $$x\equiv a\pmod m\quad\text{and}\quad x\equiv b\pmod n.$$
>
> All solutions are the numbers congruent to this $x$ modulo $mn$. With more than two moduli the same holds, if each two of them have greatest common divisor $1$.

The two lines are read together: one and the same $x$ has to satisfy both. The number after "mod" is called the modulus, and the plural is "moduli".

**Never two in one box.** If $x$ and $y$ both solve it, then $m\mid x-y$ and $n\mid x-y$. Since $\gcd(m,n)=1$, also $mn\mid x-y$. Among $0,\dots,mn-1$ this leaves only $x=y$.

**Each box is full.** There are $mn$ numbers and $mn$ pairs of remainders, and no pair occurs twice. So each occurs.

**The construction.** First $m=3$ and $n=5$. Here $2\cdot5-3\cdot3=1$, that is, $10-9=1$. The number $10$ is a multiple of $5$ and leaves $1$ by threes. The number $-9$ is a multiple of $3$ and leaves $1$ by fives. In its place one may take $6$, which is $15$ more. If the last rows are $2$ and $3$, one builds $2\cdot10+3\cdot6=38$, and $38-30=8$. In general Bézout's identity (Chapter 8) gives integers $u$ and $v$ with $um+vn=1$. The number $vn$ leaves $1$ modulo $m$ and $0$ modulo $n$. The number $um$ leaves $0$ modulo $m$ and $1$ modulo $n$. So $x=a\cdot vn+b\cdot um$ is a solution.

**Hours with an inverse.** A number has no common divisor with $mn$ except $1$ exactly when this holds for $m$ and for $n$. Take the table with $m$ lines and $n$ columns. The line of the box must be one of the $\varphi(m)$ lines whose number has no common divisor with $m$ except $1$. The column must be one of the $\varphi(n)$ columns of the same kind for $n$. That makes $\varphi(m)\cdot\varphi(n)$ boxes, and so $\varphi(mn)=\varphi(m)\cdot\varphi(n)$ for $\gcd(m,n)=1$. For two different primes $p$ and $q$ this gives $\varphi(pq)=(p-1)(q-1)$.

**A warning.** If $\gcd(m,n)>1$, there may be no solution, as for $x\equiv1\pmod4$ and $x\equiv2\pmod6$. If there is one, it is fixed only modulo the least common multiple of $m$ and $n$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Remainders fix a number | The last rows in the light of the lantern | Count without counting |
| Never two in one box | 15 numbers in 15 boxes | The reason why there is exactly one |
| Numbers that only one row notices | 70, 21 and 15 on the kitchen wall | Build the solution |
| Common divisors spoil it | The empty boxes by fours and sixes | See when the theorem may be used |
| Small clocks in place of a large one | 2, 3, 2 in place of 23 | Break a hard question into easier ones |

## Think about it

1. A troop with fewer than 20 guards leaves 1 by fours and 2 by fives. How large is it?
2. An egg seller has a basket. If she takes the eggs out by twos, by threes, by fours, by fives or by sixes, one is always left over. By sevens none is left. What is the smallest number of eggs she can have?
3. In the table with the numbers from 0 to 14, which numbers have an inverse on the clock with 15 hours? Where do they stand in the table?

::: {.answers}
**Answers.** 1. By fives 2 are left for 2, 7, 12 and 17. Of these only 17 leaves 1 by fours. 2. If one egg is taken away, the number is a multiple of 2, 3, 4, 5 and 6, so of 60. We look among 1, 61, 121, 181, 241, 301 for a multiple of 7. The first is $301=43\cdot7$. 3. Those that have neither 3 nor 5 as a divisor, namely 1, 2, 4, 7, 8, 11, 13 and 14. They fill all the boxes that lie neither in the line 0 nor in the column 0. That makes $2\cdot4=8$ boxes.
:::

## History notes

**The question in an old book.** In China a book was written about 1600 years ago by a man named Sun Zi. Nothing is known about him except his text. In Problem 26 of its third chapter there are some things, and one does not know how many. By threes 2 are left, by fives 3, by sevens 2. Sun Zi gives the answer 23, and he gives the rule with 70, 21 and 15. If the sum is 106 or more, he says, take away 105. It is the line on the kitchen wall.

*Source: J. J. O'Connor and E. F. Robertson, "Sun Zi", MacTutor History of Mathematics Archive.*
