---
title: Bowl or Saddle
form: 2
quote: "I am not lost. I am having a rest."
by: "A marble, from under the wardrobe"
---

Professor Abel came back from his tea and shut the door behind him, and with that he had ruined an experiment of forty minutes.

The experiment lay on the floor. More exactly, it had lain there until the door shut. It was a marble, and the night layer had left it together with a floor in one piece, whose height at $(x,y)$ is

$$f(x,y)=x^4-2x^2+y^2.$$

"Can stay in three places. But will it?" said his note. Alice and Oliver had found the three places: $(-1,0)$, $(0,0)$ and $(1,0)$. At each of them the marble had lain perfectly still. Then the door shut, somewhere far away, and the marble in the middle rolled off, picked up speed and lay down at $(1,0)$ as if it had always lived there. They put it back three times. Three times somebody coughed or sat down, and it was gone. At $(1,0)$ one could stamp one's feet, and the marble only rocked a little.

![Figure 1. The floor x⁴ − 2x² + y² with its three places of rest. The two outer marbles stay. The one in the middle waits for a cough.](figs/01-en.svg)

"The middle must be crooked," said Oliver. But a level laid there showed no slope in any direction, exactly as at the two others. What does the middle lack?

## A walk of one step

The formula has a fourth power in it, and the floor layer knows only squares. So Alice asked for less. She did not want to know the whole floor, but only what one sees within a small step from $(1,0)$. Put $x=1+h$ and open the brackets:

$$f(1+h,y)=-1+4h^2+4h^3+h^4+y^2.$$

Look at what is missing. There is a number, and there are squares and higher powers, but there is no term with $h$ alone. That term would be the slope, and at a place with a slope no marble stays. At $x=\frac12$, for example, the same sum gives $-\frac7{16}-\frac32h$ and so on: here the floor falls to the right, and off it goes. In general the term is $(4x^3-4x)h$, and $4x^3-4x=4x(x-1)(x+1)$ is zero at $0$, $1$ and $-1$ only. In the direction of $y$ the slope is $2y$. So there are exactly three places of rest. Another name for such a place is **critical point**.

Now cut off the powers above the square. What remains is $-1+4h^2+y^2$, a height and a quadratic form. How much does one lose by that?

| Step h | True height at (1 + h, 0) | Height −1 + 4h² | Error |
|---|---:|---:|---:|
| 1 | 8 | 3 | 5 |
| 1/2 | 0.5625 | 0 | 0.5625 |
| 1/10 | −0.9559 | −0.96 | 0.0041 |
| 1/100 | −0.99959599 | −0.9996 | 0.00000401 |

One step of length 1 away the short formula is worth nothing. But from $\frac1{10}$ to $\frac1{100}$ the form $4h^2$ gets a hundred times smaller, and the error about a thousand times. The closer one looks, the less one sees of it.

![Figure 2. A cut through the floor along the x axis. The dashed lines are the short formulas, −1 + 4h² near 1 and −2h² near 0. Near the marbles they lie on the floor.](figs/02-en.svg)

So near a place of rest a smooth floor is made of a height, a quadratic form and a crumb. And for quadratic forms there is a drawer with six kinds.

## Two signs decide

At $(1,0)$ the form is $4h^2+y^2$, with two pluses. Its signature, the count of pluses, minuses and zeros from the last tale, is $(2,0,0)$. All ways lead up. Can the crumb spoil this? For steps with $|h|\le\frac1{10}$ the term $4h^3$ is at most a tenth of $4h^2$, so $4h^2$ always wins. The place is a **bowl**, or in the language of the textbooks a strict local minimum. At $(-1,0)$ it is the same.

In the middle the formula itself is already short: $-2x^2+y^2+x^4$. The form $-2x^2+y^2$ has one minus and one plus. If the marble is pushed along $y$, it comes back. If it is pushed along $x$, it goes away, and it need not be pushed exactly along $x$: a trace of $x$ in the push is enough. This is a **saddle**. It goes up towards the head and the tail of the horse and down along the legs of the rider. Two minuses would be a **hill**, a strict local maximum, where the marble leaves in any direction.

Whoever has learned to differentiate does not open brackets. The second derivatives in all pairs of directions fill a symmetric plate $H$, the **Hessian matrix**, and the form near the place of rest is $\frac12\mathbf h^{\mathsf T}H\mathbf h$ for a step $\mathbf h$. Here $H$ has the diagonal $12x^2-4$ and $2$ and zeros beside it. At $(\pm1,0)$ that is $8,2$, and in the middle $-4,2$. Each is twice the number we had, with the same sign. So for the kind of the place one has to count signs in the Hessian matrix, by any way that one likes.

::: {.verse}
**The Marble's Report**

| I lay in the bowl and I slept like a log.
| You pushed me: I came running back like a dog.
| I lay on the saddle as still as could be,
| Till somebody shut the door after his tea.
|
| So do not be sure when you see me at rest:
| A push or a cough is a much better test.
| If each way is up, I shall stay where I lie.
| If one way is down, you may wave me goodbye.
:::

## Two pushes are not enough

Oliver now tested floors on his own. "One push along $x$, one push along $y$. Both times up, so it is a bowl," he reported from the next hall. He had written down the height, too: $x^2+3xy+y^2$. The marble was already under the wardrobe.

Along $x$ and along $y$ the height rises like $x^2$ and like $y^2$, that is true. But at $(1,-1)$ it is $1-3+1=-1$. The cross term, which sleeps on the axes, makes a way down between them. In squares the floor is $(x+\frac32y)^2-\frac54y^2$, one plus and one minus. A saddle.

![Figure 3. The floor x² + 3xy + y² from above. Along both axes it goes up. In the white parts it is lower than in the middle.](figs/03-en.svg)

And if one of the numbers is $0$? Then the form says nothing in one direction, and there the crumb decides. The floors $x^4+y^2$ and $-x^4+y^2$ have the same form $y^2$ at the middle, one plus and one zero. On the first the marble stays. On the second it leaves along $x$, slowly at first, but it leaves. A zero does not mean flat. It means: look closer.

![Figure 4. Left x⁴ + y², right −x⁴ + y². Both have the form y² at the middle, and only one of them holds the marble.](figs/04-en.svg)

| Form near the place of rest | The place is |
|---|---|
| only pluses | a bowl, strict local minimum |
| only minuses | a hill, strict local maximum |
| a plus and a minus, perhaps zeros too | a saddle |
| a zero, and no two different signs | not decided |

The table holds for any number of directions, and chemists use it for dozens. A molecule has an energy for each position of its atoms. Its lasting shapes are bowls of this energy. To go from one shape to another it must climb out of its bowl, and as a rule the cheapest way leads over a saddle with a single minus. How high the saddle lies decides how fast the reaction runs. Our floor is a small example: two bowls at height $-1$, and between them a pass at height $0$.

## The shore

The floor layer has a method of her own. She takes a watering can, pours, and looks at the shore. All points of a shore have the same height, and near a place of rest the shore shows the signs. In a bowl one gets a puddle with the shape of an ellipse. At a saddle the water comes from two sides, and the shores are the two branches of a hyperbola.

![Figure 5. Shores of the floor x⁴ − 2x² + y² at seven heights. Around the outer places they are almost ellipses, near the middle almost hyperbolas. At height 0 the shore crosses itself.](figs/05-en.svg)

Therefore the signature also sorts the curves of degree two. In suitable rods a form has only $1$, $-1$ and $0$ as its numbers, and other rods stretch and slant a curve, but an ellipse stays an ellipse. In space it is the same with surfaces.

| Pluses and minuses | Q = 1 | Q = 0 | Q = -1 |
|---|---|---|---|
| 2 and 0 | ellipse | a point | nothing |
| 1 and 1 | hyperbola | two crossing lines | hyperbola |
| 1 and 0 | two parallel lines | a line | nothing |
| 3 and 0, in space | ellipsoid | a point | nothing |
| 2 and 1, in space | hyperboloid of one sheet | cone | hyperboloid of two sheets |

![Figure 6. The surfaces x² + y² − z² = 1, 0 and −1. One form, three heights.](figs/06-en.svg)

If the middle of a curve is not at zero, one looks for the place of rest first. For $x^2+4xy+y^2-2x-4y$ it is $(1,0)$, and there the floor is $(x-1)^2+4(x-1)y+y^2-1$: our old saddle, moved by one step. This place is the **centre** of all its shores. The floor $x^2-y$ has a slope everywhere and no place of rest. So its shores have no centre. They are parabolas.

## The road so far

![Figure 7. From a marble that will not stay to signs, and from signs to shores.](figs/07-en.svg)

The professor promised to shut doors more softly. The marble got a mat at $(1,0)$ and has not moved since.

In the hall behind that door stands a meter that somebody has marked as broken. Whoever stands on it with both feet and pushes them the same way reads $0$, whichever way he pushes. No bowl, no saddle, no plus and no minus: is there anything left that such a meter could measure?

## The mathematical secret

> **Second derivative test:** let $f:\mathbb R^n\to\mathbb R$ have continuous second derivatives, and let all first derivatives be zero at $\mathbf a$. Let $H$ be the symmetric matrix of the second derivatives at $\mathbf a$. Then
>
> $$f(\mathbf a+\mathbf h)=f(\mathbf a)+\tfrac12\mathbf h^{\mathsf T}H\mathbf h+r(\mathbf h),$$
>
> where $r(\mathbf h)/\lVert\mathbf h\rVert^2\to0$ for $\mathbf h\to\mathbf 0$. If $H$ has only pluses in its signature, $\mathbf a$ is a strict local minimum. If it has only minuses, $\mathbf a$ is a strict local maximum. If it has at least one of each, $\mathbf a$ is a saddle. In all other cases the test does not decide.
>
> **Quadrics:** if $\mathbf x^{\mathsf T}A\mathbf x+2\mathbf b^{\mathsf T}\mathbf x+c=0$ has a centre, that is a solution $\mathbf x_0$ of $A\mathbf x_0=-\mathbf b$, then a shift by $\mathbf x_0$ removes the linear terms. Up to an invertible linear map the shape then depends only on the signature of $A$ and on the sign of the number that is left.

The first formula is taken from calculus, where it is called Taylor's theorem. The rest is our tale: if the least eigenvalue of $H$ is positive, then the form grows at least like this number times $\frac12\lVert\mathbf h\rVert^2$, and near $\mathbf a$ the crumb $r$ is smaller than that.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Place of rest | No term with $h$ alone | Find the candidates |
| Height, form, crumb | The error gets smaller faster than the form | Replace a hard floor by an easy one |
| Count the signs of $H$ | Bowl, hill, saddle | Tell minimum, maximum and pass apart |
| A zero | $x^4+y^2$ beside $-x^4+y^2$ | Know when the test is silent |
| Shore | Watering can | Read curves and surfaces from the signature |

## Think about it

1. Find the two places of rest of $x^3-3x+y^2$. What are they?
2. Which curve is $3x^2+2xy+3y^2=1$? Count the signs first.
3. Which surface is $x^2-y^2-z^2=1$? Turn it into a line of the table by changing all signs.

::: {.answers}
**Answers.** 1. The slope along $x$ is $3x^2-3$, zero at $1$ and $-1$, and $y$ must be $0$. Near $(1,0)$ the floor is $-2+3h^2+y^2$ and a crumb $h^3$, so it is a bowl. Near $(-1,0)$ it is $2-3h^2+y^2$ and a crumb $h^3$, so it is a saddle. 2. The plate is $\begin{pmatrix}3&1\\1&3\end{pmatrix}$, with the eigenvalues $4$ and $2$. Two pluses and height $1$: an ellipse. 3. With all signs changed it says $y^2+z^2-x^2=-1$. Two pluses, one minus, height $-1$: a hyperboloid of two sheets, one on each side along the $x$ axis.
:::

## History notes

**A name with a protest.** Otto Hesse from Königsberg wrote about curves and brought a determinant of second derivatives into the subject in the 1840s. It was the English mathematician Sylvester who called it "the Hessian", and he did it with a sigh: it is so named, he wrote, but it ought to be termed "the first Boolian Determinant", after George Boole. Nobody followed him in that. Boole has his name on other things, and Hesse's stands beside each bowl and each saddle.

*Source: J. J. O'Connor and E. F. Robertson, "Ludwig Otto Hesse", MacTutor. J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*

**One theme for a life.** Marston Morse served in the ambulance corps of the American army in the First World War and was decorated for it. In 1925 he published a paper on the relations between the critical points of a function with $n$ variables. It asks what the numbers of bowls, saddles and hills of one floor have to do with each other. Out of it grew what is now called Morse theory. He wrote about 180 papers and eight books, and he stayed with this theme all his life.

*Source: J. J. O'Connor and E. F. Robertson, "Harold Calvin Marston Morse", MacTutor.*
