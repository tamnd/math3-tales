---
title: The Clock That Was Right About Everything but the Time
form: 2
quote: "Ask me about the moon, the tide or the day of the week. I do not see why everybody is so fond of the time."
by: "The clock, pointing to three"
---

Professor Abel owned a clock that was right about everything but the time. It knew the day of the week, the age of the moon, and the hour of high tide in a harbour that nobody in the house had ever seen. It had only one hand, and this moved only when somebody wound it up. Nobody had done so for years, and it pointed to three o'clock. When the professor wished to know the time, he looked at the clock with respect and then asked his watch.

The handle for it was on the back, and next to it a brass plate. The maker had put on the plate how the hand moves: *The tip goes at right angles to the hand. In one hour it would go as far as the hand is long, if it went straight on.* A small arrow showed the direction, and it was the wrong way round. After this it was easier to understand why nobody asked the clock for the time.

One evening the professor had to leave for a lecture in one hour and twelve minutes. He turned the handle, the hand began to move, and he asked Oliver to put a chalk cross where its tip would be when it was time to go. Oliver measured and calculated and made his cross. It was on the wallpaper, some way outside the clock.

## One step and many steps

The plate gives the speed at each place, and Oliver knew what to do with a speed. He put the middle of the dial at $(0,0)$ and the tip of the hand at $(1,0)$, so that the hand is $1$ long. If the tip is at $(x,y)$, then the arrow at right angles to it is $(-y,x)$. So the plate says, with a small dash for speed,

$$\mathbf x'=A\mathbf x\qquad\text{with}\qquad A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

At the start this speed is $(0,1)$, straight up. Oliver went on with it for $1.2$ hours and came to $(1,1.2)$. To reach his cross, the hand would have to be more than half as long again.

![Figure 1. The old clock and its plate. The tip moves at right angles to the hand. Oliver's cross is on the wallpaper.](figs/01-en.svg)

The speed that he used was right for the first moment and wrong for all the others, because the hand turns, and the arrow must turn with it. Alice wiped off the cross and took a shorter step. Then she looked at the plate again, and took the next. In a step of length $h$ the point $\mathbf x$ goes to $\mathbf x+hA\mathbf x$. With the identity matrix $I$, which changes nothing, this is $(I+hA)\mathbf x$. So $n$ equal steps are this matrix taken $n$ times.

| Steps | Length of one step | Tip of the hand | How long the hand must be |
|---:|---:|---:|---:|
| 1 | 72 minutes | (1.000, 1.200) | 1.562 |
| 2 | 36 minutes | (0.640, 1.200) | 1.360 |
| 4 | 18 minutes | (0.468, 1.092) | 1.188 |
| 12 | 6 minutes | (0.389, 0.988) | 1.062 |
| 72 | 1 minute | (0.366, 0.941) | 1.010 |

![Figure 2. The same time in 1, 2, 4 and 12 steps. The blue cross is the true place. The path with short steps stays near the circle.](figs/02-en.svg)

The rows come nearer and nearer to one place, and behind the rows the matrices come nearer to one matrix. This happens with every square matrix $A$ and every time $t$. The matrix at the end is called the **matrix exponential** and is written $e^{tA}$:

$$\Bigl(I+\frac tnA\Bigr)^n\longrightarrow e^{tA}\qquad\text{when }n\text{ grows}.$$

It has this name because ordinary numbers do the same. For a number $x$ the product $\bigl(1+\frac xn\bigr)^n$ comes nearer and nearer to $e^x$. With $x=-0.3$ and $n=1000$ this was the $0.9997^{1000}$ of the last tale. And it is the machine that one wishes for when many guests bring many starts, because it does not ask for the start. If a state follows the rule $\mathbf x'=A\mathbf x$, then after the time $t$ it is $e^{tA}\mathbf x(0)$, whatever $\mathbf x(0)$ was.

## A walk that has no last step

But nobody can take infinitely many steps before a lecture. So Alice multiplied the brackets out to see what is in them. Two steps give

$$\Bigl(I+\frac t2A\Bigr)^2=I+tA+\frac{t^2}4A^2.$$

With $n$ steps the beginning $I+tA$ is always the same. To get $A^2$, one must choose two of the $n$ brackets. That can be done in $\frac{n(n-1)}2$ ways, and each way brings $\frac{t^2}{n^2}A^2$. When $n$ is large, this makes very nearly $\frac12t^2A^2$ in all. For $A^3$ one takes three brackets, one after the other, in $n(n-1)(n-2)$ ways. But three brackets can be taken in $1\cdot2\cdot3=6$ orders, and it is the same three each time. So the number in front comes to $\frac16$, and for $A^4$ to $\frac1{24}$, with $1\cdot2\cdot3\cdot4$ under the line. The more steps, the nearer one comes to

$$e^{tA}=I+tA+\frac{t^2}2A^2+\frac{t^3}6A^3+\frac{t^4}{24}A^4+\cdots$$

Does this sum obey the plate? Think of a square with the side $t$. If $t$ grows by a little, the square gets a thin strip on two sides, each $t$ long. So $t^2$ grows with the speed $2t$, and $\frac{t^2}2$ with the speed $t$. A cube gets a thin layer on three faces, so $t^3$ grows with $3t^2$, and $\frac{t^3}6$ with $\frac{t^2}2$. In this way each piece changes with the speed $A$ times the piece before it, and the whole sum with the speed $A$ times the whole sum. That is what the rule $\mathbf x'=A\mathbf x$ demands. At time $0$ only the piece $I$ is there, and the hand is at its start.

For the clock the pieces are arrows. The matrix $A$ turns an arrow to the left by a right angle. The first arrow is the hand itself. The second goes up and is $1.2$ long. The third goes left with $0.72$, the fourth down with $0.288$, the fifth right with $0.086$. The sixth is $0.02$ long, and no chalk is so thin.

![Figure 3. The pieces of the sum, laid end to end. Each turns by a right angle. The sixth can hardly be seen. They end very near the circle.](figs/03-en.svg)

::: {.verse}
**The Endless Walk**

| It took a step, it turned a square,
|     It stepped and turned again.
| Step nine was finer than a hair,
|     And no one saw step ten.
|
| "My steps are endless," it would boast,
|     And endless they may be.
| Laid end to end they reach at most
|     A little more than three.
:::

The steps together are $3.32$ times as long as the hand. And it is like this for each matrix and each time. The powers of $tA$ may grow too, but from piece to piece only by some fixed factor at most. Under the line the tenth step brings a factor $10$ and the hundredth a factor $100$, and in the end this wins. So the sum always arrives somewhere. Here it arrives at $(0.362,\,0.932)$, and there Alice made her cross, on the glass.

The cosine and the sine of $t$ are the two coordinates of a point that starts at $(1,0)$ and walks the way $t$ along a circle of radius $1$. That is what the tip does here. So the pieces that go right and left add up to the cosine of $t$, and those that go up and down to the sine. So for this $A$

$$e^{tA}=\begin{pmatrix}\cos t&-\sin t\\\sin t&\cos t\end{pmatrix}.$$

This is a rotation, and it leaves the hand as long as it was. The tip needs $6.28$ hours to go once round.

## The clock that jumped too early

Oliver had meanwhile found the key $e^x$ on his calculator. A matrix has four numbers, so he proposed to press the key four times and to go and have supper. The professor asked him to try it for the time $0$ first.

At time $0$ all four numbers of $tA$ are $0$, and $e^0=1$. So Oliver's matrix was

$$\begin{pmatrix}1&1\\1&1\end{pmatrix}.$$

It sends $(1,0)$ to $(1,1)$. The hand jumps up and becomes longer before anybody has started the clock. The true matrix at time $0$ is $I$. The powers of $A$ are products of matrices, and in such a product no number minds only its own business.

![Figure 4. The time is 0. With the true matrix the hand stays at three. With Oliver's keys it jumps.](figs/04-en.svg)

There is one case in which the key is allowed. If $D$ has numbers only on its main diagonal, then its powers are taken number by number. So $e^{tD}$ has $e^{\lambda t}$ in each place of the main diagonal where $D$ has $\lambda$, and the zeros outside stay zeros.

## Tea for every guest

This case helps with many others. Take the two vessels of Clara, the lamp maker, with the copper rod between them. For their matrix

$$A=\begin{pmatrix}-0.15&0.15\\0.15&-0.15\end{pmatrix}$$

the arrow $(1,1)$ is an eigenvector with the eigenvalue $0$, and $(1,-1)$ is one with $-0.3$. Put the two arrows as columns into a matrix $P$ and the eigenvalues into a diagonal matrix $D$. (These are the $P$ and the $D$ of Chapter 8, and have nothing to do with coins and bridges.) Then $A=PDP^{-1}$, and one reads it from the right: $P^{-1}$ divides a state into its two parts, $D$ treats each part by itself, and $P$ puts them together. In $A^2=PDP^{-1}PDP^{-1}$ the middle goes away and leaves $PD^2P^{-1}$, and so it is in each piece of the sum. So in $e^{tA}$ only $D$ changes to $e^{tD}$. For five minutes $e^{-0.3\cdot5}\approx0.223$, and the tea goes this way:

$$\begin{pmatrix}80\\20\end{pmatrix}\;\xrightarrow{P^{-1}}\;\begin{pmatrix}50\\30\end{pmatrix}\;\xrightarrow{e^{5D}}\;\begin{pmatrix}50\\6.7\end{pmatrix}\;\xrightarrow{P}\;\begin{pmatrix}56.7\\43.3\end{pmatrix}.$$

The three steps can be multiplied into one matrix:

$$e^{tA}=P\,e^{tD}\,P^{-1}\qquad\text{and for the tea}\qquad e^{5A}\approx\begin{pmatrix}0.612&0.388\\0.388&0.612\end{pmatrix}.$$

This is minute five, for everybody. Read a row: after five minutes the first vessel has $0.612$ of its own temperature and $0.388$ of the other. The next guest brought $90$ and $10$, and Alice had only to multiply once: $58.9$ and $41.1$.

![Figure 5. Minute five as a matrix. Each vessel at minute five is a mixture of the two vessels at the start.](figs/05-en.svg)

Some matrices have too few eigenvectors for a $P$. Take a tea trolley that rolls on a smooth floor, with nobody pushing. Its place $x$ and its speed $v$ obey $x'=v$ and $v'=0$. Then

$$A=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad A^2=\begin{pmatrix}0&0\\0&0\end{pmatrix},\qquad e^{tA}=I+tA=\begin{pmatrix}1&t\\0&1\end{pmatrix}.$$

The sum stops after two pieces, and it says something that every waiter knows: the new place is the old place and $t$ times the speed. It works for each square matrix, with or without eigenvectors.

## The handle goes both ways

An hour and then twelve minutes are the same as twelve minutes and then an hour, and both are $1.2$ hours. For the matrices this means

$$e^{sA}\,e^{tA}=e^{(s+t)A}.$$

Now let $s$ be $-t$. The two times cancel, and $e^{0A}=I$ is left. So $e^{tA}$ always has an inverse, a matrix that undoes its work (Chapter 3), and it is $e^{-tA}$: turn the handle back by the same time. With it one can ask the tea about the past. If Clara's vessels of $80$ and $20$ degrees had already stood there for a minute, they must have begun with $90.5$ and $9.5$.

But two different matrices need care. The clock had a picture of its harbour, painted on rubber, with two cranks to pull it. Crank $A$ pushes each point sideways, the higher the faster, $x'=y$. Crank $B$ pushes it up, the farther to the right the faster, $y'=x$. The lighthouse stood at $(1,1)$, and one turn of a crank is the time $1$.

| What Oliver did | Where the lighthouse went |
|---|---|
| First $B$, then $A$ | (1, 1), (1, 2), (3, 2) |
| First $A$, then $B$ | (1, 1), (2, 1), (2, 3) |
| Both at the same time | (1, 1), straight to (2.72, 2.72) |

![Figure 6. The harbour before, and after three ways to turn the same two cranks. The dot is the lighthouse.](figs/06-en.svg)

In the last row the speed at $(1,1)$ is $(1,1)$. So the lighthouse keeps its direction, and in the time $1$ it is multiplied by $e\approx2.72$.

With numbers, $e^{a+b}=e^ae^b$. With matrices this is certain only if $AB=BA$. In $e^Ae^B$ the right factor acts first, so this is the first row of the table, and each $A$ stands to the left of each $B$. But $(A+B)^2$ is $A^2+AB+BA+B^2$, and there both orders appear. One may sort them only if the order makes no difference, and here it does.

## The road so far

![Figure 7. From the plate to every time.](figs/07-en.svg)

Alice cleaned the brass plate and found some lines under the dust.

::: {.verse}
**On the Back of the Clock**

| I only tell you how it goes,
|     I do not tell you where.
| But ask me every inch, and those
|     Who ask like that get there.
|
| Turn back, and you will find the start.
|     All hours add up with me.
| Two cranks at once, two cranks apart
|     Need not at all agree.
:::

The professor came to fetch his hat. The tip of the hand stood behind the chalk cross, and he was in time for his lecture.

Oliver stayed with the handle. One can put any time into the matrix, and he put in a year. The hand of the clock was still going round. The tea stood at $50$ degrees and did not move any more. The trolley had left the country. How can one see on the matrix itself, before one turns the handle, which things will come back to rest?

## The mathematical secret

> **Matrix exponential:** for a square matrix $A$ and a number $t$, $e^{tA}=\sum_{k=0}^{\infty}\dfrac{t^k}{k!}A^k$. The sum has a limit for every $A$ and every $t$, and $\bigl(I+\frac tnA\bigr)^n$ has the same limit.
>
> **What it does:** the only solution of $\mathbf x'=A\mathbf x$ with the start $\mathbf x(0)=\mathbf x_0$ is $\mathbf x(t)=e^{tA}\mathbf x_0$.
>
> **Rules:** $e^{0A}=I$, $e^{sA}e^{tA}=e^{(s+t)A}$ and $(e^{tA})^{-1}=e^{-tA}$. If $AB=BA$, then $e^{A+B}=e^Ae^B$.
>
> **With eigenvectors:** if $A=PDP^{-1}$ and $D$ is diagonal, then $e^{tA}=Pe^{tD}P^{-1}$, and $e^{tD}$ has the numbers $e^{\lambda_it}$ on its main diagonal.

The sign $\sum$ says that one adds the pieces for $k=0,1,2$ and so on. The number $k!$ is $1\cdot2\cdots k$, with $0!=1$, and $A^0$ is $I$. Why is there only one solution? Take any solution and turn its state at the time $t$ back by $t$, which gives $e^{-tA}\mathbf x(t)$. The two speeds cancel, so this never changes and is always the start $\mathbf x_0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $(I+\frac tnA)^n\to e^{tA}$ | Short steps that stay near the circle | Turn a speed into a state |
| The series | Arrows that turn and become short | Calculate $e^{tA}$, also without eigenvectors |
| $e^{tA}\mathbf x_0$ | One table for minute five | Take every start to the same time |
| $Pe^{tD}P^{-1}$ | The key pressed on the diagonal only | Calculate it for each time at once |
| $e^{-tA}$ | The handle turned back | Go to an earlier time |
| $e^{A+B}$ | A harbour and two cranks | Remember that the order can matter |

## Think about it

1. Alice has the matrix $e^{5A}$ for the tea. How does she get minute ten without the letter $e$?
2. What is $e^{tA}$ if all numbers in $A$ are $0$? What does such a clock do?
3. For the hand of the clock, is there a time $t>0$ at which $e^{tA}=I$? Is there one for the tea?

::: {.answers}
**Answers.** 1. She multiplies $e^{5A}$ by itself, because times add. The result has $0.525$ and $0.475$ in it, and from $80$ and $20$ degrees it gives $51.5$ and $48.5$. 2. It is $I$ for every $t$. All speeds are $0$, and the hand stands still. 3. For the hand, yes: after $6.28$ hours it is back at its start. For the tea, no. The gap becomes smaller all the time and never returns.
:::

## History notes

**Six months in small steps.** Nicole-Reine Lepaute was married to a clockmaker in Paris, and his book of 1755 contains tables for the pendulum that she calculated. In June 1757 Jérôme Lalande asked her to help with the return of Halley's comet. For six months they calculated "from morning to night, sometimes even at meals": the distances of Jupiter and Saturn from the comet, separately for each degree of its way, for 150 years. In November 1758 the result was ready, the middle of April 1759. The comet was nearest to the sun on 13 April. Clairaut, who had planned the work, left her name out of his list of helpers. Like Alice, she went from place to place in short steps.

*Source: J. J. O'Connor and E. F. Robertson, "Nicole-Reine Etable de Labrière Lepaute", MacTutor.*

**Fifty-nine pieces and a wrong sign.** In 1978 Cleve Moler and Charles Van Loan compared nineteen ways to calculate $e^A$, and they called all of them dubious. In one example they added the pieces of the sum on a computer that kept few digits. It took $59$ pieces, and two of the four numbers came out with the wrong sign, because on the way there were pieces of more than a million that had to cancel. If the matrix is large, one uses $e^{sA}e^{tA}=e^{(s+t)A}$ instead: take a very short time, where few pieces are enough, and double it again and again.

*Source: C. Moler and C. Van Loan, "Nineteen Dubious Ways to Compute the Exponential of a Matrix, Twenty-Five Years Later", SIAM Review 45, 2003.*
