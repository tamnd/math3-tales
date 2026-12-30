---
title: The Ruler in Oliver's Pocket
form: 2
quote: "The crow says five and I say seven. It is the same town, but the crow does not charge."
by: "The taxi driver"
---

The ruler had been in Oliver's pocket the whole week. It was of wood, thirty centimetres long, with a dent at $17$. He laid it on the counter of the empty office, as one lays down something that one has not stolen but would rather have mentioned earlier.

Alice thought of the shop with its forty kinds of string, of rubber maps, stamps, thank-you cards and round tiles. Had all this been needed only because nobody had asked Oliver to empty his pockets? He himself feared something else. He would now have to measure all of Topolia, and with each new ruler there would be a new country. Does another ruler make other districts? And can one tell from the districts which ruler has made them?

## A cat on a string

They tried it on the meadow behind the office. Oliver put a peg into the ground, and Alice tied Euclid, the cat, to it with a string of length $5$. Now one must know that Euclid never pulls a string tight. It is a question of dignity. He goes as near to the end as he likes, and there he sits down and looks as if he had wanted to sit there anyway.

So his lawn consists of all points whose distance from the peg is *smaller* than $5$. The circle itself does not belong to it. Such a lawn is called an **open ball**, also if it is flat. With peg $x$ and string $r$ one writes $B_r(x)$.

Has each point of the lawn room round it? Let Euclid sit at distance $3$ from the peg. Put a second peg there, with a string of length $2$. How far from the first peg can he get now? First $3$, then less than $2$, together less than $5$. So the whole small lawn lies in the large one.

![Figure 1. The lawn with string 5. Euclid sits at distance 3, and the lawn with string 2 round him stays inside. The edges are dashed, since they do not belong to the lawns.](figs/01-en.svg)

In general, a string of length $r-d$ is left at distance $d$. The nearer he sits to the edge, the shorter it is, but it is never zero. This is the room that we have talked about since the first day without being able to say how much of it there is.

::: {.verse}
**Euclid on Strings**

| A dog will run until the cord
|     Goes tight, and then he barks.
| I never pull. I'd soon be bored.
|     I stroll, and leave no marks.
|
| So where I walk there is no last,
|     No outermost, no rim.
| A dog may have his edge, held fast.
|     I do not envy him.
:::

## The balls are tiles

Now we make districts with the ruler. **A set is open if each of its points has an open ball round it that lies in the set.** In other words, the box of tiles contains all lawns, with all pegs and all strings. Is it a good box?

Each point lies on some lawn, for one may put the peg there. And if a point lies on two lawns, one of the strings leaves it room $2$, for instance, and the other room $\frac12$. A string of length $\frac12$ stays in both. One takes the shorter one. So the second demand holds, and all three laws come out. This is also the reason why the third law speaks of two districts and not of infinitely many. Among finitely many strings there is a shortest one. Among strings of the lengths $1,\frac12,\frac13$ and so on there is none, and no length above zero is left for all of them.

The topology that one gets in this way on the road, on the wall and in the room is the **usual topology**. It works even where one cannot look. A point of $\mathbb R^n$ is a list of $n$ numbers, for example the temperatures of $n$ rooms. One takes the $n$ differences, squares them, adds them up and takes the root. That is its distance, and the lawns come by themselves. All that we said about the road and the wall this week was said about this topology.

The other words of the week can be measured now too. A point is disturbed by a set, and so belongs to its closure, if each string round the point reaches the set, however short it is. Take the points of the circle at distance $5$ from the peg. Euclid never stands there. But each string that begins on the circle reaches into his lawn. So the closure of the lawn is the lawn together with the circle, and the circle is its boundary.

## A timetable is no ruler

What did we use of the ruler? Only that the way over Euclid's seat is not shorter than the straight way. That seems to go without saying. Oliver took the timetable of the Topolian railway from the wall. From A to B the train needs one hour, from B to C half an hour. From A to C there is also a direct train. It takes ten hours, but one does not have to change.

Take the timetable as a ruler. The ball round A with $2$ hours consists of A and B. B is $1$ hour away, so $1$ hour should be left. But the ball round B with $1$ hour contains C, and C is not in the first ball at all.

With three stations this does no harm yet, for a quarter of an hour round B reaches nothing but B. But let there be more halts behind B, at a third of an hour, at a quarter, at a fifth and so on, and from A to each of them only a direct train of ten hours. Now every string round B, however short, reaches some halt, and none of the halts is in the ball round A. So B has no room in this ball, and the ball is not open.

![Figure 2. Two hours round A reach only A and B. Each string round B, however short, reaches a halt that is ten hours from A. So the ball round A is not open.](figs/02-en.svg)

So one asks three things of a ruler. Two different points never have the distance $0$, and each point has it from itself. There and back are equally far. And **a detour is never shorter than the direct way.** The last one is the **triangle inequality**, and a ruler that obeys all three is called a **metric**. Each metric makes districts by its balls, on whatever set it is given.

## A crow, a taxi and a crane

There are many such rulers. From the peg to a point that lies $3$ to the right and $4$ up, a crow flies the length $\sqrt{9+16}=5$. A taxi has to follow the streets and drives $3+4=7$. A crane in the harbour moves along and across at the same time, and it is there when the longer of the two ways is done. For the crane it is $4$.

| Ruler | From $(0,0)$ to $(3,4)$ | Euclid's lawn |
|---|---:|---|
| crow | $5$ | a disc |
| taxi | $7$ | a square on its tip |
| crane | $4$ | a square with level sides |

Euclid inspected the square lawn that he had got from an ordinary string, and sat down in a corner, not in the tip itself of course. This was the point that Oliver had been afraid of. Three rulers, three shapes of tiles. Are there three countries?

We know since the builder's cart how to see this. In each tile of one box one needs, round each point, a tile of the other one. Wherever Euclid sits on a lawn, a smaller lawn of the same ruler with its peg at his seat lies inside. So it is enough to compare lawns that have the same peg.

The crane never needs more than the crow, the crow never more than the taxi, and the taxi never more than twice the crane, for two ways together are at most twice the longer one. Here this reads $4\leq5\leq7\leq8$. Now give all of them a string of length $r$. A point that is nearer than $r$ for the taxi is nearer than $r$ for the crow, and what is so for the crow is so for the crane. So the taxi's lawn lies in the crow's, and the crow's in the crane's. And a point that is nearer than $r$ for the crane is nearer than $2r$ for the taxi. So the taxi's lawn with string $2r$ holds them all, and in each lawn of one ruler there lies one of each other ruler. **Three rulers, and one list of districts.**

![Figure 3. Left: three ways to the point (3, 4). Right: the lawns with the same string lie in each other, and the largest one lies in the taxi's lawn with a string twice as long.](figs/03-en.svg)

This is of use each day. To check whether something arrives, one may take the ruler with which one can calculate best. A walk in $\mathbb R^n$ converges to $x$ exactly when its distance from $x$ becomes smaller than each length above zero, and stays so. With the crane's ruler one sees at once that this happens exactly when each of its $n$ numbers arrives, for the crane looks only at the largest of the $n$ differences. On the wall in the office it was the same: first right and left, then up and down.

## Two odd rulers

One must not believe that all rulers agree. At the station hangs one that knows only two answers, $0$ for "here" and $1$ for "elsewhere". It is a metric. A detour that leaves home and goes on costs at least $1$, and the direct way never costs more. With a string of length $\frac12$, Euclid reaches nothing but the peg. So each single point is a district, and this ruler gives the discrete topology. It is another list than the crow's.

Then there is Oliver's own ruler. It ends at $30$. What is farther away he calls $30$, for his ruler cannot say more. So the office is $30$ away, the station too, and also the moon. This is a metric as well, and Oliver was a little ashamed of it. But look at the lawns. For strings up to $30$ they are the crow's lawns, and a district needs only short strings. **So Oliver's ruler gives the usual topology, although nothing in the world is farther than $30$ from anything.**

![Figure 4. According to Oliver's ruler all these things are at most 30 away. The small lawns are the same as the crow's.](figs/04-en.svg)

So we see what gets lost. If the districts are the same for both rulers, no question about districts can find out whether a meadow is large or small. "This set is bounded", that is, it fits on a lawn with some string, is a sentence about the ruler. "This set is open" is a sentence about the list.

| Question | Needs the ruler | The list is enough |
|---|:---:|:---:|
| How far is it to the station? | yes | |
| Does the set fit on one lawn? | yes | |
| Is the set open, or closed? | | yes |
| What are its interior, its closure and its boundary? | | yes |
| Does this walk arrive? | | yes |

::: {.verse}
**Oliver's Ruler**

| My ruler stops at thirty flat,
|     And there I put my thumb.
| The moon, the town, the neighbour's cat,
|     To thirty they all come.
|
| It shrank the world. And yet, I found,
|     No district was offended.
| They only ask what lies around,
|     And not where all is ended.
:::

## Towns without a ruler

And could one have measured the other towns of this week, if only the ruler had come out earlier? A space whose list comes from some metric is called **metrizable**. The road is, and the discrete towns are. Even the queue with the lady is. Put number $n$ on the road at $\frac1n$ and the lady at $0$. Then each number has a string that reaches nobody else, and each string round the lady reaches everybody from some number on.

For a town with finitely many houses we know the answer since the first day. A string as long as the smallest distance reaches no second house, so with a ruler the town is discrete. The trumpeter's town, the lane behind the garden and the town of the twelve houses are not, so no ruler whatever makes their lists.

The street without end has none either. If two points have distance $d$, two strings of length $\frac d2$ give two lawns that share nothing. A walk cannot stay on both. With a ruler, therefore, a walk has at most one limit, and Oliver's walk along the street had all of them.

![Figure 5. Left: with a string as long as the smallest distance no lawn holds a second house. Right: two points at distance $d$ have two lawns that share nothing.](figs/05-en.svg)

Whoever starts with a ruler never gets to see these towns. For that a week without one was not too long.

## The road so far

![Figure 6. From the pocket to the towns that no ruler has made.](figs/06-en.svg)

So a ruler makes districts, but the districts do not tell which ruler it was. It may have been the crow, the taxi, the crane or the piece of wood in Oliver's pocket. Oliver looked for another use for the thing. When they went home, Euclid's string was tied to a wooden ruler that stood upright in the meadow, in the ground up to the dent at $17$. It made a good peg. Alice carried the rest of the things under her arm, string, scissors, a balloon and some coins. Can one try all this at the kitchen table?

## The mathematical secret

> **Metric:** a function $d$ that gives a number $d(x,y)\geq0$ to each two points of $X$, with (1) $d(x,y)=0$ exactly when $x=y$, (2) $d(x,y)=d(y,x)$, (3) $d(x,z)\leq d(x,y)+d(y,z)$.
>
> **Its topology:** the balls $B_r(x)=\{y:d(x,y)<r\}$ with $r>0$ are a basis. $U$ is open exactly when for each $x\in U$ there is an $r>0$ with $B_r(x)\subseteq U$. The reason is $B_{r-d(x,y)}(y)\subseteq B_r(x)$ for $y\in B_r(x)$.
>
> **The usual topology of $\mathbb R^n$** comes from $d_2(x,y)=\sqrt{(x_1-y_1)^2+\dots+(x_n-y_n)^2}$. The rulers $d_1(x,y)=|x_1-y_1|+\dots+|x_n-y_n|$ and $d_\infty(x,y)=\max_i|x_i-y_i|$ give the same topology, for $d_\infty\leq d_2\leq d_1\leq n\,d_\infty$. So the open cubes, products of $n$ open intervals of the same length, are a basis too.
>
> **Two rulers more:** $d(x,y)=1$ for all $x\ne y$ gives the discrete topology. For each metric $d$ and each $c>0$, the metric $\min(d,c)$ gives the same topology as $d$. So "bounded" is no topological property.
>
> **Metrizable:** a topology that comes from some metric. A finite space is metrizable only if it is discrete. In a metrizable space, a sequence has at most one limit.

The sign $|x_1-y_1|$ is the difference without its minus sign, $\max$ means the largest and $\min$ the smallest of the numbers. The small numbers $1$, $2$ and $\infty$ at the $d$ are only names. The taxi is $d_1$, the crow $d_2$ and the crane $d_\infty$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Open ball | A cat that never pulls the string tight | A tile made by a ruler |
| Room that is left | String $5$, seat at $3$, string $2$ | To see that balls are open |
| Triangle inequality | A direct train that takes ten hours | To be sure that each ball is open |
| Three rulers | Crow, taxi, crane: $5$, $7$, $4$ | To calculate with the best one |
| Cut ruler | The moon is $30$ away | To see that the list forgets size |
| Metrizable | A town and the question for its ruler | To know which towns are new |

## Think about it

1. On the wall, take all points $(x,y)$ with $x>0$. How long may the string round $(1,5)$ be at most, so that Euclid stays in the set? How long is it round a point $(x,y)$ of the set? Is the set open?
2. Somebody has only strings of length $1,\frac12,\frac13,\frac14$ and so on. Are the balls with these strings and all pegs a good box for the usual topology?
3. Take Oliver's ruler that ends at $30$. What is the ball round the peg with string $30$, and what is it with string $31$?

::: {.answers}
**Answers.** 1. At most $1$, since the line $x=0$ is $1$ away. Round $(x,y)$ the string $x$ will do, and it is longer than zero. So each point has a ball in the set, and the set is open. 2. Yes. In each ball round $y$ with some string $r$ there is one of these strings, for one of the numbers $\frac1n$ is smaller than $r$. So each district has round each of its points a ball from this box. 3. With $30$ it is the crow's ball with string $30$. With $31$ it is everything, because no distance is larger than $30$.
:::

## History notes

**Closed spheres and open ones.** In 1899 René Baire wrote about a full ball in space, once with its surface and once without it. He called the first one a closed sphere and the second one an open sphere. The difference that mattered to him was not the surface but this: round each point of the open sphere there is a smaller sphere that belongs wholly to the open one. Then he called every set with this property an open domain. In 1906 Maurice Fréchet carried the ruler to all sorts of sets in his doctoral thesis. The name "metric space" is due to Hausdorff. Baire's sentence is the one that Euclid has shown us on his string.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (O)", and J. J. O'Connor and E. F. Robertson, "René Maurice Fréchet", MacTutor.*
