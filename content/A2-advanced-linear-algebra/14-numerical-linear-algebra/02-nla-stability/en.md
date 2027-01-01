---
title: The Right Answer to Nearly the Question
form: 2
quote: "I gave the right answer. The question was standing a little to the left of it."
by: "The counting engine, if anybody had asked it"
---

A brass tube comes out of the wall of the signal cabin, and through it the halls send up their questions. Whoever speaks into it at the bottom sounds at the top as if he had a cold. So Gilmirk writes each question down at once, and if it has two parts, he takes two slips of paper.

This one had two parts. In a hall far below stands a machine with two dials that one can turn and two gauges that one can read. The first dial hardly moves the first gauge at all: a whole turn moves it by one ten-thousandth. Everything else on the plate is a $1$. The hall wanted to know how one must set the dials, $x$ and $y$, so that the gauges show $1$ and $2$. Gilmirk wrote it on his slips, a line on each:

$$0.0001\,x+y=1,\qquad x+y=2.$$

![Figure 1. The machine in the hall. Each wire bears the number by which a dial moves a gauge.](figs/01-en.svg)

Alice solved it on paper first, because she still remembered the engine and the hundred boxes. To get rid of $x$, one takes a multiple of one line from the other. She took $10\,000$ times the first line from the second. This left $-9999\,y=-9998$, so $y=\frac{9998}{9999}$, and then $x=\frac{10000}{9999}$. In decimals that is about $1.0001$ and $0.9999$.

## The first slip goes in first

Then Gilmirk pushed the slips into the engine, the first one on top, and turned the handle. The engine keeps three digits. After each operation it takes the nearest number that fits, and near $10\,000$ its neighbours are $9990$ and $10\,100$.

| Step | On paper | In the window |
|---|---:|---:|
| Multiplier | 10 000 | 10 000 |
| $1-10\,000$, in front of $y$ | $-9999$ | $-10\,000$ |
| $2-10\,000$, on the right | $-9998$ | $-10\,000$ |
| $y$ | 0.9999 | 1.00 |
| $x=(1-y)/0.0001$ | 1.0001 | 0 |

The engine said that $x$ is $0$ and $y$ is $1$. Its $y$ was as good as this window can show it. But $x$ is found from $1-y$. That is about $0.0001$, and just this part had been rounded away. The hall set the dials to $0$ and $1$ and looked. The first gauge showed $1$. The second one showed $1$ too, and it should have been $2$.

![Figure 2. The true numbers near 10 000 and the marks that the engine has. Three different questions end at the same mark.](figs/02-en.svg)

Look at the right side once more. The $2$ from the second slip was added to $-10\,000$ and vanished. If the slip had said $3$, there would have been $-9997$, and the window would again have shown $-10\,000$. What the second slip wanted was lost.

## Oliver drops the question

The tube coughed and said that this was wrong. Gilmirk sighed and took the slips out, and Oliver, who wanted to help, held them for him, and sneezed. Both slips sailed under the cooker. When he had fished them out, he no longer knew which one had been on top. He put them back as they came. Then he felt his ears grow hot, for he had certainly spoilt everything.

He had put the second line on top. Now the engine took $0.0001$ times the line $x+y=2$ from the other one. In front of $y$ stood $1-0.0001=0.9999$, and the window showed $1.00$. On the right stood $1-0.0002=0.9998$, and the window showed $1.00$. So $y=1$, and $x=2-1=1$.

The hall set the dials to $1$ and $1$. The second gauge showed $2$. The first one showed $1.0001$, and nobody down there has eyes as good as that.

On paper a system does not care which line stands on top. The engine does care, because in one order it must add numbers that are ten thousand times as large as the question, and in the other order it need not.

## The soup for the next table

The answer $(1,1)$ is still not the true one. What is it, then? Alice put it into both lines. The second line is exactly right. The first one gives $0.0001+1=1.0001$. So $(1,1)$ is the exact answer to another question:

$$0.0001\,x+y=1.0001,\qquad x+y=2.$$

This other question differs from ours by one ten-thousandth in one place. If one pushed it into the engine, the wheels would show $1.00$ there, as before. For the engine the two questions are the same one.

::: {.verse}
**The Soup of Number Three**

| I ordered soup of peas, and got
| A bowl of leek, correct and hot.
| "It's right," the waiter said to me,
| "But right for table number three."
|
| "And is it far from here?" I said.
| He looked, and slowly shook his head.
| "Your elbow's in their salt," said he.
| I ate the soup of number three.
:::

And how far does the question of $(0,1)$ live? Change the second line into $s\,x+t\,y=r$, so that $x=0$ and $y=1$ fit. Then $t$ must be equal to $r$. But they were $1$ and $2$, so at least one of them has to move by a half. That is a table in another town.

There are two ways to say how wrong an answer is. The **forward error** is the distance from the answer to the true answer. The **backward error** is the distance from the question to the nearest question for which the answer is exactly right. Here we measure a distance by the number that moves most.

For $(1,1)$ there is a question still nearer than the one above. One shares the ten-thousandth among the three numbers of the first line: two of them go down and one goes up, each by about $0.000033$.

![Figure 3. The questions on the left and the answers on the right. The exact way leads across. The forward error is measured on the right side, the backward error on the left side.](figs/03-en.svg)

| Order of the slips | Answer | Forward error | Backward error |
|---|---|---:|---:|
| As they came | $(0,1)$ | 1.0001 | 0.5 |
| As Oliver put them | $(1,1)$ | 0.0001 | 0.000033 |

The backward error is easier to judge. We always know our question, and hardly ever the true answer. And the question was never quite exact. Its numbers come from gauges, from chalk on a wheel, or from another engine. If the engine changes them by less than that, nobody can blame it for anything.

So this is what one asks of a method. It is **backward stable** if for each question its answer is the exact answer to a question that is nearly the same: the change is at most a small multiple $c$ of the unit roundoff $u$, compared with the largest number in the question. How large $c$ is may depend on the number of dials, but not on the numbers of the question. For our engine $u$ is half a per cent. A method that needs a change of a half is not of this kind.

One cannot have this everywhere. Take a column with $1$ above $1.01$, and multiply it by the row $(1.01,1.02)$. The exact table and the table of the engine are

$$\begin{pmatrix}1.01&1.02\\1.0201&1.0302\end{pmatrix},\qquad\begin{pmatrix}1.01&1.02\\1.02&1.03\end{pmatrix}.$$

Each number on the right is as good as three digits can be. But in a column times a row the two products across the corners always agree. On the right they are $1.0403$ and $1.0404$. So no column and no row give exactly this table. The answer is accurate, and it belongs to no question.

## The largest one on top

Oliver now wanted to know how he had been so clever. Before each step, look at the numbers in front of the letter that has to go, and put the line with the largest one on top, without looking at signs. This is **partial pivoting**, and the number on top is the pivot. Then each multiplier is a number divided by one that is at least as large, so its size is at most $1$.

Is everything safe then? In one step a number $a$ becomes $a-m\,b$, and $m$ has at most the size $1$. So the largest size can at most double. With $n$ lines there are $n-1$ steps, and the numbers can grow by the factor $2^{n-1}$ at most. This plate really does it:

$$\begin{pmatrix}1&0&0&1\\-1&1&0&1\\-1&-1&1&1\\-1&-1&-1&1\end{pmatrix}$$

All candidates have the size $1$, so no line changes its place. In each step one adds the top line to those below. The last column becomes $1,2,2,2$, then $1,2,4,4$, and then $1,2,4,8$.

![Figure 4. The last column of the plate before the first step and after each of the three steps.](figs/04-en.svg)

With $60$ lines the factor would be $2^{59}$. Times the unit roundoff $2^{-53}$ of a computer this is $64$, so the promise "a small part of the question" is gone. But plates like this one hardly ever turn up in practice. If one fills plates with numbers from chance, the growth stays small.

![Figure 5. How far the numbers grow. Each mark on the vertical axis is ten times the one below it. The dots show the bad plate, the rings the mean of 25 plates from chance.](figs/05-en.svg)

Why bad growth is so rare in practice is not fully understood to this day. If the numbers do not grow much, elimination with partial pivoting is backward stable. We take this on trust; a full account is in Chapter 9 of Higham's book in the notes below.

There is a method that need not fear growth. In Chapter 10 of A1 a plate was taken apart into mirrors and a triangle. A mirror changes no length, so an error that goes through it comes out as long as it went in. This method is backward stable for all plates. This too we take on trust until volume C3.

## When the question itself trembles

The next question from the tube came from a machine with two rods. Each rod adds up the two dials and carries the sum to its gauge. The first one does it well, $x+y=2$. The second one counts $y$ a hundredth too much, $x+1.01\,y=2.003$. Which slip lies on top makes no difference here, for both begin with $1\,x$. The true answer is $x=1.7$ and $y=0.3$, as one can check in one's head. The window holds $2.003$ as $2.00$, and all other numbers fit. Then the first line taken from the second leaves $0.01\,y=0$, and the engine answers $(2,0)$.

Alice looked for the fault. The engine had answered the question with $2$ in place of $2.003$, and had answered it without any error. So a reading had moved by $0.003$, and this is no more than the wheels may always lose. But each dial was wrong by $0.3$.

![Figure 6. All answers that are possible if the two readings together move by a length of at most 0.003. The region is so thin that it looks like a thick line. The true answer is in the middle, and the answer of the engine lies near the end.](figs/06-en.svg)

The two lines are almost the same line. So a tiny change of the readings pushes their crossing a long way. This is the fault of the question, and each method will suffer from it. The **condition number** $\kappa$ of the plate from Chapter 13 says how much: it is the largest factor by which the plate stretches a push, divided by the smallest one. If only the readings move, one has

$$\text{forward error}\le\kappa\cdot\text{change of the readings},$$

where both are taken as parts of the whole length. In the worst case the plate stretches the true answer by its largest factor and the error by its smallest. Then the error looks small on the gauges, and it is $\kappa$ times as large on the dials. If the numbers of the plate move too, a similar rule holds; it stands in the box below.

For the rods $\kappa$ is about $402$. The change $0.003$ is $0.106$ per cent of the length of the readings, $2.83$. So one must be ready for $402\cdot0.106$, about $43$ per cent. It has become $25$ per cent: a length of $0.42$ from $1.73$.

A factor of ten costs one digit. So the rods cost $\log_{10}402$, about $2.6$ digits, and the engine has only three. A computer has almost $16$ and would still have thirteen good ones. The method answers for the backward error, the question answers for $\kappa$.

Gilmirk liked this so much that he wrote it on the glass, under Alice's question. But the tube coughed again. This time a hall wanted the eigenvalues of a plate with five dials, the numbers by which it stretches the arrows that keep their direction. They are the roots of an equation of degree five, and for such equations there is no formula in general. What does one put into an engine if no rule can solve the equation?

## The road so far

![Figure 7. The way of the tale. The upper row is about the method, and in the lower row the question adds its part.](figs/07-en.svg)

The same system gave two answers, and the order of the lines decided. The good answer was not the true one, but it belonged to a question that the engine could not tell from ours. The largest number on top keeps the multipliers small. What is wrong after that is the question's own affair.

::: {.verse}
**Whom Shall We Blame?**

| The answer's wrong, and now you'd like
|     To know who is to blame.
| Then find the question that it fits,
|     And see from where it came.
|
| If that one lives next door to yours,
|     The method passed the test.
| And if the answer still is far,
|     The question did the rest.
:::

## The mathematical secret

> **Two errors.** A method should calculate $y=f(x)$ and shows $\hat y$. The **forward error** is $\lVert\hat y-y\rVert$. If $\hat y=f(\hat x)$, then $\lVert\hat x-x\rVert$ is a **backward error**; the smallest one counts.
>
> **Backward stable.** A method is backward stable if for each $x$ there is an $\hat x$ with
>
> $$\hat y=f(\hat x),\qquad\lVert\hat x-x\rVert\le c\,u\,\lVert x\rVert,$$
>
> where $c$ depends on the size of the problem but not on $x$ and not on $u$.
>
> **The rule of the two parts.** Let the question be a system $A\mathbf x=\mathbf b$, and let $\kappa$ be the condition number of $A$. If $A$ and $\mathbf b$ each move by at most the part $\eta$, and $\kappa\eta<1$, then the relative forward error is at most
>
> $$\frac{2\kappa\eta}{1-\kappa\eta}.$$
>
> **Partial pivoting.** Each multiplier has size at most $1$, and with $n$ rows the numbers grow at most by the factor $2^{n-1}$. If the growth is small, the method is backward stable. The way with mirrors to $A=QR$ is backward stable for each $A$.

In this box the letters have new work: $x$ is the whole question, for example all six numbers on the two slips, $y$ is the whole answer, and $f$ is the exact way from a question to its answer. The bars measure a length, and for a plate its largest stretch. "Relative" means divided by the length of the thing itself. The hat marks what belongs to the engine. Only in the rule of the two parts $\mathbf x$ is the setting of the dials, as in the tale. The letter $\eta$ is read "eta". We take this rule on trust; it is in Chapter 7 of Higham's book. The number $\kappa$ belongs to the question, and $c$ belongs to the method.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Forward error | Dials that are $0.3$ off | To say how far we are from the truth |
| Backward error | The soup for the next table | To judge a method without knowing the truth |
| Partial pivoting | The slips the other way round | To keep the multipliers at $1$ or less |
| Growth $2^{n-1}$ | The column 1, 2, 4, 8 | To know when the promise is worth nothing |
| $\kappa$ times the change | Two rods that are almost one | To share the blame between question and method |

Anybody who computes a bridge or the path of a satellite must know both: whether the method is stable, and how much the question trembles.

## Think about it

1. The slips say $0.0001\,x+y=1$ and $x+y=4$. What does the engine answer with the first slip on top, and what with the second one on top? For which question is the second answer exactly right?
2. A solver on a computer is backward stable, and its backward error is about $10^{-15}$. The plate has $\kappa=10^8$. How many correct digits can one expect?
3. A friend says: "My answer fits both gauges to three digits, so my dials are right to three digits." What do you say to this?

::: {.answers}
**Answers.** 1. With the first on top the multiplier is $10\,000$, and on the right $4-10\,000=-9996$ becomes $-10\,000$. So $y=1$ and $x=0$ again. With the second on top the engine finds $1-0.0004=0.9996$, shows $1.00$, and has $y=1$ and $x=4-1=3$. This is exactly right if the first slip says $1.0003$ in place of $1$. 2. The forward error is about $10^8\cdot10^{-15}=10^{-7}$, so about seven digits. The question has cost the other eight. 3. The fitting gauges say that the backward error is small. The dials are right only if $\kappa$ is not large. For the two rods $(2,0)$ fits both gauges to three digits, and the dials are wrong by $0.3$.
:::

## History notes

**Doing it by hand.** In the Second World War Jim Wilkinson calculated how explosions and shells behave. He had tried formulas first and soon saw that he needed approximate numbers. He worked on a mechanical calculating machine and turned its handle himself. Later, with real computers, he developed the backward error analysis of this tale. His book *Rounding Errors in Algebraic Processes* came out in 1963.

*Source: J. J. O'Connor and E. F. Robertson, James Hardy Wilkinson, MacTutor History of Mathematics, University of St Andrews.*

**First for polynomials.** Nicholas Higham writes that Wilkinson developed and spread the backward error analysis in the 1950s and 1960s. He first used it for the zeros of polynomials. His greatest successes with it came in linear algebra.

*Source: N. J. Higham, What Is Backward Error?, nhigham.com, 25 March 2020.*

**An open question.** Large growth with partial pivoting is not only a thing for textbooks. Wright, for example, found it in plates from a practical problem. In most cases, though, the growth is modest, and to explain this is, in Higham's words, "one of the outstanding problems in numerical analysis". He says so in a short article with the paper of Wilkinson from 1961 in its list. The long account is in his book *Accuracy and Stability of Numerical Algorithms* (second edition, 2002).

*Source: N. J. Higham, What Is the Growth Factor for Gaussian Elimination?, nhigham.com, 14 July 2020.*
