---
title: The Box That Forgets the Order
form: 2
quote: "I have been missing since Monday morning. I was told so by a list."
by: "A silver spoon, from inside its box"
---

The house was moving out. All its windows were open, boxes stood in the grass, and on the roof sat a suitcase that the house meant to carry itself. In other countries the people go and the house stays. In the Kingdom of Why the house goes too. A van takes the boxes on Saturday evening, and the empty house gets up and walks behind it. So everything must be packed by Friday evening, because no house likes to walk with its kitchen rattling.

The packing was done by Quonna. She had a pencil behind each ear and a contract as long as a bath towel, and she read it aloud to everybody who came in at the door. Alice, Oliver and Professor Abel had got as far as the kitchen when she reached the end of clause 1. Oliver was given a sheet of paper. He was to write down what was in the kitchen box.

He wrote six lines: kettle, spoon, string, duck, candle, spoon. (The duck was made of wood and had no opinion about the move. The spoon was the last one in the house. It had been kept back for the tea, and all the others were in the grass already.) Then, to be on the safe side, he counted what was in the box, and there were five things.

"Somebody has taken a spoon," said Oliver.

He looked for it in the oven, in the flour and, with an apology, under the professor. He looked until the tea was cold. How many spoons had the kitchen lost?

![Figure 1. The list of Oliver has six lines. The box has five things.](figs/01-en.svg)

## The one question

It had lost none. Oliver had written down the spoon, had been called away to hold a door, and had come back and written down the spoon. A pencil can do that. It does not make a second spoon.

Alice left the list where it was and went to the box. Beside it stood Quonna, and she tapped on clause 1: "Of a box one may ask only one thing: is this in it?"

| What one asks | What the box answers |
|---|---|
| Is the spoon in it? | Yes |
| Is the duck in it? | Yes |
| Is the teapot in it? | No |
| Which thing came first? | Nothing. That is not its question |
| How many times is the spoon in it? | Nothing. The spoon is in it, and that is all |

![Figure 2. Each thing gets one answer, yes or no. The box answers no other question.](figs/02-en.svg)

In mathematics such a box is called a **set**. It need not be made of cardboard. Only the answers count: for each thing there is a yes or a no. The things with a yes are its **elements**. Alice called the kitchen box $A$ and wrote it with its things between two curly brackets, which are the walls of the box:

$$A=\{\text{kettle},\ \text{spoon},\ \text{string},\ \text{duck},\ \text{candle}\}$$

For "the spoon is an element of $A$" one writes $\text{spoon}\in A$, and for "the teapot is not an element of $A$" one writes $\text{teapot}\notin A$.

So a list and a box are two different things. A list has a first line and a last line, and it can say the same thing twice. The box knows nothing of this. Alice wrote a list of her own, with five lines. Professor Abel wrote a third one, in the order of the alphabet, because he likes to find his duck quickly. When do two lists describe the same box? Exactly when each thing on the one is also on the other, and the other way round. All three lists passed this test. Oliver's sixth line was true, but nobody needed it.

![Figure 3. Three lists and one box. The order and the second spoon make no difference.](figs/03-en.svg)

The number of elements of $A$ is written $|A|$. Here $|A|=5$, because one counts the things and not the lines. This sounds like good advice for people who are called away to hold doors, but it catches others too. How many elements has $\{2,\ \tfrac42,\ 1+1,\ 5\}$? Two. The first three lines are three names of one number.

::: {.verse}
**The Box Is Questioned**

| You ask me which of them came first.
|     I could not tell you, dear.
| You ask me which was packed the worst.
|     I only say: it's here.
|
| You ask me if the spoon came twice.
|     It's here, that's all I know.
| You offer me a handsome price.
|     It's here. I told you so.
|
| You ask me for the teapot then.
|     It is not here, I say.
| You ask me all of it again
|     And get the same today.
:::

## Boxes without a full list

In the corridor stood four boxes that had no list, only a letter on the lid. Nobody could have written a list for them, for the things in them do not come to an end.

| Letter | What is in the box | One thing that is in | One thing that is not |
|---|---|---|---|
| $\mathbb N$ | The natural numbers $0,1,2,3,\ldots$ | $7$ | $-1$ |
| $\mathbb Z$ | The integers: these numbers, and $-1,-2,-3,\ldots$ | $-1$ | $\tfrac12$ |
| $\mathbb Q$ | All fractions of integers, without a $0$ below the line | $\tfrac12$ | $\sqrt2$ |
| $\mathbb R$ | The real numbers: all points of the number line, an endless ruler without gaps | $\sqrt2$ | The duck |

(That $\sqrt2$ is not a fraction was shown in Chapter 3.)

The three dots mean "go on in the same way", and they are only as good as the reader's idea of the same way. After $2,4,\ldots$ one reader writes $6$ and another one writes $8$. There is a better way to describe a large box. One writes down the question by which its things are chosen.

## A question that picks things out

Quonna wanted to know which things in the kitchen box would roll about in the van. So Alice put all five on the table, and Oliver lifted one side of the table a little. The candle rolled down, the ball of string rolled down, and the other three stayed where they were. The two that rolled got a box of their own:

$$\{x\in A\mid x\text{ rolls}\}=\{\text{string},\ \text{candle}\}$$

This is read: "the set of all $x$ in $A$ such that $x$ rolls". Before the upright line stands the box from which one takes. Behind it stands the question. A thing gets into the new box exactly when it was in the old box *and* the answer is yes. The letter $x$ is only a finger that points at one thing after the other. With a $y$ in its place one gets the same box.

![Figure 4. The question picks from the box that is there. Two things roll, three stay.](figs/04-en.svg)

"Why don't we just write: everything that rolls?" asked Oliver. It would have saved half a line. Quonna turned to clause 4 and read: "A new box is filled only from a box that is there already." Otherwise, she said, she would have to pack every cartwheel in the kingdom.

This sounded fussy. But the first box really does matter, and with numbers one can see it. Ask a number whether its square is less than $5$:

$$
\begin{gathered}
\{x\in\mathbb N\mid x^2<5\}=\{0,1,2\}\\
\{x\in\mathbb Z\mid x^2<5\}=\{-2,-1,0,1,2\}
\end{gathered}
$$

The question is the same, and the boxes are not. ($3$ is not in either of them, because $9$ is not less than $5$.) If one asks the real numbers, then $1.5$ gets in too, and $2.2$, and everything else between $-\sqrt5$ and $\sqrt5$. No list is possible.

![Figure 5. One question in three boxes. What comes out depends on the box in which one asks.](figs/05-en.svg)

There is a second form with an upright line, and it is built the other way round. In $\{2k\mid k\in\mathbb Z\}$ the box stands *behind* the line, and in front stands what one makes from each thing in it. This is read: *the set of all $2k$, where $k$ goes through the integers*. From $-1,0,1,2$ one gets $-2,0,2,4$, and in the end all the even numbers.

Pieces of the number line are needed so often that they have a short name, **intervals**. A square bracket takes the end in, and a round one leaves it out.

| Interval | A number $x$ is in it exactly when | Is $1$ in? Is $3$ in? |
|---|---|---|
| $[1,3]$ | $1\le x\le3$ | yes, yes |
| $(1,3)$ | $1<x<3$ | no, no |
| $[1,3)$ | $1\le x<3$ | yes, no |
| $[1,\infty)$ | $1\le x$ | yes, yes |

The sign $\infty$ is not a number and only says that there is no end on this side. So it always gets a round bracket.

![Figure 6. A full dot is in, an empty dot is out.](figs/06-en.svg)

## The box with nothing in it

At the bottom of the cupboard Oliver found a flat grey box. Its list was a blank sheet. He wanted to put it with the rubbish, but Alice asked it for the spoon, and it answered. She asked it for the duck. It answered each question, and each time the answer was no. That is all that one may ask of a box. So it is a set, the **empty set**, and its sign is $\varnothing$. One can also get it by a question to which nobody says yes: $\{x\in\mathbb N\mid x+1=0\}=\varnothing$.

So that it would not get lost, Oliver put it into a large box, all by itself, and wrote EMPTY on the lid. Here he made his second mistake of the day. In the large box there is now one thing, and this thing is a box:

$$|\varnothing|=0,\qquad|\{\varnothing\}|=1$$

A box is a thing too, so it can be an element. The set $\{1,\{1,2\}\}$ has two elements: the number $1$, and the box $\{1,2\}$. The number $2$ is not one of them. It is in the small box, and one meets it only if one opens that.

![Figure 7. An empty box, a box with an empty box in it, and a box with a number and a box.](figs/07-en.svg)

## The road so far

![Figure 8. What the five ideas of this tale rest on. All of them rest on the one question.](figs/08-en.svg)

::: {.verse}
**What Was Packed on Monday**

| A list may jump, a list may stray
|     And name the spoon once more.
| The box has five things anyway,
|     As many as before.
|
| A question, put to everything,
|     Can fill a box anew:
| The candle and the ball of string
|     Were all that it let through.
|
| And here's a box that's flat and grey.
|     You find no thing in there.
| But put it in a box, and say:
|     Is that box just as bare?
:::

Quonna rubbed out the word EMPTY and wrote $1$. Then she knocked on a chest beside the door, and the chest rattled. It sounded like something small. It was not on the list of the chest, and yet it was in there. Can a thing be in a box and not in the box?

## The mathematical secret

The arrow with two points, $\iff$, says "exactly when".

> **Sets and their elements**
>
> A **set** $A$ is fixed by its elements: for each object $x$ either $x\in A$ or $x\notin A$. In $\{a,b,c\}$ the order and repeated entries do not count. The number of elements of a finite set is $|A|$.
>
> If $A$ is a set and $P(x)$ is a statement about $x$, then for each thing $a$
>
> $$a\in\{x\in A\mid P(x)\}\iff a\in A\text{ and }P(a)$$
>
> The **empty set** $\varnothing$ has no elements. The set $\{\varnothing\}$ has one.

$P(x)$ is a sentence with a hole in it, as in Chapter 2: it becomes true or false when a thing is put in for $x$. In the kitchen $P(x)$ was "$x$ rolls", and $P(\text{candle})$ was true. The line with the arrow can be used in both directions. If a thing is in the new box, one knows two things about it. And if one wants to show that a thing is in the new box, one has two things to check: that it was in the old one, and that the answer is yes.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $x\in A$ | The box says yes | The one question about a set |
| $\{a,b,c\}$ | A list, but without order and without twice | Small sets |
| $\{x\in A\mid P(x)\}$ | The table that Oliver lifted | Sets that are too large for a list |
| $[a,b)$ | A full dot and an empty dot | Pieces of the number line |
| $\varnothing$ and $\{\varnothing\}$ | A flat grey box, and a box with it inside | To remember that a box in a box is one thing |

## Think about it

1. How many elements has the set $\{3,\ 1+2,\ \tfrac62,\ \{3\}\}$?
2. Write $\{x\in\mathbb Z\mid x^2<10\}$ as a list. What changes if one asks in $\mathbb N$?
3. One person packs the numbers $0,2,4,6,8$. Another person packs all last digits that an even natural number can have. Have they packed the same set?

::: {.answers}
**Answers.** 1. Two. $3$, $1+2$ and $\tfrac62$ are one number. The box $\{3\}$ is another thing. 2. $\{-3,-2,-1,0,1,2,3\}$, because $3^2=9$ is less than $10$ and $4^2=16$ is not. In $\mathbb N$ only $0,1,2,3$ are left. 3. Yes. Each last digit of an even number is one of the five, and each of the five occurs, for example in the number itself. How the set was described makes no difference.
:::

## History notes

**One sentence of 1895.** Georg Cantor began his last large work on sets by saying what a set is. In the English translation of 1915 it is "any collection into a whole" of "definite and separate objects of our intuition or our thought". The translator called it an aggregate. Cantor's own word was *Menge*, which is also an everyday German word for a heap or a crowd. In the next line he calls the objects the elements, and writes the set with curly brackets. "Definite" is the yes or no of the box, and "separate" is the reason why a spoon is not in it twice.

*Source: Georg Cantor, Contributions to the Founding of the Theory of Transfinite Numbers, translated by P. E. B. Jourdain, 1915, first page of the first article.*

**A letter for "is".** The sign for "is an element of" comes from Giuseppe Peano. He used it in 1889, in a small book on arithmetic that he wrote in Latin. It was a Greek epsilon, the first letter of a Greek word for "is", and Peano said that it stood for the Latin *est*. The crossed sign $\notin$ is younger. It was apparently first printed in 1939, in a book that has the name Nicolas Bourbaki on it.

*Source: Earliest Uses of Symbols of Set Theory and Logic, and The beginnings of set theory, MacTutor, University of St Andrews.*
