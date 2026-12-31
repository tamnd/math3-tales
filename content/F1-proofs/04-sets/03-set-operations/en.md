---
title: The Two Rings on the Floor
form: 2
quote: "Eleven trips across the hall this morning, and still nobody has poured me."
by: "The silver teapot"
---

Oliver was in charge of the silver, and Alice was in charge of tea. That was a fair division, and it worked until they came to the teapot.

It was a silver teapot. Oliver put it into the left ring, where the candlestick and the bell already stood. Alice came by, saw that the tea had no pot, and put it into the right ring beside the cup. Oliver came back and missed it. After the eleventh trip the lid was chattering, and both of them had begun to say "please" in a very unfriendly voice.

In the hall stood ten things. On the floor lay two rings of rope, the left one for everything made of silver and the right one for everything that belongs to tea. One teapot cannot stand in two places. Or can it?

## Where the rings cross

Quonna did not touch the teapot. She put the toe of her shoe under the left rope and pulled it a little way over the right one. Now there was a piece of floor that lay in both rings. She set the teapot down there, and it stood in the left ring and in the right ring, without moving. The sugar tongs, which had only been carried four times, were allowed to join it.

![Figure 1. Before: the teapot travels. After: the rings cross, and the teapot stands in both.](figs/01-en.svg)

Let $A$ be the set of the silver things, and $B$ the set of the things for tea. The piece of floor in the middle is the **intersection** of $A$ and $B$. It is written $A\cap B$, and in it is each thing that is in $A$ *and* in $B$. The floor inside the ropes, all together, is the **union**, written $A\cup B$. In it is each thing that is in $A$ *or* in $B$.

$$
\begin{gathered}
A=\{\text{teapot},\ \text{sugar tongs},\ \text{candlestick},\ \text{bell}\}\\
B=\{\text{teapot},\ \text{sugar tongs},\ \text{cup},\ \text{cosy},\ \text{strainer}\}\\
A\cap B=\{\text{teapot},\ \text{sugar tongs}\}\\
|A|=4,\qquad|B|=5,\qquad|A\cap B|=2
\end{gathered}
$$

(The cosy is the padded coat that keeps the teapot warm.) With the "or" one must take care. At the tea table "milk or lemon?" means one of the two, and whoever takes both gets a cup of curdled milk. In mathematics "or" means at least one, and both are allowed. If it were otherwise, the teapot would have to leave the union because it belongs there twice.

![Figure 2. All ten things in the hall. Seven stand inside the ropes, and three outside. The frame U is the whole hall.](figs/02-en.svg)

## Two sheets of paper too many

Each thing inside the ropes was to get one sheet of wrapping paper. Oliver counted $4$ silver things and $5$ things for tea, and fetched $4+5=9$ sheets. When everything was wrapped, two sheets were left. He counted again, and he had made no mistake with his fingers.

The mistake sat in the middle. The teapot and the sugar tongs were among the four, and they were among the five as well, so he had counted them twice. One must take them away once:

$$|A\cup B|=|A|+|B|-|A\cap B|=4+5-2=7$$

There are seven things inside the ropes. It is the same with people. Whoever adds up the members of two clubs counts everybody who is in both clubs twice, and orders too many chairs.

::: {.verse}
**The Teapot Complains**

| I'm silver, so they set me here.
|     I'm tea, so I go there.
| My spout is dizzy, and I fear
|     I'm quite beyond repair.
|
| Then someone pulled a ring of rope
|     Across the other's floor,
| And where they cross, there's room (I hope)
|     For me and one thing more.
:::

## Bring me the silver and the tea things

From the stairs Quonna called: "Bring me the silver and the tea things!" Oliver heard "and", thought of the intersection, and brought her two things, the teapot and the tongs. She was waiting for seven.

He had learned the signs well, and he had still been caught, because in daily speech "and" has two jobs. It can join two *heaps*, and then everything comes. It can also join two *questions about one thing*, and then only those things come that say yes twice. So it helps to turn an order into a question about a single thing before one starts to run.

| What Quonna calls | The question to one thing | The sign | What comes |
|---|---|---|---|
| "The silver and the tea things!" | Are you silver, or for tea? | $A\cup B$ | 7 things |
| "All silver that is for tea!" | Are you silver, and for tea? | $A\cap B$ | teapot, tongs |
| "All silver that is not for tea!" | Are you silver, and not for tea? | $A\setminus B$ | candlestick, bell |
| "All tea things that are not silver!" | Are you for tea, and not silver? | $B\setminus A$ | cup, cosy, strainer |

The last two lines have a new sign. $A\setminus B$ is the **difference**: one takes $A$ and takes out of it whatever is also in $B$. The order matters. $A\setminus B$ has two things and $B\setminus A$ has three, and no thing is in both. Two sets $C$ and $D$ without a common thing are called **disjoint**: $C\cap D=\varnothing$. The three pieces of floor inside the ropes are disjoint from each other, and so one may add them without fear: $2+2+3=7$.

![Figure 3. The same two rings four times. The coloured floor is the union, the intersection and the two differences.](figs/03-en.svg)

With pieces of the number line one works in the same way, and one asks about the ends one by one. Take $I=[0,3]$ and $J=(2,5)$:

$$
\begin{gathered}
I\cup J=[0,5)\qquad I\cap J=(2,3]\\
I\setminus J=[0,2]\qquad J\setminus I=(3,5)
\end{gathered}
$$

Why is $3$ in the intersection and $2$ not? $3$ is the last number of $I$, and it lies in the middle of $J$, so it says yes twice. $2$ lies in $I$, but $J$ does not take in its end $2$. That is also why $I\setminus J$ may keep its $2$.

![Figure 4. Two pieces of the number line and what the four signs make of them.](figs/04-en.svg)

## Everything that is not silver

The next order was: "All that is not silver goes into the green cart." Oliver took the cup, the cosy, the strainer, the boot, the umbrella and the globe. Then he looked out of the window. The apple tree was not silver. The garden gate was not silver. The cat Euclid, who was sitting under the tree, was not silver either, and Oliver went to look for a large box.

Alice held the door shut. "Not silver" says what is left out, and it does not say where one is looking. Quonna had meant this hall. The set of all things that are under discussion is called the **universal set** $U$. Here $U$ is the set of the ten things in the hall. Only then does "all that is not in $A$" become a set. It is the **complement** of $A$ and is written $A^c$:

$$A^c=U\setminus A$$

It has $10-4=6$ things, the six that Oliver had taken first. In another hall it would be another set. The complement of $\mathbb N$ in $\mathbb Z$ has only $-1,-2,-3$ and so on. In $\mathbb R$ it also has $\tfrac12$ and $\sqrt2$.

Two small rules can now be seen in the hall. Six things are in $A^c$. Which things of the hall are *not* among these six? The four silver ones. So the complement of the complement is the first set again: $(A^c)^c=A$. And "silver and not for tea" is the same as "in $A$ and in the complement of $B$": $A\setminus B=A\cap B^c$. (For $B^c$ the set $B$ must lie in $U$ too.)

![Figure 5. The complement of the silver is what is left of the hall. The garden does not belong to it.](figs/05-en.svg)

## A third ring

Because of the cart, Quonna laid down a third ring for everything that has a handle. How many different places are there on the floor now? Alice counted with her finger and found seven. Oliver did not count at all. Each thing, he said, has to answer three questions: silver, for tea, with a handle? For the first there are two answers. For each of them there are two answers to the second, and then two to the third. That makes $2\cdot2\cdot2=8$ places, and he was right. Alice had left out the floor outside the ropes, where the boot and the globe stood and said no three times.

| Silver? | For tea? | With a handle? | Who stands there |
|---|---|---|---|
| yes | yes | yes | teapot |
| yes | yes | no | sugar tongs |
| yes | no | yes | bell |
| yes | no | no | candlestick |
| no | yes | yes | cup, strainer |
| no | yes | no | cosy |
| no | no | yes | umbrella |
| no | no | no | boot, globe |

![Figure 6. Three rings and eight places. In this hall none of the places is empty.](figs/06-en.svg)

## The road so far

![Figure 7. One question about a thing, and what each little word makes of it.](figs/07-en.svg)

::: {.verse}
**What the Rings Say**

| The union is a friendly place:
|     One ring is all you need.
| The overlap's a stricter case,
|     For both must have agreed.
|
| Take from the first the second's share,
|     And see what stays behind.
| Begin the other way, and there
|     Are other things to find.
|
| And "not" needs walls. First name the hall,
|     Or you must pack the trees,
| The cat, the gate, the garden wall,
|     The mountains and the seas.
:::

The teapot went into its box last, and it was silent for the first time since breakfast. In the dining room twelve cups were waiting. A café on the other side of the river wanted some of them, and it had sent a note with only five words on it: "Not (broken or blue), please." Which cups should one send?

## The mathematical secret

> For two sets $A$ and $B$ and each thing $x$:
>
> **Union:** $x\in A\cup B$ exactly when $x\in A$ or $x\in B$ (or both).
>
> **Intersection:** $x\in A\cap B$ exactly when $x\in A$ and $x\in B$. If $A\cap B=\varnothing$, the sets are disjoint.
>
> **Difference:** $x\in A\setminus B$ exactly when $x\in A$ and $x\notin B$.
>
> **Complement** in a universal set $U$, for $A\subseteq U$: $A^c=U\setminus A$. Then $(A^c)^c=A$, and $A\setminus B=A\cap B^c$ if also $B\subseteq U$.

The sign $\cup$ is open at the top like a pot into which one throws everything. The sign $\cap$ is the same pot upside down, and little stays under it. In a picture of this kind the rectangle is $U$, and each ring is a set. Such a picture is called a **Venn diagram**. The rule for counting, $|A\cup B|=|A|+|B|-|A\cap B|$, holds for finite sets.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $A\cup B$ | Everything inside the ropes | "Or", with both allowed |
| $A\cap B$ | The teapot where the rings cross | "And", asked about one thing |
| $A\setminus B$ | The candlestick and the bell | "And not"; the order matters |
| $A^c$ | The hall without the silver, and no garden | "Not", as soon as $U$ is named |
| $\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$ | Two sheets of paper left over | Counting without counting twice |

## Think about it

1. Let $U=\{1,2,\ldots,10\}$, $A=\{1,2,3,4,5\}$ and $B=\{2,4,6,8,10\}$. Find $A\cup B$, $A\cap B$, $A\setminus B$ and $A^c$.
2. In a school $12$ children play chess, $9$ sing, and $5$ do both. How many children do at least one of the two?
3. When is $A\setminus B=A$? And when is $A\setminus B=\varnothing$?

::: {.answers}
**Answers.** 1. $A\cup B=\{1,2,3,4,5,6,8,10\}$, $A\cap B=\{2,4\}$, $A\setminus B=\{1,3,5\}$, $A^c=\{6,7,8,9,10\}$. 2. $12+9-5=16$. 3. The first when nothing is taken out, so exactly when $A$ and $B$ are disjoint. The second when everything is taken out, so exactly when each thing of $A$ is in $B$, that is, $A\subseteq B$.
:::

## History notes

**Rings against rings.** John Venn, a teacher of logic at Cambridge, presented his diagrams in July 1880 in the *Philosophical Magazine*. There were circles in books of logic before him, and the best known way of drawing them had its name from Leonhard Euler. Venn found it unfit for "the purposes of a really general Logic". In his own way of drawing, three rings divide the whole into eight regions, and from these eight one can put together $256$ different sets: each region is taken or left out, and $2$ multiplied by itself eight times is $256$.

*Source: Earliest Known Uses of Some of the Words of Mathematics (V), and the biography of John Venn, MacTutor, University of St Andrews.*

**A machine for cricket balls.** Venn also liked to build machines. One of them threw cricket balls. When the Australian team visited Cambridge in 1909, it bowled out one of their best players four times.

*Source: biography of John Venn, MacTutor, University of St Andrews.*
