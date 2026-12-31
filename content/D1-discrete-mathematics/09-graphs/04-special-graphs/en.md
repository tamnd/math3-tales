---
title: A Shelf of Old Friends
form: 2
quote: "Please greet the maps by name. Most of them have been here longer than you."
by: "A card on the shelf in the map room"
---

The seventh box on the shelf was called Petersen, and Oliver knocked on it to see if he was at home.

They had been asked to dust. The shelf ran along the wall of the map room, above the drawers, and on it stood seven boxes, each with a plate on the front like the plate on a house door. "Those are the ones that always come back," the map clerk had said. "When a new map arrives, I look first if it is one of them. Then I know nearly everything about it, and I can go home early." In each box lay a wooden plate with pins and threads. A pin was a dot, a thread was a line, and so each plate was a graph. Where the pins stood had no meaning, and only the threads counted.

At the end of the shelf was an eighth box, with things for the summer feast. In it Oliver found a bag full of paper hats, half of them red and half of them white. He set a hat on each pin, and he had one rule: wherever a thread runs, it must have a red hat at one end and a white one at the other. On the first plate it was easy. Will it work with all the old friends?

![Figure 1. The shelf with the seven boxes. Alice reads the names, and Oliver has the hats.](figs/01-en.svg)

## Four who are easily known

Alice took down the first four boxes and wrote their names on a sheet. The small number at the foot of a letter counts the dots.

| Name | Sign | Dots | Lines |
|---|---|---:|---:|
| The Path | $P_n$ | $n$ | $n-1$ |
| The Ring | $C_n$, with $n\ge3$ | $n$ | $n$ |
| The Star, with $q$ dots round the middle | $K_{1,q}$ | $q+1$ | $q$ |
| The Complete | $K_n$ | $n$ | $n(n-1)/2$ |

A **path** is a row of dots, each joined to the next. Oliver had written that $P_5$ has five lines. It has four, like the gaps between five fingers. If one joins the last dot to the first as well, there is one line more, and that is a **ring**, or a **cycle**. In a **star** one dot is joined to all the others, and the others are joined to nobody else. In a **complete graph** every two dots are joined, as we saw in Chapter 9.2. A plate with pins and no thread at all is called an **empty graph**. It had no box of its own.

![Figure 2. The path, the ring, the star and the complete graph, each with five dots.](figs/02-en.svg)

## The last hat

The path was no trouble: red, white, red, white, red. The star was easier still, with a red hat in the middle and white hats round it. A ring of four went well too. But on the plate that lay in the box there were five pins in a ring. Red, white, red, white, and for the fifth pin Oliver had a hat in each hand and could use neither. He began again at another pin, and once more with white. Try it with him, on paper, before you read on.

![Figure 3. A ring of four and a ring of five. The fifth pin stands between a red hat and a white one. The letters r and w stand for red and white.](figs/03-en.svg)

If you go round a ring, each thread changes the colour of the hat. After an even number of changes you have the first colour again, and after an odd number you have the other one. When you come back to the pin where you began, its hat must have its own colour. So a ring can wear the hats exactly when its number of dots is even. A graph that has somewhere in it a ring with an odd number of dots cannot wear them either, because this ring is already too much.

::: {.verse}
**The Last Hat**

| The first wore red, the second white,
|     The third wore red again,
| The fourth wore white and sat upright.
|     The fifth one said: "And then?
|
| I stand by white, I stand by red,
|     So neither hat will fit."
| They gave it to the cat instead,
|     Who went to sleep on it.
:::

And the complete graph? As soon as it has three dots, these three are a ring of three. So only $K_1$ and $K_2$ can wear the hats.

## Two sides

A graph that can wear the hats is called **bipartite**, in two parts. One puts all red hats on the left and all white hats on the right. Then each line goes from the left side to the right side, and no line stays on one side. In the fifth box were three pins on the left and four on the right, with as many threads as such a plate can hold: each pin on the left was joined to each on the right. This graph is written $K_{3,4}$, and it has $3\cdot4=12$ lines. A star is the same thing with one pin on the left. That is why its sign is $K_{1,q}$.

![Figure 4. All lines go from one side to the other. The degrees on each side add up to the number of lines.](figs/04-en.svg)

You meet such graphs wherever things of two kinds are joined: people and jobs, boats and landing places, words and the letters in them. They have a rule of their own. Each line has exactly one end on the left, so the degrees on the left add up to the number of lines $m$. For the right side the same is true. In the picture this is $4+4+4=12$ and $3+3+3+3=12$.

It is good for dances. At the summer feast some dancers wear red ribbons and some wear white ones, and each dance is danced by a red and a white. Afterwards everybody says: "I danced with exactly three." Then there were as many red ones as white ones. For if $p$ dancers were red and $q$ were white, then $3p$ and $3q$ are both the number of pairs that danced, so $p=q$. If everybody says "with nobody", one learns nothing, for $0\cdot p=0\cdot q$ is always true.

## Three lamps in a window

On the plate of the sixth box each pin had a little ticket, $000$, $001$, $010$ and so on. The map clerk's grandfather had been a signalman. He had three lamps in a window, and each could be lit or dark, $1$ or $0$. That gives $2\cdot2\cdot2=8$ signals. His hands were slow, so he could change one lamp at a time. Two signals are joined if they differ in one lamp.

Oliver looked at the threads and saw a die. It is one: eight corners and twelve edges. With one lamp there are two dots and a line. With two lamps one has a square, that is, two copies of this line with the twins joined. Twins are two dots at the same place in the two copies, like $01$ and $11$. With three lamps one has two squares with the twins joined.

![Figure 5. One lamp, two lamps, three lamps. Each time one takes two copies and joins the twins. The new lines are orange.](figs/05-en.svg)

Four lamps give two of these cubes with their twins joined, and nobody has to imagine a room for it. It is a list of dots and a list of lines. This graph is called the **hypercube** $Q_d$, where $d$ is the number of lamps. It has $2^d$ dots. At each dot there are $d$ lines, one for each lamp that one can change. By the handshake lemma of Chapter 9.3, the degrees add up to $d\cdot2^d$, twice the number of lines. So the hypercube has

$$\frac{d\cdot2^d}2=d\cdot2^{d-1}$$

lines, and $Q_4$ has $16$ dots and $32$ lines.

And the hats? Give a red one to each signal with an even number of burning lamps and a white one to the others. If one lamp changes, the number goes up or down by one, so each line has both colours. The grandfather had used this. He sent red signals only. If a single lamp was read wrongly on the other shore, the signal was suddenly a white one, and the people there knew that something had gone wrong.

## The box at the end

So Petersen was still left. In his box lay a plate with ten pins, and beside it a note about five watchmen with the numbers $1$ to $5$. Each watch is kept by two of them. So there are $5\cdot4/2=10$ watches, and these are the dots. Two watches are joined if nobody belongs to both.

![Figure 6. The ten watches. Two are joined if no watchman is in both. The orange lines are a ring of five.](figs/06-en.svg)

Take the watch $12$. The other one must come from $3,4,5$, and there are three: $34$, $35$, $45$. So each dot has degree $3$, and there are $10\cdot3/2=15$ lines. Are there three watches that are all joined to one another? They would need six watchmen, and there are five. So this graph has no ring of three. It has no ring of four either. Suppose there were one, and look at two opposite dots in it. They are not joined, for together with a third dot they would make a ring of three. So they share a man, for example $12$ and $13$. The two other dots of the ring are joined to both of them, so they must do without $1$, $2$ and $3$. Only $4$ and $5$ are left, and these two make one watch. The ring would need two.

![Figure 7. The watches 12 and 13 have one common neighbour. For a ring of four they would need a second one.](figs/07-en.svg)

Oliver was already laying out the hats. "Here is a rule," he said. "If there are three threads at each pin, and no ring of three and none of four, then the hats fit." It sounded good. Then Alice went from $12$ to $34$, to $15$, to $23$, to $45$ and back to $12$. A ring of five! All that Oliver had asked for was there, and the hats did not fit.

This is the **Petersen graph**. When somebody comes running with a new rule for all graphs, the map clerk takes this box down first and looks if the rule is true here too. Surprisingly often it is not.

| Friend | Hats in two colours? | Why |
|---|---|---|
| Path $P_n$ | Yes | One can walk along and change the colour |
| Star $K_{1,q}$ | Yes | One colour in the middle, the other outside |
| Ring $C_n$ | If $n$ is even | Each thread changes the colour |
| Complete $K_n$ | If $n\le2$ | Three dots are a ring of three |
| Two sides $K_{p,q}$ | Yes | It is built that way |
| Hypercube $Q_d$ | Yes | Even and odd numbers of lamps |
| Petersen | No | It has a ring of five |

## The road so far

![Figure 8. Why the hats fit, and why they do not.](figs/08-en.svg)

When the plates were dusted, Alice pinned a sheet to the shelf.

::: {.verse}
**Door Plates**

| The Path has ends, the Ring has none,
|     The Star has but one heart.
| The full plate joins up everyone,
|     Two sides are kept apart.
|
| And Petersen sits at the back
|     And listens to your rule.
| He finds the place where it will crack
|     And sends you back to school.
:::

Euclid slept on the hat that had not fitted. Oliver was still holding the plate from the last box against the lamp. Ten dots have $10\cdot9/2=45$ pairs, and there were fifteen threads. So thirty pairs were not joined. Between the threads he saw a great many gaps, and the longer he looked, the more they looked like something. If one strung a thread through each gap and took the old ones away, what would lie there?

## The mathematical secret

> **Path, cycle, star, complete graph:** $P_n$ has $n$ vertices in a row, each joined to the next, and $n-1$ edges. The **cycle** $C_n$ with $n\ge3$ has one edge more, from the last vertex to the first. In the star $K_{1,q}$ one vertex is joined to $q$ others, and there are no other edges. In $K_n$ every two different vertices are joined.
>
> **Bipartite graph:** its vertices can be split into two sides so that each edge has one end on each side. If the sides have $p$ and $q$ vertices and all $pq$ edges between them are there, it is the **complete bipartite graph** $K_{p,q}$.
>
> **Rings and sides:** $C_n$ is bipartite exactly when $n$ is even. A graph that contains a cycle of odd length is not bipartite.
>
> **Two sums:** in a bipartite graph with $m$ edges the degrees on each side add up to $m$.
>
> **Hypercube:** the vertices of $Q_d$ are the lists of $d$ digits $0$ or $1$. Two are joined if they differ in exactly one place. $Q_d$ has $2^d$ vertices and $d\cdot2^{d-1}$ edges, and it is bipartite.
>
> **Petersen graph:** the vertices are the ten pairs from five things. Two are joined if they have nothing in common. It has $15$ edges, each degree is $3$, and there is no cycle of length $3$ or $4$.

The length of a cycle is the number of its edges. Is an odd cycle the only thing that can spoil the two sides? It is, and Chapter 10 tells why.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Path and ring | Five fingers and four gaps | Count lines without a mistake |
| Bipartite | Red hats left, white hats right | Things of two kinds |
| Odd ring | The hat for the fifth pin | Show that two colours do not work |
| Sums on both sides | "I danced with exactly three" | Compare two groups without counting them |
| Hypercube | Two copies, twins joined | Signals, and errors in them |
| Petersen | Ten watches of two | Test a rule before you believe it |

## Think about it

1. How many dots and lines has $K_{3,5}$? What degrees does it have?
2. A knight on a chessboard always jumps from a white square to a black one or the other way. Can he come back to his first square after exactly $7$ jumps?
3. In a graph each dot has degree $3$, and it can wear the hats of two colours. Can it have nine dots?

::: {.answers}
**Answers.** 1. It has $8$ dots and $15$ lines. The three dots on one side have degree $5$, and the five on the other side have degree $3$. 2. No. The squares and the jumps form a bipartite graph, and white and black are the hats. After an odd number of jumps he stands on the other colour. 3. No. With $p$ dots on one side and $q$ on the other one has $3p=3q$, so $p=q$, and the number of dots is even. The handshake lemma says the same: $9\cdot3$ is odd.
:::

## History notes

**The graph that broke a rule.** The box is named after the Danish mathematician Julius Petersen. In 1891 he published a long paper about graphs in which all degrees are equal. The graph with ten dots is not in it. It came in a later paper, in 1898, and there it stood against a claim that sounded good: if all degrees are $3$, and if the graph stays in one piece whichever line one cuts, then its lines can be painted in three colours so that no two of the same colour meet at a dot. For the ten watches it fails. No smaller graph of this kind breaks the claim.

*Source: Andries E. Brouwer, "The Petersen graph", win.tue.nl, and J. J. O'Connor and E. F. Robertson, "Julius Petersen", MacTutor, both read on 31 December 2026.*
