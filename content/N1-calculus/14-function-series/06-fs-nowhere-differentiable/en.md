---
title: The Hill with No Smooth Place
form: 2
quote: "We ordered a hill. We received a saw, and the saw has children."
by: "The museum, in its third letter"
---

Oliver came into the workshop with a wooden ruler under his arm. The museum's second hill had grown for ten evenings, and he wanted to do what one does with every hill: lay a ruler against it and read the slope.

The hill is one metre long. Vessolm the model maker had cut its layers with a saw. The first layer is a single tooth, half a metre high in the middle of the board. The second has two teeth, a quarter of a metre high, the third four teeth of an eighth. Each layer is half as high as the one before and twice as fine, and its lines rise and fall at the same angle: one metre up for one metre along, or one down. The order says that there is no last layer.

![Figure 1. The first three layers. The teeth get smaller, but their sides stay equally steep.](figs/01-en.svg)

| After evening | Height at $\frac12$ (m) | at $\frac14$ | at $\frac18$ | at $\frac13$ |
|---:|---:|---:|---:|---:|
| 1 | 0.5 | 0.25 | 0.125 | 0.333 |
| 2 | 0.5 | 0.5 | 0.25 | 0.5 |
| 3 | 0.5 | 0.5 | 0.375 | 0.583 |
| 10 | 0.5 | 0.5 | 0.375 | 0.666 |

The plan of the hill has no jump. The largest thicknesses are $\frac12+\frac14+\frac18+\cdots$, their total is 1, and a budget with a total was all that was needed (Tale 14.5). After evening $n$ the layers still to come are together at most $\frac1{2^n}$ metre thick. After ten evenings that is less than one millimetre.

![Figure 2. The hill after 1, 2 and 3 evenings, and the plan.](figs/02-en.svg)

## Between two corners

"It has corners," said Oliver, "but between two corners there is always a straight bit. I only have to miss the corners." He laid the ruler down at the place 0.3. On the hill of evening 3 it fitted. On the hill of evening 4 it did not: a new corner had come up under the wood.

What he hoped for sounds modest. A curve without a jump may have a corner here and there, perhaps a hundred of them. But somewhere, surely, there is a place where it has a slope, a place where it looks straight under a strong enough glass (Chapter 7). For a long time many mathematicians believed this too.

Alice tried the glass. She looked at the quarter of the plan from $\frac14$ to $\frac12$, and she knew the picture. It was the whole hill again, a quarter as wide and a quarter as high, on a step of half a metre. This small hill has a quarter of its own, with a still smaller hill on it.

![Figure 3. Left the plan, right the piece in the frame, enlarged four times. It is the plan once more.](figs/03-en.svg)

The picture is a strong hint, but not yet a reason. Not every piece looks like that, and there are infinitely many places. We need something that can be counted.

## Plus one or minus one

After evening $n$ the hill is a broken line. Its board is divided into $2^n$ equal widths, and above each width lies one straight piece. All layers that come later have height 0 at the two ends of each width. So the ends of a piece never move again: they belong to the plan.

Now choose any place $x$ and never leave it. Every evening one straight piece lies above it. (If $x$ is itself a corner, take the piece to its right, and at the right end of the board the piece to its left.) How steep is that piece? Each layer has brought one side of a tooth to it, and this side goes up with slope $1$ or down with slope $-1$. So the slope of the piece is a sum of $n$ numbers, and each one is $+1$ or $-1$.

| Evening | Slope over $x=0.3$ | over $x=\frac13$ | over $x=0$ |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 0 | 0 | 2 |
| 3 | 1 | 1 | 3 |
| 4 | 2 | 0 | 4 |
| 5 | 1 | 1 | 5 |
| 6 | 0 | 0 | 6 |

Look down any column. From one evening to the next the number changes by exactly 1, up or down. It can walk to and fro, as over 0.3, or climb for ever, as over 0. One thing it cannot do: settle. Numbers that come closer and closer to one number have to come close to each other (Chapter 3), and these never come closer to the next than 1.

![Figure 4. The slope of the piece over three places, evening by evening. Every step is one up or one down.](figs/04-en.svg)

::: {.verse}
**The Restless Ruler**

| I laid my ruler on the hill.
|     It fitted, for a day.
| By evening it was standing still,
|     The hill had moved away.
|
| Up one, down one, and up once more,
|     The slope goes to and fro.
| It is no nearer than before
|     To where it wants to go.
:::

## Why the plan has no slope there

These slopes belong to the pieces of unfinished hills. What do they say about the plan? The two ends of each piece lie on the plan, one on the left of $x$ and one on the right, or at $x$ itself. Call them $A$ and $B$, and call $P$ the point of the plan above $x$. One can go from $A$ to $B$ directly. One can also go from $A$ to $P$ and then from $P$ to $B$. The direct line cannot be steeper than both parts of the detour, and it cannot be less steep than both. Its slope lies between their two slopes. In the figure the first part has the slope 2.7 and the second one $-0.1$, and the line has the slope 1. (If $P$ is $A$ or $B$ itself, one part is the whole way.)

![Figure 5. The line from A to B and the detour over P. The line is blue, the detour orange, and everything is drawn flatter than it is.](figs/05-en.svg)

Suppose now that the plan had a slope at $x$, let us say 0.4. A slope at $x$ means: lines from $P$ to points of the plan close to $P$ have slopes as near to 0.4 as we like (Chapter 7). $A$ and $B$ come closer and closer to $P$, because each evening halves the width. So the slopes of both parts tend to 0.4, and the slope between them has no choice: it tends to 0.4 too. But the slopes between them are the numbers of our table, and they never settle. So there is no slope 0.4 at $x$, and no other number does better.

About $x$ we have used nothing at all. The plan has a slope at no place. It is a continuous curve that is nowhere differentiable, and it is called **Takagi's function**, after the man who thought of it.

One more thing should be said, because it is easy to conclude too much from the last tale. The slopes of the layers are $\pm1$, and the budget $1+1+1+\cdots$ has no total. That alone proves nothing (Tale 14.5). The proof is in the table: each evening the slope changes by 1.

## Mountains by halving

One can build this hill without a saw, with a pencil and a ruler. Draw a straight line from the left end of the board to the right end. Take the middle of the line and lift it by half the width. Now there are two lines. Take the middle of each and lift it by half of *its* width. Now there are four. After ten rounds you have the hill of evening 10, and a pencil line hides the rest.

Computers draw mountains for films and games with the same recipe, except that a random number decides at each middle how far to lift or to lower it. We take this from the people who write such programs. The slopes on such a mountain depend on the length of the ruler, as here. Whoever measures a rough slope should therefore always say how long the ruler was.

![Figure 6. Three rounds of the recipe. The middle of each line is lifted by half the width of the line.](figs/06-en.svg)

## The road so far

![Figure 7. Two counts about the same layers. The heights have a total, the slopes never settle.](figs/07-en.svg)

The museum paid, and asked for a favour. It wanted to send copies of the hill to schools, cut by a machine, and the machine understands only polynomials: smooth curves, each with one formula of finite length. "At most a millimetre away from the original," said the letter. A smooth curve, close to a hill that is smooth nowhere?

## The mathematical secret

> **Takagi's function.** Let $s(x)$ be the distance from $x$ to the nearest integer. Put $T(x)=\sum_{k=0}^\infty\frac{s(2^kx)}{2^k}$.
>
> **Theorem.** $T$ is continuous on $\mathbb R$ and has a derivative at no point.
>
> **Continuous.** $0\le\frac{s(2^kx)}{2^k}\le\frac1{2^{k+1}}$ and $\sum\frac1{2^{k+1}}=1$. The M-test gives uniform convergence.
>
> **No derivative.** For given $x$ and $n\ge1$ choose the integer $j$ with $a_n=\frac j{2^n}\le x<\frac{j+1}{2^n}=b_n$. Then
> $$D_n=\frac{T(b_n)-T(a_n)}{b_n-a_n}=\sum_{k=0}^{n-1}(\pm1),\qquad |D_{n+1}-D_n|=1.$$
> If $T'(x)$ existed, then $D_n\to T'(x)$. But $(D_n)$ is not a Cauchy sequence.

The function $s$ is a zigzag along the whole line: it is 0 at the integers and $\frac12$ in the middle between two of them. The term with number $k$ is the layer of evening $k+1$, and $\frac12$ is the height of the first tooth. $D_n$ is the slope of the piece above $x$ after evening $n$. For terms with $k\ge n$ the numbers $2^ka_n$ and $2^kb_n$ are integers, so these layers add nothing to $D_n$. The next piece is one half of the last one. On it the old signs stay, and one new sign is added. That is why $D_{n+1}-D_n$ is $1$ or $-1$. The step "$D_n\to T'(x)$" is the detour over $P$, and it needs $a_n\le x\le b_n$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Continuous, nowhere differentiable | The hill of saw teeth | An answer to "it must be smooth somewhere" |
| Ends that never move | The two ends of a straight piece | Measure the plan on a hill that is not finished |
| $+1$ or $-1$ each evening | A walker who takes a step every time | See that the slopes cannot settle |
| Detour over $P$ | A direct way and two parts | From lines across $x$ to the slope at $x$ |
| A small copy inside | The quarter from $\frac14$ to $\frac12$ | Understand why no glass makes it straight |

## Think about it

1. How high is the finished hill at the place $\frac38$? Which evenings add something there?
2. Write down the slopes of the piece over $x=\frac12$ for the evenings 1 to 5. What do they say about the right side of this place?
3. Vessolm makes the teeth of layer $k$ only $\frac1{4^k}$ metre high, for $k=1,2,3,\ldots$, still with $2^{k-1}$ teeth on the board. How steep are the sides of layer $k$? Can the slopes still walk to and fro for ever?

::: {.answers}
**Answers.** 1. The layers give $\frac38$, then $\frac12\cdot\frac14=\frac18$, then $\frac14\cdot\frac12=\frac18$, and after that 0. The height is $\frac58$ metre, reached on evening 3. 2. They are $-1,0,1,2,3$. After that they grow by 1 every evening, so on its right side the hill gets steeper than every line: $\frac12$ is the bottom of a sharp notch. 3. Half a tooth of layer $k$ is $\frac1{2^k}$ metre wide and $\frac1{4^k}$ high, so its sides have the slope $\frac1{2^k}$. These numbers have the total 1, so now the slopes over each place do settle. Even the corners go away. At $\frac12$ the slopes on the right side go to $-\frac12+\frac14+\frac18+\cdots=0$, and on the left side to 0 too. The finished hill is the smooth curve $x(1-x)$.
:::

## History notes

**A curve that came back again and again.** In 1872 Weierstrass gave the Berlin Academy a paper with a continuous function without a slope anywhere, built from cosine waves. It was printed in 1875, by Paul du Bois-Reymond. The hill of zigzags is from 1903. Teiji Takagi called his paper "A simple example of the continuous function without derivative". Others found nearly the same curve later without knowing of him, for example Bartel van der Waerden in 1930, with tenths in place of halves.

**A plague.** Not everybody was pleased. In 1893 Charles Hermite wrote to Thomas Stieltjes that he turned away in fright from this "lamentable plague" of functions without derivatives. In 1899 Henri Poincaré complained about a mass of bizarre functions that were made to look as little as possible like the honest ones that serve some purpose. The study went on all the same. In 1933 a journal asked its readers at which places Takagi's hill is infinitely steep. An answer came in 1936, but it had a mistake that nobody noticed for a long time. It took 77 years until the question was answered correctly.

*Source: P. C. Allaart and K. Kawamura, "The Takagi function: a survey" (2011); A. Pinkus, "Weierstrass and approximation theory" (2000); "The function concept", MacTutor History of Mathematics Archive.*
