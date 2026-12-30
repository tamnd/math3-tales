---
title: A Postcard from the City of Hermits
form: 2
quote: "Annual meeting. Nobody came, and it was a great success."
by: "Minutes, City of Hermits"
---

The postcard had no picture on it, because the sender did not wish to be looked at. It came from the City of Hermits. There each resident lives alone in an open set, and nobody has ever knocked at a door. On the doors stand the numbers from $0$ to $1$, all of them, one on each door. So there are more hermits than any numbered list can hold, however long it is.

The hermits ordered a ruler. They wished to know how far they were from each other, and whether it could be a little more. So that Nagata could work after the plan of Urysohn, they had sent a painting for each hermit. The paintings stood in the shop, in the yard and all along the street of the telescope makers, and the porter who had brought them took off his cap and laid down his pen. What does one do with so many paintings that they cannot be numbered?

## The porter gives notice

The ruler of Urysohn hangs on a wall. Each of its paintings has a number, and the weight goes down with the number: $\frac12$ for the first, $\frac14$ for the second, $\frac18$ for the third. This is possible because the city has a countable basis, that is, a numbered list of rugs. The rugs are open sets, and each open set can be laid out with rugs from the list.

The hermits have no such list. The set $\{x\}$ that holds only the hermit $x$ is open, and it can be laid out only with itself. So each hermit would have to be on the list with a rug of his own, and no list has room for that.

::: {.verse}
**The Porter Gives Notice**

| "I never minded what I got,
|     Though endless was the stack.
| For each had number, nail and spot,
|     And each was light to pack.
|
| "But here no list that one can write
|     Has every hermit's name.
| I could not finish, day or night,
|     And I am not to blame.
|
| "So here's my pen, and there's my cap,
|     I will not sign for these.
| I think that I shall take a nap,
|     And do not wake me, please."
:::

And still a ruler fits this city, the simplest of all. It says $1$ for each two different places. Then the ball with radius $\frac12$ around a hermit holds this hermit alone, just as he likes it. So the plan of Urysohn had missed a city with a ruler. Oliver wished to throw the plan away. Alice thought that perhaps only the numbers must go.

## One weight for one floor

On the painting of a hermit his own house is black and all other houses are white. Since each house is an open set, there is no jump. Nagata hired an empty library with the floors $1,2,3,\dots$ and no roof, and all the paintings of the hermits were hung on floor $1$.

Alice chose two hermits, the one at $0.3$ and the one at $0.7$, and asked which paintings show a difference between them. There are exactly two, their own. On every other painting both houses are white, so it has nothing to say about these two.

![Figure 1. Five of the hermits and their paintings. Each row is one painting. Between the houses 0.3 and 0.7 only two rows show a difference.](figs/01-en.svg)

So why does each painting need its own weight? Give one weight to the whole floor, and take from the floor only the *greatest* difference. Floor $1$ has the weight $\frac12$, and the greatest difference between two hermits is $1$. So each two hermits are $\frac12\cdot1=\frac12$ apart. A ruler that says $\frac12$ everywhere has the same open sets as one that says $1$. This time the plan had found the hermits' ruler by itself.

## A library of rugs

What must another city have, so that this works? It needs its rugs in good order. A **floor** is a family of open sets that is locally finite: each place has a neighbourhood that only finitely many rugs of this floor enter. A basis whose rugs can be laid on the floors $1,2,3,\dots$ in this way is called **$\sigma$-locally finite**. The sign $\sigma$ is read "sigma", and it says that the family is put together from floors that one can number. The rugs of one floor need no numbers.

| City | What lies on the floors |
|---|---|
| A city with a numbered list of rugs | Rug $n$ lies alone on floor $n$, and one rug is never a crowd |
| The City of Hermits | One rug for each hermit on floor $1$, and nothing above |
| Long Street, with a house at each number | On floor $n$ the rugs from $\frac{k-1}{2^n}$ to $\frac{k+1}{2^n}$, for each whole number $k$ |

Why can Long Street not have all its rugs on one floor, to save the stairs? Stand at a house $x$. Each open set around $x$, however small, must hold a rug of the basis with $x$ on it. And in this street, inside each rug on $x$ there is an open set around $x$ that is smaller still, and so also a smaller rug on $x$. This never stops, so infinitely many rugs lie on $x$, and on one floor they would be a crowd at each door. (For a hermit it stops at once, because no open set around him is smaller than his house.)

![Figure 2. The first three floors of Long Street from house 0 to house 2. The orange strip around one house meets at most three rugs on each floor. The dashed ends do not belong to the rugs.](figs/02-en.svg)

## From 0.3 to 0.4

Now let there be a painting for each rug $B$. We call it $f_B$. It is white outside the rug, and at each place on the rug it is not white, but grey or black. Let $m_n(x,y)$ be the greatest difference between the shades of $x$ and $y$ on floor $n$. There always is a greatest one, because only finitely many rugs of the floor lie under $x$ or under $y$, and on all other paintings both are white. The distance goes over all floors, and each floor has half the weight of the floor below:

$$d(x,y)=\tfrac12\,m_1(x,y)+\tfrac14\,m_2(x,y)+\tfrac18\,m_3(x,y)+\cdots$$

In Long Street, let each rug be black in the middle and evenly lighter towards both ends. On floor $3$ the rugs have their middles at $0.25$, $0.375$, $0.5$ and so on. House $0.3$ has the shades $0.6$ and $0.4$ on the first two of them and is white on the third. House $0.4$ has the shade $0$ on the first, $0.8$ on the second and $0.2$ on the third. The differences are $0.6$, $0.4$ and $0.2$, and the greatest is $0.6$.

![Figure 3. Three paintings of floor 3 as curves. The bars show the shades of the houses 0.3 and 0.4. The greatest difference is on the first painting.](figs/03-en.svg)

| Floor | Greatest difference | Weight | Part of the distance |
|---:|---:|---:|---:|
| 1 | 0.2 | 1/2 | 0.1 |
| 2 | 0.4 | 1/4 | 0.1 |
| 3 | 0.6 | 1/8 | 0.075 |
| 4 | 0.8 | 1/16 | 0.05 |
| 5 | 0.8 | 1/32 | 0.025 |

These five parts add up to $0.35$. The floors above weigh together only $\frac1{32}$. So the distance lies between $0.35$ and $0.382$.

Does this ruler fit the city? Nagata made his two tests. *Each open set $U$ has a ball around each of its places $x$:* on some floor $n$ there is a rug that has $x$ on it and lies in $U$. Its painting has at $x$ a shade $c$ greater than $0$, and outside $U$ it is white. So each place outside $U$ is at least $\frac c{2^n}$ away from $x$. *Each ball is open:* the high floors weigh little, so the first few floors decide. On each of these, $x$ has a neighbourhood that only finitely many rugs enter, and all other paintings of the floor are white in all of it. So near $x$ finitely many paintings without a jump decide, as with Urysohn. This is the place where a crowd would do harm.

## Where the paintings come from

One thing was still missing. Who says that there is a painting that is white outside a rug $B$ and at *no* place on it? Victor the painter wants two closed sets, one for black and one for white.

Here the city must be **regular**: each single place is a closed set, and in each open set around a place there is a smaller open set around it that lies in it even with its edge. On floor $n$, take all rugs that lie in $B$ even with their edges, and join them, edges and all. Call this $A_n$. For the rug from $1$ to $4$ in Long Street, $A_1$ goes from $1.5$ to $3.5$ and $A_2$ from $1.25$ to $3.75$, with both ends. Is $A_n$ always a closed set? Take a place outside. It has a neighbourhood that only finitely many of these rugs enter. From each single one of them, edge and all, it can keep away, and what is left after finitely many such cuts is still an open set around the place. So $A_n$ is closed. (With infinitely many cuts perhaps nothing would be left.) And each place on $B$ lies in some $A_n$, because the city is regular and the rugs are a basis.

Now Victor paints for each $n$ a sheet that is black on $A_n$ and white outside $B$. He lays the sheets on each other with the weights $\frac12,\frac14,\frac18$, and so on. At each place on $B$ at least one sheet is black, so the sum is not $0$. Outside $B$ all of them are white. (Victor can do this only in a normal city. That a regular city with such floors is normal is proved with the same sets $A_n$, and we leave this step out.)

![Figure 4. Victor's sheets for the rug from 1 to 4. Sheet n is black exactly on A_n, and their weighted sum is white exactly outside the rug.](figs/04-en.svg)

## The arrow goes back

So a regular city with such floors has a ruler. But the theorem of Urysohn also had this direction, and it had missed the hermits. Does this one miss anybody? Let us begin with a ruler and look for the floors.

For floor $n$ take all balls with the radius $\frac1n$. They cover the city, but they are a crowd. By the theorem of Stone, a city with a ruler is paracompact. So there are new open sets that also cover the city, each of them inside such a ball, and they are locally finite. These are the rugs of floor $n$. Two places on such a rug are both nearer than $\frac1n$ to the centre of a ball, so they are nearer than $\frac2n$ to each other.

Let $x$ now have the room $0.1$ in an open set. On floor $21$ some rug has $x$ on it, and because $\frac2{21}<0.1$ this rug does not leave the open set. For less room one goes to a higher floor. So the rugs of all floors together are a basis.

![Figure 5. A rug V of floor n lies in a ball of radius 1/n around some place y. So it cannot leave the ball of radius r around x, if 2/n is smaller than r.](figs/05-en.svg)

That a ruler makes a city regular we know from balls of half the distance. So the arrow goes both ways, and this is the **theorem of Nagata and Smirnov**: a ruler fits a city exactly when the city is regular and has a $\sigma$-locally finite basis.

## A ruler at each door

Oliver knew a cheaper way. Let each resident have a small ruler for the part of the city around his door, and let the small rulers be joined.

Nagata showed him a street that has two houses with the number $0$. We call them $0$ and $0'$, and whoever comes close to one of them comes close to the other. Leave out one of the two, and the rest is Long Street with its good old ruler. So there is a ruler at each door. But each open set around $0$ meets each open set around $0'$, and no ruler allows that for two different places.

![Figure 6. The street with two houses 0. Each open set around one of them meets each open set around the other.](figs/06-en.svg)

If a city is Hausdorff and paracompact, then small rulers at each door are enough for one large ruler. This is the **theorem of Smirnov**. The idea: with the decrees of the fire brigades one makes locally finite districts, each with its small ruler, and from smaller and smaller balls in the districts one gets the floors. None of the two conditions can be left out. The street with two houses $0$ is not Hausdorff. There is also a Hausdorff city with a ruler at each door that is not paracompact, but we do not build it here.

## Two questions on a lid

On the last evening Alice drew a table with two questions on the lid of the empty box, and each city of the chapter got its field. The two stones that share all their open sets are not regular, because there a single stone is not a closed set. Arrow Street is regular, but no basis of it can be laid on such floors, or else it would have a ruler. The palace with a lamp for each point on the edge of the school ruler has the same trouble. The fourth field stayed empty, because no city of this chapter fails both questions.

![Figure 7. Two questions sort the cities of this chapter. A ruler fits exactly in the field at the top left.](figs/07-en.svg)

## The road so far

![Figure 8. From the hermits to a condition that goes both ways.](figs/08-en.svg)

Below her table Alice wrote:

::: {.verse}
**The Card on the Lid**

| One floor, one weight, and nothing more,
|     Though crowds hang on its wall.
| For near each house, on every floor,
|     Just few are grey at all.
|
| If on such floors the rugs can lie,
|     With room for rugs inside,
| A ruler fits, and by and by
|     The box will be supplied.
|
| The other way is just as true:
|     From rulers floors are made.
| Two things to ask, and only two,
|     Before the box is paid.
:::

Oliver laid the plan into the box. He crossed out the label *The ruler for any world* and wrote *The ruler for any world that can have one*. Thanks to the table one could even check which worlds these are. Nagata said that the bet was not won, for it had been about any world at all. But it was not lost either, for the shop had not closed for thirty years and did not mean to begin now. So he gave the school ruler back.

Oliver tried it at once on the way home. The first step was one metre long, the next half a metre, the next a quarter, because he did not like to leave. After ten steps he could hardly be seen to move. Where does a walk end if its steps get shorter and shorter, and is there always a place at which it ends?

## The mathematical secret

> **$\sigma$-locally finite:** a family $\mathcal B$ of sets in $X$ is $\sigma$-locally finite if $\mathcal B=\mathcal B_1\cup\mathcal B_2\cup\mathcal B_3\cup\cdots$ and each $\mathcal B_n$ is locally finite.
>
> **Theorem of Nagata and Smirnov:** a space is metrizable exactly when it is regular and has a $\sigma$-locally finite basis. (Regular includes that each point is a closed set.)
>
> **The ruler:** for each $B\in\mathcal B_n$ take a continuous $f_B\colon X\to[0,1]$ with $f_B(x)>0$ exactly for $x\in B$, and put $d(x,y)=\sum_{n=1}^\infty2^{-n}\sup_{B\in\mathcal B_n}|f_B(x)-f_B(y)|$.
>
> **Theorem of Bing:** the same is true with floors on which each point has a neighbourhood that meets at most one set.
>
> **Theorem of Smirnov:** a paracompact Hausdorff space is metrizable exactly when each point has an open neighbourhood that is metrizable.

Here $\mathcal B_n$ is floor $n$, and $\sup$ is the greatest of the differences (and $0$ if the floor is empty). The rounds of the brigades make floors for Bing's theorem, because in one round the districts of different brigades have a gap between them.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| One weight for one floor | More paintings than any list can hold, and at each door few that are not white | Measure where nobody can count the paintings |
| $\sigma$-locally finite basis | A library of rugs without a roof | Say exactly which order a ruler needs |
| Regular | A rug on a rug, edge and all | Give Victor the closed sets for his paintings |
| Balls of radius $\frac1n$ | Floor $21$ for a room of $0.1$ | Get the floors out of a ruler |
| Theorem of Nagata and Smirnov | Two questions on the lid of a box | Decide whether a city can have a ruler |
| Theorem of Smirnov | The street with two houses $0$ | Know when small rulers make a large one |

## Think about it

1. In Long Street, calculate the parts of the first two floors for the distance from house $0$ to house $0.5$. On floor $1$ the middles are at $0$, $0.5$, $1$ and so on, on floor $2$ at $0$, $0.25$, $0.5$ and so on.
2. In a city with finitely many places, all rugs find room on one floor. What does the theorem of Nagata and Smirnov say about such a city?
3. Somebody lays all rugs $(-n,n)$ of Long Street, for $n=1,2,3,\dots$, on one floor. Is this a floor in the sense of the tale? And can one still use these rugs in a library?

::: {.answers}
**Answers.** 1. On floor $1$ the rug around $0$ is black at $0$ and white at $0.5$, so the greatest difference is $1$ and the part is $\frac12$. On floor $2$ the greatest difference is $1$ too, and the part is $\frac14$. 2. A ruler fits exactly when the city is regular. Then each single place is closed, so with finitely many places each set is closed, and each set is open. This is the one good list from the matchbox. 3. No, because all of them have house $0$ on them. But one can lay them one by one, rug $(-n,n)$ on floor $n$. They are numbered, and one rug is never a crowd.
:::

## History notes

**Three answers in two years.** Three men found a condition that goes both ways, and none of them needed the others. Jun-iti Nagata was the first to publish his, in 1950, in the journal of an institute in Osaka. Perhaps few people in Europe read this journal then. In 1951 the proof of Yurii Smirnov appeared in Russian, and in the same year that of R. H. Bing in a Canadian journal. The lecture notes from which we have this therefore propose to put all three names into the title. Bing's floors are emptier than those of the other two, and so in this tale his form of the theorem has a line of its own.

*Source: R. Gardner, "Section 40. The Nagata-Smirnov Metrization Theorem", lecture notes, East Tennessee State University, 2016.*

**The teacher with two letters.** The parents of R. H. Bing gave him two letters, and he had no other first names. For four and a half years he taught at high schools in Texas. He taught mathematics, trained the football team and also taught typing. In the summers he took courses at the university, since a teacher with a higher degree got a higher salary. Later he became a topologist. The journal sent him fifty copies of the paper on his thesis. Near the end of his life he said that anybody who was interested could have some, because he still had forty-nine or so. In 1951 came his theorem on rulers. Its floors are so empty that near each door there is at most one rug on each of them.

*Source: J. J. O'Connor and E. F. Robertson, "R H Bing", MacTutor.*
