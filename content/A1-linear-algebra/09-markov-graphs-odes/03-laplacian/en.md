---
title: The Bridges That Grumbled
form: 2
quote: "Each of us is the mainland. Kindly let us know by Friday whether the other three islands will ever be warm."
by: "The Council, in a letter signed by all four islands"
---

The city has a river, and in the river there are four islands, and on each of them the people will tell you that theirs is the mainland. They are called Heron, Goose, Reed and Onion. Five bridges join them. Every bridge has been opened with a speech about joining the outer islands to the shore.

The engineer who bought the newspaper was called Rowan. Rowan looked after the bridges, and wore a plumb line round the neck, as other people wear a chain, to see at any moment which way was down. That winter Rowan had a new duty. There is a bathhouse on each island, and only the one on Heron had a stove. On the opening day the stove was lit once. The water on Heron stood at $80$ degrees, and nobody could get in. On the other three islands it stood at $20$, and nobody wanted to.

Under each bridge there was a pipe, so that heat could pass from one bath to the other. The Council of the four mainlands sent Rowan a letter with one question. Would all the baths become equally warm? The answer was wanted by Friday.

It was Thursday, and it takes a week to look into every pipe. But Rowan had the newspaper with Alice's drawing in it, four dots and five lines, and went to ask her what one could learn from it.

## A map without water

First they looked at what the drawing left out. It did not show how long the bridges were, or how large the islands, or where the river ran. One could pull the dots about on the paper and bend the lines. As long as each line still joined the same two dots, it was the same map for the heat.

![Figure 1. The river and two drawings of it. All three say the same: which island is joined to which.](figs/01-en.svg)

Such a drawing is called a **graph**. A dot is a **vertex** and a line is an **edge**. This is the second thing in mathematics with the name of graph, and it has nothing to do with the curve of a function.

Alice wrote the graph into tables, with new letters. The first one, $A$, has a $1$ where two islands are joined and a $0$ where they are not. It is called the **adjacency matrix**, and adjacent is a long word for next door. The second one, $D$, has numbers only on its main diagonal: how many bridges each island has. This number is the **degree** of the vertex. Then she took the first table from the second,

$$L=D-A,$$

and this is the **Laplacian matrix** of the graph.

![Figure 2. The matrices D, A and L of the four islands. In L each island has its number of bridges, and −1 for each neighbour.](figs/02-en.svg)

Rowan did not see why anybody should want to subtract neighbours from bridges. Alice put the four temperatures in a column, called it $\mathbf u$, and multiplied:

$$L\mathbf u=\begin{pmatrix}3&-1&-1&-1\\-1&2&0&-1\\-1&0&2&-1\\-1&-1&-1&3\end{pmatrix}\begin{pmatrix}80\\20\\20\\20\end{pmatrix}=\begin{pmatrix}180\\-60\\-60\\-60\end{pmatrix}.$$

## What a cold bath feels

Look at the row of Goose. It says two times its own temperature, minus that of Heron, minus that of Onion. Two times itself is once for each bridge, so one can share it out:

$$2\cdot20-80-20=(20-80)+(20-20)=-60.$$

So the row adds up the differences between a bath and its neighbours, one for each bridge. That is what the subtraction was for. A bath feels nothing of the city except these differences. Heron is $60$ degrees warmer than each of three neighbours, so its number is $180$, and it loses heat. The others have $-60$, and they gain.

Rowan knew the pipes. In a quarter of an hour, one tenth of the difference across a bridge passes over it. So Heron loses $18$ degrees, each of the others gains $6$, and Alice could write one round as

$$\mathbf u_{\text{new}}=\mathbf u-\tfrac1{10}L\mathbf u.$$

| Round | Heron | Goose | Reed | Onion | Mean |
|---:|---:|---:|---:|---:|---:|
| 0 | 80.0 | 20.0 | 20.0 | 20.0 | 35 |
| 1 | 62.0 | 26.0 | 26.0 | 26.0 | 35 |
| 2 | 51.2 | 29.6 | 29.6 | 29.6 | 35 |
| 5 | 38.5 | 33.8 | 33.8 | 33.8 | 35 |
| 10 | 35.3 | 34.9 | 34.9 | 34.9 | 35 |

The mean never changes, because what one end of a pipe loses is just what the other end gains. (The four baths are equally large.) This is an old acquaintance. The matrix $I-\tfrac1{10}L$, where $I$ is the matrix that leaves everything as it is, has no negative numbers and columns that add up to $1$. A degree of heat goes about in the city just as Arthur did, and here the steady state is $35$ in each bath.

One must not take too large a step. With $1$ in the place of $\tfrac1{10}$, Heron would lose $180$ degrees in one round and stand at $-100$, which is not a bath. The rule is good for short rounds.

![Figure 3. The four baths at the start, after one round and after five rounds. The dashed line is the mean.](figs/03-en.svg)

## The complaint of a bridge

On Thursday night Rowan could not sleep, and walked over the bridges with one ear on the railing. The bridge from Heron to Goose was grumbling. So was the bridge to Reed, and so was the bridge to Onion. The other two were asleep.

::: {.verse}
**The Complaint of the Bridge**

| "One foot is hot, the other cool,
|     And both of them are mine.
| To sleep like this I'd be a fool,
|     So here I creak and whine.
|
| Let both be hot, let both be cold,
|     I do not mind which way.
| But while they differ, I shall scold
|     And grumble night and day."
:::

A bridge does not care how warm the city is. It minds only the difference between its two ends, and it minds a large one much more than a small one: it grumbles with the square of the difference. The bridge from Heron to Goose grumbled $(80-20)^2=3600$. The bridge from Goose to Onion grumbled $0$. All together it was $10{,}800$, and one round later only $3888$.

![Figure 4. How loud each bridge grumbles, at the start and one round later. A bridge between two equal baths is silent.](figs/04-en.svg)

This noise has a short formula, and it is the reason why $L$ is so useful:

$$\mathbf u^{\mathsf T}L\mathbf u=\text{the sum of }(u_i-u_j)^2\text{ over all edges}.$$

The raised $\mathsf T$ lays the column $\mathbf u$ down as a row. So on the left each number of $L\mathbf u$ is multiplied by the temperature of its island, and the four products are added: $80\cdot180-3\cdot20\cdot60=10{,}800$.

Why is this the noise of the bridges? Watch one bridge between $i$ and $j$. In $L\mathbf u$ it puts $u_i-u_j$ in the place of the island $i$, and $u_j-u_i$ in the place of the island $j$. Now multiply the first by $u_i$ and the second by $u_j$ and add. The result is $(u_i-u_j)^2$. Each bridge does the same.

One can also give each bridge its own row, with $1$ at one end and $-1$ at the other. This table is the **incidence matrix** $B$. Then $B\mathbf u$ is the list of the differences:

$$B\mathbf u=\begin{pmatrix}1&-1&0&0\\1&0&-1&0\\1&0&0&-1\\0&1&0&-1\\0&0&1&-1\end{pmatrix}\begin{pmatrix}80\\20\\20\\20\end{pmatrix}=\begin{pmatrix}60\\60\\60\\0\\0\end{pmatrix}.$$

The noise is the sum of their squares, and $L=B^{\mathsf T}B$. It makes no difference which end gets the $1$, because a square forgets the sign. That is why the printer could leave out the arrowheads.

## Six bridges that were not enough

A sum of squares is never negative, and it is $0$ only if every single square is $0$. So the city is silent only when the two ends of each bridge are equally warm. Then two baths that are joined are equal, and so are the neighbours of the neighbours, and so on as far as one can walk. And as long as one bridge grumbles, heat goes over it, and with short rounds the noise falls. (The next section shows why.) This is the answer to the question about the baths. If one can walk from each island to every other, all the baths come as near as one likes to one temperature. If one cannot, each part comes near to a temperature of its own.

"Then it is all right," said Oliver. "There are plenty of bridges, and plenty of bridges make a city hang together."

Rowan showed him a plan for six more islands, up the river. It had six bridges.

![Figure 5. Six bridges in two rings of three, and five bridges in a row. The first plan falls into two parts. The other plans in the table below are not drawn.](figs/05-en.svg)

In the first plan, a bath of $80$ degrees on the first island warms its own ring to $40$, and the three others stay at $20$ for ever. The second plan has one bridge less, and it holds together. Six islands need at least five bridges, but it also matters where they stand.

The parts of a graph that hang together are called its **connected components**. And the matrix can count them. $L\mathbf u=\mathbf 0$ means a city at rest, and at rest each part may choose its own temperature, but only one. So there are as many free choices as parts, or in the words of the last chapter: the eigenvalue $0$ of $L$ appears once for each part. For the two rings the eigenvalues are $0,0,3,3,3,3$. For our four islands they are $0,2,4,4$, with a single zero. Rowan could write the answer to the Council without wetting a boot.

## The bridge that everything hangs on

The first zero is always there. The second eigenvalue, $\lambda_2$, says more than yes or no. For our four islands it is $2$, and one multiplication checks it. Let Goose be one degree above the mean, Reed one degree below it, and the other two just at the mean:

$$L\begin{pmatrix}0\\1\\-1\\0\end{pmatrix}=\begin{pmatrix}0-1+1-0\\0+2-0-0\\0+0-2-0\\0-1+1+0\end{pmatrix}=\begin{pmatrix}0\\2\\-2\\0\end{pmatrix}=2\begin{pmatrix}0\\1\\-1\\0\end{pmatrix}.$$

The pattern comes back twice as large, so it is an eigenvector, and its eigenvalue is $2$. In one round $\tfrac1{10}L\mathbf u$ is taken away, which is here $\tfrac2{10}$ of the pattern. What is left is the same pattern, only smaller. Each state of the baths is the mean and a sum of such patterns (Chapter 12 tells why), and each pattern loses $\tfrac1{10}$ of its eigenvalue in each round. So the pattern of $\lambda_2$ is the slowest to disappear.

If $\lambda_2$ is small, the graph almost falls into parts. In the table the first bath starts at $80$ degrees, at the end of the row or far from the bridge between the rings, and the five others start at $20$.

| Six islands | Bridges | $\lambda_2$ | Rounds until the baths differ by less than 1 degree |
|---|---:|---:|---:|
| Two rings of three | 6 | 0 | never |
| In a row | 5 | 0.27 | 134 |
| Two rings and one bridge between them | 7 | 0.44 | 73 |
| One ring of six | 6 | 1 | 36 |
| Each joined to each | 15 | 6 | 5 |

The reason lies again in the noise. Suppose that one half of the islands is warm and the other half is cold. If a single bridge joins the two halves, only that one grumbles, so the city can be far from equal and still almost silent. If there are two such halves, the eigenvector of $\lambda_2$ points to them. In the plan with two rings and one bridge, one ring has the numbers $0.46$, $0.46$ and $0.26$, and the other has the same with a minus sign. Inside a ring the differences are at most $0.20$, but over the bridge the difference is $0.52$. That bridge is the one that Rowan should look at first.

![Figure 6. The eigenvector of λ₂ for two rings and one bridge. The sign changes only on the weak bridge.](figs/06-en.svg)

| Vertices | Edges | What one learns from $L$ |
|---|---|---|
| Baths | Pipes | How heat spreads, and where it cannot go |
| People | Friendships | Which groups almost keep to themselves |
| Dots of a photograph | Dots that lie side by side and look alike | Where one thing ends and the next begins |

The matrix cannot know everything. It takes every bridge to be as good as every other. If one pipe is wide and another narrow, one must write the width in the place of the $1$, and then the rest goes on as before.

## The road so far

![Figure 7. From a map to the answer. Everything goes through the difference between two neighbours.](figs/07-en.svg)

On Friday the Council had its answer: yes, at thirty-five degrees, because one can walk from each island to every other. Rowan put a poem under it, since the bridges had asked for one:

::: {.verse}
**What the Bridges Say**

| Count every bridge upon your shore,
| Take off each neighbour, nothing more.
| The row will tell you, when you're done,
| Your difference from every one.
| Now square the differences and add,
| And hear how loud a night we had.
| If we are silent, you will find
| Each part has warmth of just one kind.
| So count the noughts, and you will know
| How many parts the map can show.
| And if the next one is but small,
| A bridge or two must hold it all.
:::

One thing still troubled Rowan. The rule spoke of rounds. At each quarter of an hour the heat went over the bridges in one jump, and in between it seemed to sit down and wait. But water has no watch. What happens between two ticks of the clock?

## The mathematical secret

> **Laplacian matrix:** $L=D-A$, where $A$ is the adjacency matrix of a graph without loops and $D$ has the degrees on its main diagonal. Row $i$ of $L\mathbf u$ is the sum of $u_i-u_j$ over the neighbours $j$ of $i$.
>
> **Sum of squares:** $\mathbf u^{\mathsf T}L\mathbf u=\sum_{\{i,j\}\in E}(u_i-u_j)^2\ge0$, and $L=B^{\mathsf T}B$ for the incidence matrix $B$ with any choice of directions.
>
> **Components:** $L\mathbf u=\mathbf 0$ exactly when $\mathbf u$ has one value on each connected component. The eigenvalue $0$ appears as many times as there are components.
>
> **Second eigenvalue:** with $0=\lambda_1\le\lambda_2\le\dots\le\lambda_n$, the graph is connected exactly when $\lambda_2>0$.

The letter $E$ is the set of all edges, and the sign $\sum$ says that one adds the squares, one for each edge $\{i,j\}$. A **loop** would be a bridge from an island to itself. The eigenvalues are written in order of size, and one that appears twice is written twice.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Graph | Dots and lines, and no water | Keep only who is joined to whom |
| Laplacian $L=D-A$ | A bath that feels its neighbours | Add up the differences at each place |
| $\mathbf u^{\mathsf T}L\mathbf u$ | Bridges that grumble | Measure how uneven the whole graph is |
| Eigenvalue $0$ | Two rings, each with its own warmth | Count the parts without a walk |
| $\lambda_2$ and its vector | One bridge between a plus side and a minus side | Find the weak place, and how soon all is equal |

## Think about it

1. A plan for ten islands has a Laplacian matrix with the eigenvalue $0$ three times. How many bridges must one build at least, so that one can walk everywhere?
2. All four baths are made $10$ degrees warmer. What happens to $L\mathbf u$, and what happens to the noise?
3. Add up the numbers on the main diagonal of $L$. How does the sum tell you the number of bridges?

::: {.answers}
**Answers.** 1. Two. There are three parts, and each new bridge can join two parts into one. 2. Nothing happens to either of them. Only differences count, and all the differences are the same as before. 3. Divide it by two. The main diagonal has the degrees, and each bridge is counted at both of its ends. For the four islands $3+2+2+3=10$, and there are five bridges.
:::

## History notes

**A word that came from chemistry.** Chemists of the nineteenth century drew molecules as letters with lines between them. In February 1878 James Joseph Sylvester wrote in the journal *Nature* that certain formulas of algebra can be shown by "a graph" that is precisely the same as such a drawing of a molecule. The first whole book on graphs came much later. Dénes König published it in 1936, two hundred years after Euler's article on the seven bridges of Königsberg. In a molecule, as in Rowan's map, it only matters what is joined to what.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (G)", MacTutor.*

**A student and his currents.** Gustav Kirchhoff was still a student in Königsberg when he announced his laws of electric currents in 1845. One of them speaks of a point where several wires meet: the currents that flow into the point and the currents that flow out of it have the same sum. Put voltages on the vertices of a graph, and let the current in each wire be the difference of the voltages at its ends. Then the row of $L\mathbf u$ is the current that leaves a vertex, and the law says that it is $0$ wherever no battery is connected. In the same way, the row of Goose adds up the heat that leaves its bath.

*Source: J. J. O'Connor and E. F. Robertson, "Gustav Robert Kirchhoff", MacTutor.*
