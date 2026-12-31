---
title: At Most One Line between Two
form: 2
quote: "Private bridge. It leads to me. Please wipe your feet at both ends."
by: "A notice in a garden on Emmisk"
---

Three brothers on the island of Allisk had not spoken to one another for nine years. Before that they had spoken once too often, about the bridge to Borrisk. Each of them wanted to build it. In the end each of them did, one bridge of stone, one of wood and one of rope, side by side, so that none of the three ever had to say good morning on the way to the baker.

The map clerk had to draw all this. Five small islands lie outside the harbour, Allisk, Borrisk, Cattisk, Dunnisk and Emmisk. On Emmisk there lives a man who loves bridges and hates to go away, so he has built one that begins in his garden and ends in his garden. The map of the five islands had eight lines.

Now a letter had come from the post office. The postmaster was grateful for the lovely map, but he asked one thing only: *between which two islands is there a bridge?* Would she kindly leave out the rest? Oliver sharpened a pencil and Alice took the eraser. What has to stay on such a map, and how many lines can there be at most?

## Twins and a line that comes back

![Figure 1. The five islands with all eight bridges. The three brothers built side by side, and the bridge on Emmisk comes back.](figs/01-en.svg)

As in Chapter 9.1, an island becomes a dot and a bridge becomes a line, and where the pencil puts them does not matter. This is a graph. The five dots are called $a,b,c,d,e$, after their first letters.

Alice read the question again. If there is a stone bridge between $a$ and $b$, then the answer for this pair is yes. A wooden one beside it says yes a second time. So two of the three lines went. The bridge on Emmisk begins and ends at $e$. Such a line is called a **loop**. The postmaster asked about two islands, so the loop went too. Five were left: $ab,ac,bc,cd,de$.

::: {.verse}
**The Three Brothers**

| The first one built of heavy stone,
|     The second built of wood,
| The third one hung a rope, alone,
|     As near them as he could.
|
| "Is there a way?" the postman said.
|     He asked for nothing more.
| Two bridges stayed at home in bed,
|     One answered at the door.
:::

What is left has a short name. It is a **simple graph**: a set $V$ of dots and a set $E$ of pairs, and each pair consists of two different dots. One writes $G=(V,E)$. Here small letters are islands, and capital letters are whole collections:

$$V=\{a,b,c,d,e\},\qquad E=\{ab,ac,bc,cd,de\}$$

The rule "at most one line between two" is built in. A set does not hold the same thing twice, as Chapter 1 told, and so the pair $ab$ is in it or it is not. And a pair of two different dots cannot be $ee$. By the way, $ab$ and $ba$ are the same pair, because a bridge has no front.

![Figure 2. The simple graph of the five islands. One line for each pair that is joined.](figs/02-en.svg)

The old map is not wrong. It is a map for other questions.

| Question | What one needs |
|---|---|
| Can a letter go from $a$ to $b$ without a boat? | A simple graph |
| If the stone bridge is closed, is there another one beside it? | A graph with twin lines |
| Who must pay for how many bridges? | All eight lines |

## The neighbours

Two dots with a line between them are called **neighbours**. In the everyday word a neighbour is close, and here he may be far away, if only the line is there. The set of all neighbours of $c$ is written $N(c)$, and the number of neighbours is the degree of $c$, written $\deg(c)$. In a simple graph this is also the number of lines at $c$, because each line leads to another neighbour.

| Island | Neighbours | Degree |
|---|---|---:|
| $a$, Allisk | $b,c$ | 2 |
| $b$, Borrisk | $a,c$ | 2 |
| $c$, Cattisk | $a,b,d$ | 3 |
| $d$, Dunnisk | $c,e$ | 2 |
| $e$, Emmisk | $d$ | 1 |

If $a$ is a neighbour of $c$, then $c$ is a neighbour of $a$. That is always so. Oliver wanted to go on: a neighbour of my neighbour is my neighbour. That can fail, as you see in the table. $a$ and $c$ are neighbours, $c$ and $d$ are neighbours, and $a$ has no line to $d$. A letter from Allisk to Dunnisk has to change bridges on Cattisk.

![Figure 3. The neighbours of c have a ring round them. The island e has none, for it is a neighbour of d only.](figs/03-en.svg)

If a storm took the bridge $de$ away, Emmisk would have no neighbour at all, and its degree would be $0$. Such a dot is called **isolated**. It stays on the map. A graph may have dots without lines, but no line without its two dots.

## How many lines at most

"Twenty-five," said Oliver. "Five islands, and each can be joined to five." Then he thought of the man in his garden and took back five. Each island can be joined to the four others, and that makes $5\cdot4=20$.

But he had counted each bridge on both of its shores. The bridge $ab$ stood among the four of Allisk and again among the four of Borrisk. So $20$ is twice the number of pairs, and there are $10$. Put any number $n$ of islands in the place of five, and the same reason gives

$$\frac{n(n-1)}2$$

pairs. A simple graph with $n$ dots has at most that many lines, because it has no more pairs. If all of them are there, the graph is called **complete**.

Figure 4 counts the same ten lines in another way. The islands come one after another, and each newcomer is joined to all who are there. The first brings no line, the second one, the third two, then three, then four: $0+1+2+3+4=10$.

![Figure 4. Five dots with all ten lines. Beside each dot stands how many new lines it brought.](figs/04-en.svg)

| Dots $n$ | 2 | 3 | 4 | 5 | 10 | 100 |
|---|---:|---:|---:|---:|---:|---:|
| Lines at most | 1 | 3 | 6 | 10 | 45 | 4950 |

It is the same number wherever each one meets each other one once. Ten chess players who all play one game against each other need $45$ games. A hundred guests who all shake hands need $4950$ handshakes, and the host should not wait with the soup.

## A contest without a winner

Behind the letter was a second sheet. The council of the harbour offers a silver bell to each island whose number of neighbours is not shared by any other island. At the moment the numbers are $2,2,3,2,1$. So Cattisk would get a bell with its $3$ and Emmisk one with its $1$, and the other three would have to be content.

Oliver found this unfair. New bridges would come anyway. Why not plan them so that all five numbers are different, and each island gets its bell? The possible numbers were quickly found: $0,1,2,3$ and $4$. Five numbers, five islands! He drew until the pencil was short. In each of his plans two islands had the same number.

Try it yourself before you read on. Five dots, at most one line between two, and no two degrees the same.

Alice looked at the ends of his list. If there are five different numbers, then all of $0,1,2,3,4$ are used. Some island has $4$ neighbours, so it is joined to all the others. Some island has $0$, so it is joined to nobody. Is there a line between these two?

![Figure 5. An island with 4 neighbours is joined to all. An island with 0 is joined to none. Both cannot be on one map.](figs/05-en.svg)

The first is joined to everybody, and the second to nobody. That cannot both be true. So $0$ and $4$ are never on the same map. At most four different degrees are left for five islands, and two islands must share one. (Five letters in four boxes: this is the pigeonhole principle of Chapter 4.) The same reason works for each simple graph with two or more dots. With $n$ dots the numbers go from $0$ to $n-1$, and the first and the last of them shut each other out. A graph with one dot is an exception, for it has nobody to share with.

What is the best that Oliver can do? Not five bells. Four is impossible as well. Suppose four islands have a bell, and look at the fifth. If its number were the same as one of the four, that island would lose its bell. So the fifth number is different from the four others. But then all five are different, and this we have just ruled out. Three bells are possible: Oliver drew $ab,ac,ad,ae,bc,bd$, and the degrees are $4,3,2,2,1$.

![Figure 6. The best plan: three islands get a bell. The two with the number 2 get none.](figs/06-en.svg)

And if lines may be twins, and if one counts bridges instead of neighbours? Then draw three dots $x,y,z$ with one line $xz$ and two lines $yz$. They have $1$, $2$ and $3$ line ends. All are different, so our sentence is true for simple graphs only.

## The list and the map

If one writes the degrees of a graph from large to small, one has its **degree sequence**. That of the five islands is $3,2,2,2,1$. The council would have liked to keep this list and throw the map away. It is shorter, and it has no ink spots. But the list does not tell everything.

![Figure 7. Two graphs with the list 3, 2, 2, 2, 1. The left one has a ring of three, the right one has a ring of four.](figs/07-en.svg)

The opposite of the contest are graphs where all degrees are equal. They are called **regular**. In a ring each dot has degree $2$. If people dance in pairs and a line means "dances with", each has degree $1$. The corners and the edges of a die are a graph in which each corner has degree $3$.

## The road so far

![Figure 8. Why two of five islands have the same number.](figs/08-en.svg)

The postmaster got his five lines. The council sent out two bells and kept the others in a box. With the plan went a polite letter, and at its foot Alice had written this.

::: {.verse}
**Five Bells**

| The one with four is joined all round,
|     The one with nought to none.
| Now can the two of them be found
|     On one map? Draw me one.
|
| So one of these must stay away:
|     Four numbers have to do
| For five small islands in the bay,
|     And one must serve for two.
:::

Oliver kept the list, since nobody else wanted it. He added it up on the back of the letter while the tea grew cold: $3+2+2+2+1=10$. On the map there were five lines. He took the plan with the three bells, and $4+3+2+2+1$ was $12$, and there were six. Twice the lines, both times. Was that chance?

## The mathematical secret

> **Simple graph:** $G=(V,E)$, where $V$ is a set of vertices and $E$ is a set of edges. Each edge is a pair of two different vertices. So there is at most one edge between two vertices, and no edge from a vertex to itself.
>
> **Neighbours and degree:** two vertices are neighbours, or **adjacent**, if they are joined by an edge. $N(v)$ is the set of the neighbours of $v$. In a simple graph the degree is $\deg(v)=|N(v)|$. A vertex of degree $0$ is **isolated**.
>
> **How many edges:** a simple graph with $n$ vertices has at most $n(n-1)/2$ edges. If it has all of them, it is **complete**.
>
> **Equal degrees:** in each simple graph with a finite number $n\ge2$ of vertices, two vertices have the same degree.
>
> **Degree sequence:** the degrees from large to small. The smallest is written $\delta(G)$ and the largest $\Delta(G)$. If both are equal to $k$, the graph is **$k$-regular**.

$|N(v)|$ is the number of things in the set $N(v)$. The signs $\delta$ and $\Delta$ are the small and the large Greek letter delta: small for the smallest degree, large for the largest. For the five islands $\delta(G)=1$ and $\Delta(G)=3$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Simple graph | One bridge at the door, two at home in bed | Ask only who is joined to whom |
| Neighbours | A ring round $a$, $b$ and $d$ | Read off what is one line away |
| At most $n(n-1)/2$ | Each bridge counted on both shores | Games, handshakes, tests of all pairs |
| Two equal degrees | The island with four and the island with nought | Show that a plan cannot exist |
| Degree sequence | Two maps with the list 3, 2, 2, 2, 1 | A short description that forgets something |

## Think about it

1. Seven people are at a party, and some of them know each other. Must two of them know the same number of guests?
2. A simple graph has eight dots and $28$ lines. What does it look like?
3. In a simple graph with five dots one takes away a dot of degree $4$. By how much does each other degree fall?

::: {.answers}
**Answers.** 1. Yes. Let a line mean that two people know each other. This is a simple graph with seven dots, and two dots have the same degree. The numbers $0$ and $6$ cannot both occur. 2. It is complete, for $8\cdot7/2=28$ is the largest possible number. Each dot is joined to the seven others. 3. By one. The dot was joined to all four others, and each of them loses exactly one neighbour.
:::

## History notes

**A book that threw the geometry away.** The first textbook about graphs appeared in Leipzig in 1936. Its author was Dénes Kőnig, who taught in Budapest, and its title says that it is about finite and infinite graphs. In the preface he explains his point of view. He gives the vertices and edges of a graph no geometrical content at all. A vertex is a thing that can be told from other vertices, and an edge is nothing other than the union of its two endpoints. This is the edge as a pair, as the postmaster needed it, without a length and without a place on the paper.

*Source: J. J. O'Connor and E. F. Robertson, "Dénes König", MacTutor, University of St Andrews, read on 31 December 2026.*
