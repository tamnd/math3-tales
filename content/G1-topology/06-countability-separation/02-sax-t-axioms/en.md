---
title: Two Men in Fog Street
form: 2
quote: "I am Alfred. If there is cake in the parcel, I am Wilfred."
by: "One of the two men in Fog Street"
---

For nine years Alfred had been reading Wilfred's letters, and he had become fond of Wilfred's aunt.

It was nobody's fault. The two men lived in Fog Street, where the fog comes up from the canal and never quite goes away, and the postman could not tell them apart. He took Edmund there, with his new directory and his brass magnifying glass, and Alice, Oliver and Professor Abel came along to see. Two men sat on a bench. Edmund looked at them through the glass for some time and said that one had a slightly larger nose.

"The directory has no noses," said Professor Abel.

That was the trouble. In Topolia the postman finds a person by the open districts. Each town decides for itself which districts are open. The only law is that the empty district and the whole town are open, and that whatever is joined from open districts, or shared by two of them, is open again. And Fog Street had only these two: the empty one, and the whole street. Whatever district had Alfred in it, had Wilfred in it too.

![Figure 1. Fog Street. The only open district that is not empty holds both men. A dashed edge is the edge of an open district.](figs/01-en.svg)

::: {.verse}
**Letters from the Aunt**

| "Dear Wilfred," wrote the aunt in May,
|     "Your cough has made me sad."
| So Alfred stayed in bed all day
|     With the cough that Wilfred had.
|
| "Dear Wilfred, eat an egg at eight."
|     And Alfred ate the egg,
| While Wilfred at the garden gate
|     Stood hungry on one leg.
|
| The postman sighed, "I cannot choose.
|     I've searched from end to end.
| No open district holds the one
|     Without his foggy friend."
:::

What is the smallest repair that will do? The town council repairs nothing without a committee, and so it went one step at a time.

## A brass plate for Alfred

First the council gave Alfred a brass plate, and with it one new open district in which he lived alone. Now there is an open district with Alfred and without Wilfred. A space has the property $T_0$ (say "T nought") if this works for any two different points: some open set holds one of them and not the other.

One of them. The rule does not let us choose which. A letter for Alfred now goes to the district $\{A\}$ and nowhere else. But the aunt writes to Wilfred, and the only open district with Wilfred in it is still the whole street. So Alfred went on reading her letters, now with a brass plate.

The next committee was more careful. A space is $T_1$ if, for any two different points $x$ and $y$, some open set holds $x$ and not $y$. As $x$ and $y$ can change places, it must work both ways round. So Wilfred got a plate too.

![Figure 2. Three lists of open districts for the same two men. Each row is one district of the list, and a filled circle is a man who lives in it.](figs/02-en.svg)

| Fog Street | Open districts | $T_0$ | $T_1$ | Who reads the aunt's letter |
|---|---|---|---|---|
| In the old days | $\varnothing,\ \{A,W\}$ | no | no | either of them |
| After the first plate | $\varnothing,\ \{A\},\ \{A,W\}$ | yes | no | still either of them |
| After the second plate | $\varnothing,\ \{A\},\ \{W\},\ \{A,W\}$ | yes | yes | Wilfred |

There is another way to say $T_1$. Take any person $y$. Everybody else has an open district without $y$. Join all these districts, and the result is open again: it is everybody except $y$. A set is **closed** when all the others together are open, so $y$ alone is a closed set. In a $T_1$ space each point is closed, and it works backwards too.

![Figure 3. Each of the others has an open district that leaves y out. Together these districts are everybody except y. So y alone is closed, which we draw with a solid edge.](figs/03-en.svg)

For Fog Street that is the end of the story. If a town has only finitely many people and each single person is closed, then every group is closed, and so every group is open as well. Nothing is left to repair. A finite town stops at $T_0$ at the latest, or it goes all the way up. The rest of this tale is about towns that never end.

## The suburb where everybody has post

Beyond the tram stop lies a suburb with a house for each of the numbers $1,2,3$ and so on. It is a thrifty place: an open district may leave out only finitely many houses, or else it is empty. You can leave out any one house you like, so the suburb is $T_1$. Oliver thought that its postman must be the happiest in the land.

The man could not even say where he was going. He walks from house $1$ to house $2$ to house $3$, and never turns back. Take any open district around Mrs Finch. It leaves out only finitely many houses, so some day he has passed the last of them, and from then on he never leaves her district again. That is what it means that a walk, a sequence of points, **converges** to Mrs Finch. By the same reasoning he converges to the baker, and to everybody else. One single walk arrives at every house in the suburb.

![Figure 4. Two open districts of the suburb. Each leaves out a few houses, and no two that are not empty can avoid each other: here houses 1, 4, 6 and all from 9 on are in both.](figs/04-en.svg)

The two districts of two neighbours always meet, and that is the reason. So the third step asks for more. A space is **Hausdorff**, or $T_2$, if any two different points $x$ and $y$ have open sets $U$ around $x$ and $V$ around $y$ with no common point. We write this as $U\cap V=\varnothing$. In such a space no walk can arrive at two places. From some day on the postman would have to be always in $U$, and from some day on always in $V$, and nobody is in both.

![Figure 5. In a Hausdorff space two points have districts that do not meet. From some step on, the walk stays in U, so it cannot also stay in V.](figs/05-en.svg)

## Districts that do not want to meet

Now it was no longer only about persons. Whole groups had begun to complain about each other. The council heard only closed groups (the next tale shows why), and it wrote two more tests.

A space is **regular** if it is $T_1$ and each point $x$ and each closed set $F$ without $x$ have open sets around them with no common point. It is **normal** if it is $T_1$ and any two closed sets $F$ and $G$ with no common point have such open sets. On Long Street, the street with a house for each real number, the house $0$ and the closed group $[1,2]$ get $(-0.5,\ 0.5)$ and $(0.5,\ 2.5)$. A second closed group $[3,4]$ gets $(2.5,\ 4.5)$, and it does not meet the district of $[1,2]$ either.

![Figure 6. On the left the test of a regular space, a point and a closed set. On the right the test of a normal space, two closed sets. Solid edges are closed, dashed edges are open.](figs/06-en.svg)

Why does $T_1$ stand there again? Oliver called it a waste of ink. Then try the two tests on Fog Street as it was in the old days. The closed sets there are nobody and everybody. There is no point outside "everybody" and no second group to be parted from it, so there is nothing to separate, and Fog Street passes both tests without lifting a finger. It would have won a medal for normality. So here, as in the handbook that these tales follow, $T_1$ is a part of regular and a part of normal. Some books use the two words for the test alone.

With $T_1$ on board, each step contains the ones below. Points are closed, so the test for two closed sets includes the test for a point and a closed set, and this includes the test for two points.

## The trombone at number 0

Does it also go up by itself? Any two persons can be kept apart on Long Street. A trombonist lives at number $0$. The guild of the light sleepers lives at $1,\frac12,\frac13,\frac14$ and so on, for ever closer to the trombone. So the sleepers asked the council for a favour, and got it. All old open districts stay open. New ones come from the old intervals: take the houses of the guild out of an interval, and what is left counts as open too. For example, $(-0.3,\ 0.3)$ without $\frac14,\frac15,\frac16,\ldots$ is now open. And so is every union of old and new ones.

All the old districts are still there, so the street is still Hausdorff. And the sleepers have become a closed set, because everybody else together is now open. The trombonist is not one of them. Can we part him from the guild?

His district $U$ must hold an interval around $0$, perhaps without its sleepers. Say it holds $(-0.3,\ 0.3)$ without them. The guild's district $V$ must hold the sleeper at $\frac14$. The new intervals have no sleepers in them, so none of them holds him, and $V$ must hold a whole old interval around $\frac14$, perhaps only $(0.24,\ 0.26)$. But the house $0.255$ belongs to no sleeper, and so it lies in $U$ and also in $V$.

![Figure 7. The trombonist at 0 and the first twelve light sleepers. The district U may leave out each sleeper, but the district V needs some room around each of them, and there the two meet.](figs/07-en.svg)

However small a district the trombonist chooses, some sleeper $\frac1n$ lies between its ends, and the same thing happens there. The street is Hausdorff and not regular. Each light sleeper alone can be protected from the trombone, but the whole guild at once cannot.

## The road so far

Each step of the ladder now has a town that stops on it. The one that is regular and not normal had to be ordered from the Lost Letters office, and will be delivered in tale 6.4.

![Figure 8. The ladder. Each step contains all the steps below it, and beside each step stands a space that climbs no higher.](figs/08-en.svg)

| Step | What can be kept apart | Who stops here |
|---|---|---|
| Below the ladder | not even one of two points, for some two of them | Fog Street in the old days |
| $T_0$ | one of two points, we cannot choose which | Fog Street with one plate |
| $T_1$ | each of two points, but their districts may meet | The suburb |
| Hausdorff, $T_2$ | any two points | The street of the trombone |
| Regular | a point and a closed set | The two clocks of tale 6.4 |
| Normal | two closed sets | This is the top: Long Street, as tale 6.3 shows |

::: {.verse}
**The Ladder**

| On step T nought just one gets out,
|     On T one either can.
| On Hausdorff's step two hedges grow,
|     One round each single man.
|
| The regular can part a crowd
|     From one who sleeps alone,
| And on the top, two crowds may snore,
|     Each in a wood of its own.
|
| And on the ground in Fog Street sit
|     Two men with cups of tea,
| The postman asks which one is which,
|     And both of them say: "Me."
:::

The aunt, by the way, soon missed something. All her answers now came in one hand, and she had always thought that Wilfred's handwriting changed with the weather.

When they came back to the post office, a brick lay on the counter, and there was a hole in the window. Round the brick was a paper: *To the blacksmiths. We wish to sleep. The astronomers.* Here were two whole closed sets with no common person. In which towns can one be certain that there is a fence between them?

## The mathematical secret

> A topological space $X$ is
>
> **$T_0$** if for any two different points some open set holds one of them and not the other,
>
> **$T_1$** if for any two different points $x,y$ some open set holds $x$ and not $y$,
>
> **Hausdorff** ($T_2$) if any two different points $x,y$ have open sets $U\ni x$ and $V\ni y$ with $U\cap V=\varnothing$,
>
> **regular** if it is $T_1$, and for each closed $F$ and each $x\notin F$ there are open sets $U\ni x$ and $V\supseteq F$ with $U\cap V=\varnothing$,
>
> **normal** if it is $T_1$, and for any two closed sets $F,G$ with $F\cap G=\varnothing$ there are open sets $U\supseteq F$ and $V\supseteq G$ with $U\cap V=\varnothing$.
>
> **Theorem.** Normal gives regular, regular gives Hausdorff, Hausdorff gives $T_1$, and $T_1$ gives $T_0$. No arrow can be turned round. A space is $T_1$ exactly when each set $\{x\}$ is closed.

How to read the signs: $U\ni x$ is $x\in U$ read from the other side, "the set $U$ holds $x$". $x\notin F$ says that $x$ is not in $F$. $V\supseteq F$ says that $V$ holds all of $F$. $U\cap V$ is the part that $U$ and $V$ share, and $\varnothing$ is the empty set.

There is a second way to say regular, and it is handy in proofs. A $T_1$ space is regular exactly when each point $x$ with an open set $U$ around it has a smaller open set $V$ around it with $x\in V\subseteq\overline V\subseteq U$: a hedge inside the hedge, whose closure still fits. (Put everybody outside $U$ into the test as the closed set $F$.) For a normal space the same is true with a closed set in the place of $x$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $T_0$ | One brass plate | Tell two points apart at all |
| $T_1$ | Each person can be left out | Make each point a closed set |
| Hausdorff | Two hedges round two men | A walk arrives at one place at most |
| Regular | One sleeper and a noisy crowd | Fit a smaller closure inside each open set |
| Normal | Two crowds, two fences | Part any two closed sets that share no point |
| $T_1$ inside regular and normal | Fog Street gets no medal | Make the ladder a ladder |

## Think about it

1. A town with three people has the open districts $\varnothing$, $\{a\}$, $\{b,c\}$ and $\{a,b,c\}$. Can each point be parted from each closed set without it? Is the town regular?
2. Why does the postman of the suburb not converge to everybody if he only walks to and fro between houses 1 and 2?
3. The council of the trombone street takes the favour back, and only the old districts are open. Are the light sleepers still a closed set?

::: {.answers}
**Answers.** 1. Yes, and still no. The closed sets are the same four sets, and $\{a\}$ and $\{b,c\}$ are open sets that do not meet, so every test with a closed set succeeds. But $b$ and $c$ share all their districts, so the town is not even $T_0$. This is Fog Street with one more resident. 2. The district of everybody except house 1 is open. Mrs Finch at house 5 lives in it, and the postman leaves it every second day. He converges to her exactly when he visits each other house only finitely often. 3. No. Without the favour, each open district around $0$ holds sleepers, so $0$ is in their closure. There is no longer a test for the trombonist and the guild to fail.
:::

## History notes

**A letter with two meanings.** The names $T_0$ to $T_4$ look like a good filing system, with $T_3$ for regular and $T_4$ for normal, and they are not quite one. The trouble begins with $T_3$. For some authors "regular" and "$T_3$" are the same thing, for others $T_3$ means regular and $T_1$, and for a third group regular means $T_3$ and $T_1$. The *Encyclopedia of Mathematics* warns its readers that there is no single convention, and it names a textbook for each of the three. The step $T_0$ is called after Andrey Kolmogorov, and $T_2$ after Felix Hausdorff. So a committee can repair Fog Street, but not the names of the repairs.

*Source: Encyclopedia of Mathematics, "Separation axiom" and "Kolmogorov space".*

**Two hedges from the start.** When Felix Hausdorff set down his laws for a space in 1914, one of them was that two different points have neighbourhoods without a common point. So Fog Street was not a space for him at all, and neither was the suburb. The weaker and the stronger steps came in the years after, when people began to study places without a ruler. Hausdorff was a professor in Bonn. In 1935 a law of the Nazi regime forced him out because he was a Jew. He went on working, but his results could no longer be printed in Germany. In January 1942, when he was to be interned, he, his wife and her sister took their own lives.

*Source: J. J. O'Connor and E. F. Robertson, "Felix Hausdorff", MacTutor History of Mathematics; Math 3.0 Handbook, G1, notes to Chapter 6.*
