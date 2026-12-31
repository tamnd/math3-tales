---
title: A Little More Each Night
form: 2
quote: "This side up. If not today, then some other day."
by: "Label on the trunk of the retired judge"
---

The trunk of the retired judge had been travelling after him for eleven years, and one evening, shortly before the gong, it arrived. It was covered with the labels of many harbours. In it lay forty volumes of law. The porter walked around it twice. Then he put one hand under it, and took the hand away again.

For a suitcase he throws his coin until it shows a head. A trunk like this one, he explained, had to be slept on. So there would be one throw each evening, when the gong sounds. If it is a head, he carries the trunk up to room $3$. If it is a tail, everybody goes to bed.

The judge wanted this in writing. He put a sheet on the counter: *The trunk will go up on some evening.* But in this town nobody signs a sentence like that without a number beside it, and the porter chewed his pencil. What should he write?

## Evening by evening

Alice began with what they knew. The coin is good, and no throw remembers the one before. In three evenings there are eight equally heavy rows of heads and tails, and only one of them, TTT, leaves the trunk in the hall. So it is up after three evenings with the chance $\tfrac78$. In the same way it goes with every number of evenings, because there is always a single row without a head.

| Evenings | It is still in the hall | It is up | What this evening added |
|---:|---:|---:|---:|
| 1 | 1/2 | 1/2 | 1/2 |
| 2 | 1/4 | 3/4 | 1/4 |
| 3 | 1/8 | 7/8 | 1/8 |
| 4 | 1/16 | 15/16 | 1/16 |
| 10 | 1/1024 | 1023/1024 | 1/1024 |

The chance grows each night, but on no night is it $1$.

"Then I cannot get a $1$," said the judge, who knew how to read a table. "Name any evening you like. On that evening there is a doubt."

![Figure 1. The chance that the trunk is up. Each evening adds a piece, and no evening reaches the upper line.](figs/01-en.svg)

He was right about each evening. But there was no date on his sheet. *It is up by the tenth evening* is one event, and *it goes up on some evening* is another, and the second is larger than all those with a date. If the trunk is up by the third evening, then it is also up by the fourth, by the fifth and by the tenth. The events grow, each lies in the next. And *some evening* is what one gets when one puts them all together.

So what is the chance of the large one? It contains each of the others, so it is at least $\tfrac12$, at least $\tfrac78$, at least $\tfrac{1023}{1024}$. Is there a number below $1$ that is at least as large as all of these? No, because the doubt halves every evening and gets below every gap, however small. And a chance is never above $1$. So the porter may write a $1$.

## Can something arrive at the end?

The judge did not take up his pen yet. This time, he said, the ceiling had helped. The numbers ran to $1$, and no chance is above $1$, so nothing else was left for the large event. But if the numbers run to something smaller than $1$, there is room above it, and then this reason says nothing.

He had such a case. On even evenings he plays cards and does not like to be disturbed. How likely is it that the trunk goes up on some evening, and that this evening is an odd one? Alice added the pieces of the odd evenings only. After one evening she had $\tfrac12$, after three $\tfrac58$, after five $\tfrac{21}{32}$, and this runs to $\tfrac23$. Is $\tfrac23$ the chance? Or may something more be added at the very end, after all the evenings?

The judge had seen such a thing happen, with his own slipper. We remember his verdict: for each finite set of rooms $0$. Now let us search the hotel one room after another. *It is in one of the first ten rooms* has the chance $0$, *in one of the first thousand* has the chance $0$. These events grow too. And all of them together are the whole hotel, where the slipper is for sure, with the chance $1$.

![Figure 2. The verdicts of the judge about the first n rooms, and about all rooms. The numbers stay at 0, and the last one is 1.](figs/02-en.svg)

That is a jump. The numbers stand still at $0$, and what they run to is $0$, but the large event has a $1$. So it does not go without saying that the chances of growing events run to the chance of all of them together. Something has to forbid the jump.

## Ring by ring

It hangs on the wall, in the third place. Alice drew the growing events as yards, each around the one before, and then she did not look at the yards any more. She looked at what is new in each of them.

![Figure 3. Growing events. Yard 1 and the rings around it do not overlap, and together they are the whole.](figs/03-en.svg)

Yard $1$ is *up by evening $1$*. Ring $2$ is what the second yard adds, *up by evening $2$, but not before*. Ring $3$ is *up by evening $3$, but not before*, and so on. No outcome lies in two rings, because the trunk goes up only once. And yard $1$ with all the rings is *some evening*. The rings are disjoint and they stand in an endless list. That is the case for which the long rule was written:

$$\mathbb P(\text{some evening})=\mathbb P(\text{yard }1)+\mathbb P(\text{ring }2)+\mathbb P(\text{ring }3)+\cdots$$

Now what is an endless sum? One adds one piece after another and looks where this runs to. After the first piece one has the chance of yard $1$, after two pieces the chance of yard $2$, after ten the chance of yard $10$. So the endless sum runs through the very numbers in the table. Nothing can come in at the end, for each piece of weight lies in some ring, and each ring has its evening.

Only one thing was used about the trunk: that each event lies in the next. So this holds for all events that grow. **If events grow, their chances run to the chance that at least one of them happens.** One says that a probability is **continuous**, because it does not jump. The odd evenings get their $\tfrac23$, and nothing more. The verdicts about the slipper jumped, and so they must break the third rule.

## The other way: down

"And how likely is it," asked the judge, "that the trunk stays down here for ever?"

*Still in the hall after $n$ evenings* are events that shrink. What do they all have in common? Only the evenings without end on which nothing but tails comes. One can use the same reason. The opposites of shrinking events grow, and to each chance belongs $1$ minus the other. If the opposites do not jump, then neither do these: **if events shrink, their chances run to the chance that all of them happen.** So the trunk stays down for ever with the chance $0$.

Oliver had waited for this with his cup of dice. What about a six, if one throws without end?

| Throws of one die | No six so far |
|---:|---:|
| 1 | 0.83333 |
| 4 | 0.48225 |
| 10 | 0.16151 |
| 25 | 0.01048 |
| 50 | 0.00011 |

In each row stands $\tfrac56$ multiplied by itself as many times as there are throws. It falls slowly at first, but it runs to $0$. *Never a six* has the chance $0$, and *a six at some time* has the chance $1$. No single throw takes the chance to $1$. The $1$ is the chance of an event about all the endlessly many throws, and the table has no row for that.

![Figure 4. No six so far. The columns run to 0, and that is the chance of never a six.](figs/04-en.svg)

Is it certain, then? There is an old habit of words here. The row without any six is a possible row, as each of Bodmur's evenings was. It only has the chance $0$. So one does not say *certain* but **almost surely**, and this word means that the chance is $1$.

Bodmur had listened, and he was troubled. He knew events that shrink, he said, and his do not run to $0$. He counts his rooms: from room $1$ on there are endlessly many, from room $2$ on endlessly many, from room $1000$ on still endlessly many. And which room is in all these sets? None. Room $1000$ is missing as soon as one begins at $1001$.

![Figure 5. The rooms from n on. Each row is endless, and no room is in all the rows.](figs/05-en.svg)

So the number of rooms jumps from endless to $0$. Counting rooms keeps the first rule and the long one. But it does not keep the second rule: all rooms together are not $1$ but endlessly many. And on the way down we needed the $1$, each time we took *$1$ minus the chance*. With endlessly many rooms this subtraction fails. Take the rooms from $4$ on away from all the rooms, and three are left. Take the even rooms away, and endlessly many are left. Both times one has taken endless from endless. So the reason for the way down holds only if the whole is finite. The way up holds for counting too.

::: {.verse}
**The Judge Asks for a Date**

| *Will it be up by Monday night?*
|     I could not swear to that.
| *By Friday, then?* More likely so,
|     But do not bet your hat.
|
| For any night that you can name
|     A doubt goes up to bed.
| It halves with every further night,
|     But it is never dead.
|
| *And some night, with no date at all?*
|     For that I give a one.
| Just do not ask me on which night
|     The carrying is done.
:::

## The road so far

![Figure 6. From the evenings with a date to the evening without one.](figs/06-en.svg)

The porter wrote a $1$ beside the sentence and signed. When the gong sounded he threw. It was a tail, and everybody went to bed. On the second evening it was a tail too. On the third evening it was a head, and he sighed, spat into his hands and asked for the key of room $3$.

Bodmur turned to the board behind him. Endlessly many keys hang there, and on each hangs a small weight of lead. The whole board carries exactly one pound, no more and no less. Oliver would have made all the weights alike, to be fair. Can he?

## The mathematical secret

> Let $A_1,A_2,A_3,\dots$ be events.
>
> **From below.** If $A_1\subseteq A_2\subseteq A_3\subseteq\cdots$ and $A=A_1\cup A_2\cup\cdots$, then
>
> $$\lim_{n\to\infty}\mathbb P(A_n)=\mathbb P(A).$$
>
> **From above.** If $A_1\supseteq A_2\supseteq A_3\supseteq\cdots$ and $A=A_1\cap A_2\cap\cdots$, then again
>
> $$\lim_{n\to\infty}\mathbb P(A_n)=\mathbb P(A).$$
>
> *Why:* let $B_1=A_1$ be yard $1$ and $B_k=A_k\setminus A_{k-1}$ ring $k$. They are disjoint. The first $n$ of them fill $A_n$, and all of them fill $A$. So
>
> $$\mathbb P(A)=\mathbb P(B_1)+\mathbb P(B_2)+\cdots=\lim_{n\to\infty}\mathbb P(A_n).$$
>
> For shrinking events one uses this for the opposites and takes $1$ minus the chance.
>
> **The same rule in another form.** If one has $\mathbb P(\Omega)=1$, no chance below $0$, and the sum rule for two disjoint events, then the third rule holds if and only if the chances of growing events never jump. For the other direction one takes disjoint events $B_1,B_2,\dots$ and the unions $B_1$, $B_1\cup B_2$, $B_1\cup B_2\cup B_3$, and so on. They grow, and their chances are the sums $\mathbb P(B_1)$, $\mathbb P(B_1)+\mathbb P(B_2)$, and so on. If there is no jump, these sums run to the chance of the whole union, and that is the third rule.

How to read the signs: $\lim$ with $n\to\infty$ below it is the number to which the values run when $n$ grows. $A_1\cup A_2\cup\cdots$ says *at least one happens*, and $A_1\cap A_2\cap\cdots$ says *all happen*. An event with the chance $1$ happens **almost surely**.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Growing events | The trunk is up by evening 1, 2, 3 | Reach *at some time* through evenings with a date |
| Rings | Yard 1 and the rings around it | See why nothing comes in at the end |
| A jump | The slipper, 0 room after room and then 1 | Notice that the third rule is broken |
| Shrinking events | No six so far | Reach *never* through finite rows |
| The whole must be finite | The rooms from n on | Know when the way down fails |

## Think about it

1. A crumb falls on the square tray with the area $1$. For each $n$ look at the strip on the left side that is $\tfrac12+\tfrac1{2n}$ wide, with its edge. Do these strips grow or shrink? What do they have in common, and which chance does it have?
2. How likely is it that the coin shows head and tail in turn for ever, beginning with a head?
3. On odd evenings Bodmur asks if the crumb lies in the left half of the tray, with the middle line, on even evenings if it lies in the right half. The chance is $\tfrac12$ each time, so it runs to $\tfrac12$. How likely is it that one of the two is true? Why does this not contradict the tale?

::: {.answers}
**Answers.** 1. They shrink, for $\tfrac1{2n}$ gets smaller. In all of them lies exactly the left half with the middle line, because each point to the right of it is outside as soon as $\tfrac1{2n}$ is smaller than its distance from the line. The chances $\tfrac12+\tfrac1{2n}$ run to $\tfrac12$, and that is the chance of the left half. 2. The first $n$ throws are right with the chance $\tfrac1{2^n}$. These events shrink, so the answer is $0$. 3. One of the two is always true, with the chance $1$. The events do not grow and do not shrink, so nothing was promised about them.
:::

## History notes

**Five pages.** People like to say that monkeys who type without end will at some time type the works of Shakespeare. In the model this is right: if each key has a fixed chance above $0$ and no stroke remembers the one before, it happens almost surely. In 2003 one computer stood for a month with six macaques in the zoo of Paignton in England. Elmo, Gum, Heather, Holly, Mistletoe and Rowan produced five pages, mainly of the letter s. Towards the end A, J, L and M came too. They also used the machine as a lavatory. The two conditions of the model were not kept, and no word came out.

*Source: "No words to describe monkeys' play", BBC News, 9 May 2003.*

**The sixth axiom.** In his book of 1933 Andrei Kolmogorov did not write the endless sum among his axioms. His first five axioms speak only of finitely many events. The sixth one says: if events shrink and have nothing in common, their chances run to $0$. Given the other five, this says the same as the rule for endless lists. He also remarked that endless cases occur only as idealized models of real things. So the wall in Bodmur's hotel and the book of Kolmogorov have the same third rule in two forms.

*Source: Glenn Shafer and Vladimir Vovk, "The Sources of Kolmogorov's Grundbegriffe", Statistical Science 21 (2006), 70-98, arXiv math/0606533.*
