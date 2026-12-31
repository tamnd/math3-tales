---
title: The Hockey Stick
form: 2
quote: "I have been left on the quay thirty-one times, and each time I was the other half of the decision."
by: "A rower without a boat"
---

Somebody had left a hockey stick on the harbour stair, and nobody in the City of Bridges plays hockey. It was low tide, and two more steps of the stair had come out of the water. The stick lay slanting on the wet stones. Its handle covered the numbers $1$, $3$, $6$, $10$ and $15$, and its short blade pointed the other way, to the stone with the $35$.

The keeper of the stair leaned on her broom and did not touch it. "It fits," she said.

![Figure 1. The hockey stick on the stair. The numbers under the handle add up to the number under the blade.](figs/01-en.svg)

It did fit, for $1+3+6+10+15=35$. Alice had added up these five stones the day before and could not say why the sum was a stone too. On the harbour stair each number is the sum of the two above it, and mathematicians call the stair Pascal's triangle. But here five numbers lie on a slanting line, and nobody has said that they belong together.

Alice and Oliver tried the stick on other lines. They always began at the edge and made the turn at the end. $1+2+3+4=10$ was right, and $1+4+10=15$ was right as well. Then Oliver let the handle begin one stone later, at the $3$. That gave $3+6+10+15=34$, and the blade was still on the $35$. So the handle must begin at the edge, or the $1$ is missing.

Mathematicians know it as the **hockey stick identity**. An **identity** is an equation that holds for all numbers one may put into it, and three good examples do not make one. For that you need a reason.

## Thirty-five crews on the quay

The stone with the $35$ is on step $7$ at place $3$. So it counts the crews of three that can be made from seven rowers. (The top step has number $0$, and the places on a step also begin with $0$.) All five stones under the handle are at place $2$ of their steps. We call such a slanting line the **line of place $2$**.

The keeper called seven rowers. They wore the numbers from $1$ to $7$ on their shirts, and they built all $35$ crews, one after the other, while Oliver kept the list. Then Alice had to put the list in order. She asked for only one thing in each crew: what is the **highest number** on a shirt?

The order in a crew does not matter. Take the crews whose highest number is $5$. Rower $5$ is in the boat, and the rowers $6$ and $7$ are not. The other two come from the rowers $1$ to $4$, and two out of four can be chosen in $6$ ways. This $6$ stands on the stair as well, on step $4$ at place $2$, and it lay under the handle.

![Figure 2. All 35 crews, sorted by the highest number. The five columns are as long as the numbers under the handle.](figs/02-en.svg)

| Highest number | The other two come from | Crews |
|---|---|---|
| $3$ | $1,2$ | $1$ |
| $4$ | $1,2,3$ | $3$ |
| $5$ | $1,2,3,4$ | $6$ |
| $6$ | $1,2,3,4,5$ | $10$ |
| $7$ | $1,2,3,4,5,6$ | $15$ |

The highest number cannot be $1$ or $2$, because three rowers are in the boat. Each crew has one highest number and only one. So each crew stands in exactly one column, and the columns together have all $35$.

That is the reason, and it does not depend on the seven. With more rowers there is one column more for each, and the handle gets longer. For the handle on the line of place $2$ the equation looks like this:

$$\binom22+\binom32+\binom42+\binom52+\binom62=\binom73.$$

With a boat for four, the highest number has three others below it. So the handle lies on the line of place $3$, and the blade points to place $4$.

::: {.verse}
**One and Three and Six and Ten**

| One and three and six and ten,
| Add fifteen, and stop right then.
| Where the handle meets the blade
| There the sum lies ready-made.
|
| Let the highest number say
| In which list it stands today.
| Every crew is on one list,
| None is doubled, none is missed.
:::

On the line of place $1$ the stones say $1$, $2$, $3$, $4$ and so on. There the stick gives the sum of the first whole numbers. If you add all numbers from $1$ to $100$, the blade lies on step $101$ at place $2$, and there you find $\frac{101\cdot100}2=5050$.

## Under the sailcloth

At the harbour wall there is a heap under an old sailcloth. The keeper pulled the cloth away. It was a pyramid of cannonballs from the time when the city still had enemies. Each layer is a triangle, with one ball on top, then three, then six.

![Figure 3. The six layers of the pyramid, seen from above. In the heap each layer lies on the next one.](figs/03-en.svg)

How many balls are there? The third layer has rows of $1$, $2$ and $3$ balls, and $1+2+3=6$. That is a stick on the line of place $1$, and its blade points to the $6$ on the line of place $2$. Each layer is such a sum. So the layers $1$, $3$, $6$, $10$, $15$, $21$ are the first six stones on the line of place $2$.

Now put a second stick on these six stones. Its blade points to step $8$, place $3$, and there is the number of all balls:

$$1+3+6+10+15+21=56=\binom83=\frac{8\cdot7\cdot6}{3\cdot2\cdot1}.$$

The fraction at the end is the formula from Chapter 2: choose three in order, and divide by the $6$ orders of three people.

## The same crews again

If you order the same $35$ crews in another way, you get another identity. The keeper knew three more ways to keep the list.

**Who stays on the quay?** Whoever chooses three to go also chooses four to stay. For the crew $2$, $3$, $7$ the four are $1$, $4$, $5$, $6$. Each crew has its own four who stay, and each four belong to one crew. So $\binom73=\binom74$, and in the same way each step of the stair reads the same from the left and from the right.

**Who holds the rudder?** Now one of the three has to be the **helmsman**, who steers. Oliver took the helmsman first, and there are $7$ rowers for that. The other two come from the six who are left, which gives $15$ choices. "So there are $7\cdot15=105$ crews," he said.

But there are $35$. Where does it go wrong? Oliver's list has the crew $2$, $3$, $7$ three times: once with $2$ at the rudder, once with $3$ and once with $7$. He had counted crews together with their helmsman. You can count these pairs in another order too, first the crew and then its helmsman, and that is $35\cdot3$. Both lists have the same pairs, so

$$3\cdot\binom73=7\cdot\binom62=105.$$

So the mistake leads from one stone to another: from $15$ on step $6$ you get $\frac{7\cdot15}3=35$ on step $7$.

![Figure 4. One crew with three helmsmen. On the left one chooses the crew first. On the right one chooses the helmsman first; number 7 is drawn, and each of the other six has 15 pairs as well.](figs/04-en.svg)

**Where do they live?** The rowers $1$ to $4$ live on the Upper Bank, and the rowers $5$ to $7$ live on the Lower Bank. How many in the boat come from the Upper Bank? There can be none, one, two or three. For one from the Upper Bank there are $4$ choices, and for the two from the Lower Bank there are $3$. Each choice on one bank goes with each choice on the other, so one multiplies: $4\cdot3=12$.

| From the Upper Bank | From the Lower Bank | Crews |
|---|---|---|
| $0$ of $4$ | $3$ of $3$ | $1\cdot1=1$ |
| $1$ of $4$ | $2$ of $3$ | $4\cdot3=12$ |
| $2$ of $4$ | $1$ of $3$ | $6\cdot3=18$ |
| $3$ of $4$ | $0$ of $3$ | $4\cdot1=4$ |

![Figure 5. The 35 crews once more, now as four rectangles. The side of a rectangle counts the choices on one bank.](figs/05-en.svg)

And $1+12+18+4=35$. This is **Vandermonde's identity**. It holds for each number of people on the two banks and for each boat.

## The road so far

![Figure 6. The crew 2, 3, 7 in all four lists.](figs/06-en.svg)

The $35$ crews stayed the same from morning to evening. Each question put them into other groups, and the groups together must have $35$ crews each time. So each question gives an equation.

In the evening the tide came in and took the hockey stick with it. Nobody ever asked for it. Alice looked at the steps that were still dry. The sticks run down the stair. But what about the stones side by side on one step? Could one add them all in a single calculation? And what happens if one adds and subtracts by turns?

## The mathematical secret

> **Definition.** An **identity** is an equation that is true for all allowed values of its letters. A proof by **double counting** counts one set in two ways and puts the two results equal.
>
> **Symmetry.** For $0\le k\le n$ we have $\binom nk=\binom n{n-k}$.
>
> **Helmsman.** For $n\ge1$ and $k\ge1$ we have
>
> $$k\binom nk=n\binom{n-1}{k-1}.$$
>
> **Hockey stick.** For $0\le k\le n$ we have
>
> $$\binom kk+\binom{k+1}k+\dots+\binom nk=\binom{n+1}{k+1}.$$
>
> **Vandermonde.** For $m,n,r\ge0$ we have
>
> $$\binom m0\binom nr+\binom m1\binom n{r-1}+\dots+\binom mr\binom n0=\binom{m+n}r.$$
>
> The sign $\binom nk$ is read "$n$ choose $k$" and counts the choices of $k$ out of $n$ people. If $k>n$ it is $0$, so a line that asks one bank for too many people adds nothing. In the hockey stick the right side chooses $k+1$ people out of $n+1$. If their highest number is $j+1$, the other $k$ come from the first $j$ people, and this gives the term $\binom jk$. In Vandermonde's identity there are $m$ people on one bank and $n$ on the other, and the boat has $r$ seats.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Identity by counting | One list, two ways to sort it | It proves an equation without calculating |
| Symmetry | Those who go and those who stay | It replaces $\binom{20}{18}$ by $\binom{20}2=190$ |
| Hockey stick | The highest shirt number | It adds a slanting line of the stair |
| Helmsman | The crew first, or the rudder first | It leads from one stone to a stone on the next step |
| Vandermonde | Two banks, one boat | It splits a large group into two smaller ones |

## Think about it

1. Alice sorted by the highest number. What changes if she sorts by the lowest number on a shirt?
2. Why is $1+16+36+16+1$ a number on step $8$? These are the squares of the stones on step $4$. Hint: put four rowers on each bank.
3. Why is $1+4+9+16$ the sum of two stones? Hint: a square number is the sum of two neighbours on the line of place $2$, for example $4=1+3$, $9=3+6$ and $16=6+10$.

::: {.answers}
**Answers.** 1. The lowest number can be $1$, $2$, $3$, $4$ or $5$. If it is $1$, the other two come from the six higher ones, and that gives $15$ crews. Then follow $10$, $6$, $3$ and $1$. The columns are the same in the opposite order, because one can turn the numbers round: $1$ becomes $7$ and $2$ becomes $6$. 2. Choose four out of eight, with four people on each bank. If $k$ come from the Upper Bank, $4-k$ come from the Lower Bank, and that is $\binom4k\binom4{4-k}$. By the symmetry both factors are equal, so it is a square. Together this gives $\binom84=70$, and $1+16+36+16+1=70$. 3. With $1=0+1$ the four squares are $(0+1)+(1+3)+(3+6)+(6+10)$. The first numbers of the pairs are $0+1+3+6=10$ and the second ones are $1+3+6+10=20$. Both are hockey sticks, so the sum is $\binom53+\binom63=10+20=30$. That is an exact way to add square numbers, however many there are.
:::

## History notes

**Cannonballs for Sir Walter.** Walter Raleigh asked the mathematician Thomas Harriot some questions about stacks of cannonballs. On a manuscript with the date 12 December 1591 Harriot set out a table for the answers. It shows how many balls must lie at the bottom of a pyramid when the number of all balls is given, for a base with three sides, a square base and an oblong base. A second question went the other way: given the pyramid, how many balls are in it? Harriot answered that too. For a pyramid on a triangle this number is a binomial coefficient, as in the heap at the harbour wall.

*Source: MacTutor, "Thomas Harriot", https://mathshistory.st-andrews.ac.uk/Biographies/Harriot/*

**Four papers.** Alexandre-Théophile Vandermonde played the violin and turned to mathematics only at the age of $35$. In 1771 he was elected to the academy in Paris. His whole mathematical work is four papers from the years 1770 to 1772. He is best known today for a determinant that has his name, and this determinant appears in none of the four. The identity with the two banks also has his name.

*Source: MacTutor, "Alexandre-Théophile Vandermonde", https://mathshistory.st-andrews.ac.uk/Biographies/Vandermonde/*
