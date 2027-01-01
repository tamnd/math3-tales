---
title: A Herd without Room
form: 2
quote: "I asked for one step of room. I was told that there were forty of us who had asked for the same step."
by: "Sheep number 12 of a dream"
---

On the third night the shepherd dreamed that he owned endlessly many sheep. They came through the gate one behind the other, each with a number painted on her back, and each of them made the same demand: no other sheep might stand nearer to her than one step.

He woke up and lit the lamp. In the daytime he has seventeen sheep, and the meadow is round, with a fence at $100$ steps from the middle post. "Seventeen are no trouble," he said at breakfast. "But in the dream somebody began to shout. I should like to know which number she had."

Oliver took the question seriously, as he takes most things that are said at breakfast. The meadow fits into a square that is $200$ steps long and $200$ steps wide. He cut this square into small ones, half a step long and half a step wide. There are $400\cdot400$ of them, which makes 160,000. The two places in a small square that are farthest apart are opposite corners, and their distance is $\sqrt{\frac14+\frac14}\approx0.71$ steps. So two sheep in the same small square would stand nearer to each other than one step. Each small square can hold one sheep at most, and sheep number 160,001, if not an earlier one, has no room left.

![Figure 1. The square round the meadow is cut into small squares. Two places in the same small square are at most 0.71 steps apart.](figs/01-en.svg)

If the sheep were content with a tenth of a step, the small squares would be smaller and there would be more of them, but still finitely many. Whatever distance the sheep demand, endlessly many of them never get it. Some two are nearer to each other than that.

## Two are not yet a crowd

Alice had a question of the same kind, from the evening before. Then the goat had wandered about in the fog with her bell, and her rings had followed no rule. Only one thing was known: not one ring came from outside the fence. After the dream it is certain that some two of these rings come from nearly the same spot. But tomorrow it may be another two, in another corner. Alice wanted more. She wanted one single place at which the rings crowd, so that each circle round it, however small, contains endlessly many of them. Mathematicians call such a place an **accumulation point**.

In the last tale we called an endless list of places a sequence. If one keeps endlessly many of them, in their old order, one has a subsequence. So her question was: does every bell that stays inside the fence have a subsequence with a limit?

She had drawn the map on a square sheet, with the middle post in its middle. The sheet stands for a square of $256$ steps, so there was room for the whole meadow, and each ring was a dot on it. She folded the sheet across and then folded it again the other way. When she opened it, the two folds had divided the map into four quarters, each $128$ steps long and wide.

![Figure 2. The first hundred rings of the third evening, and the map after the first two folds.](figs/02-en.svg)

Oliver counted the first hundred rings. The quarter in the south-west had $42$ of them, the one in the north-east had $41$, and the other two had $9$ and $8$. He was about to call the south-west the winner. But a hundred rings say nothing about endlessly many. The goat may move to the south-east tomorrow and stay there for ever.

One thing is certain without any counting. If each of the four quarters had only finitely many rings, the whole map would have only finitely many. So at least one quarter has endlessly many, and we shall call such a quarter **busy**. Perhaps two are busy, or all four. Alice needs one. Suppose that the north-east is busy. Then she keeps it and forgets the other three.

She does the same with this quarter. It is a square like the sheet, only smaller, and it has endlessly many rings. So one of its own four quarters is busy, and one of the four quarters of that one, and it goes on like this without end.

![Figure 3. Each square is drawn as large as the sheet, and its busy quarter is coloured. The next square is this quarter.](figs/03-en.svg)

| After this many rounds | Side of the busy square | Longest distance in it, the diagonal |
|---:|---:|---:|
| 1 | 128 | about 181 |
| 2 | 64 | about 90.5 |
| 3 | 32 | about 45.3 |
| 8 | 1 | about 1.41 |
| 12 | 1/16 | about 0.09 |

The diagonal is $\sqrt2$ times the side, by Pythagoras, and the side is halved each time. So the squares become as small as anybody can ask.

We must be honest here. Nobody can see from a part of the list which quarter is busy. In our pictures we guess it from the first rings. The reasoning only says that there always is a busy quarter, and this is enough.

## One ring from each square

Now Alice picked the rings. From the first busy square she took ring $5$. From the second she wanted a ring with a larger number, and there had to be one: endlessly many rings come from this square, and only five rings have a number up to $5$. She took ring $7$. From the third square she took ring $11$, then ring $16$, ring $67$ and ring $114$, always one from the next square and always a later one.

![Figure 4. All these squares are busy, and the smaller ones have a deeper colour. Alice picks one ring from each, and the numbers of the rings grow.](figs/04-en.svg)

Do these picked rings have a limit? The squares lie one inside the other. So all rings that she picks from the third square on lie in the third square, and any two of them are at most $45.3$ steps apart. All that she picks from the twelfth on are within $0.09$ steps of each other. This is what we called a Cauchy sequence in tale 2.2. Such a sequence has a limit, even if nobody can name it. Each square has its edge, so it is a closed set and keeps this limit. No second place lies in all of the squares: two different places are some distance apart, and sooner or later the diagonal is shorter than this distance.

So the answer to Alice's question is yes. A set is called **bounded** if some circle, perhaps a very large one, goes round the whole of it, and a sequence is bounded if its places form a bounded set. Every bounded sequence has a subsequence that converges. This is the theorem of **Bolzano and Weierstrass**. The list needs no rule.

There can be more than one crowd. On the second evening the goat went to and fro between an oak and an apple tree. Two quarters were busy then. One choice would have led Alice to the oak, and the other to the apple tree.

::: {.verse}
**The Herd of the Dream**

| They came in single file at ten,
|     And each one asked for space:
| "One step between us, sir, and then
|     I shall enjoy this place."
|
| He put the first upon the hill,
|     The next beside the brook.
| The thousandth found a corner still,
|     However long it took.
|
| "I've room," he told the rest, "for some,
|     For thousands, short and tall.
| But if without an end you come,
|     There is no room for all."
:::

## Oliver does it without folding

Oliver does not like to fold, because his folds are never straight. He remembered that a place converges when its first number and its second number converge, and he wanted to treat them one after the other. Alice's numbers, the steps to the east, all lie between $-100$ and $100$. He halves this interval again and again and always keeps a busy half. From each half he picks one ring, always a later one than before. So he gets endlessly many rings whose first numbers converge. The steps to the north can be treated in the same way.

He tried it on an easy goat, who goes to and fro between $(40,\ 30)$ and $(-40,\ -30)$. For the east he kept the even rings, and the first numbers went to $40$. For the north he started afresh with the whole list and kept the odd rings, and the second numbers went to $-30$. Full of hope he carried the hay to $(40,\ -30)$. It lies $60$ steps from the one place of the goat and $80$ steps from the other, and she has never been there.

![Figure 5. Left: the east of some rings and the north of others make a place where nobody ever was. Right: first a narrow strip, and then only rings from this strip.](figs/05-en.svg)

He had chosen twice from the whole list, and so he had the east of some rings and the north of others. The second time one may choose only among the rings that are left after the first time. The east keeps its limit, since every subsequence of a convergent sequence has the same limit. For places with three numbers he needs three rounds, and for places with $n$ numbers he needs $n$ rounds. So the theorem is true in every $\mathbb R^n$.

## Is the crowd in the meadow?

There is a place at which the rings crowd. But does it belong to the meadow? On the first evening the bell came nearer and nearer to the post of the goat at $(60,\ 80)$, which stands on the fence. Every subsequence went there too. If the meadow does not own its fence, this crowd gathers at a place outside the set.

A set $K$ is called **compact** if every sequence in $K$ has a subsequence with a limit that lies in $K$. At home a thing is compact if it is small and tightly packed. In mathematics a compact set may be as large as a country. What counts is that no bell can get away from it. In tale 2.5 we shall need this to find a highest place.

| The set | Bounded? | Closed? | A bell that gets away | Compact? |
|---|---|---|---|---|
| The round meadow with its fence | yes | yes | none | yes |
| The round meadow without its fence | yes | no | the bell of the first evening, with the limit $(60,\ 80)$ | no |
| The eastern path, without an end | no | yes | ring $k$ at $(k,\ 0)$ | no |
| A curved hedge, all places with $xy=100$ and $x>0$ | no | yes | ring $k$ at $(k,\ 100/k)$ | no |
| One single post | yes | yes | none | yes |

![Figure 6. Five sets and the bells that get away from three of them.](figs/06-en.svg)

The hedge is closed because the product of two converging numbers converges too: if all rings have $xy=100$, so has their limit. And the limit still has $x>0$: limits of positive numbers are not below $0$, and $x=0$ would give $xy=0$.

The table has a pattern, and we can now give the reason for it. Suppose that a set is bounded and closed. Then each sequence in it has a convergent subsequence, because it is bounded, and the limit lies in the set, because closed sets keep their limits. So the set is compact.

If the set is not bounded, somebody can ring at a place more than $1$ step from the middle post, then at one more than $2$ steps away, then more than $3$. No subsequence of this has a limit, because its late rings leave every circle. And if the set is not closed, then by tale 2.2 there is a sequence in it with a limit outside. All its subsequences have this same limit, so none of them has a limit in the set. In $\mathbb R^n$ a set is therefore compact exactly when it is closed and bounded. This is the theorem of **Heine and Borel**. The first description is about endless lists, which nobody can ever test. For the second one there are two questions: does the set own its whole edge, and is there a circle round all of it?

## Finitely many circles are enough

In many books the word is explained in another way. Cover a set completely with open sets, for example with open discs. There may be endlessly many of them. This is called an **open cover**. The set is compact if, for every open cover, one can choose finitely many of its sets that still cover everything.

The meadow without its fence fails this test. Cover it with the open discs round the middle post that have the radii $50$, $66\frac23$, $75$, $80$, in general $100\,(1-\frac1k)$. Each sheep is in one of these discs. But if you keep only finitely many, the largest of them stops before the fence, and a ring of grass stays uncovered.

![Figure 7. Discs that grow towards the fence. All together cover the meadow without its fence, but finitely many always leave a ring of grass.](figs/07-en.svg)

In $\mathbb R^n$ this test gives the same compact sets as ours. We take that on trust here. The reason is in Chapter 5 of the volume G1, and we shall not use this test.

## The road so far

![Figure 8. From the dream to the compact set.](figs/08-en.svg)

That night the shepherd dreamed of the herd again. This time he counted seventeen sheep through the gate, shut it, and slept until the morning.

Behind his house there is an old wall of earth, which becomes thinner and thinner until it ends beside a post. Oliver has walked to this post from twenty sides, always straight ahead, and each time the height of the ground went to $0$. The goat has walked to it as well, and she says nothing. If the height goes to $0$ along every straight way, does it go to $0$ for everybody who walks there? That is the next tale.

## The mathematical secret

> **Bounded:** $A$ is bounded if there is an $R$ with $\lVert x\rVert\le R$ for all $x\in A$.
>
> **Theorem of Bolzano and Weierstrass:** every bounded sequence in $\mathbb R^n$ has a convergent subsequence.
>
> **Compact:** $K$ is compact if every sequence in $K$ has a subsequence that converges to a point of $K$.
>
> **Theorem of Heine and Borel:** a set $K\subseteq\mathbb R^n$ is compact exactly when it is closed and bounded.

How to read the signs: $\mathbb R^n$ is the set of all points with $n$ coordinates. The sign $\lVert x\rVert$ is the distance from $x$ to the middle post, the point with all coordinates $0$. The sign $\in$ says "is in", and $\subseteq$ says "lies completely in".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Bounded | One large circle round the whole set | Keep the bell from going away into the distance |
| Busy quarter | Fold the map and keep a quarter with endlessly many rings | Find a crowd without knowing any rule |
| Bolzano and Weierstrass | Squares one inside the other, one ring from each | Get a limit from any bounded list |
| First the east, then the north | The hay at $(40,\ -30)$ | Choose the second time only from what is left |
| Compact | No bell gets away | Be sure that the crowd is in the set |
| Heine and Borel | The fence belongs to it, and it goes all the way round | Test a set with two questions |

## Think about it

1. A strip between two hedges consists of all places $(x,\ y)$ with $0\le x\le10$. Is it closed? Is it compact? If it is not, find a bell that gets away.
2. Ring $k$ of a bell comes from $\bigl((-1)^k,\ \frac1k\bigr)$. At which places do its rings crowd?
3. Two compact sets are put together. Is the result compact? And what about endlessly many compact sets together?

::: {.answers}
**Answers.** 1. It is closed, because it has both hedges, but it is not bounded, so it is not compact. A bell with ring $k$ at $(5,\ k)$ gets away. 2. At $(1,\ 0)$, where the even rings go, and at $(-1,\ 0)$, where the odd rings go. 3. Yes, two together are closed and bounded again. With endlessly many this can fail. The single posts at $(1,\ 0)$, $(2,\ 0)$, $(3,\ 0)$ and so on are compact one by one, but together they are not bounded.
:::

## History notes

**A word without a reason.** Maurice Fréchet introduced the word "compact" in 1906, with a meaning close to ours. Not everybody liked it. Schönflies proposed something like "lückenlos", without gaps, but the short word stayed. Near the end of his long life Fréchet was asked why he had chosen it. He could only offer a guess, and he added: "This is a hypothesis because I have completely forgotten the reasons for my choice!"

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", entry on compact, MacTutor.*

**Crabs that need the road.** Christmas Island in the Indian Ocean is a bounded place with a great number of red crabs. With the first rain of the wet season, usually in October or November, they leave their homes all over the island at the same time and march to the sea. Then parts of the roads are closed, and there are even bridges for crabs over the roads.

*Source: Parks Australia, "Red crab migration", Christmas Island National Park.*
