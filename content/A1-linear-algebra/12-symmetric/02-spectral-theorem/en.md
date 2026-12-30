---
title: The Concert of the Right Angles
form: 2
quote: "I should be glad to follow the spoon, but I am already following two rhythms at once."
by: "The brown teapot, to the conductor"
---

For the whole of Wednesday morning Oliver conducted two teapots with a wooden spoon, and they took no notice of him. Frederick had let them go on their rail in the pottery, the brown one pulled one step to the right, the blue one on its mark. Since then they had been running to and fro. The brown teapot made large swings and then small ones. When it was almost still, the blue one was at its wildest, and then it was the other way round.

Alice sat beside the rail and wrote down where the teapots were. She filled three pages and did not find one line that came twice.

![Figure 1. The two teapots after the start (1, 0). The line in the middle of each strip is the mark. No piece of either curve comes back exactly.](figs/01-en.svg)

Oliver believed that he had to do with two bad musicians: the brown one had a tune, the blue one had another, and neither could keep time. He gave each of them a different spoon. It did not help. Is there any order in this muddle, and where do you have to look for it?

## Two starts that are easy to watch

In the last tale the springs gave a straight answer to two pushes. The push $(1,1)$ got the answer $1$ times itself, and the push $(1,-1)$ got the answer $3$ times itself. The matrix of the springs is still

$$K=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$$

Alice stopped the teapots, pulled both of them one step to the right, and let go. They ran to the left together, and back together, like two people who carry one ladder. Then she pulled them one step towards each other. Now they went apart and came back, each the mirror image of the other, and they were quicker.

Why do these two starts stay tidy? The two carts are equally heavy, and in this tale nothing rubs. If the answer lies on the same line as the push, the springs pull the teapots back along this line. Nothing leads away from the line, so they stay on it. With a heavy cart and a light one, the same pull would move one of them more than the other, and $(1,1)$ would not stay tidy. And if the springs pull three times as hard, the motion is quicker, though not three times. It makes $\sqrt3\approx1.73$ swings while the other one makes a single swing. To see this, imagine a film of the slow swing that runs $\sqrt3$ times too fast. Each speed is $\sqrt3$ times as large, and it has to change in a time that is $\sqrt3$ times as short. That takes $\sqrt3\cdot\sqrt3=3$ times the force.

| Start | What the teapots do | Eigenvalue $\lambda$ | Swings in the same time, $\sqrt\lambda$ |
|---|---|---|---|
| $(1,1)$ | They go together | $1$ | $1$ |
| $(1,-1)$ | One goes to the right, the other to the left | $3$ | $1.73$ |

So there are two tunes. But the brown teapot does not own one of them, and the blue teapot the other. Each tune is played by both.

## The muddle is a sum

The start that had made all the trouble was $(1,0)$. Alice wrote it like this:

$$(1,0)=\left(\tfrac12,\tfrac12\right)+\left(\tfrac12,-\tfrac12\right)$$

It is half a step of the slow tune and half a step of the quick one. The springs answer a sum of two pushes with the sum of the two answers, because a matrix always does that. Therefore each tune goes on as if the other did not exist, and what you see is both at once. When both tunes take a teapot to the same side, it swings widely. When they take it to opposite sides, it is almost still.

![Figure 2. The slow tune moves both teapots the same way, and the quick tune moves them opposite ways. The brown teapot shows the sum of the two curves, and the blue teapot shows the difference.](figs/02-en.svg)

No fraction is equal to $\sqrt3$. That is why the two tunes never come back to their start at the same moment, and why Alice's three pages had no line twice. Oliver put the spoons away and made up a poem about his career.

::: {.verse}
**The Conductor**

| I waved my spoon, I gave the beat,
|     I bowed before the band.
| The teapots would not keep their feet
|     Nor look at my left hand.
|
| For one went left, and one went right,
|     Then neither, and then both.
| I never saw a sorrier sight,
|     Nor said a ruder oath.
|
| But when I put my spoon away,
|     Two steady tunes came clear:
| One slow, when both pots go one way,
|     One quick: now far, now near.
:::

## Two shadows are enough

For any other start you need the same thing: how much of each tune is in it? Take the push $\mathbf x=(3,1)$. Draw the lines of the two eigenvectors, and let the arrow drop its **shadow** on each of them, straight down on the line. A shadow takes one dot product with the direction of the line, and the direction times itself, as in 10.4, *The Shadow of the Tower*:

| Line | $\mathbf x$ times the direction | Direction times itself | Shadow |
|---|---|---|---|
| $(1,1)$ | $3\cdot1+1\cdot1=4$ | $2$ | $\tfrac42\cdot(1,1)=(2,2)$ |
| $(1,-1)$ | $3\cdot1-1\cdot1=2$ | $2$ | $\tfrac22\cdot(1,-1)=(1,-1)$ |

Lay the two shadows one after the other, and you are back at $(3,1)$.

![Figure 3. The arrow (3, 1) and its shadows on the two lines. Together the two shadows give back the whole arrow.](figs/03-en.svg)

No system of equations was needed. But this only works because the lines cross at a right angle. A step along one line then casts no shadow on the other, so nothing is counted twice. Oliver tried it with the matrix $B$ of the last tale, whose lines cross at $45$ degrees. The shadows of $(3,1)$ on these lines are $(3,0)$ and $(1,-1)$, and their sum is $(4,0)$. That is another arrow.

![Figure 4. The same arrow over two lines that cross at 45 degrees. Its shadows add up to (4, 0), and that is not the arrow.](figs/04-en.svg)

With the right shadows, the answer of the springs is simple. Each shadow lies on its own line, so it is only multiplied by its own number.

| Part of $(3,1)$ | Number | Part of the answer |
|---|---|---|
| $(2,2)$ | $1$ | $(2,2)$ |
| $(1,-1)$ | $3$ | $(3,-3)$ |
| Sum $(3,1)$ | | $(5,-1)$ |

The matrix itself gives the same: $2\cdot3-1=5$ and $-3+2\cdot1=-1$.

## Measure, stretch, put together

This works for each arrow, so we have found out what the matrix does. It does three things, one after the other. Each of them has a matrix of its own.

Make the two eigenvectors one unit long, and write them as the columns of a matrix $Q$. Put the two eigenvalues on the diagonal of a matrix $\Lambda$ that has zeros everywhere else:

$$Q=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad \Lambda=\begin{pmatrix}1&0\\0&3\end{pmatrix}$$

First comes $Q^{\mathsf T}$. Its rows are the two directions, so it takes the two dot products and finds the length of each shadow. For $(3,1)$ these are $\tfrac{4}{\sqrt2}\approx2.83$ and $\tfrac{2}{\sqrt2}\approx1.41$. Then $\Lambda$ multiplies each length by its own number and gives $2.83$ and $4.24$. Last, $Q$ goes $2.83$ along the first direction and $4.24$ along the second, which is $(2,2)+(3,-3)=(5,-1)$. Read the product from right to left, because the matrix on the right works first:

$$A=Q\Lambda Q^{\mathsf T}$$

![Figure 5. The three steps for the push (3, 1). Only the step in the middle changes the length of the shadows. The two lengths stand under each step.](figs/05-en.svg)

In this product, $Q^{\mathsf T}$ undoes what $Q$ does. Usually it is hard work to find the matrix that undoes another one. Here you only write rows as columns, again thanks to the right angle and the length $1$. A matrix with such columns is called **orthogonal**.

## Why it always works

Two teapots prove nothing about fifty. But here is the **spectral theorem**: each symmetric matrix of real numbers can be written as $Q\Lambda Q^{\mathsf T}$, with an orthogonal $Q$ and real numbers in $\Lambda$. The list of these numbers is called the **spectrum** of the matrix.

Why are there always enough perpendicular directions? Every square matrix has at least one eigenvalue, if numbers with an $i$ are allowed. We know this from 8.6, *The Arrow in the Imaginary World*. In a symmetric matrix it is real, as we know from the last tale, so there is at least one eigenvector $\mathbf q$ that we can draw. Now look at the room of all arrows that are perpendicular to $\mathbf q$. If $\mathbf w$ lies in this room, then its answer lies there too:

$$(A\mathbf w)\cdot\mathbf q=\mathbf w\cdot(A\mathbf q)=\lambda\,(\mathbf w\cdot\mathbf q)=0$$

The first step is the rule of the two sides, which only symmetric matrices have. So the matrix cannot lead an arrow out of this room. The room has one dimension less. Choose perpendicular arrows of length $1$ in it as axes, and write down what the matrix does to them. This smaller matrix is symmetric again, because the rule of the two sides still holds for all arrows of the room. So there is an eigenvector in the room as well, and a smaller room behind that. After as many steps as there are dimensions, all directions are found.

![Figure 6. The eigenvector q and the room perpendicular to it. An arrow w in the room gets an answer in the room.](figs/06-en.svg)

It works for no other matrices. The transpose turns the order of a product round, as we saw in 3.5, so the transpose of $Q\Lambda Q^{\mathsf T}$ is $Q\Lambda Q^{\mathsf T}$ again. Whatever has this form is symmetric. The matrix $B$ is not, so it has no pair of perpendicular eigenvectors.

## When two numbers are equal

Frederick now set three teapots in a ring. There is a spring between each two of them, and each has one more spring to its own post. Their matrix is

$$\begin{pmatrix}3&-1&-1\\-1&3&-1\\-1&-1&3\end{pmatrix}$$

If all three go round together, only the springs to the posts are stretched: the direction $(1,1,1)$ has the eigenvalue $1$. The other eigenvalue is $4$, and it appears twice. Do we miss a direction? No, there are too many. Take a push $(a,b,c)$. The first number of its answer is $3a-b-c$, and that is $4a-(a+b+c)$. The other two are made in the same way. So each push whose three numbers have the sum $0$ gets the answer $4$ times itself, and these pushes fill a whole plane.

Now you must choose. The eigenvectors $(1,-1,0)$ and $(1,0,-1)$ have the same number, so nothing forces them to be perpendicular, and they are not: their angle is $60$ degrees. But in this plane any arrow is an eigenvector. Keep the first and take $(1,1,-2)$ as the second, which is at a right angle to it. The spectral theorem does not promise that your first two finds are perpendicular. It promises that you can choose them so. And another person may choose another pair, and is right as well.

![Figure 7. Left: three teapots in a ring. Right: the plane of the eigenvalue 4, seen from above. The dashed pair is not perpendicular, and the pair in colour is.](figs/07-en.svg)

## One matrix, two shadows

There is a last way to say it, and it is the shortest. The step "take the shadow on the line of $(1,1)$" is itself a matrix, and so is the step for $(1,-1)$. The springs take the first shadow once and the second one three times:

$$\begin{pmatrix}2&-1\\-1&2\end{pmatrix}=1\cdot\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&\tfrac12\end{pmatrix}+3\cdot\begin{pmatrix}\tfrac12&-\tfrac12\\-\tfrac12&\tfrac12\end{pmatrix}$$

![Figure 8. The matrix of the springs is one time the first shadow and three times the second.](figs/08-en.svg)

The shadow of a shadow is the same shadow, and a shadow on one line has no shadow on the other. So if you let the springs' matrix work again and again, only the two numbers change. Ten times in a row gives $1^{10}=1$ and $3^{10}=59\,049$. Take these two instead of $1$ and $3$ in the sum above. In the top left corner this makes $1\cdot\tfrac12+59\,049\cdot\tfrac12=29\,525$, and beside it $1\cdot\tfrac12-59\,049\cdot\tfrac12=-29\,524$:

$$K^{10}=\begin{pmatrix}29\,525&-29\,524\\-29\,524&29\,525\end{pmatrix}$$

| What you want | What happens to each eigenvalue |
|---|---|
| The matrix ten times in a row | $\lambda$ becomes $\lambda^{10}$ |
| The push back from its answer | $\lambda$ becomes $1/\lambda$, if no $\lambda$ is $0$ |
| How fast each tune is | $\sqrt\lambda$ |

Engineers use it for bridges and houses. The beams in them are stiff springs. Their parts are not equally heavy, so the masses are first worked into the matrix, and it stays symmetric. Then its eigenvalues give the tunes of the bridge, and one can see whether the wind or a marching crowd could find one of them.

## The road so far

![Figure 9. From a symmetric matrix to its sum of shadows. The first line of each box is the thing, and the second line is what we know about it.](figs/09-en.svg)

So there is order in the muddle, but not in one teapot alone. You have to look along the two lines that cross at a right angle. Oliver wrote a second poem and dedicated it to the band.

::: {.verse}
**How to Split an Arrow**

| Two lines that meet in corners square
| Will split an arrow, and play fair:
| One shadow here, one shadow there,
| And nothing lost, and none to spare.
|
| Then each is stretched along its way,
| By one, by three, as numbers say,
| And neither shadow goes astray
| To where the other has to stay.
|
| Now set them end to end once more,
| And there's the answer on the floor.
| The matrix that was such a bore
| Was two small stretches, nothing more.
:::

For the last piece of the concert Alice started the teapots with $(1,1)$. They swept to the left together and to the right together, exactly as the spoon went, and Oliver bowed to all sides. Frederick did not clap. He had taken the sheet with the matrix from the rail, and he turned it round, held it against the window, and ran his thumb along its edge, as he does with a bowl that he has not seen before. He was looking for its shape. Can a table of numbers have one?

## The mathematical secret

> **Spectral theorem.** Let $A$ be an $n\times n$ matrix of real numbers. $A$ is symmetric exactly when there are an orthogonal matrix $Q$ and a diagonal matrix $\Lambda$ of real numbers with
> $$A=Q\Lambda Q^{\mathsf T}$$
> The columns $\mathbf q_1,\dots,\mathbf q_n$ of $Q$ are eigenvectors of length $1$, perpendicular to each other. The diagonal of $\Lambda$ holds the eigenvalues $\lambda_1,\dots,\lambda_n$ in the same order.
>
> **As a sum of shadows.** $A=\lambda_1\,\mathbf q_1\mathbf q_1^{\mathsf T}+\dots+\lambda_n\,\mathbf q_n\mathbf q_n^{\mathsf T}$, and $\mathbf q_i\mathbf q_i^{\mathsf T}\mathbf x$ is the shadow of $\mathbf x$ on the line of $\mathbf q_i$.
>
> **Powers.** $A^k=Q\Lambda^kQ^{\mathsf T}$ for $k=1,2,3,\dots$

$\Lambda$ is the capital form of the Greek letter $\lambda$, lambda. The number $n$ says how many rows and columns there are. A matrix is diagonal if all numbers outside its diagonal are $0$. A column times a row, as in $\mathbf q_1\mathbf q_1^{\mathsf T}$, is a whole matrix. If some eigenvalues are equal, there is more than one possible $Q$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A tune | Two teapots that go together | See one simple motion at a time |
| Split by shadows | An arrow over a square cross | Find each part with one dot product |
| $A=Q\Lambda Q^{\mathsf T}$ | Measure, stretch, put together | Understand any symmetric matrix |
| Why it always works | A room that no arrow leaves | Find one direction after the other |
| Equal eigenvalues | A whole plane of directions | Choose a pair with a right angle |
| Sum of shadows | Two small tables that make one | Powers, and the speed of each tune |

## Think about it

1. Split the push $(4,2)$ by its shadows on the lines of $(1,1)$ and $(1,-1)$. What is the answer of the springs?
2. How must you start the two teapots so that you hear only the quick tune?
3. A matrix has the eigenvector $(1,0)$ with the eigenvalue $5$ and the eigenvector $(1,2)$ with the eigenvalue $5$ too. It has two rows. Is it symmetric?

::: {.answers}
**Answers.** 1. The shadows are $(3,3)$ and $(1,-1)$. The answer is $(3,3)+3\cdot(1,-1)=(6,0)$. 2. Pull them equally far, one to the right and the other to the left, for example $(1,-1)$. Then there is nothing of the slow tune in the start. 3. Yes. The two arrows have different directions and the same number, so each arrow of the plane is multiplied by $5$. The matrix is $\begin{pmatrix}5&0\\0&5\end{pmatrix}$. The two given arrows are not perpendicular, and with equal eigenvalues they need not be.
:::

## History notes

**A word that came from the light.** Newton used the word "spectrum" for the strip of colours that he got from a ray of light. "Comparing the length of this coloured Spectrum with its breadth, I found it about five times greater", he wrote in 1671. In 1906 David Hilbert used "Spektrum" in work on quadratic forms, and quadratic forms are the subject of the next tale. In English the word appeared in 1911, in a paper by Anna Johnson Pell. Hilbert did not say from whom he had it. The historian Jean Dieudonné suggested that it came from a paper by Wilhelm Wirtinger, who had thought of the light of molecules.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", entry "Spectrum" by John Aldrich, MacTutor, University of St Andrews.*

**Music in a plate.** In 1808 the physicist Ernst Chladni visited Paris and showed what vibrating plates do. The Institut de France then offered a prize for a mathematical theory of elastic surfaces. Most mathematicians did not even try. Sophie Germain worked on it for years, sent in one attempt after another, and won with her third, in the contest of 1815. The prize was a medal of one kilogram of gold. She did not go to the ceremony.

*Source: MacTutor, University of St Andrews, biography of Sophie Germain.*
