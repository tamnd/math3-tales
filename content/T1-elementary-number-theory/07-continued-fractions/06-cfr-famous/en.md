---
title: The Tower of a Famous Guest
form: 2
quote: "They both hung up their hats as if I ought to know whose they were."
by: "The coat hook in the workshop"
---

Two gentlemen sat on the bench in Urradom's workshop and did not want to say who they were. "One knows us," said the first. He was tall and thin and sat very straight. The second was round, and he kept rolling to the edge of the bench and back again. Each of them handed in a card, and on the cards there were only digits:

$$2.71828\dots\qquad\text{and}\qquad3.14159\dots$$

They wished to be measured, both of them, all the way down. Urradom said that she could not promise the last part.

Oliver sat beside her and wrote. By now he had seen many towers, and he asked whether he might call out the next floors himself, before she had measured them. He put a plate of biscuits on it. Is there a law in every endless tower, if one only looks long enough? And how can one be sure of a law that one has only seen?

## The guest from the bank

The first guest was the number $e$. One meets him wherever something grows out of itself, for example in a bank. Put a coin into a bank that pays it back double after a year, that is, one coin of interest for each coin. After a year there are $2$ coins. If the bank pays half the interest after half a year already, this half earns interest as well, and one gets $(1+\frac12)^2=2.25$ coins. With twelve payments one gets $2.613$ and with $365$ payments $2.7146$.

![Figure 1. One coin after one year. The more often the interest is paid, the closer one comes to e. The gap above the last bar is too thin to be seen.](figs/01-en.svg)

Does one become rich if the bank pays every second? The coin itself is $1$, and the interest on the coin is $1$ altogether. The interest on this interest is less than $\frac12$, and each further kind brings less than half of the one before. So the sums stay below $1+1+\frac12+\frac14+\cdots=3$. They grow, but they come closer and closer to a fixed number, and this number is $e=2.71828\dots$. The guest himself does not grow. Urradom measured, and Oliver wrote:

$$e=[2;1,2,1,1,4,1,1,6,1,1,8,\dots].$$

After the $8$ he had it. "A ten!" he cried, before the next group was measured, and it was a ten.

![Figure 2. The first floors of e. Between two ones there is always the next even number.](figs/02-en.svg)

Below the roof the floors come in groups of three: $1,2,1$, then $1,4,1$, then $1,6,1$. In the group with the number $k$ the middle floor is $2k$. On floor $299$ there is $200$. So there is a law, and yet nothing repeats, because the even numbers become larger and larger. Two things follow at once:

- The tower does not end. So $e$ is no fraction, for each fraction has a tower that ends.
- The tower does not repeat. So $e$ solves no equation with squares and whole numbers, for each irrational number that solves one has a tower that repeats.

But the line has to be right all the way down, and nobody can look that far. That the groups go on like this for ever was found by Euler, and one proves it from the number $e$ itself and not from its digits. The proof needs more tools than we have on the bench, so we take it on trust.

Such a law is useful too. Anyone who wants a good fraction for $e$ stops just above a large even number. Above the $4$ one gets $\frac{19}7=[2;1,2,1,1]$, and above the $6$ one gets $\frac{193}{71}$. The second one is wrong by less than $0.00003$.

## What a card can tell

The second guest was $\pi$. A wheel one metre across rolls $\pi$ metres in one turn. "Shall we take the number on the card?" asked Oliver. Let us see what happens if one measures the card instead of the guest.

![Figure 3. The towers of four cards and of the guest himself. The orange floors are wrong.](figs/03-en.svg)

| On the card | The tower of the card |
|---|---|
| $3.14$ | $[3;7,7]$ |
| $3.1416$ | $[3;7,16,11]$ |
| $3.14159$ | $[3;7,15,1,25,1,7,4]$ |
| $3.14159265$ | $[3;7,15,1,288,1,2,1,3,1,7,4]$ |

All these towers end, and they must, for a number with a last digit is a fraction. The upper floors are right, and the lower ones are nonsense. The nonsense looks just as tidy as the rest: the $288$ on the last card should be a $292$.

So how many floors of a card can one believe? There is a simple test for a card on which the further digits were cut off. If it says $3.14159265$, then the guest himself lies between $3.14159265$ and $3.14159266$. Measure both ends:

$$\begin{gathered}3.14159265=[3;7,15,1,288,\dots]\\3.14159266=[3;7,15,1,299,\dots]\end{gathered}$$

The numbers that begin with the floors $3,7,15,1$ fill a stretch of the line without a gap. For if the rest below the $1$ goes from $0$ to $1$, the number slides from one end of the stretch to the other and does not jump. Both ends of the card lie in this stretch, so the guest lies in it as well. The floors $0$ to $3$ are certain, and floor $4$ is not. With ten digits after the point instead of eight, the $292$ is certain too.

The card with $3.1416$ is of another kind: it was rounded up, and the guest is a little smaller. For such a card one has to go half a step to both sides and measure $3.14155$ and $3.14165$.

## Oliver's biscuits

This time Urradom took a value with a great many digits. After the big $292$ came $1,1,1,2,1,3,1$. Oliver put down his pen. A one, a one, a one, a two, a one, a three, a one: the count goes up, and between two numbers there is always a $1$. So the next floor was a $4$. He pushed the plate with the biscuits into the middle of the table.

![Figure 4. The floors of pi from 5 to 12. The rule was right for seven floors, and the next one broke it.](figs/04-en.svg)

It was a $14$. Oliver said that there was a $4$ in it, only somebody was standing in front. The round guest took a biscuit.

And it was no bad luck. People have calculated hundreds of billions of floors of $\pi$, and no rule has been found in them. Whether there is one, nobody knows.

::: {.verse}
**The Bet**

| One, one, one, two, one, three and one:
|     He saw the rule and placed his bet.
| The rule had held, as rules have done,
|     For seven floors without a threat.
|
| "The next is four," he told the door.
|     A fourteen came and wiped its feet.
| "I've brought along," it said, "your four.
|     A one came with it down the street."
:::

## A beginning proves nothing

Why does it not help to have seen many floors? Take the four floors $3,7,15,1$. Which towers begin like this?

![Figure 5. Three towers with the same beginning. After floor 3 each goes its own way.](figs/05-en.svg)

One can stop there, and then it is the fraction $\frac{355}{113}$. One can write the four floors again and again, and then it is a number that solves an equation with squares, about $3.14157$. Or one can go on with $292$ and get to $\pi$. Below each beginning, however long it is, there is room for a tower that ends, for one that repeats and for one that does neither.

So a law can never be read off from the floors that one has seen. It has to come from the number itself: for $\sqrt{14}$ from its square, for $e$ from the sums of the bank. For $\pi$, nobody has found a way.

Even the simple question whether the tower of $\pi$ ends was open for a long time. In $1768$ Johann Heinrich Lambert showed that it does not.

Think of a road that climbs. Its slope tells how many metres one goes up for each metre forwards. Its angle can be measured by an arc: draw a circle with radius $1$ around the foot of the road, and take the piece of the circle between the level ground and the road. Lambert proved, with a tower of another kind: if the arc is a fraction (and not $0$), the slope is no fraction.

Now take the road that goes up one metre for each metre. Its slope is $1$, and $1$ is a fraction. Hence its arc is none. How long is this arc? The angle is half a right angle, so it is an eighth of the full circle. The full circle with radius $1$ is $2\pi$ long, so the arc is $\frac\pi4$. If $\pi$ were a fraction, a quarter of it would be one too. So $\pi$ is no fraction, and its tower has no last floor.

It is also known that the tower of $\pi$ does not repeat. We take this on trust.

## A thousand floors

If one cannot find a law for the next floor, one can still count. Alice made a tally of the first thousand floors of $\pi$ below the roof. Ones came $413$ times, twos $178$ times and threes $82$ times. The largest number, $20\,776$, stood on floor $431$. Then Urradom drew three thousand numbers by lot, digit by digit, and Alice counted the first sixty floors of each.

| Number on the floor | $\pi$, a thousand floors | Numbers drawn by lot | $e$, three hundred floors |
|---|---:|---:|---:|
| $1$ | $41\%$ | $42\%$ | $67\%$ |
| $2$ | $18\%$ | $17\%$ | $0.3\%$ |
| $3$ | $8\%$ | $9\%$ | $0\%$ |
| $4$ | $7\%$ | $6\%$ | $0.3\%$ |
| more than $4$ | $26\%$ | $26\%$ | $33\%$ |

The round guest looks like a number that chance has made. But why does chance like the $1$ so much? On each floor the rest $t$ lies between $0$ and $1$, and the next floor is the whole part of $\frac1t$. This is $1$ for each $t$ above $\frac12$, so for half of the line. It is $2$ between $\frac13$ and $\frac12$, which is a sixth of the line, and $3$ between $\frac14$ and $\frac13$, which is a twelfth.

![Figure 6. The line of the rests. Where the rest falls decides the next floor.](figs/06-en.svg)

If the rest fell on each place equally often, there would be $50$ percent ones, $17$ percent twos and $8$ percent threes. This is true for floor $1$. Further down the small rests become a little more frequent (the mathematical secret shows why). So the ones lose a little, and the shares settle at $41.5$, $17.0$ and $9.3$ percent. Nearly all numbers keep this law, and we take it on trust.

![Figure 7. A thousand floors of pi as bars, and the law of chance as dots.](figs/07-en.svg)

"Nearly all" does not mean all. For $\sqrt2$ there are only twos below the roof, and two thirds of the floors of $e$ are ones. The first thousand floors of $\pi$ fit the law well. That all the others do so too, nobody has proved.

## The road so far

![Figure 8. From two cards to a map of all towers.](figs/08-en.svg)

Urradom drew a map of all towers on the back of the two cards.

| The tower | The number | An example |
|---|---|---|
| ends | a fraction | $\frac{100}{23}=[4;2,1,7]$ |
| repeats | solves an equation with squares | $\sqrt{14}=[3;\overline{1,2,1,6}]$ |
| has a law and does not repeat | neither of the two | $e=[2;1,2,1,1,4,1,\dots]$ |
| shows no law | neither of the two, and more is not known | $\pi=[3;7,15,1,292,\dots]$ |

We know exactly which numbers belong into the first two lines. Between the last two there is no proper fence, only the edge of what people have found out.

::: {.verse}
**Two Guests**

| The first one climbed a tidy stair,
|     With two, four, six along the way.
| No one has seen the end up there,
|     But what comes next we all can say.
|
| The second rolled from door to door.
|     We wrote his floors down, big and small.
| We wrote a billion, then some more,
|     And know no rule for them at all.
:::

The thin guest put on his hat and left, no taller and no shorter than he had come. The round one was already far down the lane. Oliver ate the last biscuit, and Urradom gave the children a whole drawer full of paper, scissors and string. Everything that had been measured in this workshop, she said, had been measured by her. What can one find out about towers at one's own table?

## The mathematical secret

> **Theorem 1 (Euler).** $e=[2;1,2,1,1,4,1,1,6,1,\dots]$, that is, $a_0=2$ and for each $k\ge1$
>
> $$a_{3k-2}=1,\quad a_{3k-1}=2k,\quad a_{3k}=1.$$
>
> So $e$ is irrational and no quadratic irrational.
>
> **Theorem 2 (Lambert).** If $x\ne0$ is rational, then $\tan x$ is irrational. Since $\tan\frac\pi4=1$, the number $\pi$ is irrational.
>
> **Theorem 3 (Gauss, Kuzmin).** Let $x$ be drawn at random from the interval between $0$ and $1$. The probability that $a_n=k$ tends, as $n$ grows, to the value
>
> $$\log_2\left(1+\frac1{k(k+2)}\right).$$
>
> **Certain floors.** If two numbers have the same first floors $a_0,\dots,a_n$, then each number between them has these floors too.

An irrational number is one that is no fraction, and a quadratic irrational is an irrational number that solves an equation $Ax^2+Bx+C=0$ with whole numbers, not all $0$. The sign $\tan x$ is the slope of a road whose arc is $x$. The sign $\log_2 z$ asks which power of $2$ gives $z$. For $k=1,2,3$ the law gives $0.415$, $0.170$ and $0.093$. Why are the small rests more frequent below floor $1$? Look at the part of the line that belongs to the $1$, from $\frac12$ to $1$. If the rest $t$ is above $\frac23$, then $\frac1t$ is below $1\frac12$, and the next rest is below $\frac12$. This happens on two thirds of this part, and not on one half. We have not proved the three theorems, only shown what follows from them.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A law without repetition | The stairs of $e$: $2,4,6,8$ between ones | To see that $e$ is no fraction and no root |
| Certain floors | Measure both ends of the card | To know which floors to believe |
| A beginning proves nothing | $3,7,15,1$ and then three different ways | To be careful with a guess |
| Lambert's road | One metre up for each metre, and the arc $\frac\pi4$ | To know that $\pi$ is no fraction |
| The shares | Half of the line belongs to the $1$ | To know what an ordinary tower looks like |
| The map | Ends, repeats, or neither | To place each number that one meets |

## Think about it

1. A card says $2.718$. Which floors of $e$ are certain, if the guest lies between $2.718$ and $2.719$? (The two ends are $[2;1,2,1,1,4,1,12]$ and $[2;1,2,1,1,3,1,\dots]$.)
2. Make up a tower that has a law, does not end and does not repeat. What do you know about its number at once?
3. In the tower of a number, somebody has counted $1$ on every floor for a billion floors. Is it the golden number $[1;1,1,1,\dots]$?

::: {.answers}
**Answers.** 1. The first five, $2,1,2,1,1$. On the next floor one end has a $4$ and the other a $3$. 2. For example $[0;1,2,3,4,5,\dots]$. It is no fraction, because the tower does not end, and it solves no equation with squares and whole numbers, because it does not repeat. 3. One cannot know. On the next floor there may be a $2$. One only knows that the number is extremely close to the golden number.
:::

## History notes

**The tailor's son and the circle.** Johann Heinrich Lambert was the son of a tailor in Mulhouse and had to leave school at twelve to help with the sewing. In $1768$ he presented a paper to the Academy in Berlin in which he showed that neither $e^x$ nor $\tan x$ is a fraction if $x$ is a fraction other than $0$. Euler had already shown in $1737$ that $e$ is no fraction. Lambert's paper gave the first strict proof for $\pi$. Since then we know that the tower of the round guest never had a bottom.

*Source: J. J. O'Connor and E. F. Robertson, "Johann Heinrich Lambert", MacTutor History of Mathematics Archive.*

**A letter about chance.** On January $30$, $1812$, Gauss wrote to Laplace about the floors of a number drawn by chance. He could show by a simple argument, he said, which shares they come to in the end. But he could not describe how fast they get there. The first published study of this question came from the mathematician Kuzmin in $1928$, more than a century later. The records for $\pi$ are younger: a table by Gosper appeared in $1977$, and in November $2025$ M. Frank reported $653.52$ billion floors. The largest among them is $845\,188\,380\,288$. The law of chance allows such giants, only they must be rare.

*Source: E. W. Weisstein, "Gauss-Kuzmin Distribution" and "Pi Continued Fraction", MathWorld.*
