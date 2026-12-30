---
title: Edmund Counts His Rabbits
form: 2
quote: "The formula is excellent. It has thought of everybody except me, and I am hungry."
by: "The fox, at the hole under the hedge"
---

On the first page of Edmund's notebook there was one pair of rabbits. On the second page there was still one pair, and he had drawn a cabbage beside it, because there was so much room. On the third page there were two pairs, and after the sixth page there were no more cabbages.

He had written one page for each month since March, and he had noticed a rule. A pair needs one month to grow up. After that it has a new pair of young every month. Nobody had died so far. The cat at the gate listened to all this with an attention that Edmund did not like.

"Now I must know how many there will be in February," he said. "That is the twelfth page. I have to build the hutches."

Oliver told him at once. A pair has a pair, so the number doubles every month, and after eleven doublings there are $2^{11}=2{,}048$ pairs. He took a pencil and began to write an order for 2,048 hutches. Was he right, and could a machine of Professor Abel's do better?

![Figure 1. The first six months. Small rabbits stand for pairs that are still young, large ones for pairs that are grown up.](figs/01-en.svg)

::: {.verse}
**Edmund's Notebook**

| One pair in March. It sat and chewed.
|     One pair in April, fat and wise.
| In May they had a little brood,
|     And I went out and bought supplies.
|
| June brought me three. July brought five.
|     In August there were eight to feed.
| I've never seen a sum alive
|     That ate so much at such a speed.
:::

## Who has young this month?

The number does not double, because the young pairs only sit and eat. Look at the pages.

| Month | Young pairs | Grown pairs | All pairs |
|---:|---:|---:|---:|
| 1 | 1 | 0 | 1 |
| 2 | 0 | 1 | 1 |
| 3 | 1 | 1 | 2 |
| 4 | 1 | 2 | 3 |
| 5 | 2 | 3 | 5 |
| 6 | 3 | 5 | 8 |

Who is there next month? First, everybody who is there now. And then the new ones, one pair for each pair that is grown up now, and these are the pairs that were already there last month. So the rule is:

$$\text{next month}=\text{this month}+\text{last month}$$

Such a rule, which makes each number from the numbers before it, is called a **recurrence**. This one gives $1,1,2,3,5,8,13,21,34,55,89,144$, the **Fibonacci numbers**, and we write $F_k$ for the number of month $k$. In February there will be $144$ pairs, and Oliver had 1,904 hutches too many.

![Figure 2. Oliver's doubling and Edmund's rule in the first eight months.](figs/02-en.svg)

It took eleven small additions to find this. But if someone asks for month $100$, one would like to have something better, and one would like to know how fast the crowd grows.

## Two numbers in one arrow

Professor Abel's machines multiply an arrow by a matrix. The rule of the rabbits does not look like that, since it needs two old numbers and gives one new one. The trick is to keep two months in one arrow, this month on top and last month below. The machine has two duties. On top it writes the sum. Below, it writes down what was on top before, so that it is not forgotten:

$$M=\begin{pmatrix}1&1\\1&0\end{pmatrix},\qquad M\begin{pmatrix}\text{this}\\\text{last}\end{pmatrix}=\begin{pmatrix}\text{this}+\text{last}\\\text{this}\end{pmatrix}$$

![Figure 3. One turn of the handle. The sum goes to the top, and the old top moves down.](figs/03-en.svg)

In month $1$ the arrow is $(1,0)$, for the month before had no rabbits. Then come $(1,1)$, $(2,1)$, $(3,2)$, $(5,3)$ and so on. After $k-1$ turns we have $F_k$ on top. The whole history of the farm is one matrix that is used again and again, and we know what to do with such a thing. We look for its eigenvectors, the arrows that keep their line, and for the numbers by which they are multiplied, the eigenvalues.

## The two numbers of the farm

The trace of $M$ is $1$ and the determinant is $1\cdot0-1\cdot1=-1$, so the characteristic equation is $\lambda^2-\lambda-1=0$. The formula for such equations takes half the trace, which is $\tfrac12$, and goes to both sides of it by the root of $\tfrac14+1=\tfrac54$, which is $\tfrac12\sqrt5$ (see tale 8.2):

$$\varphi=\frac{1+\sqrt5}2\approx1.618,\qquad\psi=\frac{1-\sqrt5}2\approx-0.618$$

The first one is the famous **golden ratio** $\varphi$ (say "fie"), and the second one is called $\psi$ (say "psi"). For the eigenvectors try an arrow $(x,1)$. The machine makes $(x+1,\,x)$ out of it. Below, the $1$ has become $x$, so the factor can only be $x$. Then above, $x+1$ must be $x$ times $x$. This is our equation once more, so $x$ is $\varphi$ or $\psi$, and the eigenvectors are $(\varphi,1)$ and $(\psi,1)$.

What does it mean for the farm? If this month were exactly $\varphi$ times last month, then next month would be $\varphi$ times this month, and so on for ever. The number $\varphi$ is the rate at which such a crowd can grow evenly. No real farm can start like this. A farm has whole numbers of rabbits, so one month divided by another is a fraction, and $\varphi$ is not a fraction, because $\sqrt5$ is none.

But every start can be taken apart along the two eigenvectors. For the first page, $(1,0)$, take $c$ times $(\varphi,1)$ and $d$ times $(\psi,1)$. The lower numbers say $c+d=0$, so $d=-c$. The upper numbers say $c\varphi-c\psi=1$, and since $\varphi-\psi=\sqrt5$, this gives $c=1/\sqrt5$:

$$\begin{pmatrix}1\\0\end{pmatrix}=\frac1{\sqrt5}\begin{pmatrix}\varphi\\1\end{pmatrix}-\frac1{\sqrt5}\begin{pmatrix}\psi\\1\end{pmatrix}$$

Each month multiplies the first part by $\varphi$ and the second part by $\psi$. After $k-1$ months the upper number of the first part has grown from $\varphi$ to $\varphi^k$, and that of the second from $\psi$ to $\psi^k$. This is **Binet's formula**:

$$F_k=\frac{\varphi^k-\psi^k}{\sqrt5}$$

Edmund read it twice. He had never had $\sqrt5$ of a rabbit, he said, and he did not want one.

## How roots can count rabbits

He need not worry. The two parts are both ugly, but their difference is always whole, because the machine began with whole numbers and does nothing but add.

| Month $k$ | $\varphi^k/\sqrt5$ | $\psi^k/\sqrt5$ | First minus second |
|---:|---:|---:|---:|
| 1 | 0.7236 | −0.2764 | 1 |
| 2 | 1.1708 | 0.1708 | 1 |
| 3 | 1.8944 | −0.1056 | 2 |
| 6 | 8.0249 | 0.0249 | 8 |
| 12 | 144.0014 | 0.0014 | 144 |

Look at the third column. Since $\psi$ lies between $-1$ and $0$, its powers shrink towards nothing. The second part is smaller in size than one half from the first month on. So you may leave it out and take the whole number that is nearest to $\varphi^k/\sqrt5$. This is how you find month $100$ without the ninety-nine months before it.

And how fast does the crowd grow? Divide each month by the month before: $1$, $2$, $1.5$, $1.667$, $1.6$, $1.625$, $1.615$, $1.619$. The quotients come closer to $\varphi$, but they do not come from one side. They jump above it and below it in turn, because $\psi$ is negative and its powers change their sign each month. The jumps get smaller by a factor of about $0.38$, which is $|\psi|/\varphi$.

![Figure 4. Each month divided by the month before. The points jump to and fro across φ and come closer.](figs/04-en.svg)

## The start is forgotten

Edmund's neighbour had begun with one pair, and in the next month he had bought two more. His pages say $1,3,4,7,11,18,29$. It is another list, but $29:18\approx1.611$, and after some months his quotient is $1.618$ as well. The start only decides how large the part along $(\varphi,1)$ is. It does not change the number by which that part grows. The quotient would go elsewhere only if this part were missing altogether, as in the start $(\psi,1)$. That farm has a negative number of rabbits in every second month, and no neighbour keeps one.

![Figure 5. The arrows of the two farms, each drawn only as the point at its tip. The points of both farms gather along the line of (φ, 1).](figs/05-en.svg)

## Other rules, same machine

Nothing here depended on rabbits. Every rule of the form $a_{k+2}=p\,a_{k+1}+q\,a_k$ becomes a matrix with $p$ and $q$ in its first row and a copying second row. Its characteristic equation is $\lambda^2-p\lambda-q=0$, for the trace is $p$ and the determinant is $-q$.

| Rule | Numbers | Eigenvalues | Formula |
|---|---|---|---|
| $a_{k+2}=a_{k+1}+a_k$ | 0, 1, 1, 2, 3, 5 | $\varphi$ and $\psi$ | $(\varphi^k-\psi^k)/\sqrt5$ |
| $a_{k+2}=a_{k+1}+2a_k$ | 0, 1, 1, 3, 5, 11 | 2 and −1 | $(2^k-(-1)^k)/3$ |
| $a_{k+2}=4a_{k+1}-4a_k$ | 0, 1, 4, 12, 32, 80 | 2, twice | $k\,2^{k-1}$ |

The second line belongs to rabbits that have two pairs of young each month. Its equation $\lambda^2-\lambda-2=0$ has the solutions $2$ and $-1$. So the formula must be $c\cdot2^k+d\cdot(-1)^k$, and the start gives $c$ and $d$. For $k=0$ the list has $0$, so $c+d=0$. For $k=1$ it has $1$, so $2c-d=1$. Hence $c=\tfrac13$ and $d=-\tfrac13$. Try $k=5$: $(32+1)/3=11$. Here Oliver would have been right about the growth, for in the long run these rabbits do double every month. The third line has a double eigenvalue with only one direction of eigenvectors. So one part is missing, and a factor $k$ comes in, as in tale 8.5.

People use this for much more than hutches. How many ways are there to climb a staircase in steps of one and two? How many young, grown and old fish will be in the lake? For three ages you take an arrow with three numbers. If the start has a part that belongs to the eigenvalue with the largest size, this part tells the fate. With a size above $1$ the numbers grow in the long run, and below $1$ they die out.

## What the notebook leaves out

If Edmund turns the handle for two years, the machine promises $46{,}368$ pairs. It has made no mistake in its sums. But it was told that nobody dies, that there is always enough cabbage, and that the field has no fence. For a few months this was nearly true. After that it is the rule that is wrong, and no eigenvalue can repair it. In February Edmund counted $97$ pairs. The rest was the business of the hawk, the fox, and a hole under the hedge.

## The road so far

![Figure 6. The way from the rule of the farm to a formula for any month.](figs/06-en.svg)

On the last page of the notebook, where there was no room for a cabbage, Edmund wrote:

::: {.verse}
**This Month and Last Month**

| Put this month high and last month low,
|     And turn the handle round:
| On top the sum of both will show,
|     Below, this month is found.
|
| Two numbers rule the hungry crowd.
|     The large one makes it swell.
| The small one is not half so loud,
|     And has not much to tell.
|
| It leaps above, it leaps below,
|     But shrinks at every hop,
| And after half a year or so
|     You'd never hear it drop.
:::

So a machine can tell what will be in a year, if the rule holds. Something else had caught Alice's eye. Edmund had never heard of $\varphi$. He had only turned the handle, month after month, and in the end the number stood there in his quotients. If turning is enough, could you find the largest eigenvalue of a machine that is locked, and of which you do not know a single number?

## The mathematical secret

> The rule $a_{k+2}=p\,a_{k+1}+q\,a_k$ is the same as
>
> $$\begin{pmatrix}a_{k+2}\\a_{k+1}\end{pmatrix}=\begin{pmatrix}p&q\\1&0\end{pmatrix}\begin{pmatrix}a_{k+1}\\a_k\end{pmatrix}$$
>
> Its characteristic equation is $\lambda^2-p\lambda-q=0$.
>
> **Two different solutions** $\lambda_1$, $\lambda_2$: then $a_k=c_1\lambda_1^k+c_2\lambda_2^k$. **One double solution** $\lambda\ne0$: then $a_k=(c_1+c_2k)\lambda^k$. The numbers $c_1$ and $c_2$ come from the first two members $a_0$ and $a_1$.
>
> **Fibonacci numbers:** $p=q=1$, $a_0=0$, $a_1=1$ give $F_k=(\varphi^k-\psi^k)/\sqrt5$, and $F_{k+1}/F_k$ goes to $\varphi=(1+\sqrt5)/2$.

Here $a_k$ is simply the number in place $k$ of the list. The formula says: raise each eigenvalue to the power $k$, and mix the results in the way that the start demands.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Recurrence | A page made from the two pages before | Describe growth step by step |
| Two months in one arrow | This month moves down and becomes last month | Turn a rule into a matrix |
| $\varphi$ | The crowd that grows evenly | Know the growth in the long run |
| $\psi$ | The small hop from side to side | Know why the quotients jump, and how fast they settle |
| Binet's formula | Two ugly parts, one whole number | Jump to month 100 |
| Another start | The neighbour's farm | See that the start does not change the growth |
| Limits of the rule | 46,368 pairs and one hedge | Ask what a model leaves out |

## Think about it

1. You climb five stairs, and with every step you take one stair or two. In how many ways can you do it? Find the rule first: the last step was a one or a two.
2. Find a formula for the list $0,1,5,19,65,\dots$ with the rule $a_{k+2}=5a_{k+1}-6a_k$.
3. Edmund's rule is changed: from now on, half of all pairs die each month before the count, young and old, after the births. By what number does the crowd grow in the long run?

::: {.answers}
**Answers.** 1. With $w_n$ ways for $n$ stairs we have $w_n=w_{n-1}+w_{n-2}$, and $w_1=1$, $w_2=2$. So $w_3=3$, $w_4=5$, $w_5=8$. 2. The equation $\lambda^2-5\lambda+6=0$ has the solutions $2$ and $3$. The start $0,1$ gives $a_k=3^k-2^k$. 3. Write the $y$ young and the $g$ grown pairs into one arrow $(y,g)$. By the old rule there are next month $g$ young pairs, one from each grown pair, and $y+g$ grown ones. The matrix of this is $\begin{pmatrix}0&1\\1&1\end{pmatrix}$, with the trace $1$ and the determinant $-1$, so its eigenvalues are again $\varphi$ and $\psi$. Now it is multiplied by $\tfrac12$, and so are its eigenvalues. The largest is $\varphi/2\approx0.81$. This is below $1$, and the farm dies out.
:::

## History notes

**Older than the rabbits.** In 1202 Leonardo of Pisa, whom we call Fibonacci, asked in his book *Liber abaci* how many pairs of rabbits come from one pair in a year, if the pair is kept in a place with a wall all round. The numbers are older than this question. About fifty years before, Gopala and Hemachandra had studied them in India, where they belong to the art of Sanskrit verse. A long syllable takes two beats and a short one takes one, so counting the rhythms of a line is the same as counting the ways up the stairs. The formula with $\sqrt5$ is called after Jacques Binet, who gave it in 1843. By then the rabbits had been multiplying for more than six hundred years.

*Source: MacTutor, "Leonardo Pisano Fibonacci" and "Jacques Philippe Marie Binet"; K. Gopalakrishnan, "Gopala-Hemachandra codes revisited", arXiv 2004.00821.*
