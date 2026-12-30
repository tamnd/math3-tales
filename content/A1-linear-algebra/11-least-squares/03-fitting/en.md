---
title: The Straight Line through the Mistakes
form: 2
quote: "According to the ruler I am due on the moon in 526 million years, and nobody has asked whether I am free."
by: "The apple tree, two leaves"
---

Henry had planted the tree himself, which made it hard to be angry with it. The observatory sits so deep in the hill that the grass looks in at its window, and the big telescope looks out just over the sill, $12$ centimetres above the ground. This spring it looked at Saturn, and Saturn stood so low over the southern hills that the telescope lay almost flat. Between the two there now stood a very young apple tree, two leaves on a thin stem, and every Sunday it stood a little higher.

Henry had measured it for five Sundays, on his knees in the wet grass, and counted the weeks from the first one.

| Week | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Height (cm) | 2 | 3 | 5 | 5 | 8 |

![Figure 1. The apple tree on five Sundays, and the sill over which the telescope looks.](figs/01-en.svg)

In which week would the leaves cover Saturn? To answer this one needs a rule that leads from the week to the height. But the five numbers do not climb evenly. In one week the tree grew two centimetres, in the next week nothing, and then three.

## The unknowns are not what you think

The simplest rule is a straight line: so much at the beginning, and then so much more in each week.

$$y=a+bt$$

At school $t$ and $y$ are the unknown letters. Here it is the other way round. The weeks $t$ and the heights $y$ stand in Henry's table, and nobody is looking for them. We are looking for $a$, the height at the start, and $b$, the growth in one week, which is called the slope of the line. (This $b$ is a single number and not a list of readings. The readings are called $y$ here.) Each Sunday gives one equation for these two:

$$a=2,\quad a+b=3,\quad a+2b=5,\quad a+3b=5,\quad a+4b=8$$

Two unknowns and five equations: no line obeys them all, for no line goes through all five dots. To choose the line whose misses have the smallest sum of squares is called **fitting a line**. The best one is the **regression line**.

Oliver laid his ruler on the paper and found a line that goes exactly through three dots, $y=2+t$. No line touches more than three. He put his pencil away, for he did not see how anyone could beat three.

![Figure 2. Oliver's line and the regression line. Each miss is measured straight up or down, and each has its square of paper.](figs/02-en.svg)

| Week | Height | Oliver's line | Its miss | Regression line | Its miss |
|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 2 | 0 | 1.8 | 0.2 |
| 1 | 3 | 3 | 0 | 3.2 | −0.2 |
| 2 | 5 | 4 | 1 | 4.6 | 0.4 |
| 3 | 5 | 5 | 0 | 6.0 | −1.0 |
| 4 | 8 | 6 | 2 | 7.4 | 0.6 |
| **Sum of squares** | | | **5** | | **1.6** |

The better line, $y=1.8+1.4t$, touches no dot at all. Oliver's line pleases three Sundays and forgets the last one, and the last one alone costs him four squares of paper out of five. We want a line that stays near all of them. To touch some of them is worth nothing extra.

Why do we measure the misses straight up and down, and not by the shortest way to the line? Because it was certainly Sunday, but the height is not so certain. Grass is uneven, and a tree with two leaves droops when it is tired. The mistake is in the height, and so the miss is a height too.

## Where the line comes from

Alice did not try lines until one was good. She wrote the five equations as one table. Each Sunday has its row. The numbers beside $a$ form a column of ones, and the numbers beside $b$ form the column of the weeks.

![Figure 3. The five Sundays as a matrix. The fit is a mixture of only two columns.](figs/03-en.svg)

Now the problem is an old friend. There is a point with five coordinates, the heights $(2,3,5,5,8)$. There is a plane, made of all mixtures of the two columns. We look for the point of the plane that is nearest to the heights. For this the residual must stand at a right angle to both columns, and that gives the normal equations $A^{\mathsf T}A\hat{\mathbf x}=A^{\mathsf T}\mathbf y$:

$$\begin{aligned}5a+10b&=23\\10a+30b&=60\end{aligned}$$

The $5$ counts the Sundays, $10$ is the sum of the weeks, $30$ the sum of their squares, and $23$ the sum of the heights. In $60$ each height is multiplied by its week. Take the second equation and subtract the first one twice. That leaves $10b=14$. So $b=1.4$ and $a=1.8$.

The tree grows $1.4$ centimetres a week, as far as a straight line can tell. The $1.8$ is what the line says for week $0$. Henry had measured $2$, and the line is allowed to disagree with him.

## The pin in the middle

Add up the misses of the regression line: $0.2-0.2+0.4-1.0+0.6=0$. This is no luck. One of the columns consists of ones, and the residual stands at a right angle to it. Its dot product with the ones is nothing but the sum of the misses.

If the misses add up to $0$, then the five heights together are exactly as much as the five values of the line together. This is the first normal equation, $23=5a+10b$. Divide it by $5$, and it says $4.6=a+2b$. On the left stands the mean height, and on the right stands what the line says for week $2$, the mean week. So we can put a pin through the paper at $(2,\ 4.6)$. The best line goes through this pin, and we only have to turn it until the slope is right.

![Figure 4. The regression line always goes through the mean point. Only the slope is still to be found.](figs/04-en.svg)

Count weeks and heights from the pin, and one unknown is left, the slope. For one unknown there is one test, and it says $b\cdot10=14$:

| Weeks from the mean | −2 | −1 | 0 | 1 | 2 | Sum |
|---|---:|---:|---:|---:|---:|---:|
| Height from the mean | −2.6 | −1.6 | 0.4 | 0.4 | 3.4 | 0 |
| The two multiplied | 5.2 | 1.6 | 0 | 0.4 | 6.8 | 14 |
| Weeks multiplied by themselves | 4 | 1 | 0 | 1 | 4 | 10 |

So $b=14/10=1.4$ again. The Sundays far from the middle have more to say about the slope than the Sundays near it, just as one turns a gate by its end and not by its hinge.

Oliver, who did not like to wait for Sundays, once measured the tree five times in one afternoon. He got $4.9$, $5.1$, $5$, $5.2$ and $4.8$. His dots stood exactly above each other. Every line through their mean point is then equally good, the steep ones too, because he had never seen the tree in any other week. The column of weeks was $(2,2,2,2,2)$, two times the column of ones, and the columns were not independent. For a line we need at least two different moments.

![Figure 5. Five measurements at one moment. The height is known well, and the slope not at all.](figs/05-en.svg)

## A curve that forgives nothing

But trees do not grow with a ruler at their backs. Can the best curve be bent? Yes, and nothing in the method changes. For $y=a+bt+ct^2$ we give the matrix one more column, with the squares $0,1,4,9,16$. "Linear" does not mean that the picture is straight. It means that the unknown amounts $a$, $b$ and $c$ each stand alone, multiplied by known numbers and added up. A rule such as $y=a\cdot b^t$, for a thing that doubles and doubles, is not linear: there one unknown is multiplied by the other, and our two tests are not enough.

Oliver was delighted. If one bend made the misses smaller, more bends would make them smaller still. He added $t^3$ and $t^4$, and then he had five columns for five Sundays, and his curve went through every dot. The sum of the squares was $0$. He said that mathematics had now nothing left to improve.

![Figure 6. The line misses every dot. The curve with t⁴ meets every dot, and then it shoots out of the garden.](figs/06-en.svg)

| Highest power | Sum of squares | It says for week 5 | It says for week 6 |
|---|---:|---:|---:|
| $t$ | 1.6 | 8.8 cm | 10.2 cm |
| $t^2$ | 1.31 | 9.8 cm | 12.2 cm |
| $t^3$ | 0.91 | 12.6 cm | 20.6 cm |
| $t^4$ | 0 | 27 cm | 83 cm |

On the next Sunday they all went out to look, and Henry knelt down in the grass. The tree was $9$ centimetres high.

The sum of squares never grows when we add a power, because the old curves are still allowed. That does not make the new curve wiser. The heights contain the tree, but they also contain wet grass and tired leaves. With as many unknowns as Sundays, the curve learns all of it by heart, the mistakes too. This is called **overfitting**. A sum of squares of $0$ is no proof that the curve is good, for it only knows the Sundays that were used. A new Sunday knows better. So keep a few measurements back, and let them be the judge.

## How far may one ask?

::: {.verse}
**The Tree That Went to the Moon**

| A tree stood four weeks in its bed
| And climbed from two to eight.
| "Then it will reach the moon," he said,
| "And I can give the date."
|
| He ruled his line through cloud and star,
| He ruled it past the rain.
| The moon was waiting, round and far,
| And he ruled on again.
|
| Five hundred million years went by
| And still his hand was steady.
| The tree, eleven metres high,
| Had stopped its growth already.
|
| A line can speak of weeks we knew
| And maybe one week more.
| But what a tree will later do
| It has not seen before.
:::

The date was correctly calculated. At $1.4$ centimetres a week the tree needs about $526$ million years. But the five Sundays say nothing about old trees. They cannot know that an apple tree stops growing. The further one goes from the measurements, the less they can promise, and no small sum of squares changes that.

Henry's question lies nearer. The line reaches the sill, $12$ centimetres, when $1.8+1.4t=12$, which is a little after week $7$. That is two or three Sundays away. He wrote "Saturn" on every night of the next two weeks, went on measuring, and promised the tree a better place before the winter. In the same way a doctor lays a line through the heights of a child, and an engineer through the lengths of a spring that carries more and more weight. They trust the slope, and beyond the last measurement they become careful.

## The road so far

![Figure 7. From five Sundays to a forecast.](figs/07-en.svg)

::: {.verse}
**What the Line Knows**

| Go up or down from dots, and see
| How large each paper square must be.
| The line that needs the least is best,
| And on the middle it will rest.
| Add bend on bend, it meets each dot
| And thinks it knows what it does not.
:::

Henry copied everything into the big book of the observatory. There the weeks are not counted from a tree. They are counted from the first night, thirty years ago, so his five Sundays were the weeks $1560$ to $1564$. Then he put the numbers into his calculating machine, a brass one with four little windows, to have the slope confirmed. The machine hummed, rattled, and put out its paper tongue. What had it swallowed? That is the next story.

## The mathematical secret

> **The regression line.** Let $(t_1,y_1),\dots,(t_m,y_m)$ be points, not all with the same $t_i$. The line $y=\hat a+\hat bt$ with the smallest sum $\sum(y_i-a-bt_i)^2$ is the only one with $A^{\mathsf T}A\binom{\hat a}{\hat b}=A^{\mathsf T}\mathbf y$, where the $i$-th row of $A$ is $(1,\ t_i)$.
>
> **Its formulas.** With the means $\bar t$ and $\bar y$:
> $$\hat b=\frac{\sum(t_i-\bar t)(y_i-\bar y)}{\sum(t_i-\bar t)^2},\qquad \hat a=\bar y-\hat b\,\bar t$$
> The line goes through $(\bar t,\bar y)$, and its residuals add up to $0$.
>
> **Curves.** For $y=c_0+c_1t+\cdots+c_dt^d$ the $i$-th row of $A$ is $(1,\ t_i,\ t_i^2,\ \dots,\ t_i^d)$. If at least $d+1$ of the $t_i$ are different, there is exactly one best curve. With exactly $d+1$ points at different $t_i$, it goes through all of them.

Read $\sum$ as "add up for all measurements", $\bar t$ as "the mean of the $t_i$", and the hat as "the best". The number $d$ is the highest power. It makes the curve more bent and does not make the problem harder in kind.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Unknowns $a$ and $b$ | The table is known, the line is looked for | Turn dots into equations |
| Upright misses | Squares of paper on the dots | Compare two lines fairly |
| Mean point | The pin through the paper | Find the line with one unknown less |
| Different moments | Five Sundays, not one afternoon | Be sure that there is a slope |
| More columns | A column for each power | Fit bent things with the same method |
| Overfitting | The curve that learnt the wet grass by heart | Judge a rule by a new Sunday |
| Range of a rule | The line near its five dots | Know how far a forecast may go |

## Think about it

1. Another tree is $1$, $2$ and $4$ centimetres high in the weeks $0$, $1$ and $2$. Find the pin and the slope.
2. Henry's ruler was worn at its end, and each height is $2$ centimetres too small. What happens to $\hat a$ and $\hat b$ when he repairs all the numbers?
3. A curve goes through all twelve points of a table, and its owner is proud. What do you ask him for?

::: {.answers}
**Answers.** 1. The mean week is $1$ and the mean height is $7/3$. From the mean, the weeks are $-1,0,1$, so $\hat b=(-1\cdot1+0\cdot2+1\cdot4)/2=3/2$, and $\hat a=7/3-3/2=5/6$. (One may use the heights themselves here, because the weeks from the mean add up to $0$.) 2. Every height grows by $2$, and so does $\hat a$. The slope stays, because the differences stay. 3. For a thirteenth point that he did not use. And how many unknowns are in his curve? If there are twelve, it had to go through the points, whatever they were.
:::

## History notes

**A planet found again.** On 1 January 1801 Giuseppe Piazzi discovered the small planet Ceres. He could follow it over only nine degrees of its path before it disappeared behind the sun. Several astronomers predicted where it would come out again. The prediction of Carl Friedrich Gauss was very different from the others, and on 7 December Ceres was found almost exactly where he had said. He had used least squares, although he did not say so at the time. Our apple tree explains a part of this. A path around the sun may not bend as it likes. A few numbers describe it, and so a short piece, if it is measured with care, can already say a great deal.

*Source: MacTutor History of Mathematics, "Johann Carl Friedrich Gauss".*
