---
title: The Secret of Nought
form: 2
quote: "He hung nothing on me and then he bowed. I have never been left alone so correctly."
by: "The beam in Professor Abel's garden"
---

The scales in Professor Abel's garden were not standing on anything. They were a long light beam with three hooks, one at each end and one in the middle, and they hung in the air above the lettuces, as high as the top of Oliver's head. A large balloon, tied to the middle hook, carried the weight of the beam exactly.

On the grass there was a box of little iron weights, all alike, and a box of little balloons. Each balloon pulled up just as strongly as one weight pulled down. A weight hangs below its hook. A balloon is tied to the hook with a string and floats above the beam. The professor asked for one thing only. What can you hang on the hooks, so that the beam stays quite still?

![Figure 1. The floating beam. On the left hook we hang x weights, on the right hook y, and in the middle z.](figs/01-en.svg)

Oliver was the first with an answer. He hung nothing on the left, nothing on the right and nothing in the middle. The beam stayed still. He bowed to the lettuces.

## Two laws for a quiet beam

Nobody could say that he was wrong. But a beam can lose its rest in two ways, and Alice wanted to have both of them on paper.

It can **tip**. This happens when one end is heavier than the other. The middle hook cannot tip it, because it pulls at the point where the beam turns. So the two ends must carry the same: $x=y$, or $x-y=0$.

It can also **rise or sink**. This happens when all the loads together are not nothing. So we need $x+y+z=0$. Here a balloon counts as $-1$, because it does the opposite of a weight.

$$x-y=0,\qquad x+y+z=0.$$

On the right side there is a nought each time. A system in which all the right sides are $0$ is called **homogeneous**. Such a system always has a solution, namely the one of Oliver: all the unknowns are $0$. It is called the **trivial solution**. It is always right, and it tells us nothing about the beam. The question is whether there is another one.

Alice tried. She put a weight on the left, and the beam tipped. She put a second one on the right, and it became level, but it sank slowly towards the lettuces. Then she tied balloons to the middle.

| Left $x$ | Right $y$ | Middle $z$ | $x-y$ | $x+y+z$ | What the beam does |
|---:|---:|---:|---:|---:|---|
| 1 | 0 | 0 | 1 | 1 | it tips and sinks |
| 1 | 1 | 0 | 0 | 2 | it is level, and it sinks |
| 1 | 1 | −1 | 0 | 1 | it is level, and it sinks more slowly |
| 1 | 1 | −2 | 0 | 0 | it stays still |

![Figure 2. The first, the second and the last trial of the table. Only the last one gives nought in both equations.](figs/02-en.svg)

The beam now carried two weights and two balloons, and it was as quiet as before. So there is an answer besides the trivial one.

The staircase would have told her beforehand. There are three unknowns and only two equations. So there are at most two pivots, and at least one unknown is free. We may choose it as we like, so we choose something that is not $0$. This is true for each homogeneous system with more unknowns than equations: it always has a solution besides the trivial one.

![Figure 3. After one step there are pivots in the first two columns. The third unknown is free.](figs/03-en.svg)

## As often as you like

If one arrangement leaves the beam still, then the same arrangement two times also leaves it still. Two times nought is nought. So $(2,2,-4)$ is right, and $(3,3,-6)$, and even the opposite $(-1,-1,2)$, with a balloon at each end and two weights in the middle. All of them have the form

$$\begin{pmatrix}x\\y\\z\end{pmatrix}=t\begin{pmatrix}1\\1\\-2\end{pmatrix}.$$

Two different quiet arrangements may also be hung up together, for nought and nought make nought. To see this, the children put the beam between two posts. Now it could slide up and down like a window, but it could not tip. Only the second law remained, $x+y+z=0$. There is one pivot, so $y$ and $z$ are both free. We take them one at a time.

| Choose | Then | What hangs there |
|---|---|---|
| $y=1$, $z=0$ | $x=-1$ | a weight on the right, a balloon on the left |
| $y=0$, $z=1$ | $x=-1$ | a weight in the middle, a balloon on the left |

These two are called **special solutions**. There is one for each free unknown. If you want $y=5$ and $z=2$, you hang up the first one five times and the second one two times, and $x$ comes out right by itself. In this way all solutions are built from $n-r$ special ones, where $n$ is the number of unknowns and $r$ is the rank. For we can always hang up the special ones so many times that the free unknowns come out as we want them. Then the unknowns with a pivot have no choice left, because the rows fix them.

With the receipts of the baker it is different. The prices $7$ and $3$ fit the box for $10$ coins, and the prices $2$ and $8$ also fit it. Add them, and you get $9$ and $11$, and the box costs $20$. The right sides are added too, and ten and ten is not ten.

::: {.verse}
**Nought**

| Take ten away from ten, and I
|     Am what is left for you.
| Take me two times, or let me lie:
|     I'm neither more nor new.
|
| Add me to me. I do not grow.
|     Cut me in half: I'm whole.
| The ring cake keeps me, bakers know,
|     And sells me as its hole.
:::

## A walk that ends at home

The columns tell the same story in another way. Each hook has two numbers, one for tipping and one for sinking. A weight on the left hook does $(1,1)$, a weight on the right hook does $(-1,1)$, and a weight in the middle does $(0,1)$. We draw them as steps. The quiet arrangement takes the first step once, the second step once, and the third step two times backwards:

$$1\begin{pmatrix}1\\1\end{pmatrix}+1\begin{pmatrix}-1\\1\end{pmatrix}-2\begin{pmatrix}0\\1\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}.$$

![Figure 4. One step for the left hook, one for the right hook, and two steps back for the balloons. The walk ends where it began.](figs/04-en.svg)

So a solution of a homogeneous system is a recipe for a walk that comes home. If there is such a walk (standing still does not count), then a hook that it uses is not needed, because the others can tip and sink the beam in its place. Here two weights in the middle do the same as one on the left and one on the right.

Without the middle hook there is no such walk. Then $x-y=0$ and $x+y=0$ remain, and both unknowns must be $0$. Here each column has a pivot, and Oliver's answer is the only one.

## The hat

At noon the professor hung his hat on the left hook. It was heavy, because he kept his lunch in it, and it weighed as much as two weights. On the left there was now $x+2$ instead of $x$, so the two laws said $(x+2)-y=0$ and $(x+2)+y+z=0$. If we bring the numbers to the right, the right sides are no longer nought:

$$x-y=-2,\qquad x+y+z=-2.$$

The children were to make it still again. Oliver tied two balloons to the hat, and this was enough. Alice hung two weights on the right and four balloons in the middle. This was right as well.

![Figure 5. Two ways to hold the hat. If we subtract one from the other, the hat is gone.](figs/05-en.svg)

| | Left | Right | Middle | Hat |
|---|---:|---:|---:|---|
| Alice | 0 | 2 | −4 | yes |
| Oliver | −2 | 0 | 0 | yes |
| Alice minus Oliver | 2 | 2 | −4 | no |

Look at the last row. The hat was there both times, so in the difference it goes away. What remains is an arrangement for the empty beam, and in fact it is $(1,1,-2)$ taken two times. It must be so with any two solutions. Both have the same right side, and the same minus the same is nought.

From this we get a rule for all systems that have a solution. Find *one* solution, no matter which. Then add all the solutions of the homogeneous system. You get no wrong ones, because nought is added on the right. And you miss none, because each other solution differs from yours by a homogeneous one. For the hat, all answers are

$$(-2,0,0)+t\,(1,1,-2).$$

Now we also know where the baker's slide came from. If the box with one apple cake and one pear cake cost *nothing*, then we would have $x+y=0$, and the solutions would be $t(1,-1)$: as many coins up as down. A box with as many apple cakes as pear cakes does not notice such a change of price. Add them to the price list $(5,5)$, and you have all the price lists.

![Figure 6. The line for the box of 0 coins goes through nought. Moved by the arrow (5, 5), it becomes the line for the box of 10 coins.](figs/06-en.svg)

## Nothing gets lost in the flame

The professor boiled water for tea on a small gas flame, and he said that the flame solved such a system as well. The gas is called methane. A small piece of it, a molecule, has one carbon atom and four hydrogen atoms. In the air there is oxygen, in pairs of atoms. The flame makes two new things from them: carbon dioxide, with one carbon and two oxygen atoms, and water, with two hydrogen atoms and one oxygen atom.

A flame arranges atoms in a new way, but it makes none and it loses none. Let $a$ pieces of gas and $b$ pairs of oxygen atoms give $c$ pieces of carbon dioxide and $d$ of water. For each kind of atom, what goes in minus what comes out must be nought:

| Atom | In | Out | Equation |
|---|---:|---:|---|
| Carbon | $a$ | $c$ | $a-c=0$ |
| Hydrogen | $4a$ | $2d$ | $4a-2d=0$ |
| Oxygen | $2b$ | $2c+d$ | $2b-2c-d=0$ |

There are four unknowns and three equations, so there must be more than the trivial solution. (The trivial one is a flame that is out.) We choose $a=1$, and then the equations fix the rest: $c=1$, $d=2$ and $b=2$. So only one unknown is free, and every other solution is a multiple of $(1,2,1,2)$. This is why a chemist may write one recipe for a small flame and for a large one.

![Figure 7. One gas and two pairs of oxygen give one carbon dioxide and two waters. Each kind of atom occurs equally often on both sides.](figs/07-en.svg)

## The road so far

![Figure 8. From an equation with nought to all the solutions of any system.](figs/08-en.svg)

::: {.verse}
**The Hat and the Beam**

| Find any way to hold the hat.
|     A clumsy one will do.
| Then add a load that leaves it flat,
|     And you have number two.
|
| Take one from two: the hats are gone,
|     A load is left that's still.
| So keep one way, and add it on
|     As often as you will.
:::

"As often as you like" is a rule for numbers, and Oliver wished to see it with his own eyes. The professor took his hat back, and the beam was empty again. Oliver hung forty weights on the left and forty on the right, and tied eighty balloons to the middle hook, on the same string as the large one. Both equations were satisfied, but the string was thin. It broke with a small sound. Eighty small balloons and the large one went over the garden wall towards the city, and the beam lay down among the lettuces with all the iron.

The professor looked after the balloons for some time. "The equations promised that the loads would cancel," he said. "They promised nothing about the string."

Alice was thinking about the walk that ends where it began. On paper it is a loop of arrows, and seen from outside it adds up to nothing. Can a real thing also go round and round like this, and nobody outside notices it?

## The mathematical secret

> A **homogeneous** system has the form $A\mathbf x=\mathbf 0$. It always has the **trivial solution** $\mathbf x=\mathbf 0$.
>
> **Multiples and sums:** if $A\mathbf u=\mathbf 0$ and $A\mathbf v=\mathbf 0$, then $A(s\mathbf u+t\mathbf v)=\mathbf 0$ for all numbers $s$ and $t$.
>
> **When is there more?** With $n$ unknowns and rank $r$, there are $n-r$ free unknowns, and each gives one **special solution**. If $r=n$, there is only the trivial solution. If there are more unknowns than equations, then $r<n$.
>
> **All the solutions of $A\mathbf x=\mathbf b$:** if $\mathbf p$ is one solution, then all the solutions are
>
> $$\mathbf x=\mathbf p+\mathbf h,\qquad A\mathbf h=\mathbf 0.$$
>
> For if $\mathbf q$ is another solution, then $A(\mathbf q-\mathbf p)=\mathbf b-\mathbf b=\mathbf 0$.

The bold $\mathbf 0$ is a column in which each number is $0$. The letter $\mathbf p$ stands for a particular solution, one that holds the hat, and $\mathbf h$ stands for a homogeneous one, a load for the empty beam.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Homogeneous system | A floating beam that must stay still | Ask which loads cancel |
| Trivial solution | Three empty hooks | An answer that is always there |
| A solution that is not 0 | One weight at each end, two balloons in the middle | Find what makes no difference |
| Special solutions | One arrangement for each free unknown | Build all solutions from a few |
| Solution as a recipe | A walk that ends where it began | See that one column is not needed |
| One solution plus all homogeneous ones | The hat goes away when we subtract | Find all solutions from a single one |

## Think about it

1. Find all solutions of $2x+3y=0$. One solution of $2x+3y=12$ is $(3,2)$. Find all the others.
2. A homogeneous system has five unknowns and three equations. How many free unknowns does it have at least? Can it have none at all?
3. Hydrogen has pairs of atoms, and so has oxygen. Together they burn to water, with two hydrogen atoms and one oxygen atom. How many of each do you need?

::: {.answers}
**Answers.** 1. The solutions of the first equation are $t(3,-2)$. So the solutions of the second one are $(3,2)+t(3,-2)$. 2. The rank is at most $3$, so there are at least $5-3=2$ free unknowns. It cannot have none. 3. With $a$ pieces of hydrogen, $b$ of oxygen and $c$ of water we get $2a-2c=0$ and $2b-c=0$. The smallest answer in whole numbers is $a=2$, $b=1$, $c=2$.
:::

## History notes

**Nine coins against eleven.** In the Chinese book *Nine Chapters on the Mathematical Art* there is a problem with two piles of coins. Nine gold coins weigh the same as eleven silver ones. If $g$ and $s$ are the weights of one gold and one silver coin, this sentence alone is a homogeneous equation, $9g-11s=0$, and it only tells us that $g=11t$ and $s=9t$ for some number $t$. But then one coin is exchanged from each pile, and the pile with most of the gold is now lighter by $13$ units. Now the right side is not nought any more, and a single answer remains: a gold coin weighs $35.75$ units and a silver coin $29.25$.

*Source: J. J. O'Connor and E. F. Robertson, "Nine Chapters on the Mathematical Art", MacTutor.*

**Fortunes and debts.** In India, Brahmagupta gave rules for calculating with nought and with negative numbers about 1,400 years ago. He called a positive number a fortune and a negative number a debt. A debt minus zero is a debt, he wrote, and zero minus zero is zero. For nought divided by nought he also had a rule: it gives nought. Today we do not accept this rule. Every number $t$ satisfies $0\cdot t=0$, so the question "nought divided by nought" has no single answer.

*Source: J. J. O'Connor and E. F. Robertson, "A history of Zero", MacTutor.*
