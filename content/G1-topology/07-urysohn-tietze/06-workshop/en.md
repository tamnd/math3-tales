---
title: The Workshop under the Roof
form: 2
quote: "They draw a line and miss me. They draw a finer one and miss me again. I have not moved once."
by: "One of the five beetles on the strip"
---

The door of the studio stands open, and nobody is there. Victor is at the frame maker's. On the big table lie the clear sheets, the brushes, the envelope with the three greys, and nine empty tea glasses that somebody has put in a row. A note says: "Touch everything. Wash the glasses." So come in and sit down.

## The laboratory

### 1. The beetle and the outlines

This game belongs to the clear sheets. A strip runs from black, with the number $0$, to white, with the number $1$. In the first round Victor draws one outline, at $\frac12$. In the second round he halves both gaps, at $\frac14$ and $\frac34$, and so on: each round puts a new outline into the middle of each gap. On the strip sits one of five beetles, and the shade under it is $\frac12$, $\frac38$, $\frac58$, $\frac13$ or $0.7$.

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

Two beetles never get an outline of their own. All numbers on the sheets are fractions whose bottom number is $2$, $4$, $8$, $16$ and so on. If $\frac13$ were such a fraction, a power of $2$ would be divisible by $3$. And $0.7=\frac7{10}$ would need a power of $2$ that is divisible by $5$. But a power of $2$ is a product of twos and nothing else, so neither $3$ nor $5$ goes into it. Still, the gap round the beetle is halved in each round, so only one shade fits into all its gaps. The painting knows the shade of each place, although only few places lie on an outline.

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

This one needs a friend and two sheets of paper. The friend thinks of a number between $-1$ and $1$ and writes it down. You begin with the sum $0$, and you know that at most $1$ is missing between it and the number. This $1$ is your **bound**. In each round you tell the friend two things, your sum and a third of the bound. The friend looks at the secret number and answers "upwards" if you must add at least this third to reach it, "downwards" if you must take away at least this third, and otherwise "neither". For "upwards" you add the third to your sum, for "downwards" you take it away, for "neither" you do nothing. Then multiply the bound by $\frac23$, and the next round begins.

With the number $0.8$ it goes like this. The numbers are rounded.

| Round | A third of the bound | Answer | Your sum | Still missing | New bound |
|---:|---:|---|---:|---:|---:|
| 1 | 0.333 | upwards | 0.333 | 0.467 | 0.667 |
| 2 | 0.222 | upwards | 0.556 | 0.244 | 0.444 |
| 3 | 0.148 | upwards | 0.704 | 0.096 | 0.296 |
| 4 | 0.099 | neither | 0.704 | 0.096 | 0.198 |
| 5 | 0.066 | upwards | 0.770 | 0.030 | 0.132 |

![Figure 2. The first round. Whatever the answer is, what is missing afterwards is at most 2/3.](figs/03-en.svg)

How many rounds are needed until you are certainly less than $0.01$ away? Twelve, because $\left(\frac23\right)^{11}$ is still a little more than $0.01$, and $\left(\frac23\right)^{12}$ is about $0.008$. Now think of a friend at each place of a canvas, each one with his own number, and of all of them answering at once. What you add in a round is then one thin coat for the picture with the white hole, and your sum is the pile of all coats so far.

But one thing goes wrong. Two neighbours may have nearly the same number, $0.33$ and $0.34$. In the first round one says "neither" and the other says "upwards", and so the coat leaps from $0$ to $\frac13$ between them. That is an edge. This is why Tietze needs Urysohn's lemma. It gives a coat that has the full third in the two outer thirds of Figure 2 and goes from one to the other without an edge in the middle third.

## Puzzles

The first four are quick. Puzzles 5 and 8 want a second look.

1. A road goes from $0$ to $6$. Black is everything up to $1$, white is everything from $4$ on. In between, the shade is the distance to the black part, divided by the sum of the distances to both parts. What shade has the place $2$? Where is the middle grey?
2. After how many rounds of halving do neighbouring numbers on the clear sheets differ by less than $\frac1{1000}$? How many outlines have been drawn by then?
3. On a road from $0$ to $4$ the sheet with the number $r$ covers all places before $1+2r$. What is the shade of the place $2.5$? And of the places $0.5$ and $3.5$?
4. A picture is completed in thin coats. The first coat is $\frac13$ thick, and each further coat is $\frac23$ as thick as the one before. A place should get the number $1$ and gets each coat in its full thickness. How much has been put on after three coats, and how much is missing?
5. In a normal world each single place is a closed set. Of a picture only two places are ready, one with the shade $0.2$ and one with the shade $0.9$. Complete it without an edge, with one painting of Urysohn and without any coats.
6. Two painters have shares that add up to $1$ at each place. Three gilders have shares of their own that add up to $1$ at each place. For each painter and each gilder multiply the two shares. What is the sum of the six products?
7. Six painters with regions like those in the ballroom want to have the share $\frac16$ everywhere. What must be true of their regions?
8. The wall at the end of Lake Road is pulled down, and the road becomes a ring. Are the first two paintings enough now for a good address?
9. A world has only three houses, and each single house is a closed set. Show that here each colouring in greys is a painting without an edge.

::: {.answers}
**Answers.**

1. The distances of the place $2$ are $1$ and $2$, so the shade is $\frac1{1+2}=\frac13$. The middle grey is where both distances are equal, at $2.5$.
2. After $10$ rounds the difference is $\frac1{1024}$, and after $9$ rounds it was still $\frac1{512}$. The ten rounds have drawn $1+2+4+\dots+512=1023$ outlines.
3. The place $2.5$ lies on the outline with $1+2r=2.5$, so its shade is $\frac34$. The place $0.5$ lies on all sheets, however small their number is, so its shade is $0$. The place $3.5$ lies on none, since the last outline is at $3$, so its shade is $1$.
4. The coats are $\frac13$, $\frac29$ and $\frac4{27}$ thick, together $\frac{19}{27}$. So $\frac8{27}$ is missing, and that is $\left(\frac23\right)^3$.
5. The two places are closed sets without a common point. So the lemma gives a painting $f$ with $0$ at the first place and $1$ at the second. Take $0.2+0.7\cdot f$. That is $0.2$ at the first place and $0.9$ at the second, it stays between these two numbers everywhere, and it has no edge, since $f$ has none.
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
| Can a picture that has been begun be completed? | Yes, in thin coats. Each coat shrinks the error to at most $\frac23$ of what it was (Tietze) | The ready part must be closed, and the colours must be numbers |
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
| The day's not over yet.
:::

## The next door

When Alice came back in the evening, the glasses were washed, but beside them lay a few grains of sugar. An ant was on its way to them. After one minute it was $8$ centimetres away, after two minutes $4$, after three minutes $2$, after four minutes $1$. Alice wrote a small $1$, $2$, $3$ and $4$ beside the places. The ant would come as near as one likes, and her list would have a number for each step.

![Figure 3. The ant on its way to the sugar, with the number of each minute.](figs/04-en.svg)

"And so it is always," said Oliver. "Whoever comes nearer and nearer comes in a list. First, second, third."

Professor Abel didn't answer. He took down the flour sieve that hung beside the stove and laid it on the table, next to the ant. Then he put a finer one beside it, and then the tea strainer, which was finer still. "These get finer and finer too," he said. "But I see no numbers on them."

Does an ant that comes nearer and nearer always need a list with the numbers $1$, $2$, $3$?
