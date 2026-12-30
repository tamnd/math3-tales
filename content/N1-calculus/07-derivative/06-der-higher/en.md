---
title: How Fast the Fast Gets Faster
form: 2
quote: "I kept perfectly still. It was the cup that left."
by: "Half a cup of tea, speaking from a pair of trousers"
---

On the road from the mill down to the town there are four letter boxes, and the sledge has to stop at each of them. It was drawn by the mule that the miller had lent, and this mule had four ways of starting. Professor Abel still had half a cup of tea. He was wet already, and so he declared the tea to be an instrument, and nobody was allowed to drink it. Alice and Oliver were allowed to come along. They sat behind him on the sacks and looked into the cup. On the open road, where the speed stayed the same, the tea was level, however fast they went. At each start it climbed up the back wall of the cup, and at each stop it climbed up the front. *What does tea measure, if it does not measure the speed?*

## The speed of the speed

Let us write down the speed of the sledge for a few seconds, once on the open road, once at a start and once at a stop.

| | Speed, second by second (m/s) | Change in each second | The tea |
|---|---|---:|---|
| Open road | 4, 4, 4, 4 | 0 | level |
| Start | 0, 2, 4 | 2 | up at the back |
| Stop | 4, 2, 0 | −2 | up at the front |

The tea follows the second column of numbers. It shows how fast the speed changes. The speed is a function of the time, so it can have a derivative too. This is the derivative of the derivative, and it is called the **second derivative**. Let $f(t)$ be the position of the sledge on the road, in metres. Then $f'(t)$ is the speed, with a minus sign if the sledge goes backwards. And $f''(t)$ is the speed of the speed, which is also called the **acceleration**. It is counted in metres a second, for each second, written m/s².

![Figure 1. Three cups on the same sledge, which goes to the right. Only the change of the speed makes the tea slant.](figs/01-en.svg)

How much does the tea slant? Here we take one sentence from physics on trust: with the acceleration $a$ the surface gets about the slope $\frac a{10}$. With $a=2$ this is $\frac15$. In a cup that is $8$ centimetres wide the tea then stands $0.8$ centimetres higher at the back than before. A cup that is full to the brim cannot keep that.

The cork of Chapter 7.1 also has an acceleration. Its distance is $\frac{t^2}{10}$, its speed is $\frac t5$, and the derivative of this is $\frac15$, at each instant the same. In each second the cork gets faster by one fifth of a metre a second. And what comes after that? The derivative of the constant $\frac15$ is $0$.

![Figure 2. The cork: its distance, its speed and its acceleration, one under the other. Each graph shows the slope of the one above it.](figs/02-en.svg)

::: {.verse}
**Half a Cup of Tea**

| We travel fast, the tea is flat.
| We travel slow, the same.
| And nobody can read from that
| How fast or far we came.
|
| But when we start, it climbs behind,
| And when we stop, before.
| The change of speed is all you'll find
| In half a cup, no more.
:::

## Three letter boxes

"Then a start is a start," said Oliver. "First the speed is nothing, and then it is something." The professor gave him the pencil and made him write down what the mule did. Before the instant $0$ the sledge stood still each time.

| Letter box | Position after $t$ seconds | Speed | Second derivative | At the instant $0$ |
|---|---:|---:|---:|---|
| first | $2t$ | $2$ | $0$ | the speed jumps from 0 to 2 |
| second | $t^2$ | $2t$ | $2$ | the speed does not jump, the second derivative does |
| third | $\frac{t^3}3$ | $t^2$ | $2t$ | neither of them jumps |

At the first box the mule was in full swing before the rope was tight. The graph of the position has a corner, and at $0$ there is no speed, as with the wheel in Chapter 7.3. A quarter of the tea was gone. At the second box the sledge had a speed at each instant, and it began with $0$. But from one instant to the next the tea stood slanted, and it splashed. At the third box the mule was thinking of something else. For a whole second it leaned into the rope little by little. The tea leaned back little by little too, and not one drop was lost.

![Figure 3. Three starts. In the top row the position, below it the speed, below that the second derivative. The orange corner moves down one step each time, and below it there is a jump. The last graph of the first start is pale, because at 0 there is not even a first derivative.](figs/03-en.svg)

In the top row the second and the third start look nearly the same. You need the tea to see the difference.

## The fourth letter box

At the fourth box the mule went too far, up a small slope. The sledge slid back, and the mule held it by the rope, so that it got slower and slower. It stood still just at the box, and set off again at once. We count the position from the box, forward is plus, and the instant $0$ is the one at which the sledge stands there. In the last two seconds before it the position was $t^2$, and from then on it was $t^3$. So at the time $-2$ the sledge was $4$ metres past the box, and its speed was $2\cdot(-2)=-4$. That means $4$ metres a second backwards.

Oliver calculated with care. Both formulas give the position $0$ at the instant $0$. The speeds are $2t$ and $3t^2$, and both give $0$ too. "They fit," he said. "It is one smooth ride." And he took the cup and held it full of confidence over his own knees.

Now to the next step. The second derivatives are $2$ on the left and $6t$ on the right. At $0$ one says $2$, and the other says $0$. The tea had been standing slanted, and from one instant to the next it was to be level. Oliver now had trousers like the professor's.

![Figure 4. The fourth start. The positions meet, the speeds meet, and the second derivatives do not.](figs/04-en.svg)

At a joint one must not only compare the formulas. One must take the difference quotient, and take it anew for each order. For the speed at $0$ it is $\frac{f(h)}h$, and this is $h$ on the left and $h^2$ on the right. Both go to $0$, so $f'(0)=0$. For the second derivative it is $\frac{f'(h)}h$. This is $2$ on the left and $3h$ on the right. There is no common limit, and so $f''(0)$ does not exist.

::: {.verse}
**At the Joint**

| The places meet, the speeds meet too,
| And still there's tea outside.
| The next one falls to nought from two.
| And that no cup can hide.
|
| So put the quotient to the test
| At every step anew.
| One step may hold like all the rest,
| The next may break in two.
:::

## Down to nothing, or never

One can go on. The derivative of $f''$ is $f'''$, and because the strokes soon get hard to count, one writes a number in brackets from about the fourth on: $f^{(4)}$, and in general $f^{(n)}$. The brackets say that this is not a power. Let us try it with two functions:

| | $f$ | $f'$ | $f''$ | $f'''$ | $f^{(4)}$ |
|---|---:|---:|---:|---:|---:|
| a polynomial | $x^3-2x$ | $3x^2-2$ | $6x$ | $6$ | $0$ |
| one over $x$ | $\frac1x$ | $-\frac1{x^2}$ | $\frac2{x^3}$ | $-\frac6{x^4}$ | $\frac{24}{x^5}$ |

A polynomial loses one power at each step, and in the end nothing is left. With $\frac1x$ it goes the other way. By Chapter 7.5 the derivative of $\frac1{x^n}$ is $-\frac n{x^{n+1}}$. So each step brings a new factor, first $1$, then $2$, then $3$, and a new minus sign. So the $n$-th derivative is $\frac{n!}{x^{n+1}}$, with a minus sign if $n$ is odd. Here $n!$ means $1\cdot2\cdot3\cdots n$.

For a product the rule of the two strips is used twice. From $f'g+fg'$ we get $f''g+f'g'$ and $f'g'+fg''$, together

$$(fg)''=f''g+2f'g'+fg''.$$

These are the numbers $1,2,1$ from $(a+b)^2=a^2+2ab+b^2$. There $ab$ comes twice, once as $a\cdot b$ and once as $b\cdot a$. Here $f'g'$ comes twice, because $f$ can get its stroke first, or $g$.

## A ladder

So there are different degrees of smoothness, and they have names. A function on an open interval is of **class $C^0$** if it is continuous. It is of class $C^1$ if it has a derivative everywhere and this derivative is continuous, and of class $C^2$ if the same holds for the second derivative too. This goes on for each $k$. What is in $C^2$ is also in $C^1$, for where there is a second derivative, the first one has no jump, by Chapter 7.3.

![Figure 5. The ladder of smoothness. Each start of the mule stands on the highest rung that it reaches.](figs/05-en.svg)

The starts of the mule show that each rung is a real one. The first is in $C^0$ only, the second and the fourth are in $C^1$ and not in $C^2$, and the third is in $C^2$ and not in $C^3$. Polynomials stand above all rungs. One can take their derivative as often as one likes, and this is called $C^\infty$ or **smooth**.

Why does one ask that the derivative be continuous? Because it need not be. The function $x^2\sin\frac1x$ from Chapter 7.3, with the value $0$ at $0$, has a derivative everywhere, and at $0$ it is $0$. At all other places the rules give the slope $2x\sin\frac1x-\cos\frac1x$. (That the cosine is the derivative of the sine comes in Chapter 16.) Close to $0$ the first part is very small, but the second swings between $-1$ and $1$ again and again. So the derivative exists at each place, and still it is not continuous.

What is all this good for? A force makes an acceleration and not a speed, and so physics is written with second derivatives. And whoever lays rails must not join a straight piece directly to a circle. The place and the direction would fit, but the bend would begin all at once, and each cup on the train would notice. So one puts a piece between them in which the bend grows little by little.

## The road so far

![Figure 6. From the cup of tea to the ladder.](figs/06-en.svg)

At the bottom of the hill two posts stood by the road, a kilometre apart. At each a clerk sat in a small hut and wrote down in a book when a sledge went by, to the second, and sent the time to the other one by telegraph. That was all they did. Between the posts there was a wood, and nobody saw the road there. The professor held the empty cup out into the wind to dry it. Then he asked the second clerk how fast they had been in the wood. The clerk looked at the two times, and he began to smile. What could he know?

## The mathematical secret

> **Higher derivatives.** Let $f$ be differentiable on an open interval. If $f'$ is differentiable at $a$, then
> $$f''(a)=(f')'(a)$$
> is the **second derivative** of $f$ at $a$. In the same way $f^{(n)}=\bigl(f^{(n-1)}\bigr)'$, and $f^{(0)}=f$.
>
> **Classes.** $f$ is of **class $C^k$** on an open interval if $f^{(k)}$ exists at each point of it and is continuous. $f$ is **smooth**, or of class $C^\infty$, if this is so for each $k$. Then
> $$C^\infty\subseteq\dots\subseteq C^2\subseteq C^1\subseteq C^0,$$
> and each step from $C^{k+1}$ to $C^k$ brings in new functions.

The sign $\subseteq$ means "is contained in". So each class lies in the next one on its right, and the smooth functions lie in all of them.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Second derivative | The slanted tea | How fast the speed changes |
| $f^{(n)}$ | Strokes, and then a number in brackets | Going on as long as it goes |
| $(fg)''$ | 1, 2, 1 | The product rule, used twice |
| The joint | The trousers of Oliver | A check with the quotient for each order |
| Class $C^k$ | The ladder of the mule | To say how smooth a function is |

## Think about it

1. A sledge goes $5$ metres a second and the tea is level. What can you say about the acceleration? And if the tea is level in a sledge that stands still?
2. The function $x\,|x|$ is $x^2$ on the right of $0$ and $-x^2$ on the left. On which rung of the ladder does it stand?
3. Find the second derivative of $x^2\cdot x^3$, once with the rule for the product and once directly.

::: {.answers}
**Answers.** 1. In both cases it is $0$. The tea cannot tell the two sledges apart. 2. The derivative is $2x$ on the right and $-2x$ on the left. At $0$ the quotient is $\frac{h\,|h|}h=|h|$ and goes to $0$. So $f'(x)=2\,|x|$ everywhere. That is continuous, but it has a corner at $0$. So the function is in $C^1$ and not in $C^2$. 3. The rule gives $2\cdot x^3+2\cdot2x\cdot3x^2+x^2\cdot6x=20x^3$. Directly: $x^5$ has the derivative $5x^4$, and this has the derivative $20x^3$.
:::

## History notes

**Equal increases in equal times.** In his "Two New Sciences" Galileo Galilei defined the evenly accelerated motion: in equal times the speed gets equal increases. One of his speakers proposes something else, namely that the speed grows with the *distance* that has been covered. The answer is that this is wrong, and that the author himself had shared the same error for some time. In our words the right definition says that the derivative of the speed is constant. The cork in the channel is such a motion.

*Source: Galileo Galilei, "Two New Sciences", translated by H. Crew and A. de Salvio, Third Day, Galileo and Einstein, University of Virginia.*

**Strokes and letters.** The strokes in $f'$ and $f''$ come from Joseph-Louis Lagrange. He used them in 1797 in his book "Théorie des fonctions analytiques". Gottfried Wilhelm Leibniz had written $dx$ and $dy$ since a manuscript of November 1675, more than a hundred years earlier. Both ways are still in use. In the letters of Leibniz the second derivative is written $\frac{d^2f}{dx^2}$. The strokes are shorter, and the letters say by what one takes the derivative.

*Source: J. Miller, "Earliest Uses of Symbols of Calculus", MacTutor.*
