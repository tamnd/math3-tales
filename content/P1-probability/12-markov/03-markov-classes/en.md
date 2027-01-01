---
title: Can It Get Everywhere?
form: 2
quote: "I went to the market only once, and I met everybody there. So everybody is always there."
by: "The brother of the small girl"
---

On Thursday morning the small girl climbed the 112 steps by herself. She had come to see whether her brother was right. The tiger, he said, goes to the orchard only on Wednesdays, and it can never be there on a Thursday.

Yesterday had been a Wednesday, and the print had been in the orchard. Today it was at the kite loft. So far the brother looked good.

Murloda turned back a few pages in her book and laid a finger on a line. It was a Thursday, and behind it stood "orchard". There was another one on the next page. "Then he is wrong," said the small girl, not at all sadly. "But he has *seen* it. All last week, on his way to school. First at the tea house, and then further each day."

Murloda put down her pen. Nobody had ever seen the tiger. But on the wall of the tower that looks at the market there was a clock.

## The tiger of tin

The clockmaker had wanted to do something for the town, and in place of a cuckoo he had given the clock a tiger of tin. Around the dial there are four small doors with pictures over them: tea house, kite loft, orchard, ferry. In front of one of the doors stands the tiger. Each morning at seven a steel ball drops inside the clock, to the left or to the right, as a coin would fall, and the tiger rolls on to the next door on that side. It never stays where it is. The garden is missing. It should have been in the middle, but in the middle sit the hands.

![Figure 1. The clock on the market side, as it stood on Monday of last week.](figs/01-en.svg)

The brother had passed below it each day at eight, and he remembered it well: Monday the tea house, Tuesday the kite loft, Wednesday the orchard, Thursday the ferry, Friday the tea house again. After that he had looked no more, since he knew how it went.

Now the clock was on the other side of the wall. "Before we go down," said Alice, "could the tin tiger be at the orchard today?"

You can work this out on the stairs. How it rolled last Monday is known. How the balls have dropped since Friday, nobody has told us. But some doors are possible and others are not.

## Two kinds of days

From the tea house the tiger rolls to the kite loft or to the ferry. From both of these it gets to the tea house or to the orchard, and nowhere else. And from there again to the kite loft or the ferry. So the four doors fall into two pairs, which lie opposite each other, and each morning the tiger changes from one pair to the other. Alice wrote the pair of each day with chalk on the wall:

| | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **last week** | tea, orchard | kite, ferry | tea, orchard | kite, ferry | tea, orchard | kite, ferry | tea, orchard |
| **this week** | kite, ferry | tea, orchard | kite, ferry | tea, orchard | kite, ferry | tea, orchard | kite, ferry |

(Which door of the pair it is on a given day, only somebody who looks can say.) Last week the brother was right about Thursday. However the ball fell, the tiger could not be at the orchard on that day. But a week has seven days, and seven is odd. So in the next week the two pairs have changed places. Now Wednesday is impossible for the orchard, and Thursday is one of its days.

![Figure 2. The doors that are possible from last Monday to today, in orange. The black line is what the brother saw.](figs/02-en.svg)

They went down all the steps and around the tower. The tin tiger was standing in front of the orchard. The small girl looked at it for a while. Then she ran off to tell her brother.

A walk that starts at the tea house can be back after 2, 4, 6, 8 mornings, and after any even number, but never after an odd one. All these numbers can be divided by $2$, and there is no larger number that divides them all. The largest number that divides the lengths of all possible ways back is called the **period** of the place. For each door of the clock the period is $2$.

## Put the garden back

"And our tiger?" asked Oliver, when they were upstairs again. "Has it got a rhythm too?"

From the garden the tiger can come back after one night, because it may simply stay there. The only number that divides $1$ is $1$. So the garden has the period $1$, and that means no rhythm at all.

What about the tea house, where it cannot stay? The ways back from there may take two nights, as on the clock. But with the garden there is also a triangle: tea house, kite loft, garden, tea house. That makes three nights. A number that divides $2$ and $3$ must be $1$ again.

![Figure 3. Two ways back to the tea house, one with two steps and one with three. The garden makes the second one possible.](figs/03-en.svg)

So the period need not be the length of the shortest way back: that takes 2 nights, and the period is $1$. With 2 and 3 one can put together each larger number: $4=2+2$, $5=2+3$, $6=3+3$, and so on. So after two nights or more, a return is always possible.

Must one do this for each place anew? No, for if one can get from each of two places to the other, their periods are equal. Here is the reason. From the tea house to the garden and home again takes 2 nights. Now do the same, but stay in the garden for one night more, and it takes 3. Both trips are ways back to the tea house, so its period divides $2$ and $3$, and then also the difference $3-2=1$. This difference is the extra round at the garden.

A longer round at the garden can be put into the trip in the same way. So the period of the tea house divides the length of every round at the garden, and it cannot be larger than the garden's period. If we exchange the two places, the same reason says that it cannot be smaller. So the two are equal.

Can the real tiger be everywhere, then? In the table for two nights that has hung on the wall since Monday, no cell is $0$. So after two nights each place is possible, from each start. After three nights too, for the first night leads somewhere, and from there two more nights lead everywhere. In this way it goes on for four nights, for five, and for all that follow.

## The pond

One question from Wednesday was still open: can a walk miss a place for ever? The answer came from a game.

On Friday two more classes were coming. They would have to wait at the foot of the stairs, so Oliver had painted a board for them. One starts at the gate and wants to get to the cake.

* At the **gate** one throws a coin: heads to the stairs, tails into the pond.
* On the **stairs** one throws a die: with 1 or 2 back to the gate, with 3 or 4 one stays on the step, with 5 or 6 one is at the cake.
* From the **pond** one climbs into the boat.
* In the **boat** one throws a coin: with heads one stays in it, with tails one falls into the pond again.
* At the **cake** one stays and eats.

![Figure 4. Oliver's board.](figs/04-en.svg)

He tried it with Alice after lunch. She got to the stairs, stood there for a turn, threw a six and was at the cake. Oliver threw tails and was in the pond. He climbed into the boat, fell out, climbed in, sat, sat, and fell out. He said that his luck had to turn some time. At four o'clock Alice had to go. At five Murloda found him on the stairs, still throwing.

Before you read on, follow the arrows with a finger. Where can one get to from the pond?

## Which places belong together

Alice had made a list, for each field, of all the fields to which some path of arrows leads:

| Start | one can get to |
|---|---|
| gate | gate, stairs, pond, boat, cake |
| stairs | gate, stairs, pond, boat, cake |
| pond | pond, boat |
| boat | pond, boat |
| cake | cake |

From the pond there is a way to the boat, and from the boat a way back. From the gate there is a way to the pond, but none back. If one can get from each of two places to the other, they belong to the same **class**. The board has three classes: gate and stairs, pond and boat, and the cake alone. (From each place one gets to itself, with no step at all. So the cake is a class too.)

![Figure 5. The three classes of the board. The two on the right have no arrow that leads out.](figs/05-en.svg)

A class with no arrow that leads out is **closed**. Whoever steps into it stays in it. Pond and boat are such a class, and Oliver could have thrown his coin until Christmas. The cake is a closed class with only one place, and such a place is called **absorbing**. And gate and stairs? Between them one can go up and down for a while. But once you have left, no arrow brings you back.

The town of the tiger looks different. The table for two nights had no zero, so there is a way from each place to each other. All five are in one class. A chain with only one class is called **irreducible**. Many results of the next tales hold for irreducible chains only.

::: {.verse}
**The Song of the Boat**

| I threw a head. I sat inside.
| I threw a tail. I splashed, I tried
| To climb back in. I threw once more:
| The boat, the pond, just as before.
|
| You may be patient, quick or strong,
| You'll hear the same wet little song,
| For once you're in, make no mistake,
| No arrow leads from here to cake.
:::

## The road so far

![Figure 6. Two questions for the arrows of a chain, and the three possible answers.](figs/06-en.svg)

So a walk can miss a place for two reasons. Either no path of arrows leads there, and then it never comes. Or the paths have the wrong lengths for today, and then it comes on other days. Neither of the two holds for the tiger.

That evening Oliver painted a second board, on which one more arrow leads from the pond to the gate. It was, he explained, for the small children.

::: {.verse}
**The Tin Tiger**

| One step to the left or one step to the right,
|     When seven has struck, without warning.
| On Monday the tea, and on Tuesday the kite,
|     And so it rolls on every morning.
|
| "On Thursdays," said someone who'd watched for a week,
|     "He's never where apples are growing."
| But seven is odd, so go down there and peek:
|     This Thursday, that's just where he's going.
:::

Shortly before the gong the teacher of the nineteen children came up the stairs with a pencil behind her ear. Her class had eaten beside a garden without a print, and they would like to try again. This time she did not want a day. She would rather come each morning until there was a print in the garden. She only had to know how much bread to order. How long does one have to wait?

## The mathematical secret

> **To get there.** One can get from $i$ to $j$ if $P^n(i,j)>0$ for some $n\ge0$. That is so exactly if a path of arrows leads from $i$ to $j$.
>
> **Classes.** Two places are in the same class if one can get from each of them to the other. A class is **closed** if no arrow leads out of it. If $P(i,i)=1$, the place $i$ is **absorbing**. A chain with only one class is **irreducible**.
>
> **Period.** The period of $i$ is the greatest common divisor of all $n\ge1$ with $P^n(i,i)>0$. All places of a class have the same period. If $P(i,i)>0$, the period is $1$.
>
> **Everywhere, always.** If a chain has finitely many places, is irreducible and has the period $1$, then there is a number $N$ such that $P^n(i,j)>0$ for all $i,j$ and all $n\ge N$.

How to read the signs: $P^n(i,j)>0$ says "after $n$ steps one can be in $j$ if one starts in $i$". The step count $n=0$ is allowed, so one can get from each place to itself. The period is defined only for places to which a way back exists.

For the tiger, $N=2$. In general the last statement needs a fact about whole numbers: if the lengths of the ways back have no common divisor except $1$, then all large enough numbers are such lengths. The tale has shown this only for 2 and 3. The rest is proved in the handbook, the textbook of the Math 3.0 project that these tales go with. (In this chapter "the handbook" always means that book.)

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Class | Gate and stairs, pond and boat, cake | See which places belong together |
| Closed class | The pond | Know where a walk ends up |
| Absorbing | The cake | The end of a game |
| Irreducible | The town of the tiger | The condition in many theorems |
| Period | Two kinds of days at the clock | Know when a return is possible |
| Period 1 | Two steps or three, round by the garden | No rhythm, so each later day is possible |

## Think about it

1. The tin tiger starts at the tea house. After how many mornings can it be at the kite loft?
2. The carter drives from the station either a round of 4 streets or a round of 6 streets, as he likes, and then he chooses again. After how many streets can he be back at the station? What is the period, and is it the length of the shortest way back?
3. On Oliver's second board there is also an arrow from the pond to the gate. Which classes are there now, and which of them are closed?

::: {.answers}
**Answers.** 1. After 1, 3, 5 and each further odd number. With an even number it is at the tea house or at the orchard. 2. After 4, 6, 8, 10 and each further even number, because one can add 4 to 4 and to 6 as often as one likes. The period is 2, and the shortest way back is 4. 3. From the pond one now gets to the gate, and from there to the stairs. So gate, stairs, pond and boat form one class. It is not closed, since the arrow to the cake leads out. The cake is still a closed class. From everywhere one can now get to it.
:::

## History notes

**A word that came from matrices.** Georg Frobenius, a mathematician in Berlin, worked on tables of numbers in which no number is negative. In papers from around 1910 he introduced the idea of an irreducible table. Biographers call him quarrelsome, and they admire how well he could calculate. The table of the tiger is irreducible in his sense.

*Source: MacTutor, "Ferdinand Georg Frobenius".*

**Balls in two urns.** A well known chain with the period 2 is named after Tatiana and Paul Ehrenfest. There are balls in two urns, and at each step one ball, picked by chance, moves to the other urn. So the number of balls in the first urn is even, odd, even, odd. In 1907 the two lived in St Petersburg, and every other week they held a colloquium at home that often lasted until midnight or longer.

*Source: Levin, Peres and Wilmer, Markov Chains and Mixing Times. MacTutor, "Tatiana Ehrenfest-Afanassjewa".*
