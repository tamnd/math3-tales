---
title: When Two Lizards Meet
form: 2
quote: "I was red at breakfast, blue at lunch, and by tea time I had stopped buying scarves."
by: "A lizard from the warm end of the box"
---

Two lizards who meet on a narrow stone are in a difficult position, above all if they are polite. Let one of them be red and the other yellow. Neither wants to keep a colour that the other one has not got. So they bow, and when they look up again both are blue. They live in a large glass box with warm sand, and the box belongs to the man with the cups, who keeps his tea things round it, for the lizards like the warmth of the kettle and he likes the company. Beside it, since spring, a painter has been sitting on a folding chair. He has been promised a picture of the whole family for the front of the biscuit tin, but he has only one tube of paint left. "I shall begin," he told Alice and Oliver, "on the day when they are all the same colour."

On that morning there were $13$ red lizards, $15$ yellow ones and $17$ blue ones. Would he ever open his tube?

## The rule of politeness

If two lizards of different colours meet, both of them take the third colour. If two of the same colour meet, they nod, and nothing happens. No other lizard changes, none goes away, and $13+15+17=45$ stays as it is. Is there an order of meetings after which all $45$ have the same colour?

![Figure 1. The box in the morning: 13 red, 15 yellow and 17 blue lizards.](figs/01-en.svg)

![Figure 2. What a meeting does. Two lizards of different colours meet, and both take the third colour. The numbers below, in the order red, yellow, blue, show what becomes of 13, 15 and 17.](figs/02-en.svg)

You can play this with buttons or beans of three kinds, and it is best to begin with fewer than forty-five. But keep in mind that we are asking for a box with $13$, $15$ and $17$. Try it on paper: you only need three numbers, and at each meeting two of them go down by $1$ and the third goes up by $2$.

Oliver had a plan, and it was a good one. If there are once as many red ones as yellow ones, then these two colours meet, one red with one yellow each time, until none are left of either. Then everything is blue. So he only had to make two of the three numbers equal. Look at what he wrote down.

| Who meets | Red | Yellow | Blue | Yellow minus red | Blue minus yellow | Blue minus red |
|---|---:|---:|---:|---:|---:|---:|
| the start | $13$ | $15$ | $17$ | $2$ | $2$ | $4$ |
| red and blue | $12$ | $17$ | $16$ | $5$ | $-1$ | $4$ |
| yellow and blue | $14$ | $16$ | $15$ | $2$ | $-1$ | $1$ |
| red and yellow | $13$ | $15$ | $17$ | $2$ | $2$ | $4$ |

Twice only $1$ was missing. "Just one!" whispered the painter, with the cap of the tube already in his hand. But after the third meeting everything was as it had been at breakfast, and he screwed the cap on again.

## Even and odd have nothing to say

Alice first tried what often helps with such games, the question of even and odd. At the start all three numbers are odd. In the picture of the painter they are $45$, $0$ and $0$, so one is odd and two are even. Then she let one yellow lizard meet a blue one, and both turned red. That made $15$ red, $14$ yellow and $16$ blue ones: one odd number and two even ones. That is the same pattern as in the finished picture.

So even and odd have no objection. That does not mean that it works. It only means that this question was too coarse. Alice looked at the gaps in Oliver's table again: $2,5,2,2$. Then $2,-1,-1,2$. Then $4,4,1,4$. Each gap either stays or jumps by exactly $3$. So *three* is the number to ask about.

## Three chairs in a ring

Divide each of the three numbers by $3$ and look only at what is left over, the **remainder**. For $13$ it is $1$, for $15$ it is $0$, for $17$ it is $2$. Think of three chairs in a ring with the numbers $0$, $1$ and $2$. Each colour sits on the chair of its remainder. Red sits on $1$, yellow on $0$, blue on $2$. Three colours, three different chairs.

What does a meeting do? A colour that loses one lizard moves back by one chair. The colour that gains two moves forward by two chairs. But in a ring of three chairs, two forward is the same as one back!

![Figure 3. One meeting of red and blue. Red and blue go one chair back, yellow goes two chairs forward, and all three have moved on in the same way.](figs/03-en.svg)

So it makes no difference who meets. Here are the three kinds of meetings, with the remainders that they make out of $1,0,2$.

| Who meets | Red, yellow, blue change by | Remainders before | Remainders after |
|---|---|---|---|
| red and yellow | $-1$, $-1$, $+2$ | $1,0,2$ | $0,2,1$ |
| red and blue | $-1$, $+2$, $-1$ | $1,0,2$ | $0,2,1$ |
| yellow and blue | $+2$, $-1$, $-1$ | $1,0,2$ | $0,2,1$ |

At each meeting all three colours move back by one chair, together. Colours that sat on three different chairs sit on three different chairs again.

![Figure 4. The chairs at the start and after the next meetings. R, Y and B stand for red, yellow and blue. After three meetings each colour is back on its first chair.](figs/04-en.svg)

And the painter's picture? There one colour has $45$ lizards and the others have $0$. All three numbers can be divided by $3$, so all three colours would have to sit on chair $0$. From three different chairs they never come to one chair. The forty-five lizards will never all be alike, and the painter may fold up his chair.

![Figure 5. What the painter needs, and what he gets. On the left all three colours sit on chair 0, on the right they sit on three different chairs.](figs/05-en.svg)

A thing that no allowed move changes is called an **invariant**. Here the chairs themselves change at each meeting. The invariant is that they are three different chairs.

::: {.verse}
**The Polite Lizards**

| A red one met a yellow one,
|     They bowed, and both turned blue.
| And when the courtesies were done,
|     The blue were more by two.
|
| Now lay in threes what you have there:
|     Plus two is minus one.
| Three dancers on a three-step stair
|     Go down, and round they run.
|
| All take one step, and none may wait,
|     So none will reach his brother,
| And so, however long or late,
|     They never match each other.
:::

## One lizard more

While Alice was still writing down the last line, something moved in the sand. An egg had opened, and a small red lizard climbed out and nodded to everybody. Now there were $14$ red, $15$ yellow and $17$ blue ones.

The remainders are $2$, $0$ and $2$. Red and blue share a chair, and they will share one for ever. So the remainders have no objection to an all-yellow box. But do we know then that it works? No. Somebody must show the meetings. A yellow one meets a blue one, and that makes $16$ red, $14$ yellow and $16$ blue. Now there are as many red ones as blue ones. They meet two by two, sixteen times, and the whole family is yellow.

![Figure 6. With one red lizard more: 14, 15, 17, then 16, 14, 16, and after sixteen more meetings 0, 46, 0.](figs/06-en.svg)

The same happens in a small box with $4$ red, $5$ yellow and $7$ blue lizards. The remainders are $1$, $2$ and $1$, and they forbid nothing for yellow. Yellow meets blue, which makes $6,4,6$, and after six more meetings there are $0,16,0$. That is seven meetings in all. Take sixteen buttons and do it.

Does it always work when two remainders are equal? Somebody has gone through all boxes with at most $30$ lizards in which at least two colours live. In each of them a colour could win, that is, take over the whole box, exactly when the two others had the same remainder. For larger boxes this is no proof, but it is a good reason to look for one.

## Which number does one ask?

With cups that are turned two at a time one asks for even and odd, and with the lizards for threes. How does one know? Write down all that one move can do to a number. For the cups this is $+2$, $0$ or $-2$. All three can be divided by $2$, so the number keeps its remainder by $2$ for ever.

For the lizards it is $-1$ or $+2$, and only $1$ divides both. But these two changes are $3$ apart, so in the ring of three they are the same step. Each colour does change its remainder, but all of them change it together. So with several numbers it is enough if the divisor divides all the *gaps* between the changes.

| The move | A number changes by | One divides by | Why |
|---|---|---:|---|
| turn two cups | $+2$, $0$ or $-2$ | $2$ | divides each change |
| two lizards meet | $-1$ or $+2$ | $3$ | divides the gap |
| tear one piece of paper into four | $+3$ | $3$ | divides the only change |
| take four or five sweets out of a bag | $-4$ or $-5$ | only $1$ | the gap is $1$ |

In the last row the remainders say nothing, and one needs another idea.

The third row can be tried at once. Take a sheet of paper and tear it into four pieces. Take any one of the pieces and tear it into four, and so on. Can you get exactly $100$ pieces? And $50$? Each time one piece goes and four come. Begin with $1$, and the remainder by $3$ is $1$ for ever. Now $50=3\cdot16+2$ has the remainder $2$, so $50$ never comes. But $100=1+3\cdot33$, and after $33$ tearings you have them, and the floor to sweep as well.

![Figure 7. Torn paper. There are 1, 4, 7, 10 pieces, and each of these numbers lies on the row with the remainder 1.](figs/07-en.svg)

## The road so far

The painter found that his tube was a yellow one. He bowed to the smallest lizard of all, who had made the whole picture possible by being late for breakfast. The lizard did not know what to do, and bowed too.

![Figure 8. From even and odd to three chairs, and from a never to a picture.](figs/08-en.svg)

::: {.verse}
**Whom to Ask**

| Ask two, and two has nought to say.
|     Ask three, and three speaks out.
| How does one choose? One looks which way
|     The counts get pushed about.
|
| Down one, down one, and up by two:
|     These steps are three apart.
| So three's the one to ask, and you
|     Now know with what to start.
:::

Then the owner of the box brought the bill for the tea, and it was four bills: for $1$ crown, for half a crown, for a third and for a quarter. His old till can only put two bills together at a time. It adds them, and because it is a greedy till, it also adds their product. Alice and Oliver were free to choose the order. Which order is the cheapest?

## The mathematical secret

> **If all changes that a move can make leave the same remainder when one divides by $m$, then all the counts move through the remainders together, and the difference of two counts keeps its remainder for ever.**

Two numbers that have the same remainder by $3$ are called congruent modulo $3$, and one writes $x\equiv y\pmod 3$. For the lizards the whole secret is one line:

$$
-1\equiv2\pmod 3
$$

The remainder of $-1$ is $2$, because $-1=3\cdot(-1)+2$. In the ring this is the chair one step back from chair $0$.

Let $r$, $y$ and $b$ be the three counts. After each meeting

$$
\begin{gathered}
r_{\text{new}}\equiv r-1,\quad y_{\text{new}}\equiv y-1,\\
b_{\text{new}}\equiv b-1\pmod 3
\end{gathered}
$$

One reads it so: each of the three counts is smaller by $1$, if one looks only at remainders. So $y-r$ keeps its remainder, and the same goes for $b-y$ and $b-r$. If all lizards are red at the end, then $y=b=0$, so $b-y$ must have had the remainder $0$ from the start. For $15$ and $17$ it is $2$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Remainder | Chairs in a ring | To forget all that does not matter |
| Two forward is one back | Three chairs, and everybody goes the same way | To see that all kinds of moves do the same |
| Three different chairs | The painter with one tube | To show that $13$, $15$, $17$ never become alike |
| The right divisor | Two kinds of push, three steps apart | To choose the number: it divides each change, or at least each gap between two changes |
| No objection is no way | The sixteen meetings after the egg | To remember that somebody must show the moves |

## Think about it

1. In a box there are $6$ red, $8$ yellow and $10$ blue lizards. Can they all become alike? And $2$, $5$ and $8$: which colours can win?
2. A strip of paper is torn into $6$ pieces, then one of the pieces again into $6$, and so on. Which numbers of pieces come? Is $101$ one of them? Is $100$?
3. A frog sits on a long number line at $0$. It jumps $4$ to the right or $6$ to the left, as often as it likes. Can it come to $7$? Can it come to $2$?

::: {.answers}
**Answers.**

1. For $6,8,10$ the remainders are $0,2,1$. They are three different ones, so never. For $2,5,8$ all three remainders are $2$, and each colour can win. Red: a red one meets a blue one, which makes $1,7,7$, and then yellow meets blue seven times. Yellow: yellow meets blue twice, which makes $6,3,6$, and then red meets blue six times. Blue: yellow meets blue once, which makes $4,4,7$, and then red meets yellow four times.
2. Each time there are five pieces more, so the remainder by $5$ is always $1$. $101=1+5\cdot20$ comes after $20$ tearings. $100$ has the remainder $0$ and never comes.
3. Both jumps are even, so it stays on even numbers and never comes to $7$. It comes to $2$: two jumps to the right and one to the left give $8-6=2$.
:::

## History notes

**A game on five corners.** In the USA Mathematical Olympiad of 2011 the second problem was a game of patience. At each corner of a pentagon stands a whole number, and the sum is $2011$. In a turn one takes the same whole number $m$ away from two neighbours and gives $2m$ to the corner opposite. One wins at a corner if the whole $2011$ stands there and $0$ everywhere else. One had to prove that for each start there is exactly one corner at which one can win. The solution notes look at remainders by $5$: number the corners from $0$ to $4$, multiply each number by that of its corner and add, and the remainder of this sum does not change. That is our ring of chairs again, with five chairs in it.

*Source: USA Mathematical Olympiad 2011, Problem 2, with the solution notes of Evan Chen, web.evanchen.cc.*
