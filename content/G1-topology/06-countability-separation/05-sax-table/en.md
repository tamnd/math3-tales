---
title: The Exhibition of the Towns That Failed
form: 2
quote: "Please do not touch the exhibit. It does not exist, and we can prove it."
by: "Sign on an empty pedestal"
---

The tickets cost a penny, and the very first visitor wanted her penny back.

Edmund had put twelve towns on twelve pedestals in the sorting hall, with a red rope around each. Then he had found four more pedestals in the cellar. He had dusted them, put a rope around each of these too, and placed nothing on them at all.

::: {.verse}
**The Empty Pedestal**

| "I paid a penny at the door
|     To see what you have got.
| The rope is here, the stand, the floor.
|     The town itself is not."
|
| "That one, dear madam, is our pride.
|     We dust it twice a day.
| What never was can never hide,
|     Nor fall, nor run away."
:::

The visitor sat down in front of it with folded arms, and said that she would wait for an explanation. So Edmund began with the other twelve.

## Twelve towns behind a rope

Each town had a card. The first line of the card gives the highest step that the town reaches on the ladder: $T_0$, $T_1$, Hausdorff, regular, normal. One step is enough to write down, because each step contains the ones below it. Then come five questions. Has each house its own countable list of districts (first countable)? Is there one book, a countable basis, for the whole town (second countable)? Is there a list of representatives, with one of them in every open district that is not empty (separable)? Can one always keep a countable list of the lamps and still have light everywhere (Lindelöf)? And can one always keep only finitely many lamps (compact)? You need not read the table through now. The first claim below needs only row 6.

| No. | Town | Highest step | First | Second | Separable | Lindelöf | Compact |
|---:|---|---|---|---|---|---|---|
| 1 | Fog Street | none | yes | yes | yes | yes | yes |
| 2 | Fog Street with one plate | $T_0$ | yes | yes | yes | yes | yes |
| 3 | The suburb | $T_1$ | yes | yes | yes | yes | yes |
| 4 | Upper Topolia | $T_1$ | no | no | no | yes | no |
| 5 | The street of the trombone | Hausdorff | yes | yes | yes | yes | no |
| 6 | The two clocks | regular | yes | no | yes | no | no |
| 7 | The slots of one clock | normal | yes | no | yes | yes | no |
| 8 | Long Street | normal | yes | yes | yes | yes | no |
| 9 | The street from $0$ to $1$, both ends included | normal | yes | yes | yes | yes | yes |
| 10 | The Hermits | normal | yes | no | no | no | no |
| 11 | The endless queue | normal | yes | no | no | no | no |
| 12 | The queue with a last man | normal | no | no | no | yes | yes |

You have met eleven of them in this chapter. Only number 9 is new: it is a piece of Long Street. Why it is compact, you will see at the end of this tale, when we walk through another town from lamp to lamp. The queue is the one in which each person has at most a list of people in front of him, while the queue as a whole fits on no list. Number 3 is compact, because any one lamp there leaves only finitely many houses dark. In number 4 a lamp leaves a whole list of people dark, so a list of lamps is enough, but a finite number need not be.

Nobody should learn this table by heart. It is a tool, and it can do three things.

## How a claim dies

Oliver walked along the ropes and made claims. A town with a list of representatives, he said, needs only a list of lamps. Alice went down the column "Separable" and looked for a yes with a no under "Lindelöf". Number 6 has it, and the claim was dead. One row is enough, however well the claim behaves in the other eleven.

| Claim | Look for a row with | Dead by |
|---|---|---|
| Separable gives Lindelöf | Separable yes, Lindelöf no | 6, the two clocks |
| Lindelöf gives separable | Lindelöf yes, separable no | 4 or 12 |
| First countable, separable and Lindelöf together give second countable | these three yes, second no | 7, the slots |
| Compact gives Hausdorff | compact yes, step $T_1$ or lower | 1, 2 or 3 |
| Compact and Hausdorff give normal | compact yes, step Hausdorff or regular | nobody |

The last line is a different matter. No town in the hall speaks against this claim. But twelve towns are not all towns, so their silence proves nothing. The claim is true because Bernard folded an arbitrary compact Hausdorff town twice, and the fence was there. A claim dies by an example, and it lives by a reason.

![Figure 1. What to do with a claim of the form "whoever has A has B". One town decides it on the left, one proof decides it on the right. Without either, the question stays open.](figs/01-en.svg)

Professor Abel, who does not like to bend down, asked Alice to draw three circles on the floor with chalk: one for first countable, one for separable, one for Lindelöf. Edmund's men carried the pedestals to their places. All towns with one book for everything went to the small round carpet in the middle, because a countable basis gives the other three.

![Figure 2. The twelve towns in three circles. The carpet in the middle is for the towns that are second countable. Number 7 stands in all three circles and beside the carpet. Some rooms have nobody in them.](figs/02-en.svg)

Oliver saw that some rooms on the floor were empty, and made a note of it.

## Letters without a sender

In the Lost Letters office there were three letters from towns that had forgotten to sign. This is the second use of the table.

The first letter said: *We are compact, but one of us has no list.* Compact are 1, 2, 3, 9 and 12, and only 12 has a no in the column "First". It is the last man himself who writes. Suppose that he had a list of districts. Each reaches forward to some person in the queue. A list of people never comes to the end of this queue, so somebody stands behind all of them, and still in front of the last man. Now take the district of everybody behind that person. Each district of the list reaches further to the front, so none of them fits inside. But one of them would have to, and so there is no such list.

The second letter said: *Any two of us can be parted, but one of us cannot be parted from a certain closed crowd.* That is a town on the step Hausdorff and no higher, so it is number 5. Edmund could hear the trombone while he was reading.

The third letter said: *Each of us has a list, but we have no list of representatives.* That fits 10, and it fits 11. The Hermits and the endless queue have the same card from the first word to the last.

![Figure 3. Each answer removes some towns. The first two letters end with one town, the third with two.](figs/03-en.svg)

"Then they are the same town," said Oliver. But the same card does not make the same town. Alice wrote back with a question that is not on it: *Is each of you alone an open district?* Among the Hermits, yes. In the queue there is somebody who stands directly behind the first, the second, the third and so on for ever. Nobody is next to him in front, so each open district around him holds others as well. If the table cannot tell two towns apart, one needs a new column.

## What stands on nothing

By now the visitor had been waiting for an hour. Six possible steps and five questions with yes or no make $6\cdot 2^5=192$ different cards. The hall shows eleven of them, because two towns share one. Are the others only missing? Edmund took her to the four empty pedestals and let her read the signs.

![Figure 4. The four empty pedestals. Under each stands the reason why nobody will ever stand on it.](figs/04-en.svg)

An empty pedestal with a reason is a **theorem**. It is no gap in the collection. Whoever writes to say that he has a compact Hausdorff town without some fence can be answered without opening the parcel. The four signs together forbid $123$ of the $192$ cards. For the other $69$ they forbid nothing, and there one has to go and look for a town, or for another reason. This is the third use of the table: before you look for an example for years, ask whether its pedestal is one of these.

The visitor read all four signs twice, and bought a second ticket.

## Oliver's prize

Oliver had found a claim that nobody in the hall could kill. The compact towns with a list for each house are 1, 2, 3 and 9, and all four have one book for the whole town. So he put up a notice: *Compact and first countable give second countable. One jar of marmalade to anybody who shows me otherwise.*

Twelve towns were asked, and none objected. The notice hung there for nine days. On the tenth the postman brought a parcel with string around it.

In the parcel was a dictionary, and in the dictionary was a town. Each house has an address of two letters, $(s,t)$, but the letters are all the real numbers from $0$ to $1$. The houses are in the order of a dictionary: first one compares $s$, and only if these are equal does one compare $t$. For each number $s$ there is a street from $(s,0)$ up to $(s,1)$, and after its end come the streets of all larger numbers. An open district is one in which each house has a stretch of the dictionary around it.

![Figure 5. The dictionary town. On the left the order: up a whole street, then on to the streets further right. On the right a district around the upper end of a street. It takes the last piece of this street, then all the streets for a while (three of them are drawn), and stops just before the lower end of one.](figs/05-en.svg)

It is compact. Walk from the first house and ask how far finitely many lamps can bring you. Numbers have no holes, and so the addresses have none either: if you do not reach the last house, there is a first place that you cannot get past. But a lamp shines on this place too, and on a stretch before it, and with this one more lamp you do get past it. Each house has a list. In the middle of a street, take the pieces that reach $\frac1n$ up and $\frac1n$ down. At the upper end $(s,1)$, take the last $\frac1n$ of the street and go on to just before the street of $s+\frac1n$. At a lower end it is the same backwards. But every street without its two ends is an open district, no two of these meet, and there is one for each real number from $0$ to $1$. Each needs its own representative. No list has so many, so the town is not separable, and there can be no book.

Between any two houses there is a third, and one can cut the dictionary there. So any two houses can be parted, and with a compact town this is enough for the top step. So number 13 has the card normal, yes, no, no, yes, yes. The men carried it into a room that had been empty, inside the circles for first countable and Lindelöf and outside the third (in Figure 2, below on the left). The parcel had no sender, so the postman got the marmalade.

## The road so far

![Figure 6. The road of this tale. A table is good for three things, and for a fourth it is not.](figs/06-en.svg)

| You want to know | What to do | When you may stop |
|---|---|---|
| Does $A$ give $B$? | Look for a row with $A$ and without $B$ | At the first such row: the answer is no |
| No such row is there. Is the answer yes? | Look for a proof | At the proof, not at the end of the table |
| Which town of the table is this? | Cross out rows, answer by answer | When only one row is left |
| Is there a town with this card? | Compare the card with the empty pedestals | If a theorem forbids it |

::: {.verse}
**Oliver's Prize**

| Twelve towns were asked, twelve towns said yes.
|     "That settles it," he said.
| The thirteenth came by parcel post
|     And slowly shook its head.
|
| A hundred towns may nod and nod,
|     And nothing yet is won.
| To prove it, you must find out why.
|     To break it, find me one.
:::

In the evening Edmund counted the pennies, and Alice stood in front of number 2, which has only two houses and three open districts. Only Fog Street without the plate was as small, and yet number 2 had beaten a claim as well as any of the large ones. One would not even need a cellar for such a town. How far up the ladder can one build with three houses and a pencil?

## The mathematical secret

> **Theorem.** Let $X$ be a topological space.
>
> 1. If $X$ is second countable, it is first countable, separable and Lindelöf.
>
> 2. If $X$ is compact, it is Lindelöf.
>
> 3. If $X$ is compact and Hausdorff, it is normal.
>
> 4. If $X$ is regular and Lindelöf, it is normal.
>
> None of the four can be turned round.
>
> **A rule about examples.** One space with $A$ and without $B$ shows that $A$ does not give $B$. No number of spaces with $A$ and $B$ shows that $A$ gives $B$, unless they are all the spaces with $A$.

How to read the signs: "turned round" means that one goes from the end to the beginning. For 1 this fails with the slots, for 2 with Long Street, for 3 with Long Street and for 4 with the Hermits.

In the language of the handbook, number 1 is the indiscrete space with two points, 2 the Sierpiński space, 3 the cofinite topology on $1,2,3,\ldots$, 4 the cocountable topology on $\mathbb R$, 5 the $K$-line, 6 the Sorgenfrey plane, 7 the Sorgenfrey line, 8 the line $\mathbb R$, 9 the interval $[0,1]$, 10 an uncountable discrete space, 11 the space $[0,\omega_1)$, the well-ordered queue of all countable places, 12 the space $[0,\omega_1]$, which has the place $\omega_1$ behind them all, and 13 the ordered square. The table of the handbook has the cofinite topology on $\mathbb R$ in place of number 3, and that is another card.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Counterexample | One town, one dead claim | Know at once that a proof cannot exist |
| Theorem | A pedestal that stays empty | Stop looking for an example |
| Many examples | Twelve towns that nod | Get a guess, and no more than a guess |
| Card of a space | Highest step and five answers | Find a space with the properties that you need |
| The same card twice | The Hermits and the endless queue | Remember that a new question may part them |
| The ordered square | A dictionary with a street for each number | Compact with a list for each point, and no book |

## Think about it

1. Which towns of the hall are first countable and not second countable? Is one of them compact?
2. Build a larger suburb, with a house for each real number, and again an open district may leave out only finitely many houses. Which of the answers of number 3 change? In which room of the chalk circles does it stand?
3. A letter says: *We are regular, and we have one book for the whole town.* What is the highest step of this town?

::: {.answers}
**Answers.** 1. Numbers 6, 7, 10 and 11, and later 13. Only 13 is compact, which is why it took a parcel to win the marmalade. 2. There is no list for a house any more. Take any list of districts around $x$. Each leaves out finitely many houses, so all together they leave out only as many as fit on a list, and some house $y\neq x$ is in all of them. The district "everybody but $y$" then contains none of them. So "First" and "Second" become no. Separable stays, since any list of infinitely many houses has a member in each open district that is not empty, and Lindelöf and compact stay as well. The room is the one inside separable and Lindelöf and outside first countable. 3. Normal. The book gives a list of lamps, so the town is Lindelöf, and regular and Lindelöf give normal.
:::

## History notes

**143 cards.** Lynn Steen and Arthur Seebach collected towns of this kind in a book, *Counterexamples in Topology*. It has a table of properties for 143 spaces, each with a list of what it has and what it lacks. Many of the examples in this chapter of the handbook come from there. The handbook's own table has fifteen spaces and ten properties. Before the program that draws it fills a single square, it tests each row against the theorems, so that nobody is placed by accident on an empty pedestal. Edmund's twelve cards have gone through the same test.

*Source: Math 3.0 Handbook, G1, Section 6.5 and notes to Chapter 6.*

**A pedestal without a sign.** In 1933 Burton Jones, whose lemma you know from the two clocks, asked whether each normal Moore space is metrizable, which means that a ruler could have made its open districts. A Moore space is regular and has a certain list of lamp plans, and it is named after his teacher, Robert Lee Moore. For a long time nobody found a town that said no, and nobody found a proof. The question led to hundreds of papers, in topology and in set theory. In the end it turned out to be beyond the usual axioms of set theory. So there are claims for which one can wait at both doors of Figure 1, and under these axioms neither opens.

*Source: J. J. O'Connor and E. F. Robertson, "Floyd Burton Jones", MacTutor History of Mathematics; Math 3.0 Handbook, G1, notes to Chapter 6.*
