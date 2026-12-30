---
title: All Twelve
form: 2
quote: "The bell is not loud. You have chosen to stand where it happens."
by: "Quennadom, keeper of the bell on the fourth hill"
---

Oliver held the wheel of seven against a leather bag and turned it. "Whatever is in there, it stops at four," he said. Quennadom reached into the bag and lifted out the cat, who had four paws and was not pleased.

Quennadom kept the bell of the fourth hill. She was an old woman with a scarf round her head, and she thought little of looking and much of listening. Above her hung the twelve ropes of the clock tower, and on each rope was a lock. In the bag, under the cat, lay twelve slips of paper with riddles from many countries, one for each lock. If all the locks were open, the twelve bells could ring at the same time, and nobody on the hills had ever heard that. Alice took out the first slip, and Quennadom shut her eyes. "Read it to me," she said. "First I want to hear what kind it is."

Not one of the slips named a tool. What can one hear in a riddle that does not say how it wants to be solved?

![Figure 1. Under the roof of the tower. The wheel of seven has found out how many paws the cat has, and the cat is out of the bag.](figs/01-en.svg)

## The first rope

*For which $n\ge1$ is $2^n-1$ a multiple of 7? And can $2^n+1$ be one?*

Oliver had the right thing round his neck. On the wheel of 7 he let the powers of 2 run past, one after the other.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $2^n$ | 2 | 4 | 8 | 16 | 32 | 64 |
| Stops at | 2 | 4 | 1 | 2 | 4 | 1 |

After three steps the walk is back at 1, and then it repeats. So $2^n-1$ is a multiple of 7 when $n$ is a multiple of 3, and for no other $n$. For $2^n+1$ the power would have to stop at 6, one place before the full turn. The walk only knows the places 2, 4 and 1. So the second answer is never, and the first lock fell open.

![Figure 2. The powers of 2 on the dial of 7. They go from 2 to 4 to 1 and never step on 6.](figs/02-en.svg)

Oliver kissed the wheel. He took the second slip, on which stood the number 1978, let it run past the seven teeth and announced that it stops at 4. This was true, and the lock did not move. He held the wheel to the third rope, to the door, and to the cat once more.

::: {.verse}
**The Wheel of Seven**

| He held the wheel against the rope,
|     He held it to the door.
| He held it to the cat, with hope,
|     And read the number four.
|
| It was correct. The cat sat down
|     And looked at him a while.
| Who turns a wheel to count four paws
|     Has walked an extra mile.
:::

Why had the wheel fitted the first rope? Quennadom had heard it in two places. The unknown number $n$ stood up in the exponent, and the riddle asked for a multiple. A power is a walk round a dial, so the first thing to ask is when the walk comes back. The 7 itself was written on the slip. This was the **sign** of the riddle: the place where the unknown stands, together with what is asked about it. A sign does not give the solution. It gives the first question.

## A rope with a tail

*The last three digits of $1978^m$ and $1978^n$ are the same, and $1\le m<n$. How small can $m+n$ be?*

The unknowns stand in the exponent again, and the last three digits are a place on a dial with 1,000 numbers. So this too is a walk, and we ask when it comes back. But a thousand places are many. Alice began with one digit. The powers of 1978 end in 8, 4, 2, 6 and then in 8 again, so the fifth ends like the first. For two digits she needed a whole page. The powers end in 78, 84, 52, 56 and so on, and the 78 never returned. The 84 did, after twenty more steps.

| Digits | Steps before the loop | Length of the loop | First pair $m,n$ | $m+n$ |
|---:|---:|---:|---:|---:|
| 1 | 0 | 4 | 1, 5 | 6 |
| 2 | 1 | 20 | 2, 22 | 24 |
| 3 | ? | ? | ? | ? |

The walk has the form of a lasso. It has a tail, on which one steps only once, and a loop, on which one goes round for ever. The guess for three digits is a tail of 2 and a loop of 100. But two lines of a table prove nothing. The reason appears if we subtract the two powers and take out what they share, with $k=n-m$:

$$1978^n-1978^m=1978^m\cdot(1978^k-1)$$

The three last digits are the same if this is a multiple of 1,000, which is $8\cdot125$. So we need three twos and three fives.

The second factor is odd, for it is one less than an even number. All three twos must come from $1978^m$. Since $1978=2\cdot989$ has a single two, $m$ is at least 3. That is the tail.

The first factor has no five, so all three fives must come from $1978^k-1$. On the wheel of 5 the powers of 1978 stop at 3, 4, 2, 1. The first five comes when $k$ is a multiple of 4, and for $k=4$ there is only one. From here on we take $1978^4$ as the base. It is one more than a multiple of 5, just as Karrdom's rule asks. So each five in the exponent adds one five to the depth, and nothing else does. We need two more, so $k$ is a multiple of $4\cdot5\cdot5=100$. That is the loop.

![Figure 3. The lasso of 1978 on the dial of 1,000. The steps 1 and 2 are the tail. Step 103 lands where step 3 was, at 352.](figs/03-en.svg)

So $m=3$ and $n=103$, and the smallest sum is 106. The sign had said how to begin, with the return of the walk. In the middle a second sign came up, a high power of 5, and it asked for the depth. One riddle can need two of our tools, one after the other.

## Three slices

*Which whole numbers have no prime factor in common with any number of the list $2^n+3^n+6^n-1$, with $n=1,2,3,\dots$?*

Here one cannot hear at once where it leads. In such a case one writes down the first few numbers.

| $n$ | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| The number | 10 | 48 | 250 | 1,392 | 8,050 |
| Its primes | 2, 5 | 2, 3 | 2, 5 | 2, 3, 29 | 2, 5, 7, 23 |

2, 3, 5 and 7 are there, and 11 is missing. Oliver wanted to write 11 down as an answer. Alice was not sure whether it was missing or only late. The 7 had come at $n=5$, two less than 7. The 5 stands at $n=1$, but also at $n=3$, two less than 5. So for 11 she tried $n=9$, and there it was: $10{,}097{,}890=11\cdot917{,}990$. It had even come one number earlier, for $n=8$ gives $1{,}686{,}432=11\cdot153{,}312$. So $n=9$ is not the first time, but a time on which one can rely.

What happens at $n=p-2$? Let $p$ be a prime greater than 3. By Fermat's little theorem, $2^{p-1}$ stops at 1 on the dial of $p$, and so do $3^{p-1}$ and $6^{p-1}$. At $p-2$ we are one step earlier. So $2^{p-2}$ stands at the place that gives 1 if it is doubled. On the dial of 7 this is 4, for $2\cdot4=8$. It does the work of a half. In the same way $3^{p-2}$ does the work of a third, on the dial of 7 it is 5, and $6^{p-2}$ does the work of a sixth, there it is 6.

A half, a third and a sixth of a cake are a whole cake. On the dial of 7 we get $4+5+6=15$, two full turns and 1. Take the 1 away, as the list does, and 0 remains.

![Figure 4. A half, a third and a sixth make one cake. On the dial of 7 the slices are 4, 5 and 6, and together they stop at 1.](figs/04-en.svg)

For the other primes we multiply by 6, so that no fraction is left:

$$6\cdot(2^{p-2}+3^{p-2}+6^{p-2}-1)=3\cdot2^{p-1}+2\cdot3^{p-1}+6^{p-1}-6$$

The right side stops at $3+2+1-6=0$. So $p$ divides the left side. It does not divide 6, so it divides the number of the list. Each prime from 5 on comes at $n=p-2$ at the latest, and 2 and 3 are in 48. A number that avoids the whole list can have no prime factor at all. The only such number is 1.

## A square that is one too large

*For which whole numbers $x\ge0$ is $1+2^x+2^{2x+1}$ a square?*

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| The number | 4 | 11 | 37 | 137 | 529 | 2,081 |
| A square? | $2^2$ | no | no | no | $23^2$ | no |

"No wheel," said Oliver, and he said it before he had touched it. There are solutions, so no wheel can forbid them. Quennadom opened one eye.

The sign here is a square that stands next to a product. If the number is $y^2$, we bring the 1 to the other side. A square less one is the product of its two neighbours, and we get

$$(y-1)(y+1)=2^x\cdot(1+2^{x+1})$$

For $x=4$ this is $22\cdot24=16\cdot33$. How are the four twos of the 16 shared out? The neighbours 22 and 24 are both even, and they differ by 2. So one of them has only a single two. The other must have all the rest, and $24=8\cdot3$ has three.

![Figure 5. The neighbours of 23 taken apart. The 22 has one two, and the 24 has the other three.](figs/05-en.svg)

Let us do $x=4$ once more, line by line, as if we did not know the 23.

1. The neighbour with three twos is $8m$ with an odd $m$. Let $y$ be one less, so $y=8m-1$.
2. Then $y^2-1=(8m-1)^2-1=64m^2-16m$, and this must be $16\cdot33$.
3. Divide by 16. This leaves $4m^2-m=33$.
4. Since $33=1+4\cdot8$, we can write $1+m=4\cdot(m^2-8)$. For $m=3$ both sides are 4, and $y=8\cdot3-1=23$.

It is the same for each $x\ge3$. The number $y$ is odd, one neighbour has one two, and the other has $x-1$ of them.

1. The neighbour with many twos is $2^{x-1}m$ with an odd $m$. Let $y$ be one less, so $y=2^{x-1}m-1$.
2. Then $y^2-1=2^{2x-2}m^2-2^xm$, and this must be $2^x\cdot(1+2^{x+1})$.
3. Divide by $2^x$. This leaves $2^{x-2}m^2-m=1+2^{x+1}$.
4. Since $2^{x+1}=2^{x-2}\cdot8$, we can put the two terms with $2^{x-2}$ together:

$$1+m=2^{x-2}\cdot(m^2-8)$$

On the left stands a number that grows slowly with $m$. On the right stands almost its square. For $m=1$ the right side is negative. For $m=3$ we have $4=2^{x-2}\cdot1$, so $x=4$ and $y=8\cdot3-1=23$. For $m=5$ the bracket is already 17 against 6 on the left, and from there on it only gets further ahead.

In the other case $y$ is one more than its neighbour, $y=2^{x-1}m+1$. The same four lines give $1-m$ on the left. For $m=1$ it is 0 and the right side is not, and for larger $m$ it is negative while the right side is positive. So nothing new comes from there. The cases $x=0$, $1$ and $2$ were tried in the table. So $x=0$ and $x=4$ are all.

![Figure 6. The two sides without the power of 2. Only at m = 3 is the bracket positive and not yet too large.](figs/06-en.svg)

## What one can hear

By now all of them were listening. They sorted the other slips by their signs before they solved a single one.

| What one hears | What one asks first |
|---|---|
| An unknown in the exponent, and a multiple | When does the walk come back? |
| A high power of a prime that must divide | How deep does the prime sit? |
| Two unknowns in squares, both treated alike | Who is the twin, and is he smaller? |
| New primes, again and again | Whose face is new this year? |
| "Show that it is never so" | Which wheel has a gap? |
| A square next to a product or a power | Can it be split into two factors? |

Two slips were old acquaintances, the one from Karrdom's wall and the one from Madam Lennadom's door. The others were new, but some of them had a familiar voice. Three needed a stair of twins, and one of these stairs ran down over the Fibonacci numbers 8, 5, 3, 2, 1, in which each is the sum of the two after it. By our own count, six of the twelve open with one tool and six need two. How they opened six of the locks is not told here, those of 1981, 1986, 1999, 2000, 2003 and 2007. The one of 1986 waits in the workshop.

![Figure 7. Our map of the twelve riddles, named after their years. The columns are the six questions of the table, and the number in a box says how many tools the riddle needs. The wheel is marked only where a gap decides. In 1964 it only showed when the walk comes back. Another solution can have other marks.](figs/07-en.svg)

The table has a limit. A sign can lead the wrong way, and many riddles have none of these six. Then the small cases are still there. They cost only paper, and they show what one would have to prove.

## The road so far

![Figure 8. From the wheel of seven to the last lock.](figs/08-en.svg)

::: {.verse}
**Twelve Ropes**

| One lock was waiting to be asked
|     How soon a walk comes round,
| And one to have its fives picked out
|     And counted on the ground.
|
| One had a twin, and one a gap,
|     And one a face brand new.
| Six opened with a single key,
|     And six of them took two.
|
| The cat lay on the empty bag
|     And did not say a thing.
| He'd found the right way long before:
|     Stay off the ropes. They swing.
:::

The last lock was one for a wheel, and Oliver was allowed to do it. He needed one with four teeth. When it sprang open, twelve ropes hung free. Quennadom pushed the scarf back from her ear, and they pulled. Some bells were quick and some were slow, each went round in its own circle, and for one moment all twelve struck together. Afterwards it was so quiet that one could hear the cat. Alice still held the empty bag. Twelve hills had asked them something, from the first bell in the fog up to this room. If one listened to all of it as to a single riddle, what had it been asking?

## The mathematical secret

> **Theorem (tail and loop).** Let $1\le m<n$. Then $1978^m\equiv1978^n\pmod{1000}$ holds exactly when $m\ge3$ and $100\mid n-m$. The least $m+n$ is $3+103=106$.
>
> **Theorem (three slices).** For each prime $p\ge5$
>
> $$2^{p-2}+3^{p-2}+6^{p-2}\equiv1\pmod p$$
>
> So each prime divides a number $2^n+3^n+6^n-1$ with $n\ge1$, and only 1 is coprime to all of them.
>
> **Theorem (a square less one).** The integers $x,y$ with $1+2^x+2^{2x+1}=y^2$ are $(0,\pm2)$ and $(4,\pm23)$.

How to read the signs: $a\equiv b\pmod m$ says that $a$ and $b$ stand at the same place of the dial of $m$. The stroke in $100\mid n-m$ means "divides", and two numbers are **coprime** if 1 is their only common divisor. The place of $2^{p-2}$ is the inverse of 2 modulo $p$, the number that does the work of $\frac12$. So the second theorem is $\frac12+\frac13+\frac16=1$, written on a dial. In the third, a negative $x$ gives nothing: for $x=-1$ the left side is 2, and for smaller $x$ it lies between 1 and 2.

These are the twelve riddles in short. All letters are positive integers, and $p$, $q$ are primes.

| Year, problem | The riddle | The answer |
|---|---|---|
| 1964, 1 | $7\mid2^n-1$, and $7\mid2^n+1$? | $3\mid n$, and never |
| 1978, 1 | $1978^m$ and $1978^n$, $m<n$, end alike in three digits: least $m+n$? | 106 |
| 1981, 3 | $(n^2-mn-m^2)^2=1$, $m,n\le1981$: largest $m^3+n^3$? | $987^3+1597^3$ |
| 1986, 1 | $d$ is not 2, 5, 13: among 2, 5, 13, $d$, is some $ab-1$ no square? | yes, always |
| 1988, 6 | $\frac{a^2+b^2}{ab+1}$ is whole | then it is a square |
| 1990, 3 | $n^2\mid2^n+1$, $n>1$ | $n=3$ |
| 1999, 4 | $n^{p-1}\mid(p-1)^n+1$, $n\le2p$: which $(n,p)$? | $(1,p)$, $(2,2)$, $(3,3)$ |
| 2000, 5 | $n\mid2^n+1$ with exactly 2,000 different primes in $n$? | yes |
| 2003, 6 | For each $p$ a $q$ that divides no $n^p-p$? | yes |
| 2005, 4 | coprime to all $2^n+3^n+6^n-1$ | 1 |
| 2006, 4 | $1+2^x+2^{2x+1}=y^2$ (here $x,y$ may be any integers) | $(0,\pm2)$, $(4,\pm23)$ |
| 2007, 5 | $4ab-1\mid(4a^2-1)^2$ | then $a=b$ |

This chapter proved the riddles of 1964, 1978, 1988, 1990, 2005 and 2006. For the others the table only gives the answer, and the map in Figure 7 says where one can begin.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The sign of a riddle | Quennadom with her eyes shut | To choose the first question |
| Tail and loop | The lasso of 1978 | To find when a walk repeats on a dial that is no prime |
| Two tools for one riddle | Twos from one factor, fives from the other | To go on when the first tool stops |
| A half on a dial | Three slices, $4+5+6=15$ | To use fractions among remainders |
| A square less one | 22 and 24 beside 23 | To turn a sum into a product |
| Small cases | The late 11 | To get a guess that one can then prove |

## Think about it

1. The last two digits of $6^m$ and $6^n$ are the same, and $1\le m<n$. How small can $m+n$ be? Look for the tail and the loop.
2. Find a half, a third and a sixth on the dial of 13. What do they add up to? At which $n$ does this tell you that 13 divides $2^n+3^n+6^n-1$?
3. Say for each riddle what you would ask first, and then answer it. (a) Does 11 ever divide $2^n+1$? (b) Is 4,007 a sum of three squares? (c) The numbers 1, 2, 5 solve $x^2+y^2+z^2=3xyz$. Is there a solution with 2, 5 and a larger number?

::: {.answers}
**Answers.** 1. We need $4\cdot25$ to divide $6^m(6^k-1)$ with $k=n-m$. The twos ask for $m\ge2$. The number $6^k-1$ has one five for $k=1$, so for two fives $k$ is a multiple of 5. The sum is $2+7=9$, and indeed $6^2=36$ and $6^7=279{,}936$. 2. They are 7, 9 and 11, for $2\cdot7=14$, $3\cdot9=27$ and $6\cdot11=66$ all stop at 1. The sum is $27=2\cdot13+1$, so it stops at 1. This happens at $n=13-2=11$. 3. (a) When does the walk come back, and does it pass 10? Yes, $2^5+1=33$. (b) Which wheel has a gap? The wheel of 8: three squares never stop at 7, and $4{,}007=8\cdot500+7$. So no. (c) Who is the twin of 1? The two roots add up to $3\cdot2\cdot5=30$, so it is 29, and 2, 5, 29 is a solution.
:::

## History notes

**Seven countries, then more.** The first International Mathematical Olympiad was held in 1959 in Romania, with seven countries, from Bulgaria to the Soviet Union. In 1964 Mongolia took part as the first country from outside Europe. That was the year of the riddle about 7. In 2009 more than a hundred countries came for the first time. The problems are short, and none of them says which method it wants. All twelve slips in the bag are such problems, and the years in our map are the years in which they were set.

*Source: Official site of the International Mathematical Olympiad, history, timeline and problems of 1959 to 2009.*

**A book about looking for the way in.** George Pólya, born in Budapest, had a draft of a book in German when he left Europe in 1940. He had to try four publishers before one would print it in English. "How to Solve It" then sold more than a million copies and was translated into 17 languages. It is about how one finds a solution, and it calls this study *heuristic*, that which serves to discover. One piece of his advice is Alice's page with one digit and two: if you cannot solve a problem, look for an easier one that you can solve.

*Source: J. J. O'Connor and E. F. Robertson, "George Pólya", MacTutor History of Mathematics.*
