---
title: The Workshop of the Last Evening
form: 2
quote: "Please put the slips back in any order. We shall sort them again tomorrow."
by: "Notice on the desk of the harbour office"
---

The lamps on the outer islands are burning, the pilot has gone to bed, and she has left the key of the harbour office in the door. On the desk lie two charts, a ball of string, a ruler and a tin of beans. The clock has stopped, for everybody was out on the quay, and nobody thought of winding it.

## The laboratory

### 1. A chart without a board

This chart is new. The harbour is H, and the numbers are minutes. In 16.6 Alice had a board on which one could read the best number for each island. Here the board is hidden, and you have to keep it in your head.

::: {.play #settle-island}
![Figure 1. The new chart.](figs/01-en.svg)

**Which island is settled next?** It is the nearest one that is still open, counted from the harbour.

On the screen: press the island. If you are right, its number appears.

On paper: write a 0 beside H, which gets no bean. Then find the open island with the smallest number, write the number beside it and put a bean on it. Go on until each of the six islands has a bean. There is no going back, so write with a pen.
:::

Do not look for the shortest way from the last bean. That is another question, and after the third bean the two questions have different answers. The numbers stand after the puzzles, under "Answers", with the letter A.

### 2. A net of strings

For this one you need string, scissors, a ruler and somebody with patience. Take the chart of the soup in 16.6 and tie it. Each place is a knot. Each way is a piece of string, 2 centimetres for each minute, measured from knot to knot. So the way from the harbour to B is 6 centimetres long, and the long way to D has 28.

| Way | Minutes | String | Way | Minutes | String |
|---|---:|---:|---|---:|---:|
| H to A | 7 | 14 cm | C to D | 3 | 6 cm |
| H to B | 3 | 6 cm | C to E | 5 | 10 cm |
| H to D | 14 | 28 cm | D to E | 4 | 8 cm |
| A to B | 2 | 4 cm | D to F | 6 | 12 cm |
| A to C | 4 | 8 cm | E to F | 2 | 4 cm |
| B to C | 5 | 10 cm | | | |

Now lift the whole tangle by the knot H and let the rest hang. Before you do it: which of the eleven strings will be tight, and which will hang in a bow? Write your guess down, then lift, and measure how far each knot hangs below H.

A knot cannot hang lower than the shortest way from H allows, because the strings of this way hold it. And it does hang so low, since it falls until something holds it. So the ruler finds the distances. Divide the centimetres by 2, and you have the board of 16.6. The picture of the net stands under "Answers" too, with the letter B.

If a knot of yours hangs a little lower or higher, nothing is wrong with the reason. A knot eats string, and light string does not fall straight. Little weights help, for example a paper clip on each knot.

### 3. Two charts, one round trip

Here are two charts with eleven islands and eighteen ways each. They differ in a single way: the one between 1 and 5 has been taken out, and there is one between 6 and 7 instead. On one of the two charts there is a round trip that passes each island once and comes home. On the other there is none.

::: {.play #round-trip}
![Figure 2. Chart 1 and chart 2.](figs/03-en.svg)

**Which of the two has a round trip?** Say your guess aloud first.

On the screen: choose a chart and press one island after the other, beginning at 1.

On paper: begin at 1 and put a bean on each island that you visit. Two people can play against each other, one on each chart, and whoever comes home with eleven beans has won. It would be fair to tell them afterwards that only one of them could win.
:::

If you find the round trip, you can prove it to anybody with a finger. If you do not find one, what do you know? Only that you have not found one. The chart without a round trip has a quick reason for its no. A box of coloured pencils helps. The reason stands under "Answers", with the letter C.

## Puzzles

The first ones are easy. For the last two take a chair and some tea.

1. A book lists 100 boats in the order of their numbers. How many looks are enough to find a number, or to know that it is missing? And in a book with 200 boats?
2. Method one needs $n^2$ steps, and method two needs $2^{n/10}$. For $n=100$ that is 10 000 against 1024. Which one wins in the long run? Find out by trying near which $n$ they change places.
3. A clerk compares each of 30 boats with each boat that comes after it in the book. How many comparisons are that? And with 60 boats?
4. A clerk in the Bureau of Halves who gets $n$ sheets makes $n$ stamps. Then he passes on one half to each of two clerks below him. They do the same with their halves, and so on down to a single sheet, which costs 1 stamp. How many stamps do 16 sheets cost? And how many if each clerk has three clerks below him and gives a half to each of the three? Which $r$ of 16.5 belongs to each job?
5. How can one find the smallest and the largest of eight slips with 10 looks? One after the other it takes $7+6=13$.
6. Read the numbers on the chart of the soup as depths in metres. A boat that passes several ways must fit through the shallowest one. How deep may a boat lie in the water if it wants to get from the harbour to F, and how deep for C? In each round Alice settled the open island with the smallest number, and then she compared sums for its neighbours. What must be changed in these two steps?
7. The islands of a chart lie in the north and in the south, and all ways from north to south pass over one island in the middle. Why does one see at once that there is no round trip?
8. Six crates weigh 13, 22, 8, 31, 17 and 26 kilograms. A boat needs exactly 64 kilograms as ballast. Which crates does it take? How many choices are there in all, and how long does it take to check one?
9. Oliver has a proof that each work is done in no time. "One step is $O(1)$. If $n$ steps are $O(1)$, then $n+1$ steps are $O(1)$ too, because one more step does not matter. So each number of steps is $O(1)$." Where is the hole?

::: {.answers}
**Answers.**

**A.** The islands are settled in the order C 2, E 4, A 8, B 9, D 12, F 14. After A many people choose D, because it is only 5 from there. But that makes 13, and B has 9.

| Island | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| Number | 8 | 9 | 2 | 12 | 4 | 14 |
| One comes from | C | C | H | B | C | D |

**B.** Six strings are tight and five are slack. B hangs 6 centimetres below H, A 10, C 16, D 22, E 26 and F 30. The slack ones are H to A, H to D, A to C, D to E and D to F. The tight ones are the tree of the shortest ways.

![Figure 3. The net, lifted by the harbour. Tight strings are orange, and the knots are drawn apart to the sides so that one can see them.](figs/02-en.svg)

**C.** The second chart has round trips, for example 1, 2, 3, 8, 7, 6, 5, 10, 11, 9, 4. For the first one, paint the islands 2, 4, 5, 8 and 11 red and the other six white. Then each way joins red to white. On a round trip the colours take turns, so there would have to be as many red islands as white ones, and there are 5 and 6. The new way joins 6 and 7, which are both white, and with that the reason is gone.

1. 7 looks, since $2^7=128$ is more than 100. With 200 boats it is 8.
2. Method one wins, because $n^2$ grows more slowly. At $n=143$ the numbers are 20 449 and about 20 171, at $n=144$ they are 20 736 and about 21 619. From there on the second one always needs more steps.
3. $\frac{30\cdot29}2=435$. With 60 boats it is $\frac{60\cdot59}2=1770$, about four times as many.
4. Two clerks: for 1, 2, 4, 8 and 16 sheets it is 1, 4, 12, 32 and 80. Here $r=1$, and each of the five storeys has 16 stamps. Three clerks: 1, 5, 19, 65 and 211. Here $r=\frac32$, and the storeys have 16, 24, 36, 54 and 81 stamps, most of them at the bottom.
5. Make four pairs and compare in each: 4 looks. The smallest is among the four smaller ones, 3 looks. The largest is among the four larger ones, again 3.
6. For F it is 6, by way of D. For C it is 4. In each round one settles the open island with the *largest* number. The new number of a neighbour is the smaller one of the two: the number of the settled island and the depth of the way.
7. A round trip starts in the north, has to go south and come back. It passes the island in the middle on the way there and on the way back, and that is twice.
8. $8+13+17+26=64$. There are $2^6=64$ choices, with the empty one, but one needs only three additions to check. With 60 crates there would be more than $10^{18}$ choices.
9. $O(1)$ means: there is *one* fixed lid for all $n$. In Oliver's chain the lid is lifted a little at each step. After $n$ steps it has been lifted $n$ times, and then it is not a fixed lid any more.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| How long does a method take? | Count its steps, for $n$ things, in the worst case | One must say what a step is |
| Which steps count? | Those that grow fastest, up to a factor: $O$, $\Omega$, $\Theta$ | For small $n$ the factor can decide |
| Which method wins in the long run? | The one whose steps grow most slowly: $\log n$ is better than $n$, then come $n\log n$, $n^2$ and $2^n$ | The long run can begin late |
| How does one sort? | Split, sort, merge: $O(n\log n)$ | No method that only compares grows more slowly |
| Where does the work lie if each job is passed on in parts? | Compare each storey with the one above it: $r=\frac{a}{b^d}$ | If $r$ is larger than 1, most of the work is at the bottom |
| What is the shortest way to each place? | Settle the nearest open one, again and again | No length may be negative |
| Is a thing hard to find if it is quick to check? | For many questions nobody knows a fast way | Nobody has proved that there is none |

::: {.verse}
**What the Pilot Knows**

| Count steps, and ask how fast they grow:
| A slow clerk with a better way
| Will pass the quick one, row by row,
| If only there is work all day.
|
| Cut it in halves, and merge the two.
| Settle the nearest, then the next.
| For some tasks that is all you do,
| And some leave all the world perplexed.
|
| A list of islands, short and plain,
| Is checked before your tea is cold.
| Is there a quick way to obtain
| Such lists? So far, no one has told.
:::

## The next door

Nobody wanted to go to bed. Oliver lit the stove, Euclid lay down on both charts, and Alice took the last clean page of the harbour book and wrote down where they had been.

| Chapter | Where they were | What one can say now |
|---:|---|---|
| 1 | The town that counts twice | If two people count the same table in two ways, their numbers agree |
| 2 | The office of flags | First ask whether the order matters, and whether a thing may come twice |
| 3 | The stair of adding stones | Each stone is the sum of two others, and it counts choices |
| 4 | One hole too few | Ten pigeons in nine holes: somewhere there are two |
| 5 | The wrong envelopes | If groups overlap, one takes away what was counted twice, and gives back what was taken too often |
| 6 | The paving branch | A number can come from the numbers before it |
| 7 | The endless washing line | A whole endless row can be held in one hand |
| 8 | Who shares a boat | Groups, rings and the parts of a number are each counted in their own way |
| 9 | The map without distances | Dots and lines are enough, and the drawing does not matter |
| 10 | The lowest tide | For a round over each bridge once there is a quick test. For each island once nobody knows one |
| 11 | The cheapest light | A net without a ring has one cable less than islands |
| 12 | A job for everybody | If not everybody can get a job, one can show why |
| 13 | The painters' timetable | What must be kept apart gets different colours, and some things cannot be drawn without a crossing |
| 14 | The table for six | Among six guests three know each other, or three are strangers to each other |
| 15 | Will it rain on Saturday? | A chance is a number, and a new fact changes it |
| 16 | The round before dark | One can count the work before one does it |

"There were only two questions," said Alice, when she had read the page once more. "How many ways are there? And who is joined to whom?"

Oliver looked for his chalk. He drew the sixteen chapters as islands, and from each of them a way to the next, for at the end of each chapter there had been a question that led on. That made fifteen ways. Then he stood before number 16 and wondered where one could go from there.

What does a method cost? One counts its steps. How many are there? That is the question with which Chapter 1 began, among lamps and hooks. So there was a way from 16 to 1, and Oliver drew it.

![Figure 4. Sixteen islands, none twice, and home again.](figs/04-en.svg)

It was a round trip. Nobody had searched for it, and it had taken them the whole book. To check it takes sixteen ticks and sixteen looks, and the list is printed at the front, under "Contents".

One thing was still open. The people of the town are proud of their bridges, and they have never agreed on how many there are. So on the next morning, before the ferry left, the two went to count. Oliver walked over each bridge and made a stroke. Alice stood on each island, asked how many bridges begin there, added everything up and took half of it, because each bridge begins on two islands. At the landing stage they put their papers side by side.

It was the same number. They looked at it for a while. Then Alice folded both papers and put them into her pocket, for the town has quarrelled about this so happily and for so long that it would have been a pity.

The ferry went slowly out between the islands. Euclid sat at the stern and looked down, where the water was running past, green and without any gap. Lamps and flags and bridges come one by one, and between any two of them there is nothing. How would one count this?
