---
title: Rulers for the Kitchen
form: 2
quote: "White: yes. Fine: yes. So they put it in writing that I am the sugar."
by: "The jar of salt, letter of protest"
---

Behind Nagata's shop there was a kitchen, and it was the only room in the house in which nothing was measured. He cooked by smell. Oliver, who had his school ruler back, had come to say goodbye. He asked how long the spaghetti was, and there was a silence.

"One can do all of it with what stands here," said Alice.

So they cleared the table. There was squared paper from the shop, a box of sugar lumps, a shelf with jars, and a string of lamps that had been left over from a palace. This page tells you what they did, so that you can do it too.

## The laboratory

### First experiment: three rulers and a box of sugar

You need squared paper with large squares and a box of sugar lumps, or dry beans. Mark one crossing of the lines. This is the bakery. The crow, the postman and the crane from the first tale each lay a ball around it, one after the other. Each of them puts a lump on every crossing that is at most $3$ squares away by his own ruler.

- The postman counts the squares along the lines, to the side and up together.
- The crane takes the greater of the two numbers.
- The crow lays a paper strip over the sheet. For him the crossing $2$ to the side and $2$ up is $\sqrt8\approx2.83$ away, so it gets a lump. The crossing $3$ to the side and $1$ up is $\sqrt{10}\approx3.16$ away and gets none.

Guess first: who needs the most sugar, and how much more than the others?

| At most this far away | Postman $d_1$ | Crow $d_2$ | Crane $d_\infty$ |
|---:|---:|---:|---:|
| 3 | 25 | 29 | 49 |
| 10 | 221 | 317 | 441 |

![Figure 1. The three balls of radius 3 in sugar. The middle lump is the bakery. A solid edge belongs to the ball, because here "at most 3" counts.](figs/01-en.svg)

Do not clear the table yet. Each crossing that has a lump of the postman gets one from the crow, and each that has one from the crow gets one from the crane. Then let the postman go up to $6$. He now needs $85$ lumps, and all $49$ crossings of the crane are among his. This is the chain $d_\infty\le d_2\le d_1\le2d_\infty$ in sugar. It works in the same way for each radius $r$, however small: the ball of the crane with half the radius lies in the ball of the postman, that one in the ball of the crow, and that one in the ball of the crane. So inside each ball of one ruler there is a ball of each of the others, and they agree about what is open. (These balls of sugar include their edge, "at most $r$", and those in the tales did not, "nearer than $r$". For the open sets this makes no difference, because a ball without its edge lies in the ball with it, and that one lies in each larger ball without its edge.)

### Second experiment: how far is salt from sugar?

You need four things from the kitchen and a pencil. Nagata's shelf had salt, sugar, flour and lentils. No tape can say how far salt is from sugar. So make a ruler as Urysohn did, from pictures of the city. A question with a mark from $0$ to $1$ is such a picture. Their first question was "Is it white?" and their second "Is it fine?". The first has the weight $\frac12$, the second $\frac14$.

With these two questions salt and sugar have the same marks, and their distance is $0$. That is forbidden for two different things. Each cook who has ever mixed them up agrees. So a third question was needed, with the weight $\frac18$: "Is it sweet?"

| Question | Weight | Salt | Sugar | Flour | Lentils |
|---|---:|---:|---:|---:|---:|
| White? | 1/2 | 1 | 1 | 1 | 0 |
| Fine? | 1/4 | 0.5 | 0.5 | 1 | 0 |
| Sweet? | 1/8 | 0 | 1 | 0 | 0 |

From salt to flour it is $\frac12\cdot0+\frac14\cdot0.5+\frac18\cdot0=\frac18$, and from salt to sugar it is $\frac18$ as well. The lentils live far out.

![Figure 2. The kitchen after three questions. The numbers are the distances, and the map is not to scale. Below each name stand its three marks. From sugar to flour it is just as far as over salt.](figs/02-en.svg)

Now ask your own questions about your own shelf, until no two things have the distance $0$. Then change the order. If one asks "Is it sweet?" first, salt and sugar are $\frac12$ apart instead of $\frac18$. Which order is the right one? That depends on what you are cooking, and none is wrong. For four things each such ruler gives the same open sets: every set is open. With infinitely many things one must look more closely, and that is what the two tests are for.

### Third experiment: two corridors

You need playing cards. Two rows, one below the other, are two corridors of the palace in which each room has one lamp. A card with its face up is a lamp that is on. Lay eight cards for the upper corridor: up, down, up, up, down, down, up, down. Lay the same eight below them. The corridors go on without end, so put down one more card, the "rest", for all the lamps after the eighth. Write "right" on one side of it and "wrong" on the other, and begin with "right".

A lamp in the lower corridor is *right* if it is like the lamp above it, otherwise it is *wrong*. The distance of the corridors is the sum of the weights of the wrong lamps, $\frac12$ for the first, $\frac14$ for the second, and so on. *Make the distance smaller than $\frac14$ with as few right lamps as possible.* Guess first how many lamps must be right. Is it a finite number at all?

::: {.play #two-corridors}
![Figure 3. The upper corridor never changes. In the lower one the lamps 1, 4 and 8 are right, and all others are wrong, also those after the eighth. The distance is 111/256, and that is too much.](figs/03-en.svg)

On paper: the upper row stays as it lies. In the lower row turn any cards you like, also the "rest", and add the weights of the wrong lamps. If the "rest" shows "wrong", all lamps after the eighth are wrong, and together they weigh $\frac1{256}$, just as much as lamp $8$ alone.
:::

These are the cases:

| What is wrong | Distance | Smaller than 1/4? |
|---|---|---|
| Only lamp 1 | $\frac12$ | no |
| Only lamp 2 | $\frac14$ | no, it is equal |
| All lamps from the third on | $\frac18+\frac1{16}+\cdots=\frac14$ | no, it is equal |
| All lamps from the third on, but lamp 8 is right | $\frac14-\frac1{256}=\frac{63}{256}$ | yes, with three right lamps |
| All lamps from the fourth on | $\frac18$ | yes, also with three right lamps |

So the first two lamps must be right, and of all the others one more, whichever you like. Infinitely many lamps may be wrong. All lamps from the third on weigh together exactly as much as the second lamp alone. All of them wrong is exactly $\frac14$, so one of them must be right to get below it.

## Puzzles

Puzzles 1 and 2 need the first tale, puzzle 3 the second, puzzle 4 the third and puzzle 5 the fourth. Puzzle 6 needs the fifth, and the last two go through the whole chapter.

1. A church stands $6$ blocks east and $8$ blocks north of the bakery. How far is it for the crow, the postman and the crane? Name a place for which all three say the same.
2. Oliver measures two houses on a street by the square of the difference of their numbers: $d(x,y)=(x-y)^2$. Which promise of a metric is broken?
3. On a shelf stand eight things. You may ask only questions with the answers yes $=1$ and no $=0$. How many questions do you need at least, so that no two things have the distance $0$? How large can a distance be then, if the weights are $\frac12,\frac14,\frac18,\dots$?
4. Two corridors have the distance exactly $\frac12$. Which lamps are wrong? There are two solutions.
5. In Long Street, brigade $n$ has the district from $n$ to $n+2$ without the ends, for each whole number $n$. How many districts contain house $2.5$, and how many contain house $2$? Are the three decrees kept, if the old districts were $(-n,n)$?
6. Floor $n$ of a library comes from the balls of radius $\frac1n$. A resident has the room $0.01$ in an open set. To which floor must Nagata go, so that he is sure to find a rug that has the resident on it and does not leave the open set?
7. Does a ruler fit? Decide with the two questions on the lid. (a) A city with $100$ places in which each place alone is open. (b) A line on which only the empty set and the whole line are open. (c) A palace with rooms $1,2,3,\dots$, and in each room two stones, each of which is open alone.
8. Oliver has written four sentences into his notebook, and all four are wrong. Find a city against each of them. (a) Each city with a ruler has a countable basis. (b) Each paracompact city has a ruler. (c) Each city with a ruler is compact. (d) A city with a ruler at each door has one ruler for all.

::: {.answers}
**Answers.**

1. The crow says $\sqrt{36+64}=10$, the postman $6+8=14$, the crane $8$. All three agree about each place that is straight east, west, north or south of the bakery.
2. The promise about detours. From $0$ to $2$ it is $4$, but over $1$ it is only $1+1=2$.
3. Two questions have only four different pairs of answers, so three questions are necessary, and three are enough for $2\cdot2\cdot2=8$ things. The greatest distance is $\frac12+\frac14+\frac18=\frac78$, between two things that differ in each answer.
4. Either only lamp $1$ is wrong, or lamp $1$ is right and all the others are wrong. If lamp $1$ is wrong, it weighs $\frac12$ already, and nothing more may be added. If it is right, the others can only just reach $\frac12$ all together.
5. House $2.5$ lies in $(1,3)$ and $(2,4)$, so in two. House $2$ lies only in $(1,3)$. The decrees are kept: each house has a district, a room of $0.5$ on both sides is entered by at most three, and each new district lies in an old one if $n$ is large enough.
6. One needs $\frac2n<0.01$, so $n$ must be greater than $200$. Floor $201$ is the first for which this is certain.
7. (a) Yes. It is regular, and one floor with $100$ rugs is enough. The ruler that says $1$ fits. (b) No. A single place is not a closed set there, so the line is not regular with this list. (c) Yes, by the rule for palaces: a ruler for each room, cut at $1$, and the weights $\frac12,\frac14,\frac18,\dots$.
8. (a) The City of Hermits. (b) The two stones with the same open sets. (c) Long Street. (d) The street with two houses $0$.
:::

## The notebook of the chapter

The spaghetti had been ready for some time. While they ate, Alice wrote the chapter on one page.

| Tale | The question | What one writes down | Take care |
|---|---|---|---|
| The empty box | Does a ruler fit the city? | $d(x,y)$ with four promises, and its balls | One city has many rulers, or none |
| The paintings | Can one build a ruler from open sets? | $\sum2^{-n}\lvert f_n(x)-f_n(y)\rvert$ | It needs a regular city and a countable basis |
| The palace | One ruler for infinitely many rooms? | $\sum2^{-n}\min(d_n,1)$ | Only for rooms that one can number |
| The fire brigades | How does one avoid a crowd? | A locally finite refinement | A ruler gives paracompact, but not the other way round |
| The hermits | When exactly is there a ruler? | Regular, with a $\sigma$-locally finite basis | A ruler at each door is not enough |

::: {.verse}
**Beside the Plate**

| The postman, crow and crane each lay
|     A different kind of ball.
| Ask what is open, and they say
|     The same thing, one and all.
|
| No crowd may stand before a door,
|     Or else one cannot add.
| So lay your rugs out, floor by floor,
|     And measure, and be glad.
|
| And if a stranger wants to buy
|     A ruler for his town,
| Ask him two questions first, then try
|     To write the answers down.
:::

Nagata put the box back on the shelf. It was no longer empty, and it no longer promised too much. He dusted it, first outside and then inside. How long his spaghetti is, nobody knows to this day, because there was none left.

## The next door

Behind the last house of Topolia a path begins that belongs to another land. A sign said *Kingdom of Fractions*. On it each place is a fraction, such as $\frac75$ or $\frac{141}{100}$, and there are no other places.

Oliver had his ruler in his hand and wished to try it. He began at $1$ and went to $1.4$, then to $1.41$, to $1.414$, to $1.4142$. Each of these is a fraction, and his foot always found ground. The steps were $0.4$, then $0.01$, then $0.004$, then $0.0002$.

![Figure 4. The walk in the Kingdom of Fractions. Each line shows a short piece of the line above, ten times as large. The ring marks a spot at which there is no fraction. The step to 1.4142 is too short to be drawn here.](figs/04-en.svg)

"I am nearly there," he called.

Alice looked at the map. The square of $1.414$ is a little less than $2$, and the walk went on to the number whose square is exactly $2$. But no fraction has this square. (Shorten the fraction $\frac pq$ as far as possible. If $p^2=2q^2$, then $p$ is even, so $p^2$ can be divided by $4$, and then $q$ is even too. So one could have shortened it by $2$.) The kingdom has no place there, only fractions on both sides, as near as one likes. Oliver's ruler was a good one, and it fitted the kingdom. It just did not know that anything was missing.

What if the steps come nearer and nearer to each other, and there is no place where they arrive?
