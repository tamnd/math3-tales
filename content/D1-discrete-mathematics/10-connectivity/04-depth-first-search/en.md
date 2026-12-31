---
title: The Bridge That Must Not Break
form: 2
quote: "I have tested this bridge many times, by not falling off it."
by: "A reed cutter"
---

The first plank said *tock*. The second plank said *tock*. The third said *poff*, and Brennisk put her hammer away and looked as a doctor looks who has heard a cough.

She had taken Alice and Oliver to the Reeds, a part of the Archipelago that is on no map. Ten islands lie there, with thirteen old bridges, among reeds that are higher than a tall man on a chair. Whoever stands on an island sees his feet, the sky, and the beginnings of a few bridges. Where they lead, one learns by going there. The islands have no names, because no reed cutter has ever seen two of them at once.

All thirteen bridges needed new planks, so each had to be closed for a day. For most bridges that would be no misfortune: one goes the other way round. But if there is no other way round, somebody is cut off from the others, and milk and post do not arrive. **Which bridges have no way round?** Brennisk wanted to work on these at night.

The simplest test is slow. One closes a bridge, walks through the whole of the Reeds, and looks whether one still gets everywhere. Then one opens it again and closes the next one. That makes thirteen walks through the mud. Alice proposed to do it with one.

## The jersey

For this she needed a piece of chalk and a long thread. The thread was already there. It was green, and at that moment it was still Oliver's jersey.

Oliver stayed at the post of the first island. Alice wrote the number 1 on it, took the end of the wool, and went. Her rule was short:

- **If this island has a bridge that you have not crossed yet, cross it.** If the island on the other side is new, write the next number on its post, and go on from there. If it has a number already, turn back at once.
- **If there is no such bridge left, go back along the thread** by the bridge over which you first came here.

![Figure 1. Alice goes into the Reeds with the chalk, and the jersey stays behind and gets shorter.](figs/01-en.svg)

On each bridge she made a chalk mark at both ends, so that she would not try it a second time from the other side. The thread stayed lying on every bridge by which she had come to a *new* island. On a bridge that led to an old acquaintance it was not needed.

| On island | What the untried bridges show | What Alice does |
|---:|---|---|
| 1, 2, 3 | a new island each time | goes on, writes 2, 3, 4 |
| 4 | one leads to 1, one to a new island | turns back from 1, goes on, writes 5 |
| 5 | nothing more | goes back to 4, and from 4 to 3 |
| 3 | one leads to a new island | goes on, writes 6 |
| 6, 7 | a new island each time | goes on, writes 7, 8 |
| 8 | one leads to 6, one to a new island, a third is left for later | turns back from 6, goes on, writes 9 |
| 9 | one leads to 7, one to a new island | turns back from 7, goes on, writes 10 |
| 10 | one leads to 8 | turns back from 8, then back along the thread to 1 |

The third bridge of island 8 is the one to 10. Alice crossed it from the other side, so it had its chalk marks when she came back to 8.

![Figure 2. Four moments of the walk. The green thread lies on the bridges to new islands, the dashed lines are the side bridges.](figs/02-en.svg)

This is how Oliver ran yesterday, always on to something new. It is called **depth-first search**: first go in as deep as possible, and turn back only when there is nothing else to do. In the end Alice had been on all ten islands. For suppose that one was left out. The Reeds are in one piece, so some bridge would lead from an island with a number to one without. But Alice crossed every bridge of each island that has a number.

And she had crossed each of the thirteen bridges twice, once in each direction, twenty-six crossings in all. Nine of the bridges carried the thread, one for each new island. The four others we shall call side bridges. Of the jersey only the collar was left.

## What the side bridges know

Now look at a side bridge, for example the one from 4 to 1. From 1 the thread runs over 2 and 3 to 4, and the side bridge leads straight back. Together they form a ring, and each bridge on it has a way round, namely the rest of the ring.

This is true for each side bridge, because it always leads *back along the thread*, to an island through which the thread runs on its way from 1 to here. It never leads across, for example from 6 to 5. When Alice left island 5 for the last time, no bridge there was untried. If there had been a bridge to 6, she would have crossed it then, and that island would have got its number by way of 5. So **no bridge joins two islands if Alice left one of them for the last time before she found the other**.

![Figure 3. Left: a side bridge and the thread make a ring. Right: a bridge from 6 to 5 cannot exist, because Alice left 5 for the last time before she found 6.](figs/03-en.svg)

Now think of a thread bridge, for example from 3 to 6. Beyond it lies everything that Alice reached by way of it: 6, 7, 8, 9 and 10. Another way out could only be a side bridge that starts beyond, and leads back to 3 or to an island with an even smaller number. If there is one, there is a way round. If there is none, then the bridge from 3 to 6 is the only way out.

## The second number

Only the side bridge that leads furthest back matters, so one more number on each post is enough. **Go along the thread only forward, to islands with larger numbers, as far as you like. Then take at most one side bridge. What is the smallest island number that you can reach?** This is the second number.

Alice wrote it down when she left an island for the last time. Let us do it with her for island 10. Its own number is 10. The thread does not go on from there, and the side bridge leads to 8. The smaller number is 8, so 8 is the second number of island 10. Then she went back to 9. Its own number is 9, its side bridge leads to 7, and by way of 10 one gets to 8, as the post of 10 says. The smallest of 9, 7 and 8 is 7.

It always goes like this. She took the smallest of the island's own number, the numbers at the other ends of its side bridges, and the second numbers of the islands that come next on the thread.

| Island, in the order of leaving | Side bridge back to | Second numbers next on the thread | Second number | Island before it | Larger than that? |
|---:|---:|---:|---:|---:|---|
| 5 | none | none | 5 | 4 | **yes** |
| 4 | 1 | 5 | 1 | 3 | no |
| 10 | 8 | none | 8 | 9 | no |
| 9 | 7 | 8 | 7 | 8 | no |
| 8 | 6 | 7 | 6 | 7 | no |
| 7 | none | 6 | 6 | 6 | no |
| 6 | none | 6 | 6 | 3 | **yes** |
| 3 | none | 1 and 6 | 1 | 2 | no |
| 2 | none | 1 | 1 | 1 | no |
| 1 | none | 1 | 1 | none | |

Look at the row of island 8. Its second number is 6, and the bridge over which Alice came to 8 started at 7. Since 6 is not larger than 7, there is a way round this bridge: from 8 straight back to 6, and from 6 to 7. Island 7 has equal numbers, 6 and 6. That also means a way round, for one gets back to the near end of the bridge itself: from 7 forward to 8, and over the side bridge to 6.

Now take island 6. From everything beyond it one gets back to 6 at best, and never to 3. The bridge from 3 to 6 has no way round. The same is true for the bridge from 4 to 5.

![Figure 4. On each post the number of arrival, and in brackets the second number. The two orange bridges have no way round.](figs/04-en.svg)

**A thread bridge has no way round exactly when the second number at its far end is larger than the number at its near end.** A side bridge always has one, for it lies on a ring.

Brennisk knocked on both of them. The one from 4 to 5 said *tock*. The one from 3 to 6 said *poff*.

## A word for them

An edge of a graph whose loss breaks a piece in two is also called a *bridge* in the books. That would be awkward here, for then only two of the thirteen bridges would be bridges. So we shall say **graph bridge** when we mean such an edge.

![Figure 5. Closed for a day: without the bridge from 3 to 6 there are two pieces, without the one from 7 to 8 one goes round by 9.](figs/05-en.svg)

One can also recognize a graph bridge by the rings of the map:

| The bridge | A way round? |
|---|---|
| lies on a ring | yes, the rest of the ring |
| lies on no ring | no |

The second row is true because a way round would make a ring. The scissors of tale 10.1 make a path out of the way round, and the bridge closes this path to a ring. And the damage is never worse than one: if a graph bridge falls, exactly one group becomes two. Each of the two parts is still in one piece, for each island can reach one of the two ends without crossing the bridge itself.

This also settles the worry of last night. On the map of the inner islands the bridge from Kite to Moss lies on no ring. It is a graph bridge, and so is the one from Bell to Shell. The other eleven are not.

## The road so far

![Figure 6. One walk, two numbers, one comparison.](figs/06-en.svg)

Oliver was cold round the middle, so they went home quickly along the thread. On the way Alice made up this:

::: {.verse}
**The Jersey**

| On every post without a sign
|     I write a number down.
| Behind me runs a long green line,
|     And Oliver wears a frown.
|
| When nothing new is left ahead,
|     I turn and feel it pull,
| And ask each bridge that bears the thread
|     Of Oliver's good wool:
|
| "Is there a side bridge over there
|     That brings me back to you?
| If yes, then break. I shall not care.
|     If not, then please stay true."
:::

In the evening Brennisk counted the crossings: twenty-six. Each bridge twice, she said, was a waste of shoes. Tomorrow the tide would be lower than ever before in the year, and she had to inspect the seven bridges of the old town, as every year. Is it possible to do that so that one crosses each of them only once?

## The mathematical secret

> **Depth-first search.** Go from a vertex to a neighbour without a number, give it the next number, and go on from there. If there is no such neighbour, go back to the vertex from which you came. The edges that led to new vertices are the **thread edges** (other books call them *tree edges*). Each other edge leads back to a vertex on the thread between the start and here.
>
> An edge is a **graph bridge** if its removal separates its two ends. **An edge is a graph bridge exactly when no cycle contains it.** Its removal then raises the number of components by exactly $1$.
>
> Let $\operatorname{low}(v)$ be the smallest number that one reaches from $v$ by going along thread edges to vertices with larger numbers, any number of times, and then using at most one other edge. **The thread edge from $u$ to the new vertex $v$ is a graph bridge exactly when**
>
> $$\operatorname{low}(v)>\text{number of }u.$$
>
> One walk finds all graph bridges. It crosses each edge twice.

How to read the signs: $\operatorname{low}(v)$ is the second number on the post, and "low" stands for "lowest". The vertex $u$ is the island before $v$ on the thread. "Exactly when" means that both directions are true: if the number is larger there is no way round, and if it is not larger there is one. If the graph has several components, one begins a new walk with a new thread in each of them.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Depth-first search | The jersey gets shorter | To go everywhere without a map |
| Thread | One bridge for each new island | To find the way back |
| Side bridge | Back to an old acquaintance | It shows a ring |
| No bridge across | None from 6 to 5 | To know that a way round needs a side bridge |
| Second number | Forward on the thread, then one side bridge | To test all bridges in one walk |
| Graph bridge | The plank that says *poff* | To know what must not break |

## Think about it

1. In the Reeds somebody builds a new bridge from 5 to 2. Which graph bridges are left?
2. On a map each island has an even number of bridges. Why is there no graph bridge on it?
3. Alice walks through another place, and at the end there is not one side bridge. How many bridges are graph bridges there?

::: {.answers}
**Answers.** 1. Only the one from 3 to 6. The ring 2, 3, 4, 5 now contains the bridge from 4 to 5. 2. Suppose that there is one, and close it. Look at the piece on one side of it. There one island has lost a bridge, so its number is odd now, and all other numbers in the piece are even. But in Chapter 9 we saw that the numbers of a map always have an even sum, since each bridge has two ends. So this cannot be. 3. All of them. Without a side bridge there is no ring, for in a ring at least one bridge would lead to an old acquaintance. We shall meet such maps in Chapter 11.
:::

## History notes

**One rule for every maze.** In 1895 G. Tarry showed that one can go through any maze in one go, and pass each alley exactly twice, once in each direction, without knowing the plan. He needs one single rule: the alley by which one first came to a crossing is taken again only when nothing else is left. The way of Alice through the Reeds obeys this rule. Much later the same way of walking became a tool for computers. In 1972 Robert Tarjan published a paper about it, "Depth-First Search and Linear Graph Algorithms", in which the time of his methods grows only in step with the number of vertices and edges.

*Source: G. Tarry, "Le problème des labyrinthes", Nouvelles annales de mathématiques (3) 14 (1895), pages 187 to 190, Numdam; R. Tarjan, SIAM Journal on Computing 1 (1972), pages 146 to 160, abstract.*
