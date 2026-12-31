---
title: The Mean of What You May See
form: 2
quote: "I was the last one to see that water from close up, and nobody has asked me for my guess."
by: "The cat, dry again"
---

Since the cat fell in, the lid of the rain barrel has been screwed on. The barrel is $100$ centimetres high, and only its upper half has a window of glass. If the water stands at $80$, one reads $80$. If it stands below $50$, one sees a dry pane with wood behind it. Every morning the gardener wants to know how much there is for his young trees, and Oliver keeps the list. For three mornings that was easy. On the fourth the pane was dry. Oliver wrote "nothing". The gardener crossed it out and said that one cannot water with a word, and an empty line he does not allow either. Which number belongs in the list?

![Figure 1. Two mornings at the barrel. On the second one the window shows no water, and the list still wants a number.](figs/01-en.svg)

## An empty pane is news

Before the lid was screwed on, the gardener measured for a whole summer, and he found high and low levels about equally often. So we assume that on a morning drawn by lot each level from $0$ to $100$ is equally likely. That is the uniform density of Chapter 6. It is an assumption about this barrel.

Oliver wanted to write $50$, the mean of all mornings. He saw nothing, he said, so he knew nothing. But he did know something. A morning with $70$ would have shown him water. What is left are the mornings from $0$ to $50$, all equally likely, and their mean is $25$. In the list there now stands a rule: if you see water, write the level, and if the pane is dry, write $25$.

![Figure 2. The list over the true level. Where the pane is dry, the list says too much on the low mornings and too little on the others, and the two triangles are equal.](figs/02-en.svg)

The number is found, but Alice wanted to know which kind of calculation this was. With the soils each word had a chance above $0$, and one divided by it. With the blossoms each single weight had the chance $0$, and one cut a slice. The barrel does both. "Dry" has the chance $1/2$, and "exactly $80$" has the chance $0$. The next barrel may have a round window. Must one invent a new way of calculating for each barrel?

## Compare totals

There is a test that does not ask how a number was found. In the third tale the gardener shared out the baskets inside each soil, and the total stayed the same. Let us compare totals here too.

Take a question that can be answered at the window, for example "Is the pane dry?" On the mornings with yes we count the water, on the others we count $0$, and then we take the mean over all mornings. Half of the mornings count, and on them the water has the mean $25$, which gives $\tfrac12\cdot25=12.5$ centimetres. On the same mornings the list says $25$ each time, which gives $12.5$ too. With Oliver's $50$ the list would have come to $\tfrac12\cdot50=25$, twice as much water as there was.

Such a mean, in which only the mornings of the question $A$ count, is written $E[Y;A]$. Here $Y$ is the level, as in general the number one would like to know.

| Question $A$ | Chance of yes | Water, $E[Y;A]$ | List with 25 | List with 50 |
|---|---:|---:|---:|---:|
| Is the pane dry? | 1/2 | 12.5 | 12.5 | 25 |
| Is water to be seen? | 1/2 | 37.5 | 37.5 | 37.5 |
| Is it above 80? | 1/5 | 18 | 18 | 18 |
| any morning at all | 1 | 50 | 50 | 62.5 |

In the second row the mean level is $75$, in the third $90$. The list with $25$ agrees with the water in each row.

One question is missing in the table: "Is the level below $10$?" On those mornings there are $\tfrac1{10}\cdot5=0.5$ centimetres of water, and the list has $\tfrac1{10}\cdot25=2.5$. The list fails. But nobody at the window can answer this question, and so it is not asked.

Now one can say what the best guess is without saying how to find it. The rule $g$ must meet two conditions.

1. It uses only what may be seen.
2. For each question $A$ that one can answer from what is seen, $E[g;A]=E[Y;A]$.

Such a rule is called the conditional expectation given what may be seen. Both conditions are needed. The true level itself passes each comparison, but it breaks the first condition, because on dry mornings nobody can write it down.

## Eight questions in the orchard

A new definition has to give back the old numbers. Whoever hears the soil of a tree can answer eight questions. For each of the three soils one chooses whether it counts as yes, and $2\cdot2\cdot2=8$. One of the eight is always answered with yes and one always with no.

![Figure 3. The eight questions that can be answered with the word for the soil. Below each stand the baskets of the trees with yes.](figs/03-en.svg)

We test the weaver's card and two others. The table shows totals over the twenty trees. Dividing by $20$ would give the means.

| Which trees? | Baskets | Card 2, 5, 7 | Card 4, 4, 4 | Card 3, 3, 7 |
|---|---:|---:|---:|---:|
| all | 80 | 80 | 80 | 80 |
| sand | 20 | 20 | 40 | 30 |
| clay | 25 | 25 | 20 | 15 |
| loam | 35 | 35 | 20 | 35 |

All three cards have the right total for the whole orchard, and the last one has the loam right as well. On the sand both others fail. The weaver's card passes, also in the four questions that are not in the table, since their totals are sums of these rows.

The words themselves do not matter. If the gardener said "yellow", "red" and "brown" for his soils, one could answer the same eight questions, and the guesses would be the same. If he says only "sand" or "not sand", four questions are left, and the best guesses are $2$ and $6$. What counts is the collection of the questions that can be answered. We call it the **information**.

## Can there be two?

Suppose that two people each have a rule, $g$ and $h$, and both rules meet both conditions. Look at the cases in which $g$ is above $h$. Both rules use only what may be seen, so "Is $g$ above $h$?" is a question that can be answered. By the second condition both have the same total on it, the total of $Y$. But in each of these cases $g$ is the larger one.

![Figure 4. Two rules over what may be seen. On the coloured piece the total of g would be larger, and yet both totals must be equal.](figs/04-en.svg)

That fits together only if these cases have the chance $0$. The same holds where $h$ is above $g$. So any two best guesses agree with the chance $1$. One cannot ask for more. If Oliver writes $3$ instead of $80$ whenever the water stands at exactly $80$, no total notices it.

That there is such a rule for each kind of information we take on trust. The proof needs the theory of measure. One only has to know that the mean of the sizes $|Y|$ is finite.

## The ladybird on the string

The last remark has a consequence. The gardener has a square bed with sides of one metre, and a string is stretched from the lower left corner to the opposite one. A ladybird lands on the bed, each place equally likely. "It sits exactly on the string!" somebody calls. How far is it from the left side on average?

Oliver put a narrow strip round the string, equally wide everywhere, and let it become narrower. The mean stays at $1/2$ metre. Alice knelt in the corner and took all the places that lie almost in the direction of the string. That is a wedge. Far out it has more room than near the corner, and like the triangle in the second tale it has its mean at two thirds. For narrower and narrower wedges the mean goes to $2/3$ metre.

![Figure 5. Two ways to shrink to the same string. The red dot shows the mean distance from the left side.](figs/05-en.svg)

Both calculated correctly. Oliver measured how far the ladybird is beside the string, Alice measured in which direction it sits. These are two kinds of information, and for each there is a best guess. "It is on the string" has the chance $0$, and alone it is not enough for a guess. One has to say what was measured.

The weather report works with different information every day. A station on the mountain sees clouds and announces $14$ degrees for tomorrow, one by the sea sees the wind on the water and announces $17$. Neither has to have made a mistake. Each can give the mean for what it sees. They can be compared on a question that both can answer, such as "Is it June?" If both use their best rules, the forecasts of both have the same mean over all June days, and it is the mean of the temperatures.

![Figure 6. Two stations with different information. Different forecasts can both be the best guess.](figs/06-en.svg)

## The road so far

![Figure 7. From an empty pane to two ways to shrink to a string.](figs/07-en.svg)

::: {.verse}
**The Dry Pane**

| The pane is blue. I read the mark.
| The pane is dry. The wood is dark.
| I cannot tell you where it stands,
| Yet half the scale is off my hands.
|
| What's left runs up from nought, and then
| It stops at fifty. With my pen
| I put the middle of it here.
| The pane was dry. It made things clear.
|
| Now ask me all that I can say,
| And add the water, day by day,
| And add my guesses, line by line:
| The water's sum is also mine.
:::

When the list was full, it was autumn, and the gardener took twenty tags out of his pocket. The cook had only one worry. The baskets of the drawn trees were to go on a shelf in her cellar. "Nobody knows how many baskets there will be on a tree", she said, "and nobody knows how heavy a basket is. How strong must my shelf be?"

## The mathematical secret

> **Information.** A collection $\mathcal G$ of questions is called a $\sigma$-algebra if it contains the question that is always answered with yes, with each $A$ also "not $A$", and with $A_1,A_2,\dots$ also "at least one of them".
>
> **Conditional expectation.** Let $E|Y|<\infty$. A random variable $g$ is called $E[Y\mid\mathcal G]$ if
> 1. $g$ depends only on $\mathcal G$: for each number $c$ the question "$g\le c$?" belongs to $\mathcal G$,
> 2. for each $A$ in $\mathcal G$ we have $E[g;A]=E[Y;A]$.
>
> Such a $g$ exists, and any two agree with the chance $1$.

A question is here the same as an event, as in Chapter 1, and $\sigma$ is the Greek letter sigma. In $E[Y;A]$ one multiplies $Y$ by $1$ if $A$ happens, and otherwise by $0$, and takes the mean. If $\mathcal G$ holds all questions that can be answered from $X$, one writes $E[Y\mid X]$ as before. With a table the second condition gives the mean of each row, for the question "$X=x$?" has a chance above $0$ and one may divide by it. The tower rule stands in the second condition too: take the question that is always answered with yes.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| An empty pane | 25 in the list, not 50 | Seeing nothing can also be information |
| $E[Y;A]$ | Only the mornings with yes count | Compare without dividing |
| Two conditions | Allowed to write it, right in each total | Recognize a best guess, however it was found |
| Information | Eight questions, or four | What counts is what can be answered |
| Agree with the chance $1$ | A wrong number at exactly 80 | How far the best guess is fixed |
| The string | A strip and a wedge | Say what was measured |

## Think about it

1. A second barrel has its window in the lower half. There one reads levels up to $50$, and above that one sees only that the whole window is full. What belongs in the list then? Test it with the question "Is the window full?"
2. Somebody throws a fair die and tells you only whether it is $1$ or $2$, $3$ or $4$, $5$ or $6$. How many questions can you answer, and what are the best guesses for the number?
3. For the orchard Oliver proposes the card $1$, $6$, $8$. Which totals agree with the baskets, and which do not?

::: {.answers}
**Answers.** 1. The mornings from $50$ to $100$ are left, with the mean $75$. The water gives $\tfrac12\cdot75=37.5$ for this question, and so does the list. 2. There are $2\cdot2\cdot2=8$ questions. The best guesses are $1.5$, $3.5$ and $5.5$. 3. All trees: $10+30+40=80$, right. Sand: $10$ instead of $20$. Clay: $30$ instead of $25$. Loam: $40$ instead of $35$. Of the eight questions, only the one with always yes and the one with always no come out right.
:::

## History notes

**A point on a sphere.** Émile Borel described a riddle like the one with the ladybird. A point is drawn on a sphere, each region with the chance of its area. One learns that it lies on a certain great circle. Is each place on this circle equally likely? If one shrinks to the circle with a belt of the same width everywhere, yes. If one takes thin slices between two meridians, as with an orange, the point lies more often near the equator than near the poles. In 1933 Andrei Kolmogorov wrote in his book on the foundations that one must not speak of a conditional chance for a single condition of chance $0$ standing alone. His own definition compares totals, like our list.

*Source: A. N. Kolmogorov, Foundations of the Theory of Probability, second English edition, Chelsea 1956, Chapter V, Sections 2 and 4.*
