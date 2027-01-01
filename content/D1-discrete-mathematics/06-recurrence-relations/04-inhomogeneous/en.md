---
title: One Extra Stone Each Day
form: 2
quote: "One can never have too many stones. I have said so in every yard where I was foreman. There were eleven."
by: "The foreman"
---

City Hall had found the paver's bookkeeping weak and sent him a foreman. The foreman was a careful man. He wore a belt and braces, he carried two umbrellas in case one was already open, and he had one rule for the yard. Each morning as many stones had to be delivered as were already lying there, so that the pile doubled. And then one more stone, to be on the safe side. After all, one might break.

On the first day a single stone lay in the yard. The paver found that quite enough. On the second day there were three, on the third seven, on the fourth fifteen. The gate was still easy to open.

There was room for a thousand stones. The paver did not say much, but in the evening he asked Alice and Oliver on which day he would no longer get into his own yard.

![Figure 1. The pile on the first four days. The pale stone of day 1 was there from the beginning. The dark stones are the pile of the day before, the light ones are delivered, and the orange one is for safety.](figs/01-en.svg)

## The one that will not go away

If $a_n$ is the number of stones on day $n$, the foreman's rule is

$$a_n=2a_{n-1}+1,\qquad a_1=1.$$

Alice knew the row. 1, 3, 7, 15, 31 are the moves of the tower, and there they had found a trick: with 1 added, the number doubles each time. But why just 1? And what would they do if the foreman got more careful still and ordered something else for safety?

Oliver preferred the trick of the painted stones. He guessed a power, $r^n=2r^{n-1}+1$, and divided. The $n$ dropped out of the first two pieces, as it should, but the 1 became a fraction that was different at each place. So he left the 1 out for a moment. Then the rule is $a_n=2a_{n-1}$, and the powers of 2 keep it: 2, 4, 8. But for the real rule 4 should have been $2\cdot2+1$, which is 5.

It was the 1 that spoiled the guess. So they looked for a row that can live with this 1.

## The yard that owes a stone

If the rule adds the same number each day, perhaps there is a row that is the same number each day. That is a modest guess. A pile of $c$ stones that never changes would have to fulfil

$$c=2c+1.$$

Oliver solved it and got $c=-1$. He put down the chalk. After the affair with the minus one path he did not cross out anything any more, he only sighed.

Think of a yard that owes one stone to the neighbour. In the morning its debt is doubled, so it owes two. Then the stone for safety arrives and is passed on at once, and it owes one. The next day the same happens again. It is the only yard in which the foreman can order as long as he likes and nothing changes.

![Figure 2. A yard that owes one stone. Doubling makes two debts, and the extra stone pays one of them.](figs/02-en.svg)

::: {.verse}
**The Yard That Owes a Stone**

| My yard has neither stone nor sand,
|     One stone is what is due.
| The foreman doubles what I have,
|     And so the debt is two.
|
| But then the extra stone arrives,
|     And half of it is paid.
| Tomorrow he will come again.
|     I sit here in the shade.
:::

## What two yards have in common

One row that keeps the rule was found, but it was not the one from the paver's yard. How does one get from the debt to the stones?

By chance the foreman ran a second yard across the river, with the same rule. There were four stones on the first day there. Alice wrote both rows one under the other and took the upper one from the lower.

| Day | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| The paver's yard | 1 | 3 | 7 | 15 | 31 |
| Across the river | 4 | 9 | 19 | 39 | 79 |
| Difference | 3 | 6 | 12 | 24 | 48 |

The difference doubles, and nothing else is added. For on the second day $9=2\cdot4+1$ and $3=2\cdot1+1$. Take the second line from the first: $6=2\cdot3$. The extra stone is in both lines, and so it drops out. It is like that on each day, and also with any other two yards under the same foreman.

![Figure 3. Both yards on the first four days. The orange part is the difference. It doubles each day, and there is no extra stone in it.](figs/03-en.svg)

So also with the yard that owes a stone. Compare the paver's yard with it. The difference $a_n-(-1)$ is a row of the plain rule, in which nothing extra is added. (In 6.2 this was called homogeneous.) These rows are known: they are $b\cdot2^n$. Therefore

$$a_n=b\cdot2^n-1.$$

This holds for every rule of this kind. Take one row that keeps the full rule, no matter which. Add to it each row of the plain rule in turn, and you have all rows of the full rule. The amount $b$ comes from the first day. With 1 stone it must be that $2b-1=1$, so $b=1$. Across the river it must be that $2b-1=4$, so $b=\frac52$.

$$2^n-1\qquad\text{and}\qquad\tfrac52\cdot2^n-1=5\cdot2^{n-1}-1$$

That is where the 1 of the tower came from. It was the debt of a yard that never changes.

Oliver had done it in another order. He had first taken the powers of 2 in such a way that they begin with 1, namely $2^{n-1}$, and then put the $-1$ behind them. That makes 0, 1, 3, and the yard is empty on the first day. The amount must be chosen at the end, when the whole row is there.

And the gate? On day 9 there are $512-1=511$ stones, and on day 10 there are 1023. On the tenth morning the paver would have to climb over the wall. Across the river it happens a day earlier.

![Figure 4. The two yards from day 6 to day 10. The dashed line is the room for a thousand stones. On day 10 the paver's yard is 23 stones above it. Across the river there are 2559 that day, too many for the paper.](figs/04-en.svg)

## More careful still

The foreman was not worried about the gate, but about the single stone for safety. The longer one works, the more can break. For the next month, which was to begin again with one stone, he wanted $n$ extra stones on day $n$, two on the second day, three on the third:

$$a_n=2a_{n-1}+n.$$

That makes 1, 4, 11, 26. No fixed number can be a solution now. The extra lies on a straight line, 2, 3, 4, and so Alice guessed a straight line, $c\,n+d$. For the day before, the guess says $c(n-1)+d$. Put both into the rule:

$$\begin{aligned}c\,n+d&=2\bigl(c(n-1)+d\bigr)+n\\&=2c\,n-2c+2d+n\\&=(2c+1)\,n+(2d-2c)\end{aligned}$$

The two sides must be equal on every day. From one day to the next the left side grows by $c$, and the last line grows by $2c+1$. If they are to stay equal, they must grow by the same amount. So $c=2c+1$, which gives $c=-1$ again. Then the rest must be equal too: $d=2d-2c$, so $d=2c=-2$. The line is $-n-2$, that is $-3,-4,-5$, and the test says $2\cdot(-3)+2=-4$. With the first day, $2b-3=1$ and $b=2$, the whole row is

$$a_n=2^{n+1}-n-2.$$

So one guesses the shape of the extra: a fixed number for a fixed number, a line for a line. For the extra $3^n$ one guesses $c\cdot3^n$. This works as long as the plain rule does not have that shape already.

## When the shape is taken

With the chalk lines in the yard they had the rule $L_n=L_{n-1}+n$. There too the extra is a line, and Oliver guessed $c\,n+d$ once more:

$$c\,n+d=c(n-1)+d+n.$$

Take $c\,n+d$ away on both sides. Then $0=-c+n$ is left, or $c=n$. But $c$ was to be one fixed number, and $n$ is another number at each place. The guess fails, and the $d$ is gone altogether. That has a reason. The plain rule $L_n=L_{n-1}$ is kept by each fixed number, so $d$ cannot make up for any extra. The shape of the fixed numbers is taken.

They had met this before, with the two keys, and there an $n$ had helped. So Oliver multiplied his guess by $n$ and tried $c\,n^2+d\,n$. Now no piece stands still. From place $n-1$ to place $n$ the piece $d\,n$ grows by $d$. The piece $c\,n^2$ grows by $c\,(2n-1)$, since $n^2-(n-1)^2=2n-1$. Together this must be the extra $n$:

$$\begin{aligned}c\,(2n-1)+d&=n\\2c\,n+(d-c)&=n\end{aligned}$$

So $2c=1$ and $d-c=0$, and both numbers are $\frac12$. The row $\frac12n^2+\frac12n$ fits. The plain rows are the fixed numbers, and $L_0=1$ says that a 1 has to be added:

$$L_n=1+\frac{n(n+1)}2.$$

Figure 5 shows the same without a guess. The yard is one piece at the start, and the lines add 1, 2, 3 and 4 pieces. That sum is one stair, and it is half of a rectangle with 20 squares. So four lines make $1+10=11$ pieces.

![Figure 5. The numbers 1 to 4 as a stair, twice. Two stairs make a rectangle of 4 times 5, so one stair is half of it.](figs/05-en.svg)

It is the same with powers. In the tale of the two keys, 6.3, the rule for the stones was $s_n=2s_{n-1}+2^{n-2}$. Guess $c\cdot2^n$ and divide by $2^{n-2}$, and you get $4c=4c+1$, which is true for no number. The powers of 2 keep the plain rule, so this shape is taken as well. Guess $c\,n\,2^n$ and divide, and you get

$$4c\,n=4c\,(n-1)+1.$$

So $4c=1$, and $c=\frac14$ fits. This is the quarter from 6.3.

| Rule | First guess | Is the shape taken? | A row that fits |
|---|---|---|---|
| $a_n=2a_{n-1}+1$ | $c$ | no | $-1$ |
| $a_n=2a_{n-1}+n$ | $c\,n+d$ | no | $-n-2$ |
| $a_n=2a_{n-1}+3^n$ | $c\cdot3^n$ | no | $3\cdot3^n$ |
| $L_n=L_{n-1}+n$, the lines of 6.1 | $c\,n+d$ | yes, by the fixed numbers | $\frac12n^2+\frac12n$ |
| $s_n=2s_{n-1}+2^{n-2}$, the stones of 6.3 | $c\cdot2^n$ | yes, by the powers of 2 | $\frac14\,n\,2^n$ |

## The road so far

![Figure 6. From one careful stone to any extra.](figs/06-en.svg)

::: {.verse}
**In This Order**

| First find one row that keeps the rule:
|     The extra shows its shape.
| And if that shape is taken, then
|     An $n$ is your escape.
|
| Then add the plain rows. Their amount
|     Is not decided yet.
| The starting day comes last of all,
|     And then the amount is set.
:::

On the ninth evening the paver nailed the gate shut from inside, with the foreman outside, and there was peace. Under a stone he found the old letter from City Hall. It still asked about his plain paths, the ones without colours, without a foreman and without anything extra. That should be the easiest of all. But Oliver had already tried it, and among the whole numbers he had found no root. What does the trick do then?

## The mathematical secret

> A recurrence with an extra piece $f(n)$, such as $a_n=p\,a_{n-1}+q\,a_{n-2}+f(n)$, is called **inhomogeneous**. Without $f(n)$ it is the homogeneous rule that belongs to it.
>
> The difference of two rows that keep the full rule keeps the homogeneous one. Therefore
>
> $$\text{all rows}=\text{one row that fits}+\text{all homogeneous rows}.$$
>
> The one row is called a **particular solution**. Guess it in the shape of the extra: a fixed number, a line, a power. If a row of this shape already keeps the homogeneous rule, multiply the guess by $n$. The first numbers of the row come last.

The sign $f(n)$ means "the extra at place $n$", and it need not be a product of $f$ and $n$. If the shape belongs to a double root of the homogeneous rule, one must multiply by $n$ twice. We take that on trust.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A row that does not move | The yard that owes a stone | One solution for a fixed extra |
| The difference of two rows | Two yards, one foreman | The extra drops out |
| One row plus the plain rows | A debt, and piles that double | All solutions at once |
| The shape of the extra | A line for a line | To guess with a plan |
| The start comes last | A yard that is empty on day one | To hit the right beginning |

## Think about it

1. Find the formula for $a_n=3a_{n-1}+2$ with $a_1=1$.
2. Find the formula for $a_n=3a_{n-1}+2^n$ with $a_1=2$. Which guess fits the extra?
3. A foreman orders exactly one stone each day and doubles nothing: $a_n=a_{n-1}+1$. Is there a yard here in which nothing ever changes? What do you guess instead?

::: {.answers}
**Answers.** 1. From $c=3c+2$ comes $c=-1$. So $a_n=3^nb-1$, and $3b-1=1$ gives $b=\frac23$. The formula is $a_n=2\cdot3^{n-1}-1$, which is 1, 5, 17. 2. The extra is a power of 2, and 2 is not a root of the homogeneous rule, so guess $c\cdot2^n$. Divide $c\cdot2^n=3c\cdot2^{n-1}+2^n$ by $2^{n-1}$: $2c=3c+2$, so $c=-2$. The first number gives $3b-4=2$, $b=2$, and $a_n=2\cdot3^n-2^{n+1}$, which is 2, 10, 38. 3. No, because $c=c+1$ is true for no number: one stone more each day is always a change. The fixed numbers keep the homogeneous rule $a_n=a_{n-1}$, so the shape is taken. The guess $c\,n$ works with $c=1$, and all rows are $n+d$.
:::

## History notes

**Twelve times.** Fold a sheet of paper, and the number of layers doubles each time. It was often said that nobody could fold a piece of paper more than eight times. The American schoolgirl Britney Gallivan did not believe it. She worked out how much length each new fold uses up, because the paper has to go round all the layers that are already there. In December 2001 she had a formula for it. First she folded thin gold foil twelve times, and in January 2002 a long piece of paper, also twelve times. After twelve folds there are 4096 layers. Her formula says that a strip which is folded $n$ times in one direction needs a length of at least $\frac{\pi d}6\,(2^n+4)(2^n-1)$, where $d$ is the thickness of the paper. Multiply the brackets out, and you find $4^n+3\cdot2^n-4$: two powers in fixed amounts, and a fixed number.

*Source: E. W. Weisstein, "Folding", MathWorld.*
