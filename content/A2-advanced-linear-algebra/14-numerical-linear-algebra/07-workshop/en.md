---
title: The Signaller's Bench
form: 2
quote: "Please leave the engine as wrong as you found it."
by: "Note on the counting engine, in Gilmirk's hand"
---

Since the lift went up, there has been a free chair in the signal cabin. Gilmirk has cleared the bench. On it stand the counting engine, a roll of baking paper, two cups of beans and a die that somebody forgot. He himself drinks tea and does not help. If a thing goes wrong, he says, one begins again.

## The laboratory

### 1. Who goes onto the lift first?

Six loads stand before the shaft: a wheel of $1170$ kilograms, two boxes of $14$ and three of $4$. The lift carries $1200$. The engine adds one load after the other, and after each sum it keeps three digits: below $1000$ that is every whole number, from $1000$ on only the tens, and a five goes up. You choose the order.

::: {.play #load-order}
![](figs/01-en.svg)

**Will the engine let this load go up? And what does the order change?** Guess first. Then load the lift in several ways, and write down each time what stands in the window at the end.

On paper: write the six weights on six slips of paper, mix them, and lay them in a row. Add one after the other. As soon as the sum is $1000$ or more, round it to the nearest ten, and go on with the rounded number. For the order $14,\,1170,\,4,\,4,\,14,\,4$ the window shows $14$, $1180$, $1180$, $1180$, $1190$, $1190$. Try at least four orders, with the wheel in different places.
:::

What decides about the last number? There are $60$ different orders, and nobody has to try them all. The answer is under the puzzles.

### 2. Two turns with baking paper

In the tale of the bell, a plate was taken apart into a turn $Q$ and a triangle $R$ and put together the other way round. This can be done by hand. You need squared paper, baking paper, a pin and a pencil. Take the plate

$$A=\begin{pmatrix}3&1\\4&3\end{pmatrix}.$$

Draw two axes on the squared paper, with $1$ centimetre for each unit. Lay the baking paper over it, put the pin through the middle, and mark the two columns on it as dots, $(3,4)$ and $(1,3)$. Now turn the baking paper with the clock until the first dot lies on the axis to the right. Read off where the two dots lie.

![Figure 1. The first turn. The dot (3, 4) goes to (5, 0), and it takes the dot (1, 3) along to (3, 1).](figs/02-en.svg)

They lie at $(5,0)$ and $(3,1)$. Written as columns, this is the triangle $R$, with the rows $(5,3)$ and $(0,1)$. In the second product $RQ$ the turn stands on the right. There it meets the rows of $R$, for one multiplies row by column. So for the second turn take a new piece of baking paper, and mark the two *rows* on it, $(5,3)$ and $(0,1)$. Turn by the same angle as before, again with the clock. The dots now lie at about $(5.4,\,-2.2)$ and $(0.8,\,0.6)$, and these are the rows of the new plate $RQ$.

![Figure 2. The second turn, by the same angle. What were the rows of the triangle become the rows of the new plate.](figs/03-en.svg)

So one round of the QR algorithm is two equal turns, one for the columns and one for the rows. The corner below on the left was $4$, and now it is $0.8$. If you go on with the new plate, you soon need a good pencil:

| Round | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Corner | 4 | 0.8 | 0.134 | 0.026 | 0.005 |

On the diagonal, $5.4$ and $0.6$ go towards the eigenvalues $5$ and $1$. In the long run each round makes the corner about five times smaller, because $\frac15$ is the ratio of the two.

### 3. Two cups that cover for each other

You need white and brown beans, a bowl and a die. If you have no cups, lay the portions in two rows on the table. Two cups hold beans in small portions, and the rule says that each portion has two white beans and one brown one. But somebody has made a mistake. In the first cup each portion has *three* white beans and one brown one, in the second cup *one* white and one brown.

Whoever takes one portion from each cup has $4$ white beans and $2$ brown ones, and the rule seems to hold. The two faults cancel. So let the die say how many portions you take. Throw it once for each cup, put the portions into the bowl, count the white beans, and take away twice the number of brown ones. If $0$ is left, you have been deceived.

![Figure 3. Two cups with opposite faults. One portion from each, and nobody notices anything.](figs/04-en.svg)

With a $4$ and a $2$, for example, there are $3\cdot4+1\cdot2=14$ white beans and $4+2=6$ brown ones, and $14-12=2$ is left. So you have caught them. How often will you be deceived in $36$ attempts? Guess before you throw, and count with a friend. The answer is under the puzzles.

## Puzzles

The first two need no pencil. Puzzle 7 uses the count of Chapter 2. Puzzle 8 goes through the whole volume, and for (b) you need the minimal polynomial of Chapter 5 and the stairs of Chapter 6.

1. How many numbers can the engine with three digits show from $100$ up to $999$? And how many from $1000$ up to $9990$?
2. Let the engine calculate $(4+1000)-1000$ and $4+(1000-1000)$. What does it show? Was it the subtraction that made the error?
3. For the question $3x=1$ the engine answers $0.333$. Find two questions near to this one for which the answer is exact.
4. Behind a wall is a symmetric machine with a million dials. Somebody knows that its only eigenvalues are $2$ and $7$. You push in $\mathbf b$, and each answer goes in again. How many answers must you hear before you can calculate all the others yourself?
5. Do one round of the QR algorithm for $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ with the shift $3$: take $3$ off the diagonal, make the two turns, and put $3$ on again. What happens to the corner? Why does one not always do it like that?
6. A test bowl with dice lets a false rule pass with a probability of at most $\frac16$. How many test bowls make this less than one in a million?
7. Number Eight, the old machine with eight dials, keeps $6$ directions after one beat, and from the third beat on it keeps $4$. How many directions does it forget in the first beat? Does it reach everything? And what would it forget as a mill, without beats?
8. Two of these five sentences from the volume are false. Which ones? (a) Each machine on a space of finite dimension greater than $0$, over the complex numbers, has an eigenvector. (b) Two plates with the same characteristic and the same minimal polynomial are the same machine. (c) A plate and its transpose have the same rank. (d) If one changes a plate by a ten-thousandth, its eigenvalues change by at most about a ten-thousandth. (e) A symmetric real plate has axes at right angles.

::: {.answers}
**Answers.**

*The loads.* The true sum is $1210$, and the catch holds the lift fast. Whether the engine notices depends only on the place of the wheel: if it comes first or second, the window shows $1190$ at the end, if it comes third or fourth, $1200$, and if it comes fifth or last, $1210$. So with $1190$ and with $1200$ the bell rings for a load that is too heavy. Each box that is added after the wheel loses $4$ kilograms: a box of $4$ vanishes, and one of $14$ counts as $10$. The step in which the wheel itself is added is rounded too. After one box of $14$, $1184$ becomes $1180$, but after both of them $1198$ becomes $1200$.

*The cups.* Each portion from the first cup has one white bean too many, and each from the second has one too few. So what is left is the first throw less the second, and you are deceived if both are the same. This happens in $6$ of $36$ cases on average. So it is $\frac16$, exactly the bound from the tale with the soup. With two bowls one after the other it is $\frac1{36}$.

1. $900$ each time. In the first range these are all whole numbers, in the second only each tenth one.
2. First $0$, then $4$. The subtraction $1000-1000$ is exact both times. The $4$ was lost before, when $1004$ became $1000$.
3. $3x=0.999$ is one. The other is $ax=1$ with $a=\frac{1}{0.333}$, about $3.003$.
4. One. A symmetric machine has a basis of eigenvectors, so in its minimal polynomial each eigenvalue stands only once. It is $(t-2)(t-7)=t^2-9t+14$, so $A^2\mathbf b=9A\mathbf b-14\,\mathbf b$. From the push and the first answer one knows all the others.
5. The corner is exactly $0$ after one round, and the plate is $\begin{pmatrix}1&0\\0&3\end{pmatrix}$. This is so because $3$ is an eigenvalue: then the last row of the triangle is $0$. But one would have to know the eigenvalue before one looks for it. One can only guess it, better from round to round.
6. Eight. $6^7=279\,936$ is not enough, and $6^8=1\,679\,616$ is.
7. Two, since $8-6=2$. So it does not reach everything, only a space of dimension $6$. As a mill it would forget nothing, because $e^{tA}$ can always be run backwards.
8. (b) and (d). For (b), two plates of four by four with $t^2$ and $t^4$ can have the stairs $2,2$ or $2,1,1$. For (d), $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ with $0.0001$ instead of the $0$ has the eigenvalues $1.01$ and $0.99$. The corner moved by a ten-thousandth, the eigenvalues by a hundredth.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What does the engine lose? | In each step at most the part $u$ of the result | Many small losses to one side add up |
| When is an answer good? | If it is exact for a question near ours | With a large condition number it can still be far away |
| How does one solve a system? | By elimination, with the largest pivot of the column on top | The numbers can grow, though this is rare |
| How does one find the eigenvalues? | First Hessenberg form, then rounds of QR with a shift | One comes as near as one likes, and seldom arrives |
| What if the plate is too large? | Knock, and clean each answer | One push may miss a direction |
| May chance help? | Yes, with a few extra bowls | High probability is no proof, so test the result |
| What stays true at the next door? | Whatever finds there what its reason needs | Division and a finite number of dials |

::: {.verse}
**Near Enough**

| The engine has three wheels, no more,
|     And lets the small things go.
| So ask it first what it left out,
|     And then what it can show.
|
| A number may be slightly wrong,
|     And that is no disgrace,
| If one can say how far it lies
|     From its own proper place.
:::

## The next door

There is no further door in this volume. So in the evening Gilmirk opened the logbook of the lift. In it stood for each trip how many kilograms had gone up. This time he had forgotten to weigh anything. Oliver had had a card with him, the professor a jar, and Alice her notebook, and that one had looked heavy. He thought about what might be in it. Then he wrote one line for each hall.

| Hall | What goes up from it |
|---|---|
| 1. The store | Lists, recipes and machines obey the same eight rules, and one number says how large a space is |
| 2. The boiler gallery | One may agree to forget a direction. What is forgotten and what comes out make the whole |
| 3. The wall of gauges | One can ask from outside. Rows and columns count the same rank |
| 4. The fire doors | A room that keeps to itself may be closed, and the zeros on the plate show it |
| 5. The drawing office | Each machine has a minimal polynomial, the shortest recipe for silence, and its factors find the rooms |
| 6. The attic | Where arrows are missing there are stairs, and one counts them beat by beat |
| 7. The iron door | One can decide whether two plates are the same machine, without any root |
| 8. The measuring bench | With complex numbers one side is conjugated, so that a length stays a length |
| 9. The turning shop | Over the complex numbers, axes at right angles exist exactly if the machine may change places with its adjoint |
| 10. The floor | A plate that measures changes in its own way, and the number of its plus signs stays |
| 11. The coupling room | A tensor is a table of pairs, and a factor may go from left to right |
| 12. The parcel room | The determinant says how much every volume grows, and each swap turns its sign |
| 13. The echo | One number says how much the worst push grows, another how the sound ends |
| 14. The signal cabin | A rounded answer is good if it is exact for a question near ours |

He read it through. Fourteen lines for so many halls, he thought, that is not exact. But it was near enough. And if one line says nothing to you, you know at which hall to get out.

![Figure 4. The scale as Gilmirk imagined it, with the notebook on the left and the jar and the card on the right.](figs/05-en.svg)

He put out the lamp. In the dark there were the usual sounds: steam, a drop of water, and deep down Number Eight, whom somebody had given a knock. Then a bell rang, and it was not his. It was the one at the top of the shaft. Somebody up there wanted to come down.
