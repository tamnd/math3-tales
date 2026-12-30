---
title: The Jump to the Smaller Twin
form: 2
quote: "You may lead, or you may follow, but kindly do not do both with the same foot."
by: "Madam Lennadom, the dancing mistress, to a beginner"
---

The clapping came from the third landing, where Madam Lennadom had her dancing school. She was tall and straight, and she counted aloud even when nobody danced. In her hall a dancer's number was also his height in thumbs. Number 30 came up to Alice's belt, number 8 could sit in a hat, and number 2 lived in a matchbox. They danced in pairs, and only some pairs were let in.

On the far door of the hall stood the rule. *Two dancers* $a$ *and* $b$ *may come in if* $ab+1$ *goes into* $a^2+b^2$ *without a remainder. The quotient has always been a square number. I open to the one who tells me why.*

The pair 30 and 8 was just going round. Oliver worked it out on his cuff: $900+64=964$, and $30\cdot8+1=241$, and 241 goes into 964 four times. Four is two times two. "Luck," said Oliver.

Is it luck? And if it is not, how can two dancers know about a square that neither of them wears on his back?

![Figure 1. The pair 30 and 8 on the floor of the third landing. The heights are drawn to scale, in thumbs.](figs/01-en.svg)

## Four hundred and sixty-five pairs

Oliver meant to find a pair that breaks the rule. A quotient of 5 or 6 would do, and the door would have to be painted over. He tried each pair with numbers up to 30. Without counting a pair twice there are 465 of them, and nearly all were sent away at once: for 3 and 5, for example, one would have to divide 34 by 16.

![Figure 2. All pairs up to 30. A dot stands where the quotient is whole, with the quotient beside it. The numbers may be read across or upwards, so most dots come twice.](figs/02-en.svg)

Four pairs were left. Alice asked Madam Lennadom for some larger ones, and put them all in a table.

| Pair | 1, 1 | 2, 8 | 3, 27 | 8, 30 | 4, 64 | 30, 112 | 27, 240 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $a^2+b^2$ | 2 | 68 | 738 | 964 | 4,112 | 13,444 | 58,329 |
| $ab+1$ | 2 | 17 | 82 | 241 | 257 | 3,361 | 6,481 |
| Quotient | 1 | 4 | 9 | 4 | 16 | 4 | 9 |

The quotients are 1, 4, 9 and 16. No 5 has come, and no 6. But the table does not say why, and it has no last column. There might be a pair with the quotient 5 whose numbers fill a whole wall. A pair stands there and says nothing about where it comes from. So let us make it talk.

## One stays, one goes

Madam Lennadom clapped. "Eight stays. Thirty, thank you. Who else can dance with eight, *without changing the quotient?*"

That is a question with an unknown. Keep 8 and the quotient 4, and call the partner $z$. The rule says that $z^2+64$ is four times as large as $8z+1$. We bring everything to one side:

$$z^2-32z+60=0$$

This is an equation of degree two, and such an equation can have two solutions. We know one of them already, since 30 has just danced. The other we need not work out with a long formula. Call it $z'$, read "z prime". Then the left side is the product $(z-30)(z-z')$. Multiply it out. In front of $z$ stands the sum of the two solutions with a minus sign, and at the end stands their product. Here $-32$ stands in front of $z$, so the sum is 32 and the other solution is 2. The product tells the same: $30\cdot2=60$.

![Figure 3. The curve of z² − 32z + 60. It crosses zero at two places, equally far from the middle, 16. One of them is 30, and the other is its twin.](figs/03-en.svg)

The two solutions are twins, born of the same equation. The twin of 30 is 2, and now 2 comes out of its matchbox and dances with 8. The quotient has not changed, because we held it fast: $(4+64):17$ is 4 again.

![Figure 4. The number 8 stays on the floor. The number 30 leaves, its twin 2 comes, and the quotient remains 4.](figs/04-en.svg)

The new pair is smaller. So we do it once more. This time the small one stays, for 8 is now the larger of the two. Keep 2, and look for the twin of 8. The equation is $z^2+4=4(2z+1)$, that is $z^2-8z=0$. The sum of the solutions is 8, so the twin of 8 is 0.

Nobody came in. Madam Lennadom led an empty place on to the floor and bowed to it, and little 2 danced with nobody. And now the quotient can be read without any work, because $2^2+0^2=4$ and $2\cdot0+1=1$. It is $2^2$ divided by 1. Here is our square, and the dancer who is left wears its root on his back.

![Figure 5. The stair of the pair 30 and 8. At each step the larger number is changed for its twin. At the bottom one dancer is left with nobody.](figs/05-en.svg)

The pair 27 and 240 goes the same way, with the quotient 9: from 240 to 3, from 27 to 0, and 3 is left, with $3^2=9$.

## Oliver goes the wrong way

"Now I," said Oliver. He took the pair 30 and 8 and sent the *small* one away. Keep 30, and the sum of the solutions is $4\cdot30=120$. So the twin of 8 is 112, a gentleman who had to stoop. The quotient was still 4. Oliver was pleased and sent 30 away. Then came 418. He took the lamp down with his forehead, and more than half of him stood out above the roof. Oliver sent 112 away as well, and number 1,560 looked down through the hole and asked whether it was here.

::: {.verse}
**The Taller Partner**

| He sent the little one to bed.
|     A taller one came in.
| He sent the smaller home again.
|     The next one bumped his chin
|
| Against the lamp, and then the roof,
|     And then a passing crow.
| "You're doing very well," they said,
|     "If up is where you go."
:::

![Figure 6. If the smaller number is changed for its twin, the dancers grow. Only the pair 1 and 1 has no taller partner. The hall is 200 thumbs high.](figs/06-en.svg)

Oliver had done nothing false. Each of his pairs obeys the rule. The jump goes up as well as down, and on the way up from 0 and 2 one meets 8, 30, 112, 418, 1,560 and so on, each the partner of the one before. One pair cannot climb. It is 1 and 1, for there the twin of 1 is $1\cdot1-1=0$. Every other pair can. But only the way down has an end, and it is the end that knows the answer.

## Why every pair must go down

Two stairs that end well prove nothing yet. Now take any pair that may come in, call the larger number $x$ and the smaller $y$ (they may be equal), and call the quotient $k$. The rule is $x^2+y^2=k(xy+1)$. If we keep $y$, then $x$ is a solution of

$$z^2-ky\,z+(y^2-k)=0$$

Call its twin $x'$, read "x prime". We know their sum, $x+x'=ky$, and their product, $x\,x'=y^2-k$. That is enough for three questions.

**Is the twin a whole number?** Yes. It is $ky-x$, and this is one whole number less another. A half dancer never comes.

**Is it smaller?** Yes. The product $x\,x'$ is $y^2-k$, so it is less than $y^2$. Now $x$ is at least $y$. If $x'$ were at least $y$ too, then the product would be at least $y\cdot y=y^2$, and it is not. So $x'$ is smaller than $y$, and $y$ is not larger than $x$. The twin is the smallest of the three.

**Can it fall below zero?** No. The new pair still obeys the rule, so $x'^2+y^2=k(x'y+1)$. The left side is larger than 0. If $x'$ were $-1$ or less, then $x'y+1$ would be 0 or less, and the right side with it.

So the twin is a whole number from 0 up, and it is smaller than both dancers. If it is not 0, we have a smaller pair of the same kind and can jump again. Whole numbers cannot fall for ever without going below 0. This is the infinite descent of an earlier chapter, and here it stops on its own, at a pair $(m,0)$. There the quotient is $m^2:1$. And the quotient has been the same at every step, so it was $m^2$ from the start.

There is no pair with the quotient 5, on this wall or on any other. The door opened, and Madam Lennadom allowed herself a small bow.

## What the bottom looks like

The jump needs an equation in which each unknown appears at most squared, so that it has a twin. But not every stair ends in 0. The bottom belongs to the riddle, and one must go and look.

| Riddle | Quotient found | The bottom of its stairs |
|---|---|---|
| $(a^2+b^2):(ab+1)$ | a square $m^2$ | $m$ and 0 |
| $(a^2+b^2+1):(ab)$ | only 3 | 1 and 1 |
| $(a^2+b^2):(ab-1)$ | only 5 | 1 and 2, or 1 and 3 |

In the third row the sign in the divisor has changed, and already the square is gone: for 1 and 2 the quotient is $5:1$. Whoever carries the answer of one riddle over to the next will be sent out of the hall.

The jump can do more than give a proof. Going up from the bottom, it makes a list of solutions. In 1880 Andrei Markov looked at three dancers at once, $x^2+y^2+z^2=3xyz$. Keep two of them, and the third has a twin. So a tree grows from 1, 1, 1. It is known that every solution in positive whole numbers is in this tree, but we do not prove it here.

![Figure 7. The first triples of Markov's tree. From left to right a number is changed for its larger twin. From right to left the largest number is changed, and each way leads back to 1, 1, 1.](figs/07-en.svg)

## The road so far

![Figure 8. From a strange pair to the square in its quotient.](figs/08-en.svg)

::: {.verse}
**The Way Down**

| The tall one goes, the twin comes in,
|     And he is smaller still.
| Whole numbers cannot fall for good:
|     They stop upon the sill.
|
| So in the end one dancer stands
|     And bows to empty air.
| He takes his number times itself,
|     And so he makes a square.
:::

Behind the open door someone was driving a nail into a wall. "One new face each year," said a voice, and struck. "Without exception!" Alice thought of Oliver's dancers, who grew and grew, and each of them was new. But new in size is easy. Is there also a list in which each number brings a *prime* that has never been there before?

## The mathematical secret

> **The twin.** If the equation $z^2-sz+q=0$ has the solutions $x$ and $x'$, then
>
> $$x+x'=s\qquad\text{and}\qquad x\,x'=q$$
>
> If $s$ and $x$ are integers, then $x'=s-x$ is an integer too. The step from $x$ to $x'$ is called a **Vieta jump**.
>
> **The riddle of 1988.** If $a$ and $b$ are positive integers and $\dfrac{a^2+b^2}{ab+1}$ is an integer $k$, then $k$ is a perfect square.
>
> **The descent.** For $x\ge y>0$ and $x^2+y^2=k(xy+1)$ the twin $x'=ky-x$ satisfies $0\le x'<y$, and $(y,x')$ has the same quotient $k$. After finitely many jumps the pair is $(m,0)$, and $k=m^2$.

How to read the signs: $x'$ is read "x prime" and is only a name for the second solution. It has nothing to do with prime numbers. The two equations for the sum and the product are the formulas of François Viète, in Latin Vieta. They come from comparing $(z-x)(z-x')$ with the equation.

Read upwards, the descent gives all pairs with the quotient $m^2$. For $m=1$ there is only the pair 1 and 1. For $m\ge2$ they are the neighbours in the list $0,\ m,\ m^3,\ \dots$, in which each number is $m^2$ times the one before it, less the one before that. For $m=2$ this is 0, 2, 8, 30, 112, 418, 1,560.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A solution has a twin | One stays, one goes | To get a new solution from an old one |
| The sum of the twins | The middle of the curve | To see that the twin is whole |
| The product of the twins | 30 times 2 is 60 | To see that the twin is smaller |
| The descent | A stair that must end | To carry a question down to a tiny case |
| The empty place | One dancer who bows to nobody | To read the answer off at the bottom |
| The way up | Number 1,560 at the skylight | To list all solutions |

## Think about it

1. Start with the pair 125 and 5. What is its quotient? Go one step down and one step up.
2. The triple 1, 5, 13 satisfies $x^2+y^2+z^2=3xyz$. Change the 5 for its twin. What comes?
3. Oliver finds a pair with $a=b$. Which numbers can it be, and what is its quotient?

::: {.answers}
**Answers.** 1. The sum of the squares is 15,650 and the divisor is 626, so the quotient is 25. Down: the twin of 125 is $25\cdot5-125=0$, and the end is 5 and 0. Up: the twin of 5 is $25\cdot125-5=3{,}120$. 2. The twin of 5 is $3\cdot1\cdot13-5=34$, which gives 1, 13, 34. 3. Only 1 and 1, with the quotient 1. Here the equation says $2a^2=k(a^2+1)$. The quotient is less than 2, so $k=1$ and $a^2=1$.
:::

## History notes

**The sixth problem of 1988.** The riddle on the door was the last problem of the International Mathematical Olympiad in Canberra. That year 268 contestants came from 49 countries. The problem was worth seven points, and on average they got 0.63 points for it: 189 of them got none, and 11 got all seven. Arthur Engel tells that nobody among the six members of the committee that tested the problem in Australia could solve it. The solution fits on half a page. What it needs is the thought that a solution might have a twin.

*Source: Official site of the International Mathematical Olympiad, results and problems of 1988; A. Engel, "Problem-Solving Strategies", 1998.*

**Markov's triples.** Andrei Markov wrote his master's thesis in 1880 in Saint Petersburg. It was about forms such as $ax^2+bxy+cy^2$, and the equation with the three squares belongs to that work. The numbers in its solutions, 1, 2, 5, 13, 29, 34 and so on, bear his name. In 1913 Georg Frobenius supposed that each of them is the largest number in only one triple. The first 1,046,858 numbers of this kind have been compared, and no exception was among them. As of December 2026 no proof for all triples has been accepted. Climbing the tree is only jumping to a twin, again and again, and still the question is open.

*Source: J. J. O'Connor and E. F. Robertson, "Andrei Andreyevich Markov", MacTutor History of Mathematics; E. W. Weisstein, "Markov Number", MathWorld; OEIS, sequence A002559.*
