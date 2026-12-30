---
title: The Gate That Was Open and Closed
form: 2
quote: "I am only disturbing the smallest closed set that contains me."
by: "The trumpeter, in reply to a complaint"
---

Three people had painted the sign on Margaret's garden gate, and no two of them were on speaking terms. The first had written OPEN, the second CLOSED. The third was a lover of peace, and overnight he had added an AND between the two words.

Alice and Oliver stood in front of it. They had arrived the evening before, and house A was behind this wall, among the roses, and so was house B. Oliver said that a gate could not be both. He pushed, and it moved. He pulled it shut, and it was shut. At no moment was it both.

Margaret, the gardener, put down her watering can. "You are looking at the wood," she told him. "The sign is about the garden." It was correct, she said, and only the third painter had understood it. How can one place be open and closed at once?

## What the others have

The garden was a district of the town on the rubber map. So house A and house B had some room on all sides that belonged to the garden, and a set with this property is called open. That was the first painter.

The second one had asked about those who live elsewhere. They are C and D, the harbour. The harbour is a district too, so each person outside has room on all sides without the garden in it. If this is so, the set itself is called **closed**. So one looks at the others to find out whether a set is closed: **a set is closed if the set of all points outside it is open.**

So a set has two questions to answer, one for its own people and one for the others, and the answers can be combined in four ways.

| Set | Is it open? | The others | Is it closed? |
|---|---|---|---|
| the garden $\{A,B\}$ | yes | $\{C,D\}$, a district | yes |
| house A, in the same town | no | $\{B,C,D\}$, no district | no |
| the house of the trumpeter, $\{1\}$ | yes | $\{0\}$, no district | no |
| the house beside him, $\{0\}$ | no | $\{1\}$, a district | yes |

The last two rows are the town of the trumpeter, where the only districts were $\varnothing$, $\{1\}$ and $\{0,1\}$. The whole town and the empty set are always both. Each of the two is on every list, and it is also what lies outside the other one.

Oliver's mistake is a common one. In a house a door that is not open is closed. Here "not open" and "closed" are two different things, and he had to give up the door.

On the road, where a person lives at each number, it is easier to see. The numbers from $0$ to $1$ with both ends are a closed set. A person outside, for example at $1.01$, has room without it, for example from $1.005$ to $1.02$. Without the ends it is open. If only the end $0$ belongs to it, it is neither: $0$ has no room in it, and $1$, who is outside, has no room without it.

![Figure 1. Three sets on the road. A full dot belongs to the set, an empty dot does not. The orange piece is the room of a person who lives outside.](figs/01-en.svg)

There are laws for closed sets, and one need not learn them, because they are the three laws of the land seen from outside. Who lives outside "A or B"? Those who are outside A and also outside B, which here are C and D. So the outside of a union is an overlap of outsides, and in the same way the outside of an overlap is a union of outsides. With open sets, a union may have as many members as one likes, and an overlap only finitely many. Therefore closed sets have it the other way round. **Any overlap of closed sets is closed, and the union of finitely many is closed.**

With infinitely many the union can fail. Take the closed pieces from $\frac12$ to $1$, from $\frac13$ to $1$, from $\frac14$ to $1$ and so on, each with both ends. Together they have all numbers from $0$ to $1$ with the exception of $0$. Now $0$ is outside, and each room round $0$ meets some of the pieces, that is, it has points in common with them.

## The hour of practice

At nine o'clock somebody behind the hedge blew into a trumpet. The garden people had a rule for this. The districts of a house are all the districts that contain it. **A house is disturbed if each of its districts has a trumpeter in it.** Whoever has one district without a trumpeter can go and sit there, and he is not disturbed.

Margaret drew the lane behind the garden. It had four houses, again with the names A, B, C and D, but it was another town with another list. Here $\{B\}$, $\{A,B\}$, $\{B,C\}$ and $\{D\}$ are districts, and all their unions, and no others. The trumpeter lived in house B.

House D has the quiet district $\{D\}$. House A looks through its districts, and each one that has A has B too, so A is disturbed. With C it is the same, and B disturbs himself. So one trumpeter in B disturbs $\{A,B,C\}$.

![Figure 2. The lane, with the smallest district of each house. The trumpeter lives in B. Only D has a district without him.](figs/02-en.svg)

If the trumpeters live in the houses of a set $M$, then the set of all disturbed houses is called the **closure** of $M$ and is written $\overline M$. The word promises that it is closed, and so it is. Those who are not disturbed have a quiet district each. All these quiet districts together make a union, and nobody in it is disturbed. So the outside of $\overline M$ is open.

And no smaller closed set will do. Suppose that some closed set $F$ has all trumpeters in it. Then the outside of $F$ is a district without a trumpeter, and everybody there sits quietly. So each disturbed house is in $F$. **The closure is the smallest closed set that has $M$ in it.**

::: {.verse}
**From Nine to Ten**

| He practises from nine to ten,
|     And who has room to spare
| Can find a quiet district then
|     With no one blowing there.
|
| But some may read the list in vain:
|     He is in every one.
| They hear him through the window-pane
|     Until his hour is done.
:::

Then the trumpeter visited the other houses, and Alice wrote down who was disturbed.

| The trumpeter is in | Disturbed | Why |
|---|---|---|
| A | A | B has the district $\{B\}$, and C has $\{B,C\}$ |
| B | A, B, C | A and C have no district without B |
| C | C | A has the district $\{A,B\}$ |
| D | D | the districts of the others do not need D |

From B the noise goes over to A, but from A it does not come back. So this noise does not go by distance, for A is as far from B as B is from A. A list of districts does not have to be as fair as a ruler.

And on the road? If a trumpeter lives at each number between $0$ and $1$, but not at the ends, then $0$ and $1$ are disturbed as well, and nobody else. If there is one at each fraction, the whole road is disturbed, because between any two numbers there is a fraction. A set whose closure is everything is called **dense**. The decimal numbers that stop, like $3.14$, are dense too. With enough digits one of them lies in each room round each number, and this is why one can measure and calculate with them, although they are only a few of all the numbers.

## Inside, outside and on the edge

One can ask the question of the first painter again, one house at a time. Which people of $M$ have a whole district inside $M$? They are the **interior** of $M$, written $\operatorname{int}M$. It is the union of all districts that lie in $M$, so it is the largest open set in it. The two painters meet again here. Take the trumpeter in B once more. The others are A, C and D, and only D has a whole district among them. So D is the interior of the others, and D is also the one house that is not disturbed. It is always so: the outside of the closure of $M$ is the interior of the outside of $M$.

What is in $\overline M$ and not in $\operatorname{int}M$ is the **boundary**, $\partial M$. Whoever lives there has no district that is all in $M$, and none that is all outside $M$. On the road, take the numbers from $0$ to $1$ without $1$, and in addition the single number $2$.

![Figure 3. A set M on the road with its closure, its interior and its boundary. The point 2 is in M, but it has no room there.](figs/03-en.svg)

One expects a thin line. In the lane, for $M=\{B\}$, the boundary is the houses A and C, and one can live in them. For the set of all fractions the boundary is the whole road. The interior is empty, because each room has numbers in it that are no fractions, and the closure is everything.

There is one more small difference. The numbers $\frac12,\frac13,\frac14$ and so on disturb $0$, although no trumpeter lives there. The number $\frac12$ is disturbed too, but only by itself: it has a district without any other trumpeter. If each district round a point has a member of $M$ *other than the point itself*, the point is called a **limit point** of $M$. So $0$ is one and $\frac12$ is not. The closure is $M$ together with its limit points, because whoever is disturbed and has no trumpet himself is disturbed by another. One needs the word if one wants to come to a place without starting there: through the other numbers of $M$ one comes as close to $0$ as one likes, and to $\frac12$ one does not.

## Four rules on the hedge

The garden people had written down what they knew about noise, and it was only four lines.

1. If nobody plays, nobody is disturbed: $\overline\varnothing=\varnothing$.
2. Each trumpeter is disturbed by himself: $M\subseteq\overline M$.
3. If all the disturbed people begin to play too, no new house is disturbed: $\overline{\overline M}=\overline M$.
4. Two bands together disturb the houses that one of them disturbs, and no others: $\overline{M\cup N}=\overline M\cup\overline N$.

The third rule holds because $\overline M$ is already closed. The fourth is where a law of the land does the work. Suppose that a house has a district without the first band and another district without the second one. The part that these two share is a district by the third law, and there neither band plays.

With infinitely many bands this stops. A trumpeter at $\frac12$ disturbs only himself, and so does one at $\frac13$, and one at $\frac14$. When all of them play, $0$ is disturbed. No single one of them has done it.

One can even throw the list of the districts away and keep only the noise. Suppose that somebody tells us for each $M$ which houses are disturbed, and that his answers obey the four rules. Then exactly one list of districts has these answers, and one gets it back so: the closed sets are the sets that disturb nobody else. That is a theorem of Kuratowski, and we leave out the proof.

## Two rubber stamps

In the shed Oliver found two stamps for garden plans. A garden plan is a sheet with a set drawn on it. The stamp CLOSE printed the closure of this set on a new sheet. The stamp SWAP printed what the set had left out. He put a plan on the floor, stamped, and laid each new sheet next to the last. He had asked for a hundred sheets of paper.

To press SWAP twice gives back the old sheet, and to press CLOSE twice does no more than once. So one can only change between them: CLOSE, SWAP, CLOSE, SWAP. Oliver took a set with as many oddities as he could find: the numbers from $0$ to $1$ and from $1$ to $2$ without ends, the point $3$, and all fractions between $4$ and $5$. After six stamps there were seven different sheets on the floor. With the next one the fourth sheet came again. He began anew with SWAP, and there were seven others, and then again an old one. He had used fourteen sheets.

![Figure 4. Fourteen sheets. On the left the set and the six sheets after it, on the right its outside and six more. Between the rows is the stamp that was used. The pale piece from 4 to 5 has only the fractions, or only the other numbers.](figs/04-en.svg)

Did he stop too early, or was the set not wild enough? No set, in no space, gives more than $14$. One can see the reason in the right column. SWAP, CLOSE, SWAP together print the interior, so sheet 7 is the interior of sheet 4.

| Sheet | What it is | In the right column |
|---|---|---|
| 3 | an open set $U$ | from $0$ to $1$ and from $1$ to $2$, without $0$, $1$ and $2$ |
| 4 | its closure $D=\overline U$ | from $0$ to $2$ with both ends |
| 7 | the interior of $D$ | from $0$ to $2$ without the ends |
| 8 | the closure of sheet 7 | from $0$ to $2$ with both ends, sheet 4 again |

The interior has won the point $1$, but its closure is the old one. It is so for every set. Sheet 3 is always open, because it is the outside of a closed set. As an open part of $D$, the set $U$ lies in the interior of $D$. So sheet 8 has at least all of $\overline U$, and that is $D$. And it has nothing more, because $D$ is closed and the interior lies in it. After sheet 7 comes nothing new.

![Figure 5. The two rows of stamps. After the seventh sheet the stamp CLOSE leads back to the fourth.](figs/05-en.svg)

The row that begins with $M$ has at most $7$ different sheets, and so has the row that begins with its outside. There is no third row.

## The road so far

![Figure 6. From the sign on the gate to the fourteen sheets.](figs/06-en.svg)

The other eighty-six sheets went back to the shed. On the last one that he had used, Oliver wrote:

::: {.verse}
**Fourteen Sheets**

| I stamped it SWAP, I stamped it CLOSE,
|     And laid them on the floor.
| And sheet by sheet the long row grows
|     Until it meets the door.
|
| The seventh sheet was new, and then
|     An old one came to call.
| The other side did so again:
|     Fourteen, and that is all.
:::

The sign stayed on the gate as it was. In the evening the third painter came past with his pot, and Oliver asked him for a sign for house A, his own front door. The painter looked at the table and wrote NEITHER.

Alice thought about the trumpeters at $\frac12$, $\frac13$, $\frac14$ and so on. She would have said that they come nearer and nearer to $0$. But she had said "nearer", and there was no ruler in this country. How can one come nearer to a house if nobody can say how near?

## The mathematical secret

> **Closed set:** $F\subseteq X$ is closed if $X\setminus F$ is open. Then $\varnothing$ and $X$ are closed, any intersection of closed sets is closed, and so is the union of finitely many.
>
> **Closure:** $\overline M$ is the smallest closed set that contains $M$. A point $x$ is in $\overline M$ exactly when each open set that contains $x$ meets $M$. If $\overline M=X$, then $M$ is **dense**.
>
> **Interior and boundary:** $\operatorname{int}M$ is the largest open set in $M$, and $\partial M=\overline M\setminus\operatorname{int}M$. Always $X\setminus\overline M=\operatorname{int}(X\setminus M)$.
>
> **Limit point:** $x$ is a limit point of $M$ if each open set that contains $x$ has a point of $M$ different from $x$. The closure is $M$ and its limit points.
>
> **Kuratowski:** the closure satisfies $\overline\varnothing=\varnothing$, $M\subseteq\overline M$, $\overline{\overline M}=\overline M$ and $\overline{M\cup N}=\overline M\cup\overline N$. Each operation with these four rules is the closure of exactly one topology. From one set, closure and complement make at most $14$ sets.

The sign $\setminus$ means "without": $X\setminus F$ is all points of $X$ that are not in $F$. This is also called the complement of $F$, and it is what the story calls the others. Two sets meet if they share at least one point.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Closed | The others have room without me | To overlap as many sets as one likes |
| Open and closed | A gate with an AND on it | To remember that a set is not a door |
| Closure $\overline M$ | All who are disturbed by the trumpets | The smallest closed set round $M$ |
| Interior, boundary | Who has a whole district, who has neither | To take a set apart |
| Limit point | $0$, disturbed only by others | To come to a place without starting there |
| Dense | A trumpeter at each fraction | To reach every number with some numbers |
| Four rules, 14 sheets | A hedge and two stamps | To calculate with closures |

## Think about it

1. In the street without end (a district is empty or leaves out only finitely many houses), trumpeters live in the houses 1, 2 and 3. Who is disturbed? And if one lives in each even house?
2. In a town with the discrete topology each house is a district. Who is disturbed by a band there? How many different sheets do the two stamps give?
3. Is $\operatorname{int}(M\cup N)$ always the union of $\operatorname{int}M$ and $\operatorname{int}N$? Try the lane with $M=\{A\}$ and $N=\{B\}$.

::: {.answers}
**Answers.** 1. Only the houses 1, 2 and 3, because the district that leaves out these three is quiet. If each even house has a trumpeter, everybody is disturbed: a quiet district would have to leave out infinitely many houses. 2. Only the band itself. Each set is closed, so CLOSE changes nothing, and there are two sheets, $M$ and the others. 3. No. The interior of $\{A\}$ is empty and that of $\{B\}$ is $\{B\}$, but $\{A,B\}$ is a district, so A is in the interior of the union.
:::

## History notes

**Two ways to say open.** In 1884 Georg Cantor brought in the name "closed set", in a paper in French. The name "open set" came later, and at first it did not mean the same thing to everybody. In 1905 Henri Lebesgue wrote of "open sets, that is, those that are the complements of closed sets". The next year William Henry Young and Grace Chisholm Young published their book on sets of points, and there "open" meant "not closed", as with a door. In that language no gate can be both. Lebesgue's way has won, and since then one has had to paint an AND on some signs.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C) and (O)".*
