---
title: The Flea on the Comb
form: 2
quote: "Dear neighbour, you live only a hair away, so please set out early."
by: "The flea, second invitation"
---

The invitation was so small that Professor Abel had to read it to them through the glass of his watch. "Tea at four, for all who live near me." It was signed by a flea, and her address was the harbour fence, last pale, half way up.

Since the engineer had put the missing pale back, the fence was a comb, and a splendid one for walking. All its teeth stood on one board, so that one could go from each place of it to each other. The flea had looked at the teeth beside her, which were nearer than a hair, and had baked for a hundred. At six o'clock nobody had come. The comb was in one piece, was it not? So why did the nearest neighbours need so long?

## Down, along and up

The comb has a tooth at each of the places $1$, $\frac12$, $\frac13$, $\frac14$ and so on, and the last tooth, where the flea lives, at $0$. All are $1$ high, and the board lies on the ground from $0$ to $1$. The teeth crowd together towards the flea. As near to her as you like there are still infinitely many.

![Figure 1. The comb. The neighbour on the tooth 1/4 is only a quarter away through the air. On foot she has to go down, along the board and up again.](figs/01-en.svg)

Oliver took the ruler from his pocket, the one from home, and measured. The neighbours in the table all live half way up, like the flea.

| Neighbour on the tooth | Through the air | On foot | How many times as far |
|---|---|---|---|
| $\frac12$ | $0.5$ | $1.5$ | $3$ |
| $\frac1{10}$ | $0.1$ | $1.1$ | $11$ |
| $\frac1{100}$ | $0.01$ | $1.01$ | $101$ |
| $\frac1{1000}$ | $0.001$ | $1.001$ | $1001$ |

A flea can jump, everybody knows that. But it was a formal tea, and to a formal tea one goes on foot. Each walk goes half a comb down and half a comb up, and that is $1$ already, however near the neighbour lives.

::: {.verse}
**The Flea's Tea**

| My neighbour lives a hair away,
|     I see her lamp at night.
| I asked her up to tea one day,
|     At four, if that was right.
|
| She climbed the whole way down her tooth,
|     She walked, she climbed up mine.
| She lives a hair away, in truth,
|     And came at half past nine.
:::

## One piece in the small

Oliver had expected that the whole would speak for its parts. If the comb is in one piece, each small bit of it should be in one piece as well. Let us test this at the door of the flea. Oliver's ruler has the length $1$, like a tooth, and we draw a room round her with the radius $\frac14$. The board lies $\frac12$ below her, so it is outside. What is left in the room is a bit of her own tooth, and bits of the teeth $\frac15$, $\frac16$, $\frac17$ and so on without end, with air between them.

Perhaps a smaller room is better? Take any room round the flea inside this one. Some tooth $\frac1n$ comes into it, because the teeth come as near to her as you like. Between this tooth and the next one, $\frac1{n+1}$, there is air, and there we cut from top to bottom. To the left of the cut is the flea, to the right of it the bit of the tooth $\frac1n$. Both parts are open, since the cut meets no tooth. So the room falls apart, and each smaller one does it too.

![Figure 2. The room round the flea with the radius 1/4, enlarged. The dashed cut goes between two teeth, and no tooth is on it.](figs/02-en.svg)

Now the exact word. Take a place, and any room round it, however small. If you always find inside it an open set that contains the place and is in one piece, the space is **locally connected at this place**. It is **locally connected** if this holds at each place. The word "locally" asks: how does it look when I am very small and never go far?

On a disc a flea is well off. Round each place, as small as you like, there is a smaller disc, and a disc is in one piece. On the comb it fails at the last tooth, above the ground. At its foot, on the board, all is well. There the bits of the teeth in a small room all stand on the same bit of board, and the board holds them together.

## Four sorts of country

One could think that a locally connected space is a connected space that has to pass one more test. It is not so. Two islands are not in one piece, and yet each place on them has a disc or half a disc round it, all in one piece. So neither property gives the other, and all four cases exist.

| | In one piece on the whole | Not in one piece |
|---|---|---|
| **Locally connected** | a disc | two islands |
| **Not locally connected** | the comb | the dust that is left of the King's ribbon |

![Figure 3. The four cases. Connected is a question about the whole, locally connected is a question about each small room.](figs/03-en.svg)

In the dust each piece is a single grain, and round each grain there are others, as near as you like. A room there has always more than one grain, so it is never in one piece.

There is another way to see the property, and it helps when one wants to study an open part piece by piece. Take any open part of the space and count its islands, that is, its components. In a locally connected space **each component of an open part is open itself**. For take a place in such a component. It has a connected room inside the open part. The component is the largest connected set there with this place in it, so it contains the whole room. Each place of it has a room in it, and that is what open means. It works the other way round too. Suppose that the components of open parts are always open, and take a small open room round a place. The component of the place in this room is in one piece, and it is open. So it is just what we look for.

On the comb we can watch it fail. The room of the flea is an open part, and her piece of it is only a bit of her own tooth. That bit is not open, since each room round her contains bits of other teeth.

![Figure 4. Left: an open part of a disc with two components, and round a place in one of them a room that stays in it. Right: the component of the flea in her room. Each room round her has bits of other teeth in it.](figs/04-en.svg)

## How far can the King walk?

On the road that shakes, from the last tale, nobody can walk up to the wall, though road and wall are in one piece. Must one be afraid of this in each country? The King was, and he wanted to know which places he can reach from his door on foot.

Let us suppose that his country is **locally path-connected**: each room round a place contains an open one in which one can walk from each place to each other. All places which the King can reach get a red flag, all others a blue one. Now look at a red flag. Round it is a room in which one can walk everywhere. The King comes to the flag and goes on in the room, so all its flags are red. Look at a blue flag. Round it is such a room as well. If even one red flag were in there, the King would go to it, and from there to the blue one. So all its flags are blue.

![Figure 5. A room in which one can walk everywhere has only one colour. If the King gets into the room, he gets to each place in it.](figs/05-en.svg)

That is the flag test. If the country is in one piece, only one colour is possible, and the door of the King is red. He can reach everything. **A connected and locally path-connected space is path-connected.**

What is missing on the road that shakes is the second condition. Round a place on the wall each small room contains infinitely many separate bits of the road. And on the comb? There one can walk from each place to each other, but it is not locally path-connected. So the condition is enough for the walks, and it is not necessary.

What is it for? Each open part of the plane fulfils the condition: round each place there is a disc, and in a disc one walks straight. A long walk is then a chain of discs in which each overlaps the next, and one changes from disc to disc where they overlap. So for open parts of the plane "in one piece" and "can be walked" say the same. A surveyor who knows only how steep the land is finds its height in this way. She starts at one place, walks to the others, and adds up what she climbs and what she goes down. That gives a height to each place only if a walk leads there, and in an open part in one piece it always does.

![Figure 6. The water of a lake without its shore, in one piece, with an island in it. The way is a chain of discs, and in each disc one goes straight.](figs/06-en.svg)

It holds in each finite space too, and that is welcome in a computer, which can only store finite spaces. Take two rooms $A$ and $B$ with a threshold $T$ between them, and the open sets $\varnothing$, $\{A\}$, $\{B\}$, $\{A,B\}$ and $\{A,B,T\}$. In a finite space each place has a smallest room, the common part of all open sets that contain it. There are only finitely many of them, and the common part of finitely many open sets is open.

| Place | Smallest open set round it |
|---|---|
| $A$ | $\{A\}$ |
| $T$ | $\{A,B,T\}$ |
| $B$ | $\{B\}$ |

From $T$ one gets to each place $y$ of its smallest room as from the cupboard into the hall: at the moment $0$ in $T$, at each later moment in $y$. An open set which contains $T$ contains the whole room, so nothing can go wrong. This argument holds for each place of each finite space. So all of them are locally path-connected, and a finite space in one piece can always be walked. Here the King goes from $A$ to $B$ and is on the threshold for a single moment.

![Figure 7. Two rooms and a threshold. The King is in A before the moment 1/2, at this moment on the threshold, and afterwards in B.](figs/07-en.svg)

## The road so far

![Figure 8. From the tea of the flea to the walks of the King.](figs/08-en.svg)

::: {.verse}
**The King Goes Out on Foot**

| The King walks out, and where he's been
|     They plant a flag of red.
| Where no way for a king is seen
|     They plant a blue instead.
|
| Round every flag there is a lawn
|     Where kings may walk with ease.
| No line of red and blue is drawn
|     Across such lawns as these.
|
| The land is one from shore to shore,
|     One colour has to do.
| There's red before the palace door,
|     So who has seen a blue?
:::

The flea took Oliver's advice and moved to the foot of the pale. There all who live near can be with her in no time, and on Sunday she baked again. The King wished to come too, and could not find the harbour. So he ordered a sign for the palace gate, with the name of the country in letters of wire. The letters came by cart, and on top of them, because it was a small cart, came a piano. What is left of a letter when a piano has sat on it for three days?

## The mathematical secret

> **Locally connected.** A space $X$ is locally connected at $x$ if for each open set $U$ with $x\in U$ there is a connected open set $V$ with $x\in V\subseteq U$. It is locally connected if this holds at each $x$. With "path-connected" in place of "connected" it is called locally path-connected.
>
> **Theorem 1.** $X$ is locally connected exactly when for each open set $U\subseteq X$ all components of $U$ are open.
>
> **Theorem 2.** If $X$ is locally path-connected, then the components and the path components of $X$ are the same. In particular, if $X$ is connected as well, then $X$ is path-connected.
>
> **Example.** The comb $\left([0,1]\times\{0\}\right)\cup\left(\{0,1,\tfrac12,\tfrac13,\ldots\}\times[0,1]\right)$ is path-connected, and it is not locally connected at $(0,\tfrac12)$.

The sign $V\subseteq U$ says that each place of $V$ is in $U$. In the example the first set is the board, and the second one is the teeth, each standing over its number.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Locally connected | The flea and her small room | Ask about the small, not about the whole |
| Neither gives the other | Two islands, and the comb | Test each of the two separately |
| Components of open parts are open | Each island has room round each place | Study an open part piece by piece |
| Connected and locally path-connected gives path-connected | The King's flags | Go from "no cut" back to "there is a way" |
| Finite spaces | The threshold between two rooms | Smallest rooms can always be walked |

## Think about it

1. At which places of the comb would you advise a flea to live, if she wants neighbours who can come quickly?
2. A piece of string is cut in three. Is what you get locally connected? Is it connected?
3. Take the points $0$, $1$, $\frac12$, $\frac13$, $\frac14$ and so on as a space. At which point is it not locally connected?

::: {.answers}
**Answers.** 1. At all places but those on the last tooth above the ground. On another tooth there is air to both sides, so a small room is only a bit of this tooth. On the board, and also at the foot of the last tooth, the board holds the small room together. 2. It is locally connected, since round each place there is a small bit of string in one piece. It is not connected. 3. At $0$. Each room round $0$ contains some $\frac1n$ and can be cut between $\frac1{n+1}$ and $\frac1n$. Each other point is alone in a small room, and one point is in one piece.
:::

## History notes

**What a moving point can cover.** Hans Hahn asked which figures a point can pass over completely in one continuous motion, in a finite time. In the paper with his answer he introduced local connectedness, the word for the flea's trouble. A full square is possible, corners and all. The comb is not, although it is in one piece and nothing is missing at its edge: the moving point would have to visit infinitely many teeth near the flea, and go down to the board between any two visits. Somewhere in the finite time these visits crowd together, and at that moment it would have to be half way up and on the board at once. Hahn was severely wounded as a soldier in the First World War, taught in Bonn afterwards, and returned in 1921 to Vienna, where Kurt Gödel became one of his students.

*Source: J. J. O'Connor and E. F. Robertson, "Hans Hahn", MacTutor History of Mathematics Archive.*
