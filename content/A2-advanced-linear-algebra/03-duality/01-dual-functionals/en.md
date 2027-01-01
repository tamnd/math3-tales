---
title: The Push That Nobody Read
form: 2
quote: "Gauge 212 has shown 0 for thirty years. Either all is well in there, or gauge 212 has died. I have written down 0."
by: "Remark in the book of the meter reader"
---

At the end of the deepest hall of the Dark Works stands a wall, and on the wall hang four hundred brass gauges. They belong to all the machines of the Works, and nobody can see them all at once, because the lamp shows about three steps and the wall is as high as a church. Every evening the meter reader comes with a ladder and a book. He climbs up, looks at a dial, says a number, writes it down, and climbs to the next one. He is paid by the number, so he doesn't waste words.

In front of the wall stands a machine with two handles. Professor Abel had brought Alice and Oliver down to push it, and Oliver pushed. First he moved each handle one notch forward. Far up on his ladder the meter reader looked at gauge 19 and said "three". Then Oliver put the handles back and moved only the left one, by three notches. "Three," said the meter reader again. At last Oliver pushed the left handle two notches forward and pulled the right one back by one notch. The machine shook from top to bottom. Soot came down from the ceiling, and the professor's hat fell off and rolled under a boiler.

"Zero," said the meter reader, and he wrote: *0, nothing happened*.

Oliver looked at the hat, then at the gauge. How can a gauge miss a push that takes a professor's hat off? And what does it see, if it doesn't see that?

## Only two pushes are needed

A **push** is a pair of numbers: the notches of the left handle and the notches of the right handle, counted from the place where the handles rest. A pull back has a minus sign. A handle may also stop between two notches, so halves and thirds of a notch are allowed. So the third push was $(2,-1)$.

![Figure 1. The machine with two handles and gauge 19 above it. Both handles stand one notch forward.](figs/01-en.svg)

Alice wanted to know the rule of gauge 19, and she did not want to try all pushes, because there are too many. She tried the smallest ones. She pushed only the left handle, by one notch, and the gauge showed 1. She pushed only the right one, and it showed 2. From then on she calculated, and Oliver pushed and checked.

| Push | How it is made | Alice calculates | Gauge 19 shows |
|---|---|---:|---:|
| $(1,1)$ | left once, right once | $1+2$ | 3 |
| $(3,0)$ | left three times | $1+1+1$ | 3 |
| $(2,-1)$ | left twice, right once back | $1+1-2$ | 0 |
| $(2,2)$ | the push $(1,1)$ twice | $3+3$ | 6 |

So the push $(x,y)$ makes the gauge show $x+2y$. Alice could know this from two pushes because the gauge has two good habits. If two pushes are joined into one, it shows the sum of the two readings. If a push is made $c$ times as large, the reading is $c$ times as large. In short, the gauge is *fair to sums and to multiples*. Both habits belong to the way the gauge is built, and we take the word of the builder for it.

An instrument with these two habits is called a **linear functional**. One writes it with a Greek letter, for example $\varphi$ (say "fee"). If $v$ is a push, then $\varphi(v)$ is the number that the gauge shows for it, and the habits are $\varphi(u+v)=\varphi(u)+\varphi(v)$ and $\varphi(cv)=c\,\varphi(v)$. Our gauge can be written with its two numbers in a row, and the row meets the push as in every matrix product:

$$\varphi(x,y)=\begin{pmatrix}1&2\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=x+2y$$

With ten handles it is the same. Push each handle alone by one notch, write the ten readings in a row, and you know what the gauge says about each push.

## An arrow that isn't there

Oliver had a piece of chalk. "The numbers are 1 and 2," he said. "So gauge 19 is the push $(1,2)$." He drew an arrow on the wall and wrote *19* beside it.

Both are pairs of numbers, so it looks harmless. But a push is a thing that one can do. It moves handles. A gauge moves nothing. It waits for a push and gives a number for it. In other words, it is a function on the space of the pushes, and not one of the pushes.

The professor showed the difference with a file. He filed new notches between the old ones on the right handle, so that this handle now has half notches. The machine is the same, and so are the pushes and the gauge. Only the counting is new. The push $(1,1)$ is now written $(1,2)$, because its one old notch on the right is two half notches. And gauge 19? A half notch on the right moves its hand by 1, no longer by 2. So its row is now $(1\ \ 1)$, and for our push it shows $1\cdot1+1\cdot2=3$, as before.

![Figure 2. The same push and the same gauge, counted in whole notches and in half notches. On the right side the number of the push doubles and the number of the gauge halves.](figs/02-en.svg)

Oliver's arrow would have become $(1,4)$ like all other pushes, for its right number would double. The number of the gauge became smaller. So the arrow and the gauge do not even stay together when somebody changes the scale. Whoever writes the weight in grams and no longer in kilos has a number a thousand times larger on the list, and the price for one gram is a thousand times smaller. The bill stays the same. A basket is a push, a price list is a gauge, and nobody has ever eaten a price list.

## A gauge sees lines

How should one draw a gauge, if not as an arrow? Mark all pushes for which gauge 19 shows 3. They are $(1,1)$, $(3,0)$, $(5,-1)$ and all the others on the straight line through these three, $x+2y=3$. The pushes with the reading 2 lie on a second line, the ones with 0 on a third. All these lines are parallel, and the steps from one whole number to the next are equally wide. This stack of lines is the picture of the gauge. A push starts at $(0,0)$, on line 0. To read it, you count the lines from there to its tip, and the line on which it ends counts too. If it ends half way between line 3 and line 4, the reading is $3\frac12$. If it runs towards the other side of line 0, the count has a minus sign.

![Figure 3. Gauge 19 as a stack of lines. The pushes (1, 1) and (3, 0) end on line 3. The push (2, −1) lies along line 0 and crosses nothing.](figs/03-en.svg)

That explains the hat. The push $(2,-1)$ runs along line 0. It is a large push, but it never gets to another line, so gauge 19 has nothing to count. The gauge tells two pushes apart only when they end on different lines. For $(1,1)$ and $(3,0)$ it has the same number, and their difference is $(3,0)-(1,1)=(2,-1)$, the very push that it cannot see.

The pushes with the reading 0 have a name that you know from linear maps: they are the **kernel** of $\varphi$. Here the kernel is a line in a plane. It loses one dimension, and it can't lose more, because all that the gauge can tell is one number. The other way round, a gauge that shows something else than 0 for at least one push can show each number. The push $(1,1)$ gives 3, so $\frac13$ of it gives 1, and $\frac73$ of it gives 7. In Chapter 2 we looked along a line, and all pushes that differ only by a piece of that line cast one shadow. Here we look along the kernel. All pushes on line 3 cast one shadow, all pushes on line 4 another one, and so each shadow has its own number. One number is enough to name a shadow, and for this one says that the kernel has **codimension 1**.

::: {.verse}
**Gauge Nineteen**

| You may push with a roar, you may push with a shout,
| You may shake all the soot from the wall:
| If you push me along where my lines are laid out,
| I shall say I saw nothing at all.
|
| But step over one line with your boots in your hand,
| As quiet as snow on a hill,
| And my pointer moves one. You will now understand
| Why the hat and the soot left me still.
:::

## The wall is a space too

Behind the wall one can wire two gauges to one dial, and then the dial shows the sum of their readings. A gauge $\alpha$ that shows only the left handle, $x$, and a gauge $\beta$ that shows only the right one, $y$, become one that shows $x+y$. One can also gear a hand so that it turns twice as far. Such a new instrument has the two good habits again:

$$(\varphi+\psi)(v)=\varphi(v)+\psi(v),\qquad (c\,\varphi)(v)=c\cdot\varphi(v)$$

So gauges can be added and stretched, exactly what one asks of the things in a vector space. The zero of this space is a gauge whose hand is nailed at 0. All linear functionals on a space $V$ together form the **dual space** $V^{*}$ (say "V star"). For the machine with two handles it consists of all rows $(a\ \ b)$. Gauge 19 is $\alpha+2\beta$, one of its elements. It is a vector of $V^{*}$, and it is still no vector of $V$. "Dual" means "belonging to a pair": to each space of pushes belongs a space of gauges.

![Figure 4. Left: x has upright lines, y has level lines, and the lines of the sum x + y run through the corners. Right: twice gauge 19 has all the lines, the blue ones and the dashed ones between them, so its lines are twice as close.](figs/04-en.svg)

The right side of the picture has a small surprise. An arrow that is doubled gets longer. A gauge that is doubled gets denser: more lines, closer together, so that the same push crosses twice as many.

## What may hang on the wall

Oliver now found gauges everywhere, and he wanted to hang them all on the wall. The professor tested each one with the two habits.

| Space | Instrument | A linear functional? |
|---|---|---|
| Pushes $(x,y)$ | $x+1$ | No. It shows 1 when nobody has pushed, and a double push does not double it |
| Pushes $(x,y)$ | $xy$ | No. $(1,1)$ gives 1, and the double push $(2,2)$ gives 4 |
| Recipes, that is polynomials such as $p=1+3t+2t^2$ | the value at one place, for example $p(2)=15$ | Yes. The value of a sum is the sum of the values |
| Recipes | the area under the curve from 0 to 1 | Yes. Areas add up, below the axis with a minus sign |
| Recipes | the square of the value at 0 | No. For $2p$ it is 4, for $p$ it is 1 |
| Plates, that is square matrices | the trace, the sum on the diagonal | Yes |
| Plates with two rows or more | the determinant | No. For $2$ rows, doubling the plate makes it four times as large |

The numbers here come from a field $F$, and they may just as well be the hours of a clock with five hours, on which Chapter 1 showed that one can add, multiply and divide. A linear functional is always a linear map from $V$ to $F$. For the area under a curve and for the picture with the equal steps we take the real numbers, because a clock with five hours has neither.

You have also met gauges in disguise. Each equation of a linear system is a wish for a reading. "$x+2y=3$ and $x-y=0$" means: find the push for which gauge 19 shows 3 and another gauge shows 0. Each gauge allows one line. Where the lines cross, both are content.

![Figure 5. Two gauges, two lines, one push. Gauge 19 shows 3 on one line, the gauge x − y shows 0 on the other, and they cross at (1, 1).](figs/05-en.svg)

## The road so far

![Figure 6. From a hat that fell off to a space of gauges.](figs/06-en.svg)

The meter reader has listened to all this from his ladder. Under *0, nothing happened* he has crossed out two words. Now the book says: *0*.

::: {.verse}
**What the Zero Means**

| It isn't "nothing there to see".
| It isn't "all is well".
| It's only: "Of the kind for me
| There's nothing I can tell."
:::

One gauge is not enough to know a push. In the last picture, two were enough. But one had to look for the place where two slanting lines cross. Could one build the two gauges so cleverly that each looks for one thing only and leaves the other thing to its neighbour?

## The mathematical secret

> **Linear functional.** Let $V$ be a vector space over a field $F$. A linear functional on $V$ is a linear map $\varphi:V\to F$. This means $\varphi(u+v)=\varphi(u)+\varphi(v)$ and $\varphi(cv)=c\,\varphi(v)$ for all $u,v$ in $V$ and all $c$ in $F$.
>
> **Dual space.** The linear functionals on $V$, with $(\varphi+\psi)(v)=\varphi(v)+\psi(v)$ and $(c\varphi)(v)=c\,\varphi(v)$, form a vector space over $F$. It is called the dual space $V^{*}$.
>
> **Rows.** On $F^n$ each linear functional has the form $\varphi(x_1,\dots,x_n)=a_1x_1+\dots+a_nx_n$. The number $a_j$ is the value of $\varphi$ on $e_j$, the vector with 1 in place $j$ and 0 elsewhere.
>
> **Kernel.** If $\varphi$ is not the zero functional, it takes each value in $F$, and $V/\ker\varphi\cong F$. So its kernel has codimension 1.

Read $\varphi:V\to F$ as "phi takes a vector and gives a number". $\ker\varphi$ is the set of all $v$ with $\varphi(v)=0$. The sign $V/\ker\varphi$ is the quotient space of Chapter 2, the space of the shadows along the kernel, and $\cong$ means that two spaces are matched one to one by a linear map.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Linear functional | A gauge that is fair to sums | To take one number out of a vector |
| Row | One notch on each handle alone | To know a gauge from few tries |
| Level lines | A stack of parallel lines | To see which pushes look the same |
| Kernel | Push along line 0, and the hat falls off | To know what a gauge misses |
| Dual space | Two gauges wired to one dial | To add and stretch gauges |
| Function, not vector | Price list and basket | Not to mix up two spaces when the scale changes |

## Think about it

1. A gauge shows 5 when only the left handle is pushed by one notch, and $-1$ when only the right one is. What does it show for $(2,3)$? Find a push that it does not see.
2. Recipes $p$ of degree at most 2: which of these is a linear functional: $p(0)+p(1)$, or $p(0)\cdot p(1)$, or the highest value of $p$ between 0 and 1?
3. Two gauges have the same line 0. One of them shows 3 for the push $(1,1)$ and the other shows 12. How are they related?

::: {.answers}
**Answers.** 1. It shows $5\cdot2-1\cdot3=7$. The push $(1,5)$ gives $5-5=0$, and so does each multiple of it. 2. Only the first. The product is 1 for the recipe $p=1$ and 4 for $2p$. The highest value fails with $c=-1$: for $p=t$ it is 1, and for $-t$ it is 0 and not $-1$. 3. The second is four times the first. Subtract four times the first from the second. This new gauge shows 0 on line 0, and also for $(1,1)$, which is not on that line. Together these pushes make all pushes, so the new gauge is nailed at 0.
:::

## History notes

**Who gave it the name?** A function that eats whole functions and gives back a number needed a name early in the twentieth century. The Italian Vito Volterra spoke of "functions of lines". MacTutor writes that the French mathematician Jacques Hadamard introduced the word *functional*, and that his lectures on the calculus of variations of 1910 helped to found functional analysis. Jeff Miller's collection of first uses is more careful. Maurice Fréchet, a student of Hadamard, gave his teacher the credit in 1906. But in the paper that he names, the word stands only as an adjective, in "opération fonctionnelle". So it is not certain who used the noun first.

*Source: MacTutor History of Mathematics Archive, "Jacques Hadamard", and Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (F)", same archive.*
