---
title: The Lift Goes Up
form: 2
quote: "Every sentence is true until the lift stops."
by: "Professor Abel, behind his newspaper"
---

Oliver had packed one sentence. More would not fit into his pocket, he said, since the dice were in there already. While Gilmirk was setting the lever to UP, he took out the card and read it to the others once more: *A machine that forgets nothing reaches everything.*

It was the best thing that he had found in the Dark Works, the halls deep under the valley. To **forget** means that two different pushes give the same answer. What a machine **reaches** is all that can come out of it. And his machines take $n$ numbers and give $n$ numbers back. The sentence has two halves: the machine *forgets nothing*, and it *reaches everything*. For his machines each half brings the other one with it. The reason is a count from Chapter 2. The directions that the machine forgets and the directions that come out are together $n$. If it forgets $0$, then $n$ come out, and there are no more. If $n$ come out, it has forgotten $0$.

Gilmirk, who rings the bell for the lift, had nothing against it. He gave them a jar of soup to take along, mostly onions, and rang. The cage shook and rose. On the way down crates had stood at its back wall. Now the crates were gone, and one saw that the shaft had doors on that side too. Beside each of them was a name, and a letter with a number.

![Figure 1. The shaft of the lift, seen from the side. The three doors in this tale are marked with a letter and a number.](figs/01-en.svg)

Would the card be good for anything behind those doors? Alice wished to see it at work first. She took the clock with five hours from Chapter 1, on which $4$ and $3$ make $2$, and doubled each hour.

| Hour | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Doubled | 0 | 2 | 4 | 1 | 3 |

Five different hours come out, so nothing is forgotten. And all five are there. The card was right. On this clock even $1$ has a half, the $3$. Then the lift stopped.

## No halves

The door bore the name *Arrow Workshops without Division*, and below it stood A6. Arrows were for sale there, with whole numbers only. Nobody was allowed to cut one into halves.

Oliver tried the doubling again. Here $0,1,2,3$ become $0,2,4,6$. Two different numbers stay different, so the machine forgets nothing. Then he waited for the $1$. It did not come. It cannot come, for the half that would give it is not sold here.

![Figure 2. Doubling on the clock with five hours, and doubling with whole numbers. On the clock each hour is hit, below it each second number is left out.](figs/02-en.svg)

With two dials it was no better. Alice took the plate that turns $(a,b)$ into $(2a+b,\,a+2b)$. Its two dials together show $3a+3b$, so their sum can always be divided by $3$. The pair $(1,0)$ has the sum $1$, and it never comes out. Another plate turns $(a,b)$ into $(2a+b,\,a+b)$, and this one reaches every pair: $(x,y)$ comes from $(x-y,\,2y-x)$.

| Plate | Determinant | It forgets | It reaches |
|---|---:|---|---|
| $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | 3 | nothing | each third pair |
| $\begin{pmatrix}2&1\\1&1\end{pmatrix}$ | 1 | nothing | all pairs |
| $\begin{pmatrix}2&1\\4&2\end{pmatrix}$ | 0 | $(1,-2)$ | only pairs $(x,2x)$ |

![Figure 3. What the first plate reaches: each third pair of whole numbers. Both directions are there, and still most pairs are missing.](figs/03-en.svg)

The second column says where the trouble sits. To run a plate backwards, one multiplies and subtracts whole numbers, and at the end one divides by the determinant. Behind this door one may divide only by $1$ and $-1$. So each half of the sentence now has its own condition. Nothing is forgotten if the determinant is not $0$. Everything is reached if it is $1$ or $-1$.

And what about the count? It is still right, but it counts directions. The doubling machine has one direction, and $2,4,6$ lie in it, so by the count nothing is missing. Where one may divide, one arrow of a direction brings all the others, because it can be stretched by each factor. Here only whole factors are sold. From the $2$ one gets $4$ and $6$, and the $1$ and the $3$ in the same direction are left out.

## No beats

At the next door one heard the machine before one read the name: *The Mill That Runs by Itself*, N4. It had no button. Downstairs a machine makes a beat, and then it waits. This one ran all the time. Its plate said how fast each dial moves at this moment.

In front of the mill stood a barrel with $1$ litre of water and a tap. The more water there is, the faster it runs: with $x$ litres in the barrel, $x$ litres flow out per minute. So the barrel is a mill with one dial, and its plate is the single number $-1$. In a works with beats this would be quickly done. In one beat of a minute, $1-1=0$ litres are left. The barrel is empty, and nobody can say any more how much was in it. Two beats of half a minute each take away half of what is there, so $\frac14$ litre is left.

| Beats in one minute | 1 | 2 | 4 | 10 | 100 |
|---|---:|---:|---:|---:|---:|
| Litres left | 0 | 0.250 | 0.316 | 0.349 | 0.366 |

![Figure 4. The barrel during one minute, with one beat (dashed), with two and four beats, and with the tap that runs without beats.](figs/04-en.svg)

The smaller the beats, the nearer one comes to $e^{-1}$, about $0.368$. This is what is left with a tap that runs all the time. After $t$ minutes, $x$ litres have become $e^{-t}x$. This is never $0$, and if one multiplies by $e^t$, one knows what was there. The tap forgets nothing.

Is it so with every plate? Oliver looked for the most forgetful one that he knew, a stair of two steps: $A$ turns $(x,y)$ into $(y,0)$. Downstairs it has forgotten everything after two beats. In the mill it says: the first dial moves with the speed $y$, and the second one stands still. After $t$ minutes the dials show $(x+ty,\,y)$. Whoever wants to go back takes away $ty$ again. Nothing is lost.

One writes $e^{tA}$ for what the mill with the plate $A$ does in $t$ minutes. It is the series of the number $e$, with plates in it, $I+tA+\frac12t^2A^2+\cdots$. For Oliver's plate it ends after $tA$, because $A^2=0$. The mill can always be run backwards, and $e^{-tA}$ does it. That this holds for each plate we take on trust until N4. So behind this door nothing is ever forgotten, and by the count everything is reached. Oliver stroked his card flat again.

::: {.verse}
**Three Doors**

| Behind one door you cannot halve,
|     So doubling misses one.
| Behind the next a mill runs on,
|     And back again can run.
|
| Behind the third the row of dials
|     Goes on without a last.
| One half is true, the other not:
|     Do not believe too fast.
:::

## No end

The third door was wet at the bottom. *The Ocean of Functions*, it said, N7, and each fish in it is a whole curve. A curve has a value at each place, so it is a push for endlessly many dials. They did not go in far. At the shore there is a shallow place, where the dials stand one beside the other in a row. The row begins at the door and does not end.

The machine there is quickly told. Each dial hands its number to the next one on the right, and the first one shows $0$:

$$(x_1,x_2,x_3,\dots)\mapsto(0,x_1,x_2,\dots).$$

Nothing is forgotten, for one can still read all numbers, one place farther on. And the push $(1,0,0,\dots)$ never comes out. Oliver let the machine run the other way, so that each dial hands its number to the left. Now everything comes out that one could wish for. But $x_1$ is gone.

![Figure 5. The endless row. To the right nothing is forgotten, and the first dial can only show 0. To the left everything is reached, and the first number falls out.](figs/05-en.svg)

So the two halves of the sentence no longer have anything to do with each other. Where does the reason fail this time? One may divide here as much as one likes. But the count was: $n$ less what is forgotten is what comes out. An endless row less one dial is an endless row, and from this nobody can conclude that the one is missing. Downstairs a machine that keeps all lengths can always be run backwards, because it forgets nothing. The shift to the right keeps the length too, $(3,4,0,0,\dots)$ and $(0,3,4,0,\dots)$ both have the length $5$, and still it misses a dial.

## The back of the card

In the lift it was quiet for a while. Oliver said that he would throw the card away. Alice took it out of his hand, turned it over, and wrote on the back: *If one may divide, and if the dials have an end.*

These are the two places where the reason leans on something. At the first door the first support was missing, at the third door the second one. In the mill both were there. With both the front of the card is always true. If one is missing, it can be wrong, and one has to look again.

One more thing belongs in the luggage: choose the axes so that the machine becomes simple. The plate of the first door, with the rows $2,1$ and $1,2$, multiplies the arrow $(1,1)$ by $3$ and the arrow $(1,-1)$ by $1$. In the mill these two axes are a gift. Each runs by itself, one with $e^{3t}$ and the other with $e^t$. In the Arrow Workshops they are of no use, because

$$(1,0)=\tfrac12(1,1)+\tfrac12(1,-1),$$

and halves are not sold there.

![Figure 6. The axes (1, 1) and (1, −1). With whole numbers they reach only the full dots. The pair (1, 0) would need halves.](figs/06-en.svg)

The lift passed the other doors without stopping. Alice wrote down four of them.

| Door | Volume | What goes on there |
|---|---|---|
| N12 | Spectral Theory | Endless machines, some without any eigenvector |
| G3 | Curves and Surfaces | The forms of Chapter 10 measure a hill |
| P2 | Statistics | Shadows of data |
| C3 | Numerical Linear Algebra | The engine with few digits, this time with the proofs |

Then the grating opened. Upstairs it was so bright that one could see much farther than three steps, and for a moment nobody knew where to look. Professor Abel bought a new newspaper. Oliver put the card into his pocket, with the back to the front.

Far below somebody knocked on a machine, once, and waited.

## The road so far

![Figure 7. The way of the tale. Three doors, and what is different behind each.](figs/07-en.svg)

One sentence went up with the lift. Where one cannot divide, it can be wrong, and with whole numbers each half has its own condition. Where a machine runs without beats, it holds, because nothing is ever forgotten there. Where the dials have no end, each half can be true without the other. One could see this in advance from the reason: it needs division, and it needs a last dial.

::: {.verse}
**What One Takes Upstairs**

| We leave the lamps, we leave the stairs,
| The engine nobody repairs,
| The knocks, the steam, the echoing hall,
| The gauges on their patient wall.
|
| We take one card, and that is light.
| The front says what we know is right.
| The back says, in a smaller hand,
| What must be there to let it stand.
:::

## The mathematical secret

> **Finite dimension over a field.** Let $V$ be a space of finite dimension over a field and $T:V\to V$ linear. Then $T$ forgets nothing (only $0$ goes to $0$) exactly if $T$ reaches all of $V$.
>
> **Whole numbers.** Let $A$ be an $n\times n$ matrix with whole numbers, used on the lists of $n$ whole numbers. It forgets nothing exactly if $\det A\ne0$. It reaches everything exactly if $\det A=1$ or $\det A=-1$.
>
> **Without beats.** Let $A$ be an $n\times n$ matrix with real or complex entries. The solution of $\mathbf x'=A\mathbf x$ with the start $\mathbf x_0$ is $\mathbf x(t)=e^{tA}\mathbf x_0$, where
>
> $$e^{tA}=I+tA+\frac{t^2}{2!}A^2+\frac{t^3}{3!}A^3+\cdots$$
>
> For each $t$ this matrix has the inverse $e^{-tA}$.
>
> **Without end.** On the space of all endless lists, the shift to the right forgets nothing and does not reach everything. The shift to the left reaches everything and forgets something.

The sign $T:V\to V$ says that $T$ takes arrows of $V$ and gives arrows of $V$. In the second statement one direction is easy to see. If $A$ reaches everything, it reaches the columns of $I$, so there is a matrix $B$ with whole numbers and $AB=I$. Then $\det A\cdot\det B=1$, and two whole numbers with the product $1$ are both $1$ or both $-1$. The prime in $\mathbf x'$ means the speed of each entry.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two conditions behind the sentence | The back of the card | To know when one may use it |
| $\det A=\pm1$ | Each third pair, or all pairs | To run a plate backwards without fractions |
| $e^{tA}$ | The barrel with the tap | To describe what changes all the time |
| The shift | A row of dials without end | The first test for a claim about endless spaces |
| A good basis | The axes $(1,1)$ and $(1,-1)$ | To make a machine simple, if the door allows it |

Whoever learns something new can ask the same with each sentence: what did the reason need, and is it there?

## Think about it

1. On the clock with six hours one cannot always divide. Double each hour there, and then multiply each hour by $5$. What is forgotten, and what is reached? Is the card right on this clock?
2. In the Arrow Workshops hang the plates $\begin{pmatrix}3&1\\2&1\end{pmatrix}$ and $\begin{pmatrix}3&1\\1&1\end{pmatrix}$. Which one reaches $(1,0)$?
3. Take all polynomials in $x$. One machine multiplies by $x$, the other one takes the derivative. What does each forget, and what does it miss?

::: {.answers}
**Answers.** 1. Doubling gives $0,2,4,0,2,4$. It forgets the $3$ and misses the odd hours. Times $5$ gives $0,5,4,3,2,1$, so nothing is forgotten and all is reached. The card is right here, but for another reason: if six hours give six different answers, they fill all six places. 2. The first has the determinant $1$ and reaches it, with $(1,-2)$. The second has the determinant $2$. From $3a+b=1$ and $a+b=0$ follows $a=\frac12$, so it misses $(1,0)$. 3. Multiplying by $x$ forgets nothing and misses all polynomials with a constant term, for example $1$. The derivative forgets the constants and reaches everything. The space of all polynomials has no finite basis, so the card promises nothing here.
:::

## History notes

**A woman asks what the reason needs.** In 1921 Emmy Noether published a paper on ideal theory in rings. A ring is a set of numbers, or of things like numbers, in which one can add, subtract and multiply, and dividing is not promised. One theorem in it cuts an ideal, a certain part of a ring, into simpler ones. The world chess champion Emanuel Lasker had proved this before for polynomials. She proved it for each commutative ring in which a growing chain of ideals must come to an end. Until 1919 she had no post in Göttingen. A course of hers in the winter of 1916 was announced under the name of Hilbert, "with the assistance of Dr E Noether".

*Source: J. J. O'Connor and E. F. Robertson, Emmy Amalie Noether, MacTutor History of Mathematics, University of St Andrews.*

**Endlessly many dials.** David Hilbert worked on integral equations around 1909. Irving Kaplansky writes that this led directly to functional analysis, the field in which one studies whole collections of functions together. The endless space of the third door, if one keeps only the lists that have a length, bears Hilbert's name.

*Source: J. J. O'Connor and E. F. Robertson, David Hilbert, MacTutor History of Mathematics, University of St Andrews.*
