---
title: Which Card Is It?
form: 2
quote: "First they bought six hooks from me, and now six drawing pins. I should like to know what they do in there."
by: "The ironmonger of the town"
---

Oliver had a system. He emptied the basket on the long table of the lot house, forty-one letters in all, and sorted them by what they were about. If a letter spoke of lots, it went to the left, because lots are binomial, or so he thought. If it spoke of raisins or stars, it went to the right, because raisins are Poisson. Whoever was waiting for something came into the middle. Twenty minutes later there were three neat piles, and he bet the washing-up on them.

Meanwhile Alice had pinned six cards to the wall, one for each law of the last weeks. On each of them she had drawn an example with small numbers.

![Figure 1. The six cards on the wall. Most of the small pictures come from the teacup.](figs/01-en.svg)

The clerk of the urn walked once along the table. She contradicted nobody. She only pulled five letters out of the left pile and laid them side by side.

## One urn, five questions

| Lantern Street asks | Possible answers | Card |
|---|---|---|
| Does the crown come to us tomorrow? | 0 or 1 | $\operatorname{Ber}(\frac1{50})$ |
| How many crowns do we get in 30 mornings? | 0 to 30 | $\operatorname{Bin}(30,\frac1{50})$ |
| On which morning do we get the first? | 1, 2, 3 and so on | $\operatorname{Geom}(\frac1{50})$ |
| And on which morning the third? | 3, 4, 5 and so on | $\operatorname{NegBin}(3,\frac1{50})$ |
| How many of the seven crown bearers are from our street? | 0 to 7 | $\operatorname{Hyp}(500,10,7)$ |

All five letters were about the same ten lots in the same urn, and yet they needed five different cards. (The first card is new on the wall, but not in the chapter. The law of a single Bernoulli trial, with 1 for a success and 0 for a failure, is written $\operatorname{Ber}(p)$.)

The pile on the right was no better. On its top lay this letter: "In my bowl there are 6 raisins and 4 nuts. I take three things with my eyes closed. How many raisins do I get?" That is a handful from which nothing goes back, just as with the seven bearers. Its card is $\operatorname{Hyp}(10,6,3)$ and not Poisson.

So neither the urn nor the raisin decides. What decides is how one draws and what one counts: which trials there are, what chances they have, and whether they influence each other. This description is called the **model**. A law belongs to a model and not to a thing. Oliver tipped all three piles back into the basket.

## What stands on the cards

Before the second attempt, Alice completed the cards. She wrote on each the question that it answers, and the two numbers that we know from this chapter.

| Card | Its question | Mean | Variance |
|---|---|---:|---:|
| $\operatorname{Ber}(p)$ | Does it happen this time? | $p$ | $p(1-p)$ |
| $\operatorname{Bin}(n,p)$ | How many successes in $n$ trials? | $np$ | $np(1-p)$ |
| $\operatorname{Geom}(p)$ | On which trial comes the first success? | $\frac1p$ | $\frac{1-p}{p^2}$ |
| $\operatorname{NegBin}(r,p)$ | On which trial comes success number $r$? | $\frac rp$ | $\frac{r(1-p)}{p^2}$ |
| $\operatorname{Hyp}(N,K,n)$ | How many of $K$ marked lots are in a handful of $n$ from $N$? | $n\frac KN$ | $n\frac KN(1-\frac KN)\frac{N-n}{N-1}$ |
| $\operatorname{Poisson}(\lambda)$ | How many rare things come in one stretch of time or space, if $\lambda$ come on average? | $\lambda$ | $\lambda$ |

Only the variance in the fourth line is new. Success number $r$ comes after $r$ waits. The urn has no memory, so these waits are independent, and their variances add up.

## Three questions

Now each letter was asked the same three questions, in this order.

**What is fixed?** Sometimes the end of the count is fixed: ten rolls, one handful, one evening. Then we count the successes up to this end. Sometimes the number of successes is fixed, and we count the trials until we have them. The words of a letter are a bad guide here. "How many rolls until the first six?" begins with "how many", and yet it is a wait.

![Figure 2. The same strip of mornings, once read up to a fixed morning and twice up to a fixed crown.](figs/02-en.svg)

**Do we know how many trials there are?** With ten rolls we do. But nobody can say how many stars might fall tonight. If there are very many possible trials, each with a tiny chance, and we know only the mean, then we look at the Poisson card. (A letter that waits has no fixed number of trials and skips this question.)

**Has each trial the same chance, whatever the others bring?** This asks for two things. The chance must not change from trial to trial, and no trial may influence another. If the lot goes back and the urn is stirred, both are true. In a handful each lot changes the chances of the next one, and we look at the hypergeometric card. If the trials disturb each other in some other way, there may be no card at all. This question can hardly ever be answered from the letter alone. One has to assume something, and one should say so.

![Figure 3. The way of a letter through the three questions. The last question is the same for all letters, and one exit has no card.](figs/03-en.svg)

| The letter | What is fixed | Card | Mean |
|---|---|---|---:|
| I roll a die ten times. How many sixes do I get? | 10 rolls | $\operatorname{Bin}(10,\frac16)$ | 1.67 |
| At each cast I catch a fish with the chance $\frac18$. How long until the first? | 1 fish | $\operatorname{Geom}(\frac18)$ | 8 |
| I need three sixes. On which roll do I have them? | 3 sixes | $\operatorname{NegBin}(3,\frac16)$ | 18 |
| I take three things from the bowl with raisins and nuts. | 3 things at once | $\operatorname{Hyp}(10,6,3)$ | 1.8 |
| On average four moths come to my lamp in the evening. How many today? | one evening | $\operatorname{Poisson}(4)$ | 4 |

The angler must assume that no fish tells the others about his hook. The owner of the lamp must assume that his moths do not all come out of the same wardrobe.

::: {.verse}
**Sorting**

| Don't look at the raisins, don't look at the crown,
|     Don't look at the stars or the post.
| Ask first what was settled before you sat down,
|     The end, or the hits you want most.
|
| Then ask if the number of trials is known,
|     Or only the mean, and no more.
| Then ask if each trial goes its way alone,
|     With the same chance as those gone before.
:::

## The same rolls, read twice

Two of the letters in the table speak of sixes, and Alice laid them on top of each other. One counts sixes in ten rolls, the other counts rolls up to the third six. Take one strip of ten rolls. If there are at least three sixes on it, then the third six has come by roll ten. And if the third six has come by roll ten, there are at least three on the strip. These are two sentences about one event.

![Figure 4. One strip of ten rolls. The upper reader counts the sixes, and the lower one waits for the third.](figs/04-en.svg)

So two different cards must give the same number. The binomial card says:

| Sixes in ten rolls | 0 | 1 | 2 | 3 or more |
|---|---:|---:|---:|---:|
| Chance | 0.1615 | 0.3230 | 0.2907 | 0.2248 |

And the negative binomial card says:

| Third six on roll | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Chance | 0.0046 | 0.0116 | 0.0193 | 0.0268 | 0.0335 | 0.0391 | 0.0434 | 0.0465 |

The eight numbers of the second table add up to 0.2248. To wait for the third six and to count the sixes are two ways to read the same rolls.

## Doors between the cards

The cards are related in other ways too. A Bernoulli trial is a binomial law with $n=1$. A geometric law is a negative binomial one with $r=1$. These two doors are always open, and nothing is lost on the way.

Two more doors lead to a card that is simpler and only nearly right. If the handful is a small part of the urn, we may pretend that the lots go back. If the trials are many and the chance is small, we may forget everything but the mean. For the seven bearers and Lantern Street we can go through both:

| Bearers from Lantern Street | $\operatorname{Hyp}(500,10,7)$ | $\operatorname{Bin}(7,\frac1{50})$ | $\operatorname{Poisson}(0.14)$ |
|---|---:|---:|---:|
| none | 0.8674 | 0.8681 | 0.8694 |
| one | 0.1254 | 0.1240 | 0.1217 |

Only the first column is exact. The binomial card forgets that a lot which has been drawn is missing from the urn. The Poisson card also forgets that there were only seven draws, and keeps nothing but the mean, $7\cdot\frac1{50}=0.14$. For the bowl with raisins and nuts both doors are shut, because three of ten is no small part, and $\frac6{10}$ is no small chance.

![Figure 5. The six cards and their doors. A dashed arrow leads to a law that is only nearly right. The blue double arrow joins two different laws that can answer the same question.](figs/05-en.svg)

## A letter without a card

One letter was left. "How many different streets will be king this month?"

Oliver liked it at once. There are 50 streets, and each of them gets at least one crown in 30 mornings with the chance $1-(\frac{49}{50})^{30}\approx0.455$. So the number of trials is fixed, the chance is always the same, and the card is $\operatorname{Bin}(50,0.455)$ with the mean 22.7. He bet once more. The clerk put her finger on the end of his table.

| Different streets in a month | up to 20 | 21 to 25 | 26 to 30 | more than 30 |
|---|---:|---:|---:|---:|
| By the binomial card | 0.265 | 0.520 | 0.201 | 0.014 |
| Exact | 0.111 | 0.829 | 0.060 | 0 |

According to the card, more than 30 streets are king in some months. But a month has only 30 mornings. Oliver had read only half of the third question. The chance is the same for all streets, but not whatever the others do: a morning on which one street is king is lost for the 49 others. It is not a handful either, for the same street can come twice.

![Figure 6. The number of different streets in a month. The bars are exact, and the marks belong to the wrong card.](figs/06-en.svg)

There is no card for this letter. The exact line was calculated by a computer, one morning after the other: if $j$ different streets have been king so far, the next morning brings a new one with the chance $\frac{50-j}{50}$. Yet not everything was wrong. The mean of 22.7 is right, because means may be added without independence. So if no card fits, one goes back to the beginning of the chapter, to the strips and to the sums of small means.

By evening the basket was empty, and Oliver had two evenings of washing-up in front of him.

On the next morning he was not on the bench. He had not gone there for days, since the urn does not notice who is sitting and who is not. He stood in the kitchen, up to his elbows in the water, when somebody knocked and called out the name of a sailor. It took him a moment to remember that he was the sailor. It was the 47th morning since he had taken over the lot. About 9 people in 100 are king by then, and nobody in the lot house looked for a reason. The man with the cushion, who by now had 946 strokes on the wall, shook his wet hand.

The crown slid down to his ears. A king may leave the baking to his street, and Lantern Street baked. But he may not pass on lost bets, as it turned out, and so on that evening one could see a king with a dishcloth. At nine the gong struck, as on every evening, and the crown went back to its hook in the lot house.

## The road so far

![Figure 7. The steps of this tale, from the three piles to the empty basket.](figs/07-en.svg)

::: {.verse}
**The King in the Kitchen**

| He sat on the bench for some forty long days,
|     Then thought that he might as well stop.
| The urn doesn't notice who goes and who stays,
|     And his lot came along to the top.
|
| It wasn't his due, and it wasn't a prize
|     For polishing boots till they shine.
| The crown was, as ever, the wrong sort of size,
|     And the gong took it off him at nine.
:::

The next morning there was a knock again. The clerk had come to ask for her one free evening of the year, and somebody would have to stay with the crown until the morning. There was rice in the cupboard, she said, and a die somewhere, and the six cards were still on the wall. How well do the cards fit when one stops calculating and begins to throw?

## The mathematical secret

> **The six laws.** Let $q=1-p$. For the values $k$ that are possible in each case,
>
> $$\begin{aligned}\operatorname{Ber}(p):&\quad\mathbb{P}(X=1)=p,\ \ \mathbb{P}(X=0)=q\\ \operatorname{Bin}(n,p):&\quad\mathbb{P}(X=k)=\binom nk p^kq^{n-k}\\ \operatorname{Geom}(p):&\quad\mathbb{P}(X=k)=q^{k-1}p\\ \operatorname{NegBin}(r,p):&\quad\mathbb{P}(X=k)=\binom{k-1}{r-1}p^rq^{k-r}\\ \operatorname{Hyp}(N,K,n):&\quad\mathbb{P}(X=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}\\ \operatorname{Poisson}(\lambda):&\quad\mathbb{P}(X=k)=e^{-\lambda}\lambda^k/k!\end{aligned}$$
>
> **Open doors.** $\operatorname{Ber}(p)=\operatorname{Bin}(1,p)$ and $\operatorname{Geom}(p)=\operatorname{NegBin}(1,p)$.
>
> **Doors in the limit.** $\operatorname{Hyp}(N,K,n)$ tends to $\operatorname{Bin}(n,p)$ if $n$ is fixed, $N\to\infty$ and $\frac KN\to p$. $\operatorname{Bin}(n,p)$ tends to $\operatorname{Poisson}(\lambda)$ if $n\to\infty$ and $np\to\lambda$.
>
> **Count and wait.** In a row of trials let $X_n$ be the number of successes in the first $n$, and $T_r$ the trial with success number $r$. Then $\{X_n\ge r\}=\{T_r\le n\}$, and so
>
> $$\mathbb{P}(X_n\ge r)=\mathbb{P}(T_r\le n)$$

How to read the signs: the braces mean an event, so $\{T_r\le n\}$ is everything that can happen so that success number $r$ comes by trial $n$. This equality holds for each row of trials, even if they are not independent. Only for the two cards one needs independent trials with the same chance. The formulas are those of the five tales before.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A law belongs to a model | One urn, five letters, five cards | Not to choose by the words of a story |
| First question | A strip with an end, or a strip up to a crown | Tell counting from waiting |
| Second question | Moths of which only the mean is known | Find the Poisson card |
| Third question | Does the lot go back? | Tell independent trials from a handful |
| Count and wait | Two readers of the same ten rolls | Change a wait into a count that ends |
| No card | 31 different streets in 30 mornings | Look at what the card allows |

## Think about it

1. Which card belongs to each count? The number of hearts in a hand of 5 from 52 cards, of which 13 are hearts. The number of tosses of a fair coin up to the first head. The number of heads in 20 tosses.
2. A fair coin is tossed until the second head comes. What is the chance that this takes more than five tosses? Use a count instead of the wait.
3. A count has the mean 4 and the variance 4. Oliver says it must be $\operatorname{Poisson}(4)$. Look at $\operatorname{NegBin}(2,\frac12)$ and answer him.

::: {.answers}
**Answers.** 1. $\operatorname{Hyp}(52,13,5)$, $\operatorname{Geom}(\frac12)$ and $\operatorname{Bin}(20,\frac12)$. 2. More than five tosses are needed if the first five have at most one head. Of the 32 strips one has no head and five have one, so the chance is $\frac6{32}=\frac3{16}$. 3. For $\operatorname{NegBin}(2,\frac12)$ we have $\frac1p=2$, so the mean is $2\cdot2=4$ and the variance is $2\cdot\frac12\cdot4=4$ as well. So these two numbers do not settle it. The smallest value helps: the second success never comes before trial 2, while a Poisson count can be 0.
:::

## History notes

**Older than its name.** The law of a handful without return is older than its name by almost three hundred years. It is the solution of a problem that Christiaan Huygens printed in 1657 in his small book on games of chance, and Jacob Bernoulli and Abraham de Moivre later solved the general case. The name "hypergeometric distribution" is found in the title of a paper of 1936. The name "negative binomial distribution" appears in 1920, in a paper by Major Greenwood and Udny Yule on repeated illnesses and accidents.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", pages H and N, MacTutor.*
