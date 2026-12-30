---
title: Ascoli's Two Rules
form: 2
quote: "I have never raised my voice in my life. I say nine, always nine. That is how I met the lamp."
by: "Machine 9, statement about the damage"
---

At ten past nine a machine went through the lamp.

Once a year Ascoli took a part of his library to the fair in the next town, and for this he had borrowed the leather suitcase of Chapter 5. This morning he was packing the calmest machines he owned. Machine $1$ answers $1$ to every input, machine $2$ always answers $2$, and so on without end. But in this suitcase a machine lies at the height of its answers. Machine $1$ lay well, with machine $4$ the lid would not close any more, and machine $9$ was the one that met the lamp.

So not every infinite crowd of machines can be packed. Which crowds can?

![Figure 1. Ascoli packs the machines that always give the same answer. The first three fit, and from the fourth on they stick out.](figs/01-en.svg)

::: {.verse}
**The Case That Would Not Close**

| He packed the calm machine of One,
|     The calm machine of Two.
| By Nine the lamp was all undone,
|     By Twelve the ceiling too.
|
| They did not hum, they did not shake,
|     They did not make a sound.
| But for that crowd no man can make
|     A case, the whole world round.
:::

## When does the lid close?

In Chapter 5 a place was compact if finitely many rugs are enough whenever rugs cover it. Tale 5.4 showed that in a place with a ruler this comes to the same as a rule about crowds: **each infinite row in the case has a part that crowds towards one point, and this point lies in the case too.** Now the points are machines. Let the inputs run from $0$ to $1$, and let the ruler be the one of Tale 12.2: the distance of two machines is their largest gap.

The machines $1$, $2$, $3$ and so on fail at once. Any two of them are at least $1$ apart, so no part of the row can crowd.

Oliver knew the remedy from Chapter 5. In the plane a set is compact exactly when it is closed, so that it contains its limits, and bounded, so that it fits into a frame. So one must cut off the crowd at the top and at the bottom. This is **Rule 1**, "at each input, stay between two bounds": for each input there is a lowest and a highest answer that no machine of the family passes. Such a family is called **pointwise bounded**.

Another input may have other bounds. Take the machines "$t$ times $x$" on the endless road, one for each $t$ from $0$ to $1$. The machine $x$ runs as far as you like. But at the input $7$ all answers of the family lie between $0$ and $7$, at the input $1000$ they lie between $0$ and $1000$, and Rule 1 asks for nothing else.

## The waves that saw through leather

Oliver was sure that Rule 1 was enough, and Ascoli let him pack. He chose the doubling waves $s_n(x)=\sin(2^n\pi x)$. None of them ever answers more than $1$ or less than $-1$. He shut the lid and sat down on it. For a moment it was quiet. But each wave goes up and down twice as often as the one before it, like a saw with finer and finer teeth. A thin line of leather dust ran down the side, and the waves came out through the slit, one after the other.

| Machine | at $\frac14$ | at $\frac18$ | at $\frac1{16}$ | at $\frac1{32}$ |
|---|---:|---:|---:|---:|
| $s_1$ | 1 | 0.71 | 0.38 | 0.20 |
| $s_2$ | 0 | 1 | 0.71 | 0.38 |
| $s_3$ | 0 | 0 | 1 | 0.71 |
| $s_4$ | 0 | 0 | 0 | 1 |

Read the column of $\frac1{16}$. The wave $s_3$ says $1$ there, and all later waves say $0$. Each wave has an input of this kind, at $\frac1{2^{n+1}}$. So any two waves are at least $1$ apart, and again no part of the row can crowd, although the whole row stays inside the frame from $-1$ to $1$.

In a frame of the plane there is no room for infinitely many points that are all $1$ apart. In the library there is room, because each new wave finds a new input where it can differ from the others.

![Figure 2. Two ways to stay out of the suitcase. On the left the answers run away. On the right they stay in the frame and change faster and faster.](figs/02-en.svg)

## One neighbourhood for the whole family

What is wrong with the waves? Each single one is continuous. At the input $0$ all of them say $0$. Allow an error of $\frac12$ and ask how far the input may go before the answer reaches it. The first wave allows a distance of $\frac1{12}$, the second $\frac1{24}$, the third $\frac1{48}$. Each wave has its own stretch, and each stretch is half as long as the one before. No stretch is left that would do for all.

Now compare the machines "$a$ times $x$" with $a$ from $-2$ to $2$. When the input moves by some distance, the answer moves by at most twice this distance. So for the same error of $\frac12$, everybody is safe as long as the input moves by less than $\frac14$. One stretch serves infinitely many machines.

This is **Rule 2**, "do not change too wildly": for each input $x$ and each allowed error there is one neighbourhood of $x$ in which every machine of the family stays within the error. Such a family is called **equicontinuous**. The King's two decrees differed in the same way: the first gave each hour a waiting number of its own, the second wanted one number for all hours. Here it is one neighbourhood for all machines.

![Figure 3. The allowed error is 1/2 on both sides. On the left each wave needs a shorter stretch than the last. On the right one stretch serves all machines from -2x to 2x.](figs/03-en.svg)

Rule 2 does not forbid steep machines. The square root starts straight up at $0$, and it may travel, alone or with any nine friends. Each of the ten has a neighbourhood that suits it, and the part that is common to ten neighbourhoods is still a neighbourhood. Only an infinite family can break Rule 2.

| Family, inputs from 0 to 1 | Rule 1 | Rule 2 | The suitcase |
|---|---|---|---|
| always $n$, for $n=1,2,3,\dots$ | broken | kept | the lamp |
| the waves $s_n$ | kept | broken | the slit |
| $ax$ with $a$ from $-2$ to $2$ | kept | kept | closes |
| the square root alone | kept | kept | closes |

## Eighty-one zigzags

Why should two rules be enough? Look at one large family. A machine belongs to it if it says $0$ at the input $0$ and if its answer never changes by more than its input does. There are straight ones in it, wavy ones, and some with a thousand corners.

Alice took squared paper with squares of side $\frac14$. The graphs cannot get above $1$ or below $-1$, so the sheet has a top and a bottom. That is Rule 1. She drew the graph of one machine. At each vertical line she went to the nearest corner of a square, and if the graph ran exactly in the middle between two corners, to the upper one. Then she joined these corners by straight pieces. From one line to the next the answer changes by at most the side of a square. That is Rule 2. If it climbs by a whole square, the nearest corner climbs by exactly one square too. If it climbs by less, the corner cannot climb by more. The same holds on the way down. So the next corner lies one square higher, or at the same height, or one square lower.

![Figure 4. A machine of the family in blue and its zigzag in orange. Each piece goes one square up, stays level, or goes one square down.](figs/04-en.svg)

A zigzag has four pieces, and each piece has three choices. This makes $3\cdot3\cdot3\cdot3=81$ zigzags.

How far can a graph be from its own zigzag? At the vertical lines the gap is at most half a square, for the corner is the nearest one. Where the zigzag climbs, it climbs at least as fast as the graph, so the gap only moves from its value at one line to its value at the next, and it stays within half a square. On the way down it is the same. Where the zigzag is level, the graph can leave it by another half a square, since the nearer line is at most half a square away. So the gap is never more than one square, that is $\frac14$. The family is infinite, and still each member lives next door to one of only $81$.

| Side of a square | Number of zigzags | A machine and its zigzag differ by at most |
|---:|---:|---:|
| 1/2 | 9 | 1/2 |
| 1/4 | 81 | 1/4 |
| 1/10 | 59,049 | 1/10 |

Now take any infinite row of machines from the family. There are only $81$ zigzags, so infinitely many machines of the row share one. These are at most $\frac14+\frac14=\frac12$ apart from each other. Keep them and send the others home. Of those that stayed, infinitely many share a zigzag on the paper with the side $\frac1{10}$, and they are at most $\frac15$ apart. Go on with finer and finer paper. Now pick one machine from the first crowd, then from the second crowd one that stands later in the row, then from the third a still later one, and so on. From the second pick on, all of them belong to the second crowd and are at most $\frac15$ apart, from the third on they are nearer still. So the machines that you picked crowd together.

![Figure 5. Finer paper again and again. At each step one zigzag has infinitely many machines of the row, and only these stay.](figs/05-en.svg)

In Tale 12.2 we saw that a crowding row of continuous machines never misses its goal: there is a continuous machine to which it goes. This one also says $0$ at $0$ and also never changes by more than its input. So it is in the family, and the lid closes.

## On an endless road

**Ascoli's theorem** says that the two rules decide it on much larger places too. The inputs may form any locally compact Hausdorff space, as in Tale 12.4, and nearness is tested with gates. There is no squared paper there. Tychonoff's theorem from the palace of Chapter 9 takes its place: each input is a room, and a machine picks one answer in each room. If Rule 1 holds, all the choices that it allows are compact together. But this is said for the slips of Tale 12.1, which test single inputs, and we want gates.

Here Rule 2 helps, and one can see it on our large family. Put posts at $0$, $\frac15$, $\frac25$, $\frac35$, $\frac45$ and $1$, and let two machines differ by at most $\frac1{10}$ at the six posts. Each input has a post within $\frac1{10}$. On the way to it the first machine changes by at most $\frac1{10}$, at the post the gap is at most $\frac1{10}$, and on the way back the second machine changes by at most $\frac1{10}$. So the gap is at most $\frac3{10}$ everywhere. **If a family keeps Rule 2, a few single tests watch a whole compact stretch.** The error grows from $\frac1{10}$ to $\frac3{10}$, but with more posts and a smaller gap one can make it as small as one likes.

![Figure 6. Six posts watch the whole stretch. From an input to a post (1), across the gap (2), and back (3).](figs/06-en.svg)

The rules are not too strict either. If the lid closes, both of them hold. At one input the answers of a compact family form a compact set of numbers, so they are bounded. And in a compact family one can choose finitely many machines so that each of the others is near to one of them. For these few there is one neighbourhood on which they all stay within the allowed error, as for the ten friends. Every other machine is near to one of the few, and so on this neighbourhood it stays within only a little more.

One small thing must still go into the case. The machines $\frac xn$ keep both rules, but the machine $0$ to which they go is not one of them. So one packs the **closure**, which is the family together with its limits.

## A cup of cold milk

Cold milk stands in a warm room. Call the temperature of the room $1$ and that of the milk $0$. The milk warms up with a speed that is equal to what is still missing. We want its temperature after one unit of time. A computer divides the time into $n$ equal steps, and during a step it keeps the speed that the milk had at the beginning of the step.

| Steps | 1 | 2 | 5 | 10 | 100 |
|---|---:|---:|---:|---:|---:|
| Temperature at the time 1 | 1 | 0.75 | 0.672 | 0.651 | 0.634 |

![Figure 7. The milk with 1, 2 and 5 steps, and the true curve below them. All of them start at 0, and no slope is above 1.](figs/07-en.svg)

Each calculation gives a graph of straight pieces. It starts at $0$, and its slopes lie between $0$ and $1$. So all these graphs lie in the suitcase that we have just closed, and some part of the row must go to a continuous curve. For the milk we know this curve, and at the time $1$ it has the height $0.632$. For many equations of this kind nobody has a formula. Then Ascoli's theorem still finds a limit curve. That it obeys the equation takes one more calculation, which we leave out. In this way one proves that a solution exists before anybody can write it down.

## The road so far

![Figure 8. From a hole in the ceiling to a lid that closes.](figs/08-en.svg)

At noon the case was full. It held infinitely many machines and weighed no more than an umbrella. Ascoli glued his two rules on the lid. Oliver had just come down the long gallery at full speed and had stopped only at the ladder. He read the label, read it again, and walked back to pick up his cap.

::: {.verse}
**The Label on the Lid**

| Rule One: at every single place
|     Stay in between two bars.
| I pack you in a leather case
|     And not among the stars.
|
| Rule Two: if someone nudges x,
|     You all move just a bit.
| The one who saws and jumps and wrecks
|     Will find he does not fit.
|
| Keep both, and you may be a crowd
|     With no last one in sight:
| The lid comes down, the lock clicks loud,
|     And all of you fit tight.
:::

The library is packed, and in the street somebody calls that the last train leaves this evening. What does one take home from Topolia?

## The mathematical secret

> **Definition.** Let $\mathcal F$ be a family in $C(X,\mathbb R^n)$. It is **pointwise bounded** if for each $x\in X$ the set $\{f(x):f\in\mathcal F\}$ is bounded. It is **equicontinuous** if for each $x\in X$ and each $\varepsilon>0$ there is a neighbourhood $N$ of $x$ with $|f(y)-f(x)|<\varepsilon$ for all $f\in\mathcal F$ and all $y\in N$.
>
> **Lemma.** On an equicontinuous family the pointwise topology and the compact-open topology are the same.
>
> **Theorem (Ascoli).** Let $X$ be a locally compact Hausdorff space. The closure of $\mathcal F$ in $C(X,\mathbb R^n)$ with the compact-open topology is compact exactly when $\mathcal F$ is equicontinuous and pointwise bounded.

How to read the signs: $\mathcal F$ is the family of machines, and an answer is now a list of $n$ numbers, so that $|\cdot|$ is the length in $\mathbb R^n$. The neighbourhood $N$ may depend on $x$ and on $\varepsilon$, but it does not depend on $f$.

The proof has the steps of the story. By Tychonoff's theorem the closure of $\mathcal F$ for single tests is compact. It is still equicontinuous, because "$|f(y)-f(x)|\le\frac\varepsilon2$" is a closed condition on $f$. By the lemma it is compact for the gates too. This half needs no condition on $X$. The other half uses a compact region round $x$, and this is where the space must be locally compact.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rule 1, pointwise bounded | The machine that met the lamp | Keep the answers at each input between two bounds |
| Rule 2, equicontinuous | One stretch round 0 for all machines from $-2x$ to $2x$ | Keep the family from changing faster and faster |
| Bounded is not enough | The slit in the leather | See why Rule 2 is needed |
| Finitely many zigzags | The 81 paths on squared paper | Find a part of a row that crowds |
| Ascoli's theorem | The lid with the label | Show that a limit exists, for example a solution of an equation |

## Think about it

1. The machines $x$, $x^2$, $x^3$ and so on, with inputs from $0$ to $1$, are where our chapter began. Which rule do they break, and at which input?
2. In the family of the zigzags we demanded the answer $0$ at the input $0$. What happens to the suitcase if we drop this demand and keep the other one?
3. Take the machines "$x$ plus $c$" on the endless road, with $c$ from $0$ to $1$. No member is bounded. Does the case close, if nearness is tested with gates?

::: {.answers}
**Answers.** 1. All answers lie between $0$ and $1$, so Rule 1 is kept. Rule 2 is broken at the input $1$. All machines say $1$ there, but at $0.99$, and at any other input below $1$, late machines say almost $0$. So no neighbourhood of $1$ serves all of them. At each input below $1$ the rule is kept. 2. Now each constant machine belongs to the family, and Rule 1 is broken: machine $9$ is back at the lamp. Rule 2 is kept. If the answers at $0$ must lie between two bounds, for example $0$ and $5$, then the case closes again. 3. Yes. At the input $x$ the answers lie between $x$ and $x+1$, and each machine changes exactly as much as its input. So both rules hold. The family also contains its limits, because $c$ runs over the whole stretch from $0$ to $1$ with both ends.
:::

## History notes

**The librarian and the real Ascoli.** Our librarian is invented. The name belongs to Giulio Ascoli, who proved a first form of the theorem in 1884. Cesare Arzelà made it much stronger. In a paper of 1895 he showed that each row of functions that keeps both rules has a part that converges uniformly. The title of the paper is "Sulle funzioni di linee", which means "On functions of lines": here, too, a whole curve is the input. At a technical school in Florence, Arzelà had once taught a boy named Vito Volterra. The pupil became a mathematician of world rank and a friend. Arzelà wrote him $96$ letters in thirty years, and some of them speak of his research on functions of lines.

*Source: J. J. O'Connor and E. F. Robertson, "Cesare Arzelà", MacTutor History of Mathematics Archive.*
