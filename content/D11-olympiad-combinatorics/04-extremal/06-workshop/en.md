---
title: The Workshop under the Mast
form: 2
quote: "Please return everything that is wet, and everything that was yours to begin with."
by: "Notice on the door of the hall of the mast"
---

The round table has been pushed against the wall, and the hammocks are in use, so please work quietly. On the table lie the things that the chapter has left behind: coins for people, matches for throws, chalk, and a ball of string with a knot in it. In each experiment there is a question before the answer. Say your guess aloud before you begin. What came out for us stands after the puzzles.

## The laboratory

### First experiment: how many throws at one coin?

You need seven coins of the same kind, some matches, a sheet of paper, and a strip of paper for measuring. Each coin is a person who throws at the nearest one, as in tale 4.3. Distances are measured from middle to middle, and no two distances may be equal. From each coin you lay a match that points at its nearest neighbour.

With an odd number of coins somebody always stays dry. Now turn the question round. One coin lies in the middle of the paper, and it is to get as many throws as possible. Two or three matches are easy. How many can you get? Try it with five coins round the middle before you take a seventh one.

![Figure 1. Three coins already throw at the coin in the middle. Is there room for a fourth one, a fifth, a sixth?](figs/01-en.svg)

If it does not work, look for the two outer coins that lie closest to each other as seen from the middle. What does the farther one of these two do?

### Second experiment: stuck on purpose

Copy the net of Figure 2 with a pencil. It has ten places, and three lines come together at each of them. Put a small coin on a place and push it along the lines. Cross out each place that it leaves, for it may not come back there. Sooner or later it is stuck, because all lines lead back to places where it has been.

![Figure 2. Ten places and fifteen lines. Three lines come together at each place, and no lines cross.](figs/02-en.svg)

In the words of tale 4.2 a net is a graph, its places are the vertices and its lines are the edges.

Two people can play it with two copies. One wants to be stuck as soon as possible, the other as late as possible. After how many places is the first one stuck, and how many does the second one reach? Count the start as well. Then look at the last place. Three lines end there. Which of them leads back farthest along your walk? This line closes a ring. Go round it. How small can this ring be? The net has rings of three places, for example K, L, P. Will you ever get one of these?

### Third experiment: eight hooks

On this wall there are four red hooks and four blue ones, and no three of them are in one line. Each red hook has a string to a blue one, as in tale 4.5. We begin with $1$ to C, $2$ to D, $3$ to B and $4$ to A. One pair of strings crosses. There are $4\cdot3\cdot2\cdot1=24$ ways, and one of them has less string than all others.

::: {.play #eight-hooks}
![](figs/03-en.svg)

**Find the way with the least string.** Two red hooks exchange their blue ones, as often as you like. Before each exchange, guess two things: will the string be shorter, and will there be fewer crossings?

On paper it goes like this. Copy the eight hooks on squared paper, draw the four strings with a pencil, and take the lengths from the table below. At each exchange rub out two lines and draw two new ones.
:::

These are the lengths of all sixteen possible strings in steps, rounded to tenths. Add the rounded numbers. The program on the web page of this workshop does the same, so your sums and its sums agree. At the start this is $12.0+5.1+7.6+6.1=30.8$.

| From | to A | to B | to C | to D |
|---|---:|---:|---:|---:|
| 1 | 10.3 | 4.1 | 12.0 | 5.1 |
| 2 | 9.5 | 2.2 | 12.2 | 5.1 |
| 3 | 4.1 | 7.6 | 4.1 | 3.0 |
| 4 | 6.1 | 10.3 | 2.2 | 5.4 |

When you have a way without a crossing, ask yourself whether it must be the shortest one.

## Puzzles

In each puzzle you choose yourself whom to ask. Only in the first one Oliver has chosen already. Was he allowed to?

1. Oliver proves that $1$ is the largest whole number. "Take the largest whole number $n$. Then $n\cdot n$ is a whole number too, so it is not larger than $n$. But from $1$ up, $n\cdot n$ is larger than $n$, except for $n=1$. So the largest one is $1$." Where is the mistake?
2. Twelve people of different heights stand in $3$ rows of $4$. In each row we look for the tallest one, and the shortest of these three gets a red hat. In each column we look for the shortest one, and the tallest of these four gets a blue hat. Can the one with the blue hat be taller than the one with the red hat?
3. Twelve numbers stand round a table. Each of them is at least as large as the mean of its two neighbours. Show that all twelve are equal.
4. A net has finitely many places and at least one line, and there is no ring in it. Show that at least two of its places have exactly one line.
5. On a sheet there are finitely many points, and they do not all lie on one line. Show that three of them are the corners of a triangle that has no other point in it, neither inside nor on a side.
6. Seven pegs are in a wall, no three in one line. A closed string is to go from peg to peg, to each of them once, and back to the first one, with straight pieces that do not cross each other. Show that this is possible.
7. Which whole numbers from $0$ up have $x^2+y^2=3z^2$? Use that a square number leaves the rest $0$ or $1$ when it is divided by $3$.
8. In a net with finitely many places there are at least three lines at each place. Show that there is a ring with an even number of places.

::: {.answers}
**Answers.** *First experiment.* Five throws are possible, for example with coins at $5.0$, $5.2$, $5.4$, $5.6$ and $5.8$ centimetres from the middle and equal angles of $72$ degrees between them. Two neighbours on the circle are then more than $5.9$ centimetres apart. Six throws are not possible. Six coins make six angles round the middle with the sum $360$ degrees, so the smallest angle has at most $60$ degrees. Take the triangle of the middle coin and the two coins at this angle. Its three angles have the sum $180$ degrees, so one of the other two has at least $60$ degrees. In a triangle the longest side lies opposite the largest angle. So the side between the two outer coins is at most as long as the longer one of the other two sides. As no distances are equal, it is shorter. So the outer coin that is farther from the middle is nearer to the other outer coin than to the middle. It throws at that one and not at the middle.

*Second experiment.* You can be stuck after four places, for example with N, L, P, K. You can also reach all ten. The ring that the last place closes never has fewer than four places. Three different lines go back from the last place, so the farthest of them goes back at least three steps. The ring K, L, P is there, but this way of looking does not find it.

| A walk until it is stuck | Places | The ring of the farthest line |
|---|---:|---|
| N, L, P, K | 4 | N, L, P, K |
| K, N, T, M, O, R, Q | 7 | T, M, O, R, Q |
| K, L, N, T, M, Q, R, O, S, P | 10 | all ten |

*Third experiment.* If you take the crossing of $1$ and $4$ apart, the string gets shorter, and there are more crossings than before. From there each repair leads on to the shortest way. It has $13.6$ steps, and in it $1$ goes to D, $2$ to B, $3$ to A and $4$ to C.

| Hooks 1, 2, 3, 4 go to | String in steps | Crossings |
|---|---:|---:|
| C, D, B, A | 30.8 | 1 |
| A, D, B, C | 25.2 | 2 |
| B, D, A, C | 15.5 | 1 |
| D, B, A, C | 13.6 | 0 |

Two other ways have no crossing either, A, B, D, C with $17.7$ steps and A, B, C, D with $22.0$. So a way without a crossing need not be the shortest. Our computer has added up all $24$ ways, and so we know that $13.6$ is the least.

*Puzzles.*

1. There is no largest whole number. The proof shows only that, if there were one, it would be $1$. The first step of the method, to say why an extreme thing exists, has been left out.
2. No. Look at the person who stands in the row of the red hat and in the column of the blue hat. In Figure 3 this is the one with $154$ centimetres. The person with the red hat is the tallest of this row, so nobody in the row is taller. The person with the blue hat is the shortest of this column, so nobody in the column is shorter. So the one with the blue hat is at most as tall as our person, and our person is at most as tall as the one with the red hat. Both hats can also come to the same person, who must then decide which one to wear on top.
3. Among twelve numbers there is a smallest one. Call it $m$. Its neighbours are at least $m$, so their mean is at least $m$. But the mean is at most $m$. So both neighbours are equal to $m$. The same holds for them, and so it goes round the table.
4. There are finitely many places, so there are finitely many ways that use no place twice. Take a longest one. It has at least one line, so its first and its last place are different. If its last place had a second line, this line would lead to a new place and make the way longer, or lead back to the way and close a ring. Neither is possible. The same holds for the first place.
5. There are finitely many triangles with such corners, and at least one of them has an area larger than $0$. Take one with the smallest area larger than $0$. Suppose that another point were inside it or on a side. Then choose two of the corners so that the point is not on the line through them. With these two it makes a triangle whose area is smaller and still larger than $0$. That cannot be.
6. There are finitely many round trips. Take a shortest one. If the pieces from $A$ to $B$ and from $C$ to $D$ crossed, the string could go from $A$ to $C$ instead, then back along the trip from $C$ to $B$, and from $B$ to $D$. This is again one round trip through all pegs, and it is shorter, for the same reason as with the two ants.
7. Only $x=y=z=0$. The sum $x^2+y^2$ can be divided by $3$, and the rests are $0$ or $1$, so both rests are $0$. Then $x$ and $y$ can be divided by $3$, and $x^2+y^2$ by $9$. So $z^2$ can be divided by $3$, and $z$ too. So $x/3$, $y/3$, $z/3$ is a solution as well, in whole numbers, and its $z$ is smaller if $z$ is not $0$. The stair must end, so $z=0$, and then $x=y=0$.
8. As in puzzle 4 there is a longest way that uses no place twice. All lines of its last place go back to the way. One of them goes back by $1$ step. Take two more, which go back by $p$ and by $q$ steps, where $p<q$. The line of $p$ steps closes a ring with $p+1$ places, and the line of $q$ steps one with $q+1$ places. If one of these numbers is even, we are done. If both are odd, $p$ and $q$ are both even. Then take the two far lines and the piece of the way between their ends. In Figure 4 this is the ring with thick lines. The piece has $q-p$ steps, so it has $q-p+1$ places. With the last place the ring has $q-p+2$ places, and this number is even.

![Figure 3. An example for puzzle 2, with the heights in centimetres. The ring marks the person in the row of the red hat and in the column of the blue hat.](figs/04-en.svg)

![Figure 4. An example for puzzle 8, with p = 2 and q = 4. The thick lines make a ring of four places.](figs/05-en.svg)
:::

## The notebook of the chapter

| Tale | Whom we asked | Why there is one | What the extreme one said |
|---|---|---|---|
| 4.1 | The heap with the most sweets | Eight heaps | My neighbours cannot have more, so they have the same |
| 4.2 | The last mast of a longest way | Finitely many masts | All my ropes go back to the way |
| 4.3 | The two people who stand closest | Finitely many distances | We hit each other |
| 4.4 | The pair of sails with the smallest numbers | Whole numbers from 0 up | Below me there is nothing, and here you can see the square |
| 4.5 | The way with the least string | Finitely many ways | If I had a crossing, I would not be the shortest |

The third column is the one that is forgotten most easily. Without it Oliver could prove that $1$ is the largest whole number.

::: {.verse}
**Whom Does One Ask?**

| Ask not the middle of the row,
|     For it can step each way.
| Ask one who has no place to go,
|     For that one has to stay.
|
| The longest way, the smallest pair,
|     The heap that is most high,
| The shortest string that's tied up there:
|     Ask these, and they reply.
|
| But first of all make sure of this,
|     Before you ask at all:
| That there is one. Who looks amiss
|     Will ask an empty hall.
:::

## The next door

It was raining by the time they left, so they went to fetch their coats. The cloakroom of the arcade has twelve hooks, and on this evening thirteen coats had been handed in. So on some hook there had to be two coats. Oliver wanted to know which hook, for he had put a sandwich in his pocket, and he would rather not have it under a wet coat.

He tried it in the way of this chapter and asked for the hook with the most coats. There is one, because there are only twelve. If it had no more than one coat, there would be at most twelve coats on all the hooks. So it has at least two. That was right, and it did not help him at all. The fullest hook can be the first one or the seventh one. And when somebody hangs the coats in another way, it can be a different hook.

![Figure 5. Two ways to hang thirteen coats on twelve hooks. Each time two coats share a hook, but here it is not the same hook.](figs/06-en.svg)

The heap with the most sweets and the last mast of the longest way could tell us something, because they stand at the edge. The fullest hook tells us only that there are two coats on it. Is that worth anything, if nobody can say which hook it is and which two coats?
