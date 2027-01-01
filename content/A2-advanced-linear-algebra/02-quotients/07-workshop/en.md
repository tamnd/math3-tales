---
title: The Gallery on Sunday
form: 2
quote: "Today you can see everything. Kindly do not use it all up, we need some of it again on Monday."
by: "Notice in the lift, on the day of the boiler cleaning"
---

It turned out that the boiler gallery had a back wall, and that it was green.

On Sunday the boiler is cleaned, and there is no steam. The blind had been rolled up, so that one could walk under it and out on the other side. The lamp was still burning at the far end, the nail was shining in the floor, and on the stool lay a sheet of squared paper, a bag of beans and seven coins. Whoever comes in may try the things out. Each experiment asks the question of the whole chapter. Which differences do we agree not to see?

## The laboratory

The answers stand after the puzzles. Write down a guess before you look there.

### 1. Two people who do not trust each other

On the floor each line of light is one thing. All places $(x,y)$ on it have the same number $2y-x$, the number of their slat. Now somebody brings a rule for places, for example "one step to the side". Is it also a rule for the lines? It is one if two people who start on the same line always end on the same line. If they can end on two lines, the rule depends on who does it, and then it tells us nothing about a line.

Oliver starts at $(1,1)$ and Alice starts at another place of slat 1. Six rules are to be tested:

| Rule | The place $(x,y)$ goes to |
|---|---|
| One step to the side | $(x,y+1)$ |
| The uneven stretch | $(2x,3y)$ |
| The mirror | $(x,-y)$ |
| The great exchange | $(4y,x)$ |
| The slanted push | $(x+y,y)$ |
| All into one row | $(x-2y,0)$ |

::: {.play #two-walkers}
![](figs/01-en.svg)

**Which of the six rules are rules for lines of light?** Choose a rule, say "works" or "breaks", and let the two people go after that. Then put Alice on another place of the line and see if anything changes.

On paper it goes like this. Draw the floor on squared paper, with the line through $(-3,-1)$, $(-1,0)$, $(1,1)$ and $(3,2)$. One of you is Oliver and takes $(1,1)$. The other is Alice and takes one of the other places. Both use the same rule without showing it to each other, and both calculate $2y-x$ for the place where they end. Compare the two numbers. If you play alone, be Oliver first and Alice after him.
:::

Two equal numbers are a good sign and no proof, because there are more places on the line than the two that you took, and there are other lines too. For a proof look at the step between two people. On one line this step is always a multiple of $(2,1)$, and these are the steps that we agree not to see. What becomes of $(2,1)$ under the rule?

### 2. Nine beans on a table

You need nine dry beans, a sheet of paper and one eye. Lay the beans in three rows of three, each five centimetres from its neighbours. Now bring your eye down to the height of the table, close the other one and look across the sheet. A bean that lies exactly behind another one cannot be seen.

If you look straight along one row, the first bean hides the two behind it. There are three rows, so three beans are in front and the other six are hidden. The direction of this view is $(1,0)$. The direction $(1,1)$ goes across the corners of the squares. The direction $(2,1)$ is that of our light: two beans along, one to the side. And in the direction $(3,1)$ you go three beans along for one to the side.

![Figure 1. The nine beans from above, and the four directions in which you look.](figs/02-en.svg)

The eye is so near that it can look along one line only, so do it line by line. Choose a direction. With a ruler draw every line in this direction that goes through a bean. Then bring your eye to the end of each line, one after the other, and count the bean that you see in front. It hides all the others on its line.

How many beans do you count in each of the four directions? Is there one in which all nine can be seen?

Whoever looks along a direction agrees not to see the steps in this direction. The beans on the table have not changed, and nothing was taken away. What you count are the cosets on which a bean lies.

### 3. Seven coins and a friend

On Wednesday a row of seven lamps told us which of them had been misread. With coins this becomes a trick. Lay seven coins in a row and number them from 1 to 7. Write three groups on a slip of paper:

| Group | Coins | Worth |
|---|---|---:|
| A | 4, 5, 6, 7 | 4 |
| B | 2, 3, 6, 7 | 2 |
| C | 1, 3, 5, 7 | 1 |

1. The friend turns the coins to heads and tails as he likes.
2. In each group you count the heads. If their number is odd, the group counts with its worth, and if it is even, with 0. Add the three results. If you get 0, leave everything as it is. Otherwise turn over the coin with this number.
3. Look at the wall. The friend may turn one coin over, or none, and says nothing.
4. Count the three groups again. The sum is the number of his coin, and 0 means that he left them alone.

Suppose that heads lie at 2, 3 and 7. Group A has one head, and it counts 4. Group B has three, and it counts 2. Group C has two, and it counts 0. The sum is 6, so you turn coin 6.

![Figure 2. Heads are orange. Above, the row that the friend has laid. Below, the same row after you have turned coin 6. Now each group has an even number of heads.](figs/03-en.svg)

The friend may lay the seven coins in $2^7=128$ ways. Will one coin always be enough in step 2, or are there bad rows for which you would have to turn two?

## Puzzles

The first ones are easy. For the last two you may sit on the stool.

1. Four buckets stand on the floor at $(4,1)$, $(0,-1)$, $(6,2)$ and $(1,0)$. How many shadows are on the blind?
2. Oliver walks to slat 3, then again a walk to slat 3, and then a walk to slat $-2$. He does not say which walks he took. On which slat does he end, and where does the light of his place meet the blind?
3. A machine hears a tune of three notes and writes down the jumps: $T(x,y,z)=(x-y,\,y-z,\,z-x)$. Which tunes does it take for the same? Can it write $(1,1,1)$? How large is its image?
4. We agree not to see the steps $(1,1,0)$ and $(0,1,1)$. First forget the one and then the other, and make $(1,2,3)$ as short as you can. Which number remains, and when do two lists have the same number?
5. Stretch the floor by $a$ in the direction of $x$ and by $b$ in the direction of $y$. For which $a$ and $b$ is this a rule for lines of light?
6. In the trick with the coins the friend cheats and turns the coins 3 and 5. What do you say? You turn this coin back and count the groups again. Is everything as it was?
7. Agree not to see $x^3$ and all its multiples. What remains of $(1+x)^5$? Use it to find $1.01^5$ without a long multiplication. How large is the codimension of what we do not see?
8. Between two small rooms with nothing but $0$ in them stand two halls, and the row is exact everywhere: $0\to U\to V\to0$. What can you say about $U$ and $V$? And what if there is only one hall, $0\to U\to0$?
9. The map $g(x,y)=2y-x$ gives each place the number of its slat. Oliver goes back from the number $n$ to the place $s(n)=(-n,0)$, and Alice goes back to $r(n)=(0,\tfrac12n)$. Show that both are sections of $g$. Take $(5,2)$ apart in both ways, into a vector that $g$ forgets and a place on the way back. Which of the two ways leads to the blind?
10. Think of endless rows of numbers, and agree not to see finitely many places: two rows count as one if they differ at finitely many places only. Row $a$ has a $1$ at each even place and $0$ elsewhere. Row $b$ has a $1$ at each multiple of $3$, and row $c$ at each multiple of $5$. Show that $ra+sb+tc$ counts as $0$ only if the three numbers $r$, $s$ and $t$ are all $0$. What does this say about the size of the quotient?

::: {.answers}
**Answers to the laboratory.**

Experiment 1. The fourth column says what becomes of the step $(2,1)$.

| Rule | Oliver from $(1,1)$ | Alice from $(3,2)$ | The step | Rule for lines? |
|---|---|---|---|---|
| One step to the side | $(1,2)$, slat 3 | $(3,3)$, slat 3 | $(2,1)$ | yes |
| The uneven stretch | $(2,3)$, slat 4 | $(6,6)$, slat 6 | $(4,3)$ | no |
| The mirror | $(1,-1)$, slat $-3$ | $(3,-2)$, slat $-7$ | $(2,-1)$ | no |
| The great exchange | $(4,1)$, slat $-2$ | $(8,3)$, slat $-2$ | $(4,2)$ | yes |
| The slanted push | $(2,1)$, slat 0 | $(5,2)$, slat $-1$ | $(3,1)$ | no |
| All into one row | $(-1,0)$, slat 1 | $(-1,0)$, slat 1 | $(0,0)$ | yes |

A linear rule works exactly if the step $(2,1)$ becomes a multiple of $(2,1)$, because then no step of $W$ leaves $W$. The mirror looks harmless, and it fails. The great exchange looks complicated, and it works. The last rule brings Oliver and Alice to the same place, and this is allowed: $(0,0)$ is a multiple of $(2,1)$ too. The first rule is not linear, for it moves the nail. But it pushes all places by the same step, so the difference between two people stays as it was.

Experiment 2. One counts 3, 5, 7 and 9 beans. Along $(2,1)$ there are two pairs in which one bean hides the other, so $9-2=7$. Along $(3,1)$ no step from one bean to another is a multiple of the direction, because three beans in a row have only two steps between them. So all nine can be seen.

![Figure 3. What the eye sees in each of the four directions. Each dot is a line on which beans lie, and the number in it says how many.](figs/04-en.svg)

Experiment 3. One coin is always enough. If the sum is 6, then turning coin 6 changes the groups A and B, in which the 6 stands, and after that no group is odd. It works in the same way for each number from 1 to 7, because coin $k$ lies in exactly the groups whose worths add up to $k$. In the words of Wednesday: the rows with the sum 0 are the kernel, it has 8 cosets, and each of them has exactly one member with at most one head. This is its normal form.

**Answers to the puzzles.**

1. Two. The slats are $2-4=-2$, then $-2-0=-2$, then $4-6=-2$, and $0-1=-1$.
2. On slat $3+3-2=4$, whichever walks he took. His light meets the blind two steps from the nail, at $(0,2)$.
3. All tunes that differ by a multiple of $(1,1,1)$, so that differ in their height only. The three jumps always add up to $0$, and $1+1+1=3$, so it cannot write $(1,1,1)$. The image has the size $3-1=2$, and it is the plane of all lists with the sum $0$.
4. Subtract $(1,1,0)$ once, and $(0,1,3)$ remains. Subtract $(0,1,1)$ once, and $(0,0,2)$ remains. From $(x,y,z)$ one gets first $(0,y-x,z)$ and then $(0,0,x-y+z)$. So two lists count as one exactly when $x-y+z$ is the same. The sizes are 3, then 2, then 1.
5. The step $(2,1)$ becomes $(2a,b)$. It is a multiple of $(2,1)$ exactly when $a=b$. So both stretches must be equal.
6. You say 6. The coins 3 and 5 change the groups B and C, and A and C. Group C is changed twice, so A and B are odd, and $4+2=6$. If you now turn coin 6, all groups are even again. But three coins lie differently from before. The trick needs the promise "at most one".
7. What remains is $1+5x+10x^2$. For $x=0.01$ this gives $1+0.05+0.001=1.051$. The exact value is $1.0510100501$, and the missing part is small because $x^3$ is only $0.000001$. Three numbers $a,b,c$ in $a+bx+cx^2$ can be chosen freely, so the codimension is 3.
8. Exact at $U$ says that the map from $U$ to $V$ forgets only $0$. Exact at $V$ says that it reaches all of $V$. So it is an isomorphism, and $V$ is a copy of $U$. With one hall, all of $U$ is forgotten on the way to the right, and only $0$ was brought from the left. So $U$ is $0$.
9. From $(-n,0)$ one gets $2\cdot0+n=n$, and from $(0,\tfrac12n)$ one gets $n-0=n$. Both maps are linear, so both are sections. The place $(5,2)$ has the number $4-5=-1$. Oliver's way back gives $s(-1)=(1,0)$, and $(5,2)=(4,2)+(1,0)$ with $(4,2)=2\cdot(2,1)$. Alice's way back gives $r(-1)=(0,-\tfrac12)$, and $(5,2)=(5,\tfrac52)+(0,-\tfrac12)$ with $(5,\tfrac52)=\tfrac52\cdot(2,1)$. Her way leads to the blind, to the point where the light of the place arrives. So the floor is the direct sum of the line of light through the nail and the line of the blind. Oliver's line, with all places $(x,0)$, does the same service.
10. Look at the places $2,4,8,16,\dots$. There $a$ has a $1$, and $b$ and $c$ have $0$. In the row $ra+sb+tc$ the number $r$ stands at all these places, and they are endlessly many. If the row counts as $0$, then $r=0$. The powers of $3$ give $s=0$ in the same way, and the powers of $5$ give $t=0$. So the cosets of the three rows are independent. One can do the same with any number of primes, and there are endlessly many of them. So the quotient has no finite dimension.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| When do two things count as one? | If their difference lies in the subspace $W$. All things that count as one are a coset $v+W$ | "Nearly the same" is not handed on |
| How does one calculate with cosets? | $(u+W)+(v+W)=(u+v)+W$, and the same with a number in front | A new rule must be tested: does the result depend on the choice? |
| How large is $V/W$? | $\dim V-\dim W$, the codimension of $W$ | If $V$ is endless, one cannot subtract. Count independent conditions instead |
| What does a linear map know? | $V/\ker T\cong\operatorname{im}T$: it forgets its kernel and renames the rest | It can be read from $V/W$ only if it is $0$ on $W$ |
| May one forget in two steps? | $(V/U)/(W/U)\cong V/W$ | $U$ must lie in $W$ |
| And if neither lies in the other? | $U/(U\cap W)\cong(U+W)/W$ | $U/W$ has no meaning then |
| How does one write it in one line? | $0\to W\to V\to V/W\to0$ is exact | The way back from $V/W$ to $V$ is a choice |

::: {.verse}
**The Agreement**

| Three buckets, one long line of light,
| One shadow on the blind.
| The dial showed three, and it was right,
| But left the mix behind.
|
| So first agree what not to see,
| The steps that leave no trace.
| Each line is then one thing, and we
| May call it by one place.
|
| And when a rule for lines is planned,
| From one line two set out.
| If on one line they do not land,
| The rule is what to doubt.
:::

## The next door

In the afternoon Gessolk let the two look into the open boiler before she closed it again. Behind the hatch were a sieve, a funnel and a great deal of soot. Here one could see with one's own eyes how hard and soft coal fell into the same funnel, and why the dial behind the hatch cannot tell them apart. It counts the shovels. After the step $(1,-1)$, one shovel more of the hard coal and one less of the soft, its needle stands where it stood before.

Then the hatch fell shut, and the first steam came. From the outside there are only the dials on the wall. Alice wrote down what each of them shows of this step, also the one that is now hidden behind the hatch.

| Dial | What it shows | Of the step $(1,-1)$ it shows |
|---|---|---:|
| Behind the hatch | $x+y$ | $0$ |
| Heat | $2x+2y$ | $0$ |
| Hard coal | $x$ | $1$ |

![Figure 4. The closed boiler and its three dials, each asked about the step (1, −1). Two do not move.](figs/05-en.svg)

She noticed that the table can be read in two ways. One can take a step and ask all the dials about it. But one can also take a dial and ask which steps it does not notice. Two of these dials overlook exactly the same steps, although they show different numbers. And this boiler is a small machine. Farther down there are others, with more dials than one can count in an hour, and nobody has opened them for years.

"A machine forgets directions," said Gessolk through the steam. "How do you find out from outside, with gauges only, which ones are left?"
