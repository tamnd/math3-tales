---
title: The Machine That Gave Buttons
form: 2
quote: "Complaints may be put into the funnel. You will receive a button."
by: "The machine at the door"
---

The machine at the door took Oliver's hat and gave him a button. It did so with great dignity, and it did not say thank you. Oliver, who had only wanted to look round Weyla's shed, held out his umbrella to see whether there had been a mistake. He got a second button, which was exactly like the first.

The shed stood at the end of the garden. Weyla kept there all the machines that she had ever built and never found a use for. Each of them had a funnel for things to go in and a drawer for things to come out, so each of them was a map, a rule that gives one answer for each thing. Alice had come with a worry. A map is **continuous**, so tale 2.1 had told her, if each open set in the target has an open **inverse image**: paint an open piece where the map arrives, and the points that arrive there must be open too. That is a good test, but it asks for all the open sets there are. A town full of maps would keep her at it until she was a great-grandmother.

Weyla looked at the shelves and at the many machines. Then she said the longest sentence of that week. "One only tests the bricks."

## Two machines that nobody need test

The machine at the door gives the same button for everything. Paint an open set where things come out. If the button is in the paint, then the whole world leads there. If it is not, nothing does. The inverse image is everything or nothing, and both are on every list of open sets. So a map with only one value, a **constant map**, is continuous, whatever the world looks like on either side.

The second machine was the pride of the shed. One put a glove in, it hummed for a quarter of an hour, and out came the glove. It is called the **identity**. What arrives in the paint is what was in the paint before, so an open set has itself as its inverse image.

Two bricks do not make a town. The other bricks stood on the shelves: machines that add a fixed number, that double, that square. Each of them has to be tested once, and then never again.

![Figure 1. The two bricks. The constant machine answers with everything or nothing, the identity with the painted set itself.](figs/01-en.svg)

::: {.verse}
**What the First Machine Said**

| Give me your hat and I'll give you a button.
| Give me a clock or a cold leg of mutton,
| Give me a whale, or a wish, or a drum:
| Out of the drawer the same button will come.
|
| Nothing I do ever jumps or goes wrong.
| I have one answer, it isn't too long.
| You'd like your hat back? I cannot say how:
| Whatever you gave me is one button now.
:::

## One behind the other

On the next shelf stood a machine that doubles each number, $f(x)=2x$, and one that adds three, $g(x)=x+3$. Alice put the funnel of the second under the drawer of the first. Now $3$ became $6$ and $6$ became $9$. The new machine is called $g\circ f$, "first $f$, then $g$", and one reads it from the right, because the number meets $f$ first. The order counts: with the machines the other way round, $3$ comes out as $12$.

Each of the two is continuous, and one test settles it, because the open intervals are enough. If the answers of "add three" fill an open interval, the numbers that went in fill the same interval three steps further to the left. If the answers of "double" fill an open interval, the numbers that went in fill one that is half as long. Both times the inverse image is an open interval. But does the pair need a test of its own? Alice painted the numbers between $7$ and $11$ and asked back through the pipe. The last machine must answer first.

![Figure 2. The number runs from the top to the bottom, the question runs from the bottom to the top. Dashed edges do not belong to the intervals.](figs/02-en.svg)

Which numbers does $g$ send there? Those between $4$ and $8$. And which numbers does $f$ send to those? The ones between $2$ and $4$. The first answer is an open set because $g$ is continuous, and this open set is then a proper question for $f$. So for any two maps and any open set $W$ at the far end:

$$(g\circ f)^{-1}(W)=f^{-1}\bigl(g^{-1}(W)\bigr).$$

One open set hands the question to the next. A row of continuous machines is continuous, however long it is, and nobody need test the row.

It does not work the other way round. Put the second postman of the last tale, who vanishes at 2 o'clock, in front of the machine at the door. He tears, but the machine gives one button for his whole afternoon, so the row is continuous. A good row does not prove that each machine in it is good.

## Half a postman

A machine can also be given less to do. If only a part $A$ of the space $X$ may go in, then $A$ needs a list of its own open sets, and it takes them from $X$: for each open set $U$ of $X$, the piece $U\cap A$ that lies in $A$. (The sign $\cap$ means what two sets share.) A continuous map stays continuous on a part, because its inverse images are only cut off in the same way.

This list has a surprise in it. Cut the afternoon of the second postman at 2 o'clock, and let $B$ be the part from 2 to 4, with both ends. The moments from 2 to half past two, *with* 2 itself, were not open in the whole afternoon, because there was no room before. In $B$ they are open. Nothing before 2 belongs to $B$, so nothing is missing.

![Figure 3. The same piece of time is not open in the whole afternoon, and open in the part B. A solid edge belongs to the set, a dashed edge does not.](figs/03-en.svg)

| Which moments may go in | Second postman |
|---|---|
| from noon to 2 o'clock, without 2 | continuous: he walks |
| from 2 to 4 o'clock, with 2 | continuous: he walks |
| the whole afternoon | torn at 2 o'clock |

Both halves are faultless, and the whole is torn. "Open" and "continuous" always want to be asked: in which space? And now Alice had a new worry. If good halves can make a bad whole, when may one put halves together at all?

## The bridge that missed itself

Behind the shed a brook runs through the garden, four metres wide by Oliver's tape, and Weyla had ordered a bridge. Two carpenters built it, one from each bank. Each half was a fine piece of work. When they met in the middle, the right half was 54 centimetres higher than the left one, and the carpenters looked at each other across the step, and each waited for the other to say something.

![Figure 4. Above the middle the two halves give two heights. After the repair they give one.](figs/04-en.svg)

Let $x$ be the place over the brook. The left half has the height $f(x)=1+\frac x2$ metres, for $x$ from $0$ to $2$. The right half was meant to have the height $g(x)=3-\frac x2$, for $x$ from $2$ to $4$. At the middle, $f(2)=2$ and $g(2)=2$. As it was built, the right half gave $2.54$, and so the place $2$ had two heights. A map gives one answer for each point, so this bridge was not even a map.

The carpenters sawed for an afternoon, and then the halves agreed at the only place that they share. Is the whole continuous now? For this question closed sets are more handy than open ones. A set is closed if the rest is open, and a map is continuous if each closed set has a closed inverse image. Alice chose the heights from $1.5$ to $1.8$, with both ends. On the left half these are the places from $1$ to $1.6$, on the right half the places from $2.4$ to $3$. The whole bridge has both pieces together, and two closed sets together are closed. In general, if $h$ is the whole map and $F$ is closed (the sign $\cup$ puts two sets together):

$$h^{-1}(F)=f^{-1}(F)\cup g^{-1}(F).$$

There is a trap in it, and the second postman falls into it. Cut his afternoon into the part before 2 o'clock, without 2, and the part from 2 on. Ask when he is somewhere from the gate to house 2, both included. The answer is the whole first part. In that part alone the answer is a closed set, because nothing is left over. In the whole afternoon it is not closed, because the rest begins with 2 o'clock itself and has no room before it. So what is closed in a part need not be closed in the whole. It is, if the part itself is closed, and the two halves of the bridge are: each of them has its end at $2$.

This is the **pasting lemma**: if two closed parts cover the space, and a continuous map on each of them, and the two maps agree wherever the parts overlap, then together they are one continuous map.

## A bridge of dust

"Then I shall make it out of small pieces," said Oliver, "and none of them will be too heavy for me."

With three closed pieces it works, and with three hundred. Oliver went further. He wanted planks as thin as a point, one for each place over the brook. A single point is a closed set. A map on a single point cannot tear, there is nobody to be torn from. No two planks overlap, so there is nothing to agree about. Each condition is fulfilled, and one may put each plank at any height one likes. What Oliver had built was a cloud of dust. Every rule there is, even the wildest, can be built from such planks, and nobody would call the result a bridge.

![Figure 5. On the left infinitely many closed pieces, each one a point. On the right open pieces that overlap and agree there.](figs/05-en.svg)

The reason is in the list. Finitely many closed sets together are closed, but infinitely many may not be. For open sets there is no such limit, any number of them together are open. So with open pieces one may use as many as one likes, if they agree where they overlap. Around each point there is a piece that contains the point *and some room*, and in this room the map is one that has been tested.

| The pieces | Do they make a continuous whole, if they agree? |
|---|---|
| two closed pieces, or finitely many | yes |
| open pieces, any number | yes |
| infinitely many closed pieces | not always: the bridge of dust |
| a piece without its end, and one with it | not always: the second postman |

## Two rays are enough

It began to rain, and everybody looked at the roof. It has two slopes. Over each place the left slope would have the height $f(x)$ and the right slope $g(x)$, if both went on for ever, and the roof is always the lower of the two. Is that continuous? One need not cut it at the ridge.

For a map $m$ whose answers are numbers there is a smaller test. An open interval from $a$ to $b$ is what two endless **rays** share: all numbers above $a$, and all numbers below $b$. An inverse image respects what sets share, so it is enough to ask where $m$ is above $a$ and where it is below $b$. A **basis** is a stock of open sets from which all others are put together, as the open intervals are for the line. The rays are a still smaller stock: first one takes what a few of them share, and that gives the basis. Such a stock is called a **subbasis**.

Now ask the roof. The lower of two numbers is above $1.5$ if *both* are, and below $1.5$ if *one* of them is.

![Figure 6. The roof is the lower of two slopes. It is above 1.5 where both are, and below 1.5 where at least one is.](figs/06-en.svg)

Both sets are open, for what two open sets share is open and so are two open sets together. The same holds for each other height, and for any two continuous functions, on any space. No drawing is needed, and it makes no difference that nobody could say where the ridge runs. Then Alice noticed that she had seen this roof before. It was the bridge.

## The road so far

![Figure 7. How to get a large continuous map from small ones.](figs/07-en.svg)

The carpenters sang while they put away their tools, because they were paid by the bridge and not by the hour.

::: {.verse}
**The Carpenters' Song**

| Put good machines in one long row,
|     The row is good as well.
| You ask the last one first, and go
|     Back up to where things fell.
|
| A bridge in halves will bear your feet
|     If neither lacks its end,
| And at the place where both halves meet
|     They have one height, my friend.
|
| But make it out of specks of wood,
|     Each speck a plank, and fall!
| With every single plank still good,
|     There is no bridge at all.
:::

Oliver was still at the door. He wanted his hat. He offered the button, first politely and then with force, but the machine had no drawer for that direction, and who could blame it? A hat, an umbrella and one boot had all become the same button. The other machine would have given the hat back without a word. So there are continuous maps that one can undo and others that one cannot. On Weyla's long table the clay cup was waiting beside the ring. Can one go from the cup to the ring, and also back?

## The mathematical secret

> Let $X$, $Y$ and $Z$ be topological spaces.
>
> **The bricks:** each constant map $X\to Y$ and the identity $X\to X$ are continuous.
>
> **Composition:** if $f:X\to Y$ and $g:Y\to Z$ are continuous, so is $g\circ f:X\to Z$, where $(g\circ f)(x)=g(f(x))$.
>
> **Restriction:** the open sets of a part $A\subseteq X$ are the sets $U\cap A$ with $U$ open in $X$. A continuous map stays continuous on $A$. One may also make the target smaller, as long as all values stay in it.
>
> **Pasting lemma:** let $X=A\cup B$ with $A$ and $B$ closed, and let $f:A\to Y$ and $g:B\to Y$ be continuous with $f=g$ on $A\cap B$. Then the map $h$ that is $f$ on $A$ and $g$ on $B$ is continuous. The same holds for finitely many closed parts, and for any family of open parts.
>
> **Subbasis test:** $f:X\to Y$ is continuous exactly when $f^{-1}(S)$ is open for each set $S$ of a subbasis of $Y$. For $Y=\mathbb R$ it is enough that the sets $\{f>a\}$ and $\{f<b\}$ are open for all numbers $a$ and $b$.

How to read the signs: $A\cup B$ is all that lies in $A$ or in $B$ or in both, and $A\cap B$ is what lies in both. The set $\{f>a\}$ contains the points $x$ of $X$ with $f(x)>a$. The line of all numbers with its usual open sets is $\mathbb R$. For the larger and the lower of two functions one writes $\max(f,g)$ and $\min(f,g)$. If $f$ and $g$ are continuous, these two sets are open:

$$\begin{gathered}\{\min(f,g)>a\}=\{f>a\}\cap\{g>a\},\\ \{\min(f,g)<b\}=\{f<b\}\cup\{g<b\}.\end{gathered}$$

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Constant map, identity | A button for a hat, a glove for a glove | Bricks that nobody has to test |
| Composition | The last machine is asked first | Long rows of machines without a new test |
| Restriction | Half an afternoon of the postman | Look at a part, with the open sets of the part |
| Pasting lemma | Two halves of a bridge with one height in the middle | Define a map piece by piece |
| Where pasting fails | The bridge of dust | Remember "closed" and "finitely many" |
| Rays | The roof above and below 1.5 | Test functions with numbers as values |

## Think about it

1. A path has the height $x$ for $x\le0$ and $x^2$ for $x\ge0$. Is it continuous? What changes if the second piece is $x^2+1$?
2. In the doll's house of tale 2.1 the open sets are $\varnothing$, $\{a\}$, $\{a,b\}$ and $\{a,b,c\}$. Which sets are open in the part $\{b,c\}$? Is each of them open in the house?
3. For the *higher* of the two slopes, $\max(f,g)$: where is it above $a$, and where is it below $b$? Is it continuous?

::: {.answers}
**Answers.** 1. Yes. Both pieces are closed sets, each formula is continuous, and at the only common place $0$ both give $0$. With $x^2+1$ the place $0$ gets the two heights $0$ and $1$, so it is not a map. Whether one keeps the height $0$ there or the height $1$, the path has a step. 2. Cut each open set down to $\{b,c\}$: this gives $\varnothing$, $\{b\}$ and $\{b,c\}$. In the house neither $\{b\}$ nor $\{b,c\}$ is open. 3. It is above $a$ where at least one of the two is, and below $b$ where both are. The first is two open sets together, the second is what two open sets share. Both are open, so it is continuous.
:::

## History notes

**Fifty-four centimetres.** At Laufenburg, on the Rhine, Germany and Switzerland built a bridge towards each other. Switzerland measures its heights from the level of the Mediterranean, Germany from the level of the North Sea, and between the two there is a difference of 27 centimetres. This was known, and it was to be corrected. But the Swiss side was lowered by 27 centimetres, where it should have been raised, and so the halves were 54 centimetres apart. The mistake was found in December 2003, and the bridge opened as planned a year later. Each side had built well. What had gone wrong was the condition of the pasting lemma at the place where they meet: one place, one height.

*Source: SRF, fact check "5 Technik-Fails: Von der Panta Rhei bis zur Hochrheinbrücke".*
