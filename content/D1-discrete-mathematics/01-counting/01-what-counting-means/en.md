---
title: Seven Lamps on Eight Hooks
form: 2
quote: "I counted them twice, and both times I was the only one who was surprised."
by: "Oliver, on the last day of October"
---

The store of the bridge office had two locks on its door, because the town believed that whatever is done only once is only half done. Behind that door, on the last day of October, everything was counted. One person went round and counted it, then another person went round and counted it again, and both numbers went to the town hall in an envelope. Nobody could remember how the rule had begun. People simply called it the Day of the Two Counts, and they put on old clothes for it.

This year Brennisk wanted help. Brennisk was the bridge master, a broad woman in a yellow-green oilskin coat, who knocked on each plank of a bridge before she trusted it, and who had been seen to do the same to a loaf of bread. She had seven bridges to look after, one hammer, and no patience at all with lists. So two children had come to help. Alice liked to write things down, and Oliver liked to say the answer first. Professor Abel, the old mathematician, had come too, since he had heard that there would be soup.

"Lamps first," said Brennisk. She pointed at the wall, where there were eight empty hooks in a row, and then at the floor, where a crowd of lamps stood about like guests who have not been introduced.

## One hook is left

Alice took a lamp from the floor and hung it on the first hook. She hung another lamp on the second hook. She went on like this, one lamp to a hook, until the floor was empty.

![Figure 1. Each lamp has its own hook, and one hook has no lamp.](figs/01-en.svg)

One hook was left. So there were fewer lamps than hooks. It was as certain as anything can be before breakfast, and nobody had said a number.

It works for cups and saucers too, and for hats and heads. You make pairs, one thing from this side with one thing from that side, and you look at what is left. If nothing is left on either side, then there are just as many here as there. Such a pairing, in which everything on each side has exactly one partner on the other side, is called a **bijection**. The lamps had one with the first seven hooks, but not with all eight.

Oliver thought that this finished the job. But the form from the town hall did not say "Are there enough?" It said "Lamps:", and after that came a small empty box. The box wanted a number.

## What a number does

Alice cut some tickets out of paper and wrote $1$, $2$, $3$ and so on on them. Then she walked along the wall and tied one ticket to each lamp. She began with $1$, took the tickets in their order, and left none out. When every lamp had a ticket, the last ticket was number $7$.

![Figure 2. To count the lamps is to pair them with the numbers from 1 to 7. The eighth hook is still empty and needs no ticket.](figs/02-en.svg)

This was the game with the hooks once more, only now the hooks were made of numbers. To count things is to pair them with the numbers $1$, $2$, $3$ up to some last number $n$. These numbers together have a short name: $[n]$ is the set of the whole numbers from $1$ to $n$, so $[7]=\{1,2,3,4,5,6,7\}$. A **set** is a collection in which each thing is there once, in no special order.

If $L$ is the set of the lamps, we write

$$|L|=7$$

and we read it as "the number of elements of $L$ is $7$". The two upright lines ask "how many?" An empty wall needs no ticket at all, so its number is $0$.

## Oliver finds an eighth lamp

Now came the second count, and it was Oliver's. The far end of the store was dark. So he took the first lamp off its hook, lit it, and carried it along to see by. "One," he said to the lamp in his hand, because it was only fair to begin with that. Then he went along the wall and counted the others: two, three, four, five, six, seven. At the end he came back, hung his lamp on its hook, stepped back to admire the row, and saw a lamp hanging there. "Eight," said Oliver, and he wrote it in the box.

It seemed a very good result. Eight hooks, eight lamps. Only the empty hook did not fit into it, and Oliver looked at it for a while in the hope that it would go away.

::: {.verse}
**The Eighth Lamp**

| He took a lamp to count the lamps,
|     And called the one he carried "one".
| He counted six along the wall,
|     And so the seven lamps were done.
|
| He hung his lamp back on its hook,
|     And turned, and saw a lamp was there.
| "That's eight!" he said, and wrote it down,
|     And did not ask the hook left bare.
:::

Professor Abel offered to settle the matter with Alice's tickets. He gave each lamp just one ticket, quite correctly, and his last ticket said $8$ as well. This was alarming, until Alice looked under the bench. Number $5$ had fallen down there, and the professor had gone from $4$ to $6$ without noticing.

So the last number is not always the answer. The pairing must be a true pairing, and it can go wrong in four ways, two for the lamps and two for the numbers.

| What goes wrong | The last number says | What the seven lamps suffered |
|---|---:|---|
| A lamp gets two numbers | 8 | Oliver's lamp was first and last |
| A number is skipped | 8 | Number 5 lay under the bench |
| A lamp gets no number | 6 | It stood behind the door |
| Two lamps get the same number | 6 | They hung close together in the dark |

Two mistakes can also hide each other. If you skip one number and forget one lamp, you end with $7$ again, and it was still not a correct count.

![Figure 3. The two counts that gave 8. Above, one lamp has two tickets. Below, a ticket is missing.](figs/03-en.svg)

## Does it matter where you begin?

Oliver counted once more, without a light. This time he started at the window, jumped about as he pleased, and gave each lamp one number and skipped none. He ended with $7$.

Everybody was content except Alice. She had gone from left to right and Oliver had gone in zigzags, so nearly every lamp had one number from her and another number from him. Why did they have to finish with the same number? The whole Day of the Two Counts rested on that, and nobody had ever asked.

She tried it with four lamps. Her own tickets hung in the order $1$, $2$, $3$, $4$. Oliver's hung in the order $3$, $1$, $4$, $2$. Then she let two of Oliver's tickets change places, so that his number $1$ came to the lamp that had her number $1$. After that she did the same for number $2$, and then for number $3$.

![Figure 4. Oliver's tickets change places, two at a time, until they hang like Alice's. No ticket is added and none is taken away.](figs/04-en.svg)

When two tickets change places, no new ticket comes in and none goes out. So a swap never changes the last number.

Now suppose that somebody counts the seven lamps, makes no mistake, and still ends with $8$. Swap his tickets in the same way, until his $1$ hangs where Alice has her $1$, his $2$ hangs where she has her $2$, and so on up to $7$. Now each of the seven lamps has one of these tickets. His number $8$ must hang on a lamp too, but no lamp is left for it. So he cannot have counted correctly.

And if somebody ends with $6$? Then swap Alice's tickets, until her first six hang where his six hang. This time it is her number $7$ that finds no lamp. With seven thousand lamps there are more swaps, but the reason is the same.

So a set has one number, whoever counts it and wherever they start.

## From plank 15 to plank 40

Brennisk had not listened. She had been outside, knocking. "The planks of the long bridge have numbers," she said, "and every fifth one is white, so that I can tell in the dark how far I have come. From number $15$ to number $40$ they sound rotten. How many new ones do I need?"

"Forty minus fifteen," said Oliver. "Twenty-five."

Alice tried a shorter piece first. The planks $15$, $16$, $17$ are three planks, but $17-15$ is only $2$. Then she did what she had done with the lamps, and gave each plank a new number that starts at $1$. She took $14$ away from the old one. Plank $15$ became $1$, plank $16$ became $2$, and plank $40$ became $26$.

![Figure 5. Take 14 from each number, and the planks 15 to 40 are paired with the numbers 1 to 26.](figs/05-en.svg)

So Brennisk needs $26$ planks. In general, if $a$ is not larger than $b$, the whole numbers from $a$ to $b$ are

$$b-a+1$$

many. Oliver's $25$ is the number of steps that you take from plank $15$ to plank $40$. There is one plank more than there are steps, because you stand on a plank before the first step.

And how many of them are white? Those are $15$, $20$, $25$, $30$, $35$ and $40$. Divide each number by $5$, and they are paired with the numbers from $3$ to $8$. That makes $8-3+1=6$ white planks.

## The post at the end

The next job was the railing. It was to be $30$ metres long, with a post every $3$ metres and a post at each end. "Thirty divided by three," said Oliver, more carefully now, and he drew short railings before he said the rest.

| Length of the railing | 3 m | 6 m | 9 m | 30 m |
|---|---:|---:|---:|---:|
| Gaps between posts | 1 | 2 | 3 | 10 |
| Posts | 2 | 3 | 4 | 11 |

The division counts the gaps. Give each gap the post on its left as a partner. Then every gap has a post, and the last post on the right has no gap.

![Figure 6. Each gap is paired with the post on its left. One post is left, so 10 gaps need 11 posts.](figs/06-en.svg)

It was the wall with the hooks again: pairs all along, and one left at the end.

## The road so far

![Figure 7. From the pairs to the count, and to the numbers that need one more.](figs/07-en.svg)

Two numbers stood in the box on the form now, a $7$ from Alice and a $7$ from Oliver. Alice pinned the tickets to the wall for next year, with a line for each thing that the morning had taught them:

::: {.verse}
**What the Tickets Say**

| Hang up one number on each light,
|     And let no number go astray.
| Then start from left or start from right,
|     The last one is the same each way.
|
| If planks begin with plank fifteen,
|     Take fourteen off, and start at one.
| Pair posts with gaps that lie between:
|     One post is left when gaps are done.
:::

"Ropes," said Brennisk, and she pointed into the darkest corner, where there were two shelves. "You take the top and I take the bottom," said Oliver to Alice, "and then we add. What can go wrong with adding?"

## The mathematical secret

> **Definition.** A **bijection** between two sets $A$ and $B$ gives each element of $A$ one partner in $B$, so that each element of $B$ is the partner of exactly one element of $A$.
>
> **Definition.** Let $[n]=\{1,2,\dots,n\}$ and $[0]=\varnothing$. A set $A$ has **$n$ elements**, written $|A|=n$, if there is a bijection between $[n]$ and $A$.
>
> **One number for each set.** If $|A|=m$ and $|A|=n$, then $m=n$.
>
> **Pairing principle.** Two finite sets have the same number of elements if and only if there is a bijection between them.
>
> **Whole numbers in a row.** If $a\le b$, there are $b-a+1$ whole numbers $k$ with $a\le k\le b$.

How to read the signs: $\{\ \}$ holds the elements of a set, $\varnothing$ is the empty set, and $|A|$ is the number of elements of $A$. The dots in $\{1,2,\dots,n\}$ mean "and so on up to $n$". A set is finite if one can count it with some $[n]$. The words **if and only if** make two promises at once. A pairing gives equal numbers, and equal numbers give a pairing. For the first: if two sets are paired, a count of the first becomes a count of the second, when each partner takes over the number. For the second: if both have $n$ elements, the two things with number $1$ are partners, the two with number $2$, and so on.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Bijection | Lamps on hooks, nothing left on either side | Compare without numbers |
| Counting | One ticket for each lamp, no ticket skipped | Give a set its number |
| Two orders | Tickets that change places | Trust the second count |
| $b-a+1$ | Take 14 from each plank | Count from one number to another |
| Posts and gaps | The last post has no gap | Know when to add one |

## Think about it

1. The railing is now a ring around a well. It is $30$ metres long and has a post every $3$ metres. How many posts does it need, and what has happened to the post that was left?
2. How many whole numbers from $100$ to $1000$ can be divided by $7$?
3. A list of the letters in the word MISSISSIPPI has $11$ entries. How many elements does the set of its letters have? Which of the four mistakes makes $11$ of it?

::: {.answers}
**Answers.** 1. Ten. Each gap still has the post on its left as a partner, but in a ring the last post has a gap too, so nothing is left. 2. The first is $105=7\cdot15$ and the last is $994=7\cdot142$. Divide by $7$, and they are paired with the numbers from $15$ to $142$. That is $142-15+1=128$. 3. Four: M, I, S and P. In the count to $11$, the same letter gets several numbers, for example four of them for I. That is the first line of the table, and Oliver did it with his lamp.
:::

## History notes

**The temple that was one gap too long.** About two thousand years ago the Roman builder Vitruvius wrote ten books on architecture. In the third one he explains how to make a temple twice as long as it is wide. There must be twice as many gaps between the columns on the sides as in front. Some builders, he says, make the number of columns double instead, and they "seem to be in error, because then the length seems to be one intercolumniation longer than it ought to be". An intercolumniation is the gap between two columns. With $6$ columns in front there are $5$ gaps, so the side needs $10$ gaps and $11$ columns. With $12$ columns it has $11$ gaps.

*Source: Vitruvius, "The Ten Books on Architecture", Book III, Chapter 4, translated by M. H. Morgan, 1914, Project Gutenberg.*
