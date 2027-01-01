---
title: A Label for Each Term
form: 2
quote: "I have been sorted under three different names. Each time it was me."
by: "A glove, found again in the spring"
---

The carpenter needed four sledges to bring the chest of drawers, and at the door of the hut he asked which wall might go. It had 1,024 drawers, each with a small brass frame for a label, and it had been ordered by Oliver.

He had his reasons. The snow warden wanted better boards. Her flat board knew the two slopes of a place. The bent one of 6.4 also knew how each slope changes in each of the two directions, and that is four numbers, the second derivatives. To be better still, a board must know how these change, and then how the changes change. Oliver had counted. In each derivative one decides once more between east and north, so their number doubles each time: 2, 4, 8, and for the tenth derivatives $2^{10}=1024$. One number, one drawer.

"And which drawer do I open if I am looking for something?" asked the warden. Nobody had thought about that.

## Eight lists, four labels

They tried it with the third derivatives, for these need eight drawers only. Alice wrote on each label a list of letters, E for a derivative to the east and N for one to the north, in the order in which they are taken. EEN means first east, then east again, then north. In the other notation that is $f_{xxy}$.

The ground was the warden's slope again, which lies $x^3y+y^2$ metres above her hut, and the place was her post at $(1,2)$. For the list EEN one gets in turn $3x^2y$, $6xy$ and $6x$, and at the post that is 6. So Alice worked through all the lists.

![Figure 1. The eight drawers for the third derivatives at the post, with what Alice put into each of them.](figs/01-en.svg)

Three drawers held the same 6. That was no accident. The list EEN becomes ENE when its last two letters change places, and ENE becomes NEE when its first two do. By Schwarz's theorem of 6.2 two neighbours may change places without changing the number, as long as the derivatives do not jump. So all lists that contain two E and one N must lead to the same 6.

What counts is how often east and how often north, and nothing else. The label of these three drawers is $(2,1)$. For the third derivatives there are four labels: $(3,0)$, $(2,1)$, $(1,2)$ and $(0,3)$.

![Figure 2. Each list falls under its label. Lists that differ only in their order come together.](figs/02-en.svg)

| Order of the derivatives | Lists | Labels |
|---:|---:|---:|
| 1 | 2 | 2 |
| 2 | 4 | 3 |
| 3 | 8 | 4 |
| 10 | 1024 | 11 |

Of order $m$ there are $m+1$ labels, for the number of E can be 0, 1, 2 and so on up to $m$, and the rest are N. So the warden needed eleven drawers, and she had 1,013 too many. Euclid the cat inspected a few of them from the inside and took one on the second row.

## How much does each drawer bring?

With the numbers from the drawers the better board is to be built. How much does each number add to the height, if one goes $h$ ropes to the east and $k$ ropes to the north?

"That is the same as last time," said Oliver. "The bend got one half. So the third derivatives get one third."

Professor Abel advised them to see first what happens along a straight path. In 6.4 a bend $b$ made the slope $bt$ after the way $t$, and the climb was the area under this slope, $\frac{bt^2}{2}$. Now let the bend itself grow from 0, by $c$ for each unit of the way. Then the bend is $ct$, the slope is the area under it, $\frac{ct^2}{2}$, and the climb is the area under that. It is $\frac{ct^3}{6}$, because the derivative of $\frac{t^3}{6}$ is $\frac{t^2}{2}$. One step farther comes $\frac{t^4}{24}$. In each step one divides by the next whole number, so the derivatives of order $m$ get the factor

$$\frac1{1\cdot2\cdot3\cdots m}=\frac1{m!}.$$

So it is one sixth and not one third. The sign $m!$ is read "$m$ factorial", and $0!$ is set to be 1.

Now the path goes slantwise, and on it one makes the whole step $(h,k)$ in one unit of time. A change along this path comes partly from the east, with the factor $h$, and partly from the north, with the factor $k$. Taking the derivative along the path three times therefore gives all eight lists, each with an $h$ for each E and a $k$ for each N. The list EEN brings $f_{xxy}\,h^2k$, and so do ENE and NEE. The label $(2,1)$ thus occurs three times, each time divided by $3!=6$. Its number gets the factor $\frac36=\frac12$.

## Three cards

Must one write out all the lists to see that it was three? Alice took three cards, E, E and N. Three cards can be laid in $3!=6$ orders. But the two E look the same. If they change places, nobody notices it, and so each list turns up twice. That makes $6:2=3$ lists.

![Figure 3. Six orders of three cards, but only three lists. The two E are coloured here, so that one can tell them apart.](figs/03-en.svg)

It goes the same way with each label. Let it say $a$ times east and $b$ times north, with $a+b=m$. The $m$ cards have $m!$ orders. The E can change places among themselves in $a!$ ways and the N in $b!$ ways, and nobody notices. So

$$\text{number of lists}=\frac{m!}{a!\,b!}.$$

If this is divided by $m!$, the $m!$ disappears. What remains is $\frac1{a!\,b!}$, and it is the factor that belongs on the label. For $(3,0)$ it is $\frac16$, for $(2,1)$ it is $\frac12$. And for the bent board one gets $\frac12$, $1$ and $\frac12$, just as in 6.4, where the mixed term had no one half.

![Figure 4. The labels up to order 4 with their factors. Each slanting line has one order, and each order has one label more than the one before.](figs/04-en.svg)

## One line for all boards

A label of this kind is called a **multi-index**. It is usually given the Greek letter $\alpha$, which is read "alpha". For $\alpha=(a,b)$ one writes $|\alpha|=a+b$ for the order, $\alpha!=a!\,b!$ for the factorial, $\mathbf h^\alpha=h^ak^b$ for the product of the steps, and $\partial^\alpha f$ for the derivative, $a$ times to the east and $b$ times to the north. With these signs the **Taylor polynomial of degree $m$** fits on one line, as Oliver noted with some envy of his own four sheets:

$$T_m=\sum_{|\alpha|\le m}\frac{\partial^\alpha f}{\alpha!}\,\mathbf h^\alpha.$$

In words: for each label up to order $m$, take the number in the drawer, divide it by the factorial of the label, multiply it by the steps, and add up everything.

In 6.4 the bent board at the post had promised a climb of $1.76$ for the step $(0.1,0.2)$, and $0.0082$ were missing. Alice opened the drawers of the third order. $(3,0)$ holds 12, which brings $\frac{12}{6}\cdot0.1^3=0.002$. $(2,1)$ holds 6, which brings $\frac62\cdot0.1^2\cdot0.2=0.006$. Of order 4 there is only one number that is not 0, a 6 under $(3,1)$, and it brings $\frac66\cdot0.1^3\cdot0.2=0.0002$. Together that is $0.0082$, and nothing is missing any more. The ground $x^3y+y^2$ is itself a polynomial of degree 4, so the board of degree 4 is the ground.

Most functions do not end like that, and then each order brings one closer. For $e^x\cos y$ at $(0,0)$ the third derivatives are 1, 0, $-1$ and 0 in the order of the labels, and the board gets the terms $\frac{x^3}{6}-\frac{xy^2}{2}$. At $(0.1,0.2)$ the value is about $1.0831411$, and the boards say:

| Degree | Board | Misses by about |
|---:|---:|---:|
| 1 | 1.1 | 0.017 |
| 2 | 1.085 | 0.0019 |
| 3 | 1.0831667 | 0.000026 |
| 4 | 1.0831375 | 0.0000036 |

The promise is the one of 6.4, one order higher each time. If the function is of the class $C^m$, which means that its derivatives up to order $m$ do not jump, then the mistake of the board of degree $m$ is small even compared with the $m$-th power of the step. The reason is the same too: the board treats the derivatives of the last order as if they kept their numbers on the whole way, and on a short way they hardly change.

## Also upwards

The air above the slope has a temperature, and it depends on three numbers: how far east, how far north and how high. Lists are now made of three letters, and there are $3^3=27$ of them for the third derivatives. And how many labels?

Take three beads, one for each derivative, and two sticks. The beads in front of the first stick count for the east, those between the sticks for the north, and those behind the second stick for upwards. Each arrangement is a label, and each label an arrangement. Of the five places one has to choose two for the sticks, and for this there are $\frac{5\cdot4}{2}=10$ ways. So 10 labels are enough, in place of 27 lists.

![Figure 5. Beads and sticks. Each arrangement of three beads and two sticks is a label for three directions.](figs/05-en.svg)

On the label stand three numbers now, but the line for the Taylor polynomial remains as it is, letter for letter. That is why one writes $\alpha$ and does not write $a$ and $b$.

## When more drawers do not help

So with enough drawers one can have each mistake as small as one likes? At a place near by it often goes well. But consider $\frac1{1-x-y}$. A step to the east and a step to the north change $x+y$ in the same way, so this is the function $\frac1{1-s}$ with $s=x+y$. The boards are its geometric series, $1+s+s^2$ and so on.

| Degree | At (0.1, 0.2) | At (1, 1) |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 1.3 | 3 |
| 2 | 1.39 | 7 |
| 3 | 1.417 | 15 |
| the function | 1.42857 | −1 |

On the right each new board is worse than the last. Between $(0,0)$ and $(1,1)$ lies the line $x+y=1$, on which the denominator is 0 and the function runs away to infinity. No board comes across this line. The promise spoke of a fixed degree and smaller and smaller steps. It did not speak of a fixed step and a larger and larger degree.

![Figure 6. The boards of degree 1, 2 and 3 for 1/(1 − s), where s = x + y. On the left they come closer, and beyond the line s = 1 they go the wrong way.](figs/06-en.svg)

## The road so far

![Figure 7. From a chest that is too large to one line for all boards.](figs/07-en.svg)

The chest stayed, because nobody wanted to carry it down again. In eleven drawers there are derivatives. Gloves live in the others, as well as spoons, string, one cat, and a bill that Oliver has not shown to anybody. Inside the lid Alice has written:

::: {.verse}
**The Order from the Carpenter**

| He counted lists of E and N
| And ordered drawers, one for each.
| He stood upon a chair, and then
| The top ones still were out of reach.
|
| But east, then north, or north, then east,
| Will leave the number as it stood.
| Eleven do the work, at least,
| Of all that thousand made of wood.
|
| So write how often, never when,
| And let the letters change their place.
| The cat moved in at half past ten
| And thanked him for the extra space.
:::

When they filled the drawers of the second order for $e^x\cos y$, Alice noticed something. Under $(2,0)$ lay a 1 and under $(0,2)$ a $-1$, and together they made 0. She tried another place, and a third one. The two numbers were different ones each time, and each time they cancelled. What does a ground look like on which the bend to the east and the bend to the north always cancel?

## The mathematical secret

> A **multi-index** for $n$ variables is a list $\alpha=(\alpha_1,\dots,\alpha_n)$ of whole numbers that are not negative. One writes
>
> $$\begin{gathered}|\alpha|=\alpha_1+\cdots+\alpha_n,\qquad \alpha!=\alpha_1!\cdots\alpha_n!,\\\mathbf h^\alpha=h_1^{\alpha_1}\cdots h_n^{\alpha_n}.\end{gathered}$$
>
> $\partial^\alpha f$ is the partial derivative of $f$ that is taken $\alpha_1$ times by the first variable, $\alpha_2$ times by the second, and so on.
>
> **Counting.** There are $\frac{m!}{\alpha!}$ lists with the label $\alpha$, if $|\alpha|=m$. In two variables there are $m+1$ labels of order $m$, in three variables $\frac{(m+1)(m+2)}{2}$.
>
> **Taylor's formula of degree $m$.** Let $f$ be of the class $C^m$ near the point $\mathbf a$. Then
>
> $$f(\mathbf a+\mathbf h)=\sum_{|\alpha|\le m}\frac{\partial^\alpha f(\mathbf a)}{\alpha!}\,\mathbf h^\alpha+R(\mathbf h),$$
>
> and $R(\mathbf h)$ divided by the $m$-th power of the length of $\mathbf h$ goes to 0 if $\mathbf h$ goes to $\mathbf 0$.
>
> **The rest exactly.** If $f$ is even of the class $C^{m+1}$ on the whole straight way from $\mathbf a$ to $\mathbf a+\mathbf h$, then there is a place $\mathbf c$ on this way with
>
> $$R(\mathbf h)=\sum_{|\alpha|=m+1}\frac{\partial^\alpha f(\mathbf c)}{\alpha!}\,\mathbf h^\alpha.$$

How to read the signs: $\sum_{|\alpha|\le m}$ means "add up over all labels of an order up to $m$". $\mathbf a$ is the place, $\mathbf h=(h_1,\dots,h_n)$ is the step. $R(\mathbf h)$ is the remainder, that is, what the board misses. A power with the exponent 0 is 1, and $0!=1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Lists and labels | EEN, ENE and NEE hold the same 6 | Keep $m+1$ numbers in place of $2^m$ |
| $\frac1{m!}$ | The area under the area under the area | Know how much a change of the change brings |
| $\frac{m!}{a!\,b!}$ | Three cards, of which two look alike | Count the lists under one label |
| Multi-index | The label on a drawer | Write all boards in one line |
| Beads and sticks | Three beads, two sticks, 10 arrangements | Count labels for three directions |
| More terms | 1, 3, 7, 15 in place of −1 | Not to trust a high degree far away |

## Think about it

1. Which labels are there for the second derivatives in three directions, and what are their factors?
2. Which factor stands in the board of degree 4 in front of $h^2k^2$, if $f_{xxyy}$ is the number in the drawer?
3. At another place the third derivatives of the ground $x^3y+y^2$ hold 0 under $(3,0)$. Where is this place?

::: {.answers}
**Answers.** 1. There are six: $(2,0,0)$, $(0,2,0)$ and $(0,0,2)$ with the factor $\frac12$, and $(1,1,0)$, $(1,0,1)$ and $(0,1,1)$ with the factor 1. 2. The factorial of $(2,2)$ is $2!\cdot2!=4$, so the factor is $\frac14$. One can check it with the lists: there are $\frac{24}{4}=6$ of them, and $\frac6{24}=\frac14$. 3. The number under $(3,0)$ is $6y$. So it is 0 for $y=0$, that is, straight east or west of the hut.
:::

## History notes

**Twenty thousand labels.** The French mathematician Laurent Schwartz became known for the theory of distributions, which he first published in 1948. It is a broader kind of differential calculus, in which also functions with jumps may be differentiated. Besides mathematics he had another passion: he collected butterflies, and his collection had more than 20,000 specimens. Whoever owns so many drawers knows what a good label is worth. The derivatives in his theory are usually written with multi-indices today, for there too only how often counts, and not in which order.

*Source: J. J. O'Connor and E. F. Robertson, "Laurent Schwartz", MacTutor.*
