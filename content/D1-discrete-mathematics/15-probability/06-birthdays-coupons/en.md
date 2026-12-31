---
title: Twenty-Three Birthdays
form: 2
quote: "I am in one packet out of ten. I never said which ten."
by: "The mackerel cloud on a tea card"
---

The ninth of May had one cake and two names. Alice found it on Friday morning, when she copied the list for the baker: the captain of the ferry and the man who tunes the pianos were born on the same day of the year. And the baker had one cake tin.

The mayor's answer came within the hour. "Extraordinary! Twenty-three guests and three hundred and sixty-five days: that makes six chances in a hundred. Put it into the newspaper." By noon it was in the newspaper, under the words TWO MEN, ONE DAY. The piano tuner, to whom hardly anybody had spoken in thirty years, was greeted by nineteen people on his way to lunch, and one of them wanted to touch his sleeve.

Was it so extraordinary? Alice did not know. She only knew that for a chance one must first say what the cases are.

## Three guests and seven days

She took a small table: three guests, and only the day of the week on which each was born. Suppose that the seven days weigh the same, and that the guests are strangers in the sense of Wednesday. Then there are $7\cdot7\cdot7=343$ rows of three days, all of one weight. In how many of these rows do no two guests share a day?

The first guest can have any of the $7$ days. For the second, $6$ days are still free, and for the third $5$. That makes $7\cdot6\cdot5=210$ rows.

$$\frac{210}{343}=\frac77\cdot\frac67\cdot\frac57\approx0.612$$

So in the other $133$ rows, about $0.388$ of all, at least two guests share a day. It is easier to count the rows *without* a meeting, and to subtract from $1$, because a meeting can happen in so many ways.

![Figure 1. Three guests and seven days. Each guest leaves one free day less for the next one.](figs/01-en.svg)

With days of the year it works in the same way. The second guest has $364$ free days of $365$, the third $363$, and the twenty-third $343$:

$$\frac{365}{365}\cdot\frac{364}{365}\cdot\frac{363}{365}\cdots\frac{343}{365}\approx0.493$$

No factor is much below $1$, but there are many of them, and each makes the product a little smaller. The chance that all twenty-three have different days is about $0.493$. So the chance of a cake with two names is about $0.507$, a little more than one half.

| Guests | Pairs of guests | Chance of a shared birthday |
|---:|---:|---:|
| 10 | 45 | 0.117 |
| 20 | 190 | 0.411 |
| 22 | 231 | 0.476 |
| 23 | 253 | 0.507 |
| 30 | 435 | 0.706 |
| 50 | 1225 | 0.970 |

The chances are rounded. Twenty-three is the first number of guests with more than one half. With $366$ the chance is $1$, by the pigeonhole principle of Chapter 4, and with $365$ it is not quite.

![Figure 2. The chance of a shared birthday for 1 to 60 guests, and what the mayor had calculated. At 23 the curve has passed one half.](figs/02-en.svg)

## The mayor's question

And the mayor, with his six in a hundred? He had divided $23$ by $365$, about $0.063$. That is a true answer, but to another question: how many guests may one expect on *one day that was chosen beforehand*? If somebody had written "the ninth of May" on a wall last week, two guests born on that day would have been worth a newspaper. But nobody had chosen a day beforehand. Any day would have done, and any two guests.

Look at the pairs. The second guest can meet one other, the third can meet two, the twenty-third can meet twenty-two:

$$1+2+3+\dots+22=253$$

Each pair shares its day with the chance $\frac1{365}$, because whatever day the first one has, the second has one chance in $365$ to hit it. By the sum rule of Wednesday evening one may expect $\frac{253}{365}\approx0.693$ pairs. Why is this more than the chance $0.507$? At some tables there are two or three such pairs. The expectation counts all of them, and the chance counts such a table only once.

![Figure 3. Left: one guest and the 22 others. Right: all 253 pairs of 23 guests.](figs/03-en.svg)

::: {.verse}
**One Tin, Two Names**

| The baker has one cake tin, round,
|     The list has twenty-three.
| On May the ninth two names were found
|     Where one was meant to be.
|
| "How strange!" the mayor wrote. "How rare!
|     Six chances in a hundred!"
| But Alice counted pair by pair,
|     And saw where he had blundered.
|
| For any two may share a date,
|     And any day will do.
| So do not call it luck or fate
|     When one cake serves for two.
:::

The calculation is made for a tidier world than ours. Real birthdays do not fall equally on all days of the year. One can prove that unequal days make a meeting more likely, not less, and we take that on trust here. We have left out the twenty-ninth of February. And if there are twins at the table, the guests are not independent, and the numbers do not hold.

## The tenth cloud

The keeper drank to the health of both men, in tea. In each packet of her tea there is a card with a cloud on it, one of ten kinds. For years she has had nine kinds, in a frame with a hole. The card with the mackerel cloud was missing.

Suppose that a packet has each kind of card with the chance $\frac1{10}$, and that the packets are independent. In the cupboard stood ten packets. "One in ten, and ten packets," said Oliver. "So it's in there."

"An open packet has to be drunk," said the keeper. "One cup from each, that's the rule of the house."

How sure could he be? The mackerel card is missing from all ten with the chance $0.9^{10}\approx0.349$. For exactly two of them, choose the two packets, $45$ ways as in Chapter 2. Each way weighs $0.1^2\cdot0.9^8$, because two packets have the card and eight have not.

| Mackerel cards in ten packets | Ways | Weight of one way | Chance, rounded |
|---:|---:|---:|---:|
| 0 | 1 | $0.9^{10}$ | 0.349 |
| 1 | 10 | $0.1\cdot0.9^9$ | 0.387 |
| 2 | 45 | $0.1^2\cdot0.9^8$ | 0.194 |
| 3 | 120 | $0.1^3\cdot0.9^7$ | 0.057 |
| 4 or more | | | 0.013 |

This list, with a weight for each number of hits, is called the **binomial distribution**. One may expect $10\cdot0.1=1$ mackerel card, and still there is none in more than one cupboard out of three.

![Figure 4. Mackerel cards in ten packets. None and one are the likely results, and the mean is 1.](figs/04-en.svg)

There was none in this one. Oliver had drunk ten cups, and the grocer was just about to close.

How many packets does one need, on average, until the card comes? Give each packet a mark, as the hats had: $1$ if it must be opened, $0$ if not. The sum of the marks is the number of opened packets, and the mean of a mark is its chance. The first packet must be opened in any case: $1$. The second only if the first one failed: $0.9$. The third only if both failed: $0.9\cdot0.9=0.81$. By the sum rule

$$1+0.9+0.81+0.729+\dots=10$$

Why ten? Call the sum $S$. If you multiply it by $0.9$, each number becomes the next one, and only the $1$ at the beginning is lost. So $0.9\cdot S=S-1$, and $S=10$. (This sum has no end. That one may calculate with it like that, and that the sum rule still holds, we take on trust until Volume P1.) With the chance $\frac1{10}$ the mean waiting time is ten packets. With the chance $\frac16$, for a six on a die, it is six throws.

![Figure 5. The chance that the first, second, third packet must be opened. All bars together make 10. The picture stops at 30.](figs/05-en.svg)

"Then it's due now," said Oliver at the eleventh cup. It was not. The packets know no more than the coin did. Whoever has opened ten in vain has ten more before him, on average.

It was the fourteenth packet, and three o'clock in the morning. More than thirteen are necessary with the chance $0.9^{13}\approx0.254$, about one time in four.

## The whole frame

And how many packets does it take to fill the whole frame from the start? The first packet always has a new card. With one card in hand, the next packet brings a new one with the chance $\frac9{10}$. That is a waiting time as before, with $q=\frac9{10}$ in the place of $\frac1{10}$, so its mean is $\frac{10}9$. Then comes $\frac{10}8$, and so on down to the last gap, which alone takes $10$:

$$\frac{10}{10}+\frac{10}9+\frac{10}8+\dots+\frac{10}2+\frac{10}1\approx29.29$$

The first five cards cost about $6.5$ packets, the last five almost $23$. Compare this with the first double. Among $5$ packets there is more likely than not some card twice, and the full set takes about $29$. For the days of the year the two numbers are $23$ guests for a double, and about $2365$ if each day is to have its cake.

## The road so far

![Figure 6. From a cake with two names to a frame without a hole.](figs/06-en.svg)

The baker had long finished his part. He wrote both names on one cake, one of them round the edge. The cloud was in the frame, and on the back of the empty packet stood:

::: {.verse}
**The First Double and the Last Gap**

| With twenty-three the chance is more
|     Than half that two will share,
| For each who comes in at the door
|     May match the others there.
|
| But if each day must have a guest,
|     The last will cost you dear:
| When only one is left, the rest
|     Come round again all year.
|
| Nine clouds were quick to come to tea.
|     The tenth has, every day,
| One chance in ten, and it won't be
|     More likely for delay.
:::

After fourteen cups of tea Oliver lay in bed with his eyes wide open and listened to his heart, which was in a hurry. One letter was still unanswered. By eight o'clock the mayor needed a plan for the head table: a list that says, for each two guests, what they are to talk about, so that nobody is bored. Oliver had tried eleven plans in his head, and he was not content with one of them. Did a good one exist at all?

## The mathematical secret

> **Birthdays:** if $n$ independent guests have one of $N$ equally likely days each, then
>
> $$P(\text{all different})=\frac{N(N-1)\cdots(N-n+1)}{N^n}$$
>
> and the expected number of pairs with a common day is $\binom n2\cdot\frac1N$.
>
> **Binomial distribution:** in $n$ independent trials, each with the chance $q$ of success, the number $X$ of successes has
>
> $$P(X=k)=\binom nk q^k(1-q)^{n-k},\qquad E(X)=nq$$
>
> **Waiting time:** for $0<q\le1$, the mean number of trials up to and including the first success is $\frac1q$.
>
> **Full set:** to collect all of $n$ equally likely kinds takes on average $n\left(1+\frac12+\frac13+\dots+\frac1n\right)$ trials.

How to read the signs: $\binom n2$ is the number of pairs among $n$ things, and $\binom nk$ the number of ways to choose $k$ of them. $P$ and $E$ are chance and expectation as before. For the full set, the waiting times from one new kind to the next have the means $\frac nn,\frac n{n-1},\dots,\frac n1$, and the sum rule adds them. For $N=365$ the number $n=23$ is the smallest one with $P(\text{all different})<\frac12$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Count the other side | Free days for the next guest | The chance of "at least one meeting" |
| Pairs, not guests | 253 lines among 23 points | Why coincidences are common |
| A day chosen beforehand | A date on a wall | To notice which question is asked |
| Binomial distribution | Ten packets in a cupboard | How often something happens in n trials |
| Mean waiting time | $1+0.9+0.81+\dots=10$ | One in ten needs ten, on average |
| Full set | The last hole in the frame | The last pieces cost the most |

## Think about it

1. Four guests are born on days of the week that weigh the same. What is the chance that at least two share a day?
2. Oliver asks: "How likely is it that one of the *other* twenty-two has the same birthday as I?" Is it $0.507$ too?
3. How many times must you throw a die, on average, until each of the six numbers has come at least once? Which part of it is the wait for the last number?

::: {.answers}
**Answers.** 1. All different: $\frac77\cdot\frac67\cdot\frac57\cdot\frac47=\frac{120}{343}\approx0.350$. So at least two share a day with the chance of about $0.650$. 2. No. Now one of the two is fixed, and only $22$ pairs count. The chance is $1-\left(\frac{364}{365}\right)^{22}\approx0.059$. 3. $6\left(1+\frac12+\frac13+\frac14+\frac15+\frac16\right)=14.7$ throws. The last number takes $6$ of them.
:::

## History notes

**An album with 980 gaps.** The sticker album for the football World Cup of 2026 has places for $980$ different stickers. If all kinds came equally often, and you bought them one by one and never swapped, the formula of this tale would give $980\left(1+\frac12+\dots+\frac1{980}\right)$, about $7316$ stickers. In June 2026 three researchers studied with a computer what swapping does, with observations from swapping meetings in the Brazilian city of Natal. With strict rules for the rare stickers, the collectors needed more packets. If those who were nearly done gave away doubles to help others, the unlucky ones needed far fewer.

*Source: Alvarenga, Costa and Rennó-Costa, arXiv 2606.10330, 2026, for the album and the swapping. The number 7316 is our own calculation.*
