---
title: Wishes Taken in Any Condition
form: 2
quote: "After you. No, I insist. After all of you."
by: "The lady with the folding chair"
---

Oliver and Alice brought the scraps to the office in a wheelbarrow. In Topolia whoever wants a new list of districts has to apply for it there, and the builder had enough to do with his wheel. A queue stood at the door. At the counter there was nobody. There was a notice: *Wishes are taken in any condition.*

Under it stood two trays. On the first one was written OVERLAPS, OF FINITELY MANY, and on the second UNIONS, OF AS MANY AS YOU LIKE.

Oliver was not at ease. He remembered the shopkeeper and her finger, and how she had found one gap after another in his list. A box of tiles at least had to obey two demands. This heap obeyed none, and he was sure that a list made of rubbish would be rubbish. How can one build a town from pieces that nobody has checked?

## Blue paper, yellow paper

They began with the longest scraps, two sorts of strips cut from clear paper. The blue ones stood upright and never ended, neither above nor below. The yellow ones lay across and never ended to the left or to the right. Along their sides they had no edge. Together this is no box of tiles. Hold a blue strip over a yellow one. Their overlap is a rectangle, and no strip fits into a rectangle.

But the rectangle came by itself. Alice held the two strips against the wall, and where they crossed, the paper was green. Nobody had to wish for green. And a rectangle is what we need: all of them together are a good box for the wall, as good as the square tiles of the builder. What was missing were only the overlaps, and for these there was the first tray.

![Figure 1. A blue strip and a yellow strip on the wall. No strip lies in the overlap, but the overlap itself is a tile. The dashed sides do not belong to the strips.](figs/01-en.svg)

So this is the whole art of the office. **First take all overlaps of finitely many pieces, then all unions of these.** The heap with which one begins may be any family of sets. It is called a **subbasis** of the topology that comes out, and it is often written $\mathcal S$.

Why does something good come out each time? Look at what lies in the first tray. If two sets in it overlap, one of them made from five pieces and the other from three, the overlap is made from these eight pieces, and so it is in the tray already. That is more than the second demand on a box of tiles asked for. And the first demand, that each point lies on some tile? For this the office has a custom: the overlap of *no* piece is the whole space. This is less mad than it sounds. Each piece says who has to go, namely all who do not live in it. If there is no piece, nobody has to go. So the first tray always holds a good box, and the second tray makes a town of it.

After that one is done. One might fear that one has to carry the unions back to the first tray, and so on to and fro all night. But a good box gives a topology at once, and in a topology no overlap of two districts is missing.

::: {.verse}
**The Notice at the Counter**

| Bring in your wish, however small,
|     However torn or strange.
| We take them one, we take them all,
|     And give you back no change.
|
| What two have shared goes in tray one,
|     Tray two will pile it high,
| And when the piling has been done
|     You have a town. Goodbye.
:::

## Three wishes

Oliver took a clean form and tried the office with something small. For the houses A, B, C and D he wished for the districts $\{A,B\}$, $\{B,C\}$ and $\{C,D\}$, and he did not correct anything.

| Step | What is new |
|---|---|
| the wishes | $\{A,B\}$, $\{B,C\}$, $\{C,D\}$ |
| the overlap of no wish | $\{A,B,C,D\}$ |
| overlaps of two and of three wishes | $\{B\}$, $\{C\}$, $\varnothing$ |
| unions | $\{A,B,C\}$, $\{B,C,D\}$ |

![Figure 2. The three wishes, and the nine districts that come out of the two trays.](figs/02-en.svg)

Three wishes, nine districts. Did he get too much? He could have had more. The list of all $16$ sets contains his wishes as well. But any list that obeys the laws and contains the three wishes must contain their overlaps by the third law, and then the unions by the second. So each such list has these nine, and the office adds only what the laws force it to add. **The topology made from a heap is the coarsest one in which all pieces of the heap are open.** It is the smallest town that fulfils the wishes.

This changes how one builds spaces. Nobody has to guess a finished list any more. One says which few sets one would like to be open, and leaves the rest to the trays.

But the trays do not guess what one meant. Alice put only the blue strips in. A town came out, with all its laws in order. Yet two points of the wall, one straight above the other, lie on the same blue strips, and so in the same districts. No sentence about districts can tell them apart, just as with the ten houses round Henry's. The office promises a town, but it does not promise a useful one.

## Enough to look at the strips

It also saves work afterwards. To see whether a walk arrives, one had to ask each district round the goal. Now one asks only the pieces of the heap.

Take a walk on the wall, and let the wall go on as far as the strips do. Step $n$ is $\frac1n$ to the right of the middle, and $\frac1n$ above it or below it in turns. Does it converge to the middle? The blue strip that reaches $\frac14$ to each side has the walk inside from step $5$ on. The yellow strip that reaches $\frac16$ up and down has it from step $7$ on. So the rectangle has it from step $7$ on, the later one of the two. With each other pair of strips it goes in the same way, and each district round the middle has such a rectangle inside.

![Figure 3. The walk is in the blue strip from step 5 on and in the yellow one from step 7 on, so from step 7 on it is in both.](figs/03-en.svg)

Here one sees why the first tray takes only finitely many pieces. Among finitely many steps there is a latest one. If one were allowed to overlap all blue strips round the middle, only the upright line through the middle would be left, and the walk never stands on it.

So **a walk converges to a point exactly when it stays, from some step on, in each piece of the heap that contains the point.** On the wall this means: look at right and left alone, then at up and down alone. If both arrive, the walk arrives. A ship's officer does it like this. He writes down one row of numbers for east and west and another one for north and south, and when both rows settle, so has the ship.

## The queue

By now the queue had moved, and Oliver noticed that it was a heap of wishes too. In a queue there is nothing to measure. One knows only of any two people who is in front of the other. But this gives pieces: "all who stand after her" and "all who stand before him", for each person in the queue. The office takes them, and what comes out is called the **order topology**.

The overlap of "after $a$" and "before $b$" is what lies between $a$ and $b$. If the people are the numbers of the road, these are the pieces without ends, and the order topology is the usual one. So for the districts of the road, of all things, one needs no length. It is enough to know who stands before whom.

If the queue is $1,2,3$ and so on, something else happens. Between $4$ and $6$ there is only $5$. So $\{5\}$ is a district, and in the same way each person is one. Number $1$ too, because she is all that stands before $2$. This queue is discrete.

## The lady who comes last

Behind this whole queue stood a lady with a folding chair. She came after $1$, after $2$ and after each other number. "I always come last," she said. "I like to have people around me." Oliver wished to be polite and asked who was standing directly before her. She looked along the queue. It could not be the thousandth, for after the thousandth came the next. It could be nobody at all.

What is a district round the lady? No piece "before $b$" contains her, for she stands before nobody. The pieces "after $n$" do. The smallest of finitely many such pieces is again one of them. So each district round her contains everybody from some number on. She is the only one in the queue who does not make a district alone. And the walk $1,2,3$ and so on, which arrives nowhere if she stays at home, now converges to the lady. She had brought the chair for that.

![Figure 4. The queue with the lady at its end. Number 5 is a district alone. Each district round the lady contains almost the whole queue.](figs/04-en.svg)

| Queue | Who is a district alone | Where $1,2,3$ and so on arrives |
|---|---|---|
| $1,2,3$ and so on | everybody | nowhere |
| $1,2,3$ and so on, then the lady | all but the lady | at the lady |
| the same, and a gentleman after the lady | all but the lady | at the lady |
| $\ldots,-2,-1,0,1,2,\ldots$ | everybody | nowhere |
| all numbers of the road | nobody | nowhere |

::: {.verse}
**The Lady's Reply**

| I never hurry, never run,
|     I come when all have come.
| Who stands right next to me? Not one.
|     Who stands before me? Some.
|
| Try counting backwards from my place:
|     You can't begin at all,
| For after each whom you can face
|     Come more, some short, some tall.
:::

One more queue, for those who like long ones. The lady can be reached by a walk. Is there a queue whose last man cannot be reached, though each district round him holds almost everybody? Mathematicians know one. It has so many people that no register holds them all, and yet before each single one there stand only as many as fit into a register. Let a walk go through this queue, and for each step make a register of the one on whom it stands and of all before him. That is a first register, a second, a third and so on, and they can be copied into one: the first line of the first, then the second line of the first and the first of the second, then the three lines that come next in this way, and so on. No line is left out. But one register does not hold the whole queue. So somebody stands behind all steps of the walk, and "all who stand after him" is a district round the last man without a single step.

## A dictionary with a page for each number

The strangest thing in the wheelbarrow was a square sheet. Somebody had put its points in a queue as a dictionary puts its words. The place from left to right is the first letter, and the height is the second. So first comes the whole upright line on the left, from bottom to top. The others follow from left to right, and each of them is a page. The pages are the numbers from $0$ to $1$, and so no page is the next one after another. Between any two there are more.

It is the same square as in Margaret's summer house, now with its edge. Is it the same space? Let a walk go along the lower edge from the right-hand corner to the middle. Step $n$ is on the page $\frac12+\frac1n$, at height $0$, and the walk begins with $n=2$. With round tiles it arrives in the middle of the lower edge.

Now read the same walk in the dictionary. Its steps come after everything on the page $\frac12$, and what comes last on this page is its top. Take a district round this top. It must contain a piece of the queue that begins before the top and ends after it. But on the page $\frac12$ nothing comes after the top. So the piece ends only on a later page, for example halfway up the page $\frac34$. Then all pages between $\frac12$ and $\frac34$ lie in it, each from bottom to top, and the walk is in it from step $4$ on. Another piece may end sooner, but there are always whole pages in between, and in the end the walk is on them. So it arrives at the *top* of the page.

It does not arrive at the bottom. This point has a district without a single step of the walk: the piece that begins halfway up the page $\frac14$ and ends halfway up the page $\frac12$.

![Figure 5. The square as a dictionary. Left: what stands between p and q. Right: the walk along the lower edge, and a district round the top of the middle page. The walk is in it from step 4 on.](figs/05-en.svg)

This space has no register of tiles. On each page, the piece between its bottom and its top is a district. These districts share no points, and each needs a tile of its own. But there are as many pages as numbers from $0$ to $1$, and no register holds these.

## The road so far

![Figure 6. From the wheelbarrow to the dictionary.](figs/06-en.svg)

So Oliver had been wrong about the rubbish. The trays keep the laws, whatever one puts in. Oliver filled in the last lines of the form for the builder. One question was left, in small print: *Was anything measured?* He wanted to write no, and he felt in his pocket for a pencil. The hand came out again rather slowly, and not with a pencil. What had Oliver been carrying in his pocket the whole week?

## The mathematical secret

> **Subbasis:** let $\mathcal S$ be any family of subsets of $X$. The overlaps $S_1\cap\dots\cap S_k$ of finitely many members, with $X$ for $k=0$, are a basis. The unions of these overlaps are the topology generated by $\mathcal S$.
>
> **Coarsest:** this topology is contained in each topology on $X$ that contains $\mathcal S$.
>
> **Convergence:** $x_n\to x$ holds in it exactly when for each $S\in\mathcal S$ with $x\in S$ there is an $n_0$ with $x_n\in S$ for all $n\geq n_0$.
>
> **Order topology:** let $X$ have a total order and at least two points. The sets $\{x:x>a\}$ and $\{x:x<b\}$ with $a,b\in X$ are a subbasis of the order topology. On $\mathbb R$ it is the usual topology, on $\mathbb Z$ the discrete one.
>
> **The ordered square:** $[0,1]^2$ with $(s,t)<(s',t')$ if $s<s'$, or $s=s'$ and $t<t'$. In its order topology $\left(\frac12+\frac1n,0\right)\to\left(\frac12,1\right)$ for $n=2,3,\dots$, and it has no countable basis.

A total order says of any two different points which one comes first. $\mathbb Z$ is the set of the whole numbers, also the negative ones. The pair $(s,t)$ is the point on page $s$ at height $t$, and $[0,1]^2$ is the square of all these pairs.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Subbasis | Two trays: overlaps, then unions | To make a topology from any wishes |
| Coarsest topology | Three wishes, nine districts | To add only what the laws force |
| Test with pieces | Blue from step 5, yellow from step 7 | To see arrival without all districts |
| Order topology | "After her" and "before him" | To have districts without a ruler |
| A last one after all | A lady with a folding chair | To give a goal to $1,2,3$ and so on |
| Ordered square | A dictionary with a page for each number | To see that the same points can behave in another way |

## Think about it

1. For the houses A, B and C somebody wishes only for $\{A\}$ and $\{B\}$. Which list comes out of the trays?
2. On the road, take only the pieces "all after $a$", one for each number $a$, and no pieces "before $b$". Which districts come out?
3. Now take the pieces "$a$ and all after it" and "$b$ and all before it", for all numbers $a$ and $b$. Which topology is this?

::: {.answers}
**Answers.** 1. The overlaps are $\{A\}$, $\{B\}$, $\varnothing$ and the whole town. The unions add $\{A,B\}$. So there are five districts, and C has only the whole town. 2. The overlap of finitely many such pieces is the one that begins last. A union of such pieces is again "all after some number", or it is the whole road. So the districts are $\varnothing$, the whole road and the pieces themselves. 3. The discrete one. The overlap of "$a$ and all after it" with "$a$ and all before it" is $\{a\}$, so each number is a district alone.
:::

## History notes

**A hundred years too soon.** The numbers that come after all of $1,2,3$ and so on were Georg Cantor's idea. In the 1880s he made a system of them, and he did not find the approval that he had hoped for. In 1885 Gösta Mittag-Leffler persuaded him to withdraw a paper from his journal, because it came "about one hundred years too soon". Cantor joked that he would then have to wait until the year 1984. In 1897 he published his theory of well-ordered sets and their numbers after all. The lady with the folding chair stands in the first place that comes after all the others, and nobody had to wait for 1984 to meet her.

*Source: J. J. O'Connor and E. F. Robertson, "Georg Cantor", MacTutor.*
