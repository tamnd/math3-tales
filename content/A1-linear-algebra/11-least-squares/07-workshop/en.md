---
title: The Observatory Workshop
form: 2
quote: "Until six o'clock the spaghetti is a measuring instrument. After that it is supper."
by: "Notice on the workbench"
---

On the day after the party the observatory was left to itself. Henry slept, the telescope looked at the ceiling, and somebody had put the brass machine to bed under a tea cloth. On the workbench lay the ruler and the table of Sundays, and beside them somebody had put five coins and half a packet of spaghetti. Whoever comes in may try the things out.

## The laboratory

### 1. The covered Sunday

A curve with many bends can learn all measurements by heart. To find out what it has understood, one hides a measurement from it and asks for it afterwards. In the weeks $0$ to $3$ the apple tree was $2,3,5$ and $5$ centimetres high. Here a hand lies on the Sunday of week $4$, and the curves know nothing of it. If you still have that number in your head from the tale of the tree, say it to nobody.

::: {.play #covered-sunday}
![](figs/01-en.svg)

**Which curve forecasts the covered Sunday best?** Say your guess aloud, choose a curve, and lift the hand after that.

On paper it goes like this. Put the four dots on squared paper and leave room for week $4$. Draw a flat line, a slanted line, a curve that bends once, and a curve that bends twice and goes through all four dots. Let each run on to week $4$, and write down the height at which it arrives. Now decide which of them you believe.
:::

This is what comes out. Read it after your guess. On the covered Sunday the tree had $8$ centimetres.

| Curve | Squares on the four Sundays | Its forecast for week 4 | It misses the 8 by |
|---|---:|---:|---:|
| flat | 6.75 | 3.75 | 4.25 |
| straight | 0.70 | 6.50 | **1.50** |
| one bend | 0.45 | 5.25 | 2.75 |
| two bends | **0** | 0 | 8 |

The curve without any fault on the four Sundays forecasts a tree of the height zero. The flat line is too stiff to notice that the tree grows. The curve with two bends has obeyed every small mistake of the ruler. One hidden Sunday can also be unlucky, of course, so people who do this for a living hide each measurement in turn. They square the misses and add them up. It is called **cross-validation**.

### 2. Two strands of spaghetti

You need two strands of dry spaghetti, a sheet of paper, a pencil and a ruler. Lay one strand on the paper and do not move it any more. Lay the other across it and mark the point where they cross. Now push the second strand $3$ millimetres to the side, without turning it, and mark the new crossing. Do this first with a right angle and then with smaller and smaller angles. How far will the crossing move at $5$ degrees?

![Figure 1. The same push at a large angle and at a small one.](figs/02-en.svg)

| Angle between the strands | 90° | 30° | 10° | 5° |
|---|---:|---:|---:|---:|
| Push | 3 mm | 3 mm | 3 mm | 3 mm |
| The crossing moves by | 3 mm | 6 mm | 17 mm | 34 mm |

The push stands at a right angle to the strand that is pushed, and the slide runs along the strand that lies still. Together they make a right triangle. The slide is its longest side, and the push lies opposite the angle between the strands. At $30$ degrees this triangle is half of a triangle with three equal sides, so the longest side is twice the push. For the other angles one needs the sine, which was the height of a point on a turning wheel. The push is the slide times the sine of the angle, and the slide is the push divided by it. For $5$ degrees that is $3/0.087$, about $34$. Between the two looks in the letter there were $0.03$ degrees, and no spaghetti is thin enough for that.

### 3. A ruler that takes the mean

Put a round pencil on the table, across it a ruler of $30$ centimetres, and on the ruler five equal coins with their middles at $9$, $12$, $15$, $18$ and $21$. The ruler balances if the pencil lies under $15$. Now push the last coin from $21$ to $26$. Where must the pencil go? Guess, and then try it.

![Figure 2. Five coins, before and after. The pencil follows the mean, and the middle coin stays where it was.](figs/03-en.svg)

The coins alone balance at $16$. A coin presses the ruler down harder the farther it lies from the pencil. The ruler is level when the distances on the left and on the right have the same sum. From $16$ they are $7+4+1$ on the left and $2+10$ on the right, and both make $12$. So the signed misses add up to $0$, and that is what the normal equation asks of a single unknown. The balance point is the mean, and the mean is the least squares answer.

The coin in the middle, the third from each end, lies at $15$ as before. It is the median, and it does not care how far away the last coin goes. Your pencil will stop a little before $16$, and nothing is wrong with that. The ruler weighs something too, and its weight pulls the balance point towards its own middle, $15$.

## Puzzles

The first ones are easy. For the last two take a chair.

1. Which number $x$ makes $(x-2)^2+(x-4)^2+(x-9)^2$ as small as possible? Which makes $|x-2|+|x-4|+|x-9|$ as small as possible? The upright bars mean the distance without its sign.
2. On a sixth Sunday the apple tree is exactly as high as Henry's line $1.8+1.4t$ says for week $5$. He calculates the line again with all six Sundays. What does he get? No long sum is needed.
3. Fit a line $y=a+bt$ to the points $(0,1)$, $(1,3)$, $(2,4)$ and $(3,7)$. Check that the residual stands at a right angle to both columns.
4. Do puzzle 3 without two equations at once. Count the weeks as $-3,-1,1,3$, and find each unknown alone.
5. In the weeks $0$, $1$ and $2$ something has the heights $1$, $-2$ and $1$. What is the best line? What is special about this list of heights?
6. Three people measure a table. The steel ruler says $10$, and two wooden ones say $12$ and $13$. The steel ruler's errors are usually half as large as those of the wooden ones, so its equation is multiplied by $2$. What is the best answer?
7. The lines $x+y=2$ and $x+(1+\varepsilon)y=2+\varepsilon$ meet at $(1,1)$. The letter $\varepsilon$, a Greek e, stands for a small number. Now the last number is wrong by $\delta$, a small Greek d. By how much does $y$ change? How large must $\varepsilon$ be, if an error of $0.001$ may change $y$ by no more than $0.01$?
8. A model has five independent columns, and somebody has five measurements. Show that it fits them without any error, even if they are five telephone numbers. What does this error of $0$ prove?
9. A curve is measured at eight places in equal steps of a full turn. How many shapes at right angles to each other can you find among $1$ and the waves? The columns have eight numbers, so more than eight are impossible. Look also at a wave that is too quick for the rule in the tale of the telegrams, the one with four ups and downs.

::: {.answers}
**Answers.**

1. The mean $5$, with the squares $9+1+16=26$. For the plain distances it is the median $4$, with the sum $2+0+5=7$. At $5$ the sum would be $8$.
2. The same line. On the first five Sundays no line has a smaller sum of squares, and on the sixth this one adds $0$, the least that is possible.
3. The normal equations are $4a+6b=15$ and $6a+14b=32$, and they give $y=0.9+1.9t$. The residual is $(0.1,0.2,-0.7,0.4)$. Its sum is $0$, and $0\cdot0.1+1\cdot0.2-2\cdot0.7+3\cdot0.4=0$.
4. The columns $(1,1,1,1)$ and $(-3,-1,1,3)$ are at right angles. The amounts are $15/4=3.75$ and $(-3-3+4+21)/20=0.95$. This is the same line, for the new week is $2t-3$, and $3.75+0.95(2t-3)=0.9+1.9t$.
5. The line $y=0$. The list has the dot product $0$ with $(1,1,1)$ and with $(0,1,2)$. It stands at a right angle to everything a line can say, so all of it is residual.
6. A doubled equation counts four times, so the answer is $(4\cdot10+12+13)/6=65/6$, about $10.83$.
7. Subtract the lines: $\varepsilon y=\varepsilon+\delta$, so $y=1+\delta/\varepsilon$. The change is $\delta/\varepsilon$. For $0.001/\varepsilon\le0.01$ we need $\varepsilon\ge0.1$.
8. The matrix is square and its columns are independent, so it has an inverse (Chapter 3), and $A\mathbf x=\mathbf b$ has a solution for every $\mathbf b$. An error of $0$ that comes with every list proves nothing about this one. Ask for a sixth measurement.
9. Eight. There are $1$, then $\cos t$, $\sin t$, $\cos2t$, $\sin2t$, $\cos3t$, $\sin3t$, and the quick up and down $1,-1,1,-1,\dots$, which is $\cos4t$. Its partner $\sin4t$ is $0$ at all eight places and cannot be seen.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| No answer fits all measurements. What now? | Take the one with the smallest sum of squared residuals, $\lVert\mathbf b-A\mathbf x\rVert^2$ | One wild number pulls it far away |
| How does one recognize it? | The residual stands at a right angle to each column | The fit is always unique, but $\hat{\mathbf x}$ only if the columns are independent |
| How does one calculate it? | $A^{\mathsf T}A\hat{\mathbf x}=A^{\mathsf T}\mathbf b$ | $A^{\mathsf T}A$ needs up to twice as many figures |
| And on a machine? | $A=QR$ and $R\hat{\mathbf x}=Q^{\mathsf T}\mathbf b$ | It cannot repair bad data |
| What else can be a column? | Ones, times, powers, waves: whatever is known at each place | With as many independent columns as measurements everything fits |
| When is each unknown found alone? | When the columns stand at right angles | Waves do so at equal steps, powers usually do not |
| How far can one trust the answer? | $\kappa(A)=\sigma_{\max}/\sigma_{\min}$ says how much an error can grow | A small residual does not show it |

::: {.verse}
**The Nearly Right**

| No witness has the truth alone,
| No two will say the same.
| So mix them till a place is shown
| That earns the least of blame.
|
| What still is left when that is done
| Stands square to all they say.
| When two of them are almost one,
| A whisper makes them sway.
|
| Then send for one who saw the thing
| From round the other side,
| And ask what Sunday next will bring
| Before you swell with pride.
:::

## The next door

In the evening Alice wrote the matrices of the chapter under each other, all the $A^{\mathsf T}A$ that they had met. She stopped at the one of the apple tree:

$$B=\begin{bmatrix}5&10\\10&30\end{bmatrix}$$

The two tens did not surprise her. One is the dot product of the ones with the weeks, the other of the weeks with the ones, and a dot product does not ask who was named first. So every $A^{\mathsf T}A$ has the same numbers on both sides of its diagonal. The left side is the mirror image of the right one. Such a matrix is called **symmetric**.

Then she tried something that nobody had asked for. She put $\mathbf x=(1,1)$ on both sides of $B$ and wrote $\mathbf x^{\mathsf T}B\mathbf x$. First comes $B\mathbf x$, which is $(5+10,\ 10+30)=(15,40)$. The small T lays the other $\mathbf x$ down as a row, and a row times a column is a dot product: $1\cdot15+1\cdot40=55$. And $A\mathbf x$ is $(1,2,3,4,5)$, with the squared length $1+4+9+16+25=55$. This was no accident, for $\mathbf x^{\mathsf T}A^{\mathsf T}A\mathbf x$ is always $\lVert A\mathbf x\rVert^2$. Now let $\mathbf x$ walk about on the plane, and draw the number as a height above it. At $(0,0)$ the height is $0$. Everywhere else it is greater, because the two columns of $A$ are independent. Twice as far out in the same direction it is four times as great. So the ground rises on every side, slowly at first and then steeply, and the result is a bowl. This one is long and narrow.

![Figure 3. The numbers of B on both sides of the diagonal, the long bowl that B makes, and an egg with its two axes.](figs/04-en.svg)

Professor Abel looked at the table for a while. Then he opened a wooden box that Frederick the potter had sent him. In it lay bowls, marbles and eggs of stone. Oliver let a marble run in a bowl until it lay still at the bottom. Alice turned an egg in her fingers. However she turned it, it had one long axis and across it a short one, at a right angle, like the noodle on the day before. She had found out why the numbers of $B$ are mirror images. But what have mirror images to do with an egg? And why does the right angle come back every time?
