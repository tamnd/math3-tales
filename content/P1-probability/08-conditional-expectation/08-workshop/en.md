---
title: The Orchard Workshop
form: 2
quote: "This morning I was twenty-four long. Please do not talk to me about averages."
by: "The cucumber on the chopping board"
---

After the harvest the shed behind the orchard stood open. The rake and the saw hung on the wall again, and the gardener's hat lay on the workbench, this time with paper slips in it. Beside it were a coin, two dice, and a cucumber that the cook had not given to anybody. Three guesses were waiting there for whoever came in.

## The laboratory

### 1. A rule for tired people

Alice and Oliver fill baskets again as in Tale 8.7, at most five in one evening. Before each basket they toss a coin. Heads means a basket with iron hoops, which weighs $23$ kilograms, tails means a wicker basket with $17$. The mean is $20$. For each basket that is filled they note its weight minus $20$, which is $+3$ or $-3$, and the sum of these notes is the score of the evening. They may stop whenever they like. You write the rule for it.

Each place in the picture stands for a number of filled baskets and a score. One starts on the left at $0$ and goes one step up or down with each basket. The orange places belong to a rule that serves as an example, "stop after the first iron basket". Under this rule nobody gets as far as $+6$, because the evening is already over at $+3$.

::: {.play #basket-rules}
![](figs/01-en.svg)

**Find a rule for stopping whose mean score is above 0.** Say your guess aloud, whether there is one, then choose the places where you stop, and count after that.

On paper, take at most three baskets an evening. Then there are only $8$ rows of coins, from H H H to T T T, all equally likely. Choose a rule, for example "stop as soon as the score is above 0". In the row T T H the score goes $-3$, $-6$, $-3$, and the evening ends with $-3$. In the row H T T it is over after the first coin with $+3$, and the other two coins are crossed out. Add up the scores of all $8$ rows and divide by $8$. With five baskets it goes in the same way, but there are $32$ rows. The row T H H T H has the scores $-3$, $0$, $+3$, and its last two coins are crossed out.
:::

### 2. Medals for trees

In this experiment half of a harvest comes from the soil and half from luck. You need two dice, paper and a pencil. Write down twenty trees. For each tree throw the first die once. It says how good the soil is, and it holds for both years. Then throw the second die for the luck of the first year, and once more for the luck of the second. The harvest of a year is the soil plus the luck of that year.

![Figure 1. One tree in two years. The soil is thrown once, the luck is thrown again each year.](figs/02-en.svg)

Oliver hangs a medal on each tree that has given $10$ baskets or more in the first year, and he scolds each tree with $4$ or less. What will the trees with a medal give in the second year on average, and what will the scolded ones give? Write down two guesses, and then look at your list.

### 3. A cucumber is cut twice

Now to the kitchen. You need a cucumber or a strip of paper, $24$ centimetres long, and slips with the numbers $1$ to $24$ in a hat. Draw a slip and cut the cucumber to this length. What is cut off may be eaten. Then leave in the hat only the slips up to the length that you still have, draw again, and cut again. After a first cut to $9$ centimetres, for example, the slips $1$ to $9$ are in the hat.

![Figure 2. Two cuts. The second hat holds only the numbers that are still possible.](figs/03-en.svg)

Make two guesses again. How long is the last piece on average? And which length comes most often? Whoever has only one cucumber draws the slips ten times and cuts in the head.

### What comes out

Read this after your three guesses.

**The rule for tired people.** There is none, unless one peeks.

| Rule | Evenings above 0 | Mean number of baskets | Mean score |
|---|---:|---:|---:|
| take all five | 1/2 | 5 | 0 |
| stop after the first iron basket | 1/2 | 1.94 | 0 |
| stop when the score is above 0 | 11/16 | 2.75 | 0 |
| stop when the score is below 0 | 5/16 | 2.75 | 0 |
| look at the coin first, and stop before a wicker basket | 1/2 | 0.97 | **2.91** |

The third rule looks like a good one. With it $22$ of the $32$ rows end with $+3$, and that is more than two evenings in three. Together they bring $66$. But the other ten rows are the long, unlucky ones. Five of them end with $-3$, four with $-9$ and one with $-15$, and that is $-66$. The rule wins often, but no more than $3$. When it loses, it loses $6.6$ on average.

One can put stops at $15$ places in the picture. That makes $2^{15}=32768$ rules which look only at the number of baskets and the score, and there are more if a rule may also look at the order of the coins. Nobody has to try them all. When you decide to go on, the next coin has not been tossed yet. So each basket that is filled adds a mean score of $0$, whatever has come before it. That is Wald's identity from Tale 8.7. The last rule decides after the coin has been tossed, and for such a rule the reason fails.

**Medals for trees.** The best trees fall back, and the scolded ones get better.

| Harvest of the first year | 2 | 4 | 7 | 10 | 12 |
|---|---:|---:|---:|---:|---:|
| Mean of the second year | 4.5 | 5.5 | 7 | 8.5 | 9.5 |

Take a tree with $10$. The two dice of the first year were thrown in the same way, so nothing tells us which of them gave more. In the mean, soil and luck have each given $5$. The soil keeps its $5$, but the new luck has the mean $3.5$, and together that is $8.5$. In general the best guess is half of the first harvest plus $3.5$. It lies in the middle between the first harvest and $7$, the mean of all.

![Figure 3. The best guess for the second year. Only at 7 does it say the same as the first year.](figs/04-en.svg)

Trees with $10$, $11$ and $12$ appear in the proportion $3:2:1$. So all trees with a medal had $\tfrac16(3\cdot10+2\cdot11+12)\approx10.7$ in the first year, and in the second they have half of it plus $3.5$, about $8.8$. The scolded ones go from $3.3$ up to $5.2$ in the same way. On a list of twenty trees there are only about three with a medal, and their mean can easily lie one basket off.

Oliver concluded that medals make trees lazy and that scolding helps. But the dice have not heard a word of it. It also works backwards. If you pick the best trees of the second year, they had only about $8.8$ in the first, when nobody had given them anything. People who praise or scold after a very good or a very bad day meet the same thing. It is called **regression to the mean**.

**The cucumber.** The mean of the last piece is $6.75$ centimetres. After a first cut to $x$ the numbers $1$ to $x$ are equally likely, and their mean is $(x+1)/2$. This is the card. By the tower rule of Tale 8.3 one may put the mean of the first cut into it, because the card only halves and adds. The first cut has the mean $12.5$, and

$$\frac{12.5+1}2=6.75$$

The length that comes most often is $1$. After each first cut the slip with the $1$ is still in the hat, but a $24$ needs the longest slip twice. For a one, each first cut $x$ gives the chance $\tfrac1{24}\cdot\tfrac1x$, and the sum over all $x$ from $1$ to $24$ is about $16$ percent. A $24$ has only the last of these terms, $\tfrac1{24}\cdot\tfrac1{24}$, once in $576$ times.

![Figure 4. The chance of each last length. The orange line stands at the mean, 6.75.](figs/05-en.svg)

About half of all last pieces are $5$ centimetres or shorter, and a few long ones pull the mean up. As in Tale 8.4, the variance has two parts. The numbers $1$ to $x$ have the variance $(x^2-1)/12$. This is the part from the second cut, and its mean over all $24$ first cuts is about $16.9$. The other part is the variance of the card $(x+1)/2$. The first cut has the variance $(24^2-1)/12\approx47.9$, and because the card halves it, a quarter is left, about $12.0$. The root of the sum is $5.4$ centimetres. For the mean of ten cucumbers the standard deviation is $5.4/\sqrt{10}\approx1.7$, so a $5$ or an $8$ is no surprise.

## Puzzles

The first two are short. For the others the workbench has a pencil on a string.

1. Two dice are thrown. You see only that the first one shows $2$. What is the best guess for the sum? Another time you hear only that the sum is $9$. What is the best guess for the first die, and can the die show it?
2. A hen stands in a yard that is a triangle with the corners $(0,0)$, $(4,0)$ and $(4,4)$, in metres. Each place is equally likely. You learn only the first coordinate of her place, $x=3$. What is the best guess for the second one, $y$? And if you learn only $y=1$, what is the best guess for $x$?
3. The cook bakes half of her loaves in the old oven and half in the new one. In the old one they weigh $1000$ grams on average, in the new one $1080$. In both the standard deviation is $30$ grams. What is the standard deviation of all loaves together?
4. Oliver's card says $4$ for each soil. "On average I miss by $0$", he says, "so my card is the best." The first half is true. Name a question on which his card has the wrong total.
5. A coin is tossed until heads comes twice in a row. What is the mean number of tosses? Look at the first tosses and begin again where one has to.
6. $X$ is $-1$, $0$ or $1$, each with the chance $1/3$, and $Y=X^2$. What is the best guess for $Y$ if you know $X$? What is the best rule of the form $a+bX$? How much is lost by it?
7. A die is thrown behind a curtain. Alice learns whether the number is above $3$. Oliver learns whether it is even. Who has the smaller mean square of the miss? And what does Alice gain if Oliver tells her his news too?
8. A die is thrown until the first six comes, and all the numbers are added up. What is the mean of this sum? Work it out in two ways. What is the mean if the six at the end is not counted, and why is it not $3.5$ for each throw that is counted?
9. Show that best guesses never have a larger variance than the thing that is guessed. When are the two variances equal?

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| I know the group. What is the best guess? | The mean of the group, $E[Y\mid X=x]$ | The mean of all is the mean of the group means only with the weights of the groups |
| I know a number whose chance is $0$ | Cut the density there, enlarge the slice to the area $1$, take its mean | The way back is another rule |
| I know nothing yet | $E[Y\mid X]$ waits for $X$, and its mean is $E[Y]$ | The mean must be finite |
| Where does the spread come from? | $E[\operatorname{Var}(Y\mid X)]$ inside the groups, $\operatorname{Var}(E[Y\mid X])$ between them | A share of the variance is not yet a cause |
| Why is no other guess better? | It is the shadow of $Y$ on all rules that see only $X$, and the rest stands at a right angle to each of them | "Best" means squares, in the mean over all draws |
| And without a table and without a slice? | A guess that uses only what may be seen, with $E[g;A]=E[Y;A]$ for each question $A$ | Two such guesses agree only with the chance $1$. Say what was measured |
| How large is a sum with a random number of terms? | $E[S]=\mu\,E[N]$ | Nobody peeks, and $E[N]$ is finite |

::: {.verse}
**Seven**

| He gave one word and shook his head.
| I walked along the wall,
| Wrote down what every tree there shed,
| And took the mean of all.
|
| My own may give me two too few,
| And still I will not frown.
| I square the miss, as buyers do,
| And write the total down.
|
| I try a six, I try an eight:
| Five trees, and both are worse.
| So seven is the guess I state,
| The kindest to my purse.
:::

## The next door

The cook's question was still lying on the workbench. She has one board and knows its chances, for fifty different weights. She wants to hang up a second board and know the chances of both together. For that one has to go through all pairs of a first and a second weight, and that makes $50\cdot50=2500$ products.

Oliver wanted to begin with something smaller and took the two dice. There are $36$ pairs and $11$ possible sums, and he found the chance of each sum by counting along the diagonals. With a third die there are $216$ cases. He put the pencil down.

![Figure 5. All pairs of two dice, sorted by their sums, and a cupboard that nobody has opened yet.](figs/06-en.svg)

"In my archive there is a cupboard", said Professor Abel, the old mathematician, who had come for some apples, "with two dice in its door." Alice went to look at once. The cupboard was locked. On one of the two dice she counted eight dots, and she counted again. A sum with many terms is a lot of work. Is there one object that holds all the chances at once, so that one no longer has to go through the pairs?

::: {.answers}
**Answers.**

1. The second die adds $3.5$ on average, so the guess is $5.5$. For the sum $9$ the pairs are $(3,6)$, $(4,5)$, $(5,4)$ and $(6,3)$, all equally likely, and the first die has the mean $4.5$. No die shows that. A best guess need not be a possible value.
2. For $x=3$ the slice goes from $y=0$ to $y=3$, and it is equally thick everywhere. The guess is $1.5$ metres. For $y=1$ the slice goes from $x=1$ to $x=4$, and the guess is $2.5$ metres.
3. Inside the ovens the variance is $30^2=900$. The two means lie $40$ grams from the common mean $1040$, so the part between is $40^2=1600$. Together that is $2500$, and the standard deviation is $50$ grams.
4. "Does the tree stand on sand?" There the ten trees have $20$ baskets and his card has $40$. Clay and loam do it as well. A miss of $0$ in the mean is only the test for the question that is always answered with yes.
5. The mean is $6$. Call it $n$. With the chance $1/2$ the first toss is tails, and one toss is lost. With the chance $1/4$ heads and tails come, and two are lost. With the chance $1/4$ heads comes twice, and one is done after two tosses. So $n=\tfrac12(1+n)+\tfrac14(2+n)+\tfrac14\cdot2=\tfrac32+\tfrac34n$. That the mean is finite one sees by tossing in pairs: two heads in one pair come on average in the fourth pair.
6. The best guess is $X^2$, without any miss. For a rule $a+bX$ one needs the covariance of Chapter 7. $X$ has the mean $0$, and the products $XY$ have it too, so the covariance is $0$ and with it $b$. Then $a$ is the mean of $Y$, which is $2/3$. The mean square of the miss is $\tfrac13\bigl(\tfrac19+\tfrac49+\tfrac19\bigr)=\tfrac29$.
7. Alice guesses $2$ or $5$ and has the mean square $2/3$. Oliver guesses $3$ or $4$ and has $8/3$. With both pieces of news the possible numbers are $1$ and $3$, only $2$, only $5$, or $4$ and $6$. The guesses are $2$, $2$, $5$ and $5$, as before. Alice gains nothing here. News can be useless for a guess, but in the mean square a best guess that uses it is not worse for it.
8. The six comes on average after $6$ throws, and the rule does not peek. So the mean is $6\cdot3.5=21$. The other way: on average there are five throws before the six. Each of them shows $1$ to $5$ with the mean $3$, and $5\cdot3+6=21$. Without the six it is $15$. Whether a throw is counted now depends on that throw itself, and so $3.5$ is wrong and $3$ is right.
9. By Tale 8.4 $\operatorname{Var}(Y)=E[\operatorname{Var}(Y\mid X)]+\operatorname{Var}(E[Y\mid X])$. The first part is a mean of variances and so at least $0$. The variances are equal if this part is $0$. Then the variance inside the groups is $0$ with the chance $1$. So whoever knows $X$ also knows $Y$, again with the chance $1$.
:::
