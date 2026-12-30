---
title: The Workshop under the Roof
form: 2
---

The door of the studio stands open, and nobody is there. Victor is at the frame maker's. On the big table lie the clear sheets, the brushes, the envelope with the three greys, and nine empty tea glasses that somebody has put in a row. A note says: "Touch everything. Wash the glasses." So come in and sit down.

## The laboratory

### 1. The beetle and the outlines

This game belongs to the clear sheets. A strip runs from black, with the number $0$, to white, with the number $1$. In the first round Victor draws one outline, at $\frac12$. In the second round he halves both gaps, at $\frac14$ and $\frac34$, and so on: each round puts a new outline into the middle of each gap. On the strip sits a beetle, and the shade under it is $\frac12$, $\frac38$, $\frac58$, $\frac13$ or $0.7$.

::: {.play #hidden-beetle}
![](figs/01-en.svg)

**Which of the five beetles will one day sit exactly on an outline?** Say your guess aloud, choose a beetle, and then add the outlines round by round.

On paper it goes like this. Draw a line of $16$ centimetres and mark the beetle at its shade times $16$. Mark the middle, then the middle of the half in which the beetle sits, then the middle of that part. Write the two numbers next to the beetle after each round.
:::

This is what comes out. Read it after your guess.

| Beetle | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 |
|---|---|---|---|---|---|
| 1/2 | **on 1/2** | | | | |
| 3/8 | 0 to 1/2 | 1/4 to 1/2 | **on 3/8** | | |
| 5/8 | 1/2 to 1 | 1/2 to 3/4 | **on 5/8** | | |
| 1/3 | 0 to 1/2 | 1/4 to 1/2 | 1/4 to 3/8 | 5/16 to 3/8 | 5/16 to 11/32 |
| 0.7 | 1/2 to 1 | 1/2 to 3/4 | 5/8 to 3/4 | 11/16 to 3/4 | 11/16 to 23/32 |

Two beetles never get an outline of their own. All numbers on the sheets are fractions whose bottom number is $2$, $4$, $8$, $16$ and so on. If $\frac13$ were such a fraction, a power of $2$ would be divisible by $3$. And $0.7=\frac7{10}$ would need a power of $2$ that is divisible by $5$. But the gap round the beetle is halved in each round, so only one shade fits into all its gaps. The painting knows the shade of each place, although only few places lie on an outline.

### 2. Nine glasses of tea

You need nine glasses, a teaspoon, strong black tea that has gone cold, and water. Put the glasses in a row. Into glass 1 go $36$ spoons of tea, into glass 9 go $36$ spoons of water. The other seven are empty. Now you mix, always equal parts from two glasses into the empty one in the middle between them.

First round: $16$ spoons from glass 1 and $16$ from glass 9 into glass 5. Second round: $8$ and $8$, from the glasses 1 and 5 into glass 3, and from the glasses 5 and 9 into glass 7. Third round: $4$ and $4$ into each of the glasses 2, 4, 6 and 8, from their two neighbours. Before you begin, guess: which glass will be the fullest at the end?

![Figure 1. The nine glasses before the first round and after each round. The number is the number of spoons.](figs/02-en.svg)

| Glass | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Spoons at the end | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| Part of water | 0 | 1/8 | 1/4 | 3/8 | 1/2 | 5/8 | 3/4 | 7/8 | 1 |

None is the fullest. Glass 5 is the busiest, for it receives $32$ spoons and gives away $24$. Hold the row against a window. You have made the outlines of three rounds, with tea in place of ink: the glass in the middle has the mean of its two neighbours, and there is always room for one more glass between two others. Can you see a step between glass 8 and glass 9? After two more rounds you would have $33$ glasses, and then probably nobody could show you where the tea stops.

### 3. A number in thin layers

This one needs a friend and two sheets of paper. The friend thinks of a number between $-1$ and $1$ and writes it down. You begin with the sum $0$, and you know that at most $1$ is missing. This $1$ is your **bound**. In each round you name a third of the bound and ask: is at least this much missing upwards, or at least this much downwards, or neither? For "upwards" you add the third to your sum, for "downwards" you take it away, for "neither" you do nothing. Then multiply the bound by $\frac23$, and the next round begins.

With the number $0.8$ it goes like this. The numbers are rounded.

| Round | A third of the bound | Answer | Your sum | Still missing | New bound |
|---:|---:|---|---:|---:|---:|
| 1 | 0.333 | upwards | 0.333 | 0.467 | 0.667 |
| 2 | 0.222 | upwards | 0.556 | 0.244 | 0.444 |
| 3 | 0.148 | upwards | 0.704 | 0.096 | 0.296 |
| 4 | 0.099 | neither | 0.704 | 0.096 | 0.198 |
| 5 | 0.066 | upwards | 0.770 | 0.030 | 0.132 |

![Figure 2. The first round. Whatever the answer is, what is missing afterwards is at most 2/3.](figs/03-en.svg)

How many rounds are needed until you are certainly less than $0.01$ away? Twelve, because $\left(\frac23\right)^{11}$ is still a little more than $0.01$, and $\left(\frac23\right)^{12}$ is about $0.008$. Now think of a friend at each place of a canvas, each one with his own number, and of all of them answering at once. Then your sums are the thin coats of the picture with the white hole. Tietze's coats play this game everywhere at the same time.

## Puzzles

The first four are quick. Puzzles 5 and 8 look easy and want a second look.

1. A road goes from $0$ to $6$. Black is everything up to $1$, white is everything from $4$ on. In between, the shade is the distance to the black part, divided by the sum of the distances to both parts. What shade has the place $2$? Where is the middle grey?
2. After how many rounds of halving do neighbouring numbers on the clear sheets differ by less than $\frac1{1000}$? How many outlines have been drawn by then?
3. On a road from $0$ to $4$ the sheet with the number $r$ covers all places before $1+2r$. What is the shade of the place $2.5$? And of the places $0.5$ and $3.5$?
4. A place on the ready part of a picture should have the shade $1$, and each coat there is as thick as it may be. How much has been put on after three coats, and how much is missing?
5. On a road from $0$ to $1$ everything is painted except the place $0$. The places $1,\frac12,\frac13,\frac14,\dots$ are black and white in turn, and between them the shade changes evenly. Can somebody paint the place $0$ so that there is no edge? Why does this not contradict Tietze?
6. Two painters have shares that add up to $1$ at each place. Three gilders have shares of their own that add up to $1$ at each place. For each painter and each gilder multiply the two shares. What is the sum of the six products?
7. Six painters with regions like those in the ballroom want to have the share $\frac16$ everywhere. What must be true of their regions?
8. The wall at the end of Lake Road is pulled down, and the road becomes a ring. Are the first two paintings enough now for a good address?
9. A world has only three houses, and each single house is a closed set. Show that here each colouring in greys is a painting without an edge.

::: {.answers}
**Answers.**

1. The distances of the place $2$ are $1$ and $2$, so the shade is $\frac1{1+2}=\frac13$. The middle grey is where both distances are equal, at $2.5$.
2. After $10$ rounds the difference is $\frac1{1024}$, and after $9$ rounds it was still $\frac1{512}$. The ten rounds have drawn $1+2+4+\dots+512=1023$ outlines.
3. The place $2.5$ lies on the outline with $1+2r=2.5$, so its shade is $\frac34$. The place $0.5$ lies on all sheets, even on the one with the number $0$, so its shade is $0$. The place $3.5$ lies on none, since the last outline is at $3$, so its shade is $1$.
4. The coats are $\frac13$, $\frac29$ and $\frac4{27}$ thick, together $\frac{19}{27}$. So $\frac8{27}$ is missing, and that is $\left(\frac23\right)^3$.
5. No. In each room round $0$, however small, there are black places and white ones, and no shade is near to both. Tietze's theorem asks for a closed set, and the painted part is not closed, because it comes arbitrarily near to $0$ and does not contain it.
6. It is $1$. The sum of all six products is the first sum times the second, so $1\cdot1$. The painters and the gilders together form a partition of unity too.
7. Each region must be the whole wall. A painter with the share $\frac16$ at every place has the whole wall as his support, and the support must lie in the region.
8. Yes. The end of the road and the gatehouse are now really near each other, so it is right that their lists are near. The same two paintings were bad for one world and are good for the other.
9. A set of one or two houses is closed, for it is made of at most two closed sets. So what is left over is open, and each single house is an open set. It is a room of its own with nobody else in it, so a painting may leap from house to house as it likes.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| How does one get from black to white if one can measure? | Distance to black, divided by the sum of both distances | Both sets must be closed and have no common point |
| And without distances? | Outlines in outlines, with the numbers $\frac12$, $\frac14$, $\frac34$ and so on (Urysohn) | The space must be normal |
| Can a picture that has been begun be completed? | Yes, in thin coats. The error shrinks by $\frac23$ each time (Tietze) | The ready part must be closed, and the colours must be numbers |
| How do many local pictures become one? | With shares that add up to $1$ | Each share stops before its region ends |
| Where does one get such shares? | Brushes first, then divide by their sum | At each place at least one brush must be at work |
| Can paintings say where a point is? | Yes, if for each point and each closed set without it there is a painting from $0$ to $1$ | Different lists alone are not enough |
| Which worlds fit into a cube? | Exactly the completely regular ones | The cube may need infinitely many directions |

::: {.verse}
**Wash the Glasses**

| Come in, the painter isn't here,
| The kettle's still half hot.
| Nine glasses stand from dark to clear.
| Sit down and touch the lot.
|
| A beetle sits between two lines,
| No line will meet its shade.
| The tea in one tall window shines
| In nine small steps we made.
|
| Then wash the glasses one by one
| And leave the brushes wet.
| The wall is full, the post is done.
| The ant is walking yet.
:::

## The next door

When Alice came back in the evening, the glasses were washed, but beside them there was still a spot of sugar. An ant was on its way to it. After one minute it was $8$ centimetres away, after two minutes $4$, after three minutes $2$. Alice wrote a small $1$, $2$ and $3$ beside the places. It would come as near as one likes, and her list would have a number for each step.

![Figure 3. The ant on its way to the sugar, with the number of each minute.](figs/04-en.svg)

"And so it is always," said Oliver. "Whoever comes nearer and nearer comes in a list. First, second, third."

Professor Abel didn't answer. He took down the flour sieve that hung beside the stove and laid it on the table, next to the ant. Then he took a finer one and laid it on top. He seemed to think that this was an objection.

Does an ant that comes nearer and nearer always need a list with the numbers $1$, $2$, $3$?
