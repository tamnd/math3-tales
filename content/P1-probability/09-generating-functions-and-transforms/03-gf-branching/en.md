---
title: Will the Name Die Out?
form: 2
quote: "I am the last of the Quinces with this nose. The name is another matter, there are plenty."
by: "Ada Quince, to a painter of portraits"
---

The first page of the family book held one name, Augustus Quince, and a stain of plum jam. On the second page stood his two children, on the third page theirs, and so on. Each page had one generation: all those who were born into it and carried the name on. The last page was empty, and the family had asked how many more pages it should bind.

On Wednesday the archivist laid the book on the table. Oliver looked at the empty page and grew quiet. He had brought a black ribbon, in case a name should end that day. Nobody would be hurt by it. The people of an ended name live on under other names and come to tea as before. But a book that ends wants a ribbon.

Will there be an empty page some day, with no name on any page after it? How likely is that?

![Figure 1. The family book on Wednesday. Oliver has the ribbon ready.](figs/01-en.svg)

## A quarter, a quarter and a half

First we need a model. The archivist went through the old pages of this book and of many others. Of $100$ people with the name, about $25$ had no child who carried it on, $25$ had one, and $50$ had two. So we take these chances for each person who carries the name:

| Children who carry the name on | 0 | 1 | 2 |
|---|---:|---:|---:|
| Chance | $\frac14$ | $\frac14$ | $\frac12$ |

We also assume that the same table holds on each page, and that no person's number depends on the others. The mean is $0\cdot\frac14+1\cdot\frac14+2\cdot\frac12=1.25$. A page has on average a quarter more names than the page before it. On the hanger of tale 9.1, where $k$ children hang on the peg with the factor $s^k$, the table is

$$G(s)=\tfrac14+\tfrac14s+\tfrac12s^2$$

Such a story, in which each member of a generation has a chance number of children, is a **branching process**. The end of the name is called **extinction**.

![Figure 2. The first four pages. Barnaby has no child, and his line ends. Three names stand on the last written page.](figs/02-en.svg)

::: {.verse}
**The First Four Pages**

| Old Augustus Quince had two,
| Barnaby and Mary Lou.
| Barnaby had none at all,
| Just a parrot and a ball.
| Mary Lou had two again,
| Ada first, and later Ben.
| Three came next. Then, clean and white,
| Comes a page we cannot write.
:::

## Oliver ties the ribbon

Before you read on, make a guess. Is the name safe because the pages grow on average? Or is it lost, sooner or later?

Oliver was for lost. "Each page may be the last one," he said, "and there is no end of pages. So it must happen some day." And he tied the ribbon around the book.

It sounds right. If each page had the same danger, it would be right. But look at a page with ten names. The next page is empty only if all ten people have no child with the name, and the chance of this is $\frac14$ multiplied ten times by itself, less than one in a million. The danger is large while the page is short, and it nearly disappears when the page is long. An endless row of dangers that shrink so fast need not lead to a sure end. So we have to calculate.

## Ask the children

Begin small. Let $q_1$ be the chance that the name ends within one page after Augustus. This happens if he has no child, so $q_1=\frac14$.

Now two pages. Let $q_2$ be the chance that the name ends within two pages after him. We do not follow every possible family. We ask only how many children Augustus has:

| Children | Chance | What must happen then | Together |
|---:|---:|---|---:|
| 0 | $\frac14$ | Nothing, the name has ended | $\frac14$ |
| 1 | $\frac14$ | This child's line ends within one page: $q_1$ | $\frac14\cdot\frac14=\frac1{16}$ |
| 2 | $\frac12$ | Both lines end within one page: $q_1\cdot q_1$ | $\frac12\cdot\frac1{16}=\frac1{32}$ |

In the last line we may multiply, because the two children know nothing of each other. The sum is $\frac{8+2+1}{32}=\frac{11}{32}$, about $0.344$.

Look at what we have calculated: $\frac14+\frac14q_1+\frac12q_1^2$. This is our hanger, with $q_1$ in the place of $s$. And it goes on like that. Each child of Augustus is the beginning of a family of the same kind, only one page later. If $q_r$ is the chance that the name ends within $r$ pages, then $k$ lines all end within $r$ pages with the chance $q_r^k$. That is the factor of peg $k$ at $s=q_r$. So

$$q_{r+1}=G(q_r)$$

Until now $s$ was only there to keep the tickets apart. Here a chance has taken its place, and the hanger works like a machine: put in the chance for $r$ pages, and out comes the chance for one page more.

| Pages after Augustus | 1 | 2 | 3 | 4 | 5 | 10 | 20 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Chance that the name has ended | 0.250 | 0.344 | 0.395 | 0.427 | 0.448 | 0.489 | 0.499 |



## The staircase

Where does the row of numbers go? We draw the curve of $G$, and with it the slanted line on which the height is equal to $s$. Start at $0$. Go up to the curve: the height there is $q_1$. Go across to the line, and this height becomes the next $s$. Go up to the curve again: $q_2$. It is a staircase between the curve and the line.

![Figure 3. The staircase. Up to the curve, across to the line. The steps get smaller towards the first meeting. The marks q₁, q₂ and q₃ show how high the first three steps reach.](figs/03-en.svg)

The stairs lead to the place where the curve and the line meet. There $G(s)=s$, and the machine gives back what one puts in:

$$\tfrac12s^2-\tfrac34s+\tfrac14=0,\qquad\text{or}\qquad(2s-1)(s-1)=0$$

So there are two meetings, at $s=\frac12$ and at $s=1$. Oliver pointed at the second one. "One! I said so." It is true that $1$ solves the equation. But it does so for each family in the world, because $G(1)$ is always $1$. The equation alone does not tell us which meeting is ours. The staircase does.

It starts at $0$, below both meetings. The curve never goes down, as we saw in tale 9.1. So if $q_r$ is below $\frac12$, then $q_{r+1}=G(q_r)$ is at most $G\left(\frac12\right)=\frac12$. No step gets past the first meeting. And the numbers never fall: a family that has ended within $r$ pages has also ended within $r+1$ pages.

Numbers that only rise and never pass $\frac12$ come closer and closer to some height $h$. Which height is it? High up on the stairs, $q_r$ and the next number $q_{r+1}$ are both almost $h$. The curve has no jumps, so $G(q_r)$ is almost $G(h)$. But $G(q_r)$ is the next number, and that is almost $h$. So $G(h)=h$, and $h$ is a meeting. Below $\frac12$ there is none. The numbers go to $\frac12$.

The chance that the name of one Quince ends some day is $\frac12$.

Alice did not trust the stairs at once. She let the archivist's calculating machine invent $10{,}000$ families by our table, each with $100$ pages at most. When a page had $200$ names, she took this family as safe. In $5{,}015$ families the name ended. The chance $\frac12$ predicts $5{,}000$, and a number like this is usually wrong by about $50$. This proves nothing, but it would have shown a big mistake.

The machine can do one thing more. If we put a whole hanger into it, we get $G(G(s))$, and this is the hanger for the number of names two pages after Augustus. With $k$ children this number is a sum of $k$ independent counts, and by tale 9.2 such a sum has the hanger $G(s)^k$.

## Three other families

Is it always a half? No, that comes from the table. And often there is no first meeting before $1$ at all. Here are three families with other tables.

| Family | Chances of 0, 1, 2 children | Mean | The equation $G(s)=s$ | The name ends |
|---|---|---:|---|---|
| Shrinking | $\frac12$, $\frac14$, $\frac14$ | 0.75 | $(s-1)(s-2)=0$ | for sure |
| Level | $\frac12$, $0$, $\frac12$ | 1 | $(s-1)^2=0$ | for sure |
| Quince | $\frac14$, $\frac14$, $\frac12$ | 1.25 | $(2s-1)(s-1)=0$ | with the chance $\frac12$ |

The mean decides, and one can see why at the right end of the curve. All curves arrive at the point $(1,1)$, where the line also arrives. The line has the slope $1$. The curve has the mean as its slope there (tale 9.1). Let the mean be larger than $1$. Then the curve is steeper there than the line. Go back a small step from $(1,1)$: the curve falls more than the line, so it now lies below the line. But at $s=0$ the curve has the height $\frac14$, and the line has the height $0$. Between above and below there must be a crossing, and this is the first meeting.

If the mean is at most $1$ and two or more children are possible, the curve gets steeper all the way and reaches its largest slope at the end. Before it, its slope is smaller than $1$, so it stays above the line until $1$. There is only one meeting, and the staircase climbs to $1$. If two or more children are not possible, the curve is a straight line, and it also stays above, as long as $0$ children have some chance.

![Figure 4. Three curves and the line. Only the last curve arrives from below, and it has met the line before.](figs/04-en.svg)

The level family surprised everybody. On average one name is followed by one name, and still the name ends for sure. After $100$ pages about $98$ of $100$ such names have ended. The few that are left stand on pages with about $53$ names on average, and they alone keep the mean at $1$.

One family with the mean $1$ is an exception: if each person has exactly one child with the name, nothing is left to chance. Then the curve is the line itself, and the name never ends.

## Three names at the top of the page

Our answer $\frac12$ is for one person at the start. But Augustus is long past. On the last written page of the book there are three names, Clement, Dora and Ellis, and each of them is a new beginning. The name ends only if all three lines end. The lines are independent, so

$$\tfrac12\cdot\tfrac12\cdot\tfrac12=\tfrac18$$

![Figure 5. The chance that the name ends some day, for one, two, three and four names on the last page.](figs/05-en.svg)

## The road so far

![Figure 6. From one page to all pages.](figs/06-en.svg)

The archivist wrote under the question of the family: "With the chance $\frac18$ the pages will end some day. With the chance $\frac78$ no number of pages is enough. Please bind on." Oliver untied the ribbon and laid it between the leaves, as a bookmark.

While the ink dried, everybody waited for somebody to ring at the door and take the book home. How long would it be? An hour, or two and a half, or two and a quarter? A waiting time can stop between any two pegs. What does a hanger look like when the values have no steps?

## The mathematical secret

> **Model:** one member at the start. Each member has $k$ children with the chance $p_k$, independently of all others. Let $G$ be the generating function of this table, and $m$ its mean.
>
> **Page by page:** the chance $q_r$ that the family has ended within $r$ generations is given by $q_1=G(0)$ and $q_{r+1}=G(q_r)$. The size of generation $2$ has the function $G(G(s))$, generation $3$ has $G(G(G(s)))$, and so on. The mean size of generation $r$ is $m^r$.
>
> **Extinction:** the chance $q$ that the family ends some day is the **smallest** solution of $G(s)=s$ between $0$ and $1$.
>
> **The mean decides:** if $p_1<1$, then $q=1$ for $m\le1$, and $q<1$ for $m>1$.
>
> **More members:** with $n$ independent members at the start the chance is $q^n$.

How to read the signs: a small $r$ counts the generations after the first one, and $m^r$ is $m$ multiplied $r$ times. $G(G(s))$ says "first calculate $G(s)$, then put the result into $G$". The same rule holds for each sum with a chance number of terms: if the number of terms has the function $G_N$, each term has $G$, and all are independent, then the sum has $G_N(G(s))$. The rule of the smallest solution is true for all tables, also with more than two children, and the reason is the staircase of the tale.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Branching process | One page for each generation | Describe names, cells or copied messages |
| Ask the children | A table with one row for each number of children | Get the next chance from the last one |
| The step $q_{r+1}=G(q_r)$ | A machine that adds one page | Calculate without a list of all families |
| Smallest solution | The first meeting on the staircase | Find the chance of extinction |
| Mean and $1$ | The curve arrives from above or from below | See if the end is sure |
| $q^n$ | Three names on the last page | Start with more than one member |

## Think about it

1. A drop of soup holds one cell. After an hour a cell has either died or become two, each with the chance $\frac12$. Then it goes on in the same way. What happens in the long run?
2. In another family the number of children has the hanger $\frac1{16}(1+3s)^2$. Check that $s=\frac19$ and $s=1$ are the two solutions of $G(s)=s$. What is the chance that this name ends?
3. The Quinces come to a year in which all three people of the last page have two children each. What is now the chance that the name ends some day?

::: {.answers}
**Answers.** 1. This is the table of the level family, with the mean $1$. So the cells die out for sure, although their mean number stays at $1$. 2. $\frac1{16}\left(1+\frac39\right)^2=\frac1{16}\cdot\frac{16}9=\frac19$, and $\frac1{16}\cdot4^2=1$. An equation with a square has at most two solutions. The name ends with the chance $\frac19$, the smaller one. 3. There are six names on the new page, so the chance is $\left(\frac12\right)^6=\frac1{64}$.
:::

## History notes

**The second meeting.** Francis Galton asked in the "Educational Times" how many family names die out in the course of time. He got one answer, and it was wrong. So the Reverend H. W. Watson took up the problem, and in the 1870s both published it together. Watson put the function into itself, page after page, as we did. In one of his examples the mean was $1.25$, and after ten generations he printed the chance $0.533$. (We get $0.534$.) He then took the solution $1$ and wrote that all surnames tend to extinction. His own numbers go to about $0.553$, as we calculated for this note. It is the smaller solution of his equation.

*Source: H. W. Watson and F. Galton, "On the Probability of the Extinction of Families", Journal of the Anthropological Institute 4 (1875), pages 138 to 144.*
