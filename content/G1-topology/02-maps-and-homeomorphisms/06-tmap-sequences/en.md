---
title: The Ant That Arrived
form: 2
quote: "I am nearly there, and I intend to stay that way."
by: "The first ant, at stop eighty"
---

There was one lump of sugar left, and an ant had seen it first. It lay on Weyla's long table, beyond the cup, the ring and the doll's house, and the ant set out for it from exactly one metre away. The professor needed the lump for his tea. But he was a fair man, and he said that he would not take it from an ant who was about to arrive.

So everything now hung on whether she *was* about to arrive, and this could not be said so quickly. For this ant had a principle. In each minute she walked half of what was still left to walk, and then she took a rest.

## Is she coming or not?

Oliver measured with his tape. At the first stop she was $1$ metre from the sugar, at the second $\tfrac12$, at the third $\tfrac14$, at the fourth $\tfrac18$. At the stop with the number $n$ she was $x_n=\tfrac1{2^{n-1}}$ away. A walk of this kind, with a first stop, a second, a third and so on without end, is called a **sequence**. None of its numbers is $0$. "Then she never arrives," said Oliver, and handed the professor the sugar tongs.

Alice laid her hand over the lump. If the ant was not on her way to the sugar, she wanted to know, then to what? Every other place she would either pass and leave behind, or never come near. Oliver had asked at which stop she is there. One could also ask how close to the lump a fence would have to be to keep her out for good.

Weyla took a piece of chalk and drew a dashed ring round the lump, with the radius $0.5$. At the second stop the ant sat exactly on the edge, which does not belong to the inside. From the third stop on she was in, and she never went out again. Then Weyla drew a smaller ring, and a smaller one still.

| Radius of the ring | The ant is inside from stop | Her distance there |
|---|:-:|---|
| $0.5$ | $3$ | $0.25$ |
| $0.1$ | $5$ | $0.0625$ |
| $0.01$ | $8$ | about $0.0078$ |

![Figure 1. The ant's road, and below it the last piece before the sugar, six times as large. A dashed edge does not belong to the ring.](figs/01-en.svg)

Now it can be said what arriving means. Call the place of the sugar $0$. *Whatever open set somebody draws round the sugar, from some stop on the ant is in it and stays in it.* Then one says that the sequence **converges** to the sugar, or that the sugar is its *limit*, and one writes $x_n\to0$. The smaller the set, the longer one may have to wait. But one need not wait for ever, whatever the set.

In everyday life whoever has arrived is there. Here it is otherwise: the ant arrives, and there is no stop at which she sits on the sugar. And in the sentence there is no word of metres. It asks only for open sets, so it can be said in Topolia too, where nobody owns a ruler. That is what the list has to say about walks that never end.

::: {.verse}
**The Ant's Way**

| One half of what is left she goes,
|     Then half of that once more,
| And still there is, before her nose,
|     A little left in store.
|
| But draw a ring around the lump,
|     As narrow as you please:
| Without a hurry or a jump
|     She enters it with ease.
:::

The professor laid down the tongs and drank his tea without sugar.

## Her shadow arrives as well

It had grown dark, and Weyla put a candle on the table. The wall was twice as far from the candle as the ant's road. So each step of the ant was doubled on the wall. The marks on the wall are counted in metres from the left corner. The shadow of the sugar stood at mark $3$, and when the ant was $x$ metres to the left of the sugar, her shadow stood at $f(x)=3-2x$. At the first four stops this makes $1$, $2$, $2\tfrac12$ and $2\tfrac34$.

![Figure 2. The table seen from above. The wall is twice as far from the candle as the road, and so a way on the road is twice as long on the wall.](figs/02-en.svg)

It looks as if the shadow were going to arrive at $3$, at the shadow of the sugar. But how can one be sure? Let somebody mark a piece $V$ of the wall, say all places between $2.9$ and $3.1$. We ask which places on the road have their shadow in it. These are the places less than $0.05$ away from the sugar, on this side and on the other. They form the set $f^{-1}(V)$. It is open, for $f$ is continuous, and the sugar lies in it. So it is one of those sets of which we know something! The ant is in it from the sixth stop on, where she has $\tfrac1{32}=0.03125$ to go. And from the sixth stop on her shadow is in $V$.

![Figure 3. From the wall back to the road, and with the ant to the wall again. The road is drawn at twice the scale of the wall, and so each shadow stands straight above its ant.](figs/03-en.svg)

Of the candle we have used only that $f$ is continuous, and of the ant only that she arrives. So it holds for every space, for every sequence and for every continuous map: **if $x_n\to x$, then $f(x_n)\to f(x)$**. A continuous map keeps limits.

## A witness against the postman

What is this good for? One can turn it round. If a sequence arrives and its image does not arrive where it should, then the map is torn. Do you remember the second postman of tale 2.1? Before two o'clock his house number was the same as the time. At two sharp he vanished at house $2$ and stood at house $4$. Let Alice, in thought, take a look at him at $1$ o'clock, at $1\tfrac12$, at $1\tfrac23$, at $1\tfrac34$, always at $2-\tfrac1n$. These times arrive at $2$. The places, which are the same numbers, arrive at house $2$. But at two o'clock he was at house $4$, and between $3.5$ and $4.5$ she does not see him one single time.

![Figure 4. The looks of Alice at the second postman. The times go to 2, but near the place where he is at 2 o'clock no look has found him.](figs/04-en.svg)

One sequence is therefore enough to convict a map. Oliver at once had a law ready: if no sequence at all convicts a map, then the map is continuous. He tried it on seven maps between things that he could measure with his tape, and it was right each time. Where there is a tape it is always right, and we shall see why. But a list of open sets need not come from a tape.

## Four lists for one road

Meanwhile a second ant had been found. She lay on the sugar and slept, and she had been lying there since the afternoon. Her sequence is $0,0,0,\dots$, and in any set that contains the sugar she is from the first stop on.

Take the road as the line of all numbers, and give it one list after the other. Three of the lists we know: the shortest one, the usual one, and the longest, on which all sets are open.

The remaining list was made to show how far one can trust the ants. A set is open in it if the points that it *leaves out* can be numbered: a first, a second, a third, and so on, perhaps without end. The line without the places $1$ and $2$ is open. The line without all the whole numbers is open too, for one can count them $0,1,-1,2,-2,\dots$. But the piece between $-0.05$ and $0.05$ is not open here, since it leaves out far too much. For the points of a piece of the line can never be numbered. Whatever numbered list of decimals somebody brings, one can write a number that differs from the first of them in the first place after the point, from the second in the second place, and so on, and this number is not on his list. That is how Georg Cantor proved it.

The empty set is declared open as well, and then it is a proper list. What two of these sets leave out can be numbered together, by taking a point from the one and from the other in turn.

| Open sets of the list | The ant who walks | The ant who sleeps |
|---|---|---|
| only $\varnothing$ and the whole line | arrives at the sugar, and everywhere else too | arrives everywhere |
| the usual ones, with a dashed edge | arrives at the sugar | arrives at the sugar |
| $\varnothing$, and all that leave out only points that can be numbered | arrives nowhere | arrives at the sugar |
| all sets | arrives nowhere | arrives at the sugar |

The first row is soon read. The only open set round any place is the whole line, and there the ant is anyway. In the last row the sugar alone is an open set, and the walking ant is never in it. The third row is the surprise. The stops of the ant are numbered already. So the line *without all her stops* is an open set. It contains the sugar, and it does not contain a single stop. The same happens to every ant in this list. If she is to arrive at a place, take the line without all those of her stops that lie elsewhere. This is an open set round the place, and she must be in it from some stop on. But then she sits on the place itself, for good.

![Figure 5. The same road with four lists. In each row one open set round the sugar is painted. In the third row it has a hole at each stop, and in the fourth it is the sugar alone.](figs/05-en.svg)

::: {.verse}
**The Race**

| The first ant walked by night and day,
| The other slept, and that was wise.
| The first was never far away,
| The other lay upon the prize.
|
| We asked four lists who won the race.
| By two of them both ants came in.
| By two, whoever leaves her place
| Can walk for ever and not win.
:::

## Not convicted, and torn all the same

The last two rows are the same, and this is the end of Oliver's law. Take the map that sends each point to itself. It would be dull, if the line did not have the third list at the start and the fourth at the finish. Can a sequence convict it? At the start only those arrive who sit still from some stop on, and at the finish they arrive too. So all limits are kept. Now ask for the inverse images. At the finish the set $\{0\}$ is open. At the start it is not, for it leaves out all points but one, and these cannot be numbered. The map is torn, and there is no witness.

Why did the witnesses fail? A sequence has only as many stops as one can number, and the third list is made so that an open set can step round so few points.

And why was Oliver right with everything he had measured? There, dashed rings with the radii $1,\tfrac12,\tfrac13,\tfrac14,\dots$ lie round each point $x$, and each open set round $x$ contains one of them. Suppose a map $f$ is torn at $x$. Then there is an open $V$ round $f(x)$ such that in *every* ring round $x$ some point lies whose image misses $V$. Take one such point out of the first ring, one out of the second, one out of the third. This is a sequence, it arrives at $x$, and its images are never once in $V$. So the witness is there. We needed no tape for this, only a numbered stock of open sets round the point, like the rings, with this property: whatever open set somebody draws round the point, one from the stock fits into it.

![Figure 6. How one makes a witness. Out of each ring one takes a point whose image does not land in V.](figs/06-en.svg)

## The road so far

![Figure 7. What sequences can do for a map, and what they cannot.](figs/07-en.svg)

When they looked round at the table again, the lump was gone. The sleeping ant had woken up and fetched two hundred sisters, and the last of them was just carrying the last crumb over the edge of the table. The other ant was still walking, half of what was left and then half of that. She was arriving at the place where the sugar had been, and nobody had the heart to tell her. The table was now free, and there was plenty of clay. What can one still find out about all this with one's own hands?

## The mathematical secret

> **Convergence:** a sequence $x_1,x_2,x_3,\dots$ of points of a topological space $X$ converges to the point $x$, written $x_n\to x$, if for each open set $U$ with $x\in U$ there is a number $N$ such that $x_n\in U$ for all $n\ge N$.
>
> **Continuous maps keep limits:** if $f:X\to Y$ is continuous and $x_n\to x$, then $f(x_n)\to f(x)$. For if $V$ is open with $f(x)\in V$, then $f^{-1}(V)$ is open and contains $x$, and there is an $N$ with
>
> $$x_n\in f^{-1}(V)\ \text{ for all } n\ge N,\qquad\text{that is}\qquad f(x_n)\in V\ \text{ for all } n\ge N.$$
>
> **The converse can fail:** the identity from the line with the *cocountable* topology to the line with the *discrete* topology keeps all limits and is not continuous.
>
> **When it holds:** if each point $x$ of $X$ has a countable neighbourhood base, that is open sets $U_1,U_2,U_3,\dots$ containing $x$ such that each open set containing $x$ contains one of them, then a map from $X$ that keeps all limits is continuous. In every metric space the balls of radius $\tfrac1n$ are such a base.

How to read the signs: $x_n$ is the place at stop $n$, and $N$ is the stop from which on nothing goes wrong any more. It may depend on $U$. For the ant and the ring with radius $0.1$ one can take $N=5$. *Countable* is what can be numbered with $1,2,3,\dots$. In the cocountable topology the empty set is open, and so is each set whose complement is countable. In the discrete topology all sets are open. The identity sends each point to itself.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Convergence | Every ring round the lump | Say where an endless walk arrives |
| Limits are kept | The shadow on the wall | Pass from $x_n\to x$ to $f(x_n)\to f(x)$ |
| Sequence as a witness | Looks before two o'clock | Show that a map is torn |
| Arriving depends on the list | Two ants, four lists | Take care when changing the topology |
| Sequences may be too few | The line without the ant's stops | Know that no witness is no proof |
| A numbered stock of open sets | One bad point out of each ring | Know where sequences are enough |

## Think about it

1. In the doll's house of tale 2.1 the open sets are $\varnothing$, $\{a\}$, $\{a,b\}$ and $\{a,b,c\}$. One doll sleeps in the kitchen $a$ every night, another in the attic $c$. At which rooms does the sequence $a,a,a,\dots$ arrive, and at which the sequence $c,c,c,\dots$?
2. Oliver looked at the second postman only *after* two o'clock, at the times $2+\tfrac1n$. From two o'clock on the postman is at the place $t+2$ at the time $t$. Does this sequence convict him? What does one learn from it?
3. Let the line have the cocountable topology, and let $f$ be any map at all from it to the usual line. Why can no sequence convict $f$?

::: {.answers}
**Answers.** 1. Each open set that is not empty contains $a$. So $a,a,a,\dots$ arrives at all three rooms at once. The only open set that contains $c$ is the whole house, and so $c,c,c,\dots$ arrives at $c$. It does not arrive at $a$ or $b$, for $\{a,b\}$ contains both and never contains $c$. 2. The places are $4+\tfrac1n$, and they arrive at $4$, where he is at two o'clock. So this sequence does not convict him, although he is torn. A sequence that finds nothing proves nothing. 3. If $x_n\to x$ at the start, then $x_n=x$ from some stop on. Then $f(x_n)=f(x)$ from this stop on, and so $f(x_n)\to f(x)$, whatever $f$ may be.
:::

## History notes

**Limits before open sets.** In 1906, eight years before Hausdorff's book made neighbourhoods the foundation, Maurice Fréchet handed in his thesis in Paris. He wished to speak of continuity for things of any kind, for curves and functions as well as for points. For this he took sequences and their limits as the ground on which everything stands. An operation $V$ is continuous for him if, whenever the elements $A_1,A_2,\dots$ have the limit $A$, the values $V(A_n)$ have the limit $V(A)$. This is the law that Oliver wished for. With Fréchet it is the definition, and with open sets it is a theorem in one direction only.

*Source: M. Fréchet, "Sur quelques points du calcul fonctionnel", Rendiconti del Circolo Matematico di Palermo 22, 1906, no. 10.*

**More than one, two, three.** What can one do in spaces where sequences are too few? In 1922 E. H. Moore and H. L. Smith let the stops of a walk be numbered by something richer than $1,2,3,\dots$. Such walks are called nets today. In 1937 Henri Cartan took another way to the same end, with filters. With either of them Oliver's law becomes true in every topological space. A map is continuous exactly when it keeps the limits of all nets, and so for nets there is always a witness.

*Source: S. Vermeeren, "Sequences and nets in topology", arXiv 1006.4472, 2010.*
