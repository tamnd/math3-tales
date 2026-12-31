---
title: The Red Nails
form: 2
quote: "Applications without a number will be kept until the number is found."
by: "Rule 9 of the customs house, printed in very small letters"
---

The gentleman from room $8$ walks in his sleep, and he is most considerate about it. Each night he comes out in felt slippers, goes round and round the round corridor until his dream is over, and hangs his nightcap on a nail. He never uses two nails. In the morning Bodmur brings the cap back to him and neither of them mentions it.

The corridor has a nail at every point of its wall. Its length is called $1$. At the fire bucket stands the number $0$, because it had to stand somewhere, and from there one measures round the ring until one is at the bucket again. The guests like to guess where the cap will hang, and Bodmur has a form for it with one box for each question. One of the boxes is empty. It had been empty for so long that a small spider kept her winter things in it.

"I have tried to fill it," said Bodmur. "I have used up two pens."

## A ring that one can turn

The gentleman sleeps while he walks, so he prefers no part of the corridor. Alice wrote down what this means. If one takes a set of nails and moves every nail of it forward by the same distance along the wall, the new set is as likely as the old one. *Turning changes nothing.* It is the rule of yesterday's ribbon, only that the ribbon is now glued together at its ends.

For stretches this fits well. The stretch from $0.7$ to $0.9$ is $0.2$ long. Turn it by $0.25$. The front runs past the fire bucket, and two stretches come out, from $0.95$ to $1$ and from $0$ to $0.15$. Together they are $0.05+0.15=0.2$ long again.

![Figure 1. A stretch of the ring, and the same stretch turned by 0.25. It passes the fire bucket and is as long as before.](figs/01-en.svg)

But the empty box belonged to a question that a guest had asked long ago, a lady with a bottle of red nail varnish. She had not asked about stretches. She had asked about families.

## Families

Two nails belong to the same **family** if the way from one to the other is a fraction of the corridor. The nails at $\tfrac13$ and at $\tfrac56$ are related, because half a corridor lies between them. The nail at $0$ has all the fractions as its family. The nail at $\sqrt2-1=0.4142\ldots$ is no fraction (the reason stands below the box). It has a family of its own, for example $0.6642\ldots$, a quarter further on, and $0.1642\ldots$, a quarter back.

Can a nail have a foot in two families? No. If I get from one nail to a second by a fraction, and from there to a third by a fraction, then the whole way is a fraction too, as $\tfrac13+\tfrac14=\tfrac7{12}$. So everybody who is related to my relatives is related to me. **Each nail belongs to exactly one family.**

![Figure 2. The corridor unrolled, with a few members of three families. Each family has endlessly many, and they are everywhere. One nail of each is red.](figs/02-en.svg)

Now the lady had said: *I take one single nail out of each family, no matter which, and paint it red. How likely is it that the cap will hang on a red nail?*

Oliver's hand went up at once. One nail out of a family of endlessly many, that is next to nothing. So he would write $0$.

Alice hesitated at another place. How does one do that, take a nail out of *each* family? With the family of $0$ it is easy, one takes the $0$. But the family of $\sqrt2-1$ has no smallest nail that would offer itself. In steps of a thousandth one gets from any member to one that lies in the first thousandth behind the bucket, and with shorter steps still nearer.

Besides, there are too many families for a list. Each family is a list, because the fractions are one. If the families stood on a list too, one could write all the nails on one single list. First comes the first nail of the first family. Then come the second nail of the first and the first of the second family, then the third of the first, the second of the second and the first of the third, and so on. No nail would be forgotten. But yesterday we saw that all the points of a ribbon fit on no list.

No rule is known that picks a nail from each family, and the last history note says what has been proved about this. That it can be done all the same, for all families at one stroke, is a principle of its own in mathematics. It is called the **axiom of choice**, and we take it on trust. Bodmur did the same. The lady had looked very determined.

## A corridor with twelve nails

To see what red nails do, they went to the linen room, where there is a small round corridor for beginners. It has only twelve nails, numbered from $0$ to $11$, and one may turn it only by quarters, so by $0$, $3$, $6$ or $9$ nails. Related are here the nails between which there are such steps. This makes three families of four. Alice painted one nail of each: $3$, $10$ and $5$. Then she turned the red pattern.

| Pattern turned by | Family of 0 | Family of 1 | Family of 2 |
|---|---:|---:|---:|
| 0 | 3 | 10 | 5 |
| 3 | 6 | 1 | 8 |
| 6 | 9 | 4 | 11 |
| 9 | 0 | 7 | 2 |

In the table every number from $0$ to $11$ stands exactly once. So the four copies of the pattern share out the whole wall, and none of them gets in the way of another. Since turning changes nothing, all four are equally likely, and together they have the chance $1$. So the red nails have the chance $\tfrac14$.

![Figure 3. The small corridor with its red pattern and the three turned copies. Each nail is used once.](figs/03-en.svg)

It would have been the same with any other choice, as long as she took one from each family. "Then in the big one it is the same," said Oliver, "only with more turns." He was right.

## The same thing with endlessly many turns

In the big corridor we may turn by every fraction: by $0$, by $\tfrac12$, by $\tfrac13$, by $\tfrac23$ and so on. Yesterday these fractions stood in a list. So the copies of the red pattern stand in a list too, one for each fraction. Two things have to be checked.

*Each nail lies in some copy.* Take any nail you like. In its family there is a red one. Walk from the red one forward until you are at your nail. Since they are related, this way is a fraction, less than one round. Turn the red pattern by exactly this fraction, and the red nail lands on yours.

*No nail lies in two copies.* Suppose that your nail were in two. Then one turn has brought a red nail to it, and another turn has brought a red nail to it as well. Both red nails are related to yours, so they are of the same family. But in each family only one is red. So it was the same nail both times, and it went forward to the same place both times, by less than a round. There is only one such way. So the two turns were the same turn.

![Figure 4. The two halves of the reason. On the left, the red nail of the family is turned onto the nail y. On the right, two turns would need two red nails in one family.](figs/04-en.svg)

So here as well the copies share out the whole wall. They exclude each other in pairs, there is a list of them, and all of them are equally likely. For lists we have the third rule. If $p$ is the number in the box, then

$$1=p+p+p+p+\cdots .$$

Bodmur dipped the third pen into the ink.

| In the box | What the copies weigh together | Verdict |
|---|---|---|
| 1/10 | after 11 copies more than 1 | too much |
| 1/1000 | after 1001 copies more than 1 | too much |
| any number above 0 | after some number of copies more than 1 | too much |
| 0 | 0 + 0 + 0 + ... = 0 | too little |

Oliver read his own $0$ in the last line. But if the red nails had the chance $0$, then every copy had it too, the whole wall would weigh nothing, and the cap would hang nowhere. It hangs somewhere every morning.

The board with the keys had fallen down in the same way. There one could help oneself by hanging lighter weights further back. Here this is forbidden, because the copies are the same pattern, only turned.

::: {.verse}
**The Empty Box**

| *Put in a crumb,* the pen proposed.
|     Each copy took its share,
| And long before the list was through
|     Too many crumbs were there.
|
| *Put in a nought.* They came again,
|     As many as before,
| And everything they brought along
|     Was nothing, nothing more.
|
| *Then what am I?* the box inquired.
|     The pen lay down to think.
| *There are some boxes in the world
|     That do not take the ink.*
:::

## What one gives up

No step of this reason is wrong. So the things that we wanted cannot all be had together, and at least one must go. Bodmur made a list.

| We wanted | If we give it up |
|---|---|
| The third rule for endless lists | The porter's coin and the judge's trunk are open questions again |
| Turning changes nothing | The same pattern may weigh more beside the window than beside the stairs |
| One nail out of each family | The lady may not paint, and many proofs elsewhere fall as well |
| A number for *every* set of nails | Some questions get no number |

They thought about it until the lamp needed oil. Without the first rule most of the earlier tales would fall. The second only says that the sleepwalker has no favourite place. The third is used all over mathematics. The last had only been a wish. So most people give up the last one: **not every set of points gets a chance.** That is the reason for the cabinet with the drawers. In it lie the stretches, and all that one can make from them with *not* and with *or* along a list, as often as one likes. For these sets everything goes well, with lengths and with turning. That is the theorem that we took on trust yesterday. The red nails are not in the cabinet. If they were, there would be a number for the box.

![Figure 5. The cabinet of events. The red nails are a set, but they lie outside. The eight dots only stand for it, since nobody can draw it.](figs/05-en.svg)

*No number* is not the same as the number $0$. The moment of the kettle has a chance, and it is $0$. The red nails have none, just as a Tuesday has no colour.

And is it a loss? Whoever describes a set step by step, with stretches and lists, never leaves the cabinet. In Figure 2 there are three red nails of three families. The whole red set has never been drawn, and it cannot be, for it comes only from the principle that one may choose.

## The road so far

![Figure 6. From the sleepwalker to the box that stays empty.](figs/06-en.svg)

Bodmur took a ruler and drew a clean line through the empty box. Under it he wrote *no such number*, and his face became almost cheerful. The spider was allowed to stay.

In the morning the nightcap hung somewhere to the left of the fire bucket. After breakfast Bodmur cleared the long table in the hall and put on it two coins, a die, a needle and a roll of paper, and beside them a tin for wrong guesses. How sure are you? he asked, and this time he did not mean Alice and Oliver.

## The mathematical secret

> Let the corridor be $[0,1)$. *To turn by $r$* means $x\mapsto x+r$, and if this is $1$ or more, one subtracts $1$. For a set $A$ let $A_r$ be the turned set.
>
> **Theorem (Vitali).** There is no $\mathbb P$ that gives each set $A\subseteq[0,1)$ a number, keeps the three rules and has $\mathbb P(A_r)=\mathbb P(A)$ for all $A$ and $r$.
>
> **Proof.** Call $x$ and $y$ related if $x-y$ is a fraction, $x-y\in\mathbb Q$. This cuts $[0,1)$ into families. By the axiom of choice there is a set $V$ with exactly one point of each family. Let $r_1,r_2,r_3,\dots$ be a list of all fractions in $[0,1)$.
>
> *The sets $V_{r_k}$ fill $[0,1)$.* Let $y$ be a point and $v$ the point of $V$ in its family. Then $q=y-v$ is a fraction between $-1$ and $1$. If $q\ge0$, then $y\in V_q$. If $q<0$, then $y\in V_{q+1}$, because a quarter back is the same as three quarters forward.
>
> *They are disjoint.* Let $y$ be in $V_r$ and in $V_s$: the point $v$ of $V$ turned by $r$ gives $y$, and the point $w$ of $V$ turned by $s$ gives $y$ too. Then $v$ and $w$ are related to $y$ and so to each other, and $v=w$. So the turns by $r$ and by $s$ take the same point to the same place, and they can differ only by whole rounds. Since both are less than one round, $r=s$.
>
> By the third rule and by turning,
>
> $$1=\mathbb P\big([0,1)\big)=\sum_{k=1}^{\infty}\mathbb P(V_{r_k})=\sum_{k=1}^{\infty}\mathbb P(V).$$
>
> If $\mathbb P(V)=0$, the right side is $0$. If $\mathbb P(V)>0$, it grows beyond every number. It is never $1$.
>
> **On trust** we take the axiom of choice, and from the tale before this one the theorem that lengths give one probability, which turning does not change, on all sets built from stretches.

How to read the signs: $[0,1)$ is the stretch from $0$ to $1$ with the $0$ and without the $1$, because at the fire bucket both are the same nail. $\mathbb Q$ stands for all fractions, positive, negative and $0$. The arrow $\mapsto$ says where a point goes. A family is called an **equivalence class** in books, and $V$ is called a **Vitali set**.

Why is $\sqrt2-1$ no fraction? If it were one, $\sqrt2$ would be one too, say $\tfrac pq$, shortened as far as possible. Then $p^2=2q^2$, so $p$ is even, $p=2k$. This gives $q^2=2k^2$, so $q$ is even as well, and one could have shortened by $2$ once more.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Turning changes nothing | The sleepwalker in the round corridor | Say what fair means on a ring |
| Families | Nails with a fraction between them | Cut the ring into parts that lie everywhere |
| One from each | The red varnish | A set that comes from choosing alone |
| Copies fill the wall | The table with twelve nails | See the reason in small first |
| No number | The box with a line through it | Know why the cabinet has rules |

## Think about it

1. Are the nails at $\sqrt2-1$ and at $\sqrt2-\tfrac54$ related? And the nails at $0$ and at $\sqrt2-1$?
2. A corridor has $30$ nails, and one may turn it by $0,5,10,15,20$ and $25$ nails. How many families are there, how many red nails, and what is their chance?
3. In the reason for the big corridor, where did we need that *at least* one nail of each family is red, and where that *at most* one is?
4. Oliver wants to paint the whole family of $0$ red and nothing else. Does this set have a chance?

::: {.answers}
**Answers.** 1. The first two are related: the way between them is $\tfrac54-1=\tfrac14$. The other two are not, because $\sqrt2-1$ is no fraction. 2. A family consists of the nails that are a multiple of $5$ apart, so it has $6$ members. There are $5$ families and $5$ red nails, and $6$ copies fill the wall. The chance is $\tfrac16$, and that is also $\tfrac5{30}$. 3. *At least one* makes sure that each nail lies in some copy. *At most one* makes sure that no nail lies in two. 4. Yes, it has the chance $0$. The family is the set of all fractions, and that is a list of points, each with the chance $0$. It is a full family and not one nail out of each.
:::

## History notes

**The teacher from Genoa.** Giuseppe Vitali was born in Ravenna in 1875. He was an assistant at a university for two years and then became a teacher at secondary schools, probably for the sake of money. From 1904 to 1923 he taught at a school in Genoa. During this time, in 1905, he gave the first example of a set to which Lebesgue's measure gives no length. From 1926 on he had a paralysed arm and could not write, and yet about half of his papers come from the last four years of his life. The set of the red nails bears his name.

*Source: J J O'Connor and E F Robertson, "Giuseppe Vitali", MacTutor History of Mathematics Archive, University of St Andrews.*

**What choosing costs.** Ernst Zermelo stated the axiom of choice in 1904, one year before Vitali used it. For a long time it was not known whether one could find such a set without it. In 1970 Robert Solovay showed that the existence of a set without a length does not follow from the other axioms of set theory. So the lady with the varnish could not do without some principle of choice.

*Source: John L. Bell, "The Axiom of Choice", Stanford Encyclopedia of Philosophy.*
