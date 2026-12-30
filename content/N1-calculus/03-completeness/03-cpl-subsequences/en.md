---
title: The Gull That Always Comes Back
form: 2
quote: "I put it on the left, and she went right. I put it on the right, and she went for my hat."
by: "Kolumm, with the dish still in his hand"
---

On Monday the gull took Kolumm's sandwich, on Tuesday she took the next one, and on Wednesday he bought a dish of fish. A gull who has fish within reach leaves a sandwich alone. The dish had one screw. It could be fixed to the wall in one place, and there it would stay for ever. The question was where.

The gull lives over lock six. The wall there is four metres long, and in the middle of it stands a lamp. Every hour the bell frightens the gull, she flies up, and she comes down again somewhere else on the wall. Kolumm had made a list. It is a sequence, like the chalk marks of lock one, with one number for each bell and no last bell. He measured in metres from the lamp, to the right with plus and to the left with minus.

| Bell $n$ | Place $a_n$ (m) | Side |
|---:|---:|---|
| 1 | −1.500 | left |
| 2 | 1.000 | right |
| 3 | −0.833 | left |
| 4 | 0.750 | right |
| 5 | −0.700 | left |
| 6 | 0.667 | right |
| 7 | −0.643 | left |

The gull had a rule in those days. At odd bells she sat on the left, at even bells on the right, and always $\frac12+\frac1n$ of a metre from the lamp. The list does not settle, she goes to and fro without end. So there seems to be no place for the dish. But Kolumm does not ask that she stays. He asks that she comes near the dish *again and again*, however late it gets.

![Figure 1. The wall of lock six with the lamp in the middle, and the landings of the first ten bells. The landings of bells 7 to 10 lie close to those of bells 5 and 6 and have no number here.](figs/01-en.svg)

## Lines that are kept

Kolumm took a ruler and struck out all the even bells. What was left settles very well.

| Line $k$ of what is left | Bell $n_k$ | Place (m) | Distance from $-\frac12$ (m) |
|---:|---:|---:|---:|
| 1 | 1 | −1.500 | 1 |
| 2 | 3 | −0.833 | 1/3 |
| 3 | 5 | −0.700 | 1/5 |
| 4 | 7 | −0.643 | 1/7 |
| $k$ | $2k-1$ | | $\frac1{2k-1}$ |

Such a list is called a **subsequence**. One may strike out as many lines as one likes, provided that endlessly many are left. The order stays, and no line is used twice. The small sign $n_k$ is the bell that stands in line $k$ of what is left. Here $n_1=1$, $n_2=3$, $n_3=5$. The list $a_2,a_1,a_3$ and so on is no subsequence, because it changes the order. Nor is $a_1,a_1,a_2,a_2$ and so on.

The odd bells go to $-\frac12$, and the even bells go to $\frac12$. The dish may stand half a metre to the left of the lamp. It may just as well stand half a metre to the right. The gull never lands *on* either of these places. She only comes near, and then nearer.

"Then buy a second dish," said Oliver. It was the best thing that anybody said that morning. A list of landings may have two such places, or many more, and one dish for each is a sound plan.

![Figure 2. The same landings, bell after bell, with right drawn upwards. The kept lines, in orange, go to −½, and the others go to ½.](figs/02-en.svg)

::: {.verse}
**The Keeper and the Dish**

| He set down the dish on the left of the light,
|     And the bell rang, and over she flew.
| He carried it, running, across to the right,
|     And she went to the left. Wouldn't you?
|
| "Let it stand in one place. You are running in vain.
|     She has gone, but she won't disappear.
| She goes off, and comes back, and goes off once again,
|     And she lands every time nearer here."
:::

## Two places mean no limit

The two places prove something. Suppose that a whole list converges to $L$. You name how near, and from some bell $N$ on all landings are that near to $L$. Now strike out lines. The second line that is left can't be earlier than bell $2$, the third can't be earlier than bell $3$, and line $k$ can't be earlier than bell $k$. So from line $N$ on all the kept landings belong to bell $N$ or later bells, and they are that near to $L$ as well.

*A subsequence of a convergent sequence goes to the same limit.* The gull's list has two subsequences that go to different places. So the whole list has no limit. This is a quick way to show that something does not settle: find two parts of it that go to different places.

## A gull without a rule

On Thursday the rule was gone. The gull landed on the left, on the left again, near the lamp, at the far end, and nobody could say what came next. Only one thing was certain: she stayed on the wall. The list was **bounded**, all its numbers lay between $-2$ and $2$.

Is there still a place for the dish? One would like to say that from such a bird one can't expect anything. Professor Abel took a piece of chalk and drew a line across the middle of the wall.

On which half does the gull land endlessly often? Perhaps on both. But it can't be neither. If she came to the left half only $300$ times and to the right half only five million times, there would be five million and three hundred landings in all, and then the list would be at an end. The list has no end. *So at least one half gets endlessly many landings.* Take that one.

It is two metres long. Now divide it again, and for the same reason one of its halves gets endlessly many. Take that one, and divide it. The piece is always half as long as the piece before, and it always gets endlessly many landings.

| How often divided | Length of the piece | Landings in the piece |
|---:|---:|---|
| 0 | 4 m | endlessly many |
| 1 | 2 m | endlessly many |
| 2 | 1 m | endlessly many |
| 5 | 12.5 cm | endlessly many |
| 10 | about 4 mm | endlessly many |

Each piece lies inside the one before it, and the lengths go to $0$. Both ends of a piece belong to it. Such a piece is called *closed*, and $[a,b]$ is the closed piece from $a$ to $b$. Chapter 1 has told what happens then: closed pieces, one inside the other, have a number in common, because the number line has no gaps. Let $x$ be this number. That is where the dish goes.

To see that this does what it should, we try it with the list from Wednesday, where we know the answer. Both halves get endlessly many landings there. In such a case either half will do, and here we always take the left one.

![Figure 3. The wall of Wednesday, divided five times. The orange piece always gets endlessly many landings, and it closes in on −½. On its right stands the bell that was chosen.](figs/03-en.svg)

The pieces are $[-2,0]$, then $[-1,0]$, then $\left[-1,-\frac12\right]$, and they close in on $-\frac12$. With the right half at the first step they would close in on $\frac12$. The place that one finds may be one of several.

Now we still need the subsequence, and we choose it one landing at a time. From the first piece take any landing, say bell $1$. From the second piece take one that comes *later*. There must be one, since the piece gets endlessly many landings and only a finite number of bells have rung so far. In the third piece again a later one, and so on. On Wednesday's list this can give the bells $1,3,5,7,9$. The landing that we chose as number $k$ is $a_{n_k}$. It lies in the piece that we get after dividing $k$ times. The place $x$ lies in this piece too, and its length is $4$ metres divided by $2^k$. So

$$|a_{n_k}-x|\le\frac4{2^k},$$

and this goes to $0$. Nothing in it needed a rule. It was enough that the gull stays on the wall.

This is the **Bolzano-Weierstrass theorem**: every bounded sequence has a subsequence that converges.

## Which half?

Kolumm had listened with the dish in one hand and the screwdriver in the other. He walked up to the line and asked which half it was.

At least one of the two, said the Professor.

Kolumm asked *which*.

That can't be read from the list. A hundred landings on the left tell nothing about the bells that have not rung yet. The proof shows that one of the halves will do. It does not show how to find out which. For Wednesday's gull one knows the rule, and so one can decide. For Thursday's gull no amount of watching is enough. The place is there. Nobody can point to it. While this was being explained to Kolumm, the gull ate the fish.

![Figure 4. Thursday: forty landings without a rule. Each half already has many, and that does not tell which half will get endlessly many.](figs/04-en.svg)

::: {.verse}
**Which Half?**

| Cut the wall across the middle.
| One half keeps her. Here's the riddle:
| Is it left or is it right?
| No one tells you, day or night.
|
| Halve the half, and halve it twice.
| Every time you keep one slice,
| Till the last that you have seen
| Is no wider than a bean.
:::

## The lookouts, and the open sea

There is a second way to the same theorem, and it uses lock one. Call a landing a *lookout* if no later landing is further to the right. Then there are two cases.

*There are endlessly many lookouts.* Then keep just these. On Wednesday they are the landings on the right, $1$, $0.75$, $0.667$, $0.625$ and so on. After a lookout nothing lies further to the right, and so the next lookout does not either. The kept places decrease.

*The lookouts come to an end, or there are none.* Take a gull who goes a little further out each time: $-0.5$, $1$, $-1.167$, $1.25$, $-1.3$, $1.333$. She has no lookout, so begin with her first landing. In a list with some lookouts, begin after the last of them. From there on no landing is a lookout, so after each one there is a later one further to the right. Go to that one, and from there again to a later one further to the right. Here this gives $-0.5$, $1$, $1.25$, $1.333$ and so on. The kept places increase.

Either way one gets a *monotone* subsequence. This works for each sequence whatever. If the sequence is bounded too, the monotone convergence theorem from lock one does the rest.

![Figure 5. Two lists, with right drawn upwards. In the first there are endlessly many lookouts. No later point lies above the dotted line of a lookout. In the second there is no lookout, and one can always climb on.](figs/05-en.svg)

Without the wall all this fails. Take a gull who flies out to sea, one metre further at each bell: $a_n=n$. One can strike out lines as one likes, what is left goes out to sea as well. The proof stops at its first step, because there is no wall to divide.

What is the theorem good for? Somebody looks for the highest place on a road between two villages. He puts up a flag, then a flag at a higher place, and so on, so that the heights go to their supremum. The flags may jump from one end of the road to the other. But the road is bounded, so some of the flags form a subsequence that goes to one place. Chapter 5 will show that no place on the road is higher than this one. There may be others that are just as high.

## The road so far

![Figure 6. From a list that does not settle to a place for the dish.](figs/06-en.svg)

In the end Kolumm fixed the dish beside the lamp, in the middle, because there the screw held best. For a screw it was the best place, and for a dish the worst one. By Wednesday's rule the gull always lands more than half a metre from the lamp.

On his way home he thought about lock eight. Its marks jump up and down like the gull, but the jumps get smaller, and he had the feeling that this water has only *one* place. Can one know such a thing from the marks, without knowing the place?

## The mathematical secret

> **Subsequence.** If $n_1<n_2<n_3<\cdots$ are natural numbers, then $a_{n_1},a_{n_2},a_{n_3},\ldots$ is a subsequence of $(a_n)$. In it $n_k\ge k$.
>
> **The same limit.** If $a_n\to L$, then every subsequence goes to $L$ too. So a sequence with two subsequences that have different limits diverges.
>
> **Bolzano-Weierstrass.** Every bounded sequence of real numbers has a convergent subsequence.
>
> **Monotone subsequence.** Every sequence of real numbers has a monotone subsequence.

The sign $(a_n)$ means the whole sequence $a_1,a_2,a_3$ and so on, and $a_n\to L$ is short for "converges to $L$". A sequence that has no limit diverges.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Subsequence | Lines struck out with a ruler | Look at a part that behaves well |
| Two places, no limit | The dish on the left, the dish on the right | Show quickly that something diverges |
| At least one half | Two finite counts make a finite count | The step that needs no rule |
| Halving | A piece of wall as wide as a bean | Catch a place from outside |
| Lookout | Nobody later sits further to the right | A monotone subsequence in each sequence |
| "There is" and "here it is" | Kolumm asks which half | Know what a proof gives and what it doesn't |

## Think about it

1. Which of these are subsequences of $a_1,a_2,a_3,\ldots$? First $a_1,a_4,a_9,a_{16},\ldots$, second $a_2,a_2,a_3,a_3,\ldots$, third $a_5,a_4,a_6,a_7,\ldots$
2. A gull lands at $1$, $2$, $\frac13$, $4$, $\frac15$, $6$, $\frac17$ and so on. Her list is not bounded. Is there a place for the dish all the same? Does the list converge?
3. Which landings of the list $a_n=\frac1n$ are lookouts? And which of the list $a_n=n$?

::: {.answers}
**Answers.** 1. Only the first. The second uses lines twice, the third changes the order. 2. Yes, at $0$: the odd bells give $1,\frac13,\frac15,\frac17$, and these go to $0$. The theorem promises a place if there is a wall. Without a wall there may be one by luck. The list does not converge, because the even bells give $2,4,6$ and pass every number. 3. In $\frac1n$ every landing is a lookout, for all later ones are further to the left. In $a_n=n$ there is none, for the next one is always further to the right.
:::

## History notes

**The two men in the name.** Bernard Bolzano lived in Prague and published a paper in 1817 that was meant to free the idea of a limit from pictures. According to MacTutor his ideas became well known only after his death. According to the Encyclopedia of Mathematics he had proved the theorem with the gull's place, and Karl Weierstrass found it later, independently of him. So the name joins two people who did not work together.

*Sources: J. J. O'Connor and E. F. Robertson, "Bernard Bolzano", MacTutor. "Bolzano-Weierstrass theorem", Encyclopedia of Mathematics.*

**Lions, wolves and mistakes.** In 1982 Edward Gauss described a method to find a mistake in a computer program. He called it the "wolf fence". He says that it grew out of a method called "Lions in South Africa", which he had taught since the days of the first machines with vacuum tubes. In our own words: the program is the wall, the mistake sits somewhere on it, and one divides. The programmer can run one half and see whether the mistake is in it. That is the whole difference from Kolumm, who had no way to ask his wall which half it was.

*Source: E. J. Gauss, "The 'Wolf Fence' algorithm for debugging", Communications of the ACM 25 (1982), p. 780 (abstract).*
