---
title: The Walk That Arrived Everywhere
form: 2
quote: "Directions: start anywhere in town and stop when there is cake."
by: "Henry, second draft of the invitation"
---

Henry's birthday was at four o'clock, and by six Oliver had been to eleven houses. There were twelve in the town, so the next one had to be right. It was. Henry the astronomer, who had taken a house in Topolia for the summer, stood in the door with a paper crown on his head, and behind him Alice, who had simply followed the smell of cake, was already at her second piece.

Oliver put the invitation on the table. It said: *My house lies in a neighbourhood of the library.* He had taken this to mean that Henry lived near the library, and he had begun there and walked round it in circles, with a present under his arm. Henry was hurt. He had checked the sentence twice before he posted it, and each word of it was true. How can a sentence about a place be true and still lead nowhere?

## The largest neighbourhood of all

At home a neighbourhood is small, and it is near. In Topolia there is no near, so the word had to get another meaning. It says that there is room round a point: **a set of houses is a neighbourhood of a house if some district lies in the set and has the house in it.** The set may have more in it than the district. How much more does not matter.

Now this town had a short list of districts. There was the empty one, there was $\{\text{library},\text{bakery}\}$, and there was the whole town. The post office had asked for a district of its own, but the letter had been lost in the post.

| The set | Is it a neighbourhood of the library? | Why |
|---|---|---|
| library and bakery | yes | it is a district itself |
| library, bakery and post office | yes | the district of the two is inside |
| library and post office | no | no district with the library fits into it |
| bakery and post office | no | the library is not in it |
| the whole town | yes | it is a district by the first law |

The second row shows that a neighbourhood does not have to be a district. The last row shows what was wrong with the card. The whole town is a neighbourhood of the library, and everybody lives in the whole town. So Henry had only told his guests that he lived in the town.

![Figure 1. The town with twelve houses. The set with the solid orange edge is a neighbourhood of the library, because the dashed district lies in it. It is not a district.](figs/01-en.svg)

He could have said more. "My house does *not* lie in *each* neighbourhood of the library" would have saved Oliver two doors, because the library and the bakery do lie in each of them. But that is all. For Henry's house itself, and for the nine houses that are left, the only neighbourhood is the whole town. No sentence made of districts can tell one of these ten houses from another. Henry had the only green roof in town, and to write this would have helped, but a list of districts says nothing about roofs.

::: {.verse}
**The Invitation**

| A neighbourhood may be a street,
|     A garden or a square.
| It may be all the land you meet
|     With all the people there.
|
| So if a friend should write to you
|     That he lives in a set,
| Don't ask him if the words are true.
|     Ask how much help you get.
:::

## Two ants and a board

Two ants had come for the crumbs. They sat on Henry's cake board, a square board with its edge, and the board lay on a table that we shall take to be as large as we like. Here a district is a set in which each point has a small round patch that lies in the set.

The first ant sat in the middle of the board. Round it there was a patch of board, so the board was a neighbourhood of this ant. The second ant sat exactly on the edge. Each patch round it, and be it as small as a grain of sugar, had some table in it. The board has the second ant on it, and still it is no neighbourhood of this ant.

![Figure 2. The board is a neighbourhood of the first ant. Each patch round the second ant has some table in it. The board has a solid edge, because the edge belongs to it.](figs/02-en.svg)

The points for which a set is a neighbourhood are its interior, that is, all points with a whole district inside the set. And if the set is a neighbourhood of each of its points, then it is open. The reason is the second law. Give each point its own district inside the set. All these districts together fill the set, and none sticks out, so the set is a union of districts. So **a set is open exactly when it is a neighbourhood of each of its points.** That is the sentence about room on all sides from the shop, and now it is good for each town and not only for the road.

It even works the other way round. One can forget the districts, and tell for each point which sets are its neighbourhoods. Four things have to hold for this.

1. The whole town is a neighbourhood of each point, and a point is in each of its neighbourhoods.
2. A set that is larger than a neighbourhood is a neighbourhood too.
3. The part that two neighbourhoods of a point share is one again. For this one lets the two districts inside them cross.
4. In each neighbourhood of a point there is one that is a neighbourhood of all its own points. This is the district inside.

Whoever hands over neighbourhoods with these four properties has handed over exactly one list of districts. One gets the list back by a test: a set is a district if it is a neighbourhood of each of its own points. This is useful when one knows what lies round each single point and has no list yet.

## When has one arrived?

After the cake there was a game, and it was about walking. A **walk** visits one point at each step, step 1, step 2, step 3 and so on, and it never stops. A mathematician calls it a **sequence** and writes $x_1,x_2,x_3$ and so on. Oliver was good at this. He had practised the whole afternoon.

On the road with a person at each number, take the walk $1,\frac12,\frac13,\frac14$ and so on. Alice wanted to say that it comes nearer and nearer to $0$. How can she say it without a ruler?

Oliver thought that a walk arrives where it ends. But this one has no end, and no step of it stands on $0$. So the arrival cannot be a step. Alice tried it in another way. "Name a district round $0$," she said, "as mean as you like, and I will name a step. From this step on I shall never leave your district again."

Henry named the district from $-\frac1{100}$ to $\frac1{100}$, without its ends. Alice answered with step $101$, because $\frac1{101}$ is inside and all later steps are too. Henry named a smaller one, and she named a later step. She has an answer to each district, and that is all that is meant by arriving:

**A walk converges to a point if, for each neighbourhood of the point, it is in this neighbourhood from some step on.** The point is then a **limit** of the walk, and one writes $x_n\to x$. To test it, one needs to look only at the districts that contain the point, because each neighbourhood has such a district inside.

The important word is "each", and it was missing on the invitation. One single neighbourhood proves nothing. The whole road is a neighbourhood of $0$ too, and every walk is in it from the first step on.

The words "from some step on" are needed as well. The walk $1,\frac12,1,\frac13,1,\frac14$ and so on is in each district round $0$ again and again. But each second step is at $1$, so it always leaves again. It converges to nothing.

![Figure 3. Two walks on the road. The steps go to the right, the numbers go up, and the pale strip is a district round 0. The first walk stays in it from step 6 on. The second one leaves it again and again.](figs/03-en.svg)

A calculator can do no more than that either. Ask for the number whose square is $2$, and it gives $1.4$, then $1.41$, then $1.414$, as many digits as one pays for. No step is the number itself, because its digits never end. But whoever says how exactly he wants it gets a step from which on it is good enough.

## The man who was on time everywhere

On the road a walk has at most one limit. Two people at different numbers have rooms that share nobody, for one can cut the road between them. A walk cannot be in both rooms from some step on.

But in this argument the two rooms did the work, and not every town has them. In the town with the trumpeter the districts are $\varnothing$, $\{1\}$ and $\{0,1\}$. Let Oliver stand still in house $1$. This too is a walk, $1,1,1$ and so on. He converges to $1$, of course. And he converges to $0$: the only district round house $0$ is the whole town, and he is in it all the time. He has not moved a foot, and he has arrived next door.

Then he went to the street without end, with the houses $1,2,3$ and so on. There a district leaves out only finitely many houses, or it is empty. He wanted to see each house once and walked $1,2,3,4$ and so on. Where does this walk go? Take house $5$, which he has long since passed, and take a district round it. Perhaps it leaves out the houses $2$, $3$ and $8$. After step $8$ he has all three behind him, and he will never be outside the district again. With any other district round house $5$ it is the same, only with other numbers. So the walk converges to house $5$. And nothing in this was special about $5$. **It converges to each house of the street.**

![Figure 4. The walk 1, 2, 3 and so on. The district round house 5 leaves out the houses 2, 3 and 8. From step 9 on the walk is inside for ever.](figs/04-en.svg)

| The walk | Where | It converges to |
|---|---|---|
| $1,\frac12,\frac13,\frac14$ and so on | the road | $0$, and nothing else |
| $1,\frac12,1,\frac13,1,\frac14$ and so on | the road | nothing |
| $1,1,1,1$ and so on | the town with the trumpeter | $0$ and $1$ |
| $0,1,0,1$ and so on | the town with the trumpeter | $0$ only |
| $1,2,3,4$ and so on | the street without end | each house |
| $1,2,1,3,1,4$ and so on | the street without end | house $1$ only |
| any walk | a town with the indiscrete topology | each house |
| $1,2,3,3,3$ and so on | a town with the discrete topology | the house where it stays |

The walk $1,2,1,3,1,4$ comes back to house $1$ again and again. Each other house has a district without house $1$, and this walk can never stay in it. A district round house $1$ is different: it leaves out finitely many houses, and one day they are all behind the walk.

In the last row each house is a district for itself. To be in $\{3\}$ from some step on means to stand still in house $3$. So in a discrete town only those walks converge that stop walking. The more districts a town has, the harder it is to arrive.

## A place that no walk finds

A closed set was one with its outside open. With walks one can say what this is good for: **if a walk stays in a closed set and converges, all its limits are in the set.** For suppose that a limit were outside. The outside is a district round this limit. So from some step on the walk would have to be outside, and it is never there.

So no walk through the numbers from $0$ to $1$, with both ends, can arrive outside them. If one takes the end $0$ away, the walk $\frac12,\frac13,\frac14$ and so on leads out, for it stays in the set and arrives at $0$. Oliver now had an idea to get rid of the word "district". A set is closed if no walk leads out of it. He would have liked this, and on the road it is true.

It is not true everywhere. Take the road once more, with a person at each number, but give it another list. Imagine a register, a book with a first line, a second line, a third and so on without end, and one person in each line. A district is now empty, or it leaves out only people who fit into one register. This is the street without end once more, only that a district may leave out many more people.

The laws hold. The whole road leaves out nobody. A union leaves out even fewer people than its districts do. For the third law one needs that two registers fit into one, and they do: one writes a line from the first, then a line from the second, and so on in turn. This is called the **cocountable topology**.

Who arrives in this town? Let a walk converge to $x$. Write all the people whom it visits into a register, but leave out $x$ if he is among them. The people who are not in the register are a district round $x$. From some step on the walk has to be in it, and there the only one whom it ever visits is $x$. So only those walks arrive that in the end stand still at their goal.

Look now at the numbers from $0$ to $1$ with both ends. No walk leads out of them. But they are not closed, because they do not fit into any register. Georg Cantor found out why. Let somebody bring a register and say that they are all in it. Then one makes a new number after the point, digit by digit. Its first digit is $4$, but if the number in the first line has a $4$ there, one takes $5$. Its second digit is chosen in the same way against the second line, and so on. The new number lies between $0$ and $1$, and it differs from the number in each line. So it is missing in the register.

So the outside of this set is not a district. Its closure is even the whole road. A quiet district would have to leave out all numbers from $0$ to $1$, and no register is long enough. The person at $7$ is disturbed by this set, and no walk in the set arrives at $7$.

![Figure 5. Left: a limit outside a closed set would have a district without any step of the walk. Right: the numbers from 0 to 1 fit into no register. So each district round 7 meets them, and still no walk leads from them to 7.](figs/05-en.svg)

On the road, walks are good enough. If a set disturbs $0$, one takes somebody from it between $-1$ and $1$, then somebody between $-\frac12$ and $\frac12$, then between $-\frac13$ and $\frac13$, and this is a walk in the set that converges to $0$. Each district round $0$ has one of these rooms inside. In the town of the register no row of rooms round $7$ can do this. Take one person out of each room of the row, but not $7$, and write them all into a register. The district that leaves out this register contains none of the rooms. A walk has a step $1$, a step $2$, a step $3$ and so on, and here such a row is always too short.

## The road so far

![Figure 6. From the invitation to the place that no walk finds.](figs/06-en.svg)

The next morning the post came. It was a good deal of post, because every house in the street without end had written to Oliver.

::: {.verse}
**The Thank-You Card**

| I walked the street that has no end
|     And knocked at every door.
| I stopped one moment with each friend
|     And came to them no more.
|
| And yet they wrote me, every one,
|     The same kind words today:
| "Of all our guests there has been none
|     So certain, sir, to stay."
:::

Henry wanted to do better next year. He would write down all districts round his house, and whoever had the full list could not go wrong. He took a sheet of paper and thought first of the people on the road, for practice. Round the number $0$ there was the district from $-1$ to $1$. There was the one from $-\frac12$ to $\frac12$. There was the one from $-1$ to $1$ together with the one from $5$ to $6$. By the evening the sheet was full on both sides, and he had not come to the end of the beginning. Who can hand over a list that nobody can finish?

## The mathematical secret

> **Neighbourhood:** $N\subseteq X$ is a neighbourhood of $x$ if there is an open set $U$ with $x\in U\subseteq N$. A set is open exactly when it is a neighbourhood of each of its points.
>
> **Four properties:** the neighbourhoods of $x$ contain $x$, and $X$ is one of them. Larger sets are neighbourhoods too. So is the intersection of two. Each $N$ contains a neighbourhood $M$ of $x$ that is a neighbourhood of all its points. Families with these properties come from exactly one topology.
>
> **Convergence:** $x_n\to x$ if for each neighbourhood $N$ of $x$ there is an $n_0$ with $x_n\in N$ for all $n\geq n_0$.
>
> **Limits:** a sequence can have many limits. If any two different points have disjoint neighbourhoods, it has at most one.
>
> **Closed sets:** if $F$ is closed, $x_n\in F$ for all $n$ and $x_n\to x$, then $x\in F$. The converse fails in the cocountable topology on $\mathbb R$: there $x_n\to x$ only if $x_n=x$ from some $n$ on, and $[0,1]$ is not closed.

The small number in $x_n$ is the number of the step, and $n_0$ is the step from which on the walk stays. Two sets are disjoint if they share no point. The sign $[0,1]$ means the numbers from $0$ to $1$ with both ends. A set that fits into one register is called countable.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Neighbourhood | An invitation with a whole town in it | To say "there is room round this point" |
| Open | A board without its edge, good for each ant | To test a set point by point |
| Convergence | You name a district, I name a step | To arrive where no step stands |
| Many limits | Thank-you cards from every house | To see that two separate rooms are needed |
| Closed sets keep limits | No walk leads out | To know that a limit still has the property |
| Cocountable topology | A register that is never long enough | To see that walks do not know everything |

## Think about it

1. On the road, is the set of all fractions a neighbourhood of $0$? Are the numbers from $0$ to $1$, with both ends, a neighbourhood of $\frac12$? Of $1$?
2. On the street without end, a walk goes $2,4,6,8$ and so on. To which houses does it converge? And the walk $1,2,3,1,2,3$ and so on?
3. In the town with the trumpeter the walk $1,1,1$ and so on converges to $0$, but $0,0,0$ and so on does not converge to $1$. Which district is the reason?

::: {.answers}
**Answers.** 1. No, because each room round $0$ has numbers in it that are no fractions. For $\frac12$ yes, for example with the room from $\frac14$ to $\frac34$. For $1$ no, because each room round $1$ has numbers larger than $1$. 2. The walk $2,4,6,8$ converges to each house, also to the odd ones: each district leaves out finitely many houses, and after the last of these the walk stays inside. The walk $1,2,3,1,2,3$ converges to nothing. A house $x$ has a district without $1$ or a district without $2$, and the walk leaves it again and again. 3. The district $\{1\}$. It has house $1$ in it, and the walk $0,0,0$ is never there. Round house $0$ there is no district without house $1$.
:::

## History notes

**The mathematician who wrote a farce.** Felix Hausdorff wanted to become a composer, and his parents talked him out of it. He became a mathematician, but his friends were almost all writers and artists, and under the name Paul Mongré he published books of philosophy and poems. In 1904 a farce of his came out, and in 1912 it was performed with great success. Two years later, in 1914, he published a book about sets. In it he defined neighbourhoods by four axioms, without a word about distance. They are not quite the four of this tale. Hausdorff also demanded that two different points have separate rooms. Henry's town would not have passed, and his guests would have been grateful for it.

*Source: J. J. O'Connor and E. F. Robertson, "Felix Hausdorff" and "A history of Topology", MacTutor. J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (T)".*
