---
title: A Weight for Each Morning
form: 2
quote: "On Sundays I decide the weather. I have had no training."
by: "The red die"
---

The mayor wanted the answer in one word, and he had enclosed a stamped envelope to put it in. On Saturday, as every year, the whole city would have breakfast on the longest of its bridges, with six hundred chairs, four hundred eggs and a brass band. *Will it rain on Saturday?* he wrote. *Yes or no, by return of post.*

It was Monday, and the letter lay on the kitchen table of the weather house, on the hill behind the city. The keeper of the weather house walked round it. If she wrote "no" and it rained, six hundred people would sit there in the wet and think of her. If she wrote "yes" and the sun shone, they would stay at home and think of her too. And she would not have been honest either way, because she did not know. So she had asked Professor Abel to come up the hill, and he had brought Alice and Oliver.

Oliver saw no difficulty. "Either it rains or it doesn't," he said. "That is two things, so it's one half for each."

"Either the bridge is carried off by ducks on Saturday, or it isn't," said the keeper. "Is that one half as well?"

Oliver looked out of the window at the bridge, and then for some time at the ducks.

## One kilogram of mornings

Two things can happen, and still one of them may be much heavier than the other. The keeper had a book that showed it. Each morning at seven she put her head out of the window and wrote one word: sun, cloud, fog or rain. If the morning was two of these at once, she wrote the one that stands later in this list, so each morning had one word and no more. That Monday the book had reached a round number, one thousand mornings.

| Word | Mornings | Bag of sand |
|---|---:|---:|
| sun | 400 | 0.4 kg |
| cloud | 300 | 0.3 kg |
| fog | 200 | 0.2 kg |
| rain | 100 | 0.1 kg |
| **All** | **1000** | **1 kg** |

Alice fetched dry sand and the kitchen scales. For each morning in the book she weighed out one gram, and she filled it into four bags, one bag for each word. So the bags held one kilogram together, because a thousand grams are a kilogram.

![Figure 1. One kilogram of sand, divided into four parts. The width of each part is its weight.](figs/01-en.svg)

The things that can happen are called **outcomes**. They must be named in such a way that on each morning one of the names fits, and only one. The number on the bag is the **weight** of the outcome. No weight is less than $0$, and all of them together make $1$. A finite list of outcomes with such weights is a **finite probability space**. The name is long, and what it names here is a kitchen shelf with four bags. The weight of an outcome is also called its **probability**, or its chance.

So the keeper had a number for the mayor: the chance of rain was $0.1$, or one in ten. Two things have to be said about it before it goes into an envelope. The count is exact, one hundred mornings in a thousand. But that next Saturday is a morning like those in the book, as if we picked one gram out of the kilogram with our eyes shut, is a belief. This belief makes the number an estimate. The rules for working with weights cannot tell you where the weights come from. They tell you what follows once you have accepted them.

## A question is a basket

Rain was not the only worry. Fog makes the rolls soft too. Will the rolls get damp? On a morning with fog or rain the answer is yes, and on the others it is no. So put those two bags into a basket and hang the basket on the scales:

$$P(\text{damp})=0.2+0.1=0.3$$

A question to which each outcome says yes or no picks out some of the outcomes. Such a collection of outcomes is called an **event**. Its probability is the sum of the weights in it, and it is written with a $P$.

![Figure 2. The event "the rolls get damp" holds two outcomes. The bags that stay on the shelf weigh the rest of the kilogram.](figs/02-en.svg)

The empty basket weighs $0$: it is the question that no morning answers with yes. The basket with all four bags weighs $1$. And whatever is not in the basket is still on the shelf, so the chance that the rolls stay crisp is

$$P(\text{not damp})=1-0.3=0.7$$

The event "not $A$" is called the **complement** of $A$. This little sum is worth remembering. Sometimes the basket holds a hundred bags and the shelf only one, and then it is much less work to weigh the shelf.

## The Sunday forecast

On Sundays the keeper sleeps late. Her predecessor had made an arrangement for that. The milkman throws two dice on the doorstep, a red one and a blue one, adds the two numbers, and looks up the forecast on a card beside the door. The card has eleven lines, from $2$ to $12$. At $2$ it says *snow*, at $7$ it says *fog*, and at $12$ it says *frogs*. The forecast goes into the Sunday paper, and for twenty years the city had wondered why there was so much fog in it.

Oliver counted the lines. There were eleven sums, so he gave each of them one eleventh. Then frogs would be in the paper about once in eleven Sundays, and Alice thought that somebody would have mentioned it.

She did not begin with the card. She began with the dice. A die is a cube, and as far as anybody can see or feel, its six faces are alike. The red die takes no notice of the blue one. So there are $6\cdot6=36$ pairs of a red number and a blue number, and there is no reason to give one of these pairs more weight than another. Each gets $\frac1{36}$. This too is a belief, but it rests on the shape of a cube and not on a thousand mornings.

![Figure 3. The 36 pairs of the two dice, with the sum in each square. The six squares with the sum 7 are blue.](figs/03-en.svg)

When all weights are equal, you need no scales. You may count. For each event $A$,

$$P(A)=\frac{\text{number of outcomes in }A}{\text{number of all outcomes}}$$

The sum $7$ stands in six squares, from $1+6$ to $6+1$, so fog has the chance $\frac6{36}=\frac16$. The sum $12$ stands in one square, and frogs have the chance $\frac1{36}$.

| Sum | 2 or 12 | 3 or 11 | 4 or 10 | 5 or 9 | 6 or 8 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| Squares for each of the sums | 1 | 2 | 3 | 4 | 5 | 6 |

Oliver wanted to see it for himself, and threw the dice ten times. There were two fogs, no snow, and a frog. That proved nothing for anybody. In ten throws nearly everything can happen, and the squares had been counted without a throw.

![Figure 4. The weights of the eleven sums. The dashed line is the one eleventh of Oliver.](figs/04-en.svg)

One may use the eleven sums as outcomes, if one likes. They are a finite probability space with the weights of Figure 4, and these add up to $\frac{36}{36}$. Only the weights are not equal, and so one may not count lines. It was the same with the one half for rain. Oliver had counted the names, and had not asked what each of them weighs.

::: {.verse}
**The Sunday Forecast**

| On Sundays, while the keeper sleeps,
|     The milkman rolls the sky:
| Two dice go rattling down the step,
|     And no one asks them why.
|
| A two brings snow, a twelve brings frogs,
|     And both of them are rare:
| Of thirty-six, the snow has one,
|     The frogs one other square.
|
| But fog is seven, and for fog
|     Six squares are set aside,
| From one and six to six and one.
|     So fog goes far and wide.
:::

## The bell and the gong

At the foot of the card there was something in small print. *For a double, ring the bell. For ten or more, beat the gong.* How often, asked the keeper, was she woken?

A double, which is the same number on both dice, stands in $6$ squares. Ten or more stands in $3+2+1=6$ squares. Oliver added them and got $12$. But when both dice show $5$, or both show $6$, the milkman rings with one hand and beats with the other. These two squares are in both baskets, and Oliver had weighed them twice.

![Figure 5. The doubles have a blue frame and the sums from 10 are orange. Two squares are both.](figs/05-en.svg)

So take them away once. The keeper is woken with the chance

$$\frac6{36}+\frac6{36}-\frac2{36}=\frac{10}{36}$$

In the same way for any two events $A$ and $B$: add the two chances, and subtract the chance that both happen. If the two events have no outcome in common, they are called **mutually exclusive**, and there is nothing to subtract. That is why fog and rain could simply be added. If you do not know how much two events have in common, the plain sum is still useful, because the true chance is never larger than this sum. For the bell and the gong it says: no more than $\frac{12}{36}$.

"Not" helps with the dice too. How large is the chance of at least one $6$? The squares without any $6$ are $5\cdot5=25$, so it is

$$1-\frac{25}{36}=\frac{11}{36}$$

At four o'clock the keeper wrote "One in ten" and closed the envelope. The answer came with the evening post. The mayor thanked her for three words, and asked which of them was the yes.

## The road so far

![Figure 6. From a question about the morning to a number.](figs/06-en.svg)

Nobody at the table knew whether it would rain on Saturday. Still, they had been able to list what may happen, to give each outcome its weight, and to add. Professor Abel put the four bags back on the shelf, and Alice wrote on the envelope of the mayor:

::: {.verse}
**The Shelf**

| List all the ways the day may end,
|     And give a weight to each.
| No weight may be below a nought,
|     And one is what they reach.
|
| A question picks out some of them:
|     Add these, and you are through.
| If two such questions share a way,
|     Don't count its weight for two.
|
| Where every way has equal weight,
|     To count the ways is right.
| But next to seven, twelve is thin,
|     And two is just as light.
:::

While they were drinking tea, the barometer on the wall made a small sound, and its needle went down. The keeper looked at it and pulled her cardigan closer. In the book, rain had one morning in ten. Is it still one in ten, once you have seen that needle?

## The mathematical secret

How to read the signs: $\Omega$ is the shelf with all outcomes, and $\omega$ is one bag on it. $\omega\in A$ says that the outcome $\omega$ is in the event $A$. $A\subseteq B$ says that every outcome of $A$ is also in $B$. The large $\sum$ is an order to add: with $\omega\in A$ below it, you add one weight for each outcome in $A$. $A\cup B$ is the event that $A$ or $B$ happens, or both, and $A\cap B$ is the event that both happen. $\lvert A\rvert$ is the number of outcomes in $A$, and $\varnothing$ is the empty basket.

> A **finite probability space** is a finite set $\Omega$ of outcomes with a weight $p(\omega)\ge0$ for each outcome $\omega$, such that all the weights add up to $1$.
>
> An **event** is a subset $A\subseteq\Omega$, and $P(A)=\displaystyle\sum_{\omega\in A}p(\omega)$.
>
> **Equal weights:** $P(A)=\dfrac{\lvert A\rvert}{\lvert\Omega\rvert}$.
>
> **Rules:** $P(\varnothing)=0$, $P(\Omega)=1$, and $P(\text{not }A)=1-P(A)$. If $A\subseteq B$, then $P(A)\le P(B)$.
>
> $$P(A\cup B)=P(A)+P(B)-P(A\cap B)\le P(A)+P(B)$$

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Finite probability space | Four bags that weigh one kilogram | Say what can happen, and how much each case weighs |
| Event | A basket with some of the bags | Turn a question into a sum |
| "Not" | What stays on the shelf | Count the smaller part |
| Equal weights | The 36 squares of two dice | Count, and no scales are necessary |
| Sums of two dice | Fog has six squares, frogs have one | A warning: names are not always equally heavy |
| Two events together | The bell and the gong | Add, and subtract what was counted twice |

## Think about it

1. Two coins are thrown. Oliver says that there are three outcomes, "two heads", "two tails" and "one of each", so each has the chance $\frac13$. What is right in this, and what is wrong?
2. With the two dice, what is the chance that the numbers differ?
3. Next year the keeper wants to write "drizzle" as well, and will take $40$ mornings from "rain" and $30$ from "fog" for it. Which weights change in a book of the same thousand mornings? What happens to $P(\text{damp})$, if drizzle counts as damp?

::: {.answers}
**Answers.** 1. One may take these three as outcomes, but they do not weigh the same. The four pairs of a first and a second coin weigh $\frac14$ each, and "one of each" holds two of them. So the weights are $\frac14$, $\frac14$ and $\frac12$. 2. Six squares are doubles, so it is $1-\frac6{36}=\frac56$. 3. Rain becomes $0.06$, fog becomes $0.17$, and drizzle gets $0.07$. The sum is still $1$. $P(\text{damp})=0.17+0.07+0.06=0.3$ stays as it was, because the same mornings are damp.
:::

## History notes

**Three dice and a patient man.** In the seventeenth century, dice players were puzzled by three dice. The sums $9$ and $10$ can each be made from six triples, for example $9$ from $1$, $2$, $6$. And still, wrote Galileo, long observation had made the players consider $10$ better than $9$. He found the reason on paper. A triple of three different numbers comes in six ways, a triple with two equal numbers in three ways, and one with three equal numbers in one way. So of the $216$ throws, $27$ give the sum $10$ and $25$ give the sum $9$. The six triples are not equally heavy.

*Source: Galileo, "Sopra le scoperte dei dadi", English translation on the page of the University of York, "Galileo and dice".*

**Forty per cent.** The weather service of the United States gives a "probability of precipitation" with its forecasts. An office in Georgia explains what "chance of rain 40 percent" means. It does not mean rain during $40$ per cent of the time or over $40$ per cent of the area. It is the probability that the place of the forecast gets at least $0.01$ inch of rain. The event is named first, and then it gets its weight.

*Source: National Weather Service, Peachtree City, "Explaining Probability of Precipitation", opened on 31 December 2026.*
