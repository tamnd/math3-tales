---
title: Two Ways to See One Secret
form: 2
quote: "Every point of me is a right answer. People find this most unhelpful."
by: "The chalk line of the first weighing"
---

Mr Edmund weighed everything twice. He weighed the tea twice and the cinnamon twice, and once, when nothing else was left in the shop, he had weighed the cat twice, and it had upset him for a week that the cat had been heavier the second time. His shop stood at the corner of the square, under a wooden sign that said *Edmund & Sons. Spices, tea and goods from afar.* Nobody had ever seen the sons.

On this particular morning he sat on the floor between his sacks, and his moustache hung down on both sides like a pair of scales with nothing in either pan. He had lost the notebook with the weight of everything. He could not weigh the sacks again, because all his iron weights were away at the smith's to be repaired, and a pair of scales without weights can only shrug. The ship came for the sacks at noon, and the captain wanted to know how heavy one sack of tea was, and one sack of cinnamon.

All that Mr Edmund had left was a slip of paper from the evening before, with two weighings on it. He gave it to Professor Abel, and the professor, who never kept a riddle to himself, gave it to Alice and Oliver.

| Weighing | On the scales | Weight |
|---|---|---:|
| First | 1 sack of tea and 1 sack of cinnamon | 10 kg |
| Second | 2 sacks of tea and 1 sack of cinnamon | 16 kg |

All the sacks of tea have the same weight, and so do all the sacks of cinnamon. How heavy is one sack of each?

![Figure 1. The two weighings. T is a sack of tea, and C is a sack of cinnamon.](figs/01-en.svg)

## A guess must please both weighings

Oliver read the first line and stopped there, because he thought that he had finished. There were two sacks, and there were ten kilograms. He had been brought up to share fairly, so he gave five to each. It fitted perfectly. Then Alice made him read the second line: two sacks of tea and one of cinnamon would be $5+5+5=15$ kilograms, and the slip said $16$.

To speak about a number that we do not know yet, we give it a letter. Let $x$ be the kilograms in one sack of tea, and let $y$ be the kilograms in one sack of cinnamon. Such a letter is called an **unknown**. Now each weighing becomes an equation:

$$\begin{aligned}x+y&=10\\2x+y&=16\end{aligned}$$

Several equations that must hold at the same time are called a **system**. A **solution** is a pair of numbers that makes all of them true. Alice tested five pairs.

| Tea $x$ | Cinnamon $y$ | First weighing, must be 10 | Second weighing, must be 16 | Solution? |
|---:|---:|---:|---:|---|
| 5 | 5 | 10 | 15 | no |
| 7 | 3 | 10 | 17 | no |
| 7 | 2 | 9 | 16 | no |
| 8 | 0 | 8 | 16 | no |
| 6 | 4 | 10 | 16 | yes |

Look at the column of the first weighing. Three different pairs fit it, and there are many more. One equation alone cannot choose between them.

Perhaps you have seen the answer already: the second weighing has one sack of tea more than the first, and it is $6$ kilograms heavier. That is a good trick, and the next tale makes a method out of it. But is $(6,4)$ the only solution, or only the first one that we met? A list of guesses cannot say. The professor took a piece of chalk and led everybody out into the yard.

## The picture of the rows

The yard behind the shop was paved with square stones. The professor drew two chalk lines as axes. A step to the right meant one kilogram more in the sack of tea, and a step up meant one kilogram more in the sack of cinnamon. So every place in the yard was a guess. Five steps to the right and five steps up stood the guess of Oliver.

Then he gave the children two rules. Oliver was allowed to stand only where the first weighing was right, where $x+y=10$. Alice was allowed to stand only where the second weighing was right, where $2x+y=16$.

Oliver soon noticed how he had to walk. If he took one step to the right, the tea became $1$ kilogram heavier, so the cinnamon had to become $1$ kilogram lighter, and he had to take one step down. It was the same everywhere, so all his places lay on one straight line. He could also stop between the stones, for example at $6.5$ and $3.5$.

![Figure 2. All the places where the first weighing is right. One step to the right always costs one step down.](figs/02-en.svg)

Alice had two sacks of tea in her weighing. When she took one step to the right, both became heavier, so she had to go down two steps. Her places lay on a straight line too, but a steeper one.

They walked towards each other, and both looked only at the chalk, as careful people do. There was a bump. Mr Edmund heard it from the shop, and from sheer habit he would have liked to hear it a second time.

![Figure 3. The row picture. The only place where both children may stand is the crossing, 6 for tea and 4 for cinnamon.](figs/03-en.svg)

::: {.verse}
**The Meeting in the Yard**

| He only stood where ten was right,
|     She only where sixteen.
| They kept their eyes upon the chalk
|     And never looked between.
|
| One step across, one step straight down,
|     Went Oliver with care.
| One step across and two steps down
|     Brought Alice, unaware.
|
| "Excuse me, this is mine!" said he.
|     "It's also mine," said she.
| And so they found, with two sore heads,
|     Where both of them could be.
:::

This is the **row picture**. Each equation is one row of the system, and it draws one line. A solution is a point that lies on both lines. And now we know what the list of guesses could not say. Two straight lines in different directions cross in exactly one point, so there is exactly one solution: tea $6$ kilograms, cinnamon $4$ kilograms.

## The picture of the columns

The professor wiped the yard clean and asked another question: what does one kilogram of tea do?

Suppose that every sack of tea becomes $1$ kilogram heavier. The first weighing has one sack of tea, so it goes up by $1$. The second weighing has two sacks of tea, so it goes up by $2$. We can write this as an arrow, one of the vectors of chapter 1: $1$ to the right and $2$ up. In the same way, one kilogram more in every sack of cinnamon adds $1$ to both weighings, and this is the arrow $1$ to the right and $1$ up.

The yard has a new meaning now, and we must not mix it up with the old one. A step to the right is a kilogram on the scales in the first weighing. A step up is a kilogram in the second weighing. The place that we want to reach is $10$ to the right and $16$ up. How many tea arrows and how many cinnamon arrows take us there? In the brackets below, the upper number says how far to the right an arrow goes, and the lower number says how far up.

$$x\begin{pmatrix}1\\2\end{pmatrix}+y\begin{pmatrix}1\\1\end{pmatrix}=\begin{pmatrix}10\\16\end{pmatrix}$$

![Figure 4. One kilogram of tea, one kilogram of cinnamon, and the target.](figs/04-en.svg)

Alice walked it. Six tea arrows took her to $(6,12)$, and four cinnamon arrows took her from there to $(10,16)$. With another number of arrows she would have ended somewhere else. A part of an arrow is allowed too: tea of $6.5$ kilograms would be six arrows and a half.

![Figure 5. The column picture. Six arrows of tea and four arrows of cinnamon end exactly at the target.](figs/05-en.svg)

This is the **column picture**. It works because every kilogram does the same as the one before it: the sixth kilogram of tea adds the same arrow as the first. A sum of multiples of arrows like this one is called a **linear combination** of the arrows.

| | Row picture | Column picture |
|---|---|---|
| What we draw | One line for each weighing | One arrow for each kind of sack |
| A step to the right means | 1 kg more in a sack of tea | 1 kg more in the first weighing |
| A step up means | 1 kg more in a sack of cinnamon | 1 kg more in the second weighing |
| The solution is | The point where the lines cross | How many of each arrow we use |

## One table for both

Take the words away from the slip, and keep only the numbers of the sacks. What remains is a small table, a **matrix**. Each row is a weighing, and each column is a kind of sack.

We write the whole system as $A\mathbf x=\mathbf b$. Here $A$ is the table of the numbers of sacks, $\mathbf x$ is the pair of unknowns, and $\mathbf b$ is the pair of results from the scales. To multiply $A$ by $\mathbf x$, go along a row, multiply each number of sacks by the weight of its kind, and add. With $6$ and $4$, the first row gives $1\cdot6+1\cdot4=10$, and the second gives $2\cdot6+1\cdot4=16$.

![Figure 6. The line Ax = b, written out. Along a row of A we get an equation. Down a column we get an arrow.](figs/06-en.svg)

Read by rows, $A$ gives the two equations. Read by columns, it gives the walk with the arrows, since $6$ times the first column and $4$ times the second column add up to the same two results.

## When the lines do not cross

Mr Edmund was so pleased that he made a rule on the spot: two kinds of sacks, two weighings, one answer. The professor shook his head and changed the second weighing. This time there were $2$ sacks of tea and $2$ sacks of cinnamon.

Now the line of Alice goes down one step for each step to the right, just as the line of Oliver does. If the scales show $20$ kilograms, the two lines are the same line, and every place on it is a solution. If the scales show $21$ kilograms, the lines run side by side and never meet, and there is no solution. At least one of the weighings must be wrong.

The column picture shows the same trouble in its own way. The arrow of the tea is $(1,2)$, and the arrow of the cinnamon is $(1,2)$ too. Whoever has only these two arrows can never leave one straight street. The target $(10,20)$ lies on that street, and many walks go there. The target $(10,21)$ lies beside it, and no walk ever reaches it.

![Figure 7. One solution, no solution, or infinitely many. Above are the rows, and below are the columns.](figs/07-en.svg)

So the number of weighings does not decide. What decides is whether the second weighing says something new, and whether it contradicts the first one. Tale 2.4 will look at this closely.

## More sacks, and what "linear" means

With three kinds of sacks there are three unknowns, and a guess is a point in space. An equation is then no longer a line but a **plane**, a flat surface without an end. Look into a corner of the room. Two walls meet in an edge, and the floor cuts the edge in one point. Three planes usually do the same, and then they have one common point.

![Figure 8. Three planes and their common point, as in the corner of a room.](figs/08-en.svg)

With a hundred unknowns nobody can draw a picture, but the words stay the same: a solution fits all the rows, and it says how much of each column to take. A scanner in a hospital has far more than a hundred. It sends thin rays through the body, and after a calculation each ray gives one total for all the small cubes on its way. Each ray is a weighing, and each small cube is a sack.

All this needs equations of one kind. In a **linear** equation, each unknown is only multiplied by a fixed number, and the results are added. So $3x-2y=5$ is linear. The equations $xy=24$ and $x^2+y=10$ are not. Their pictures are curves, and a curve can meet a line in two points and not in one: $xy=24$ meets the line of Oliver at $(4,6)$ and again at $(6,4)$.

## The road so far

![Figure 9. From the slip of paper to the answer, by two ways.](figs/09-en.svg)

The ship left at noon with the right weights in its papers. Mr Edmund began a new notebook, and he wrote every number in it twice.

::: {.verse}
**Across and Down**

| Each row draws one straight line of chalk,
| Where every guess that fits may walk.
| And where the lines cross, there you'll find
| The guess that fits both rows combined.
| Each column is a step. So take
| Six steps of tea, and after, make
| Four more of cinnamon, and then
| You're sixteen up, and right by ten.
| One table holds both ways to go:
| By columns, or along a row.
:::

Under the slip lay another one, and this one had three kinds of sacks on it. A drawing in space is a poor tool for reading off a number, and a drawing with four kinds of sacks does not exist. Is there a way to the answer that needs no picture at all?

## The mathematical secret

> A **system of $m$ linear equations** in the unknowns $x_1,\dots,x_n$ is
>
> $$a_{i1}x_1+a_{i2}x_2+\cdots+a_{in}x_n=b_i\qquad(i=1,\dots,m).$$
>
> **Matrix form:** $A\mathbf x=\mathbf b$. The matrix $A$ has the number $a_{ij}$ in row $i$ and column $j$.
>
> **Row picture:** if $n=2$ and the coefficients of a row (the numbers before the unknowns) are not all $0$, the row is a line. If $n=3$, it is a plane. A solution is a point that lies on all of them.
>
> **Column picture:** $x_1\mathbf a_1+x_2\mathbf a_2+\cdots+x_n\mathbf a_n=\mathbf b$, where $\mathbf a_j$ is column $j$ of $A$. The system has a solution exactly when $\mathbf b$ is a linear combination of the columns.

The number $a_{ij}$ has two small numbers at its foot. The first one says which equation, and the second one says which unknown. In the slip, $a_{21}=2$: in the second weighing there are two sacks of the first kind.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| System and solution | A guess that pleases both weighings | Say many facts at the same time |
| Row picture | Two chalk lines and a bump | See if there is an answer, and how many |
| Column picture | Six steps of tea, four steps of cinnamon | See which results can be reached at all |
| Matrix form | One table, read across or down | Write a large system in a short way |
| Linear | Every kilogram adds the same arrow | Know when lines and arrows may be used |

## Think about it

1. Mr Edmund finds out that the first weighing was $11$ kilograms and not $10$. Which of the two lines in Figure 3 moves? Does the weight of the tea change, or of the cinnamon, or of both?
2. In the column picture, Alice first walks all the cinnamon arrows and then all the tea arrows. Does she still arrive?
3. A third weighing, $2$ sacks of tea and $3$ sacks of cinnamon, shows $25$ kilograms. What does the row picture look like now?

::: {.answers}
**Answers.** 1. Only the line of Oliver moves, one step up. The crossing slides along the line of Alice to $(5,6)$, so both weights change, although only one number was wrong. 2. Yes. She passes other places, but the sum of the arrows is the same in any order. 3. The third line does not go through $(6,4)$, because $2\cdot6+3\cdot4=24$. So no point lies on all three lines, and the system has no solution. At least one weighing is wrong, but the system does not say which one.
:::

## History notes

**The weight in the vault.** For more than a hundred years, there was one thing in the world that weighed exactly one kilogram, because the kilogram was defined as the mass of this thing. It was a small polished cylinder of platinum and iridium, cast in 1879, and it was kept in a vault with three locks on the outskirts of Paris. Its nickname was *Le Grand K*, the Big K. All other weights depended on a comparison with it. In November 2018, the international scientific community voted to define the kilogram without it. As long as the old definition held, every pair of scales gave an answer in the same unknown: how many times as heavy as the Big K?

*Source: "Kilogram: Introduction", National Institute of Standards and Technology.*

**Two lines for "equal".** The sign $=$ appeared in print for the first time in 1557, in *The Whetstone of Witte* by Robert Recorde. He chose two parallel lines of the same length, he wrote, "bicause noe 2, thynges, can be moare equalle". His lines were longer than ours. The sign did not appear in print again until 1618.

*Source: J. Miller, "Earliest Uses of Symbols of Relation", MacTutor.*
