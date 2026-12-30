---
title: The Restless Lock
form: 2
quote: "The cheese was dry at bell 3, at bell 5, at bell 7 and at bell 9. We cannot see what he complains about."
by: "The Harbour Office, which looks in at odd hours"
---

Kolumm's cheese was wet again. His house stands over lock eleven, so the lock is also his cellar. Cheese keeps best in the cool air just above the water. But it must not get wet, and in lock eleven the water never stands still.

Somebody once painted a line on the wall, and from this line Kolumm measures, up with plus and down with minus. At odd bells the water stands below the line, at even bells above it. At bell $n$ it is $1+\frac1n$ metres away from the line.

| Bell $n$ | Mark $a_n$ (m) |
|---:|---:|
| 1 | −2.000 |
| 2 | 1.500 |
| 3 | −1.333 |
| 4 | 1.250 |
| 5 | −1.200 |
| 6 | 1.167 |

No fork fits here, for one mark is always more than two metres away from the next. So this water has no limit. That is true, and it is no help at all to a man with a cheese. He needs two numbers. He wants to know how low he may put a shelf so that it stays dry. And he has a bucket on a cord with which he takes up water for his tea. How short may the cord be, if the bucket has to reach the water even when it is low?

![Figure 1. The cellar over lock eleven, with the marks of the first six bells. The shelf wants to be low, the cord wants to be short.](figs/01-en.svg)

## The highest that is still to come

One could put the shelf at $1.5$ metres, at the highest of all marks. No water ever gets above that. But bell 2 is over, and such a mark never comes again. If Kolumm puts the shelf up only after bell 2, then $1.25$ is enough. After bell 4 it is $1.167$. The longer he waits, the lower the shelf may be.

So let us ask at each bell $n$ for the highest mark that is *still to come*, bell $n$ included. We call it $S_n$. And for the bucket we ask for the lowest mark that is still to come. That is $I_n$.

In lock eleven there is always a highest mark among those still to come. In another list there may be none, for example if the heights still to come are $0.9$, $0.99$, $0.999$ and so on. Then $S_n$ is the lowest height that none of them gets above, here $1$. This is the supremum from Chapter 1. If there is a highest mark, that mark is the supremum. In the same way $I_n$ is the infimum.

| Bell $n$ | Mark | Highest from now on, $S_n$ | Lowest from now on, $I_n$ |
|---:|---:|---:|---:|
| 1 | −2.000 | 1.500 | −2.000 |
| 2 | 1.500 | 1.500 | −1.333 |
| 3 | −1.333 | 1.250 | −1.333 |
| 4 | 1.250 | 1.250 | −1.200 |
| 5 | −1.200 | 1.167 | −1.200 |
| 6 | 1.167 | 1.167 | −1.143 |

Look down the third column. The marks jump, but this column never rises. That is no luck. From one bell to the next, one mark drops out of what is still to come, and no new one is added. If one takes something out of a collection, its highest number can stay or fall, it can't grow. For the same reason the last column never falls.

And now lock one is of use to us, where the water kept one direction. $S_n$ decreases, perhaps at every second bell without end. But it can't fall below every height, because the low marks hold it up: $S_n$ is never lower than $I_1$, the lowest height of all. So it has a limit. It is called the **limit superior** of the sequence, for short $\limsup$. Here $S_n$ is $1$ and a little more, and the little goes to $0$, so

$$\limsup_{n\to\infty}a_n=1,\qquad\liminf_{n\to\infty}a_n=-1.$$

The second one is the **limit inferior**, the limit of $I_n$. We have asked nothing of the water except that it stays between two fixed heights. *Each bounded sequence has these two numbers*, even the most restless.


![Figure 2. The marks jump between two stairs. The upper stair only falls, the lower one only rises.](figs/02-en.svg)

## The splash

At bell 6 Oliver jumped into the lock from the cellar stairs. He wanted to see what lies at the bottom. The water shot up to three metres, and because Kolumm makes his mark where the wall is wet, there is now a mark at $3$ in the list.

What did this change? The highest mark of all time is now $3$ and no longer $1.5$. For the bells 1 to 6 the highest mark still to come is $3$ as well. But from bell 7 on $S_n$ is the same as before, and so is its limit. The $\limsup$ did not notice Oliver.

It would not have noticed a thousand jumps either, for a thousand is still a finite number. The supremum of all marks is a *record*. One single evening can set it. The limit superior is a *habit*. It says up to where the water comes again and again, and whatever happened only a finite number of times is forgotten.

Not only cheese needs this difference. Think of a river that comes up to about two metres each spring, and that once came up to five. Who puts a bench on the bank asks for the habit. Who builds a house there should ask for the record.

![Figure 3. With the splash of bell 6. The stair of the highest marks is changed up to bell 6, and after that it is the old one.](figs/03-en.svg)

::: {.verse}
**The Record and the Habit**

| The record is Oliver's. Once, and no more,
| He jumped, and it splashed to the top of the door.
| The habit is lower. It comes and it goes,
| And each time it comes, it will moisten your toes.
|
| Don't hang up your cheese where that splash reached the wall.
| You'd fetch it with ladders, or never at all.
| And right at the habit? Again it gets wet.
| One finger above is the best you can get.
:::

## Exactly one metre

Kolumm heard "one metre" and fetched his hammer. He nailed the shelf at a height of exactly $1$. At bell 8 the cheese was wet, at bell 10 again, and at bell 12. At bell 1000 the water would still get over the shelf by a millimetre.

A habit is no wall. Let us count how often the water gets above a shelf. If it only touches the shelf from below, the cheese stays dry, and we do not count it.

| Height of the shelf (m) | The water gets above it |
|---:|---|
| 1.3 | once, at bell 2 |
| 1.2 | twice |
| 1.1 | 4 times |
| 1.05 | 9 times |
| 1 | again and again |
| 0.9 | again and again |

The table shows how one recognises the limit superior from the marks themselves. Take any width $\varepsilon>0$, a hand or a hair.

- Above $L+\varepsilon$ the water gets only a finite number of times. So from some bell on it stays below.
- Above $L-\varepsilon$ it gets again and again, without end.

Only one number $L$ does both, and it is the limit superior. For a higher number the second line is false, and for a lower number the first line is false. The two lines say nothing about the height $L$ itself. In lock eleven the water always gets a little above it. In another lock it might always stay a little below.

![Figure 4. Two shelves, a little above and a little below the habit. Orange marks are wet cheese. On the left they come to an end, on the right they don't. The bottom of the picture is at 0.85 metres.](figs/04-en.svg)

So the shelf went to $1.1$ metres. At this height the last wet bell was bell 8. At bell 10 the water came up to exactly $1.1$ and only touched the wood from below, and since then it stays lower. A shelf at $1.01$ would do as well, for one who waits until bell 100.

The cord was measured in the same way from below. The bucket now hangs at $-1.1$ metres. At bell 9 the water was still a centimetre too low for it. From bell 10 on the bucket has reached the water at every bell, and Kolumm had his tea.

## The gull once more

In the tale of the gull we looked for places to which a subsequence goes. Lock eleven has two of them. The even bells go to $1$, the odd bells go to $-1$.

Can a subsequence go to a higher place than $1$, say to $1.2$? Then its marks would have to be above $1.1$ from some point on. But only four marks of the whole list are above $1.1$. So no subsequence goes higher than $L$.

And does one always go to $L$ itself? Here we need both lines of the last section. By the first line all marks from some bell on are below $L+\varepsilon$. By the second line there are again and again marks above $L-\varepsilon$, also after that bell. These marks lie between the two heights, so they are less than $\varepsilon$ away from $L$. Now choose a mark less than $\frac12$ away from $L$, then a later one less than $\frac13$ away, then a later one less than $\frac14$, and so on. There is always one left to choose, and the chosen marks go to $L$.

So *the limit superior is the highest place to which a subsequence goes, and the limit inferior is the lowest*. If the gull has many places on her wall, these are the outermost ones.

![Figure 5. Where the subsequences of a restless list go. The highest of these places is the limit superior, the lowest is the limit inferior.](figs/05-en.svg)

## When the two are one

Between the stairs $S_n$ and $I_n$ lies the room in which the water still moves. In lock eleven it never gets narrower than two metres. In lock eight, where the forks fitted, the two stairs run together at one height, about $0.693$. Every later mark is between them and has no choice but to go there too.

| List | $\liminf$ | $\limsup$ | Does it converge? |
|---|---:|---:|---|
| Lock one, by the rule book | 1.645 | 1.645 | yes |
| Lock eight, in and out | 0.693 | 0.693 | yes |
| The gull with a rule | −0.5 | 0.5 | no |
| Lock eleven | −1 | 1 | no |
| Lock nine, the crumbs | $\infty$ | $\infty$ | no, it goes beyond every height |

![Figure 6. Lock eight and lock eleven, each with its two stairs. On the left the room between them closes, on the right it stays open. The left picture has a larger scale than the right one.](figs/06-en.svg)

A bounded sequence converges if and only if the two numbers are equal, and then that number is the limit. This turns a question into two easier ones. One need not know beforehand whether there is a limit. The two numbers are always there, one works them out, and then one compares.

The last row belongs to a water without an upper bound. There one writes $\infty$, and it means only that no shelf is high enough.

::: {.verse}
**Two Lines**

| One line comes down and one goes up.
|     The water runs between.
| It knocks at both, it fills my cup,
|     Outside it's never seen.
|
| And if they close up, hair by hair,
|     There's one place it can go.
| And if they leave a metre there,
|     It wanders, high and low.
:::

## The road so far

![Figure 7. From a wet cheese to two numbers that every bounded list has.](figs/07-en.svg)

By the evening Kolumm had filled in a new form for the office. Each of the eleven locks had two boxes on it, "lowest habit" and "highest habit". For the quiet locks the same number stood in both. For lock nine he had drawn two signs of infinity. The word "somewhere" did not occur.

Then he put the forks, the marks and the bell on the kitchen table and said that he was going to bed. From here on somebody else might ring. If *you* had the bell in your hand, would you find the right one at once?

## The mathematical secret

> **Limit superior and limit inferior.** Let $(a_n)$ be bounded, $S_n=\sup\{a_k:k\ge n\}$ and $I_n=\inf\{a_k:k\ge n\}$. The sequence $S_n$ decreases, $I_n$ increases, and
> $$\limsup_{n\to\infty}a_n=\lim_{n\to\infty}S_n,\qquad\liminf_{n\to\infty}a_n=\lim_{n\to\infty}I_n.$$
>
> **With $\varepsilon$.** $L=\limsup a_n$ if and only if for each $\varepsilon>0$ one has $a_n<L+\varepsilon$ from some $N$ on, and $a_n>L-\varepsilon$ for infinitely many $n$.
>
> **Subsequences.** $\limsup a_n$ is the largest limit of a convergent subsequence, $\liminf a_n$ is the smallest.
>
> **Convergence.** A bounded sequence converges if and only if $\liminf a_n=\limsup a_n$.

The braces $\{a_k:k\ge n\}$ hold all marks from bell $n$ on, that is $a_n$, $a_{n+1}$, $a_{n+2}$ and so on. The sign $\sup$ stands for their supremum and $\inf$ for their infimum. If a sequence is not bounded above, one writes $\limsup a_n=\infty$, and if it is not bounded below, $\liminf a_n=-\infty$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $S_n$, the highest still to come | The longer you wait, the lower the shelf | Make a falling sequence out of a jumping one |
| Limit superior | The habit of the water | A number for things that have no limit |
| Supremum | The record, Oliver's splash | One single evening can change it |
| Above $L+\varepsilon$ seldom, above $L-\varepsilon$ again and again | A shelf a hair above, a shelf a hair below | Recognise the number from the marks |
| Two equal numbers | Two stairs that meet | Prove that there is a limit |

## Think about it

1. A list is made by $a_n=(-1)^n+\frac1n$. What are its limit superior and its limit inferior? Does it ever get as low as $-1$?
2. For $a_n=1+\frac{(-1)^n}n$, what is the record, the largest number of all? What is the limit superior? Does the list converge?
3. In a bounded list the limit superior is $3$. Can the numbers get above $3.01$ again and again? Above $2.99$? Must they?

::: {.answers}
**Answers.** 1. The even bells give $1+\frac1n$ and go to $1$, the odd bells give $-1+\frac1n$ and go to $-1$. These are the two numbers. The list never reaches $-1$, it always stays a little above it. 2. The record is $\frac32$, at $n=2$. The limit superior is $1$, and so is the limit inferior. The list converges to $1$. 3. Above $3.01$ only a finite number of times, by the first line with $\varepsilon=0.01$. Above $2.99$ they can, and they must, by the second line.
:::

## History notes

**A height for the sea.** The people who look after the tide gauges on the British coast must also say how high the water comes. They use the "highest astronomical tide". This is the highest level that one can predict for average weather, whatever the moon and the sun do. They add that it is not the highest level of all, because a storm surge can push the water higher. This is not a limit superior, for it is the largest of many predicted heights and so a kind of record. But here too one has to say which highest water one means.

*Source: National Tidal and Sea Level Facility, "Definitions of tidal levels and other parameters".*

**Two ways to write it, and one to say it.** The two numbers were given Latin names, limes superior and limes inferior. In print one finds $\limsup$ and $\liminf$, but also $\overline{\lim}$ and $\underline{\lim}$, a bar above for the highest place and a bar below for the lowest. The encyclopedia MathWorld even says how to pronounce the short form in English: "lim-soup". That is a good name for something that slops up and down in Kolumm's cellar.

*Sources: "Upper and lower limits", Encyclopedia of Mathematics. E. W. Weisstein and T. Rowland, "Supremum Limit", MathWorld.*
