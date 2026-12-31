---
title: The Last Stone Is One or Two
form: 2
quote: "The way to the station? I laid it myself, madam, but I was walking backwards."
by: "The paver, to a lady in a hurry"
---

The paver of the City of Bridges had a bad memory, and he was at peace with it. Of each path that he had ever laid he remembered exactly one stone, and that was the last. What lay before it, he said, was simply a shorter path, he had finished it earlier, and he did not see why he should go on carrying it about in his head.

His yard was called the Paving Branch. There were two heaps of stones in it. A short stone was one metre long, a long stone was two metres long, and all of them were one metre wide. With these he laid garden paths. A path was one metre wide too, it began at the garden gate, and it went straight on until it was as long as the customer had ordered.

One Monday morning a letter came from City Hall. People kept walking into the wrong garden, and so from now on no two paths in the city were allowed to look alike. The city needed paths of ten metres and wished to know how many different ones there were. The answer had to be written in a very small box. Alice, Oliver and Professor Abel, who had only come to ask the way, were still there in the evening.

## A number in ink

First they agreed on what they were counting. A path is given by its stones in their order, read from the gate to the end. Two paths are different if the stones or their order are different. So short, long is one path and long, short is another, although both are made of the same two stones.

![Figure 1. The two stones, and two different paths of three metres. The thick line is the gate.](figs/01-en.svg)

Oliver began with small gardens. For one metre there is one path, a single short stone. For two metres there are two, namely two short stones or one long one. For three metres there are three. One, two, three! He did not need to see more. He took the paver's pen and wrote 10 in the box, in ink.

Meanwhile Alice was drawing the paths of four metres. There were five of them.

![Figure 2. All paths of one, two, three and four metres. The gate is on the left.](figs/02-en.svg)

Oliver examined the five one after the other, as if one of them had climbed over the fence. But each was four metres long, and no two were alike. The numbers 1, 2, 3 had gone on nicely for three lines, and that had been no reason at all for the fourth.

One could go on drawing up to ten metres. But then somebody would have to be sure that no path was missing in the drawing, and that is hard to see in a heap of paper. So they asked the paver.

## The only thing he knows

What did his last path of five metres look like? The paver thought about it for a long time. The last stone, he said, had been short, or else it had been long. More he could not say.

That is enough. Sort all paths of five metres by their last stone, and lift this stone off the ground.

- If it was short, a path of four metres is left. It can be any of the $5$ paths of four metres, and each of them gives exactly one path of five metres when a short stone is laid at its end.
- If it was long, a path of three metres is left, and there are $3$ of these.

Each path ends with one of the two stones, so none is forgotten. No path ends with both, so none is counted twice. That makes $5+3=8$ paths.

![Figure 3. The eight paths of five metres, sorted by the last stone. Without the last stone they are the paths of four and of three metres.](figs/03-en.svg)

The five metres did not matter for this. Let $p_n$ be the number of paths of $n$ metres. For each length from three metres on,

$$p_n=p_{n-1}+p_{n-2}.$$

In words: the number for a length is the sum of the numbers for the two lengths before it. A rule like this, which makes each number of a row out of numbers that stand before it, is called a **recurrence relation**, or a recurrence for short.

The rule alone does not know a single number. Somebody has to tell it where to begin, and since it looks back two places, it needs two numbers: $p_1=1$ and $p_2=2$. These are the **initial values**. With other initial values the same rule makes another row. From 1 and 3 it would go on with 4, 7 and 11.

| Length in metres | Last stone short | Last stone long | All paths |
|---:|---:|---:|---:|
| 5 | 5 | 3 | 8 |
| 6 | 8 | 5 | 13 |
| 7 | 13 | 8 | 21 |
| 8 | 21 | 13 | 34 |
| 9 | 34 | 21 | 55 |
| 10 | 55 | 34 | 89 |

There are eighty-nine paths of ten metres. Oliver turned his 10 into an 89, which can be done if one presses hard and has no pride. The paver was pleased. He had always known it, he said, except for the number.

::: {.verse}
**The Paver's Memory**

| The last one was a short one, or
|     The last one was a long.
| Of all the stones that went before
|     I'd only tell you wrong.

| So lift the last one off the ground:
|     A shorter path lies there,
| And just how many can be found
|     I've written down somewhere.
:::

## The largest disc

In a corner of the yard stood three posts, and on one of them lay five round stones with holes, the largest at the bottom. It was the tower that they knew from the Foundations, Chapter 7: only one disc moves at a time, never may a larger one lie on a smaller one, and the whole tower must go to another post. There they had found a way. Bring all discs but the largest to the spare post, move the largest, and bring the others on top of it. If $T_n$ is the number of moves for $n$ discs, this way needs

$$T_n=2T_{n-1}+1,\qquad T_1=1,$$

which gives 1, 3, 7, 15, 31. For five discs that is 31 moves. But Alice was not content. So far they knew only that this way works. Perhaps somebody very clever could do it with fewer moves.

Here too it helps to look at a single piece, this time at the largest disc. At some moment it has to move. Just before its first move, nothing may lie on top of it, and nothing may lie on the post where it goes. So all the smaller discs stand on the third post, as a tower. To bring them there takes at least as many moves as the best way for $n-1$ discs. After the last move of the largest disc, the smaller ones are again together on another post and must come on top of it, and that takes at least as many moves once more. So nobody can do it with fewer than twice the best number for $n-1$, and one move more. The way that they knew needs exactly that.

![Figure 4. The moment just before the largest of four discs moves for the first time. There is only one place where the three others can be.](figs/04-en.svg)

These numbers have a formula as well. Add 1 to each of them, and you get 2, 4, 8, 16, 32. This is no accident of the first five: if $T_n=2T_{n-1}+1$, then $T_n+1=2(T_{n-1}+1)$, so with one more the number doubles each time. Therefore $T_n=2^n-1$.

## Chalk across the yard

When they wanted to go home, the paver had one more question. He was going to draw straight chalk lines across the whole yard. No two were to be parallel, and no three were to meet in one point, and all the crossings lay inside the yard. Into how many pieces would the lines cut it?

With no line there is one piece, then two, then four. This time Oliver did not say eight. He drew the third line, counted, and got seven.

![Figure 5. The third line meets the two others in two points. So it consists of three parts, and each part cuts one piece in two.](figs/05-en.svg)

Look at the last line, of course. The line number $n$ crosses the $n-1$ others, each at a point of its own. These points divide it into $n$ parts. Each part runs through one piece of the yard and makes two out of it. So the last line adds $n$ pieces. If $L_n$ is the number of pieces for $n$ lines,

$$L_n=L_{n-1}+n,\qquad L_0=1,$$

and the row is 1, 2, 4, 7, 11. The two conditions are needed. If the third line runs through the point where the first two cross, it has only two parts, and it adds only two pieces, so there are 6.

| What is counted | The last piece | The rule | Initial values | The row |
|---|---|---|---|---|
| Paths of $n$ metres | the last stone | $p_n=p_{n-1}+p_{n-2}$ | $p_1=1,\ p_2=2$ | 1, 2, 3, 5, 8, 13 |
| Moves for $n$ discs | the largest disc | $T_n=2T_{n-1}+1$ | $T_1=1$ | 1, 3, 7, 15, 31 |
| Pieces for $n$ lines | the last line | $L_n=L_{n-1}+n$ | $L_0=1$ | 1, 2, 4, 7, 11 |

In Chapter 5 the letters in wrong envelopes were like that too: the number for ten letters came from the number for nine.

## The road so far

![Figure 6. From a letter to three rules.](figs/06-en.svg)

::: {.verse}
**One Piece Less**

| A path, a tower, a yard with lines
|     Are more than you can see.
| So take one piece away, and ask
|     How large the rest will be.

| The rest is of the same old kind,
|     But smaller than before.
| Say how its number makes the next,
|     Say where to start. No more.

| And if the list goes one, two, three,
|     Then put away the ink.
| The next is four, or it is five:
|     First find the reason. Think.
:::

The next morning there was a second letter. City Hall was grateful for the 89 and now asked about paths of a hundred metres. Oliver looked at the rule. It would lead him there, but only over each number in between. For the tower there was a formula, and one could jump. Is there a formula for the paths too, or does one always have to climb?

## The mathematical secret

> A **recurrence relation** is a rule that gives each number $a_n$ of a row from one or more numbers before it. The **initial values** are the first numbers, which the rule cannot give. The rule and enough initial values together fix the whole row.
>
> **To find a recurrence:** take the last piece away, sort all cases by what this piece was, and count what is left. If each case is in exactly one group, add the groups.
>
> $$\begin{gathered}p_n=p_{n-1}+p_{n-2}\\T_n=2T_{n-1}+1=2^n-1\\L_n=L_{n-1}+n\end{gathered}$$

Read $p_{n-1}$ as "the number for one metre less". The small letter says which place in the row is meant. It does not multiply anything.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Say what is counted | Short, long is not long, short | Before each count |
| Recurrence relation | The last stone, and a shorter path | To get a number from smaller ones |
| Initial values | The first two lengths, drawn by hand | Without them the rule cannot begin |
| No reason in a list | A 10 in ink that became an 89 | To be careful after 1, 2, 3 |
| Nobody can do better | The largest disc needs an empty post | To show that a way is the shortest |

## Think about it

1. The paver gets a third heap, with stones of three metres. How does the rule change, and how many initial values does it need now?
2. A customer does not want two long stones next to each other. Can one still say "if the last stone is long, any path of $n-2$ metres can lie before it"? Find the right rule.
3. Why does the proof that no way is shorter than $2T_{n-1}+1$ need the first and the last move of the largest disc, and not only one of them?

::: {.answers}
**Answers.** 1. The last stone is short, long or very long, so $p_n=p_{n-1}+p_{n-2}+p_{n-3}$. The rule looks back three places and needs three initial values: 1, 2 and 4. For four metres it gives $4+2+1=7$ paths. 2. No, because that path could end with a long stone. Before a long stone there must be a short one, and before these three metres any allowed path can lie. So the number is that for $n-1$ plus that for $n-3$. For four metres that is $3+1=4$: of the five paths only long, long is forbidden. 3. The way could move the largest disc more than once. Up to its first move the small discs have to be built up on one post, and after its last move they have to be built up on another one. These two pieces of work do not overlap, so both can be counted, whatever happens between them.
:::

## History notes

**The last syllable.** In India, scholars asked in how many ways a line of verse can be made of short and long syllables, if a long one takes as much time as two short ones. The scholar Hemchandra gave the answer in a text of about 1150. The line ends with a short syllable or with a long one, so the number for a length is the sum of the two numbers before it. That is the argument of the last stone, about fifty years before Fibonacci's book with the famous rabbits. Gopala had studied these numbers in about 1135, and rows with the same rule were known in India as early as the 7th century.

*Source: J. J. O'Connor and E. F. Robertson, "Hemchandra", MacTutor History of Mathematics.*

**A tower by Mr Claus.** The Tower of Hanoi came out as a puzzle in 1883, under the name of M. Claus. Nobody had to look far for the inventor. If one mixes the letters of Claus, one gets Lucas, and Édouard Lucas was a French mathematician. He also wrote four volumes about mathematical games. The puzzle can be used by everybody who wants to see a recurrence at work: the way for five discs contains the way for four discs twice, with one move in the middle.

*Source: J. J. O'Connor and E. F. Robertson, "Édouard Lucas", MacTutor History of Mathematics.*
