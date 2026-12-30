---
title: The Witnesses Who Would Not Agree
form: 2
quote: "All three witnesses swore to tell the truth, and the truth is 10, 12 and 11 centimetres."
by: "Oliver, lawyer until six o'clock"
---

Henry owned one ruler and had borrowed two more, and since breakfast he had not been on speaking terms with any of them. For thirty years he had watched the stars from a small observatory on the north hill, among brass telescopes and star maps as yellow as old cheese. Under the largest telescope stood a short brass rod, which had held up the heavy end for all that time and was now beginning to bend. The smith in the valley could make a new one. He only wanted to know how long it should be, and he shut his shop at six.

Nobody could carry the rod down to him, because the telescope was standing on it. So Henry had crept under the telescope with a candle and measured, three times, with three rulers.

| Ruler | It says |
|---|---:|
| Henry's own | 10 cm |
| William's, from the carpenter's bench | 12 cm |
| Eleanor's, with painted roses | 11 cm |

"Then two of them are lying," said Oliver.

"Very likely all three are wrong," said Henry. "But I have to send the smith one number. Which?"

![Figure 1. One rod and three rulers. Each ruler puts the end of the rod at another mark.](figs/01-en.svg)

## The trial

Oliver knew what is done with witnesses who do not agree. He put the three rulers on three chairs, made the cat Euclid the judge and himself the lawyer, and asked each ruler to say again, slowly, how long the rod was. Each of them said just what it had said before. A ruler has only one opinion, and it is printed on it.

::: {.verse}
**The Trial of the Rulers**

| He set three rulers on three chairs
|     And told them not to lie.
| "Eleven," one of them declares.
|     "It's ten," is the reply.
|
| "It's twelve," the third one says. "The light
|     Was poor. The hand took care."
| The judge had been awake all night
|     And slept upon his chair.
|
| "Then who is wrong?" the lawyer cried.
|     "We all are, sir, a bit.
| But none of us has ever lied.
|     We measured. That was it.
|
| So hear us all, and write us down,
|     And look for what's between.
| The truth lives somewhere near the town
|     Where all of us have been."
:::

A hand shakes, a candle flickers, the first mark of an old ruler is worn away. An honest measurement is nearly always a little wrong. And yet the three witnesses had said something useful together: the rod is about eleven centimetres long, and it is certainly not fifty.

Let $x$ be the length of the rod. Every ruler gives one equation:

$$x=10,\qquad x=12,\qquad x=11$$

There are three equations and only one unknown, and no number obeys them all. Such a system is called **inconsistent**. It is the usual thing when there are more equations than unknowns, because each new measurement brings its own small error. If we throw the system away, the smith gets no number. If we keep one ruler and throw two away, we lose most of what we know. So we keep all three, and we give up only the hope of pleasing them completely. We look for the answer that misses them by as little as possible. The way to do this is called **least squares**, and by the end of the trial we shall know why.

## Everything that one number can say

Alice had been listening from the window sill. She did not want to know who was guilty, only what the three had said, and she wrote the equations under each other:

$$\begin{pmatrix}1\\1\\1\end{pmatrix}x=\begin{pmatrix}10\\12\\11\end{pmatrix}$$

This has the form $A\mathbf x=\mathbf b$ of Chapter 3: each row of $A$ is multiplied by the unknown, and must give one number of $\mathbf b$. The matrix $A$ is a single column of ones, because each ruler looked at the rod once. The vector $\mathbf b$ is what we heard.

Suppose the rod were exactly $x$ long. Then three perfect rulers would say $(x,x,x)$. The answer $10$ says $(10,10,10)$, the answer $12$ says $(12,12,12)$, and no answer can say $(10,12,11)$. Now let the three measurements be three directions in space: Henry's to the front, William's to the right, Eleanor's upwards. All that an answer can say lies on one straight line. This line is the **column space** of $A$: all the points that $A\mathbf x$ can reach. The point $\mathbf b$ is beside the line, and that is what "no solution" looks like.

![Figure 2. The line has everything that one answer can say. What we heard is not on it. On the right, the numbers are the distances from what we heard to three points of the line.](figs/02-en.svg)

We cannot move $\mathbf b$, because the measurements are made. But we can walk along the line to the place that is nearest to $\mathbf b$.

## Do not add the misses

For each answer, take what we heard and subtract what the answer says. What is left is called the **residual**:

$$\mathbf r=\mathbf b-A\mathbf x$$

Alice tried the three numbers that they had.

| Answer | Residual | Sum | Sum of the squares |
|---:|---:|---:|---:|
| 10 | 0, 2, 1 | 3 | 5 |
| 11 | −1, 1, 0 | 0 | 2 |
| 12 | −2, 0, −1 | −3 | 5 |

Oliver looked at the third column and closed the case. The answer $11$ had the sum $0$, and nothing can be less wrong than nothing. But three mad rulers that say $1$, $21$ and $11$ have the sum $0$ for the answer $11$ as well. Their residuals are $-10$, $10$ and $0$. The one that says too little hides the one that says too much, and the sum sees neither.

A square is never negative, so squares cannot hide each other. In Figure 3 each miss is the side of a paper square. The best answer is the one that needs the least paper.

![Figure 3. The misses of three answers, drawn as squares. The answer 11 needs the smallest area.](figs/03-en.svg)

There is a second reason for the squares, and it is in Figure 2. By the theorem of Pythagoras, the sum $r_1^2+r_2^2+r_3^2$ is the square of the length of the arrow $\mathbf r$. This length is the distance from the answer's place on the line to $\mathbf b$. To make the sum of the squares small and to walk to the nearest point are the same thing.

## Why the winner is the mean

What about $10.9$, or $11.2$? Nobody wants to try every number between $10$ and $12$. Alice wrote the area for any answer $x$ and opened the brackets. That gave $3x^2-66x+365$. Now $3(x-11)^2$ is $3x^2-66x+363$, which is only $2$ less, and so

$$(x-10)^2+(x-12)^2+(x-11)^2=3(x-11)^2+2$$

The last $2$ is there whatever we choose. The part before it is never negative, and it is $0$ only at $x=11$. So $11$ is the best answer, and there is no other.

![Figure 4. The area for each answer. The curve has one lowest point, at 11, and it does not touch 0, because the witnesses do not agree.](figs/04-en.svg)

The best answer is called the **least squares solution**. It wears a small hat, $\hat x=11$, so that nobody takes it for the true length. And you have met this number before: $(10+12+11)/3=11$. It is the mean. With three other numbers, or with thirty, only the numbers in the brackets change: the lowest point is always at the sum divided by how many there are. So the mean, which most people take out of habit, is also the number with the least sum of squares.

## One nearest place, many ways to it

A straight line always has one point that is nearest to $\mathbf b$. So has a plane. This nearest point $A\hat{\mathbf x}$ is what the best answer says for each witness, in our case $(11,11,11)$, and it is called the **fit**. It is always there, and there is only one. If the witnesses agree, the distance is $0$, and least squares gives the ordinary solution.

But two different answers can lead to the same place. Suppose that the rod wears a brass cap, and that the rulers only measured the rod and the cap together. Now there are two unknowns, $x+y=10$, $x+y=12$ and $x+y=11$. The best total is $11$. It can be a rod of $10$ with a cap of $1$, or a rod of $7$ with a cap of $4$, and no ruler has anything to say about it. Nobody measured the cap alone.

![Figure 5. Three answers with the same total of 11. The three rulers find them all equally good.](figs/05-en.svg)

## The witness from behind the stove

Oliver now brought a fourth ruler, which he had found behind the stove. It said $110$. The mean of the four numbers is $35.75$, and no ruler had said anything like that.

Squares listen most to the one who is farthest away, because a miss that is ten times as large counts a hundred times. Other rules listen in another way. One of them takes the **median**, the number in the middle when all are put in order:

| What we make small | Best for 10, 12, 11 | Best when 110 comes in |
|---|---:|---:|
| Sum of the squares | 11, the mean | 35.75 |
| Sum of the plain distances | 11, the median | 11.5 |
| The largest single miss | 11, halfway between the ends | 60 |

(With four numbers, each answer from $11$ to $12$ has the same sum of plain distances. The median is taken halfway between the two in the middle, at $11.5$.)

![Figure 6. Where the three rules put the answer when one witness says 110. Only the median stays near the others.](figs/06-en.svg)

So least squares does not find the truth. It finds the best answer by one rule, and we chose the rule. Before you calculate, ask the strange witness what it means. Alice turned the ruler over. On the back was written: millimetres. It had said eleven centimetres all along, and nobody had asked it in what.

## The witness who shouted

William's ruler has a second trick. It can count in half centimetres, and then it does not say $x=12$ but $2x=24$. This is the same truth. But each miss is now twice as large, its square is four times as large, and the best answer moves to $11.5$, although nobody has measured anything again.

![Figure 7. The equation 2x = 24 pulls like four witnesses at 12. The balance point moves from 11 to 11.5.](figs/07-en.svg)

If it happens by accident, this is a trap: whoever multiplies a single equation by a number before least squares has changed the question. If you do it on purpose, it is a tool. Somebody who trusts William's ruler more than the others can let it count four times. This is called **weighted least squares**.

A surveyor who measures one field from many corners has Henry's trouble. So has a telephone that hears more satellites than it needs: it must make one place out of messages that do not quite agree.

## The road so far

![Figure 8. From three voices to one number.](figs/08-en.svg)

At a quarter to six Henry sent the number $11$ down to the smith. Oliver let the witnesses go home, the one from behind the stove first.

::: {.verse}
**What the Judge Forgot to Say**

| Take what you heard, and take away
| The thing your answer has to say.
| Don't add what's left, for less and more
| Will hide each other, as before.
| But square each miss, and add them all,
| And find the place where that is small.
| One voice can drag it far astray,
| So ask who shouted, right away.
:::

For one unknown, a curve with one lowest point was enough. But Henry seldom looks for only one number. With two unknowns the curve becomes a valley, and with six nobody can draw it. Is there a way to walk straight to the nearest point, without a search? That is the next story.

## The mathematical secret

> Let $A$ be a matrix with $m$ rows and $n$ columns, and let $\mathbf b$ have $m$ numbers.
>
> **Residual of $\mathbf x$:** $\mathbf r=\mathbf b-A\mathbf x$. Its squared length is $\lVert\mathbf r\rVert^2=r_1^2+r_2^2+\cdots+r_m^2$.
>
> **Least squares solution:** a vector $\hat{\mathbf x}$ with $\lVert\mathbf b-A\hat{\mathbf x}\rVert\le\lVert\mathbf b-A\mathbf x\rVert$ for every $\mathbf x$.
>
> **Theorem.** There is always at least one least squares solution. All of them have the same fit $\mathbf p=A\hat{\mathbf x}$, which is the point of the column space of $A$ that is nearest to $\mathbf b$. If $A\mathbf x=\mathbf b$ has solutions, these are the least squares solutions.
>
> **One unknown, $x=b_1,\ \dots,\ x=b_m$:** $\hat x=\dfrac{b_1+b_2+\cdots+b_m}{m}$.

The sign $\lVert\mathbf r\rVert$ is the length of the arrow $\mathbf r$, and $\hat{\mathbf x}$ is read "x hat". The tale leaves out one step: that a space of any dimension through the origin has one nearest point, as a line and a plane have. The reason is the same right angle that we shall see in the next tale.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Inconsistent system | Three honest rulers | Keep every measurement, although they do not agree |
| Column space | The line of all answers | See what an answer can say at all |
| Residual | Heard minus said | Know how much an answer misses |
| Least squares | The least paper for the squares | Choose one answer from many voices |
| The mean | The lowest point of the curve | The best single number |
| One fit, many answers | The rod and its cap | Know what was never measured |
| Weights | The ruler that counts four times | Trust one voice more than another |

## Think about it

1. The ruler from behind the stove is allowed to speak again, in centimetres this time, and says $11$. Does the best answer move? What happens to the smallest area?
2. Oliver says that the best answer must be one of the numbers that were measured. Find three lengths for which this is wrong.
3. Can the smallest area be $0$? What does that say about the rulers, and does it prove that the answer is right?

::: {.answers}
**Answers.** 1. With $10$, $12$, $11$ and $11$ the mean is still $11$, and the new miss is $0$, so the smallest area stays $2$. The answer has one more friend, but it does not move. 2. For example $10$, $12$ and $12.5$. The mean is $11.5$, and no ruler said that. 3. Yes, when all the rulers say the same. Then they agree, but they can all be wrong in the same way, for example if the candle stands in a bad place. A residual shows how the witnesses differ from the answer and not how the answer differs from the truth.
:::

## History notes

**The name.** The words "least squares" come from Adrien-Marie Legendre. In 1805, in the appendix of a book on the orbits of comets, he proposed to make the sum of the squares of the errors as small as possible. He wrote that this makes "a sort of equilibrium" among the errors. He also showed what we saw with the three rulers: the mean of several observations is "only a very simple consequence" of the method. Four years later Carl Friedrich Gauss wrote that he had used the same principle since 1795.

*Source: A.-M. Legendre, "On the Method of Least Squares" (1805), translated by H. A. Ruger and H. M. Walker, with their introduction.*
