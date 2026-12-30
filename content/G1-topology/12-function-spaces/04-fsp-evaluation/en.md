---
title: The Machine with Two Slots
form: 2
quote: "Wide slot: machines only. Narrow slot: numbers only. There is no slot for sandwiches."
by: "Sign on the largest machine in the library"
---

In forty years the largest machine in the library had swallowed eleven thousand numbers, two pencils and a sandwich. The numbers were what it was built for. For the rest Ascoli blamed the visitors.

It had two slots. The one on the side was narrow, for a number. The one on the top was so wide that Oliver could have put his arm in, and this slot was for a machine. He lifted the square machine into it and dropped a $3$ into the narrow one. There was a rattling inside, and the window showed $9$. Then he took the square machine out, put the doubling machine in, and dropped another $3$. The window showed $6$.

So the big machine did very little by itself. It took a machine and a number, let the machine work on the number, and showed what came out. But now two things could change at the same time: the number, and the whole machine in the wide slot. If both change only a little, does the answer change only a little?

![Figure 1. The machine with two slots. The square machine goes in at the top and the number 3 on the side.](figs/01-en.svg)

::: {.verse}
**A Hungry Machine**

| The wide slot takes a whole machine,
|     The narrow one a number.
| It turns a wheel or two between
|     And wakes up from its slumber.
|
| It ate a pencil and a comb,
|     A sandwich and a letter.
| It sent the comb politely home
|     And said that squares taste better.
|
| "Put in a square, put in a three,
|     And I will tell you nine.
| But mix them up," it said to me,
|     "And that's no fault of mine."
:::

## Two slots and one answer

What the big machine does is called **evaluation**. It is written $\operatorname{ev}$, and its rule is short: $\operatorname{ev}(f,x)=f(x)$. The first input $f$ is a function, that is, a point of the library $C(X,Y)$. The second input $x$ is a point of $X$.

Oliver tried small changes. He took a machine that gives the square and $0.01$ more, which is a near neighbour of the square machine.

| Wide slot | Narrow slot | Answer |
|---|---:|---:|
| square | 3 | 9 |
| square | 3.01 | 9.0601 |
| square and 0.01 more | 3 | 9.01 |
| square and 0.01 more | 3.01 | 9.0701 |

He was satisfied. A small push at one slot moves the answer a little, a small push at the other slot does the same, and so small pushes at both can do no great harm either. That is what he believed until lunch.

## Riding on the top of the mountain

After lunch Alice put the moving mountain into the wide slot. We know it from the King's tide tables. This time the inputs run from $0$ to $1$. Machine $n$ has a mountain of height $1$ with its top at $\frac1n$, and from $\frac2n$ on its answer is $0$. At each single input the answers are $0$ in the end. So by the slips of Tale 12.1, which test single inputs, this row goes to the machine that always says $0$.

At the same time she let the number in the narrow slot move to $0$: first $1$, then $\frac12$, $\frac13$ and so on.

| $n$ | $f_n(0)$ | $f_n(0.1)$ | $f_n(\frac1n)$ |
|---:|---:|---:|---:|
| 1 | 0 | 0.1 | 1 |
| 2 | 0 | 0.2 | 1 |
| 5 | 0 | 0.5 | 1 |
| 10 | 0 | 1 | 1 |
| 20 | 0 | 0 | 1 |
| 100 | 0 | 0 | 1 |

In the wide slot the machines go to the machine $0$. In the narrow slot the numbers go to $0$. The machine $0$ at the input $0$ says $0$. But the window showed $1$, and $1$, and $1$. The number in the narrow slot always sat exactly on the top of the mountain and rode along with it.

![Figure 2. The top of the mountain and the number in the narrow slot move to 0 together. The height of the rider never changes.](figs/02-en.svg)

So with pointwise nearness the big machine is not continuous. Each slot alone is fine. If the machine in the wide slot stays, only its input moves, and each of our machines is continuous. If the number stays, the answers settle, for that is what pointwise nearness promises. And still the two together make a jump. Oliver said that this was not a fair number to choose. Ascoli shook his head: whoever says "continuous" has promised it for every choice.

## A gate helps both slots

Now take the nearness of Tale 12.3. There a machine is tested with gates, and a gate stands over a whole compact stretch.

Say the square machine is in the wide slot and $3$ in the narrow one. Somebody demands that the answer stay between $8$ and $10$. We look for a stretch round $3$ on which the squares stay in there, and $2.9$ to $3.1$ will do, because $2.9^2=8.41$ and $3.1^2=9.61$. Over this stretch we put a gate with the opening from $8$ to $10$. Now let the machine move to any machine that passes this gate, and let the number move to any number inside the stretch, both at the same time. The answer lies between $8$ and $10$. The gate promises it for the whole stretch, so it does not matter where in the stretch the number is.

![Figure 3. One gate holds both slots. Any graph that passes, at any input in the stretch, gives an answer between 8 and 10.](figs/03-en.svg)

The mountains cannot play their trick any more. Over the stretch from $0$ to $0.1$ put a gate that lets answers between $-\frac12$ and $\frac12$ pass. From machine $10$ on, all of them have their top in this stretch, and none gets through.

What did we need? A stretch round $3$ that is compact, so that it may carry a gate, and that has room on both sides of $3$, so that the number may move. A place in which each point has such a compact region round it is called **locally compact**; the word is from Chapter 5. The region must also be small, or the squares on it do not stay between $8$ and $10$. For this we ask that two different points have separate neighbourhoods, the Hausdorff property of Chapter 6. Then each point of a locally compact place has compact regions as small as we like. **If $X$ is locally compact and Hausdorff, evaluation is continuous in both slots together.**

## Where even gates do not help

Is this condition only there to make the proof comfortable? Oliver asked for a place where it fails, and Alice remembered the Kingdom of Fractions from Chapter 11. There the inputs are only the fractions. The root of $2$ is missing, and between any two fractions there is a hole of this kind.

The plan is short. We look for a fraction beside $0$ that no gate watches, and build a mountain there.

A compact set in that kingdom cannot contain all fractions of a stretch, not even of a tiny one. For each stretch has a hole, and round the hole one can lay rugs that come closer and closer to it without reaching it. Finitely many of them always leave out some fractions beside the hole. Now take any slip with finitely many gates that the machine $0$ passes. The compact sets under the gates make one compact set together, since finitely many rugs for each are finitely many for all. So this set too misses a fraction in each stretch, and however near to $0$ we look, there is a fraction $q$ that no gate watches.

![Figure 4. In the Kingdom of Fractions the gates watch some of the fractions (blue), and in each stretch others are left over (grey). On one of them, q, a mountain fits in.](figs/04-en.svg)

On $q$ one can build a mountain so narrow that it is $0$ under every gate. This machine passes the whole slip, its input $q$ is as near to $0$ as we like, and its answer is $1$. So evaluation jumps again, and the condition is needed.

## A machine that makes machines

What does a machine with two slots do if one fills only the first? Alice knew it from the scales in the kitchen. Put an empty bowl on them and press the button, and from then on they show only the flour. The first input has turned them into another machine.

Take a machine with two number slots, $F(x,y)=x^2+y$. Put $3$ into the first slot and leave the second one empty. What you have now is not a number. It is a machine that waits for $y$ and adds $9$ to it.

| Into the first slot | What comes out |
|---:|---|
| 0 | the machine "add 0" |
| 1 | the machine "add 1" |
| 2 | the machine "add 4" |
| 3 | the machine "add 9" |

So the machine with two slots is also a factory. It takes a number and delivers a machine. We write $\hat F(x)$ for the machine that the factory delivers for $x$, and then $\hat F(x)(y)=F(x,y)$.

![Figure 5. Above, a machine with two slots. Below, the factory: 3 goes in, the machine "add 9" comes out, and this one takes the 5.](figs/05-en.svg)

Nothing is lost when we go from one to the other. For a small check let the first slot take $2$ different things and the second $3$, and let there be $2$ possible answers. There are $6$ pairs of inputs, so there are $2^6=64$ machines with two slots. A factory chooses, for each of $2$ inputs, one of the $2^3=8$ machines with three inputs, and that makes $8\cdot8=64$ as well. In signs $2^{3\cdot2}=(2^3)^2$, a rule for powers that you may know from school, and so this is called the **exponential law**.

The law keeps continuity too. If the machine with two slots is continuous, so is the factory, for the topology of gates. For the way back the second slot must belong to a locally compact Hausdorff space. Then we can go in two steps. The factory turns $x$ into the machine $\hat F(x)$. This machine goes into Ascoli's wide slot, $y$ goes into the narrow one, and the window shows $\hat F(x)(y)$, which is $F(x,y)$. Both steps are continuous, and so is the whole.

People who write computer programs use the factory every day. A shop has a rule that takes a customer and a price and gives the bill. When the customer is known, the program keeps a smaller rule that waits for prices only.

## The film of a rope

One more thing comes out of this factory. Lay a closed rope on the ground. The rope is a function: for each point of a circle it says where on the ground this point of the rope lies. Now pull the rope slowly into another shape while the time $t$ runs from $0$ to $1$. It must lie flat all the time; nobody may lift it. This is a machine with two slots, $H(x,t)$, one for the point $x$ of the rope and one for the time.

![Figure 6. Five pictures of the film from a circle to an ellipse, at the times 0, 1/4, 1/2, 3/4 and 1. Measured from the middle, the rope is 1 wide and 1 high at first, 1.25 and 0.75 at the time 1/2, and 1.5 and 0.5 at the end.](figs/06-en.svg)

Now make a factory of it, with the time as the first input. For each moment it delivers one whole rope $H_t$. So the time walks from $0$ to $1$, and a single point walks through the space of all ropes. **The slow change of a curve is a path in a space of functions,** and paths we have known since Chapter 4.

Such a continuous deformation is called a **homotopy**, and two functions are homotopic if a homotopy leads from one to the other. In the plane there is always one: every point goes straight from $f(x)$ to $g(x)$, and at the time $t$ it is at $(1-t)f(x)+t\,g(x)$. That is how a computer fills in the pictures between two drawings of a cartoon.

But put a post into the ground, inside the ring of rope. The rope may not pass through the post, and as it stays flat on the ground, nobody can lift it over the top. The straight way out runs into the post. No other way leads out either, although this needs a proof that we do not have yet. So in the plane with a post, the space of ropes has pieces that no path connects.

![Figure 7. The ground seen from above. The blue rope lies round the post, and the orange one is in another piece of the space of ropes.](figs/07-en.svg)

## The road so far

![Figure 8. From a machine that eats machines to a film that is a path.](figs/08-en.svg)

Before they went, Oliver wanted to know whether the big machine could swallow itself. Ascoli explained that its input is a pair, a machine and a number, and so it fits only into an evaluation machine that is made for pairs. He would have to order a larger one, and that one would not fit into itself either. Oliver looked disappointed and offered it half of his sandwich.

::: {.verse}
**The Rope and the Post**

| At one o'clock the ring was round,
|     At two a little thin,
| At three it was so flat I found
|     No room to sit within.
|
| Each moment had a ring to show,
|     Each ring was near the last.
| A single point walked, calm and slow,
|     Through all of them and passed.
|
| But put a post inside the ring
|     And pull and push and shout:
| It turns and folds, the silly thing,
|     But no way leads it out.
:::

One point walks through the library, and it is a film. What about a whole crowd of machines? In Chapter 5 an infinite crowd of points sometimes fitted into a suitcase, and then some of them had to crowd together at a point. Which crowds of machines can be packed?

## The mathematical secret

> **Definition.** The **evaluation map** is $\operatorname{ev}\colon C(X,Y)\times X\to Y$, $\operatorname{ev}(f,x)=f(x)$. Here $C(X,Y)$ has the compact-open topology.
>
> **Theorem.** If $X$ is a locally compact Hausdorff space, then $\operatorname{ev}$ is continuous.
>
> **Theorem (exponential law).** For $F\colon X\times Y\to Z$ let $\hat F(x)(y)=F(x,y)$. If $F$ is continuous, then $\hat F\colon X\to C(Y,Z)$ is continuous. If $Y$ is a locally compact Hausdorff space and $\hat F$ is continuous, then $F$ is continuous.
>
> **Definition.** Let $f,g\colon X\to Y$ be continuous. A **homotopy** from $f$ to $g$ is a continuous $H\colon X\times[0,1]\to Y$ with $H(x,0)=f(x)$ and $H(x,1)=g(x)$ for all $x\in X$.
>
> **Proposition.** Let $X$ be a locally compact Hausdorff space. Then $f$ and $g$ are homotopic exactly when a path in $C(X,Y)$ joins them.

How to read the signs: $C(X,Y)\times X$ is the product of Chapter 3, so its points are pairs of a function and an input. The hat in $\hat F$ says that the first slot has been filled and the second one is still open.

The proof of the first theorem is Figure 3. If $f(x)$ lies in the open set $W$, choose an open $V$ round $x$ whose closure $K$ is compact and has $f(K)\subseteq W$. Then every $g\in V(K,W)$ and every $y\in V$ give $g(y)\in W$. The first half of the exponential law needs no condition on $Y$; it rests on the tube lemma of Chapter 5, which says this: if an open set in the product contains all pairs $(x,y)$ with $x$ fixed and $y$ in a compact set $K$, it also contains all pairs $(x',y)$ with $y$ in $K$ and $x'$ near enough to $x$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Evaluation | The machine with a wide and a narrow slot | Treat the function as an input |
| Two slots at once | The rider on the top of the mountain | See why two good slots are not enough |
| Locally compact | A gate over a stretch with room round 3 | Make evaluation continuous |
| Exponential law | The kitchen scales with a bowl on them | Change between two inputs and machines that make machines |
| Homotopy | The film of a rope | Study deformations as paths |

## Think about it

1. The mountain fooled the big machine. Can the row $x$, $x^2$, $x^3$ do it as well, if the inputs run from $0$ up to but not including $1$ and nearness is measured with gates?
2. Going from a machine with two slots to its factory, the theorem asks nothing of the space of the first slot, and nothing of the second either. Yet the proof uses a compact set. Where does it come from?
3. Let $\gamma(t)$ be the machine that multiplies by $t$, for inputs on the whole number line. As $t$ runs from $0$ to $1$, is this a path for the topology of gates? And for the strict ruler of Tale 12.2, which looks at all inputs at once?

::: {.answers}
**Answers.** 1. No. Each number below $1$ lies in a compact stretch with room round it, so evaluation is continuous there. If the machines go to $0$ for the gates and the numbers $x_n$ go to a number below $1$, then $x_n^n$ goes to $0$. The numbers that would fool the machine run to $1$, and $1$ is not an input. 2. From the gate. The delivered machines are tested with gates, and each gate stands over a compact set $K$ of the second slot. So the compact set comes with the test, and we need not ask the spaces for it. 3. For the gates it is a path: on a stretch from $-R$ to $R$ the machines for $t$ and $s$ differ by at most $|t-s|R$, which is small when $t$ and $s$ are near. For the strict ruler it is not. On the whole line the gap $|t-s|\cdot|x|$ has no bound as soon as $t\neq s$.
:::

## History notes

**A logician finds that he is not the first.** Haskell Curry entered Harvard College because he wanted to study medicine, and he changed to mathematics. In the year 1927 to 1928 he was a teacher at Princeton with a plan for a thesis in logic. In the library there he came upon a paper by M. Schönfinkel, printed in 1924, that already used ideas like his own. His colleague Veblen assured him that this was good news. Today the step from a machine with two slots to a machine that makes machines is called currying, after Curry. The name was given by Christopher Strachey, in lecture notes from about 1967.

*Source: J. J. O'Connor and E. F. Robertson, "Haskell Brooks Curry", MacTutor History of Mathematics Archive; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)".*
