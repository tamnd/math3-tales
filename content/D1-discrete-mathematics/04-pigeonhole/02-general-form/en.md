---
title: Somebody Is at Least Average
form: 2
quote: "I have a hundred guests and no complaints, except the nine that came before breakfast."
by: "Gurrisk, in the logbook of the pigeon house, after the race"
---

The hundred pigeons of the race would land on Saturday at sunset, and on Friday morning Gurrisk still sat over the order form for the bowls.

In a pigeon house everybody eats at home. The guests of one hole stand around one bowl, and each needs a place at the rim. The shop sold bowls with ten places, with eleven, with twelve and so on, but it sold them only in sets of nine equal ones, and the bigger sets cost more. *How many places?* asked the form. Gurrisk had written "at least two", because this was what he had learned on Thursday. It was true, but it did not help him to choose a bowl.

![Figure 1. A hundred guests, nine holes and a form that needs a better answer. How full will the fullest hole be?](figs/01-en.svg)

## First with ten guests

A hundred pigeons are a great many to think about before breakfast. So Alice took his own ten, and only the three holes of the top row.

Could each of the three holes have three pigeons or fewer? Then there would be at most $3+3+3=9$ pigeons, and there are ten. So one hole has four at least. It is the sum of Thursday again. The only thing that has changed is the number that we suppose for each hole: it was one, and now it is three.

![Figure 2. Three holes with three pigeons each are full at nine. The tenth pigeon makes a hole with four.](figs/02-en.svg)

Now the hundred. Suppose that no hole has more than eleven. Nine holes with eleven are

$$9\cdot 11=99,$$

and there are a hundred guests. So some hole has at least twelve pigeons, and a bowl with eleven places is too small for it. This is certain already on Friday, while the guests are still at home and washing their feet.

## A division and a small roof

How did Alice find eleven? She shared the pigeons out. A hundred divided by nine is $11.11\ldots$, and this is the **average**: the number that each hole would have if all of them had the same. No hole can have $11.11\ldots$ pigeons, because pigeons come whole. So the promise is the next whole number, which is twelve. And the eleven that she supposed is one less than the promise.

The number that we get in this way has a sign of its own. $\lceil x\rceil$ is the smallest whole number that is not below $x$. It is called the **ceiling** of $x$, as if $x$ stood in a room and looked up. This is not the rounding of the shops, where $11.11$ becomes $11$. If $x$ is whole already, then it touches the ceiling, and $\lceil 11\rceil$ is $11$.

![Figure 3. The ceiling is the first whole number that one meets on the way up. A whole number is its own ceiling.](figs/03-en.svg)

| Things | Holes | Things divided by holes | Some hole has at least |
|---|---|---|---|
| 10 pigeons | 3 | 3.33 | 4 |
| 10 pigeons | 9 | 1.11 | 2 |
| 99 pigeons | 9 | 11 | 11 |
| 100 pigeons | 9 | 11.11 | 12 |
| 100 people | 12 months | 8.33 | 9 |

The second line is the pigeonhole principle of Thursday, so the new rule contains the old one. The reason is the same for each line of the table. Take the last one. The average is $8.33$, and its ceiling is 9. One less is 8, and 8 is below the average. If each month had at most 8 people, there would be at most $12\cdot8=96$ people, and there are a hundred. So some month has at least 9.

Now with a letter. Let $c$ be the ceiling of the average. The ceiling is the *first* whole number that is not below the average, so the whole number before it, $c-1$, is below the average. If each hole had at most $c-1$ things, then each hole would be below the average, and all together would have fewer things than there are. So some hole has at least $c$.

## Is twelve the best promise?

Gurrisk held his pen over the form. Twelve places were surely needed. But were they enough, or could a cleverer person than Alice promise that some hole always has thirteen?

A promise about all arrangements is broken by a single one. So Oliver looked for an arrangement in which no hole has more than twelve. He dealt out a hundred dry peas like a pack of cards, one for hole 1, one for hole 2, and on to hole 9, and then again from the start. After eleven rounds $99$ peas were gone. The last one went to hole 1.

![Figure 4. A hundred peas, dealt out one by one. One hole has twelve and eight have eleven. The dashed line is the average.](figs/04-en.svg)

Here the fullest hole has twelve. So nobody can promise thirteen, and twelve is the largest number that is right for each arrangement. These are two separate pieces of work. The sum showed that no arrangement stays below twelve, and the peas showed that one arrangement stops there.

"Then twelve will do," said Gurrisk, "if they sit down like peas." He wrote *12* on the form.

## Nine complaints

They did not sit down like peas. Each hole had been given to the pigeons of one island, and on Sunday morning, before breakfast, nine complaints lay on the mat, one from each hole.

::: {.verse}
**Nine Letters on the Mat**

| Nine letters came before the tea,
|     And all of them agreed:
| "We have more birds than average here,
|     And so we need more seed."
|
| "If every hole had more than that,"
|     Wrote Gurrisk kindly, "then
| A hundred birds would be too few.
|     Please go and count again."
:::

He had not yet looked into a single hole. How did he know that somebody was wrong? The average is the number that gives back exactly a hundred when it is taken nine times. If each of the nine holes had more than the average, then together they would have more than a hundred. So some hole has at most the average, and it had no reason to write.

The same sum works from the other side. If each hole had less than the average, then together they would have less than a hundred. So some hole has at least the average.

Neither of these two sums asks whether the things are whole. Three parcels weigh $2.5$, $4$ and $3.1$ kilos. Together this is $9.6$, and the average is $3.2$. One parcel is at least as heavy as that, and one is at most as heavy. This is so in every list of numbers: some number in it is at least the average, and some number is at most the average. If all are equal, then each of them is both.

Then Gurrisk went up the ladder and counted.

| Hole | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Pigeons | 14 | 12 | 9 | 13 | 12 | 12 | 13 | 8 | 7 |

![Figure 5. Saturday night. Six holes are above the average of 11.11, and three are below it.](figs/05-en.svg)

Holes 3, 8 and 9 had complained without a reason, and the other six were right. So it is not true that half of a list is always above its average and half below. In the arrangement of the peas one hole was above, and eight were below. If eight holes have twelve pigeons each and the ninth has the last four, then eight are above. All nine are never above.

And the bowls? The rule had promised twelve *or more*, and it was more. Holes 1, 4 and 7 had fourteen, thirteen and thirteen. Four pigeons found no place at the rim, and Gurrisk let them eat from his pockets. They wrote no complaint.

## Ten bags in a ring

There was grain for the breakfast in ten bags. They weighed 1, 2, 3 and so on up to 10 kilos, one bag of each weight, and somebody had put them on the floor in a ring, without any plan. Oliver wanted to carry three neighbours at once. "However they stand," said Alice, "there are three neighbours with 17 kilos or more." She did not look at the ring for this.

There is no wall in this question, and no pigeon either. But there are ten groups of three neighbours, one for each bag that can be the first of its group. Write down the ten weights and add them up. Each bag has been weighed three times, because it is the first of one group, the second of another and the last of a third. All the bags together have $1+2+\dots+10=55$ kilos. So the ten weights have the sum $3\cdot 55=165$, and their average is $16.5$. One of the groups is at least as heavy as that, and in whole kilos this is at least $17$.

![Figure 6. One order of the ten bags. The three bags that are joined weigh 18 kilos.](figs/06-en.svg)

In the ring of the picture the ten weights are 15, 14, 18, 17, 15, 18, 17, 16, 18 and 17. The heaviest is not 17 but 18. Is there an order in which no group has more than 17? There is none, and the third question below shows why. So the promise of 17 is true, and yet it is not the best one. With the bowls the average gave the best promise. Here it gave one that is a little too modest.

## The road so far

![Figure 7. The road of this tale. The promise and the arrangement that reaches it are two different steps.](figs/07-en.svg)

In the evening the guests flew home. Gurrisk washed nine bowls, and Alice wrote on the back of the order form.

::: {.verse}
**How Full Is Full?**

| Eleven each is ninety-nine,
|     And one still has no bed.
| So some hole has a dozen birds,
|     Or more, as I have said.
|
| Which hole it is I cannot tell
|     Until I climb and look.
| I only know there is a hole,
|     And put it in the book.
|
| A dozen is the least I'll find
|     Behind the fullest door,
| And if they spread out evenly,
|     It is not one bird more.
:::

In the pigeon house one always knew what a hole was, because one could put one's arm into it. With the ring of bags it was harder already. And on Monday the post office opened, a room with a counter, a stamp and a pair of scissors, and with no hole anywhere. What is the hole if there is no wall?

## The mathematical secret

> **The general pigeonhole principle.** If $m$ things are put into $n$ holes, then some hole has at least $\lceil m/n\rceil$ things.
>
> **The reason.** Put $c=\lceil m/n\rceil$. Then $c-1<m/n$. If each hole had at most $c-1$ things, there would be at most
>
> $$n(c-1)<n\cdot\frac{m}{n}=m$$
>
> things in all.
>
> **It is the best promise.** If the things are dealt out one by one, hole after hole, then no hole gets more than $\lceil m/n\rceil$.
>
> **Averages.** Let $a_1,\dots,a_n$ be numbers with the average $A=(a_1+\dots+a_n)/n$. Then some $a_i\ge A$ and some $a_j\le A$.

How to read the signs: $\lceil x\rceil$ is the ceiling of $x$, the smallest whole number that is not below $x$. $a_1,\dots,a_n$ is a list of $n$ numbers, and the small number below says which place it has in the list.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Fullest hole | 9 times 11 is only 99 | To know how full it is at least |
| Ceiling | The first whole number on the way up | To turn a division into a promise |
| Best promise | Peas, dealt out one by one | To see that no more can be promised |
| Average | Nine complaints on the mat | Somebody is at least average, somebody at most |
| Counting the same thing often | Each bag in three groups | To find an average that nobody has given |
| Modest promise | 17 was promised, and 18 is true | To know that a true promise need not be the best |

## Think about it

1. There are 30 children in a class. How many of them have their birthday on the same day of the week this year, at least? How many children must a class have so that you can promise five?
2. The average of five numbers is 20. Can four of them be above 20? Can all five?
3. In the ring of ten bags, two groups that begin at neighbouring bags have two bags in common. Why do they never have the same weight? Use this to show that some group has at least 18 kilos.

::: {.answers}
**Answers.** 1. Five, because $30/7$ is $4.28\ldots$, and its ceiling is 5. For five children on one day 29 are enough, since 7 days with four children each make only 28. 2. Four can, for example 21, 21, 21, 21 and 16. Five cannot, because then the sum would be more than 100. 3. The two groups differ in one bag, and no two bags have the same weight. Now suppose that no group has more than 17. Two neighbouring groups cannot both have 17, so at most five of the ten groups have 17, and the others have at most 16. That makes at most $5\cdot17+5\cdot16=165$, and 165 is the true sum. So the weights around the ring must be 17, 16, 17, 16 and so on, down and up by turns. Start at a group with 17. Its first bag leaves, the bag three places further on comes in, and the next group has 16. So the new bag is one kilo lighter than the old one. The new bag is the first of the group three places on. After three steps, down, up and down, we are at a group with 16, so the step from there goes up. The bag that comes in now, six places from the start, is one kilo heavier than the new bag. So it weighs as much as the bag at the start, and this cannot be.
:::

## History notes

**Better than the others.** In 1981 Ola Svenson reported a small experiment. He asked students in the United States and in Sweden how safely they drove, compared with the other people in the room. In the American group 88 percent believed that they were safer than the driver in the middle, and in the Swedish group 77 percent. Put the drivers in a row, from the least safe to the safest. The driver in the middle, called the **median**, has as many people on one side as on the other. So at most half of a group can be safer than this driver. With the average it is different: there all but one can be above it, as eight of the nine holes can.

*Source: Ola Svenson, "Are we all less risky and more skillful than our fellow drivers?", Acta Psychologica 47 (1981), 143 to 148.*
