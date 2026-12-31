---
title: Only Whole People
form: 2
quote: Half of the noons I come and half of them I do not. Nobody has ever seen me do both on the same day.
by: The washerwoman, over the top of her bundles
---

Oliver had cut a cushion in half, and he would not say why until he had swept up the feathers.

The reason hung on the wall of the hut. A distribution function works for a queue as well as for a ship, and so Alice had drawn one for the noon ferry: over each number $x$ stands the chance that at most $x$ passengers come. Oliver had put his finger on $\tfrac12$ and gone straight up. There the curve has the height $\tfrac18$. So half a passenger comes with the chance $\tfrac18$, he said, which is about once in eight days, and nobody has ever thought of him.

## The stair on the wall

The ferryman knows who can come at noon: the washerwoman, the piano tuner and the woman with the two geese. Each of them comes on half of the days, and he assumes that they are independent. This makes eight stories of the same weight, and he counts the passengers in each:

| Passengers | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Stories out of eight | 1 | 3 | 3 | 1 |

Now walk along the curve. At $x=0$ it asks for at most 0 passengers, and that is one story of eight. At $x=\tfrac12$ it asks for at most half a passenger. Which stories are these? Again only the one in which nobody comes. The same is true at 0.9. At 1 three stories join all at once, and the curve leaps from $\tfrac18$ to $\tfrac48$. Then it is level again, because no story has 1.4 passengers. It leaps at 2 and at 3, and then it has reached 1.

![Figure 1. The distribution function of the noon ferry is a stair. It climbs only at 0, 1, 2 and 3. At one half it is level.](figs/01-en.svg)

So Oliver had really found an eighth. It belongs to the noons on which nobody comes. The *height* over a number is the chance of "at most this number". The chance of the number itself is the *jump* there, as with the ship in tale 3.3. At $\tfrac12$ there is no jump, so half a passenger has the chance 0.

The boy who scrubs the plank asked if he could have one of the halves. He has knelt on it ever since.

::: {.verse}
**Half a Passenger**

| He cut a good cushion in two
| For half of a passenger, who,
|   By the height of the stair,
|   Had a chance to be there
| Of an eighth. That was all that he knew.
|
| But the eighth that he read at one half
| Was for nobody. Please do not laugh:
|   Where the stair does not climb
|   No one comes at that time.
| There is only a line on the graph.
:::

## Let the jumps fall down

If only the jumps matter, one can leave out the rest. Alice cut the four jumps out of the stair and let each one fall straight down to the floor. Now there stand four **bars**, $\tfrac18$, $\tfrac38$, $\tfrac38$ and $\tfrac18$.

![Figure 2. Each jump of the stair falls down and becomes a bar. The bar at 2 is as long as the jump at 2.](figs/02-en.svg)

The bars are a function too. It is called the **mass function** and gives for each number $x$ the chance $p(x)=\mathbb P(X=x)$. At $\tfrac12$ it is 0, and at 2 it is $\tfrac38$.

Nothing is lost by this. Add all the bars up to 2, and you get the height of the stair at 2: $\tfrac18+\tfrac38+\tfrac38=\tfrac78$. And each other question is a sum of bars as well. An odd number of passengers? The bars at 1 and 3, together $\tfrac38+\tfrac18=\tfrac12$. All the bars together make 1, because some number of passengers comes each noon.

A random variable is called **discrete** if this always works: there is a list of numbers, a first, a second, a third and so on, and the bars at these numbers add up to 1. The list may be short, as it is here. We shall see that it may also be endless.

## Eight Sunday tickets

On Sundays the ferry is another matter. Eight people have a Sunday ticket, each of them comes on half of the Sundays, and again we assume that they are independent. The ferryman has only four cushions that are fit for a Sunday. How often must he borrow some?

There are $2^8=256$ stories, each with the chance $\tfrac1{256}$, and nobody wants to write them on cards. But only the length of the bars is needed: how many stories have exactly $k$ people in the boat?

For one person there are 8. For two people, choose a first one in 8 ways and a second one in 7, which makes 56. But the pair of the tuner and the cook was counted twice, once in each order, so there are $56:2=28$ pairs. For three people it is $8\cdot7\cdot6=336$ rows. The names of one group of three can be called in $3\cdot2\cdot1=6$ orders: any of the three first, one of the other two next, then the last. So each group was counted 6 times, and $336:6=56$ groups are left. For four people it is $8\cdot7\cdot6\cdot5=1680$ rows and $4\cdot3\cdot2\cdot1=24$ orders, which makes 70 groups.

For five one need not start again. If five are in the boat, three are at home, and there are 56 ways to choose these three. So the table reads the same from both ends. The number of groups of $k$ people out of $n$ is written $\binom nk$ and read "$n$ choose $k$": multiply $k$ numbers downwards from $n$, and divide by $1\cdot2\cdots k$.

| People in the boat | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stories out of 256 | 1 | 8 | 28 | 56 | 70 | 56 | 28 | 8 | 1 |

![Figure 3. The bars of the Sunday ferry. The orange ones are the Sundays on which four cushions are not enough.](figs/03-en.svg)

More than four people come in $56+28+8+1=93$ stories. This is the chance $\tfrac{93}{256}$, about 0.36. So he must borrow on somewhat more than a third of the Sundays.

In winter, let us say, each of the eight comes only with the chance $\tfrac13$. Then the stories no longer have the same weight. A story in which two certain people come and the six others stay at home weighs $(\tfrac13)^2\cdot(\tfrac23)^6=\tfrac{64}{6561}$. There are still 28 such stories, so the bar at 2 has the length $28\cdot\tfrac{64}{6561}$, about 0.27. In general, for $n$ people who come with the chance $p$ each, the bar at $k$ is

$$\binom nk\,p^k(1-p)^{n-k}$$

The first factor says how many stories there are, and the rest says how much one of them weighs.

## The first noon

The washerwoman never says on which noon she will come. The ferryman would like to know something else: counted from tomorrow, which will be the **first** noon on which she is there? Let us assume that her noons are independent too.

It is noon 1 with the chance $\tfrac12$. For noon 2 she must stay away once and then come: $\tfrac12\cdot\tfrac12=\tfrac14$. For noon 3 it is $\tfrac18$. Each bar is half as long as the one before, and there is no last one, since no noon is so late that she must have come by then.

Do endlessly many bars fit into the chance 1? Think of a ribbon from which the bars are cut. The first bar takes half of it, the second takes half of what is left, and so on. After 10 noons $\tfrac1{1024}$ of the ribbon is left, after $n$ noons $\tfrac1{2^n}$. This rest becomes shorter than any length one can name. So all the bars together make exactly 1, and "she never comes" has the chance 0. One can tell such a story, but no chance lies on it.

![Figure 4. The bars for the first noon, and the ribbon from which they are cut. Each bar takes half of the rest.](figs/04-en.svg)

The ribbon answers questions too. Later than the third noon? That is what is left after three cuts, $\tfrac18$. With another chance $p$ in place of $\tfrac12$, the bar at $n$ has the length $(1-p)^{n-1}p$: she stays away $n-1$ times and then she comes. After $n$ noons the rest is $(1-p)^n$, and it also goes to 0 if $p$ is not 0.

## A stair without a level place

Oliver had been thinking about his cushion. Half a passenger has no chance, he said, because the numbers 0, 1, 2, 3 stand so far apart. So he would build something in which they do not.

He wrote all fractions between 0 and 1 in a row, first those with the lower number 2, then 3, then 4, and he left out what was already there: $\tfrac12,\tfrac13,\tfrac23,\tfrac14,\tfrac34,\tfrac15$ and so on. No fraction is forgotten: before $\tfrac{17}{40}$ stand only fractions with the lower numbers 2 to 40, and these come to an end. Then he waited for the washerwoman. If she comes for the first time on noon $n$, one reads the $n$th fraction of the row. So $\tfrac12$ gets the bar $\tfrac12$, $\tfrac13$ gets the bar $\tfrac14$, $\tfrac23$ gets the bar $\tfrac18$, and even $\tfrac{17}{40}$ gets a bar, although one needs a good magnifying glass for it.

![Figure 5. The eight longest bars of Oliver's row. The short strokes mark the places of some further bars, and between any two of them there are still endlessly many others.](figs/05-en.svg)

Between any two numbers from 0 to 1 there is a fraction, and at each fraction the curve jumps. So this stair has no level place at all between 0 and 1. Is the number still discrete? Yes. The values are in a list, and the bars add up to 1, because they are the washerwoman's bars. **Discrete means that one can list the values**, and they may stand as close together as one likes.

## The ship has only one bar

And the lamp ship of tale 3.3? With the chance $\tfrac14$ it comes at 4.10 exactly. There the curve jumps, and there stands a bar of the length $\tfrac14$. After that the curve climbs for three hours without a jump. So no other moment has a bar.

![Figure 6. The lamp ship. Above is its curve. Below are its bars, and there is only one, a quarter at 4.10.](figs/06-en.svg)

Perhaps one only has to look longer? Let somebody write a list of moments after 4.10, as long as he likes, even an endless one. Each moment on it has the chance 0, and a sum of nothing but zeros is 0. So no list ever catches the late ships. The delay of the lamp ship is not discrete. Its one bar has the chance $\tfrac14$, and for the other $\tfrac34$ one needs something else than bars.

## Three names

Some rows of bars are met so often that they have names. The first one belongs to a single Sunday ticket.

| Name | What is counted | Bars |
|---|---|---|
| Bernoulli | does this one person come, 1 or 0 | $p$ at 1 and $1-p$ at 0 |
| binomial | how many of $n$ people come | $\binom nk p^k(1-p)^{n-k}$ at $k$ |
| geometric | the first noon on which she comes | $(1-p)^{n-1}p$ at $n$ |

A fourth famous row, for rare things, needs a new number and waits for chapter 5.

## The road so far

![Figure 7. From the stair to the bars, and three kinds of lists.](figs/07-en.svg)

The other half of the cushion lies in the hut. Oliver keeps it, in case somebody finds an error in the calculation.

But the ferryman still looked at the picture of the ship. Three quarters of all the lamp ships come after 4.10. They really come, one hears the bell. And yet not one moment after 4.10 has a chance of its own. Where, then, is the chance?

## The mathematical secret

> A random variable $X$ is **discrete** if there is a list of numbers $x_1,x_2,x_3,\ldots$, finite or endless, with
>
> $$\mathbb P(X=x_1)+\mathbb P(X=x_2)+\cdots=1.$$
>
> Its **mass function** is $p(x)=\mathbb P(X=x)$. This is the jump of the distribution function $F$ at $x$. For each set $B$ of numbers that one can ask about
>
> $$\mathbb P(X\in B)=\sum_{x_i\in B}p(x_i),\qquad F(x)=\sum_{x_i\le x}p(x_i).$$
>
> Conversely, take any list of numbers with weights that are not negative and add up to 1. Then there is a discrete random variable that has these weights as its mass function.

How to read the signs: $\sum$ means "add", and under it stands what is added: all the bars whose place $x_i$ lies in $B$, or is at most $x$. The order does not matter, because no bar is negative. The first sum is right because the stories for different values have nothing in common, and separate sets may be added, also endlessly many of them (tale 1.3). The last sentence is the tea tin of tale 3.2: draw a place of the list with these weights, and read it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Height and jump | The cushion that was cut in half | Do not take "at most $x$" for "exactly $x$" |
| Mass function | The jumps fall down to the floor | Answer each question by adding bars |
| Counting stories | Eight Sunday tickets | The bars for "how many come" |
| Endlessly many bars | Half of the rest of the ribbon | Add up without ever being finished |
| Discrete | Oliver's row of fractions | A list is enough, gaps are not needed |
| Not discrete | The ship with one bar | See when bars are not the whole truth |

## Think about it

1. Two dice are thrown. How likely is it that their numbers differ by 3 or more?
2. The bars at $0,1,2,3,\ldots$ are $\tfrac23,\tfrac29,\tfrac2{27}$ and so on, each a third of the one before. How large is the chance of "at least 2"?
3. The boy writes down the delay of the lamp ship only in full hours that have passed: 0, 1, 2 or 3. Is his number discrete? Which bars does it have?

::: {.answers}
**Answers.** 1. Of the 36 pairs, 6 have the difference 3, 4 have the difference 4 and 2 have the difference 5. That makes $\tfrac{12}{36}=\tfrac13$. 2. Do not add up the endless rest. Subtract the first two bars from 1: $1-\tfrac23-\tfrac29=\tfrac19$. 3. Yes, there are only four values. By 5.10 half of the ships are in, by 6.10 three quarters, by 7.10 all of them. A single later moment such as 5.10 has the chance 0, so it makes no difference to which hour it belongs. The bars are $\tfrac12$ at 0, $\tfrac14$ at 1, $\tfrac14$ at 2 and nothing at 3.
:::

## History notes

**Bars for a rare accident.** In 1898 Ladislaus von Bortkiewicz published a book on rare events. One of its tables counts the soldiers of the Prussian army who were killed by the kick of a horse, for fourteen corps in twenty years, which makes 280 results. No death was counted 144 times, one death 91 times, two 32 times, three 11 times and four twice. That is 196 deaths, or 0.7 for each result. For such rare things there is a row of bars that chapter 5 explains, the Poisson bars. From the 0.7 alone they expect the counts 139, 97, 34, 8 and 1. We calculated these numbers ourselves. The author gave each corps a number of its own, and his row is 143.1, 92.1, 33.3, 8.9 and 2.0, with 0.6 for five deaths or more.

*Source: L. von Bortkiewicz, "Das Gesetz der kleinen Zahlen", Leipzig 1898, § 12, pages 23 to 25, scan at archive.org, opened on 31 December 2026.*
