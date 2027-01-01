---
title: How Smooth Is Smooth?
form: 2
quote: "I only testify to what I have felt. The rest is on your trousers."
by: "A bowl of soup, called as a witness"
---

Oliver's sledge run was finished on Tuesday, and on Tuesday it was perfect. It came down from the west, ran level for a while, and then climbed a bank that brought the sledge to rest. He had built the bank by a rule. At $x$ metres after the joint, where the level part ends and the bank begins, the snow is $\frac{x^2}{4}$ metres higher than the level part. At the joint itself that is 0, so there is no step. After ten centimetres it is two and a half millimetres, and no eye in the village could find the joint.

On Wednesday the snow warden came to inspect it. She painted a number on a flag for each run on her mountain, and the number said how good the run was. Oliver had left room on his flag for a large one.

She took off her glove and stroked the joint with her hand. Nothing. She laid a ski on the snow and pushed it slowly across. Nothing. "That makes a 1," said the warden. "For a 2 I need the soup." So Professor Abel, who wanted to read anyway, sat down on the sledge with a book in one hand and a full bowl in the other. He came down the hill, crossed the level part without looking up, and reached the joint. There the soup left the bowl.

![Figure 1. The end of Oliver's run from the side, with length and height on the same scale. The sledge comes from the left. The small circle is the joint.](figs/01-en.svg)

"The bowl was too full," said Oliver. Alice filled it only halfway, and the professor rode again. He now had two wet trouser legs.

## What a hand, a ski and a bowl can feel

What did the soup know about this snow that the hand did not? Each of the three testers feels a different thing. The hand feels the height: a step stops it. The ski lies along the snow and feels the slope: if the slope changes from one place to the next without any warning, there is an edge, and the ski knocks.

The soup feels the bend, that is, the slope of the slope. On the level part the snow only has to carry the sledge. Where the ground bends upwards, it must also push the sledge off its straight way, and the more the ground bends, the harder it pushes. We take two things on trust here: this law of mechanics, and that the soup in a bowl can follow a push that grows little by little, but jumps when the whole push is there at once.

Oliver's bank has the slope $\frac{x}{2}$ and the bend $\frac12$, and it has this bend from its first millimetre on. Before the joint the bend was 0. At the joint it jumps. The foot of the hill, where the level part begins, had done the soup no harm. There the wind has drawn out the snow, and the bend goes down to 0 little by little.

![Figure 2. Four banks, each after the same kind of level part. Orange shows what jumps at the joint.](figs/02-en.svg)

To see the testers at work one after the other, Alice wrote down four banks. Each one is the slope of the next: the slope of $\frac{x^3}{12}$ is $\frac{x^2}{4}$, its slope is $\frac x2$, and the slope of that is $\frac12$. On the level part height, slope and bend are all 0. The table says what they are immediately after the joint.

| Bank | Height | Slope | Bend | Who complains? |
|---|---:|---:|---:|---|
| $\frac12$ | $\frac12$ | 0 | 0 | the hand, at a step |
| $\frac{x}{2}$ | 0 | $\frac12$ | 0 | the ski, at an edge |
| $\frac{x^2}{4}$ | 0 | 0 | $\frac12$ | the soup |
| $\frac{x^3}{12}$ | 0 | 0 | 0 | none of the three |

The jump of $\frac12$ moves one column to the right from row to row. In the last row it has not disappeared either. The bend of that bank is $\frac x2$, so it starts at 0, but the slope of the bend starts at $\frac12$. Somebody with a finer instrument than soup could still complain.

![Figure 3. Height, slope and bend of Oliver's bank on the left and of the last bank on the right. In the top row the eye sees a difference between the curves, but hardly one between the two joints.](figs/03-en.svg)

## The number on the flag

Mathematics uses the same numbers, with a C in front of them, for "continuous", which means without a jump. A run that passes the test of the hand belongs to $C^0$: the height does not jump. In $C^1$ the slope does not jump either, and in $C^2$ the bend does not jump as well. In general, a function belongs to the **class $C^k$** if all its derivatives up to order $k$ exist everywhere and none of them jumps.

On a mountain there are two directions, so there is more to inspect. For a 1 both slopes must be without a jump, the one to the east and the one to the north. For a 2 it is all four numbers on the warden's signpost: the two bends $f_{xx}$ and $f_{yy}$ and the two mixed derivatives.

A run with a 2 has also passed the checks for 0 and for 1. The other direction fails, for each of Alice's banks stops at another class.

![Figure 4. The classes lie inside one another. In each ring stands a function that gets no farther. "0, then x/2" is the run that is level up to the joint and has the height x/2 after it.](figs/04-en.svg)

In the picture there is one ring without a number. It belongs to the functions to which a flat board can be fitted at each place, as in Chapter 4. Whoever is in $C^1$ may always do this, and whoever can do it has no step. But there are functions in this ring that are not in $C^1$. A board that fits has a slope, so what is missing?

## A path that has a slope everywhere

It can be missing that the slopes of neighbouring places fit together. Let a path have the height $x^2\sin\frac1x$, and the height 0 at $x=0$. A sine lies between $-1$ and $1$, so the height lies between $-x^2$ and $x^2$. Who goes from 0 to $x$ climbs at most $x^2$, and divided by the step this is at most $x$. That goes to 0, and so the path has the slope 0 at the place 0. Everywhere else the rules for products and compositions give the slope

$$2x\sin\frac1x-\cos\frac1x.$$

Near 0 the first part is tiny. The second one is a cosine of an enormous number, and it runs to and fro between $-1$ and $1$, infinitely often before one arrives.

![Figure 5. The trembling path and its slope. The path lies between two parabolas. The slope has the value 0 at the place 0 and comes back to −1 and 1 as near to it as one likes.](figs/05-en.svg)

So each place has a slope, and the slopes still jump.

It is the same with the strange ground of 6.2, only one level higher. Its height is $xy\frac{x^2-y^2}{x^2+y^2}$, and its two mixed derivatives in the middle are $-1$ and $1$. Let us walk from the middle in one direction, for each two ropes to the east one to the north, and read the ground at two places.

| | at $(1,\frac12)$ | at $(2,1)$ | Twice as far means |
|---|---:|---:|---|
| Height | 0.3 | 1.2 | 4 times as much |
| Slope east | 0.62 | 1.24 | 2 times as much |
| Mixed derivative | 1.37 | 1.37 | the same |

This holds in every direction. In the formula of the height, doubling $x$ and $y$ makes the top 16 times and the bottom 4 times as large. A slope is a climb divided by a step, so it grows by $4:2=2$. A second derivative is a change of slope divided by a step, and $2:2=1$.

Now we walk towards the middle. One rope from it all slopes lie between $-1$ and $1$, and the two end values stand on the axes. Half a rope from it they lie between $-\frac12$ and $\frac12$, and so on, down to 0. The slopes do not jump, and the ground gets its 1. But the mixed derivative keeps its number along each straight way, and this number is different from way to way. All these ways meet in one point, and there it jumps.

![Figure 6. The mixed derivative of the strange ground at each single place, seen from above. Each direction keeps its number down to the middle. The direction of the table has the 1.37.](figs/06-en.svg)

## Who gets every number

Is there a run that no instrument will ever find fault with? For that all derivatives of all orders must exist and be without a jump. Such a function is called **smooth**, and its class is $C^\infty$. The word does not mean flat or gentle. A wild sea can be smooth, and Oliver's fine bank is not.

Polynomials are smooth, for the derivative of a polynomial is again a polynomial, and no polynomial jumps. The function $e^x\cos y$ is smooth too: whatever one derives, out comes $e^x\cos y$ or $e^x\sin y$, with a plus or a minus.

Nobody has to inspect each formula from the beginning. Sums of functions of the class $C^k$ are in $C^k$ again, for where two things do not jump, their sum does not jump. By the product rule and the chain rule, the derivatives of products and compositions are built only from sums and products of derivatives that do not jump, so they stay in the class as well. A quotient stays in it as long as its denominator is not 0, and a square root as long as there is a positive number under it.

The funnel $\sqrt{x^2+y^2}$ shows why one has to look at such places. Its height is the distance from the middle, and there the number under the root is 0. On the way from west to east the slope is $-1$ up to the middle and $1$ after it, and that is an edge at its worst. Everywhere else the funnel is smooth.

![Figure 7. The funnel in section, and the same place from above. Outside the fence every derivative exists.](figs/07-en.svg)

The warden does not fill in such a hole. She puts a fence round it, and on the flag she writes for which piece of ground the number is valid. A class belongs to a function and to a region.

## The ticket window

"And what does one get for a good number?" asked Oliver. One gets theorems. Each of them asks for a ticket, and the ticket is a class.

| What one would like to have | Ticket | What can happen without it |
|---|---|---|
| A flat board fits at each place (Chapter 4) | $C^1$ | The funnel has a tip, and no board fits there |
| First east, then north, or the other way round (6.2) | $C^2$ | The mixed derivatives are $-1$ and $1$ |
| Any order in $k$ derivatives one after the other | $C^k$ | The same, one level higher |

The third row follows from the second. If $f$ is in $C^3$, then its slope $f_x$ is in $C^2$. So the theorem of 6.2 may be used on $f_x$ as well, and it gives $f_{xxy}=f_{xyx}$. In the same way one may exchange two neighbours in each list of $k$ steps, and with such exchanges every order can be turned into every other. For a function without its ticket the theorem makes no promise.

## The road so far

![Figure 8. From a bowl of soup to a class. Each check asks for one derivative more than the one before it.](figs/08-en.svg)

Oliver shovelled until evening. The new bank climbs by $\frac{x^3}{12}$, so at first one sees nothing of it at all. Professor Abel rode for the third time, turned a page at the joint, and asked at the top whether they could begin now. The warden painted a 2 on the flag, and under it she nailed the poem that hangs at each of her runs:

::: {.verse}
**The Soup Inspector**

| "No step," the hand said, "all the way."
| "No edge," the ski agreed.
| The soup had nothing yet to say
| And travelled at full speed.
|
| But where the level met the curve,
| With neither step nor edge,
| The soup gave one enormous swerve
| And calmly left the sledge.
|
| So let the hand be satisfied,
| And let the ski be proud.
| I ask the soup before I ride.
| It says its thoughts aloud.
:::

Afterwards they put the tray with the empty bowls down on a round heap of snow. It touched the heap in one point and began to turn. A flat board knows the height of a place and its slope, and nothing of the bend. What shape must a board have so that it lies well on a round heap?

## The mathematical secret

> Let $U$ be a region in which each point has a whole small disc around it, and let $f$ be a function on $U$.
>
> **The class $C^k$.** $f$ belongs to $C^k(U)$ if all partial derivatives of $f$ of the orders $0,1,\dots,k$ exist on $U$ and are continuous there. The derivative of order 0 is $f$ itself. $f$ is **smooth**, in signs $f\in C^\infty(U)$, if it belongs to each class $C^k(U)$.
>
> **The ladder.**
>
> $$C^2\ \Rightarrow\ C^1\ \Rightarrow\ \text{differentiable}\ \Rightarrow\ C^0.$$
>
> No arrow may be turned round.
>
> **The rules.** If $f$ and $g$ are in $C^k(U)$, then so are $f+g$ and $fg$, and also $\frac fg$ where $g$ is not 0. A composition of functions of the class $C^k$ is in $C^k$.
>
> **Order.** In the class $C^k$ the order of up to $k$ partial derivatives does not matter.

How to read the signs: $f\in C^2(U)$ means "$f$ is in the class $C^2$ on $U$". "Continuous" means without a jump. "Differentiable" means that a flat board fits at each place, with a mistake that is small compared with the step. The arrow $\Rightarrow$ means "from this follows".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $C^0$, $C^1$, $C^2$ | Hand, ski and soup | Say exactly how good a function is |
| One bank is the slope of the next | The jump moves one column to the right | Find a function that stops at a given class |
| Having a slope is not enough | The trembling path | Ask also whether the slopes jump |
| Smooth, $C^\infty$ | No instrument ever complains | Polynomials, $e^x$, sine and cosine |
| Rules for sums, products, quotients | A fence where the denominator is 0 | Judge a formula by its parts |
| A class is a ticket | The ticket window | Know which theorems one may use |

## Think about it

1. A run has the height $0$ up to the joint and after it $x^2+\frac{x}{100}$. Which number does it get, and who notices it?
2. To which class does the function $\frac{|x|\,x}{2}$ belong? Its height is $-\frac{x^2}{2}$ for $x<0$ and $\frac{x^2}{2}$ for $x>0$.
3. Where is $\frac{1}{x^2+y^2-1}$ smooth, and where must the warden put a fence?

::: {.answers}
**Answers.** 1. The height does not jump, but the slope after the joint starts with $\frac1{100}$ instead of 0. So it is in $C^0$ and not in $C^1$, and the ski notices it, if it is a sensitive one. 2. The slope is $-x$ for $x<0$ and $x$ for $x>0$, that is, the distance from 0, and it does not jump. The bend is $-1$ before and $1$ after, and it does. So the function is in $C^1$ and not in $C^2$. 3. It is a quotient of polynomials, so it is smooth wherever the denominator is not 0. The fence stands along the circle of radius 1 around the middle.
:::

## History notes

**A strip of wood.** The Century Dictionary of 1891 explains the word "spline": it is a flexible strip of wood or hard rubber that draftsmen use to lay out broad curves, "especially in railroad work". In 1946 I. J. Schoenberg took the word over into mathematics. What is called a spline today is put together from pieces of polynomials, joined so well that several derivatives do not jump at the joints. So splines are related to Oliver's banks, and for them too one has to say how many derivatives pass the joint without a jump.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (S)", MacTutor.*
