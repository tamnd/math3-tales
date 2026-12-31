---
title: One Mean for Each Soil
form: 2
quote: "I gave four baskets last autumn, and people still walk past and say: ah, sand, two."
by: "The apple tree beside the well"
---

Anybody who sleeps in the hotel during the week of the blossom may win a tree. In the orchard behind the house stand twenty apple trees, and in the gardener's straw hat lie twenty wooden tags with their numbers. He draws one tag for each guest. What that tree bears in autumn belongs to the guest. The gardener looks at the tag and puts it in his pocket, and there it stays until the harvest. Two years ago he still told people their number. Then a lady from the second floor sang to her tree every night, and her neighbours asked for their money back.

Oliver's tag went into the pocket like all the others. But at the gate stood the basket weaver, who needs the whole summer for her work and wanted to know at once how many baskets he would have to order. Oliver put on such a sad face that the gardener let him have one word. The word was "loam". How many baskets should Oliver order?

![Figure 1. The orchard with last autumn's baskets. Three soils, twenty trees, and one tree beside the well that does as it likes.](figs/01-en.svg)

## Four is a good answer to another question

The gardener keeps a book. Last autumn the twenty trees gave $80$ baskets together. That makes $80/20=4$ for a tree, and Oliver was on his way to the gate to order four.

Two things have to be believed before one can count on the book. The hand in the hat prefers no tag, so each tree has the chance $1/20$. And this autumn each tree will give what it gave last time. The gardener believes the second one because he has nothing better. We believe it with him, and we remember that it is a belief.

Alice asked to see the book, and sorted the trees by their soil.

| Soil | Baskets of its trees | Trees | Sum | Mean |
|---|---|---:|---:|---:|
| sand | 1, 1, 2, 2, 2, 2, 2, 2, 2, 4 | 10 | 20 | 2 |
| clay | 4, 4, 5, 6, 6 | 5 | 25 | 5 |
| loam | 5, 6, 7, 8, 9 | 5 | 35 | 7 |

On the loam, the good dark soil along the wall, not a single tree has as few as four baskets. The number $4$ is right for a tree of which one knows nothing. Oliver knows something. He can cross out the fifteen trees that do not stand on loam, and of the other five he takes the mean. That is $35/5=7$, and he ordered seven baskets.

![Figure 2. Each dot is a tree. Every soil has its own balance point, and all twenty trees together have a fourth one.](figs/02-en.svg)

The mean that is taken only over the cases that are still possible has a long name, the **conditional expectation**. The condition is what one has heard, here the word "loam". (The mean and the expectation are the same number, as in Chapter 4.) Write $X$ for the soil of the drawn tree and $Y$ for its baskets. Then

$$E[Y\mid X=\text{loam}]=7$$

and the upright line is read "if we know that". For sand the number is $2$ and for clay it is $5$. Oliver may still get five baskets, or nine. Seven is his best guess, and in what sense it is better than all other guesses we shall only see when somebody makes him pay for his mistakes. That is in the fifth tale.

## A row becomes a chance

The same thing can be read from a table with a cell for each pair, as in Chapter 7. The rows are the soils and the columns the baskets. A cell counts the trees that have both, and this count divided by $20$ is the chance of the cell.

![Figure 3. The whole orchard in one table. The empty cells are pairs that no tree has.](figs/03-en.svg)

Whoever hears "loam" keeps one row and throws the rest away. The five trees of this row had the chance $1/20$ each, together $5/20=1/4$. Now they are everything that can happen, and together they must have the chance $1$. So the row is divided by its own sum. Each loam tree gets $\tfrac1{20}:\tfrac14=\tfrac15$, and in the row of the sand, whose sum is $1/2$, each tree gets $1/10$.

![Figure 4. The row of the loam before and after. The bars keep their places and only grow until they add up to one.](figs/04-en.svg)

These new chances are the **conditional distribution** of $Y$, and with them the mean is worked out as always, value times chance: $5\cdot\tfrac15+6\cdot\tfrac15+7\cdot\tfrac15+8\cdot\tfrac15+9\cdot\tfrac15=7$. For the sand it is $1\cdot\tfrac2{10}+2\cdot\tfrac7{10}+4\cdot\tfrac1{10}=2$.

Two mistakes are easy here, the wrong divisor and the wrong direction. Oliver took the $1$ in the cell of the loam at five baskets, divided it by $20$ and got $1/20$. That is the chance to draw a loam tree with five baskets, before anybody has said a word. The other mistake is to read the column instead of the row. Suppose a note says only "four baskets". Then the possible trees are the three in the column of the four: one stands on sand, two on clay. The chance of sand is now $1/3$. But if the word was "sand", the chance of four baskets is $1/10$. The tree beside the well is counted both times, once among three trees and once among ten.

| What has been said | Trees still possible | What is asked | Chance |
|---|---:|---|---:|
| nothing | 20 | loam and five baskets | 1/20 |
| "loam" | 5 | five baskets | 1/5 |
| "sand" | 10 | four baskets | 1/10 |
| "four baskets" | 3 | sand | 1/3 |

![Figure 5. Somebody has seen four baskets and asks for the soil. Now the column is everything that is left.](figs/05-en.svg)

There are rows that cannot be divided. The gardener has a corner with peat, and no tree stands on it. Its row has the sum $0$, and a guess for "a tree on the peat" does not exist. Nobody can draw such a tag.

It can also happen that a word helps nothing. If the gardener says in which pocket the tag lies, the left or the right one, then all twenty trees are as likely as before, and so is each number of baskets. The best guess stays at $4$. In Chapter 2 we called two such things **independent**.

## From three means back to one

Oliver now had three means and wanted to save work next year. Instead of adding up twenty trees he would take the mean of the three means, $(2+5+7)/3$. He got about $4.67$. The book says $4$. Where does the rest come from?

It comes from giving the five trees of the loam as much to say as the ten trees of the sand. Half of the tags in the hat lead to the sand. So the $2$ must weigh one half, and the other two numbers one quarter each:

$$\tfrac12\cdot2+\tfrac14\cdot5+\tfrac14\cdot7=1+1.25+1.75=4$$

![Figure 6. Above, half of the weight lies at the 2 and the rod balances at 4. Below, the three weights are equal, and it balances too far to the right.](figs/06-en.svg)

This is always right, and one can see why without a new idea. The mean of a soil times the number of its trees gives back the baskets of that soil: $10\cdot2$, $5\cdot5$ and $5\cdot7$ are $20$, $25$ and $35$. Added up they are all $80$ baskets, and divided by $20$ they are the mean of all.

News of this kind is in the paper every week. Suppose the gardener plants ten more trees on the sand, and each of them gives two baskets. The mean of all falls from $4$ to $100/30$, about $3.33$. Is the orchard getting worse? No tree gives less, and sand, clay and loam still have the means $2$, $5$ and $7$. Only the weights are different. It is the same with the mean wage of a country when many young people begin to work. It can fall in a year in which nobody earns less than before. So with a mean one should ask for two things, the mean in each group and the size of the groups.

## The road so far

![Figure 7. From one word to a number for each soil, and back to the mean of all.](figs/07-en.svg)

::: {.verse}
**One Word**

| The hat was full of twenty trees,
| And four was fair for all of these.
| One whispered word, and out they went,
| The fifteen that it had not meant.
|
| The five that stayed stood in a line,
| From five the smallest up to nine.
| He found the place where they agree,
| And ordered seven for his tree.
|
| But if you mix the means again,
| Remember that the sand has ten.
| A little soil with trees so few
| May weigh no more than is its due.
:::

The weaver wrote "seven" in her order book. Then she took a cluster of apple blossom from the grass and put it on her little scale. It weighed exactly $3.2$ grams, and the tea house wanted to know how much of that was dew. The gardener opened another book, in which he had weighed four hundred clusters, wet and dry. Not one of them had weighed exactly $3.2$ grams. So the row was empty. Was there no best guess?

## The mathematical secret

> **Conditional distribution.** Let $X$ and $Y$ be random variables with a joint table $p(x,y)=P(X=x,\,Y=y)$, and let $p_X(x)=P(X=x)$ be the sum of the row of $x$. If $p_X(x)>0$, then
> $$p(y\mid x)=\frac{p(x,y)}{p_X(x)}$$
> is the chance of $Y=y$ if $X=x$ is known. For a fixed $x$ these numbers add up to $1$.
>
> **Conditional expectation.** If $E|Y|<\infty$, then
> $$g(x)=E[Y\mid X=x]=\sum_y y\,p(y\mid x)$$
>
> **The mean of the means.** With each mean weighted by the chance of its group,
> $$E[Y]=\sum_x E[Y\mid X=x]\,p_X(x)$$
> The sum goes over all $x$ with $p_X(x)>0$.

In the orchard $p(\text{loam},5)=1/20$ and $p_X(\text{loam})=1/4$, so $p(5\mid\text{loam})=1/5$. The letter $g$ is a rule: one gives it a soil, and it gives back a number of baskets. The soil itself is a word, so $X$ need not be a number here. Only $Y$ must be one, because a mean is taken of it. The condition $E|Y|<\infty$ says that the mean of the sizes is finite. With twenty trees that holds by itself. In an endless list the sum can grow without end, and then there is no mean.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A condition | One word from the gardener | It crosses out the cases that are no longer possible |
| Conditional distribution | One row, made larger until it adds up to one | The chances after the word |
| Conditional expectation | The balance point of one soil | The best guess after the word |
| Row and column | Four baskets on sand, sand among the fours | Two questions that sound alike |
| Independent | The left or the right pocket | A word that changes no guess |
| The mean of the means | The rod with unequal weights | Back to the mean of all |

## Think about it

1. In a school, $12$ children in the first class have on average $3$ pencils each, and $4$ children in the second class have on average $7$. What is the mean number of pencils of all children? What would Oliver say?
2. Another guest hears the word "clay". What are the chances of $4$, $5$ and $6$ baskets? Work out the best guess from these chances.
3. Three trees gave six baskets, two on clay and one on loam. The gardener says "six" and nothing else. What is the chance that the tree stands on loam?

::: {.answers}
**Answers.** 1. There are $12\cdot3+4\cdot7=64$ pencils and $16$ children, so the mean is $4$. Oliver would take $(3+7)/2=5$ and give the small class too much weight. 2. Two trees of five have $4$ baskets, one has $5$ and two have $6$. The chances are $2/5$, $1/5$ and $2/5$, and the mean is $4\cdot\tfrac25+5\cdot\tfrac15+6\cdot\tfrac25=5$. 3. The column of the six has three trees, and one of them stands on loam. The chance is $1/3$, while the chance of six baskets for a loam tree is $1/5$.
:::

## History notes

**A field with a long memory.** In autumn 1843 John Lawes and Joseph Gilbert began an experiment with winter wheat on the field Broadbalk at Rothamsted in England. The field is divided into strips. Each strip gets its own mixture of manure or mineral fertilizer, and one strip has had none since 1843. The first crop was harvested in summer 1844, and wheat still grows there every year. The question of the experiment is the question of this tale: how much wheat may a farmer expect if he knows how the strip was fed? One mean for the whole field would not tell him that.

*Source: Rothamsted Research, e-RA, "Broadbalk", experiment R/BK/1.*
