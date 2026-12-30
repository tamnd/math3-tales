---
title: The Land of Only Nought and One
form: 2
quote: "Second hat free of charge. It takes the first one with it."
by: "Offer of the week in the shop of nought and one"
---

The last house on the postman's round belonged to an old lady. The box in her hall had four switches, and it could be in sixteen moods, none of which was "a little".

Alice wrote $1$ for a switch that is on and $0$ for one that is off, and so a mood of the box was a list such as $(1,0,1,1)$. A list of four numbers is a vector, if one is allowed to add such lists and to stretch them. But stretch them by what? Half of on is not anything that a switch can do. Before one can say if the box is a world, one must know which numbers it uses. So far these have always been the real numbers.

## What a number must be able to do

The tales before this one used the stretching numbers in four ways. They were added and multiplied, as in $(a+b)\mathbf v$ and $a(b\mathbf v)$. They were subtracted, to get the opposite of a vector. And they were divided. William divided by $3$ to find the way to the well, and the loudspeakers were split with a half. So the numbers must form a system in which one can add, subtract, multiply and divide by anything but $0$, with the usual rules of arithmetic, and the result must always be in the system again. Such a system is called a **field**.

The fractions are a field, and so are the real numbers. The whole numbers are not. In the country of the whole numbers two children cannot share one cake, for there is no whole number that gives $1$ when it is doubled. The one child gets the cake and the other one gets an explanation.

![Figure 1. One cake and two children. With fractions each gets a half. With whole numbers there is no such number.](figs/01-en.svg)

How small can a field be? It needs $0$ and $1$, and the two must be different. Try to get by with these two. Most sums are settled, for $0$ changes nothing when it is added, and $1$ changes nothing when it multiplies. One question is left. What is $1+1$? It must be $0$ or $1$, because there is nothing else. If $1+1$ were $1$, one could subtract $1$ on both sides and get $1=0$. That was forbidden. So $1+1=0$.

| $a$ | $b$ | $a+b$ | $a\cdot b$ |
|---:|---:|---:|---:|
| $0$ | $0$ | $0$ | $0$ |
| $0$ | $1$ | $1$ | $0$ |
| $1$ | $0$ | $1$ | $0$ |
| $1$ | $1$ | $0$ | $1$ |

This is the field $\mathbb F_2$. Each sum and each product in the table is $0$ or $1$ again. The opposite of $1$ is $1$ itself, since $1+1=0$, and dividing by $1$ changes nothing. The usual rules hold as well, because they hold for even and odd numbers, and $0$ and $1$ add and multiply just as *even* and *odd* do.

It is a strange country for shopping. Buy a shoe in the morning and one more in the afternoon, and you own no shoes. But a switch understands it at once. To add $1$ is to press the switch, and to add $0$ is to leave it alone. Pressing twice is the same as not pressing.

::: {.verse}
**The Shop of Nought and One**

| I bought me a hat, and I bought one more,
|     And I carried them home with care.
| I opened the box by the kitchen door,
|     And there wasn't a feather there.
|
| I went to the shop to complain of the trick.
|     The lady was patient and kind.
| "One click and there's light, and a second such click
|     And there's none. They are hats of that kind."
:::

## The box is a world

Now two settings of the box can be added, place by place, each place with $1+1=0$.

$$(1,0,1,1)+(0,1,1,0)=(1,1,0,1)$$

Read the second list as a hand that presses the second and the third switch. The third was on, so it goes off. All ten laws hold for such lists, for the old reason that they hold in each place by itself. The lists of $n$ noughts and ones are a vector space over $\mathbb F_2$, written $\mathbb F_2^{\,n}$. *Over* names the field from which the stretching numbers come.

![Figure 2. Two settings of the box are added. Where both have a one, there is nought in the sum.](figs/02-en.svg)

This world is not without end. The first switch has two positions, for each of them the second has two, and so on. So $n$ switches have $2^n$ settings.

| Switches | 1 | 2 | 3 | 4 | 8 | 32 |
|---|---:|---:|---:|---:|---:|---:|
| Vectors | 2 | 4 | 8 | 16 | 256 | 4,294,967,296 |

And each vector is its own opposite, because $\mathbf v+\mathbf v=\mathbf 0$. The plane of this country, $\mathbb F_2^{\,2}$, has four points. A line through zero has two, the zero and one more, since one can stretch only by $0$ and by $1$.

![Figure 3. The whole plane over the field with two numbers. It has four points and three lines through 0. The dots only show which two points make a line, for there is nothing between them.](figs/03-en.svg)

The gates are easier here, too. A part must have the zero and all sums. The third gate asks for the multiples, but $0\mathbf v$ is the zero and $1\mathbf v$ is $\mathbf v$, so it has nothing left to ask. From now on we write such lists without brackets and commas, $110$ for $(1,1,0)$, and call them *words*. Take the words of three digits that have an even number of ones, $000$, $110$, $101$ and $011$. The zero is there. Add two of them, and each pair of ones that meet vanishes, two at a time, so the number of ones stays even. The even words are a subspace, and they are the span of $110$ and $101$.

## The telegram with a smudge

The old lady had once worked at a telegraph office, and she knew what this subspace is for. Someone wants to send the word $1011$, and on the way a digit may be smudged, so that a $1$ is read as a $0$ or the other way round. She sent $10111$. The extra digit makes the number of ones even. All words that are sent then lie in the subspace of the even words, and one smudge always leads out of it, because it changes the number of ones by one. If an odd word arrives, something is wrong. This works for one smudge. Two of them lead back into the subspace, and nobody notices.

![Figure 4. The eight words of three digits. The even words are blue, and one smudge is a step along an edge, which always ends at an odd word.](figs/04-en.svg)

Then she knew *that* there was a smudge, but not where. For this she used more digits. The word gets seven places, and the four digits $1,0,1,1$ go to the places $3$, $5$, $6$ and $7$. The places $1$, $2$ and $4$ are for checking. Each of them leads a group. Group $1$ is made of the places $1,3,5,7$, group $2$ of the places $2,3,6,7$, and group $4$ of the places $4,5,6,7$. Each group must have an even number of ones. In group $1$ the places $3,5,7$ have $1,0,1$ already, so place $1$ gets $0$. In group $2$ the places $3,6,7$ have $1,1,1$, so place $2$ gets $1$. In group $4$ the places $5,6,7$ have $0,1,1$, so place $4$ gets $0$. The whole word is $0110011$.

Now let a smudge fall on place $5$, so that $0110111$ arrives. The receiver looks at the groups.

| Group | Looks at the places | Reads | Ones | Answer |
|---|---|---|---|---:|
| 1 | 1, 3, 5, 7 | 0, 1, 1, 1 | odd | $1$ |
| 2 | 2, 3, 6, 7 | 1, 1, 1, 1 | even | $0$ |
| 4 | 4, 5, 6, 7 | 0, 1, 1, 1 | odd | $1$ |

Add the names of the groups that are odd, $1+4=5$, now with the ordinary plus. The smudge is on place $5$. Alice put her thumb on each of the seven places in turn, and the groups named it each time. They were made for this. Each place from $1$ to $7$ is a sum of some of the numbers $1$, $2$ and $4$ in one way only, and it sits in exactly those groups. A smudge on place $5=1+4$ upsets group $1$ and group $4$ and no other. And whoever knows the wrong place can repair it, for there is only one other digit.

Then Alice used both thumbs, on the places $5$ and $6$. Group $4$ was upset twice and looked even, the groups $1$ and $2$ were odd, and the receiver would have repaired place $3$, which had been right. So the rule may be trusted only when at most one digit is wrong.

![Figure 5. The seven places and the three groups. The smudge on place 5 lies in the groups 1 and 4.](figs/05-en.svg)

We have met this before. Three checks are three equations with zero on the right side, and they make a machine with seven slots and three outlets.

$$H=\begin{pmatrix}1&0&1&0&1&0&1\\0&1&1&0&0&1&1\\0&0&0&1&1&1&1\end{pmatrix}$$

Each row has ones at the places of one group. The good words are the null space of $H$, this time over $\mathbb F_2$, and the answers $1,0,1$ are what $H$ gives for the word with the smudge.

## What stays behind

Combinations, spans, subspaces, column space and null space need only the four operations. They come along to each field, and so do their proofs. But some things that we are used to do not come along to $\mathbb F_2$. There are no lengths and angles here. If one tried to test a right angle as with ordinary arrows, by multiplying place by place and adding, then $(1,1)$ would give $1+1=0$ and stand at a right angle to itself. There is no "between", because nothing lies between $0$ and $1$. And one must not halve, because $2=1+1=0$. So the splitting of the loudspeakers breaks down. Here $-d=d$, and each opposite pair $(d,-d)$ is a pair $(d,d)$ of two equal numbers.

![Figure 6. What comes along to the field with two numbers, and what stays at the border.](figs/06-en.svg)

## The road so far

![Figure 7. From a box of switches to a repaired word.](figs/07-en.svg)

So the numbers for stretching need not be the real numbers. They must be a field, and the box in the hall, over its field of two numbers, is a world with sixteen vectors. The postman delivered his last letter, pressed all four switches, pressed them again, and left everything as it had been.

Alice emptied her pockets on the workshop table. A chapter's worth of arrows lay there, and by now she suspected that not all of them were needed. Which arrows can one leave out, and still get everywhere?

## The mathematical secret

> **Definition.** A **field** is a set of numbers with $0\neq1$ in which one can add, subtract, multiply, and divide by each number except $0$, so that the usual rules hold: $a+b=b+a$, $ab=ba$, $(a+b)+c=a+(b+c)$, $(ab)c=a(bc)$, $a(b+c)=ab+ac$, $0+a=a$ and $1a=a$. A **vector space over the field** $F$ is defined by the same ten laws as before, with the numbers for stretching taken from $F$.
>
> **Example.** $\mathbb F_2=\{0,1\}$ with $1+1=0$ is a field, and $\mathbb F_2^{\,n}$ is a vector space over it with $2^n$ vectors. A subset of it is a subspace exactly when it has $\mathbf 0$ in it and the sum of any two of its members.
>
> **Theorem.** Suppose that a word of seven digits that satisfies the three checks of Figure 5 is sent, and suppose that at most one of its digits arrives wrong. If all three answers are $0$, no digit is wrong. Otherwise the sum $1a+2b+4c$, where $a$, $b$, $c$ are the answers of the groups $1$, $2$ and $4$, is the place of the wrong digit.

How to read the signs: the $F$ stands for *field*, the small $2$ under it says how many numbers the field has, and the small $n$ above it says how many places a list has.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Field | Two children and one cake | Know which numbers may stretch vectors |
| $1+1=0$ | A switch that is pressed twice | Calculate with on and off |
| $\mathbb F_2^{\,n}$ | A box with $n$ switches | Treat words made of $0$ and $1$ as vectors |
| Even words | One smudge leads out of the subspace | Notice an error |
| Three groups | The smudge is where the odd groups meet | Find the error and repair it |
| What stays behind | The border with the angles on the far side | Not to use a picture where it does not hold |

## Think about it

1. A clock with four hours has the numbers $0,1,2,3$, and $2+2=0$ on it. Is this system a field?
2. The word $1000110$ arrives in the code with seven places, and at most one digit is wrong. What was sent, and which four digits were meant?
3. Are the words of three digits with an *odd* number of ones a subspace of $\mathbb F_2^{\,3}$?

::: {.answers}
**Answers.** 1. No. One must be able to divide $1$ by $2$, but twice $0,1,2,3$ is $0,2,0,2$ on this clock, and never $1$. 2. Group 1 reads $1,0,1,0$, which is even. Group 2 reads $0,0,1,0$, which is odd. Group 4 reads $0,1,1,0$, which is even. So place $2$ is wrong, and $1100110$ was sent. The smudge has hit a digit for checking, and the four digits in the places $3,5,6,7$ are $0110$. 3. No. The zero is missing, and the sum of two odd words is even.
:::

## History notes

**Nothing to report on Monday.** In 1947 Richard Hamming gave the computers at Bell Labs a problem for the weekend. His colleagues needed the result, but on Monday he found that an error had occurred early in the calculation, and he had nothing to report. The machines added a digit to each block so that the sum of its digits was even, and in this way they noticed errors. If a machine can find out that there is an error, Hamming thought, then it must be able to find out where it is. His paper on codes that detect and correct errors appeared in April 1950. Codes like the one with seven places in this tale are called Hamming codes.

*Source: "Richard Wesley Hamming", MacTutor History of Mathematics Archive, University of St Andrews.*
