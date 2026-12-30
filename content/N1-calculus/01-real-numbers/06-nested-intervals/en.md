---
title: The Boxes That Close In
form: 2
quote: "Handle with care. Contains a box. Contents of the box: see box."
by: "Label on a parcel at the first landing"
---

The parcel was addressed to Professor Abel, it was one metre long, and Fenoth would not let it on the ferry. She had to fill in the form for parcels. "Contents?" said the form. Fenoth is the ferrywoman at the first landing, and what she carries across the river she wants to see first.

They opened it on the table. In the box was another box. It was half as long. In that there was a box again, and it was half as long as the second. Along the edge of each one somebody had printed a piece of a tape measure, and so one could see how they lay: the first went from mark $1$ to mark $2$, the second from $1$ to $1.5$. On a card it said that the professor would find his present in *all* the boxes, and that there was no last one.

"Then it is empty," said Oliver. Fenoth held her pencil over the form. An empty parcel travels free of charge, and a full one costs a penny. Is there anything in it?

## Ends that walk

Alice wrote down the first few boxes.

| Box | Left end | Right end | Length |
|---:|---:|---:|---:|
| 1 | 1 | 2 | 1 |
| 2 | 1 | 1.5 | 1/2 |
| 3 | 1.25 | 1.5 | 1/4 |
| 4 | 1.375 | 1.5 | 1/8 |
| 5 | 1.375 | 1.4375 | 1/16 |

![Figure 1. The first boxes of the parcel, each inside the one before. The end boards belong to the box.](figs/01-en.svg)

Oliver explained why it had to be empty. Each box has less room than the one before. In the end there is no room left, and where there is no room there can be no present. This sounds sensible, and it would be a proof if there were an end. But there is no last box that one could open and find empty. Each single box has some room in it. The question is about all of them together: is there a place that lies in the first, in the second, in the third, and in each one that follows?

A box is a piece of the line with both its ends. It is written $[a,b]$ and consists of all $x$ with $a\le x\le b$. One calls it a **closed interval**. If each box lies inside the one before, the boxes are **nested**. The number of the box is written small, below the letter: box $n$ is $[a_n,b_n]$.

Now look down the table. The left ends never go to the left. The right ends never go to the right. And no left end ever gets past a right end, not even past the right end of a quite different box. Take the left end of box $3$ and the right end of box $5$. Box $5$ lies inside box $3$, so its left end is not before $1.25$, and its right end is still farther on. Of two boxes one is always inside the other, and so this works for any two.

![Figure 2. The left ends walk to the right and the right ends walk to the left, and no end passes an end of the other kind. The first place that no left end passes is s.](figs/02-en.svg)

So the left ends are a crowd that walks to the right, and each right end is a place that none of them passes. At this point Alice looked at the wall. There, on the twelfth nail, hangs the rule about such crowds, the completeness axiom: if there is a place that nobody passes, then there is a first one. Let $s$ be the first place that no left end passes. Where does it lie?

- It is not before any left end, for no left end has passed it.
- It is not beyond any right end, for each right end is itself a place that nobody passes, and $s$ is the first of these.

So $s$ lies between the two ends of each box, and that means that it lies in all of them. This is the **nested interval property**: closed boxes, one inside the other without an end, always have a place in common.

"One place," Fenoth wrote on the form. Then she stopped. Was it one?

## How much is in it

Suppose that there were two presents in the parcel, at two different places, with a distance $d$ between them. Both lie in all the boxes. Then each box must be at least as long as $d$. But the boxes are halved each time. The eleventh is already shorter than a thousandth of a metre, and whatever number above $0$ you name, some box is shorter than that. So there is a box that is too short for the two of them.

![Figure 3. Two places at the distance d cannot both lie in a box that is shorter than d.](figs/03-en.svg)

So the parcel contains exactly one place. The professor recognised it, for the marks on the tape were those of an old acquaintance. If you square the left ends, you always stay below $2$, and if you square the right ends, you are above $2$. The place in all the boxes is $\sqrt2$. A colleague had sent him a point for his birthday, and had packed it well.

What if the lengths do not go down to $0$? Take boxes from $-\frac1n$ to $1+\frac1n$. They get shorter and shorter, too, but never as short as $1$. In all of them lies the whole piece from $0$ to $1$, with both its ends. The property still holds, only the present is larger.

![Figure 4. Boxes whose length stays above 1. What lies in all of them is a whole piece of the line.](figs/04-en.svg)

## Oliver's parcel

Oliver wanted to send a parcel, too, and he was going to do without the end boards, to save wood. His first box went from $0$ to $1$, his second from $0$ to $\frac12$, his third from $0$ to $\frac13$, and so on. All of them began at $0$, but there was no board at $0$ and none at the other end, so the ends themselves did not belong to the box. This is an **open interval**, and it is written with round brackets, $(0,\frac1n)$.

Then he put in a present. It was a very small pea, and he put it at the place $0.1$. In the first nine boxes it lay well. Box $10$ goes from $0$ to $0.1$, without the ends, and there the pea was outside. He put it at $0.01$, and box $100$ lost it. However near to $0$ he put it, some box was too short, because $\frac1n$ gets below each number above $0$. And at $0$ itself it had never been inside at all.

::: {.verse}
**Oliver's Parcel**

| He built it of boxes without any ends,
| To save on the wood and to please all his friends.
| He put in a pea, and the pea was inside.
| Some boxes went by, and the pea was outside.
|
| He pushed it up nearer, as near as could be.
| It lasted a while, and then out came the pea.
| He tried it at nought, but it would not stay there,
| For nought was the end, and the end was just air.
|
| He shook it. It rattled no more than a hat.
| The cat listened, too, and was sure about that.
| He tied it with string, and he wrote on the lid:
| "It's empty. I know what I put in. I did."
:::

![Figure 5. Oliver's boxes have no ends. The pea at 0.1 is lost at box 10, and a pea that lies nearer to 0 is lost later.](figs/05-en.svg)

There are other ways to send nothing at all. If the boxes have a left end and run on to the right for ever, one writes $[n,\infty)$. The sign $\infty$ is no number and no place. It only says that there is no right end. The boxes $[1,\infty)$, $[2,\infty)$, $[3,\infty)$ are nested, and each contains an endless amount. But each place is passed by some whole number, and so nothing lies in all of them.

And if the line has only fractions, then even the parcel of the professor is empty. Its boxes close in on $\sqrt2$, and there is no fraction there.

| Boxes | What is missing | What lies in all of them |
|---|---|---|
| $[a_n,b_n]$, halved each time | nothing | exactly one place |
| $[-\frac1n,1+\frac1n]$ | the lengths do not go to $0$ | the piece $[0,1]$ |
| $(0,\frac1n)$ | the ends | nothing |
| $[n,\infty)$ | the right end | nothing |
| the first ones, on a line of fractions | the twelfth rule | nothing |

## An address with digits

You have used such parcels since you were small, for each decimal number is one. Take $\sqrt2=1.4142\ldots$ again, and cut each box not in halves but in ten equal parts. The $1$ before the point says: in the box $[1,2]$. The first digit after the point is $4$ and says which of its ten parts to open: $[1.4,1.5]$. This is the fifth part, for the first one has the number $0$. The next digit says $[1.41,1.42]$. Each box is a tenth as long as the one before.

![Figure 6. The digits of a number say which of ten small boxes to open next.](figs/06-en.svg)

So whoever writes an endless row of digits, whatever they are, has packed a parcel with exactly one place in it. Each row of digits is a number.

It also works the other way. Take any place in the box $[1,2]$. The ten parts fill the box without a gap, so the place lies in one of them. That one is filled by ten smaller parts, and so on, and the place has a next digit at each step. If it lies on the border of two parts, let us agree on the right one, which begins there. So $1.25$ is found in $[1.2,1.3]$, then in $[1.25,1.26]$, and from then on always in the first part. Its row is $1.25000\ldots$ and does not stop either. Each place on the line has an address.

This settles a quarrel that comes up in most classrooms. What place is $0.999\ldots$, with nothing but nines? "A hair before $1$," said Oliver. Let us open it. The boxes are $[0.9,1]$, then $[0.99,1]$, then $[0.999,1]$. The place $1$ lies in all of them, as the right end. Their lengths go to $0$, so there is only one place in the parcel. Therefore

$$0.999\ldots=1.$$

![Figure 7. The parcel of 0.999..., each row drawn ten times larger than the one above. The place 1 is the right end of each box, and nothing else lies in all of them.](figs/07-en.svg)

The number $1$ simply has two addresses. If Oliver wants a hair between them, he has to say how thick it is, and some box is thinner.

Digits can also tell a fraction from other numbers. If you divide $1$ by $7$, then after each step a remainder below $7$ is left. There are only seven of these, so one of them must come back, and from there on all repeats: $\frac17=0.142857\,142857\ldots$ It is like this for each fraction. With $\frac14$ the remainder $0$ comes after two steps, and it comes back for ever: $\frac14=0.25000\ldots$, and what repeats is the $0$. So the row $0.101001000100001\ldots$, in which one more $0$ is put in each time, is no fraction, because it never repeats.

There are computers that calculate in this manner on purpose. They do not keep one rounded number, but two ends, and take care at each step that the true value stays between them. Where a bridge depends on the answer, it is good to have a box in which it certainly lies.

## The road so far

![Figure 8. From a parcel to an address for each place.](figs/08-en.svg)

"Contents: one point," wrote Fenoth. "Length: none. Weight: none." She charged a penny all the same, for the wrapping. The professor read the card once more on the bench by the water. On the back there were some lines:

::: {.verse}
**An Address**

| "Between the one and two," he wrote,
| "Is where my letters go."
| The postman read the little note
| And said, "That's good to know."
|
| "The fifth small box of ten," he wrote,
| "And then the second one."
| The postman sat down in his boat
| And saw it was not done.
|
| For every digit that he read
| Another came behind.
| "I know the house by now," he said.
| "The door is hard to find."
:::

Alice liked it that each place on the line has an address, and that each address leads to a place. One could then collect the addresses in a book, she thought: on line one the first place, on line two the second, and so on. The book would never be finished, but it would have a line for each place. Or would it?

## The mathematical secret

> **Intervals.** $[a,b]$ is the set of all $x$ with $a\le x\le b$, a **closed interval**. $(a,b)$ is the set of all $x$ with $a<x<b$, an **open interval**. $[a,\infty)$ is the set of all $x\ge a$.
>
> **Nested interval property.** Let $[a_1,b_1]\supseteq[a_2,b_2]\supseteq[a_3,b_3]\supseteq\dots$ be closed intervals. Then there is a point that lies in all of them. All such points together are the interval $[s,t]$ with $s=\sup a_n$ and $t=\inf b_n$.
>
> **One point.** If for each $\varepsilon>0$ some interval is shorter than $\varepsilon$, then there is exactly one such point.
>
> **Decimals.** Let $D_k$ be $d_0.d_1d_2\ldots d_k$, the number cut off after $k$ digits. The intervals $[D_k,\ D_k+\frac1{10^k}]$ are nested, and their lengths go to $0$. The endless decimal $d_0.d_1d_2d_3\ldots$ is the one point in all of them.

How to read the signs: $\supseteq$ means "contains". $\sup$ is the least upper bound, the first place that nobody passes, and $\inf$ is the greatest lower bound, the same thing seen from the other side.

Why $[s,t]$? A point $x$ lies in all the boxes when no left end is beyond it and no right end is before it. The first says $x\ge s$, the second says $x\le t$.

The property needs intervals that are closed and bounded, that is, boxes with a board at both ends. It also needs the completeness axiom, and it is nearly as strong as the axiom. Suppose that an ordered field has this property, and that equal steps pass each place in it. Take a set with an upper bound, and a box from a member of the set to that bound. Halve it. Keep the right half if a member of the set lies in it, and the left half if not. The lengths go to $0$, and the one place in all the boxes is the least upper bound. So the completeness axiom holds there too.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Nested intervals | A parcel of parcels | Catch a number that one cannot name |
| $s=\sup a_n$ | The first place that no left end passes | Show that the parcel is not empty |
| Lengths to $0$ | A box too short for two | Show that there is only one |
| Open intervals | The pea that fell out | See why the ends are needed |
| $0.999\ldots=1$ | One place, two addresses | Know what the dots mean |

## Think about it

1. What lies in all the boxes $[2-\frac1n,\ 2+\frac1n]$? And what if the end boards are removed?
2. Give the first three decimal boxes of $\frac23$, and say how long the third one is.
3. Somebody claims that nested intervals with at least one end missing are always empty in the end. Find a parcel of open boxes that has something in it.

::: {.answers}
**Answers.** 1. Only the place $2$, because the lengths $\frac2n$ go to $0$. Without the ends it is the same, because $2$ is never an end. 2. $\frac23=0.666\ldots$, so the boxes are $[0.6,0.7]$, $[0.66,0.67]$ and $[0.666,0.667]$. The third is $0.001$ long. 3. The boxes $(-\frac1n,\frac1n)$ are open, and $0$ lies in all of them. Without ends the parcel *can* be empty, but it need not be.
:::

## History notes

**A small book for wine-gaugers.** In 1585 Simon Stevin published a booklet of twenty-nine pages, La Thiende, which means "the tenth". It explained decimal fractions, and it was written for "stargazers, surveyors, carpet-makers, wine-gaugers, mint-masters and all kind of merchants". Stevin did not invent decimals. The Arabs and the Chinese had used them long before, but he brought them into use in Europe. Only finite decimals were allowed in his system, and some people refused to use it because it could not even write $\frac13$ exactly. An endless row of digits needs a promise that there is something at the end of it. This promise is what the boxes in the tale are about.

*Source: J. J. O'Connor and E. F. Robertson, "Simon Stevin" and "The real numbers: Pythagoras to Stevin", MacTutor History of Mathematics Archive.*
