---
title: The Barometer Has Fallen
form: 2
quote: "I give warning of nine rainy mornings in ten. I also give warning of others."
by: "The barometer, in confidence"
---

The barometer of the weather house was never wrong. Everybody in the city knew that, because there was a brass plate under it. *This instrument falls before 9 rainy mornings out of 10*, said the plate. On Monday evening the needle had fallen, and so the keeper had to hang the black ball on the mast, where the whole city could see it.

On Tuesday the sun shone. Under it, the whole city went to work with umbrellas. At the market two umbrellas got caught in one another, and both owners missed the only tram. By ten o'clock eleven letters lay on the doormat of the weather house. They were addressed to the brass plate, and one of them enclosed a dry umbrella as evidence.

"The plate can't help it," said Oliver. "It says nine in ten. So the chance of rain was nine in ten, and the city had bad luck."

Alice read the plate again, more slowly than one usually reads a plate. "Nine in ten of the rainy mornings," she said. "But last night nobody knew whether we had one of those."

## Count the mornings

What did they know on Monday evening? Only that the needle had fallen. So the question is: on how many mornings after such an evening does it rain? The plate does not answer that. The book of the keeper does, because beside each word she had drawn a small arrow if the needle had fallen the evening before.

| | Needle had fallen | Needle had stayed up | All |
|---|---:|---:|---:|
| Rain | 90 | 10 | 100 |
| No rain | 180 | 720 | 900 |
| **All** | **270** | **730** | **1000** |

The first row is what the plate tells: of $100$ rainy mornings, the needle fell before $90$. Now go down the first column instead. There are $270$ mornings after a fall, and $90$ of them had rain:

$$\frac{90}{270}=\frac13$$

One in three. When this barometer promises rain, it stays dry twice as often as it rains. And still each word on the plate is true.

![Figure 1. The thousand mornings, ten in each square. The needle had fallen before those with a frame: 9 squares of rain and 18 dry ones.](figs/01-en.svg)

How can such a good instrument be so poor at its own trade? Look at the squares. There are few rainy mornings, and the needle announces nearly all of them. There are many dry mornings, and it falls before one fifth of these as well. A fifth of many is more here than nine tenths of few.

That does not make the needle useless. Without any news, rain had one morning in ten. After a fall it has one in three, which is more than three times as much. And when the needle stays up, only $10$ mornings in $730$ have rain, about $0.014$. These are exact counts from the book. For a new morning they are estimates, as yesterday.

## What is left over

What did Alice do there? She took the fact "the needle has fallen", and crossed out all mornings that do not agree with it. $730$ of them went. Among the rest she looked for rain. This is how a new fact works, whatever it is about. It removes outcomes, and those that stay keep their proportions: before and after, there are two dry mornings for each rainy one in the column of the fallen needle.

One thing remains to be put right. In weights, the mornings after a fall make only $0.27$, and the weights of a probability space must make $1$. So divide each weight that is left by the total $0.27$. This makes all of them larger by the same factor, and together they are $1$ again:

$$P(\text{rain, if fallen})=\frac{0.09}{0.27}=\frac13$$

![Figure 2. The mornings that agree with the news weigh 0.27. They are stretched until they are the whole, and rain keeps its third.](figs/02-en.svg)

The new number is called the **conditional probability** of rain, given that the needle has fallen. For any two events $A$ and $B$ it is the weight that $A$ has inside $B$, divided by the whole weight of $B$. It is written with a bar, and the fact that you know stands behind the bar:

$$P(A\mid B)=\frac{P(A\text{ and }B)}{P(B)}$$

There is one case in which this fails. If $B$ has the weight $0$, nothing is left over, and there is nothing to divide by. How often does it rain after the needle has turned into a spoon? The book has no such morning, and so it has no answer.

## The cat and the chairs

The plate and the city had asked two different questions. *Of the rainy mornings, how many had a fall before them?* That is $90$ of $100$. *Of the mornings after a fall, how many were rainy?* That is $90$ of $270$. The ninety are the same mornings. They are compared with $100$ mornings in the first question, and with $270$ in the second.

![Figure 3. The same 90 mornings, once among all mornings with rain and once among all mornings after a fall.](figs/03-en.svg)

You would never confuse the two if the matter were furniture. Euclid, the cat that goes everywhere with Alice, was asleep on the third chair. He has four legs, and so has nearly every cat. But of the things with four legs in this kitchen, one is a cat, one is the table, and six are chairs. To know "most cats have four legs" is not yet to know that a thing with four legs is a cat.

::: {.verse}
**The Brass Plate**

| "Before nine rainy days in ten,"
|     It said, "you'll see me fall."
| The city read it there and then
|     As nine in ten of all.
|
| But if you ask the days I fell
|     How many turned out wet,
| It's one in three. I know it well,
|     And no one's asked me yet.
|
| A cat has four legs, let us say.
|     Is every chair a cat?
| A sentence turned the other way
|     May be as wrong as that.
:::

## A road with forks

The keeper has a colleague by the sea. His book had fallen into a bucket, and he remembered three numbers only. Are three numbers enough? For the weather house on the hill they would be these: rain comes on $0.1$ of the mornings, the needle falls before $0.9$ of the rainy ones, and it falls before $0.2$ of the others.

Send the mornings down a road with forks. At the first fork one tenth goes to rain, and nine tenths go to dry. At the next fork each group divides again, by the needle. (The needle moved before the rain, of course. But here you are sorting mornings that are over, and you may sort them in the order you like.) Nine tenths of one tenth is $0.9\cdot0.1=0.09$. So you **multiply along the road**.

![Figure 4. All mornings go through two forks. The four ends together weigh 1, and the needle has fallen at two of them.](figs/04-en.svg)

The needle has fallen at two of the four ends, and no morning can be at both. So their weights add:

$$P(\text{fallen})=0.1\cdot0.9+0.9\cdot0.2=0.09+0.18=0.27$$

To build a probability from all the roads that lead to it is called the rule of **total probability**. Now ask for the part that came through rain:

$$P(\text{rain}\mid\text{fallen})=\frac{0.1\cdot0.9}{0.1\cdot0.9+0.9\cdot0.2}=\frac{0.09}{0.27}=\frac13$$

One end, divided by all the ends that agree with the news. This is **Bayes' rule**. It turns "a fall, if rain" into "rain, if a fall", and it needs two numbers that the plate does not mention. One is $0.2$: how often the needle also falls before a dry morning. The other is $0.1$: how rare rain is.

## The same needle in three places

How much does the second of these numbers matter? The colleague by the sea has the same make of barometer. Suppose that it has the same $0.9$ and $0.2$ there. But in his town every second morning is wet. And suppose that a third one hangs in a desert, where it rains on one morning in a hundred.

| Place | Rain | Fallen, and rain | Fallen, and dry | Rain, if fallen |
|---|---:|---:|---:|---:|
| Desert | 0.01 | 0.009 | 0.198 | 1/23, about 0.04 |
| Our city | 0.1 | 0.09 | 0.18 | 1/3, about 0.33 |
| By the sea | 0.5 | 0.45 | 0.10 | 9/11, about 0.82 |

![Figure 5. One make of barometer in three places: the chance of rain before the news, and after the needle has fallen.](figs/05-en.svg)

By the sea you take the umbrella. In the desert the needle falls, and it still stays dry on $22$ of $23$ such mornings.

Doctors know this well, because a medical test is a needle too. It may find nine ill people in ten, and also give an alarm for some healthy ones. If the illness is rare enough, most of the alarms come from healthy people. A second test helps, because it is made only for the people with an alarm. Among them the illness is no longer so rare, and so a second alarm says much more than the first one.

At noon the keeper took a small hammer and added a second line to the plate: *Also before 2 dry mornings out of 10.* How rare rain is she left to the book, because that can change. Oliver, who had been right about nothing since breakfast, asked if one third was enough for an umbrella. The keeper said that he would have to ask himself how much he minded being wet.

## The road so far

![Figure 6. What a new fact does to a probability.](figs/06-en.svg)

And Saturday? The needle speaks about the next morning and about no other, so the letter to the mayor stayed as it was. Alice wrote on the back of the dry umbrella's label:

::: {.verse}
**When News Comes In**

| When news comes in, strike off each day
| That doesn't fit. The others stay.
| Together they weigh less than one:
| Divide by that, and you are done.
|
| Each fork you pass along the way
| Takes its own share of all you weigh,
| So multiply, and when you're through
| Add every end where the news is true.
|
| And when a good sign points to rain,
| Ask: is rain rare? Then count again.
| A sign that's good, where rain is rare,
| May mostly come when skies are fair.
:::

In the afternoon a farmer knocked at the door. There had been a west wind on Monday, he said, and after a west wind on Monday his grandmother had always expected another one on Friday. The keeper wrote it down, because she writes everything down. Alice looked at the note for a long time. A fact can raise a chance, and it can lower it. Can a new fact also be of no use at all?

## The mathematical secret

> If $P(B)>0$, the **conditional probability** of $A$ given $B$ is
>
> $$P(A\mid B)=\frac{P(A\cap B)}{P(B)}$$
>
> **Multiplication rule:** $P(A\cap B)=P(B)\,P(A\mid B)$.
>
> **Total probability:** if exactly one of the events $B_1,\dots,B_n$ happens in each outcome, and each has $P(B_i)>0$, then
>
> $$P(A)=\sum_{i=1}^{n}P(B_i)\,P(A\mid B_i)$$
>
> **Bayes' rule:** if also $P(A)>0$, then
>
> $$P(B_k\mid A)=\frac{P(B_k)\,P(A\mid B_k)}{P(A)}$$

How to read the signs: $P(A\mid B)$ is read "the probability of $A$ given $B$", and the known fact stands behind the bar. $A\cap B$ means that both happen. The events $B_1,\dots,B_n$ are the first fork of the road: here $B_1$ is rain and $B_2$ is no rain, and $A$ is the fall of the needle.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Conditional probability | Cross out, then measure what is left | Take a new fact into the account |
| Two questions | The cat and the chairs | Not to read a plate the wrong way round |
| Multiplication rule | Nine tenths of one tenth | The weight of one road |
| Total probability | Add the ends of the roads | A chance that comes about in several ways |
| Bayes' rule | One end, divided by all ends that agree | From "sign, if rain" to "rain, if sign" |
| How rare it is | One needle in three places | The first question to ask about any test |

## Think about it

1. The needle has stayed up. How likely is a dry morning after that, by the numbers of the book?
2. Two dice are thrown, and you hear that the sum is $10$ or more. How likely is it that at least one die shows a $6$? And if you hear that at least one die shows a $6$, how likely is a sum of $10$ or more?
3. A rival sells a barometer whose needle is painted on, and it always points to "dry". On how many of the thousand mornings is it right? On how many is the keeper's right, if a fall means "rain" and no fall means "dry"? Which one would you rather have?

::: {.answers}
**Answers.** 1. $720$ of the $730$ mornings were dry, so $\frac{72}{73}$, about $0.986$. 2. Six squares have a sum from $10$, and five of them have a $6$ (only $5+5$ has none), so it is $\frac56$. The other way round, eleven squares have a $6$, and the same five have a sum from $10$, so it is $\frac5{11}$. 3. The painted one is right on $900$ mornings, the keeper's on $90+720=810$. But the painted needle never says anything new: after it, the chance of rain is still $\frac1{10}$. The keeper's needle changes it to $\frac13$ or to $\frac1{73}$, and this is a help when you decide about an umbrella.
:::

## History notes

**An essay among the papers.** Thomas Bayes was a minister in Tunbridge Wells in England. After his death his friend Richard Price looked through his papers. "I now send you an essay which I have found among the papers of our deceased friend Mr Bayes," he wrote, "and which, in my opinion, has great merit." The Royal Society of London printed it in 1764. Its title promised to work "towards solving a problem in the doctrine of chances". The problem was one of turning round: you know how often a thing has happened and failed, and you ask how likely it is to happen.

*Source: J. J. O'Connor and E. F. Robertson, "Thomas Bayes", MacTutor History of Mathematics, University of St Andrews.*
