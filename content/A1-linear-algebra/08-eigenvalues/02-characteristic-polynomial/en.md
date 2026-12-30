---
title: The Equation That Catches Arrows
form: 2
quote: "The radio is in perfect order. If you can hear anything, keep turning."
by: "Note on the professor's radio"
---

By half past ten Oliver had drawn eighty-three chalk lines on the floor of the factory, and he had shaken hands with none of them. He was looking for an eigenvector, which is an arrow that a machine makes longer or shorter without turning it off its line. The factor by which its length changes is called the eigenvalue and is written $\lambda$. The machine was a green one with a brass plate, and on the plate stood

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

He had gone about it like a man who has lost a key in a field. He had cut the half circle into eighty-three equal parts, put an arrow into the machine along each line, and laid the arrow that came out beside the line. Number 21 had been so nearly right that he had almost thanked it. But it had turned, by about a third of a degree.

![Figure 1. Eighty-three directions. Not one of them is kept. The two directions that the machine does keep are dashed, and they run between the chalk lines.](figs/01-en.svg)

Between any two chalk lines there is always room for a third. He could go on like this until the chalk was gone, and the arrow he wanted would be in one of the gaps. Is there a way to find the *number* first, without knowing the arrow? Then perhaps the arrow would have to come out by itself.

## A radio that subtracts

On the shelf stood an old radio. It had played no music since the professor repaired it. He had taken out the music and put in a subtraction, so that now it did only one thing: it took the arrow that came out of the machine, and subtracted $\lambda$ times the arrow that had gone in. The dial set the number $\lambda$. What was left over came out of the loudspeaker as noise.

If $\mathbf v$ is an eigenvector and the dial stands at its own number, then $A\mathbf v$ and $\lambda\mathbf v$ are the same arrow. The difference is zero, and there is no noise at all:

$$A\mathbf v-\lambda\mathbf v=\mathbf 0,\qquad\text{which is the same as}\qquad(A-\lambda I)\mathbf v=\mathbf 0$$

Here $I$ is the matrix that changes nothing, with ones on the diagonal and zeros elsewhere. So the radio is itself a machine, $A-\lambda I$. To get it, you subtract $\lambda$ from each number on the diagonal and leave the others alone.

Most people who turn the dial of a radio stop where the sound is loudest. Oliver did too, and people with ears left the factory. On this radio the right place is the silent one.

::: {.verse}
**The Silent Station**

| Some people tune for dance and song,
|     For weather or the news.
| On our machine the sound is wrong,
|     And silence we must choose.
|
| It howled at nought, it hummed at two,
|     At four it gave a shout.
| At one and three, for all we knew,
|     The thing had given out.
|
| "It's broken!" said the boy, and rapped
|     The cabinet with his shoe.
| But in that silence, neatly trapped,
|     An arrow came in view.
:::

## The square goes flat

But an arrow must be put in before the radio can be silent about it, and which arrow should that be? Here the professor's second repair was a help. On the round glass, where there used to be the names of cities, the radio showed what $A-\lambda I$ does to a whole square of side $1$, with the letter R painted on it. Every arrow is so much of $(1,0)$ plus so much of $(0,1)$, so the two sides of the square tell us about all arrows at once.

![Figure 2. The square with the letter R, seen through the radio at six places on the dial. At 1 and at 3 it goes flat, and nothing is left of the R but a line. At 2 the letter is inside out.](figs/02-en.svg)

Alice wrote down the area of each picture. The **determinant** of a matrix is this area, with a minus sign if the picture is turned over (see tale 7.1).

| Dial $\lambda$ | $A-\lambda I$ | Area with its sign | On the glass |
|---:|:---:|---:|---|
| 0 | $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | 3 | The machine itself |
| 1 | $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ | 0 | Flat |
| 2 | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | −1 | Turned over |
| 3 | $\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$ | 0 | Flat |
| 4 | $\begin{pmatrix}-2&1\\1&-2\end{pmatrix}$ | 3 | As large as at 0 |

The flat places are the ones we want, and the reason is simple. While the square still has an area, the machine can be undone (see tale 7.6), so two different arrows never land on the same point. The zero arrow lands on zero, so no other arrow can land there, and the radio has nothing to be silent about.

When the square goes flat, arrows begin to land on top of each other. At $\lambda=1$ both sides of the square, $(1,0)$ and $(0,1)$, land on $(1,1)$. If two arrows land on the same point, their difference lands on zero. That difference is $(1,-1)$. It is silent at $1$, so it is an eigenvector with $\lambda=1$. At $\lambda=3$ the two sides land on opposite points, $(-1,1)$ and $(1,-1)$, so this time their sum lands on zero. It is $(1,1)$, with $\lambda=3$.

It always goes like this. When a square is flat, its two sides land on one line. Then some multiple of the one side cancels some multiple of the other, and an arrow $a(1,0)+b(0,1)$ that is not zero lands on zero. So a number $\lambda$ is an eigenvalue exactly when $\det(A-\lambda I)=0$. There is no arrow in this equation, only the number $\lambda$.

## The curve that crosses zero

For a matrix with two rows, the determinant is the product on the diagonal minus the product of the other two numbers. At the place $\lambda$ on the dial it is

$$(2-\lambda)(2-\lambda)-1\cdot1=\lambda^2-4\lambda+3=(\lambda-1)(\lambda-3)$$

![Figure 3. The area on the glass for every place on the dial. The curve is zero at 1 and at 3 and nowhere else.](figs/03-en.svg)

The curve is zero at $1$ and at $3$ and at no other number, so this machine has no third eigenvalue, however long we search. Chalk could never have told Oliver this. Eighty-three failures prove only that eighty-three lines were wrong.

The expression is called the **characteristic polynomial** of $A$. A polynomial is a sum of powers, each with a number in front, and its degree is the highest power in it (see tale 4.2). Most books write this one as

$$p_A(\lambda)=\det(\lambda I-A)$$

with the subtraction the other way round. Then it always begins with $\lambda^n$, where $n$ is the number of rows. For three rows this changes every sign, but the zeros stay the same, and they are all that we want.

Once the number is known, the arrow is quickly found. Put $\lambda=3$ into $(A-\lambda I)\mathbf v=\mathbf 0$. The rows say $-x+y=0$ and $x-y=0$, which is $y=x$ both times, and there is the line of $(1,1)$. One row is always wasted. If both had something new to say, only the zero arrow would be left, and $3$ would not be an eigenvalue.

## Two numbers on the brass plate

After three machines Alice saw that the equation can be read off the plate. Take any plate with two rows. The first product gives $\lambda^2$, and on the way the numbers of the diagonal are added:

$$\det\begin{pmatrix}\lambda-a&-b\\-c&\lambda-d\end{pmatrix}=\lambda^2-(a+d)\lambda+(ad-bc)$$

The sum of the diagonal, $a+d$, is called the **trace** of the matrix, and $ad-bc$ is its determinant. Now compare this with a polynomial whose zeros are $\lambda_1$ and $\lambda_2$:

$$(\lambda-\lambda_1)(\lambda-\lambda_2)=\lambda^2-(\lambda_1+\lambda_2)\lambda+\lambda_1\lambda_2$$

They are the same polynomial. So the eigenvalues add up to the trace, and multiplied together they give the determinant.

![Figure 4. What the brass plate tells you. The trace is the sum of the eigenvalues, and the determinant is their product.](figs/04-en.svg)

For the product there is a reason that you can see. This machine makes everything $3$ times as long along one line and leaves the other line as it is, so every area becomes $3\times1$ times as large. And the sum is a good way to catch a mistake: if the two zeros that you found do not add up to the trace, begin again.

Oliver read the plate more quickly still. The diagonal said $2$ and $2$, so he announced that the eigenvalues were $2$ and $2$. Their sum is right, but their product is $4$ and not $3$. In general, the numbers on the diagonal are not the eigenvalues. They only have the same sum.

## Two, one or none

For two rows the equation is a quadratic one. If we write $\operatorname{tr}$ for the trace, its solutions are $\tfrac12\bigl(\operatorname{tr}\pm\sqrt{\operatorname{tr}^2-4\det}\bigr)$, so everything depends on the number under the square root. The professor fetched two more machines. One pushes a pile of paper sideways, and one turns everything by a quarter.

| Machine | Polynomial | Under the root | Real eigenvalues |
|---|:---:|---:|---|
| The green machine | $\lambda^2-4\lambda+3$ | 4 | 3 and 1 |
| The sideways push $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | $\lambda^2-2\lambda+1$ | 0 | only 1 |
| The quarter turn $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | $\lambda^2+1$ | −4 | none |

![Figure 5. Three machines and their curves. One crosses the axis twice, one touches it, and one stays above it.](figs/05-en.svg)

The second curve touches the axis because its zero is double: $\lambda^2-2\lambda+1=(\lambda-1)(\lambda-1)$. Such a number is counted twice in the sum and in the product, and then the plate is right again: $1+1=2$ and $1\cdot1=1$. The third curve never comes down to the axis. The quarter turn keeps no line, so there is nothing to add. What becomes of the missing numbers is a question for tale 8.6.

## Machines with three rows

With three rows the glass shows a cube, and the determinant is its volume with a sign. The rule stays the same: when the cube goes flat, some arrow is destroyed. The determinant of $\lambda I-A$ is a sum of products that take one number from each row (see tale 7.4), and $\lambda$ stands only on the diagonal, once in each row. So no product can hold more than three of them:

$$A=\begin{pmatrix}2&1&0\\1&3&1\\0&1&2\end{pmatrix},\qquad p_A(\lambda)=\lambda^3-7\lambda^2+14\lambda-8=(\lambda-1)(\lambda-2)(\lambda-4)$$

![Figure 6. A machine with three rows. The curve crosses the axis at 1, 2 and 4.](figs/06-en.svg)

The sum is the trace again, $1+2+4=2+3+2$. A product that holds two of the $\lambda$ has taken two numbers from the diagonal, and then the third must come from there too. So the number in front of $\lambda^2$ is made of the diagonal alone. The product is the determinant again, $1\cdot2\cdot4=8=2(3\cdot2-1\cdot1)-1(1\cdot2-1\cdot0)$.

A machine with $n$ rows has a polynomial of degree $n$. Each zero lets you split off a factor, as $(\lambda-4)$ was split off above, and each factor uses up one of the $n$ powers. So there are at most $n$ eigenvalues. For a thousand rows nobody writes the polynomial down, because it is slow to find, and a tiny error in it can move its zeros a long way. Tale 8.8 shows what computers do.

## Do not sweep first

Some machines need no work at all. If there are only zeros below the diagonal, the determinant is the product of the diagonal (see tale 7.3). Then the polynomial falls apart into factors such as $(\lambda-2)(\lambda-5)$, and the eigenvalues do stand on the diagonal, where Oliver had wanted them.

This gave him an idea. He knew how to make zeros below a diagonal: you subtract a multiple of one row from another, as we do when we solve equations. So he took half of the first row from the second.

| | Before | After |
|---|:---:|:---:|
| Matrix | $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | $\begin{pmatrix}2&1\\0&1.5\end{pmatrix}$ |
| Determinant | 3 | 3 |
| Trace | 4 | 3.5 |
| Eigenvalues | 3 and 1 | 2 and 1.5 |

The area was saved, but the eigenvalues were those of some other machine. Row operations keep the solutions of a system of equations. They do not keep what comes out of the machine, and an eigenvector is an arrow that agrees with what comes out. So first subtract $\lambda$, and only then sweep.

## The road so far

![Figure 7. From the plate of a machine to its eigenvectors.](figs/07-en.svg)

Oliver washed the eighty-three lines off the floor. The professor let him write one thing on the clean bricks:

::: {.verse}
**Written on the Factory Floor**

| Take lambda from the slanting row
| Of numbers. Turn the dial, but slow.
| The moment that the square goes flat,
| An arrow's caught, and that is that.
| The plate gives up, to those who ask,
| Their sum and product: half the task.
| The curve may cross the line, or kiss,
| Or pass above and always miss.
| But do not sweep the rows before,
| Or you will catch the ones next door.
:::

Alice left the radio at $3$ and put in $(1,1)$. Silence. She put in $(2,2)$, and $(-5,-5)$, and there was silence again. How many arrows live at one number, and is it always a street?

## The mathematical secret

> Let $A$ be an $n\times n$ matrix. The number $\lambda$ is an eigenvalue of $A$ exactly when $\det(A-\lambda I)=0$.
>
> **Characteristic polynomial:** $p_A(\lambda)=\det(\lambda I-A)$. It begins with $\lambda^n$, and its zeros are the eigenvalues, so there are at most $n$ of them.
>
> **Two rows:** $p_A(\lambda)=\lambda^2-\operatorname{tr}(A)\,\lambda+\det A$, where $\operatorname{tr}(A)$ is the sum of the diagonal. If the zeros are $\lambda_1$ and $\lambda_2$, where a double zero is written twice, then $\lambda_1+\lambda_2=\operatorname{tr}A$ and $\lambda_1\lambda_2=\det A$.
>
> **Real eigenvalues for two rows:** two if $(\operatorname{tr}A)^2-4\det A$ is positive, one if it is zero, none if it is negative.
>
> **Triangular matrix:** the eigenvalues are the numbers on the diagonal.

In words: subtract $\lambda$ from the diagonal, ask when the area becomes zero, and solve for $\lambda$. Afterwards put each solution back into $(A-\lambda I)\mathbf v=\mathbf 0$ to find the arrows.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $A-\lambda I$ | The radio that subtracts | Turn the question $A\mathbf v=\lambda\mathbf v$ into $(A-\lambda I)\mathbf v=\mathbf 0$ |
| $\det(A-\lambda I)=0$ | The square goes flat | Find the numbers without the arrows |
| Characteristic polynomial | The curve over the dial | Get all eigenvalues, and know that there are no more |
| Trace and determinant | The brass plate | Check a result in one line |
| The number under the root | A curve that crosses, touches or misses | See whether there are two real eigenvalues, one or none |
| No sweeping first | 2 and 1.5, the numbers of another machine | Avoid a common mistake |

## Think about it

1. A plate says $\begin{pmatrix}4&1\\2&3\end{pmatrix}$. Read the trace and the determinant, and guess the eigenvalues.
2. The radio is silent for some arrow while the dial stands at $0$. What does this tell you about the machine?
3. The picture on the glass has area $-1$ at one place on the dial and area $3$ at another. Why must there be an eigenvalue between the two places?

::: {.answers}
**Answers.** 1. The trace is $7$ and the determinant is $12-2=10$. Two numbers with sum $7$ and product $10$ are $2$ and $5$. 2. The machine itself sends some arrow that is not zero to zero. So $0$ is an eigenvalue, the determinant is $0$, and the machine has no inverse. 3. The area changes without jumps while the dial turns. To get from a negative number to a positive one it must pass through $0$, and there the square is flat.
:::

## History notes

**A trace is a footprint.** The German word for the trace is *Spur*. A Spur is the track that an animal leaves behind, and it is related to the English word "spoor". In 1922 H. L. Brose translated a book of Hermann Weyl on space, time and matter into English, and he wrote "the trace (spur) of a matrix", with both words side by side. It is a good name. Whoever finds the trace of a matrix does not yet have the eigenvalues, but knows what they add up to, just as a hunter who finds a footprint knows something about an animal that nobody has seen.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter T, MacTutor.*
