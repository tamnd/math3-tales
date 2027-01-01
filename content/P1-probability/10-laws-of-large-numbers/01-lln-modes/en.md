---
title: Three Ways to Come Near
form: 2
quote: "The lamp went out at ten, at eleven, and twice more before breakfast. I call that thorough."
by: "Arthur, in the logbook of the ferry"
---

In the town of fog all doors close at nine in the evening, because the night belongs to a polite old tiger that nobody has ever seen. The ferry has no door. So on the evening when the gong sounded and the ferry was still in the middle of the water, the ferryman let down his anchor, laid his cap over his face and went to sleep, and his four passengers had nine hours to look at the fog.

The four were Alice, Oliver, Professor Abel and a gentleman named Arthur, who chose his way through life by the throw of a coin. The coin had told him to take the last ferry. He did not hold it against the coin.

There was one thing to look at, a lamp on the shore. A card about it hung in the cabin, and Alice read it aloud by the light of a candle.

The anchorage, said the card, is one mile long, and one flash comes every minute. Round 1 has two flashes, and each of them lights one half of the mile. Round 2 has four flashes, and each lights one quarter. Each new round has twice as many flashes as the last one, each half as wide, and in each round the pieces are lit one after the other until the whole mile has had its light. No round is the last.

![Figure 1. The ferry lies at anchor somewhere in the mile. A flash finds it only if it lies in the piece that is lit.](figs/01-en.svg)

"Then it goes out," said Oliver. "Slowly." Alice was not sure, and Arthur wished to know what "it goes out" meant. The question lasted until the morning.

## The night in rounds

First they agreed on what could happen. The ferryman had dropped his anchor in thick fog, so nobody knew the place of the ferry, and no place in the mile was more likely than another. The chance that the ferry lies in a piece of the mile is then the length of this piece, measured in miles. All the chance of this story sits there. The lamp itself follows its card and leaves nothing to luck.

| Round | Minutes after nine | Width of one flash | Chance that a given flash finds the ferry |
|---|---|---:|---:|
| 1 | 1 and 2 | 1/2 mile | 1/2 |
| 2 | 3 to 6 | 1/4 mile | 1/4 |
| 3 | 7 to 14 | 1/8 mile | 1/8 |
| 4 | 15 to 30 | 1/16 mile | 1/16 |
| 8 | 255 to 510 | 1/256 mile | 1/256 |

Arthur wrote down each minute in which the cabin became light. They were the minutes 2, 5, 11, 24 and 50. Between them it was dark, first for a short time and then for a longer one. From one light to the next they waited 3, 6, 13 and 26 minutes.

![Figure 2. The first four rounds. The number in a box is its minute. The dashed line is the place of the ferry, and once in each round it is lit.](figs/02-en.svg)

::: {.verse}
**The Lamp on the Shore**

| The lamp went round the bay at night,
|     Its beam grew thin and small.
| It gave each boat a little light,
|     And none was missed at all.
|
| It came at two, it came at five,
|     And at eleven too,
| Then twenty-four. The dark grew long,
|     But still the light came through.
|
| "It's out!" they said at forty-nine,
|     And settled down to sleep.
| At fifty, through the fog, a line
|     Of gold ran on the deep.
:::

## Oliver reads along a row

"Out is out," said Oliver. For him the lamp goes out if there is a last flash, and after it the cabin stays dark for good.

One ferry is not enough to judge a chance. So Alice drew sixteen of them on squared paper, each in the middle of its own sixteenth of the mile. Each ferry got a row, each minute got a column, and a flash that found a ferry became a yellow square.

![Figure 3. Sixteen ferries and the first thirty minutes. The blue frame is one ferry through the whole night. The orange frame is one minute for all ferries.](figs/03-en.svg)

Oliver laid his finger on the row of one ferry and went to the right. In each round there was a yellow square, because the pieces of a round fill the whole mile, so one of them must hold the ferry. The next round fills it again, and there is always a next round. In Oliver's sense the lamp does not go out, and this is true for each place where the anchor can lie.

What Oliver asked has a name. Write $X_n=1$ if minute $n$ is light for the ferry and $X_n=0$ if it is dark. One place of the anchor gives one whole row $X_1,X_2,X_3,\dots$ of numbers. The $X_n$ **converge almost surely** to a limit if the rows that settle down to this limit have together the chance $1$. A row of zeros and ones settles down to $0$ only if after some moment nothing but zeros comes. Here no row does this, so for the limit $0$ the chance is $0$, and it should be $1$.

## Alice reads down a column

Alice did not follow one ferry. She laid her finger on one late minute and went down. In minute 20 one ferry of the sixteen had light, and fifteen sat in the dark. In minute 408 it is one of 256. "If somebody wakes me at one late minute," she said, "I shall look out and see nothing, almost certainly."

Tell her how small a chance you call small, and she can say from which round on she keeps her word. For one in a thousand it is round 10, where one flash lights $1/1024$ of the mile, and all later flashes light less.

![Figure 4. The chance of light in each of the first 62 minutes. Each round makes it half as large. In Alice's sense the lamp goes out.](figs/04-en.svg)

This too has a name. First fix a distance. Then ask in each minute $n$ for the chance that $X_n$ is farther than this from the limit. If this chance goes to $0$, whatever distance was fixed, the $X_n$ **converge in probability** to the limit. A light minute is $1$ away from "dark" and a dark minute is $0$ away. So here one asks for the chance of light, and this goes to $0$.

So Oliver said no, Alice said yes, and both had read the same sheet of paper. How can that be? In a late minute only a few ferries have light, but in the next minute it is the turn of others, and in the course of a round it is the turn of all.

The other way round there is no such trouble. Suppose that almost every row settles down to $0$. Take a late minute $n$ and gather all the ferries that will still see light in it or after it. As $n$ grows, some of them drop out and nobody joins, and in the end nobody is left, except perhaps ferries whose places have together the chance $0$. So the chance of this group goes to $0$. This is the rule for shrinking events of tale 1.5: when a group only loses members, its chance goes to the chance of those who never leave. The ferries with light in minute $n$ itself are a part of this group. If Oliver is content, then Alice is too.

## A lamp that pleases Oliver

Is there a lamp with an end? Professor Abel took the candle and drew a second lamp. In minute $n$ it lights any piece of the mile that has the width $1/n^2$: the whole mile, then a quarter, a ninth, a sixteenth. The question is how much light it gives away in the whole of an endless night.

![Figure 5. The chances of light laid end to end. The first lamp adds one whole piece in each round. The second lamp never gets past 2.](figs/05-en.svg)

From minute 2 on we have $\frac1{n\cdot n}<\frac1{(n-1)\cdot n}=\frac1{n-1}-\frac1n$. If we add these differences, each $\frac1n$ is taken away once and given back once. For the first four minutes the sum is below $1+1-\frac14$, and for the first $n$ minutes it is at most $2-\frac1n$. So all the chances together are at most $2$.

Now think of the mean number of flashes that a ferry sees. It is the sum of the chances, as in Chapter 4, so it is at most $2$. If one ferry in a hundred saw flashes without end, then these ferries alone would pull the mean above $2$, and above any other number. The same holds for one in a million. So the ferries with flashes without end have together the chance $0$. For almost every place there is a last flash.

This gives a test. **If the chances to be off by more than a fixed distance have a finite sum, for each distance, then the numbers converge almost surely.** It is the first lemma of Borel and Cantelli from tale 2.5. The test works in one direction only. A finite sum promises an end. An infinite sum promises nothing: the first lamp has one and never goes out, but question 1 below has a lamp with an infinite sum that does go out.

## Arthur looks at the list

Arthur had noted each light, but he did not want to know which ferry had it. He kept a list of chances. For minute 408 it says: dark $255/256$, light $1/256$. The list of a lamp that is out says: dark $1$, light $0$. The two lists come nearer and nearer to each other, and that was good enough for Arthur.

His way asks for very little, and he showed this himself. He laid his coin on the glass table of the cabin. From above he saw heads. Oliver lay on the floor, looked up through the glass and saw tails.

![Figure 6. One coin on a glass table. The list from above and the list from below are the same, but the two people never see the same side.](figs/06-en.svg)

| | Heads | Tails |
|---|---:|---:|
| What Arthur sees from above | 1/2 | 1/2 |
| What Oliver sees from below | 1/2 | 1/2 |

They threw it all through the second hour. The lists agreed perfectly, and Arthur and Oliver did not agree once. Two numbers can have the same list and still be far apart each time. Oliver and Alice have to know both numbers for the same ferry on the same night, or they cannot say how far apart they are. Arthur can compare lists of things that happen in different towns.

For numbers of any size the list becomes the distribution function of Chapter 3: $F(x)$ is the chance to get at most $x$. The $X_n$ **converge in distribution** to $X$ if the values $F_n(x)$ go to $F(x)$ at each place $x$ where $F$ has no jump.

Why is a jump excused? The clock in the cabin was $\frac1n$ of a minute late on night $n$, so its lateness goes to $0$. But what is the chance to be late by at most $0$? It is $0$ on each night, because the clock is always a little late, and it is $1$ for a perfect clock. At $x=0$ the values never come near. At any other place they do: at $x=0.1$ they agree from night 10 on.

![Figure 7. The clock on nights 1, 2 and 5, and the perfect clock. Each line jumps from height 0 to height 1 and stays there, so the lines lie on each other at the top. At 0 the filled circle is the value of the perfect clock, and the open circle is the height that it leaves.](figs/07-en.svg)

## The road so far

![Figure 8. The three meanings, the strongest on the left. Two examples of this night stop the way back.](figs/08-en.svg)

The last arrow of the map needs a reason. If $X_n$ is nearly always close to $X$, then "$X_n$ is at most $x$" can differ from "$X$ is at most $x$" only if $X$ lies close to $x$ or if one of the rare bad cases happens. Where $F$ has no jump, $X$ has only a small chance to lie close to $x$. So the lists agree in the end.

::: {.verse}
**Three Passengers**

| Oliver follows one boat through the night
| And asks if there comes a last glimmer of light.
| Alice takes minutes as late as you please,
| And counts all the boats that the lamplight still sees.
| Arthur looks neither at boat nor at lamp:
| He reads lists of chances, safe out of the damp.
| If Oliver's right, so must Alice then be,
| And if she is right, Arthur's lists will agree.
| But the road does not always lead back, if you try:
| One lamp and one coin on a table say why.
:::

At twelve minutes to four, in minute 408, the cabin was golden for one moment. Oliver woke everybody up to say that he had said so. Then it was dark again, and Arthur threw his coin to find out whether it was time for breakfast. He threw it once more, because he did not like the answer, and then many times. At first heads led, then tails, and the longer he threw, the quieter the share of heads became. In which of the three ways does that come near to something?

## The mathematical secret

> Let $X_1,X_2,\dots$ and $X$ be random variables on one probability space.
>
> **Almost surely:** $\mathbb P\bigl(X_n\to X\bigr)=1$.
>
> **In probability:** $\mathbb P\bigl(|X_n-X|>\varepsilon\bigr)\to0$ for each $\varepsilon>0$.
>
> **In distribution:** $F_n(x)\to F(x)$ at each $x$ where $F$ has no jump.
>
> Almost surely implies in probability, and in probability implies in distribution. In general the way back is closed.
>
> **A test:** if $\displaystyle\sum_{n=1}^\infty\mathbb P\bigl(|X_n-X|>\varepsilon\bigr)<\infty$ for each $\varepsilon>0$, then $X_n\to X$ almost surely.

How to read the signs: "on one probability space" says that one act of chance, here the place of the anchor, fixes all the numbers at once. $X_n\to X$ says that the numbers $X_n$ come as near to $X$ as one likes and stay there. $\mathbb P(\dots)$ is the chance of what stands in the brackets. The Greek letter $\varepsilon$, epsilon, is the distance that one fixes first. $|X_n-X|$ is the distance between the two numbers. $F_n$ and $F$ are the distribution functions of $X_n$ and $X$. A sum that is $<\infty$ stays below some fixed number, however many terms one adds.

For the third way the $X_n$ need not live on one space, because only their lists are compared. If the limit is one fixed number, as "dark" was here, then the third way says as much as the second: the list of $X_n$ alone already tells the chance to be far from this number.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Almost sure convergence | One row of the squared paper, to the end of the night | Promise something about the whole future |
| Convergence in probability | One late column with few yellow squares | Promise something about one late moment |
| Convergence in distribution | Two lists side by side | Compare chances, also of things in different places |
| The lamp in rounds | Few ferries at a time, but in turn all of them | See why a column does not decide a row |
| The coin on the glass table | Heads above, tails below | See why equal lists do not make equal things |
| The test with the sum | Pieces that never get past 2 | Get from columns to rows after all |

## Think about it

1. A third lamp lights in minute $n$ the first $1/n$ of the mile, always from the left end. Does it go out in Oliver's sense?
2. In minute 1000 the first lamp is in round 9. What is the chance that this minute is light for the ferry?
3. On night $n$ a café gives a guest $n$ free cups with the chance $1/n$, and otherwise nothing. What is the mean number of cups? Does the number of cups go to $0$ in Alice's sense?

::: {.answers}
**Answers.** 1. Yes. A ferry that lies at the distance $d>0$ from the left end has no light as soon as $1/n < d$, and the distance $0$ itself has the chance $0$. The sum $1+\frac12+\frac13+\cdots$ is infinite, so the test does not help here. The test is enough, but it is not necessary. 2. Round 9 has the minutes 511 to 1022, and one flash lights $1/512$ of the mile. The chance is $1/512$. 3. The mean is $n\cdot\frac1n=1$ on each night. The chance to get anything at all is $1/n$ and goes to $0$, so the number of cups goes to $0$ in probability. A mean can stay large because of a rare and generous night.
:::

## History notes

**A limit with a name of its own.** In 1916 Francesco Paolo Cantelli published a paper whose Italian title means "the tendency to a limit in the sense of the calculus of probabilities". Cantelli had first worked on questions of astronomy. In 1903 he took a job as an actuary, a person who calculates for insurance and pensions, and he kept it until 1923, while he wrote on the foundations of probability. Then he became a professor, first in Catania, later in Naples and in Rome. The lemma that decides about the second lamp has his name beside that of Émile Borel.

*Source: MacTutor History of Mathematics, "Francesco Paolo Cantelli".*
