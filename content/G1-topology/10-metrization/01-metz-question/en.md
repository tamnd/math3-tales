---
title: The Empty Box
form: 2
quote: "Returned. The box was opened and checked, and nothing is missing."
by: "Label on an empty box, for the eleventh time"
---

On a shelf in Nagata's shop stood an empty box that had been sold eleven times and brought back eleven times. The label said *The ruler for any world*. Eleven customers had carried it home, and in none of their worlds had anything in it been of use. Nagata was a ruler maker, and he dusted the box each morning, first outside and then inside, because he held that dust is seen best where there is nothing else.

The other boxes were full. There were rulers for the wing of an ant and rulers for the way between two stars, and everything that a person can measure had its drawer. The shop stood between a clock repairer and a maker of telescopes. Oliver had asked for such a shop on his first day in Topolia, and it had taken him until now to find it.

He read the label and made a bet. He would fill the box before the shop closed, or he would lose his school ruler, the only one that he had. Nagata laid the school ruler in the window as a pledge and wished him luck. He said that the shop had not closed for thirty years, so there was no hurry. "To set up a distance is no trouble at all," he said. "To set up one that leaves the city as it was, that is the trade."

Oliver had never heard that a ruler could damage a city. What is there in a city that a ruler can spoil?

## Four promises

The rules of the trade lay on the counter under glass. A ruler for a city $X$ is a rule that gives a number $d(x,y)$ to each two places $x$ and $y$. It does not have to be made of wood. It is called a **metric** if it keeps four promises:

| Promise | In signs |
|---|---|
| No distance is less than nothing | $d(x,y)\ge0$ |
| Only from a place to itself is it nothing | $d(x,y)=0$ exactly when $x=y$ |
| The way there is as long as the way back | $d(x,y)=d(y,x)$ |
| A detour is never shorter | $d(x,z)\le d(x,y)+d(y,z)$ |

With a ruler one can draw a **ball** around each place $x$. The ball $B(x,r)$ has all the places that are nearer to $x$ than $r$. It keeps this name when it is flat, or square.

But the city has something of its own, from the time before any ruler. In Topolia nobody asks how far it is. There is a list of sets of places that are called **open**, and in an open set each resident has some room around him. What counts as room, the list alone decides. The list is the **topology** $\mathcal T$ of the city. It says who is near to whom, and what can be kept apart. (Three laws hold for each such list: the empty set $\varnothing$, which has no members, and the whole city are on it, open sets may be joined, and two of them may be cut with each other.)

Now a ruler brings a list too. For the ruler, a set is open if around each of its places some ball, however small, stays inside the set. So there are two lists, the one of the city and the one of the ruler. If they are the same, the ruler *fits* the city. If they differ, the ruler has opened something that was not open, or shut something that was. That is the damage of which Nagata spoke.

A city is called **metrizable** if at least one ruler fits it.

## The crow, the postman and the crane

On the counter lay the map of a harbour town, with streets that make equal squares. The bakery is at $(0,0)$, and the lighthouse is three blocks east and four blocks north, at $(3,4)$. Each morning the bread goes there in one of three ways. The crow flies straight. The postman keeps to the streets. The crane in the harbour has two motors, one for east and one for north, and both run at the same time. So the crane does not count the length of its path. It counts the time, and that is the time for the longer of the two parts.

$$d_2=\sqrt{3^2+4^2}=5,\qquad d_1=3+4=7,\qquad d_\infty=\max(3,4)=4.$$

![Figure 1. The same loaf goes to the lighthouse in three ways. Each block is 1 long. The number of the crane is a time: after 3 blocks one motor stops, and after 4 blocks the other.](figs/01-en.svg)

Oliver asked which of the three was the true distance, for he wanted to put that one into the box. All three keep the promises, and all three had delivered the bread.

Their balls do not look alike. With radius $1$ around the bakery, the crow has a round disc, the postman a square that stands on its corner, and the crane a square that lies on its side. But Alice, who had come with him and had squared paper, drew them all on one sheet, one inside the other. The crane's number is never larger than the crow's, and the crow's is never larger than the postman's. The postman adds two parts, and neither of them is larger than the crane's number. So for each two places

$$d_\infty\le d_2\le d_1\le2d_\infty,$$

and for the lighthouse this reads $4\le5\le7\le8$. So the crane's ball with radius $\frac12$ lies in the postman's ball with radius $1$, this lies in the crow's, and the crow's lies in the crane's ball with radius $1$. In each ball of one ruler there is a smaller ball of each other ruler, with the same centre. A set that gives everybody room with one of them gives everybody room with the others.

![Figure 2. Four balls around the bakery: crane with radius 1, crow with 1, postman with 1, crane with one half. Each lies in the one before. A dashed edge does not belong to the set, so these balls are open.](figs/02-en.svg)

Three rulers, and one list of open sets. All three fit the harbour town. Nagata could make more on the spot. A ruler that says double of everything has the same balls under other names. And a ruler that never says more than $1$, and calls each longer way $1$ as well, has the same small balls, and only the small ones decide what is open. So "what is the distance" is a question about a ruler. The question about the city is whether any ruler fits. If somebody bends the city into a new shape without a tear, there and back, then each ruler that fits can be carried along from place to place, and it fits the new shape.

## Two stones in a matchbox

Oliver put the three rulers into the box and wished to be paid. Nagata took a matchbox out of a drawer. In it lay a whole world with two places, the stones $a$ and $b$. The three laws allow four lists for two stones. Curly brackets hold the members of a set.

| The open sets | What it is like to live there | Does a ruler fit? |
|---|---|---|
| $\varnothing$, $\{a,b\}$ | A letter for one is always a letter for both | no |
| $\varnothing$, $\{a\}$, $\{a,b\}$ | $a$ has a door of its own, and $b$ has not | no |
| $\varnothing$, $\{b\}$, $\{a,b\}$ | $b$ has a door of its own, and $a$ has not | no |
| $\varnothing$, $\{a\}$, $\{b\}$, $\{a,b\}$ | Each has a door of its own | yes, $d(a,b)=1$ |

The stones in the matchbox lived by the first list. Whatever was open around $a$ had $b$ in it too, and in all their lives they had shared one letter box. Oliver put them at the distance $1$. That was no trouble at all. But then the ball around $a$ with radius $\frac12$ contains $a$ and nobody else, so $\{a\}$ is open for the ruler, and it is not on the list. A letter came for $a$, and $b$ did not hear of it.

He tried one hundredth, and then one millionth. For every distance $r>0$ the ball with radius $\frac r2$ around $a$ has only $a$ in it. The distance $0$ is forbidden by the second promise. There is no number left, and no ruler fits this world. The stones share each door, and each number above $0$ gives them two.

![Figure 3. The four lists for two stones. Each dashed line is the edge of an open set. Only in the last world can a ruler tell the stones apart without doing damage.](figs/03-en.svg)

::: {.verse}
**The Letter Box**

| Two stones had shared one letter box
|     Since stones were first begun,
| Till Oliver, who measures rocks,
|     Set them apart by one.
|
| "Then make it less!" He made it less,
|     A millionth and a bit.
| The post now asked for each address,
|     And no one laughed at it.
:::

In every world with finitely many places the same thing happens. Among the distances between different places one is the smallest, and a ball with this radius has only its centre in it. So for the ruler each place is open alone, and then every set is open.

## What each ruler brings with it

So the box could not be filled for *any* world. Alice asked what a world must be like, so that there is hope. She did not look at the worlds. She looked at the rulers, and wrote down what each of them brings along.

First, let $x$ and $y$ be two different places, with the distance $r$. Take around each the ball with radius $\frac r2$. If a place $z$ lay in both, then the detour over $z$ would be shorter than $\frac r2+\frac r2=r$, and the fourth promise forbids that. So with a ruler each two places can be put into two open sets that do not meet. Such a world is called **Hausdorff**. The first three worlds in the matchbox are not.

Second, take around one place the balls with the radii $1,\frac12,\frac13$ and so on. Each open set around the place contains one of them. So each place has a numbered list of open sets, and whatever is open around the place contains one of the list. Such a world is **first countable**.

Third, take two sets that do not meet and that are closed, which means that all outside them is open. Around each place in one set there is then a ball that misses the other set, so its distance to the other set is more than $0$. Give it a ball with half of this distance. All the balls of the one side together and all the balls of the other side together are two open sets. If two of these balls met, their centres would be nearer to each other than the larger of the two distances, but one of the centres is at least that far from the whole other set. Such a world is **normal**.

![Figure 4. Three things that a ruler always brings: balls of half the distance, a list of smaller and smaller balls, and two open sets around two closed ones. A solid edge belongs to the set.](figs/04-en.svg)

These are three tests. If a world fails one of them, no ruler fits it, and nobody has to try. Oliver at once believed the opposite too, that a world which passes all tests has a ruler. Nagata had expected this, because everybody believes it for about a quarter of an hour.

## Arrow Street

He led the children to the back door of the shop. It opens on **Arrow Street**. The houses there stand in a row like the numbers on a line, but all windows look to the right. Room, on this street, means some houses to the right, however few. To the left nobody needs any. So the open sets are made of pieces $[a,b)$: the first house $a$ is in the piece, the last house $b$ is not, and all between them are.

This street passes the three tests. (That it is normal takes some work, and we only say it here.) It has also a list of places that come into every piece, namely the fractions, because between any two numbers there is a fraction. All fractions can be numbered: first $0$, then those where top and bottom add up to $2$, then to $3$, then to $4$ and so on, with plus and with minus, for each sum gives only finitely many.

Suppose now that a ruler fits. Draw around each fraction the balls with the radii $1,\frac12,\frac13,\dots$ These can be numbered too, in the same manner. And each open set is made of them. Suppose that the ball with radius $r$ around a resident stays in the open set. Take a radius $\frac1n$ smaller than $\frac r2$, and a fraction $q$ nearer than $\frac1n$ to the resident. The ball $B(q,\frac1n)$ contains the resident, and nobody in it is farther from him than $\frac2n$, so it does not leave the open set.

So if a ruler fitted, one numbered list of open sets would be enough to make all the others. But no numbered list is enough. Each resident $x$ asks for a member of the list that contains $x$ and lies in $[x,x+1)$. In that member $x$ is the first house. So two residents never get the same member, and the list would have to be as long as the street. Now the numbers on a line cannot be written in a numbered list. For each list there is a number that is missing, as Georg Cantor found out: choose a 4 or a 5 for each place after the point, so that the new number differs from the first of the list in the first place, from the second in the second place, and so on. So no ruler fits Arrow Street.

![Figure 5. Arrow Street. Three residents ask for a piece with room to the right. Each piece has another first house, so three residents need three pieces.](figs/05-en.svg)

The street looks like a line, and with Oliver's ruler one could measure it from end to end. But for that ruler a resident needs room on both sides, and the piece $[a,b)$ would not be open. The ruler would tell the residents that their own windows were not there.

## The road so far

![Figure 6. From the four promises to Arrow Street.](figs/06-en.svg)

Alice wrote this on the back of the label:

::: {.verse}
**For Customers**

| The way is seven, or five, or four,
|     And all three rulers fit.
| The open sets were there before,
|     And are not changed a bit.
|
| Two stones with one door for the two
|     No number can divide.
| And Arrow Street, with all its view,
|     Has windows on one side.
|
| It passed three tests, and passed them well,
|     And still no ruler fits.
| The box is empty, light as well,
|     Upon the shelf it sits.
:::

Oliver had learned which worlds to avoid, but the box was as empty as before. The school ruler lay in the window, and passers-by asked for its price. Nagata pulled at the oldest drawer of the shop, for a drawing that he had not used in years. A good ruler, he said, is made from what the city already has. But the city has only its open sets, and no distance anywhere. What can one measure with, if there is nothing yet to measure by?

## The mathematical secret

> **Metric:** a function $d$ on a set $X$ with $d(x,y)\ge0$, with $d(x,y)=0$ exactly when $x=y$, with $d(x,y)=d(y,x)$ and with $d(x,z)\le d(x,y)+d(y,z)$. The ball is $B(x,r)=\{y\in X:d(x,y)<r\}$. A set $U$ is open for $d$ if for each $x\in U$ there is an $r>0$ with $B(x,r)\subseteq U$.
>
> **Metrizable space:** a space $(X,\mathcal T)$ for which there is a metric $d$ whose open sets are exactly the sets of $\mathcal T$. Such a $d$ is compatible with $\mathcal T$. If $d$ is compatible, so are $2d$ and $\min(d,1)$. A space that is homeomorphic to a metrizable space is metrizable.
>
> **Necessary conditions:** a metrizable space is Hausdorff, first countable and normal. If it has a countable dense set, then it has a countable basis.
>
> **They are not sufficient:** the Sorgenfrey line, with the sets $[a,b)$ as basis, is Hausdorff, first countable and normal and has a countable dense set, and it is not metrizable.

The sign $x\in U$ says that $x$ is a member of $U$, and $B\subseteq U$ says that each member of $B$ is in $U$. A set is countable if its members can be numbered $1,2,3,\dots$ It is dense if each open set with something in it has a member of the set. Two spaces are homeomorphic if one can be changed into the other, there and back, so that open sets become open sets. A basis is a family of open sets from which one can make all the others by joining.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Metric | Four promises under glass | Say what may be called a distance |
| A ruler that fits | Two lists that are the same | Measure without damage |
| $d_\infty\le d_2\le d_1\le2d_\infty$ | Four balls, each in the next | See that three rulers give one list |
| Metrizable | One letter box for two stones, and no number between them | Ask about the city and not about its rulers |
| Necessary conditions | Balls of half the distance | Find the cities where one need not try |
| Arrow Street | A street where all windows look right | Remember that the tests are not enough |

## Think about it

1. The postman takes a rest day, and now calls the distance $\min(d_1,1)$ his own. How far is it from the bakery to the lighthouse now? Which open sets did he change?
2. In the matchbox, take the second list, where only $a$ has a door of its own. Which test does this world fail, and why?
3. Why can a world with ten places pass all three tests in one way only?

::: {.answers}
**Answers.** 1. It is $1$, because $7$ is more than $1$. He changed none. All balls with a radius up to $1$ are the same as before, and an open set needs only small ones. 2. It is not Hausdorff. The only open set around $b$ is the whole world, and $a$ is in it. 3. If it is Hausdorff, then for a place $x$ each of the other nine is outside some open set around $x$. The part that these nine open sets share is open and has only $x$ in it. So each place is open alone, and all sets are open. This is the world of the ruler that says $1$ for each two different places.
:::

## History notes

**The two Nagatas.** The ruler maker is invented. The real Jun-iti Nagata (1925 to 2007) was a Japanese mathematician. In 1950 the journal of an institute of Osaka City University printed his paper "On a Necessary and Sufficient Condition for Metrizability". A condition is necessary if no metrizable space can do without it, and sufficient if each space that has it is metrizable. Oliver has now met only the first kind. Nagata's condition is of both kinds at once, and the last tale of this chapter tells it. In 1951 Yurii Smirnov in Russia and R. H. Bing in America published such conditions too, each on his own.

*Source: R. Gardner, "Section 40. The Nagata-Smirnov Metrization Theorem", lecture notes, East Tennessee State University, 2016.*

**A distance without a name.** Maurice Fréchet handed in his thesis on 2 April 1906. In it he introduced spaces in which the points can be anything and only a distance between them is given. He did not call them metric spaces. This name comes from Felix Hausdorff, who in 1914 published a large book on sets with a theory of topological and of metric spaces, and built on the work of Fréchet and others. So the two lists of this tale, the one of the city and the one of the ruler, stood in one book from then on, and one could ask when they are the same.

*Source: J. J. O'Connor and E. F. Robertson, "Maurice René Fréchet" and "Felix Hausdorff", MacTutor.*
