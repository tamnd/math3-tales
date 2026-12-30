---
title: The Crate That Was Fed Its Own Slips
form: 2
quote: "I gave them an answer. They pushed it back in and asked what I made of it."
by: "The sealed crate, in a complaint to the railway"
---

The crate had been nailed shut in seven places, tied with wire, and sealed with red wax by a man who took sealing seriously. On the left side it had a slot marked IN, and on the right side a slot marked OUT. If you pushed in a slip of paper with two numbers on it, something inside turned over with a grunt, and another slip with two numbers came out.

On the lid there was a printed notice. The crate must not be opened. The crate must not be shaken. And before it may travel, the largest eigenvalue of the machine inside must be painted on the lid. In small print it said that largest means largest in size, so that $-5$ beats $3$. The train left at six minutes past six.

Oliver pushed in a slip with $(1,0)$, and he got back $(2,1)$. His had been the last clean slip in the factory. So he took the slip that had just come out, and pushed it in again.

How can the largest eigenvalue be found, if nobody may see the machine?

![Figure 1. The sealed crate. A slip goes in on the left and comes out on the right.](figs/01-en.svg)

## What comes out goes in again

An eigenvector, you will remember, is an arrow that the machine only makes longer or shorter, and the eigenvalue $\lambda$ is the number by which its length is multiplied: $A\mathbf v=\lambda\mathbf v$. Here nobody knows the numbers of the machine $A$. We have a grunt and some paper.

Oliver went on pushing. In the third column Alice wrote what you get when the second number is divided by the first.

| Pass | Slip that came out | Second divided by first | First number, times as large as before |
|---:|---:|---:|---:|
| start | (1, 0) | 0 | |
| 1 | (2, 1) | 0.5 | 2 |
| 2 | (5, 4) | 0.8 | 2.5 |
| 3 | (14, 13) | 0.929 | 2.8 |
| 4 | (41, 40) | 0.976 | 2.929 |
| 5 | (122, 121) | 0.992 | 2.976 |

The slips themselves grow fast. But look at the other two columns. The two numbers on a slip become nearly equal, so the arrow turns towards the direction of $(1,1)$. And each slip is nearly three times as large as the one before.

![Figure 2. The first five slips as arrows, all drawn with the same length. They turn towards the dashed line of (1, 1), and each step is smaller than the one before.](figs/02-en.svg)

This is called the **power method**, because after $k$ passes the slip is $A^k\mathbf x_0$, a power of the machine applied to the first slip $\mathbf x_0$. The arrow turns towards the **strongest eigenvector**, the one whose eigenvalue is largest in size, whatever its sign. And the growth from slip to slip comes close to this eigenvalue. So it looks like a $3$. But why should the arrow go there?

::: {.verse}
**What the Crate Thought of It**

| They fed me one, they fed me nought.
|     I gave them two and one.
| They fed me that. I'd rather thought
|     My working day was done.
|
| I chewed it well, I pushed it out,
|     They pushed it in once more.
| It had grown long, it had grown stout,
|     It leaned more than before.
|
| A cook may stir from nine to nine
|     And send his soup away.
| But I must eat each soup of mine
|     And cook the next. Good day!
:::

## A race of two parts

Let us look into the crate for once, since the notice forbids it to Oliver and not to us. The machine is the one with the rows $(2,1)$ and $(1,2)$. It makes $(1,1)$ three times as long and leaves $(1,-1)$ as it is. Every slip can be split into a part along $(1,1)$ and a part along $(1,-1)$. Oliver's first slip takes one half of each:

$$\begin{pmatrix}1\\0\end{pmatrix}=\tfrac12\begin{pmatrix}1\\1\end{pmatrix}+\tfrac12\begin{pmatrix}1\\-1\end{pmatrix}$$

The machine does not mix the two parts. Each pass multiplies the first one by $3$ and the second one by $1$. After $k$ passes the slip is

$$\tfrac12\cdot3^k\begin{pmatrix}1\\1\end{pmatrix}+\tfrac12\cdot1^k\begin{pmatrix}1\\-1\end{pmatrix}$$

Oliver supposed that the second part had been eaten. It is as large as on the first slip, which is why the two numbers on every slip still differ by exactly $1$. But divide the second part by the first. That gives $1$ at the start, then $\tfrac13$, then $\tfrac19$. Let us call this quotient the **share** of the second part. The smaller it is, the less the second part can turn the arrow away from $(1,1)$. So the arrow comes as near as you like to the line of $(1,1)$ and never lies on it.

![Figure 3. The two parts after each pass. The blue part triples. The orange part stays as it is, so its share gets smaller.](figs/03-en.svg)

A machine with more numbers has more parts, one for each eigenvector, if it has enough of them (see tale 8.4). The part whose eigenvalue is largest in size leaves the others behind.

## Cutting the slip

By pass 40 each number on the slip would have nineteen digits, and the slot is only as wide as a thumb. A computer has the same trouble, for its numbers are written in boxes of a fixed size. But only the direction of the arrow matters, and a direction does not change when both numbers are divided by the same number. So after each pass Alice divided the slip by its larger number. Instead of $(5,4)$ she wrote $(1,\ 0.8)$ on the back and put that in, and instead of $(14,13)$ it was $(1,\ 0.929)$. This is called **normalizing**. The race is the same, but it is run on the spot.

## One fair number

Now for the paint. When $(2,1)$ goes in, $(5,4)$ comes out. The first number has become $2.5$ times as large, the second $4$ times. For a perfect eigenvector the two would agree. This arrow is not one yet, so its two numbers disagree about $\lambda$.

We want one number $r$ for both. So let us ask which multiple $r\,(2,1)$ comes closest to $(5,4)$. Drop a perpendicular from the tip of $(5,4)$ to the line of $(2,1)$. At its foot, what is left over, $(5-2r,\ 4-r)$, stands at a right angle to $(2,1)$. So their dot product, the sum of the products of numbers in the same place, is zero (see tale 1.4):

$$2\,(5-2r)+1\,(4-r)=0,\qquad\text{so}\quad r=\frac{2\cdot5+1\cdot4}{2\cdot2+1\cdot1}=\frac{14}{5}=2.8$$

Look at the fraction. On top is the slip that went in, times the slip that came out. Below is the slip that went in, times itself. The same calculation works for any slip $\mathbf x$, and the number has a name, the **Rayleigh quotient**:

$$R(\mathbf x)=\frac{\mathbf x\cdot A\mathbf x}{\mathbf x\cdot\mathbf x}$$

If $\mathbf x$ is an eigenvector, the tip of $A\mathbf x$ lies on the line already, nothing is left over, and the quotient is exactly $\lambda$.

![Figure 4. The slip x = (2, 1) and its result Ax = (5, 4). The best multiple of x is 2.8 times x, at the foot of the perpendicular.](figs/04-en.svg)

| Slip that goes in | (1, 0) | (2, 1) | (5, 4) | (14, 13) | (41, 40) | (122, 121) |
|---|---:|---:|---:|---:|---:|---:|
| Rayleigh quotient | 2 | 2.8 | 2.975610 | 2.997260 | 2.999695 | 2.999966 |

After five passes the quotient says $3$ and is wrong only in the fifth decimal place.

## How long must you turn?

That depends on the share of the wrong part. Let it be $1$ at the start, so that both parts are equally long. In our crate the share is multiplied by $\tfrac13$ in each pass. In general it is multiplied by $|\lambda_2/\lambda_1|$, where $\lambda_1$ is the eigenvalue of largest size and $\lambda_2$ comes next.

| The two largest eigenvalues | Quotient | Share left after 5 passes | Passes until less than 1 % is left |
|---|---:|---:|---:|
| 3 and 1 | 0.333 | 0.4 % | 5 |
| 5 and 4 | 0.8 | 32.8 % | 21 |
| 1.01 and 0.99 | 0.980 | 90.5 % | 231 |

![Figure 5. The share of the wrong part after each pass, for the three machines of the table.](figs/05-en.svg)

In the last machine the arrow turns so slowly that it seems to stand still. Someone in a hurry will stop far too early.

## The arrow that stood still

At a quarter to six Oliver wanted to do it all again with a start of his own choice. He wrote $(1,-1)$ on the back of a used slip and put it in. Out came $(1,-1)$. He put it in again, and again it came back the same.

"It has stopped at once!" he cried. "The number is one!" And he painted a neat $1$ on the lid.

The arrow stood still, that is true, and so it is an eigenvector, and $1$ is an eigenvalue. But it is not the largest. His slip had no part along $(1,1)$ at all, and three times nothing is nothing. The strongest runner cannot win a race that he has not entered. So standing still proves only that an arrow is an eigenvector.

There is a cheap remedy. Start with numbers thrown by dice, and do it twice. Even a crumb of the strong part is enough, for the crumb is tripled each time.

Two other crates spoil the game in a different way. In both of them no runner is ever in front.

![Figure 6. Three ways to fail. On the left the start has no strong part. In the middle and on the right two eigenvalues have the same size.](figs/06-en.svg)

The one in the middle exchanges the two numbers on the slip. Its eigenvalues are $1$ and $-1$, equal in size, so the arrow jumps to and fro for ever. The one on the right makes a quarter turn. Its eigenvalues $i$ and $-i$ (see tale 8.6) both have the size $1$, and the arrow goes round for ever. A negative eigenvalue alone does no harm. With $-3$ and $1$ the arrow turns to face the other way in every pass, but its line still comes to rest.

## Finding the others

Is the smaller eigenvalue lost, then? No. Subtract three times the slip that went in from the slip that came out. That is the machine $A-3I$, and you can use it without breaking the seal. Every eigenvector keeps its line, and its number is $3$ smaller: $3-3=0$ and $1-3=-2$. The old winner is out of the race, the new one shows $-2$, and $-2+3=1$.

When the machine is open there is an even faster way. Choose a number $\sigma$ (say "sigma") near the eigenvalue you want, and use the inverse of $A-\sigma I$, the machine that undoes it (see tale 3.3). What was multiplied by $\lambda-\sigma$ is now divided by it, so the eigenvalues are $1/(\lambda-\sigma)$. With $\sigma=0.9$ our $1$ turns into $1/0.1=10$ and our $3$ into $1/2.1\approx0.476$. Now the old loser is far in front. Let us make two passes with $(1,0)$ and cut the slip each time:

$$(A-0.9\,I)^{-1}\approx\begin{pmatrix}5.238&-4.762\\-4.762&5.238\end{pmatrix},\qquad\begin{pmatrix}1\\0\end{pmatrix}\to\begin{pmatrix}1\\-0.909\end{pmatrix}\to\begin{pmatrix}1\\-0.995\end{pmatrix}$$

After two passes this is nearly $(1,-1)$. The method is called **inverse iteration**.

## Who needs a sealed crate?

"You could have read the machine from two slips," the professor remarked. "Put in $(1,0)$ and $(0,1)$, and you have its two columns."

He was right. A crate with two numbers on each slip has no secrets worth this trouble. But there are machines with a million numbers on each slip. The full table would have a million times a million entries, and nobody can write down its characteristic polynomial, let alone solve it. Often almost all the entries are zero. If there are ten others in each row, one pass costs only ten million multiplications, and a computer does them in the time you need to blink. Such a machine is never taken apart. It is only fed. The web is one. Each page has a number on the slip, its importance, and a page is important when important pages point to it. So the machine makes each number out of the numbers of other pages, and we look for the slip that comes out in the same proportions as it went in. That is an eigenvector, and we shall meet it in Chapter 9.

## The road so far

![Figure 7. The way to the strongest eigenvalue of a machine that nobody has opened. The last box is the check.](figs/07-en.svg)

Oliver scraped off the $1$ and painted a $3$. There was a little paint left, so he added in small letters, for the next person with a locked machine:

::: {.verse}
**Rule for a Locked Machine**

| Put in an arrow, any one,
|     And put in what comes out.
| The strongest part will soon outrun
|     The rest that crawl about.
|
| The slip grows long? Then cut it small.
|     Its line is what you need.
| Divide what's out by in, that's all:
|     The number's there to read.
|
| But if it stands at once stock-still,
|     Don't paint. Begin anew.
| The strongest cannot win until
|     It's in the running too.
:::

The crate caught the train. All that anybody knew about it was one number and one direction, and nobody had touched the wax. Alice put the used slips in her pocket. But what if there is no machine in the house? How many eigenvectors can you find at home, with a stocking, a pen and three pots of beans?

## The mathematical secret

> Let the $n\times n$ matrix $A$ have $n$ independent eigenvectors $\mathbf v_1,\dots,\mathbf v_n$ with the eigenvalues $\lambda_1,\dots,\lambda_n$, and let one of them be strictly the largest in size: $|\lambda_1|>|\lambda_2|\ge\dots\ge|\lambda_n|$. Let $\mathbf x_0=c_1\mathbf v_1+\dots+c_n\mathbf v_n$ with $c_1\ne0$.
>
> **Power method:** the direction of $A^k\mathbf x_0$ goes to the line of $\mathbf v_1$, because
>
> $$A^k\mathbf x_0=\lambda_1^k\Bigl(c_1\mathbf v_1+c_2\Bigl(\frac{\lambda_2}{\lambda_1}\Bigr)^k\mathbf v_2+\dots+c_n\Bigl(\frac{\lambda_n}{\lambda_1}\Bigr)^k\mathbf v_n\Bigr)$$
>
> **Eigenvalue:** the Rayleigh quotient $R(\mathbf x)=\dfrac{\mathbf x\cdot A\mathbf x}{\mathbf x\cdot\mathbf x}$ of these arrows goes to $\lambda_1$.
>
> **Speed:** the error of the direction is multiplied by about $|\lambda_2/\lambda_1|$ in each pass.

In the long bracket each quotient is smaller than $1$ in size, so its powers die away and only $c_1\mathbf v_1$ is left. The factor $\lambda_1^k$ in front changes the length and perhaps the sense of the arrow, but not its line. If an eigenvalue is complex, read $|\lambda|$ as its modulus.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Power method | The slip that goes in again | Find the strongest eigenvector without the matrix |
| The reason | Two runners, one of whom triples | See that the others only lose their share |
| Normalizing | The slip cut to the width of the slot | Keep the numbers at a useful size |
| Rayleigh quotient | The foot of a perpendicular | Read the eigenvalue from an arrow that is nearly right |
| Speed $\lvert\lambda_2/\lambda_1\rvert$ | How far the second runner is behind | Know how many passes you need |
| A second start | A runner who had not entered | Do not trust an arrow that stands still at once |
| A shifted machine | The old winner is sent home | Find the other eigenvalues |

## Think about it

1. The machine with the rows $(4,1)$ and $(2,3)$ gets the slip $(1,0)$. Make three passes. Which line does the arrow seem to approach? Test it with one more multiplication.
2. A machine doubles the first number and leaves the second as it is. After how many passes has the second part of the slip $(1,1)$ less than one hundredth of the first? And what happens to the slip $(0,1)$?
3. Oliver finds that his arrow has not changed for ten passes, at least not in the first three decimal places. Name two reasons why he may still not have the largest eigenvalue.

::: {.answers}
**Answers.** 1. The slips are $(4,2)$, $(18,14)$ and $(86,78)$. They approach the line of $(1,1)$, and the machine sends $(1,1)$ to $(5,5)$, so the eigenvalue is $5$. 2. After $7$ passes, because $2^6=64$ and $2^7=128$. The slip $(0,1)$ comes back unchanged for ever, since it has no part along $(1,0)$. 3. The arrow may move so slowly that three decimals do not show it, as with $1.01$ and $0.99$. Or the start had no part along the strongest eigenvector. He should print more decimals and try a second start.
:::

## History notes

**The instrument maker who only added and halved.** On 22 July 1592 the Swiss instrument maker Jost Bürgi gave Emperor Rudolf II in Prague a handwritten book. It showed how to make a table of sines without any geometry. A sine tells how high a point of a circle lies when you go up by a given angle, and astronomers needed these numbers every day. Write down a column of numbers, nearly any numbers, then add and halve them by a fixed rule, and do the same with the result again and again. Very soon the numbers of the column stand in the same proportions as the sines of equally spaced angles. Some days later the emperor gave him 3,000 taler. Bürgi did not say why the method worked. The authors of the paper named below print a modern proof: his rule is a matrix, and the sines are the eigenvector of its largest eigenvalue.

*Source: Menso Folkerts, Dieter Launert and Andreas Thom, "Jost Bürgi's Method for Calculating Sines", arXiv 1510.03180.*
