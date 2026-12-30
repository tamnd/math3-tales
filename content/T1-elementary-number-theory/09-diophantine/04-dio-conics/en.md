---
title: One Point Gives Them All
form: 2
quote: "I merely went where the cat went. The geometry came of its own accord."
by: "A ball of string"
---

Euclid the cat found the second nail, and he never noticed. The round hole in the gable was to become a window, and its hoop of thin wood needed nails, exactly on the circle. Hollakarr drew two lines through the centre, one level and one upright. The place of a nail is two numbers, how far to the right and how far up. Her measuring staff shows whole metres and, between them, fractions with any denominator you like. In this village no board is cut in half, but a staff may carry as many marks as it can bear.

The circle was $x^2+y^2=2$. One nail was easy, for $1^2+1^2=2$, and so it went to $(1,1)$. Oliver held the staff and looked for the next one. He went to the right by $\frac{11}{10}$, but the height above that place was a root and no fraction. With $\frac{12}{10}$ and $\frac{13}{10}$ it was the same. Then he needed a rest.

A ball of string was tied to the first nail. Euclid saw it, jumped at it, and chased it straight across the window. If you have one good point, how do you find the others?

## A point that a staff can reach

A point is called a **rational point** if both its coordinates are rational, that is, fractions of two whole numbers. The word comes from *ratio*. The point $(\frac7{13},-\frac{17}{13})$ is rational, and $(\sqrt2,0)$ is not.

Oliver believed that such points are pure luck. A circle has endlessly many points, he said, and fractions are close together everywhere, so the finer the marks, the more nails you hit. If you hit none, take finer marks. We shall see what a circle can do to this belief.

![Figure 1. The first nail and Oliver's three tries. Above each of his marks the circle has a point, but its height is a root.](figs/01-en.svg)

## Where the cat went

The string ran from the nail $(1,1)$, and for each step to the right it rose by two steps. We say that its slope is $2$. So a point on the string is $(1+s,\,1+2s)$, where $s$ is the number of steps to the right, and a negative $s$ goes to the left. When is this point on the circle?

$$(1+s)^2+(1+2s)^2=2$$

Multiply out. On the left stands $2+6s+5s^2$, and the $2$ goes away against the $2$ on the right:

$$5s^2+6s=s(5s+6)=0$$

One answer is $s=0$, the nail itself. The other is $s=-\frac65$, and this gives the point $(-\frac15,-\frac75)$. Its squares are $\frac1{25}$ and $\frac{49}{25}$, together $2$. The cat had run over a rational point, and lay down on it. (By the way, Oliver had stopped one mark too early. Above $\frac{14}{10}$ the height is $\frac15$.)

Why did a fraction come out, and not some ugly root? Because the $2$ went away. It went away because the nail is on the circle. After that each part contains $s$, one $s$ can be taken out, and what remains is an equation without any squares. Such an equation with fractions in it has a fraction as its answer.

![Figure 2. Strings from the nail at (1, 1). Each slope that is a fraction gives one more rational point.](figs/02-en.svg)

There is nothing special about slope $2$. Take any fraction $t$ as slope, and in the same way you get $s=0$ or $s=-\frac{2(1+t)}{1+t^2}$, which is a fraction again. So Alice won the string back from the cat and made a table.

| Slope $t$ | $s$ | The new nail |
|---:|---:|---|
| $0$ | $-2$ | $(-1,\,1)$ |
| $\frac12$ | $-\frac{12}5$ | $(-\frac75,\,-\frac15)$ |
| $\frac13$ | $-\frac{12}5$ | $(-\frac75,\,\frac15)$ |
| $2$ | $-\frac65$ | $(-\frac15,\,-\frac75)$ |
| $3$ | $-\frac45$ | $(\frac15,\,-\frac75)$ |
| $5$ | $-\frac6{13}$ | $(\frac7{13},\,-\frac{17}{13})$ |

There are endlessly many slopes, and so there are endlessly many nails. And is one missing? Take any rational point of the circle other than the first nail, and pull the string through it. How far it goes up and how far it goes right are both fractions, and so the slope is a fraction, or the string is upright. The point was on the list all along. (With slope $-1$ the string only touches the circle at the nail, and $s$ is $0$ both times.)

::: {.verse}
**The Cat's Geometry**

| The cat took hold of a ball of string
| And thought it was a living thing.
| He chased it down, he chased it wide,
| It ran across to the other side,
| And there it crossed the ring once more
| Where no one had put a nail before.
| "How clever!" Alice told him. "How?"
| The cat lay down and raised one brow,
| And went to sleep on the answer. So
| Nobody else was allowed to know.
:::

## What the string needs

It works for more than circles. A curve is called a **conic** if its equation has degree two. That means: it may have $x^2$, $y^2$ and the product $xy$ in it, and nothing higher. Circles are conics, and so are ovals and the paths of thrown potatoes. If you have one rational point on a conic, then each string from it with a rational slope finds one more, unless it only touches the curve there.

But it needs all that we used. The first nail must be rational. The slope must be rational. And the degree must be two, so that after taking out one $s$ only a simple equation is left. With cubes there remains an equation with a square in it, and its answers may be ugly again. Last, the curve must not be made of two straight lines, or a string could run along one of them and never leave it.

This has a use. When a computer turns a picture, it multiplies with two numbers, the coordinates of a point on the circle of radius $1$. If you take a rational point, for instance $(\frac35,\frac45)$, then fractions stay fractions, and nothing has to be rounded. And since the slope can be any fraction, there is a rational point as near as you like to the turn that you want.

![Figure 3. A square turned by the point (3/5, 4/5). All corners lie on whole numbers before the turn and after it.](figs/03-en.svg)

## The window that takes no nail

In the other gable there was a second hole, a little larger, $x^2+y^2=3$. Oliver knew how it is done now. He needed only the first nail. He tried tenths, then hundredths. Then he asked for a staff with thousandths, and after that he asked for supper.

Alice looked at what a nail would mean. Two fractions can be written with one denominator $Z$, as $\frac XZ$ and $\frac YZ$. If we shrink as far as we can, then $X$, $Y$, $Z$ have no common divisor. Now multiply by $Z^2$:

$$X^2+Y^2=3Z^2$$

So the search with all its thousandths was a question about whole numbers. And whole numbers can be asked for their remainders. A square leaves $0$ or $1$ when it is divided by $3$, never $2$. So $X^2+Y^2$ can be divided by $3$ only if both squares leave $0$, which means that $3$ divides $X$ and $Y$. But then $9$ divides $X^2+Y^2$, so $9$ divides $3Z^2$, so $3$ divides $Z$ as well. All three have the divisor $3$, and we had taken out all common divisors before. So there is no such $X$, $Y$, $Z$.

On this circle there are endlessly many points, and between any two of them there are more. Not one has two rational coordinates. It passes between all the marks of all the staffs in the world. Oliver's rule, that finer marks must hit in the end, was wrong on the whole circle at once.

![Figure 4. The circle x² + y² = 2 on a grid of fifths, and the circle x² + y² = 3 on the same grid. The first one meets twelve corners of the grid, the second meets none.](figs/04-en.svg)

## A question that you can ask first

So there are two sorts of circles, those with endlessly many rational points and those with none. For which $n$ does $x^2+y^2=n$ have one? Look at prime numbers $n$.

| Circle | First nail | A square that is one below a multiple of $n$ |
|---|---|---|
| $x^2+y^2=5$ | $(1,2)$ | $4=5-1$ |
| $x^2+y^2=7$ | none | no: squares leave $0,1,2,4$, never $6$ |
| $x^2+y^2=11$ | none | no: squares leave $0,1,3,4,5,9$, never $10$ |
| $x^2+y^2=13$ | $(2,3)$ | $25=2\cdot13-1$ |

If there is a nail, then $X^2+Y^2$ is a multiple of $n$, and from this you can make a square that is one below a multiple. Take $2^2+3^2=13$. Multiply both numbers by $9$, because $3\cdot9=27$ leaves the remainder $1$. The other one becomes $18$ and leaves $5$. And $5^2+1^2=26$ is a multiple of $13$ again, so $25$ is one below it. For a prime $n$ there is such a helper as the $9$ for each $Y$ that is not a multiple of $n$. (If $Y$ is a multiple of $n$, then so are $X$ and $Z$, as with $3$, and that cannot be.) So where there is no such square, there is no nail. The surprise is the other direction: where there is one, a nail exists. This is much harder, and we take it on trust here.

The same holds for each equation $aX^2+bY^2+cZ^2=0$ with whole numbers that are not $0$. (For the circle with $3$ we have $a=1$, $b=1$, $c=-3$.) First take out all squares and common divisors, until no two of $a$, $b$, $c$ have a common prime. Then there are only a few tests. The three signs must not be all the same. And let $p$ be a prime that divides one of the three. Then the part with this coefficient is a multiple of $p$ whatever you do, so the other two parts together must be a multiple of $p$ too. The test is passed if this can happen with two unknowns that are not multiples of $p$. If one test fails, there is nothing to look for. If all tests are passed, there is an answer besides $0,0,0$. This is **Legendre's theorem**.

Try it on $X^2+2Y^2=11Z^2$. The signs are $+$, $+$, $-$, which is allowed. The prime $2$ divides the middle part, so $X^2-11Z^2$ has to be even, and $X=Z=1$ gives $-10$. The prime $11$ divides the last part, so $X^2+2Y^2$ has to be a multiple of $11$, and $X=3$, $Y=1$ gives $11$. All tests are passed, so there must be an answer, and here it is near: $3^2+2\cdot1^2=11\cdot1^2$. Now $X^2+Y^2=3Z^2$. The prime $3$ asks for two squares that make a multiple of $3$ together, though neither $X$ nor $Y$ is a multiple of $3$. But then both squares leave $1$, and together they leave $2$. The test fails.

![Figure 5. Five equations and their tests. A tick means that the test is passed. A crossed cell stops the search before it begins. Where all tests are passed, an answer exists.](figs/05-en.svg)

Think how much this saves. The search through all fractions has no end. The tests have one, for only a few primes divide $a$, $b$ or $c$. That small tests at each prime and a look at the signs together decide the great question is called the **Hasse principle**. It holds for equations with squares. For cubes it can fail: $3X^3+4Y^3+5Z^3=0$ passes each test, and still has no answer but $0,0,0$.

## The road so far

![Figure 6. First ask the primes, then find one nail, then send the cat.](figs/06-en.svg)

Hollakarr nailed the hoop of the first window with twelve nails. For the second one she took glue.

::: {.verse}
**The Window without a Nail**

| You may search it with tenths, you may search it with more,
| You may wear out your ruler, your knees and the floor.
| The ring has more points than the sea has of fish,
| And not one has two fractions, however you wish.
| But ask number three, and the three shakes its head:
| "Two squares, and not mine? Then go home, go to bed."
| It needs but a moment, and you need a year,
| So ask it before you start measuring here.
:::

After supper Oliver sat at the table with the box of blocks. He had had enough of round things. He laid a square of five by five, and two blocks were left in his hand. He pushed and piled, and all at once the twenty-five and the two made a cube, three by three by three, without a hole in it. A square and two is a cube! He asked for the cat, so that the cat could run and find the next one. But this curve has a cube in it, and a string has no hold there. How do you find the next one, and is there a next one at all?

## The mathematical secret

> A **rational point** of a curve is a point of it with two rational coordinates. A **conic** is a curve given by an equation of degree $2$.
>
> **One point gives all.** Let a conic with rational coefficients, not made of two lines, have a rational point $P$. Then each line through $P$ with rational slope, and the vertical line, meets the conic in at most one more point, and this point is rational. Each rational point other than $P$ is found in this way.
>
> **Legendre's theorem.** Let $a,b,c$ be nonzero integers, squarefree, and no two with a common divisor. Then $aX^2+bY^2+cZ^2=0$ has a solution other than $(0,0,0)$ if and only if $a,b,c$ do not all have the same sign and
> $$-bc,\quad -ca,\quad -ab$$
> are squares modulo $|a|$, $|b|$, $|c|$, in this order.

How to read the signs: *squarefree* means that no square except $1$ divides the number. "Square modulo $|c|$" means that some square leaves the same remainder when it is divided by $c$ without its sign. For $X^2+Y^2-3Z^2=0$ the last condition asks if $-1$ is a square modulo $3$, and it is not.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rational point | A nail that the staff can reach | Turn whole numbers into geometry |
| String with slope $t$ | The path of the cat | From one point to all others |
| The $2$ goes away | One $s$ can be taken out | Why no root appears |
| No first point | A window with glue | See that finer marks do not help |
| Legendre's theorem | Tests at the primes | Know before you search |
| Hasse principle | All small doors open, so the great one opens | True for squares, not always for cubes |

## Think about it

1. Take the slope $t=-2$ from the nail $(1,1)$. Which nail do you find on $x^2+y^2=2$?
2. The circle $x^2+y^2=5$ has the nail $(1,2)$. Pull a string with slope $1$ from it. Where does it meet the circle again?
3. Does $x^2+y^2=21$ have a rational point? Ask number $3$.

::: {.answers}
**Answers.** 1. Here $s=-\frac{2(1-2)}{1+4}=\frac25$, so the nail is $(\frac75,\frac15)$. Its squares are $\frac{49}{25}$ and $\frac1{25}$. 2. $(1+s)^2+(2+s)^2=5$ gives $2s^2+6s=0$, so $s=-3$ and the point is $(-2,-1)$. 3. No. From $X^2+Y^2=21Z^2$ it follows that $3$ divides $X$ and $Y$. Then $9$ divides $21Z^2$, and since $21$ has only one $3$ in it, $3$ divides $Z$. So the three numbers always have a common divisor, and that cannot be.
:::

## History notes

**The string without a string.** Diophantus of Alexandria did all this without a picture. In the ninth problem of his second book he takes the number $13=2^2+3^2$ and wants to split it into two other squares. He calls the first side $x+2$ and the second $2x-3$, adds the squares, and the $13$ goes away on both sides. What is left gives $x=\frac85$, and the squares belong to $\frac{18}5$ and $\frac15$. That is our string from a nail, with the slope $2$, only that nobody had yet drawn the circle to it.

*Source: T. Heath, "Diophantus of Alexandria", second edition, Cambridge 1910, book II, problem 9.*

**A principle from October.** In 1920 Helmut Hasse left Göttingen and went to Kurt Hensel in Marburg. In October of the same year he found the principle that now has his name: if an equation made of squares passes the tests at all primes, and has an answer in real numbers, then it has one in fractions. It became part of his thesis of 1921. Legendre had written on such equations in 1785 already. So more than a century lies between the two names that stand next to each other in Alice's notebook.

*Sources: MacTutor History of Mathematics, "Helmut Hasse" and "Adrien-Marie Legendre", University of St Andrews.*
