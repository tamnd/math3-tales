---
title: It Must Exist, Because the Chance Is Not Zero
form: 2
quote: "I was told that a good plan exists. I was not told its address."
by: "The cook of the breakfast on the bridge"
---

At six o'clock on Saturday morning there was still no plan for the head table, and there was an excellent proof that one existed. The cook had read the proof twice. Then she asked what the captain of the ferry was to say to Mrs Finch.

For that is what a plan was, in this kitchen. It had nothing to do with chairs. The plan is a list, and it says for each two of the twenty-three guests what they talk about in the morning: either the weather or the price of fish.

The wish of the mayor was modest. On the table stand three tureens of soup. Seven guests stand at each of them, two more go round with the bread, and nobody can say beforehand who will stand where. If all pairs at one tureen have the topic fish, then everybody there hears about fish until the soup is cold. The weather would be no better. The mayor calls that a dull group. He wanted a plan in which no seven guests make a dull group, whoever they are.

Oliver had made eleven plans in the night. In one of them the left half of the table talks about the weather and the right half about fish. In each he had found a dull group, and after the eleventh he began to believe that no good plan existed.

How can anybody know that there is one, if nobody in the house has it?

## Six musicians and seven quarrels

At half past five Professor Abel had begun with the brass band, because it was smaller. Six musicians sit at two side tables. Among them there are seven quarrels, and a quarrel does no harm if the two sit at different tables. Can one part at least four of the seven?

Throw a coin for each musician: heads, this table, tails, the other one. All $2^6=64$ seatings then have the same weight. Take one quarrel. Its two people sit apart in two cases of four, so with the chance $\frac12$. By the sum rule the mean number of parted quarrels is

$$7\cdot\frac12=3.5$$

That the quarrels have people in common does not matter to the sum. Now one short sentence is enough. **Not all values can lie below their mean.** If each seating parted $3$ quarrels or fewer, the mean could not be more than $3$. It is $3.5$. So there is a seating that parts at least four.

| Quarrels parted | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Seatings, of 64 | 2 | 2 | 12 | 12 | 18 | 18 |

For six musicians one can look at all sixty-four, and it is true: $36$ of them part four or five. The sentence had not looked at any.

![Figure 1. All 64 seatings, sorted by the number of parted quarrels. The mean is 3.5, so something must lie to the right of it.](figs/01-en.svg)

![Figure 2. One of the 18 seatings that part five quarrels. The dashed lines are the two that stay at one table.](figs/02-en.svg)

## A coin for each pair

Now the topics. Before twenty-three guests, take six, with four at a tureen. They make $15$ pairs. Throw a coin for each pair: heads for the weather, tails for fish. That gives $2^{15}=32768$ plans, and each has the same weight.

A group of four has $6$ pairs. Their coins can fall in $2^6=64$ ways, and two of these are dull: all heads and all tails. So a given group is dull with the chance $\frac2{64}=\frac1{32}$. There are $15$ groups of four, and the sum rule gives the mean number of dull groups:

$$15\cdot\frac1{32}=\frac{15}{32}\approx0.47$$

Groups can share pairs, and the sum rule doesn't mind. But what is $0.47$ of a dull group? There is no such thing. Each plan has a whole number of them, $0$ or $1$ or $2$ and so on. If each plan had at least one, the mean would be at least one. It is smaller. So **some plan has none.**

![Figure 3. All 32768 plans for six guests, sorted by the number of dull groups of four. The mean is below 1, so the column at 0 cannot be empty.](figs/03-en.svg)

Here too the check agrees: $22484$ of the $32768$ plans have no dull group. One of them is even easy to describe. Two threes: inside each three the topic is fish, and between the threes it is the weather.

![Figure 4. Left: a plan with a dull group, the four at the top. Right: two threes. Each group of four has both kinds of lines.](figs/04-en.svg)

And the twenty-three? The calculation stays the same, only the numbers put on weight. A group of seven has $21$ pairs, so it is dull with the chance $\frac2{2^{21}}=\frac1{1048576}$. There are $245157$ groups of seven.

$$\frac{245157}{1048576}\approx0.234$$

That is less than $1$. So there is a plan without any dull group of seven. That was the excellent proof, and it was complete before the kettle boiled.

## A proof and no plan

"And Mrs Finch?" asked the cook.

The proof does not say. It shows that a good plan exists, and it does not show the plan. But it gives more than it promised.

Think of the bell and the gong of 15.1. The chance that at least one of the two sounds is at most the sum of their chances. Now there are $245157$ bells, one for each group of seven, and a bell rings if its group is dull. The chance that at least one of them rings is at most the sum of all their chances. That sum is $0.234$.

So a plan made by coins is bad with a chance of at most $0.234$. It is good with a chance of at least $1-0.234$, and that is more than $0.76$. One can simply throw.

There are $253$ pairs. Oliver emptied the savings box of the weather house onto the kitchen table and threw, and Alice wrote. He threw a coin into the honey, and one into the tuba of the brass band, which gave it back only at breakfast. At twenty to seven the plan was ready.

::: {.verse}
**Two Hundred and Fifty-Three Coins**

| He threw a coin for Mrs Finch
|     And Mr Finch: a head.
| So they discuss the weather, inch
|     By inch, across the bread.
|
| He threw for every pair there was
|     Among the twenty-three.
| Some landed on the cat, because
|     The cat slept on his knee.
|
| "It's done!" he cried. "But is it right?"
|     "It's likely, I'd have said.
| To check it takes till Monday night,
|     And I should be in bed."
:::

Was it a good plan? For that somebody has to look at each of the $245157$ groups. At one group per second this takes a little more than $68$ hours, and the soup was for eight o'clock. (If one is cleverer, it goes faster, but nobody in the kitchen was cleverer before breakfast.) So there were three things to keep apart. That a good plan exists: certain. That *this* one is good: likely, with a chance of more than $0.76$. And checked: no.

## What a large mean does not say

"Four to a tureen would be nicer," said the cook, "and five would do."

Try it. For groups of five among $23$ guests the mean is about $65.7$, for groups of four about $276.7$.

| Group | Number of groups | Chance that one is dull | Mean number |
|---:|---:|---:|---:|
| 4 | 8855 | 1/32 | 276.7 |
| 5 | 33649 | 1/512 | 65.7 |
| 6 | 100947 | 1/16384 | 6.2 |
| 7 | 245157 | 1/1048576 | 0.234 |
| 8 | 490314 | 1/134217728 | 0.0037 |

If the mean is below $1$, there is a plan. If it is above, the sentence is silent, and it is easy to mistake silence for "no". For groups of *four* there is really no plan: with $18$ guests or more, some four always have one topic. For groups of *five* there is one, although the mean is $65.7$, because a plan is known even for $42$ guests. Both facts belong to the Ramsey numbers of Chapter 14, and we take them on trust. The method can say "yes" or nothing. To say "no" one needs other reasons.

![Figure 5. The mean number of dull groups among 23 guests. Each step on the left is ten times the step below it. Below the line at 1 there must be a plan. Above it the method says nothing.](figs/05-en.svg)

## Four sheets of paper

The cook had not listened to the end. She was looking at the drawing of the two threes, which lay beside the bread. Then she took four sheets of paper and wrote the names of the guests on them, six, six, six and five.

"These are clubs," she said. "Two from one club talk about fish. Two from different clubs talk about the weather."

![Figure 6. The plan of the cook. Two guests of one club talk about fish, two guests of different clubs about the weather.](figs/06-en.svg)

Take any seven guests. They can't all come from one club, because no club has seven members. So some pair among them talks about the weather. They can't come from seven different clubs either, because there are only four. So two of them are from one club, by the pigeonhole principle of Chapter 4, and these two talk about fish. No seven guests make a dull group, and to check it takes a minute and no coins.

Oliver counted his $253$ coins back into the box. The proof had said that a good plan exists. It had never said that a good plan is hard to find. That was his own idea, after eleven bad ones.

He tried the same with groups of six, and five clubs of at most five members were enough. There the mean had been $6.2$, and the method had said nothing at all.

## The road so far

![Figure 7. From a mean to a plan that must exist, and to one that the cook can hold in her hand.](figs/07-en.svg)

On the back of the fourth sheet, where only the cook would see it, stood:

::: {.verse}
**Somewhere**

| If every plan had one dull part,
|     Or more, among the lot,
| The mean would be, right from the start,
|     At least one. It is not.
|
| So somewhere is a plan with none,
|     We know it to the letter.
| But where? To know that there is one
|     Is good. To hold it's better.
|
| But if the mean is one or more,
|     This proof cannot decide.
| A plan may lie behind the door,
|     Or nothing lies inside.
:::

The cook carried her four sheets down to the bridge, where six hundred chairs were already standing in the grey light. Oliver kept the plan of the coins, because he still wanted to know whether it was good. The keeper stayed behind. The needle of the barometer had fallen on Friday evening, while Oliver was at his ninth cup, and after a fall it is one in three, no longer one in ten. She had told nobody. Now it was a minute to seven, and she took her pencil and went to the window with her book. There was one word to write, and no proof in the world would write it for her. Will it rain?

## The mathematical secret

> **The mean as a witness:** a random variable $X$ on a finite probability space takes some value $\ge E(X)$ and some value $\le E(X)$, at outcomes whose weight is not $0$.
>
> **Counting to zero:** if $X$ takes only the values $0,1,2,\dots$ and $E(X)<1$, then $P(X=0)>0$. So there is an outcome with $X=0$. In fact $P(X=0)\ge1-E(X)$.
>
> **Plans without a dull group:** if
>
> $$\binom nk\cdot2^{\,1-\binom k2}<1$$
>
> then the pairs of $n$ guests can be given two topics such that no $k$ guests have the same topic in all their pairs.
>
> From $E(X)\ge1$ nothing follows, neither that such a plan exists nor that there is none.

How to read the signs: $\binom nk$ is the number of groups of $k$ among $n$ guests, and $\binom k2$ the number of pairs in one group. A group is dull with the chance $2/2^{\binom k2}$, which is $2^{1-\binom k2}$. The reason for the first line: if all values were smaller than $m=E(X)$, then the sum of $p(\omega)X(\omega)$ would be smaller than the sum of $p(\omega)\,m$, which is $m$. The last part of the second line is Markov's inequality with $t=1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Not all below the mean | Seven quarrels, mean 3.5 | Something at least as good as the mean exists |
| Mean below 1 | 0.47 of a dull group | Something with none exists |
| A coin for each pair | 253 coins on the kitchen table | To make a plan without any pattern |
| Exist, find, check | The cook asks about Mrs Finch | Three questions, and the proof answers the first |
| Mean above 1 | Four to a tureen, five to a tureen | Not to take silence for "no" |
| A plan with a pattern | Four clubs on four sheets | A plan that one can check at once |

## Think about it

1. In a town there are $15$ quarrels. Is there always a way to divide the people between two halls so that at least $8$ quarrels are parted?
2. Ten guests, and five share a tureen. Is there a plan without a dull group of five?
3. Oliver says: "The mean number of right hats was $1$. So on some evening there must be exactly one right hat." Is that a good reason?

::: {.answers}
**Answers.** 1. Yes. The mean is $7.5$, some division parts at least the mean, and the number of quarrels is whole, so it is at least $8$. 2. There are $252$ groups, and each is dull with the chance $2/2^{10}=\frac1{512}$. The mean is $\frac{252}{512}\approx0.49$, less than $1$. So there is a plan. 3. No. It follows only that some evening has at least one and some evening at most one. With two hats there are $0$ or $2$ right ones, the mean is $1$, and exactly one never happens.
:::

## History notes

**A plan for 1024 guests.** In 1947 Paul Erdős gave a short proof of this kind. If you give two topics to the pairs of $1024$ guests by coins, the mean number of dull groups of $20$ is far below $1$, less than one part in a million million. So there are plans without any. A coin finds one nearly always. The clubs of the cook do not reach so far: $19$ clubs with $19$ members each are only $361$ guests. A rule that says plainly who talks with whom about what, and that is as good as the coins, is hard to get: a survey of these problems, in its edition of April 2026, still writes that plans built by explicit rules are usually weaker than what the argument with chances gives.

*Source: Stanisław Radziszowski, "Small Ramsey Numbers", The Electronic Journal of Combinatorics, Dynamic Survey DS1.18, 2026. The calculation for 1024 guests is our own.*
