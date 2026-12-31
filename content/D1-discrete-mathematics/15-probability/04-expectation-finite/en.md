---
title: What One May Expect
form: 2
quote: "On average I am on the right head once a day. Today I was on nobody's."
by: "One of ten black hats"
---

The hat stand of the weather house stood beside the window, which had been a mistake for sixty years. On Wednesday evening it turned out to be a mistake ten times over. The gust had put out the lamp and swept ten black hats onto the floor, and the matches lay in a puddle of tea.

So each of the ten councillors picked up a hat in the dark, put it on, and went down the hill with as much dignity as the hat allowed. They were ten hats of the same make, with the owner's name inside. Under the street lamp at the bridge they looked. By then nine councillors had already found that their heads had changed size. The tallest wore his hat like a lid, and another one had to be led by the elbow, because his came down to his chin.

Oliver, who had gone along to hold the elbow, came back with the count: one right hat in ten. Was that good luck or bad luck? Alice wanted to know how many right hats one may expect on such an evening.

"That depends on who took whose," said Oliver. "If Mr Ash has the hat of Mr Birch, then Mr Birch can't have it. And then he takes somebody else's, and so on." He had begun to draw arrows between ten names, and after the fourth name one could not see the paper any more.

## Three hats

So Alice made it smaller. Three councillors, Ash, Birch and Cole, and three hats. There are six ways to hand them out. In the dark the hats feel alike, so there is no reason to give one way more weight than another. Each gets $\frac16$. She made a mark, a $1$, for each man with his own hat.

| Hats taken by Ash, Birch, Cole | Ash | Birch | Cole | Own hats |
|---|---:|---:|---:|---:|
| A, B, C | 1 | 1 | 1 | **3** |
| A, C, B | 1 | 0 | 0 | **1** |
| B, A, C | 0 | 0 | 1 | **1** |
| B, C, A | 0 | 0 | 0 | **0** |
| C, A, B | 0 | 0 | 0 | **0** |
| C, B, A | 0 | 1 | 0 | **1** |

The last column gives a number to each outcome. Such a rule is called a **random variable**. The name promises more than it holds: nothing in it varies while you look at it, and the chance is only in which row you get. Now multiply each value by its weight, and add:

$$3\cdot\frac16+1\cdot\frac36+0\cdot\frac26=1$$

This is the **expectation** of the random variable, or its mean value: values times weights, and then the sum. If the councillors lost their hats on very many evenings, about one hat per evening would come out right.

![Figure 1. The values 0, 1 and 3 with their weights on a beam. The beam is level if you hold it at the expectation 1.](figs/01-en.svg)

Do not expect the expectation. For three hats the outcome $2$ never comes, because if two men have their own hats, the third hat is the right one as well. And a die has the expectation $(1+2+3+4+5+6)/6=3.5$, although nobody has ever thrown three and a half. It says where the middle of all the weights is, and no more.

## Down instead of across

For ten hats the table would have $3\,628\,800$ rows. The paper of Oliver was already full. But look once more at the marks in the small table. There are six of them. Alice had added them across, row by row. What if you go down?

![Figure 2. The same six marks, added across and added down. No mark is lost and none is new.](figs/02-en.svg)

In the column of Ash there are two marks. Two rows of six: that is the chance $\frac13$ that Ash gets his own hat. Birch has $\frac13$ too, and so has Cole. Together:

$$\frac13+\frac13+\frac13=1$$

It is the same $1$, and it has to be, because they are the same six marks. It does not matter to a heap of marks in which direction you count it.

And now look at what you did *not* need. In the column of Ash you never asked what Birch was wearing. Who takes whose hat, who pushes whom, who is in the way of whom: all this is in the table, in the way the marks are spread over the rows. The column of Ash does not see it. It only counts how often Ash is right. So for the sum it makes no difference whether the men have anything to do with each other.

Does that also hold if the rows do not weigh the same? Suppose that a little moonlight had come through the window, so that the right order had the weight $\frac12$, and the five others $\frac1{10}$ each. Then each mark counts with the weight of its row.

| Hats taken | Weight | Own hats times weight | Ash | Birch | Cole |
|---|---:|---:|---:|---:|---:|
| A, B, C | 0.5 | 1.5 | 0.5 | 0.5 | 0.5 |
| A, C, B | 0.1 | 0.1 | 0.1 | 0 | 0 |
| B, A, C | 0.1 | 0.1 | 0 | 0 | 0.1 |
| B, C, A | 0.1 | 0 | 0 | 0 | 0 |
| C, A, B | 0.1 | 0 | 0 | 0 | 0 |
| C, B, A | 0.1 | 0.1 | 0 | 0.1 | 0 |
| **Sum** | **1** | **1.8** | **0.6** | **0.6** | **0.6** |

Across you get $1.8$, and down $0.6+0.6+0.6=1.8$. So for any two random variables on the same outcomes, whether they are strangers or brothers,

$$E(X+Y)=E(X)+E(Y)$$

Here $E$ stands for the expectation. In words: **the expectation of a sum is the sum of the expectations**, and there is no condition.

::: {.verse}
**Ten Black Hats**

| Ten hats went sailing to the floor,
|     The lamp went out as well.
| Ten gentlemen went through the door
|     With hats they couldn't tell.
|
| "My hat has shrunk!" "My hat has grown!"
|     They cried beside the stream.
| And only one had on his own,
|     And thought it was a dream.
|
| Each had one chance in ten, no more,
|     To find his own black hat.
| Ten times a tenth: to add the score
|     Needs nothing more than that.
:::

## Ten hats, and a million

Now the ten councillors take one line. Look at one of them alone. He holds one of ten hats that all feel alike, so his own has the chance $\frac1{10}$. There are ten of him:

$$10\cdot\frac1{10}=1$$

So the evening had been neither lucky nor unlucky, it had been average. And for a million people with a million hats? Each has one chance in a million, and there are a million of them. One. A whole city throws its hats into the air, and on average one single hat comes home on the right head.

![Figure 3. For 3, 10 or a million hats: a smaller chance for each head, and more heads. The pieces together stay 1.](figs/03-en.svg)

Do not read more into this than there is. The one is a mean value, and each single evening does what it likes. With ten hats, the chance that not one of them is right is $\frac{1334961}{3628800}$, about $0.368$. (How to count these $1334961$ ways is told in Chapter 5.) More than one evening in three sends all ten men down the hill under wrong hats, and nothing is wrong with the theorem.

![Figure 4. Ten hats: the chances for 0, 1, 2 and more right hats, rounded. No hat and one hat are about equally likely, and the mean is 1.](figs/04-en.svg)

## Where strangers matter again

Oliver had put down his pencil. If sums are so kind, are products kind too?

Multiply the mark of Ash by the mark of Birch. The product is $1$ only if both are right. That happens in one row of six, the first, so its expectation is $\frac16$. But the product of the two expectations is $\frac13\cdot\frac13=\frac19$. These are not equal. If Ash has his own hat, Birch has one rival less, and the product notices such things.

For independent random variables the rule for products does hold, and that is the product rule of this morning in a new coat. With two dice the expectation of red times blue is $3.5\cdot3.5=12.25$. So sums always, and products only for strangers.

![Figure 5. The mean of the sum is the sum of the means. The mean of the product is not the product of the means.](figs/05-en.svg)

The keeper liked the sums best. In each week she lends dry towels to the milkman and the postman, forty towels for each rainy morning. How many rainy mornings may she expect from Monday to Friday? Neighbouring days are no strangers, as the wind had shown. She does not need to care. Each day has the chance $0.1$, so she expects $5\cdot0.1=0.5$ rainy mornings, and $40\cdot0.5=20$ towels. Half a rainy morning has never been seen by anybody. Twenty towels a week, over the year, is a number with which one can go to the laundry. It is as good as her one in ten, and no better.

## The road so far

![Figure 6. From a table of hats to a rule for all sums.](figs/06-en.svg)

Down at the bridge the hats had long been exchanged, and the tallest councillor could bow again without holding on to anything. Alice folded Oliver's arrows into a small hat for the cat, who did not expect it. Inside she had written:

::: {.verse}
**Across and Down**

| The marks are standing in a square.
|     Add rows, or columns too:
| You count the same marks that are there,
|     Whichever way you do.
|
| A column looks at one alone,
|     And not at who knows whom.
| Find every mean value on its own:
|     To add, there's always room.
|
| But multiply, and you must ask
|     If one has news of two.
| For strangers it's an easy task,
|     For friends it may not do.
:::

"One, on average," said Professor Abel, and held the lamp higher, because by now they had found dry matches. "Suppose that in some other town each evening brings exactly one right hat. And in a third town it is all ten hats on one evening, and no right hat for nine evenings after it. They have the same average as we have." Alice tried to imagine the three towns. What does an average hide?

## The mathematical secret

> A **random variable** on a finite probability space is a function $X$ that gives a number $X(\omega)$ to each outcome $\omega$. Its **expectation** is
>
> $$E(X)=\sum_{\omega\in\Omega}p(\omega)\,X(\omega)=\sum_{x}x\cdot P(X=x)$$
>
> **Linearity:** for all random variables $X,Y$ on the same space and all numbers $a,b$,
>
> $$E(aX+bY)=a\,E(X)+b\,E(Y)$$
>
> No independence is necessary, and the same is true for sums of more than two.
>
> **Marks:** if $X$ is $1$ when $A$ happens and $0$ when not, then $E(X)=P(A)$.
>
> **Products:** if $X$ and $Y$ are independent, then $E(XY)=E(X)\,E(Y)$. Without this condition it can fail.

How to read the signs: $\Omega$ is the set of all outcomes, $p(\omega)$ is the weight of one of them, and the big sign means "add over all". $P(X=x)$ is the chance that $X$ has the value $x$. $X$ and $Y$ are independent if each value of $X$ is independent of each value of $Y$. Why linearity holds: in $\sum p(\omega)\,(aX(\omega)+bY(\omega))$ one may add the part with $X$ first and the part with $Y$ after it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Random variable | The number at the end of a row | To count something in each outcome |
| Expectation | The beam is level at 1 | One number for the middle |
| It need not happen | Nobody throws 3.5 | Not to wait for it |
| The sum rule | The same marks, across and down | To find a mean without who knows whom |
| Marks of 0 and 1 | Own hat or not | To turn a hard count into small chances |
| The product rule | Ash and Birch, 1/6 and 1/9 | A warning: only for independent ones |

## Think about it

1. Twenty-three guests are invited. Each comes with the chance $0.9$, but the married ones come together or not at all. How many guests may the cook expect?
2. Two dice are thrown. Find the expectation of the sum with the rule, and then from the $36$ squares of the first tale. Which was less work?
3. Oliver says: "The expectation of a die is $3.5$, so the expectation of its square is $3.5^2=12.25$." The true value is $\frac{91}6$, about $15.17$. Why does the product rule not help him?

::: {.answers}
**Answers.** 1. $23\cdot0.9=20.7$ guests. That the couples come together changes how the evenings turn out, but not the mean. 2. $3.5+3.5=7$. From the squares: $2\cdot1+3\cdot2+4\cdot3+\dots+12\cdot1=252$, and $252/36=7$. The rule needs one line. 3. The square is the die times itself, and nothing is less of a stranger to a die than the die. If the first factor is $6$, the second one is $6$ too. $(1+4+9+16+25+36)/6=\frac{91}6$.
:::

## History notes

**Three shillings and seven.** In 1657 the Dutch scientist Christiaan Huygens published a small book on games of chance, the first printed work on the subject. He begins with two hands. In one there are $3$ shillings and in the other $7$, you do not know which, and you may choose. That, he says, is worth as much to you as $5$ shillings. In an English translation of 1714 the rule reads: "If I expect a or b, and have an equal chance of gaining either of them, my Expectation is worth" the half of $a+b$. In neither hand are there five shillings.

*Source: Christiaan Huygens, "The Value of all Chances in Games of Fortune", London 1714, reprint on the pages of Dartmouth College.*
