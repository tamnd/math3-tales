---
title: Two Lamps, One Light
form: 2
quote: "I ordered one window. They sent me endlessly many small panes, and the frame fits."
by: "The glazier, with his folding rule"
---

The product was for a glazier. He makes windows for shops, and the width and the height of a window depend on the mark at which it is ordered. One lamp shows the width at mark $x$, the other shows the height. To buy the glass he must know the area, width times height, and for this he wished for one single lamp.

"That is easy," said Oliver. "Two lamps, the same mark: multiply wick by wick." He tried it at mark $0.5$ with two copies of the first lamp, all labels $1$. Each of them shows $2$ spans there, so the area is $4$. Oliver multiplied the shares of wicks with the same number, $1\cdot1$, then $\frac12\cdot\frac12$, then $\frac14\cdot\frac14$ and so on. Their sum is $1+\frac14+\frac1{16}+\cdots=\frac43$. Two thirds of the glass were missing.

## A window of small panes

Alice drew the window. Its width is a sum, $1+\frac12+\frac14+\cdots$, and so she cut it with upright lines into a pane of width $1$, one of width $\frac12$, one of width $\frac14$ and so on. She cut the height in the same way. Now each wick of the first lamp meets each wick of the second, and for each pair there is one small pane. Oliver had counted only the panes on the way from one corner to the other, wick $0$ with wick $0$, wick $1$ with wick $1$. All the others were missing.

![Figure 1. The window at mark 0.5, 2 wide and 2 high. Each pane belongs to one pair of wicks. Panes with the same colour have the same power of x. The white strip belongs to the wicks after number 4, whose panes are too thin to draw.](figs/01-en.svg)

How does one add a table that has no end to the right and no end upwards? A row is never finished. But the powers of $x$ show another way. Wick $k$ of the first lamp and wick $j$ of the second give a pane with the area

$$a_kx^k\cdot b_jx^j=a_kb_j\,x^{k+j}.$$

All pairs with the same sum $k+j=n$ have the same power $x^n$. In the table they stand on a slanted line, which crosses the way that Oliver had counted. Each slanted line is short: line $n$ has $n+1$ panes. So the new lamp gets the label

$$d_n=a_0b_n+a_1b_{n-1}+\cdots+a_nb_0.$$

![Figure 2. The slanted lines. Line 3 collects the four pairs of wicks whose numbers add up to 3.](figs/02-en.svg)

For two copies of the first lamp each product of labels is $1$, so $d_n$ is just the number of panes on the line.

| Line | Panes | Share at mark 0.5 | Sum so far |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 2 | 1 | 2 |
| 2 | 3 | 3/4 | 2.75 |
| 3 | 4 | 1/2 | 3.25 |
| 4 | 5 | 5/16 | 3.5625 |
| 5 | 6 | 3/16 | 3.75 |

It goes to $4$, as the glazier needs it. And the labels $1,2,3,4,\ldots$ are old friends: they stand on the slope lamp of the first lamp. The slope of $\frac1{1-x}$ is $\frac1{(1-x)^2}$, and that is $\frac1{1-x}$ times itself. In tale 3 we took slopes to get this lamp, and now we have multiplied.

::: {.verse}
**On the Slant**

| A row has no end, and a column has none,
|     So who ever got to the last?
| But go on the slant, and each line will be done,
|     And each of the panes will be passed.
|
| One pane, and then two, and then three, and then four:
|     One power for each line to hold.
| The next line is longer by one and no more,
|     And each pair of wicks is enrolled.
:::

## Is nothing lost?

"And if you forget a pane?" asked the glazier. One good example was not enough for him. The slanted lines and the window are two ways to walk through an endless table, and for endless sums the order can matter. So we look at the difference.

Take the wicks up to number $N$ of both lamps. Their product is the area of a finite window, a square table with the rows and columns $0$ to $N$. The slanted lines $0$ to $N$ fill only a triangle in it. Which panes of the square are missing in the triangle? Those with $k+j>N$. In each such pair at least one of the two numbers is greater than $\frac N2$.

Now let mark $x$ lie in both rings. There the sizes of the shares have a finite sum in each lamp, say $A$ for the first and $B$ for the second. The sizes after wick $\frac N2$ alone have a smaller sum. Call these rests $r$ for the first lamp and $s$ for the second. The panes with $k>\frac N2$ take only the rest of the first lamp, so together they are at most $r\cdot B$. The panes with $j>\frac N2$ are at most $A\cdot s$. When $N$ grows, $r$ and $s$ go to $0$, and $A$ and $B$ stay as they are. So the triangle and the square go to the same number, and this is the width times the height.

![Figure 3. The square of the first wicks and the triangle of the slanted lines. Each orange pane needs at least one wick with a number above N/2, and these wicks give little, so all the orange panes together are small.](figs/03-en.svg)

So the new lamp can be read at each mark that lies in both rings, and it shows the product there. Its radius is at least the smaller of the two. It can also shine farther. Multiply the first lamp by the lamp with the two labels $1,-1$, which shows $1-x$. The slanted lines give $1,0,0,0,\ldots$, a single wick, which gives one span at every mark, although the first lamp ends at mark $1$.

| First factor | Second factor | Labels of the product | What it makes |
|---|---|---|---|
| $1,1,1,1,\ldots$ | $1,1,1,1,\ldots$ | $1,2,3,4,\ldots$ | $\frac1{(1-x)^2}$ |
| $1,1,1,1,\ldots$ | $1,-1,1,-1,\ldots$ | $1,0,1,0,\ldots$ | $\frac1{1-x^2}$ |
| $1,1,1,1,\ldots$ | $0,1,\frac12,\frac13,\ldots$ | $0,1,\frac32,\frac{11}6,\ldots$ | the area under $\frac1{1-x}$ from $0$ to $x$, divided by $1-x$ |
| $1,1,1,1,\ldots$ | $1,-1,0,0,\ldots$ | $1,0,0,0,\ldots$ | the number $1$ |

The labels of the product are here always the totals of the second factor. In the third row they are the totals of $1+\frac12+\frac13+\cdots$.

On the stroke itself the rule can break. The lamp with the labels $1,-\frac1{\sqrt2},\frac1{\sqrt3},-\frac1{\sqrt4},\ldots$ can be read at mark $1$, for its shares change sign and shrink to $0$. Multiply it by itself and look at line 3. Its four panes all have the minus sign, and their sizes are

$$\frac1{\sqrt{1\cdot4}},\quad\frac1{\sqrt{2\cdot3}},\quad\frac1{\sqrt{3\cdot2}},\quad\frac1{\sqrt{4\cdot1}}.$$

These are $0.5$, $0.408$, $0.408$ and $0.5$, together about $1.82$. The two numbers under a root always have the sum $5$. Such a product is largest when both numbers are equal, for $(2.5-t)(2.5+t)=2.5^2-t^2$. So no pane is smaller than $\frac1{2.5}=0.4$, and four of them make at least $1.6$.

On line $n$ there are $n+1$ panes with the same sign, and the two numbers under a root have the sum $n+2$. So no pane is smaller than $\frac2{n+2}$, and the whole line has at least the size $\frac{2n+2}{n+2}$, which is never less than $1$. The shares of the product do not go to $0$, and mark $1$ is dark. In the proof we needed that the *sizes* have a finite sum, and on the stroke this is not promised.

## The lamp that undoes a lamp

The glazier thanked them and left. But Alice kept looking at the last row of the table. There the product of two lamps was the plain number $1$. "Can each lamp be undone?" she asked. If a lamp shows $g(x)$, she wanted one that shows the reciprocal $\frac1{g(x)}$. For a trial the keeper took three wicks and hung $1,-1,-1$ on them, the lamp for $1-x-x^2$.

Call the unknown labels $e_0,e_1,e_2,\ldots$. The product must be $1$, so line $0$ must give $1$, and each other line must give $0$. On line $n$ only three panes count, because there are only three wicks.

| Line | What must hold | So |
|---:|---|---|
| 0 | $e_0=1$ | $e_0=1$ |
| 1 | $e_1-e_0=0$ | $e_1=1$ |
| 2 | $e_2-e_1-e_0=0$ | $e_2=2$ |
| 3 | $e_3-e_2-e_1=0$ | $e_3=3$ |
| 4 | $e_4-e_3-e_2=0$ | $e_4=5$ |
| 5 | $e_5-e_4-e_3=0$ | $e_5=8$ |
| 6 | $e_6-e_5-e_4=0$ | $e_6=13$ |

Oliver read the last column aloud, and at $13$ he put down his pencil. "Those are the rabbits!" In an old problem each pair of rabbits gets a new pair every month, and a new pair waits one month before it begins. So the pairs of this month are the pairs of last month and as many new ones as there were pairs the month before that. Each label, too, is the sum of the two before it.

So far this is only a wish: *if* there is such a lamp, it has these labels. Now the test. Each label is at most twice the one before, so $e_n\le2^n$, and between the marks $-\frac12$ and $\frac12$ the lamp can be read. There we may multiply it by $1-x-x^2$ along the slanted lines, and this gives $1$, because we chose the labels for that. So for these marks

$$\frac1{1-x-x^2}=1+x+2x^2+3x^3+5x^4+8x^5+\cdots$$

At mark $0.01$ one can read the rabbits on the wall. There $1-x-x^2$ is $0.9899$, and

$$\frac1{0.9899}=1.01\,02\,03\,05\,08\,13\,21\,34\ldots$$

![Figure 4. The curve of the rabbit lamp and its first wicks. Near mark 0.618 the number 1 is divided by almost nothing.](figs/04-en.svg)

The ring is in truth a little larger. It reaches to mark $\frac{\sqrt5-1}2$, about $0.618$, where $1-x-x^2$ becomes $0$; this we take on trust. For any other lamp the same game goes on line by line, as long as its label $b_0$ is not $0$, for one must divide by $b_0$ at each step. That the new lamp then always has some ring, larger than nothing, we take on trust too.

![Figure 5. A lamp and the lamp that undoes it. Their product is 1 at each mark where both can be read.](figs/05-en.svg)

## The road so far

![Figure 6. The table of pairs is read on the slant. This gives products, and read backwards it gives fractions.](figs/06-en.svg)

The keeper wiped the last soot from the glass. Adding, multiplying, dividing, slopes and areas: the lamps could be used for calculation nearly like polynomials, as long as one stayed inside the ring. Then he took a key from its nail. Behind the lamp there was a small room which he had not yet shown to anybody. It smelled of oil and pancakes, and on the table stood a lamp with handles.

## The mathematical secret

> Let $f(x)=\sum a_nx^n$ have the radius $R_1$ and $g(x)=\sum b_nx^n$ the radius $R_2$. For $|x|<\min(R_1,R_2)$:
>
> $$f(x)\,g(x)=\sum_{n\ge0}d_nx^n,\qquad d_n=\sum_{k=0}^na_k\,b_{n-k}.$$
>
> The radius of the product is at least $\min(R_1,R_2)$. If $b_0\ne0$, the only possible labels of $\frac1g$ are $e_0=\frac1{b_0}$ and
>
> $$e_n=-\frac1{b_0}\sum_{k=1}^nb_k\,e_{n-k}\qquad(n\ge1).$$

The sum for $d_n$ runs along one slanted line: $k$ goes up from $0$ to $n$, and $n-k$ goes down. It is the Cauchy product of an earlier chapter. The product is not $\sum a_nb_nx^n$, in which each wick meets only its twin. The second formula says that line $n$ of $g\cdot\frac1g$ is $0$. One must then still show that the new series converges near $0$. This is true for each $g$ with $b_0\ne0$, and we have shown it only for the rabbits.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The product | A window of small panes | See why wick by wick is wrong |
| Slanted lines | Short lines through an endless table | Collect all panes with the same power |
| Triangle and square | The panes left over are small together | Know that nothing is lost |
| The smaller radius | The mark must lie in both rings | Say where the product holds, at least |
| The lamp that undoes | Line $0$ gives $1$, all others $0$ | Find the series of a fraction |
| The rabbits | $\frac1{0.9899}$ | Hide a whole sequence in one fraction |

## Think about it

1. Multiply the lamp $1,1,1,1,\ldots$ by the lamp $1,0,1,0,1,0,\ldots$. What are the first six labels?
2. Find the lamp that undoes $1-x+x^2$, up to wick $7$. What do you notice?
3. One lamp has the radius $2$ and another the radius $3$. What do you know about the radius of their product?

::: {.answers}
**Answers.** 1. $1,1,2,2,3,3$: line $n$ counts the even numbers from $0$ to $n$. 2. The rule is $e_n=e_{n-1}-e_{n-2}$, so $1,1,0,-1,-1,0,1,1$. After six labels it begins again. 3. It is at least $2$. It can be larger, if the second lamp mends what ends the ring of the first.
:::

## History notes

**Lines of verse.** Around 1150 the scholar Hemchandra asked in India how many lines of verse there are that last $n$ units, if a short syllable takes one unit and a long one takes two. A line ends either with a short syllable or with a long one. So one adds the number of lines with $n-1$ units and the number with $n-2$ units. These are the labels of our lamp, about fifty years before the rabbits. Gopala had studied the same numbers in about 1135.

*Source: "Hemchandra", MacTutor, University of St Andrews.*

**Rabbits behind a wall.** The rabbits come from the *Liber abaci* of Fibonacci, a book with a large collection of problems for merchants. A man puts a pair of rabbits in a place surrounded on all sides by a wall, and each month each pair begets a new pair, which begins to do the same from its second month on. How many pairs are there after a year? In the book the first $1$ of the sequence is left out.

*Source: "Leonardo Pisano Fibonacci", MacTutor, University of St Andrews.*
