---
title: The Tower with a Round Table
form: 2
quote: "I did not take his chair. I arrived at it, and so did he, and mine was the shorter way."
by: "Alice, to a lady who asked why there were two spoons"
---

At the gate of the old tower in the Bell Hills nobody asks for your name. You are given a ticket with a number on it, and at supper the number finds your chair. Alice went straight in and got ticket $6$. Oliver stood aside to look at the hinges, which were handsome, and let everybody go before him. He got ticket $83$.

The dining room is at the bottom of the tower, and it has a round table with seven chairs. The cook, whose name is Domgrun, has painted numbers on their backs. She began with $0$, because a pot is empty before anything is in it, and so the last chair is $6$. The rule hangs on the wall. *Stand behind chair 0. Walk on as many chairs as your ticket says. Sit down.*

Alice walked six chairs and sat down. Oliver walked eighty-three. He came past the soup eleven times, and each time it was a little colder. When he had taken his last step he stood behind chair $6$, and Alice was sitting on it with a spoon in her hand.

Both of them had followed the rule. How can two such different numbers have a right to the same chair? And if a chair knows so little about the number that sits on it, can one still calculate with chairs?

## Eleven rounds do not count

Domgrun cannot see a number without dividing it. She looked at Oliver's ticket and saw $83=11\cdot7+6$. The eleven rounds had each brought him back to the place where they began. Only the six steps at the end took him anywhere. She laid a second spoon beside Alice's.

![Figure 1. The walk of ticket 83. Eleven whole rounds change nothing, and six steps are left over.](figs/01-en.svg)

| Ticket | Whole rounds of 7 | Left over, and so the chair |
|---:|---:|---:|
| 6 | 0 | 6 |
| 13 | 1 | 6 |
| 47 | 6 | 5 |
| 83 | 11 | 6 |
| 84 | 12 | 0 |
| 100 | 14 | 2 |

The number that is left over is called the **remainder**, or in an older word the *residue*. Alice wrote all whole numbers in rows of seven. The guests of one chair then stand one below the other.

![Figure 2. The whole numbers in rows of seven. The marked column has all the numbers that sit on chair 6.](figs/02-en.svg)

There are numbers below zero in her table too. A guest with the ticket $-1$ walks one chair back from chair $0$, and that is chair $6$. All the numbers of one column together are called a **residue class**. With seven chairs there are seven classes, and each whole number is in one of them.

To find out whether two guests share a chair, nobody has to walk. Their numbers lie in one column if they differ by whole rounds, and $83-6=77$ is eleven rounds. One writes $83\equiv6\pmod7$ and says that $83$ and $6$ are **congruent modulo** $7$. The number of chairs, here $7$, is called the **modulus**.

::: {.verse}
**Ticket One Hundred**

| His ticket said one hundred, so
|     He walked the table round.
| For fourteen laps he had to go,
|     And this is what he found:
|
| You pass the salt, you pass the pot,
|     The salt, the pot, the stew.
| However many laps you've got,
|     Your chair is number two.
:::

## Eighty-three guests with forty-seven dumplings each

On the next day there was to be a feast for $83$ guests, with $47$ dumplings for each. Domgrun puts dumplings on dishes of seven. What does not fill a dish belongs by old custom to the cook, and so she wanted to know, a day early, how many would be left over.

Oliver said that one has to know the whole number first. He multiplied and got $3901$, divided it by $7$, and after some time and two corrections he had $557$ dishes and $2$ dumplings. Alice had only looked at the chairs. As a ticket, $83$ would sit on chair $6$ and $47$ on chair $5$, and $6\cdot5=30$. That is four dishes, and $2$ are left over.

She had thrown away nearly everything there is to know about the two numbers, and the answer was the same. Is this allowed, or did she have luck? Lay the dumplings out in $83$ rows of $47$ and cut.

![Figure 3. All the dumplings of the feast. The two large parts fill whole dishes of seven, and only the corner of 6 times 5 can leave something over.](figs/03-en.svg)

The first $77$ rows are eleven times seven rows, so whatever stands in them fills whole dishes. In the last $6$ rows, the first $42$ places are six times seven, and they fill whole dishes too. What remains is the corner, $6$ rows of $5$. And the corner is the product of the two chairs. The cut works in this way for each number of guests, of dumplings and of chairs. So the remainder of a product depends only on the remainders of its factors. With a sum it is even easier, because whole rounds plus whole rounds are whole rounds.

This means that a chair may send anybody from its class to do the work. It does not have to be the remainder.

| Sent from chair 6 | Sent from chair 5 | Sum | Chair of the sum | Product | Chair of the product |
|---:|---:|---:|---:|---:|---:|
| 83 | 47 | 130 | 4 | 3901 | 2 |
| 6 | 5 | 11 | 4 | 30 | 2 |
| −1 | −2 | −3 | 4 | 2 | 2 |

The last line is the shortest. One chair back times two chairs back is $2$, and there is nothing left to divide.

Domgrun uses this at a table with nine chairs when she tests a bill. There $10$ sits on chair $1$, and so $83=8\cdot10+3$ sits where $8\cdot1+3=11$ sits. Since $100=10\cdot10$ and $1000$ are on chair $1$ too, each number shares a chair with the sum of its digits. For $83$ and $47$ the sums are both $11$, which is chair $2$, and their product must be on chair $4$. The digits of $3901$ add up to $13$, and that is chair $4$. The bill has passed. But a wrong bill with $3910$ passes as well. If the chairs differ, the bill is wrong. If they agree, Domgrun still knows nothing for certain.

There is one number that must not be exchanged. Oliver had to find the chair of $2^8$. He knew that $8$ sits on chair $1$, wrote $2^1$, and was ready in no time with chair $2$. But $2^8=256=36\cdot7+4$ sits on chair $4$. The $8$ is an exponent. It says how often the factor $2$ is there, and one $2$ is not as much as eight of them. One may put another factor in place of each $2$, but there must still be eight of them.

## A full table and a table with gaps

Domgrun likes a full table, with one guest on each chair. Mathematicians call seven such numbers a **complete residue system** modulo $7$. The tickets $0$ to $6$ are one. The tickets $-3$ to $3$ are another, and a good one for people who like small numbers.

For dessert there is a second rule on the wall, so that nobody has to talk to the same neighbour all evening: *Multiply your ticket by 3 and find your chair again.* Domgrun puts one pudding before each chair, and she wants to know beforehand whether two guests will fight for one of them. At the large table nobody did. The guest on chair $0$ stayed, the others moved, and the table was full again. In the small room next door, with six chairs, the rule said *by 2*. There three chairs had two guests each, and three puddings had nobody.

![Figure 4. Left: seven chairs, and each ticket times 3. Right: six chairs, and each ticket times 2. The small numbers are the old tickets.](figs/04-en.svg)

What is the difference? Suppose that two guests $a$ and $b$ of the large table met on one chair after the change. Then $3a$ and $3b$ would differ by whole rounds, and $3\cdot(a-b)$ would be a multiple of $7$. When does that happen? Let somebody walk round the table from chair $0$ in strides of three chairs, and call $m$ the number of strides until he is on chair $0$ for the first time. From there everything repeats itself, so he is home after $m$, $2m$, $3m$ strides and so on, and never in between. After $7$ strides he is home for certain, since he has gone $3$ rounds. So $7=m\cdot q$ with a whole number $q$.

The first $m$ strides were some whole number $c$ of rounds: $3m=7c=m\cdot q\cdot c$. Take away the $m$, and $3=q\cdot c$. So $q$ divides $7$ and it divides $3$. These two have no common divisor except $1$. Thus $q=1$ and $m=7$, and only a multiple of $7$ strides leads home. The number $a-b$ is a multiple of $7$, and the two had already been on one chair before. As they were not, nobody meets anybody, and seven guests on seven chairs without a meeting fill the table.

This is worth a name, for it comes back all through the tower. We call it the **rule of the first return**: *if $a$ and $n$ have no common divisor except $1$ and $n$ divides $a\cdot k$, then $n$ divides $k$.* The reason is the walk that we have just seen, with $a$ in place of $3$ and $n$ in place of $7$.

In the small room the walk in strides of two is home after three strides, not after six. Here $q=2$, and $2$ does divide both $2$ and $6$. So the guests $0$ and $3$ meet, and there is trouble about a pudding.

## Two numbers that make nothing

On the first floor there is a table with twelve chairs. Oliver took ticket $3$, multiplied it by $4$, and was back on chair $0$. In all his sums so far, a product had been zero only if one of its factors was zero. Here were two guests, neither of them on chair $0$, and their product was on it.

![Figure 5. Products at seven chairs and at twelve chairs. Each marked cell is a product that sits on chair 0.](figs/05-en.svg)

A number that is not $0$ itself but makes $0$ with another number that is not $0$ is called a **zero divisor**. In the right half of Figure 5 the rows of $2,3,4,6,8,9$ and $10$ have marked cells. These are the numbers that share a divisor greater than $1$ with $12$. The number $8$, for example, has $4$ in common with $12$. In strides of eight chairs one is home after only three strides, since $8\cdot3=24$ is two rounds. In the left half there is no marked cell. At a prime number of chairs, a product is on chair $0$ only if one of the factors is, by the rule of the first return.

This has a consequence for people who like to cross things out. At twelve chairs $3\cdot4$ and $3\cdot8$ are both on chair $0$. Whoever crosses out the $3$ on both sides says that $4$ and $8$ are on one chair, and they are not. Something is still true. If $3b$ and $3c$ share a chair of twelve, then $3(b-c)$ is a multiple of $12$, so $b-c$ is a multiple of $4$. The two guests would share a chair at a table of *four*. At seven chairs one may cross out the $3$ without fear.

## The road so far

![Figure 6. From the ticket to the zero divisors.](figs/06-en.svg)

On the evening of the feast there were $557$ full dishes, and two dumplings stood on the stove. Domgrun ate them standing up. Alice wrote some lines on the back of her ticket.

::: {.verse}
**What the Chair Forgets**

| A chair forgets how far you came,
|     How often you went round.
| Six, thirteen, eighty-three: the same.
|     One chair is all they found.
|
| So send the smallest of the lot
|     To add and multiply.
| It does the work. The large do not,
|     And Alice can say why.
:::

Oliver had stayed at the table with twelve chairs and multiplied his ticket again and again. A step times $5$ brought him to a new chair, and he felt that he could find the way back from there. After a step times $4$ he was not so sure. If a multiplication has carried you off, is there another one that brings you home?

## The mathematical secret

> **Congruence.** For whole numbers $a$, $b$ and $n\ge1$, $a\equiv b\pmod n$ means that $n$ divides $a-b$. This is so exactly when $a$ and $b$ leave the same remainder after division by $n$.
>
> **Residue classes.** All numbers that are congruent to $a$ modulo $n$ form the residue class of $a$. There are $n$ classes. Together they are called $\mathbb Z/n\mathbb Z$.
>
> **Calculating with classes.** If $a\equiv a'$ and $b\equiv b'\pmod n$, then $a+b\equiv a'+b'$ and $ab\equiv a'b'\pmod n$.
>
> **Complete residue system.** This is a set of $n$ numbers with exactly one from each class. If $\gcd(a,n)=1$, then $a\cdot0,a\cdot1,\dots,a\cdot(n-1)$ is one too.
>
> **Rule of the first return.** If $\gcd(a,n)=1$ and $n$ divides $ak$, then $n$ divides $k$. This is often called Euclid's lemma.
>
> **Zero divisors.** A class $a\not\equiv0$ is a zero divisor if $ab\equiv0$ for some $b\not\equiv0$. This is so exactly when $\gcd(a,n)>1$. If $n$ is a prime, there are none.
>
> **Cancelling.** If $ab\equiv ac\pmod n$ and $d=\gcd(a,n)$, then $b\equiv c\pmod{n/d}$. For $n/d$ divides $\frac ad(b-c)$, and $n/d$ and $\frac ad$ have no common divisor left.

How to read the signs: $\equiv$ is said "is congruent to", and $\pmod n$ names the number of chairs. The sign $\not\equiv$ says "not congruent". The number $\gcd(a,n)$ is the greatest common divisor of $a$ and $n$. The sign $\mathbb Z$ stands for all whole numbers, and $/n\mathbb Z$ says that multiples of $n$ do not count. A set in which one can add, subtract and multiply by the usual rules, like $\mathbb Z/n\mathbb Z$, is called a *ring*. The word has nothing to do with the round table.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Residue class | One column, and all of it on one chair | Forget the whole rounds |
| Product of classes | The corner of the dumplings | Calculate with small numbers in place of large ones |
| Free choice of the member | One chair back times two chairs back | Take the easiest number |
| Exponent | Oliver on chair 2, which was wrong | Know what may not be exchanged |
| Complete residue system | A full table after dessert | Name each class exactly once |
| Zero divisor | Two guests who make nothing | See when one may not cancel |

## Think about it

1. Today is Wednesday. Which day of the week will it be in $1000$ days?
2. Ticket $8$ at the table with twelve chairs: which tickets $b$ from $1$ to $11$ give $8b\equiv0\pmod{12}$?
3. Seven guests have the tickets $5,10,15,20,25,30,35$. Is the table with seven chairs full? Is it also full if everybody adds $1$?

::: {.answers}
**Answers.** 1. $1000=142\cdot7+6$, so it is six days after Wednesday, or one day before it: Tuesday. 2. The numbers $8$ and $12$ have $4$ in common, so $8b$ is a whole number of rounds exactly when $3$ divides $b$: the tickets $3$, $6$ and $9$. 3. Yes. These are $5$ times $1$ to $7$, and $5$ and $7$ have no common divisor except $1$. The chairs are $5,3,1,6,4,2,0$. If everybody adds $1$, everybody moves one chair on, and the table stays full.
:::

## History notes

**Where the sign comes from.** In 1801 Carl Friedrich Gauss published his book *Disquisitiones arithmeticae*. It is in Latin. Its first article says that two numbers are congruent with respect to a third one if this third number divides their difference, and it calls the third number the modulus. Each of the two is then a residue of the other. Soon after it he brings in the sign $\equiv$ and shortens "modulo" to "mod.". His first two examples are $-16\equiv9$ (mod. 5) and $-7\equiv15$ (mod. 11). In both of them a number below zero shares a chair with a number above it, as in Alice's column.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (M)", MacTutor History of Mathematics Archive.*

**Twenty seconds for a day.** On 31 March 1887 the journal Nature printed a letter with the title "To Find the Day of the Week for any Given Date". It had a method for doing this in one's head. The writer added: "I am not a rapid computer myself, and as I find my average time for doing any such question is about 20 seconds, I have little doubt that a rapid computer would not need 15." A computer was a person who calculates. The letter was signed by Lewis Carroll, who had also written about an Alice. The days of the week are a table with seven chairs, and whole weeks do not count.

*Source: Lewis Carroll, "To Find the Day of the Week for any Given Date", Nature 35, 31 March 1887, page 517.*
