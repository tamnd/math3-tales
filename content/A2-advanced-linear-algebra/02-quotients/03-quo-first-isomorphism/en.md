---
title: What the Hatch Lets Through
form: 2
quote: "I put in the small pieces first, sorted by shine. The dial said three. It says that to everybody."
by: "Oliver's entry in the coal book, Wednesday"
---

Oliver had mixed the second load of coal with a teaspoon, and the boiler did not say thank you.

It was Wednesday, and Gessolk the stoker had two heaps in the boiler gallery, one of hard coal and one of soft coal. A load is so many shovels of the one and so many of the other. It goes in through a hatch, the hatch falls shut, and behind it a dial shows one number. She had put in three shovels of hard coal and no soft coal, and the dial had stopped at 3. Oliver thought that he could do better. He took two hard and one soft, levelled each shovel with the spoon, and put them in. The dial stopped at 3. Then Alice threw in three shovels of soft coal without looking, and it stopped at 3 again.

![Figure 1. Three loads for the hatch. A dark square is a shovel of hard coal, a light circle is a shovel of soft coal.](figs/01-en.svg)

What does the machine behind the hatch know of a load, and what has it forgotten?

## What one can change without the dial

We write a load as a pair $(x,y)$, with $x$ shovels of hard coal and $y$ of soft coal. A negative number means that one takes shovels out. All loads together are the plane $V=\mathbb R^2$. The dial is a map, which we call $T$, and Alice soon had its rule:

$$T(x,y)=x+y$$

| Who | Hard $x$ | Soft $y$ | Dial $x+y$ |
|---|---:|---:|---:|
| Gessolk | 3 | 0 | 3 |
| Oliver | 2 | 1 | 3 |
| Alice | 0 | 3 | 3 |

From Gessolk's load to Oliver's one takes out a hard shovel and puts in a soft one. That is the step $(-1,1)$, and the dial does not move, because $-1+1=0$. The steps of this kind are the loads $(a,b)$ with $a+b=0$, so $b=-a$. They are the multiples of $(1,-1)$. Together they are the **kernel** of $T$, that is everything that $T$ sends to zero, and we write $K=\ker T$.

When do two loads $u$ and $v$ give the same number? $T(u)=T(v)$ means $T(u)-T(v)=0$, and because $T$ is linear, this is $T(u-v)=0$. So their difference lies in $K$. The two loads are in one coset of $K$. A coset, as on Monday, is one load and with it all loads that one gets by adding something from the kernel.

![Figure 2. The plane of all loads. The three loads with the reading 3 lie on one line, and each line is a coset of the kernel. The dark one is the kernel.](figs/02-en.svg)

The plane is ruled with the lines $x+y=c$, and the dial can tell the lines from each other and nothing else. Oliver looked at the figure for some time and then put the teaspoon away.

## A dial for lines

All loads of a line give the same number. So one can hang this number on the line itself. In this way one gets a new map, with a bar above the letter, that works on the cosets:

$$\bar T(v+K)=T(v)$$

The letter $v$ on the right is one load of the line, picked by somebody. On Tuesday we asked for each rule of this kind if another choice changes the result. Here it does not. Another load of the line is $v+k$ with $k$ in $K$, and $T(v+k)=T(v)+T(k)=T(v)+0$.

So the machine has two parts. The first is the quotient map $q$. It takes a load to its line and forgets everything in $K$. The second is $\bar T$. It takes the line to its number.

![Figure 3. The machine in two steps. First q takes the load to its line, then the line gets its number. Read the sign ↦ as "goes to".](figs/03-en.svg)

What does the second part lose? Suppose $\bar T$ gives $0$ for the line of $v$. Then $T(v)=0$, so $v$ lies in the kernel, and the line of $v$ is $K$, the zero of the quotient. A linear map that sends only the zero to zero keeps different things apart. So $\bar T$ loses nothing. It is also linear, because $T$ is linear and one adds lines by adding their loads. And each number that the dial can show belongs to some line. The set of these numbers is the **image** of $T$.

A linear map that loses nothing and reaches everything is an isomorphism. Chapter 6 of the first book called it a change of names. So we have found this:

$$V/\ker T\cong\operatorname{im}T$$

The sign $\cong$ says that there is such a change of names. The sentence is the **first isomorphism theorem**, and it holds for every linear map between any two spaces.

::: {.verse}
**The Dial**

| He mixed it with the greatest care,
| A shovel here, a spoonful there.
| The pointer went from nought to three
| And stopped where everyone could see.
|
| He changed a soft one for a hard.
| He held his breath, he stood on guard.
| The pointer stood as still as stone:
| It read the sum, and that alone.
:::

## Which dials can read a line?

There are two more dials on the wall of the boiler. One shows the heat, which is $2x+2y$. The other counts hard coal and shows $x$. Suppose somebody tells you only the line, "the loads with $x+y=3$", and no more. Which of the dials can you foretell?

| Load on the line | Heat $2x+2y$ | Hard coal $x$ |
|---|---:|---:|
| $(3,0)$ | 6 | 3 |
| $(2,1)$ | 6 | 2 |
| $(0,3)$ | 6 | 0 |
| The step $(1,-1)$ | 0 | 1 |

The heat can be read from the line. The hard coal cannot, for on one line it has different values. The last row gives the reason. The step $(1,-1)$ changes the heat by $0$ and the hard coal by $1$.

This is the general test. Let $W$ be a subspace of $V$. A linear map $S$ on $V$ gives a map on $V/W$ exactly when $S$ sends each vector of $W$ to zero. If $S(w)$ is not zero for some $w$ in $W$, then $0$ and $w$ lie in one coset and have different values. If $S$ passes the test, there is only one such map, since each line has a load and the load says what the value must be. One says that $S$ **factors through** $V/W$.

The $W$ need not be the whole kernel. Take three sorts of coal and the dial $x+y+z$, and agree only to forget steps along $(1,-1,0)$. The dial can be read from these cosets too. But the map on the cosets still sends the coset of $(0,1,-1)$ to zero, and this coset is not zero. So some forgetting is left for the second step. Only when $W$ is the whole kernel does the second step lose nothing.

## The size, once more

On Tuesday we saw that $V/W$ has the dimension of $V$ less the dimension of $W$. With $W=\ker T$ and our theorem this says, for a space $V$ of finite dimension:

$$\dim V-\dim\ker T=\dim\operatorname{im}T$$

For the coal it is $2-1=1$. You know this law from the first book, where one counted the columns with a pivot and the columns without one. Now it has another reason: the image is a copy of $V/\ker T$.

Is $V/K$ then a part of the plane? Oliver had found where it lives. Each line meets the axis of hard coal once, in $(c,0)$, so this axis has exactly one point for each line. That is true, and the axis is a copy of $V/K$. But Alice found the points $(0,c)$ on the axis of soft coal, and they serve as well.

![Figure 4. Two copies of the quotient. Each line has one point on each of the two axes. Nothing in the dial prefers one of them.](figs/04-en.svg)

A subspace that meets each coset exactly once is called a complement of $K$. There are many, and one has to choose. The quotient needs no choice, and its members are whole lines and not loads.

## Seven lamps in the steam

Can it be good to forget? In the gallery there is a row of seven lamps, with which the people at the lift send signals down. A lamp is on, $1$, or off, $0$, and one calculates as on a clock with two hours, so $1+1=0$. In the thick steam it happens now and then that one of the seven is misread. Can one find out which?

Number the lamps from 1 to 7 and write each number with three digits $0$ and $1$, for four, two and one:

| Lamp | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Digits | 001 | 010 | 011 | 100 | 101 | 110 | 111 |

A machine $S$ adds the digits of all lamps that are on, place by place, with $1+1=0$ and nothing carried. The people at the lift have agreed to send only signals with $S=000$, such as $1110000$, because $001+010+011=000$. So the signals are the kernel of $S$.

Now lamp 5 is misread, and Gessolk sees $1110100$. She adds $001+010+011+101$ and gets $101$, and this is five. The sum is the number of the misread lamp.

![Figure 5. What was sent and what was seen. The digits of the lit lamps add up to 101, which is the number of the lamp with the mistake.](figs/05-en.svg)

The reason is that $S$ is linear. What she sees is signal plus mistake. So $S$ of what she sees is $S(\text{signal})+S(\text{mistake})$, and the first part is $000$. The machine forgets the whole signal and keeps only the number of the lamp.

Our theorem counts the cases. With lamps 1, 2 and 4 alone one can make each of the $8$ sums from $000$ to $111$. So $S$ has $8$ values, and there are $8$ cosets of the signals: one for "no mistake" and one for each of the seven lamps. There are $2^7=128$ rows of lamps, and all cosets are equally large, so each has $128/8=16$ members. In particular there are $16$ signals.

If two lamps are misread, the machine still names one lamp, but it is neither of the two. The rule needs the promise that there is at most one mistake.

## The road so far

![Figure 6. From three loads to the shape of every linear machine.](figs/06-en.svg)

In the evening the steam had made everything damp, and Gessolk took down the thick curtain in front of the kettle, which hides all the pipes behind it, to have it washed. Until it was dry, she said, two thin ones would have to do.

Can one forget in two steps what one used to forget in one?

## The mathematical secret

> **Maps out of a quotient.** Let $W$ be a subspace of $V$ and $T:V\to U$ linear with $T(w)=0$ for all $w\in W$. Then there is exactly one linear map $\bar T:V/W\to U$ with $\bar T(v+W)=T(v)$ for all $v$. If $T$ is not zero on $W$, there is none.
>
> **First isomorphism theorem.** For each linear map $T:V\to U$ the map $\bar T(v+\ker T)=T(v)$ is an isomorphism $V/\ker T\cong\operatorname{im}T$.
>
> **The size.** If $V$ has finite dimension, then $\dim V=\dim\ker T+\dim\operatorname{im}T$.

Here $V$ and $U$ are vector spaces over the same field. $T:V\to U$ means that $T$ takes vectors of $V$ to vectors of $U$. The bar marks the same machine for cosets. The first two parts need no finite dimension.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\ker T$ | Changes that the dial does not notice | Know what a machine forgets |
| Loads with one reading | One line, a coset of the kernel | Describe all causes of one result |
| $\bar T$ | A number that hangs on the line | Read the result from the coset |
| Test: zero on $W$? | The dial for hard coal fails | Know which maps work on $V/W$ |
| $V/\ker T\cong\operatorname{im}T$ | Forget, then rename | Understand each linear map |
| Complement | Two axes, both a copy | Do not mistake a choice for the quotient |
| $S(\text{seen})=S(\text{mistake})$ | Seven lamps | Repair a signal without knowing it |

## Think about it

1. Gessolk sees the lamps $1001110$. Which lamp is wrong, if at most one is, and what was sent?
2. The machine $T(x,y,z)=(x+y,\,y+z)$ takes three numbers to two. What is its kernel, what do its cosets look like, and which space is $\mathbb R^3/\ker T$ a copy of?
3. Let $V$ be the space of all polynomials and $T(p)=p(2)$, the value at $2$. Both $V$ and $\ker T$ are endless. How large is $V/\ker T$?

::: {.answers}
**Answers.** 1. Lamps 1, 4, 5 and 6 are on. $001+100+101+110=110$, which is six. So lamp 6 is wrong, and $1001100$ was sent. 2. From $x+y=0$ and $y+z=0$ one gets the multiples of $(1,-1,1)$. The cosets are the lines in this direction. The machine reaches each pair $(a,b)$, for example from $(a-b,b,0)$, so $\mathbb R^3/\ker T\cong\mathbb R^2$, and $3-1=2$. 3. Two polynomials are in one coset exactly when they have the same value at $2$. Each number is such a value. So $V/\ker T\cong\mathbb R$, and the dimension is $1$.
:::

## History notes

**A lost weekend.** In 1947 Richard Hamming let the computers at Bell Labs work on a problem over the weekend. His colleagues needed the result. On Monday he found that a mistake had happened early in the calculation, and he had nothing to show. If the machine can notice a mistake, he thought, it must also be able to find where it is. And as each entry was $0$ or $1$, a wrong entry that has been found is already repaired: a wrong $0$ must be a $1$. His paper on codes that find and correct mistakes appeared in April 1950 in the *Bell System Technical Journal*. The seven lamps of this tale follow his idea.

*Source: J. J. O'Connor and E. F. Robertson, "Richard Wesley Hamming", MacTutor History of Mathematics Archive.*
