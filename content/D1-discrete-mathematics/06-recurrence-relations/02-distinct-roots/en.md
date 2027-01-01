---
title: Guess a Power
form: 2
quote: "Blue, orange, it meant nothing at all. I had two buckets open, and supper was at six."
by: "The painter, asked about his choice of colours"
---

Next door to the Paving Branch lived a painter who could not bear to throw paint away. So when he had two buckets left over in the evening, he climbed over the wall and painted the paver's long stones, half of them blue and the other half orange. He did it as a favour, and he told nobody, because he was modest.

In the morning the whole trade had changed. Alice and Oliver had come to talk about paths of a hundred metres. Now they stood before three heaps: short stones, which were still grey, blue long stones and orange long stones. City Hall allowed no two paths that look alike, and a path with a blue stone does not look like a path with an orange one.

The painter looked over the wall. How many different paths of twenty metres could now be laid, thanks to him? He wanted to write the number on his cart. The question from City Hall was put under a stone, where it could wait.

## Nearly double

They did what they had learned the day before, and lifted off the last stone. If it is short, a path that is one metre shorter is left. If it is long, a path that is two metres shorter is left, and this happens in two ways, since the long stone was blue or orange. Let $a_n$ be the number of coloured paths of $n$ metres. For each length from three metres on,

$$a_n=a_{n-1}+2a_{n-2}.$$

For one metre there is one path. For two metres there are three: two short stones, a blue one, an orange one. So $a_1=1$ and $a_2=3$, and the rule goes on with $3+2\cdot1=5$.

![Figure 1. All coloured paths of one, two and three metres. The gate is on the left.](figs/01-en.svg)

Oliver climbed a little: 1, 3, 5, 11, 21, 43. He could have gone on like that up to twenty. But the painter was already mixing the colour for the cart, and next time somebody would ask for two hundred. Then Alice saw something in the row. Each number is nearly twice the number before it. It is one too many, then one too few, then again one too many.

| Metres | Paths | Twice the number before | Difference |
|---:|---:|---:|---:|
| 2 | 3 | 2 | $+1$ |
| 3 | 5 | 6 | $-1$ |
| 4 | 11 | 10 | $+1$ |
| 5 | 21 | 22 | $-1$ |
| 6 | 43 | 42 | $+1$ |

## A question that is always the same

The best known row that doubles each time is the row of the powers of 2: 2, 4, 8, 16, 32. Does this row keep the paver's rule? Oliver tried it at the first places where one can try.

$$8=4+2\cdot2,\qquad 16=8+2\cdot4,\qquad 32=16+2\cdot8$$

It does. Only its beginning is wrong, since it starts with 2 and 4 and not with 1 and 3. Then he tried the powers of 3, which are 3, 9, 27. But $9+2\cdot3$ is 15 and not 27. So the 2 is good and the 3 is not.

Must one now test the powers of 2 at every place, up to the end of the world? Look at the three lines above. Divide the first one by 2, the second one by 4 and the third one by 8. Each time the same line is left: $4=2+2$.

![Figure 2. Three places in the row of the powers of 2. After dividing, each of them asks the same question.](figs/02-en.svg)

That is the reason for guessing a power. In a row of powers one gets from each number to the next with the same factor. Take the powers of any number $r$ except 0. At place 4 the rule asks for $r^4=r^3+2r^2$, and dividing by $r^2$ leaves $r^2=r+2$. At place 5 it asks for $r^5=r^4+2r^3$. Here one divides by $r^3$, and again $r^2=r+2$ is left. At place $n$ the rule asks for $r^n=r^{n-1}+2r^{n-2}$. Divide by $r^{n-2}$, and $n$ is gone:

$$r^2=r+2.$$

If this one equation is true, the powers of $r$ keep the rule at every place, and if it is false, they fail at every place.

A number for which an equation is true is called a **root** of the equation. One root is known already, since $2^2=2+2$. To see if there are others, bring everything to one side: $r^2-r-2=0$. The left side is a product,

$$r^2-r-2=(r-2)(r+1).$$

You can test this by multiplying out: $r\cdot r+r-2r-2$. A product is 0 only if one of its factors is 0. So $r-2=0$ or $r+1=0$, and there are exactly two roots, 2 and $-1$. Indeed $(-1)^2=1$, and $-1+2=1$.

Oliver took the chalk and crossed out the $-1$. The powers of $-1$ are $-1,1,-1,1$. Somebody who orders paths of one metre would then have minus one path. He would have to bring one along and leave it there.

::: {.verse}
**Minus One Path**

| A man went out to buy a path,
|     The yard had none to show.
| "We're one below," the paver said.
|     "You'd bring us one, you know."
|
| He brought a path. They thanked him much
|     And put it by the door,
| And now the yard had none at all,
|     And that was one path more.
:::

## Two wrong rows

So there was one row that fits the rule and has a wrong beginning, and there was another one, crossed out, that fits the rule and makes no sense. Professor Abel had been sitting on the short stones. He asked what happens if one adds the two, place by place.

| Place | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Powers of 2 | 2 | 4 | 8 | 16 |
| Powers of $-1$ | $-1$ | 1 | $-1$ | 1 |
| Sum | 1 | 5 | 7 | 17 |

Oliver tested the sum, and it kept the rule: $5+2\cdot1=7$ and $7+2\cdot5=17$. That has to be so. At place 4 the first row says $16=8+2\cdot4$, and the second row says $1=-1+2\cdot1$. Add the two lines, left side to left side and right side to right side, and you get $17=7+2\cdot5$, the line for the sum. At any other place it goes the same way. And if a row is multiplied by 5 or by $\frac23$, both sides of each line are multiplied, so the row still keeps the rule.

![Figure 3. Two rows that keep the rule are added place by place. The sum keeps it too.](figs/03-en.svg)

So one may take any amount of the first row and any amount of the second. Let $b$ be the amount of the powers of 2, and $c$ the amount of the powers of $-1$. The mixture is

$$b\cdot2^n+c\cdot(-1)^n,$$

and it keeps the rule whatever $b$ and $c$ are. Now the beginning can be put right. At place 1 there should be a 1, and at place 2 a 3:

$$\begin{aligned}2b-c&=1\\4b+c&=3\end{aligned}$$

Add the two lines, and $c$ drops out: $6b=4$. So $b=\frac23$, and then $c=\frac13$. Oliver wiped the cross off the $-1$ with his sleeve. They needed it, one third of it.

$$a_n=\tfrac23\cdot2^n+\tfrac13\cdot(-1)^n=\frac{2^{n+1}+(-1)^n}3$$

But only the first two numbers were put right. Are the others right too? The row of the paths and the mixture have the same first two numbers. The rule makes the third number out of these two, so the third is the same in both. The fourth comes from the second and the third, so it is the same as well, and it goes on like that, as far as there are paths.

![Figure 4. The mixture for one to four metres. The thick line stands at two thirds of the power of 2. One third taken off (white) or put on (orange) gives the number of paths.](figs/04-en.svg)

For twenty metres they had to multiply 2 by itself until there were twenty-one of them. $2^{10}$ is 1024, so $2^{20}=1024^2=1\,048\,576$, and $2^{21}=2\,097\,152$. Add 1, since 20 is even, and divide by 3. That makes 699 051 different paths, and the painter wrote it on his cart.

## What the formula says

Now one can see why the numbers nearly double. The first part, $\frac23\cdot2^n$, doubles exactly. The second part is a third, added or taken away, and it never gets larger. So the root 2 decides how the row grows, and the root $-1$ only makes it wobble. The number of paths is always the whole number nearest to $\frac23\cdot2^n$. For ten metres that is $682{.}67$, and there are 683 paths.

![Figure 5. The number of paths, divided by the power of 2. The points lie by turns below and above two thirds, and each time the distance is halved. The scale on the left begins at 0.4 and not at 0.](figs/05-en.svg)

If the painter had left his neighbour a yard with 2 paths of one metre and 4 paths of two metres, then $b=1$ and $c=0$, and there would be no wobble at all. In general the root that is farthest from 0 decides, if its amount is not 0 and if there is only one such root. The roots 2 and $-2$ are equally far from 0, and then neither part can be forgotten.

The rule was good-natured in three ways. It is **linear**: it adds multiples of earlier numbers, and it never multiplies two of them or squares one. It is **homogeneous**: nothing else is added. And its factors, here 1 and 2, are fixed numbers, the same at each place. The table shows what happens when one of these is missing.

| Rule | What happens to the guess $r^n$ | Does the trick work? |
|---|---|---|
| $a_n=a_{n-1}+2a_{n-2}$ | One question, two roots | Yes, with two amounts |
| $a_n=2a_{n-1}+a_{n-2}-2a_{n-3}$ | One question, $r^3=2r^2+r-2$, with the roots 1, $-1$ and 2 | Yes, with three amounts |
| $a_n=a_{n-1}^2$ | The question changes with $n$ | No, and two rows cannot be mixed: $(2+3)^2=25$, but $2^2+3^2=13$ |
| $D_n=(n-1)(D_{n-1}+D_{n-2})$, the wrong envelopes | The factor $n-1$ changes with $n$ | No. Two rows can still be mixed, but no power keeps the rule |
| $T_n=2T_{n-1}+1$, the tower | The 1 is divided too, and $n$ stays in the question | Not like this |

## The road so far

![Figure 6. From two buckets to a formula.](figs/06-en.svg)

::: {.verse}
**Two Rows**

| One row was doubling all the way
|     And started much too high.
| One went from minus one to one
|     And nobody knew why.
|
| The rule was pleased with both of them,
|     It never asked for more,
| And what two rows can do alone,
|     Their sum does as before.
|
| So take two thirds, and take a third,
|     And set the first two straight:
| The rule itself will do the rest
|     At three, at four, at eight.
:::

The paver liked the new trick and tried it at once on another rule. After a while he came back with his piece of paper. He had asked for two powers, and he had got 2 and 2. What does one do if both guesses come out the same?

## The mathematical secret

> A recurrence $a_n=p\,a_{n-1}+q\,a_{n-2}$ with fixed numbers $p$ and $q$ is **linear** and **homogeneous**, and it has **order 2**, because it looks back two places. Let $q\neq0$. The powers $r^n$ of a number $r\neq0$ keep the rule exactly when
>
> $$r^2=p\,r+q.$$
>
> The expression $x^2-p\,x-q$ is called the **characteristic polynomial**, and its roots are the numbers $x$ that make it 0. If it has two different roots $r$ and $s$, then each row that keeps the rule is a mixture
>
> $$a_n=b\,r^n+c\,s^n,$$
>
> and the first two numbers of the row fix the amounts $b$ and $c$.
>
> With order $k$ and $k$ different roots it is the same, with $k$ amounts and $k$ first numbers. We take this last sentence on trust.

The sign $r^n$ is read "$r$ to the power $n$". For two roots one always finds $b$ and $c$, because in the two equations $rb+sc=a_1$ and $r^2b+s^2c=a_2$ one of them can be made to drop out. Take the second equation and subtract $s$ times the first. Then $r(r-s)\,b=a_2-s\,a_1$ is left. The roots are different and none of them is 0, so $r(r-s)$ is not 0, and one can divide by it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Guess a power | The same question at each place | One equation instead of endlessly many |
| Keep the odd root | The $-1$ that was crossed out | One root alone does not hit the beginning |
| Mix two rows | Two lines of sums, added | New rows that keep the rule |
| Two amounts | $\frac23$ and $\frac13$ | To hit the first two numbers |
| The larger root decides | Nearly double, and a wobble | To see how fast a row grows |

## Think about it

1. A row starts with $a_1=1$, $a_2=5$ and has the rule $a_n=5a_{n-1}-6a_{n-2}$. Find its formula and test it at the third place.
2. Two rows keep the rule $a_n=a_{n-1}+2a_{n-2}$. All that you know is that they agree at the places 5 and 6. Do they also agree at place 1?
3. Start with 1, 1 and use the rule $a_n=a_{n-1}-a_{n-2}$. Write down ten numbers. Why does no ordinary number $r$ fit here?

::: {.answers}
**Answers.** 1. The equation is $r^2=5r-6$, so $(r-2)(r-3)=0$. From $2b+3c=1$ and $4b+9c=5$ one gets $c=1$ and $b=-1$, so $a_n=3^n-2^n$. The third number is $27-8=19$, and the rule says $5\cdot5-6\cdot1=19$. 2. Yes. The rule can also be read backwards: $a_{n-2}=\frac12(a_n-a_{n-1})$. So the places 5 and 6 fix place 4, then 3, then 2, then 1. 3. The row is $1,1,0,-1,-1,0,1,1,0,-1$, and it runs in a circle of six. The equation would be $r^2-r+1=0$. But $r^2-r+1=(r-\frac12)^2+\frac34$ is never less than $\frac34$. There is a larger world of numbers, the complex numbers, in which a square can be negative. There the equation has two roots, and the trick works again.
:::

## History notes

**Over the border.** The numbers 1, 3, 5, 11, 21, 43 bear the name of Ernst Jacobsthal. He taught in Berlin, and in 1934 the government of Hitler took this right from him. In 1939 he set out to join his brother in England. On the way he stopped in Trondheim to visit a friend, the war broke out, and he stayed. In 1942 Norway too was no longer safe for him. A message came from a professor who had long been held in a camp: "Even if they have to creep on their bellies across the border, they have to get away." None of them could ski. They waited in the mountains for some weeks and then crossed into Sweden.

*Source: J. J. O'Connor and E. F. Robertson, "Ernst Jacobsthal", MacTutor History of Mathematics.*

**The same row on a floor.** Take a floor two metres wide, and tiles of two kinds: dominoes of one metre by two, and squares of two metres by two. The end of the floor is closed by one domino that stands across, or by two dominoes that lie along the floor, or by one square. That is one way to get one metre further and two ways to get two metres further. So the numbers of the floors of 1, 2, 3 and 4 metres are again 1, 3, 5 and 11.

*Source: The On-Line Encyclopedia of Integer Sequences, A001045.*
