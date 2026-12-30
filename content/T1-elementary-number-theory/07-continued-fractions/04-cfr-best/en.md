---
title: The Best Wheel in the Box
form: 2
quote: "I have thirty teeth, and all of them are my own. What more can one ask of a wheel?"
by: "The wheel at the top of the box"
---

Each wheel in the box thought well of itself. The box stood on the bench with the lid off, and in it lay wheels of all sizes, those with four teeth beside those with a hundred. On the top lay a new one with thirty teeth, and it shone. Oliver had cut it himself and had needed three days for it.

Professor Abel had come up to the village with his calendar clock under his arm, a heavy brass thing that shows the day of the year and is sometimes right. A year has about $365.2422$ days. The clock counts $365$ and then begins a new year, and so it loses $0.2422$ of a day each time. To make up for it, one builds in a leap wheel. A leap wheel with $4$ teeth goes round once in four years, and on one of its teeth there is a pin which adds one day. With more teeth, there may be more pins. "I know that I shall be wrong," said the Professor. "I should like to be wrong as late as possible."

Oliver gave him the wheel with thirty teeth. More teeth can do finer work, and thirty is more than four. Is that not so? And how does one find the best wheel without trying all of them?

## One full turn

A wheel should be judged when it has gone round once, because after that it only does the same thing again. Take the wheel with $q$ teeth. In one turn $q$ years pass, and the clock loses $q\cdot0.2422$ days. The number of pins must be whole, so take the nearest whole number $p$. What remains, $q\cdot0.2422-p$, is the error after one turn. If it is above zero, the wheel has added too little. If it is below zero, it has added too much.

For four teeth: $4\cdot0.2422=0.9688$, and with one pin the error is $-0.0312$. That is $45$ minutes in four years. For thirty teeth: $30\cdot0.2422=7.266$, and with seven pins the error is $0.266$. That is more than six hours.

![Figure 1. Three leap wheels. Each orange pin adds one day to the clock.](figs/01-en.svg)

| Teeth $q$ | Pins $p$ | Error after one turn, in days |
|---:|---:|---:|
| $1$ | $0$ | $+0.2422$ |
| $4$ | $1$ | $-0.0312$ |
| $29$ | $7$ | $+0.0238$ |
| $30$ | $7$ | $+0.2660$ |
| $33$ | $8$ | $-0.0074$ |
| $128$ | $31$ | $+0.0016$ |

The small wheel comes home $45$ minutes wrong, and Oliver's large wheel comes home more than six hours wrong. Even if one shares the error out among the years, the wheel with thirty teeth is worse than the one with four. Oliver said that it was still the shiniest.

Alice then tried every wheel from $1$ to $128$ and kept a list of records. A wheel got onto the list if its error after one turn was smaller than that of all wheels with fewer teeth. There were only five of them: $1$, $4$, $29$, $33$ and $128$. All the others in the box, over a hundred wheels, were beaten by a smaller one.

![Figure 2. The error after one turn for each wheel up to 40 teeth. The orange wheels hold the records, and Oliver's wheel is grey.](figs/02-en.svg)

## Who are the record holders?

Urradom did not try any wheels. She measured $0.2422$ in her usual way, whole part, rest, and $1$ divided by the rest, and wrote down the tower: $0.2422=[0;4,7,1,3,\dots]$. The convergents, that is, the fractions of the upper floors, are

$$\frac01,\quad\frac14,\quad\frac7{29},\quad\frac8{33},\quad\frac{31}{128}.$$

They are the five records, and none is missing. So one can find the best wheels in two minutes and let the others lie in the box. But why should the tower know who wins? And could there not be a clever wheel somewhere that is in no tower and does better?

## Each other wheel is a mixture

Look at the wheel with $25$ teeth. The best number of pins for it is $6$. It is no record holder, but it stands between two of them, $4$ and $29$, and it is made of them: $25=29-4$ teeth and $6=7-1$ pins. In other words, one turn of $25$ is one turn of $29$ with one turn of $4$ taken away. The errors can then be subtracted as well:

$$0.0238-(-0.0312)=0.0238+0.0312=0.055.$$

The error of $29$ is on one side and that of $4$ is on the other. If one takes away what is on the other side, one gets further off on this side. Nothing cancels.

![Figure 3. To take away the step to the left is the same as to go one more step to the right.](figs/03-en.svg)

Oliver's wheel is a mixture too, only a more adventurous one. It has $9\cdot29-7\cdot33=30$ teeth and $9\cdot7-7\cdot8=7$ pins. So it has nine times the error of $29$, and on top of that seven times the error of $33$, and both on the same side: $0.2142+0.0518=0.266$.

Now for all wheels at once. Take two neighbours in the tower, and any wheel with fewer teeth than the larger one. Three steps are enough.

*It is a mixture with whole numbers.* We look for numbers $u$ and $v$ such that $u$ times the first neighbour and $v$ times the second one give our wheel, in teeth and in pins. These are two equations with two unknowns. To solve them one has to divide by the crosswise product of the neighbours, and for neighbours in a tower this is always $1$ or $-1$. So there are no fractions. (Here is the solution for Oliver's wheel: $u=30\cdot8-7\cdot33=9$ and $v=7\cdot29-30\cdot7=-7$.)

*One of the numbers is above zero, the other one below.* If neither were negative and $v$ were at least $1$, our wheel would have at least as many teeth as the larger neighbour, and we have said that it has fewer. If $v$ is $0$, it is the smaller neighbour itself, or that neighbour gone round several times. And both negative cannot be, for there are no wheels with fewer than no teeth.

*The errors add up.* Neighbours in a tower are wrong on opposite sides, one too little and one too much. One is counted forwards and the other one backwards, so both errors end up on the same side. Therefore the mixture is worse than the smaller neighbour, and by at least the whole error of the larger one.

Nothing here depends on calendars. Whatever number one wants to come near to, only the convergents are the best for one full turn. (At the roof there can be one exception, when the first floor below it is a $1$. Then the roof and floor $1$ both have one tooth, and only the second one is good.)

::: {.verse}
**What Wheels Are Made Of**

| Each wheel that is not in the tower
|     Is mixed out of two that are there:
| A handful of turns of the one wheel
|     Less some that the other can spare.
|
| But one of them errs to the left hand,
|     The other one errs to the right,
| And left, with a right taken from it,
|     Goes further to left, out of sight.
:::

## Best for a turn, or best for a year?

The Professor put on his glasses. He did not mind how wrong his clock was after a full turn, he said, he would not live that long. What mattered to him was the error in one year. That is a different question, and it has a different answer.

For one year one has to divide the error of the turn by the number of teeth, so a larger wheel has an advantage. Take $23$ pins on $95$ teeth. After one turn it is wrong by $0.009$ days, and $33$ teeth do better with $0.0074$. But for one year, $\frac{23}{95}$ misses by $0.00009$ and $\frac8{33}$ by $0.00022$. So $95$ is not in the tower, and yet it is nearer than the one with $33$ teeth.

Such wheels do not stand just anywhere. Between $\frac7{29}$ and $\frac{31}{128}$ there lie $\frac{15}{62}$ and $\frac{23}{95}$. One gets them from $\frac7{29}$ if one adds $\frac8{33}$ above and below, once and twice, and the third time one is at $\frac{31}{128}$. They are the steps from one floor to the floor after the next. If somebody has room for at most $100$ teeth and wants the nearest fraction, he has only two candidates: the last convergent that fits, and the last of these steps that fits. All others can stay in the box.

![Figure 4. The steps from 7/29 to 31/128. The third candidate is nearer to 0.2422 than 8/33, though it is not in the tower.](figs/04-en.svg)

| Leap days | Error in one year, in days | One day wrong after |
|---|---:|---:|
| $1$ in $4$ years | $0.0078$ | $128$ years |
| $7$ in $29$ years | $0.00082$ | $1218$ years |
| $8$ in $33$ years | $0.00022$ | $4459$ years |
| $97$ in $400$ years | $0.0003$ | $3333$ years |
| $31$ in $128$ years | $0.00001$ | $80\,000$ years |

The fourth line is the calendar that hangs in the kitchen. Its fraction is not in the tower, and the small wheel with $33$ teeth would do better. But nobody has to carry a wheel about with him. One can work out the rule in one's head, and that is also a way of being good.

## A large floor is good news

A large number on a floor looks like a great burden, but in fact it is praise for the fraction just above it. The error of a convergent is smaller than $1$ divided by its own denominator and the next one. If the next floor is large, the next denominator is large, and so the error is small.

The most famous case is $\pi=[3;7,15,1,292,\dots]$. If one stops before the $292$, one gets $\frac{355}{113}$. A wheel one metre across that rolls $113$ times should cover $355$ metres. It misses this by three hundredths of a millimetre. To do better, one needs a denominator of at least $16\,604$. If one stops before the $15$, one gets $\frac{22}7$, and that is no bad fraction either.

![Figure 5. The convergents of pi with their next floors. The larger the next floor, the smaller the error times q squared.](figs/05-en.svg)

## How good can a wheel be?

To compare large and small wheels fairly, one multiplies the error in $\frac pq$ by $q^2$. For a convergent the result is always less than $1$. So each number has wheels as good as one likes. Put more exactly: if one may use at most $N$ teeth, there is always a wheel whose error after one turn is smaller than $\frac1N$. It is the last convergent that fits, for the next one has more than $N$ teeth.

There is also a test in the other direction. If the result is below $\frac12$, the fraction must be a convergent, and nobody has to build the tower to know it. For suppose that it were not one. Then a convergent with no more teeth would do better in one turn. So both fractions would lie close to the number, and thus close to each other. But two different fractions with denominators $q$ and $r$ are at least $\frac1{qr}$ apart, and there would not be enough room. The test catches only good fractions, not all convergents: $\frac{333}{106}$ is a convergent of $\pi$ and fails.

Can every number get results well below $\frac12$? A little below, but not much. Each irrational number has infinitely many fractions for which the result is below $\frac1{\sqrt5}$, about $0.447$. And there it ends. For the golden number $[1;1,1,1,\dots]$, the results are $0.451$, $0.446$, $0.448$, $0.447$ and so on, and they gather at $\frac1{\sqrt5}$. It has no large floor, so it never gets a really good wheel. We take this last theorem on trust. It is proved with three neighbours in the tower instead of two.

## The road so far

![Figure 6. From a proud wheel to the best one.](figs/06-en.svg)

The number of teeth does not say how good a wheel is. A wheel is good if it stands in the tower, because all the others are mixed from two neighbours whose errors add up.

::: {.verse}
**The Wheel with Thirty Teeth**

| "I've thirty good teeth and they shine in the sun,
|     And you, little fellow, have four."
| They each went around with the years, one by one,
|     Till each had come back to the door.
|
| The small one came home with a slip like a hair,
|     The large one was late for its tea.
| "It isn't the teeth," said the bench to the pair,
|     "It's where in the tower you'd be."
:::

Oliver hung his wheel over the door, where it could shine and did no harm. While he was on the ladder he saw the whole tower of $\sqrt2$ at once, and he saw nothing but twos. In the tower of $\pi$ there is a $7$, a $15$, a $1$ and a $292$, as if somebody had thrown dice. Why do the floors of a root keep such good order? Do other roots do it too?

## The mathematical secret

> Let $x$ be irrational with the convergents $\frac{p_n}{q_n}$.
>
> **Theorem 1 (best approximation).** If $1\le q<q_{n+1}$ and $\frac pq\ne\frac{p_n}{q_n}$, then
>
> $$|qx-p|>|q_nx-p_n|.$$
>
> **Theorem 2 (Dirichlet).** For each whole number $N\ge1$ there are whole numbers $p$ and $q$ with $1\le q\le N$ and $|qx-p|<\frac1N$.
>
> **Theorem 3 (Legendre).** If $\left|x-\dfrac pq\right|<\dfrac1{2q^2}$ with $q\ge1$, then $\dfrac pq$ is a convergent of $x$.
>
> **Theorem 4 (Hurwitz).** There are infinitely many fractions with $\left|x-\dfrac pq\right|<\dfrac1{\sqrt5\,q^2}$. For $x=\dfrac{1+\sqrt5}2$ no number greater than $\sqrt5$ can stand here.
>
> **The nearest fraction with $q\le N$.** Let $q_n\le N<q_{n+1}$ and let $t$ be the whole part of $\dfrac{N-q_{n-1}}{q_n}$. The nearest one is $\dfrac{p_n}{q_n}$ or $\dfrac{p_{n-1}+t\,p_n}{q_{n-1}+t\,q_n}$.

The lines $|\ |$ mean the size without the sign. The number $|qx-p|$ is the error after one full turn, and $\left|x-\frac pq\right|$ is the error in one year. The proof of Theorem 1 is the mixture: $p=up_n+vp_{n+1}$ and $q=uq_n+vq_{n+1}$ with whole numbers $u,v$ of opposite signs, so in $qx-p=u(q_nx-p_n)+v(q_{n+1}x-p_{n+1})$ both parts have the same sign.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Error after one turn | A leap wheel comes home $45$ minutes wrong | To judge a small and a large wheel fairly |
| Record holders | Five wheels out of a whole box | To know that the convergents are the best |
| Mixture | $25=29-4$, and the errors add up | To see why no other wheel can win |
| Steps in between | $\frac{15}{62}$ and $\frac{23}{95}$ on the way to $\frac{31}{128}$ | The nearest fraction when there is a limit |
| Large next floor | Stop before the $292$ | To find a good fraction at one glance |
| The test with $\frac1{2q^2}$ | Too little room for two fractions | To recognise a convergent without a tower |

## Think about it

1. The convergents of $\sqrt2$ begin with $\frac11,\frac32,\frac75$. Is $\frac43$ a record holder? Which mixture is it?
2. What happens to the proof if the two neighbours are wrong on the same side?
3. A friend offers $\frac{22}7$ for $\pi$ and does not know what a tower is. How can you find out, with one subtraction, that it is a convergent? You may use $\pi\approx3.14159$.

::: {.answers}
**Answers.** 1. No. After one turn $\frac43$ is wrong by $|3\sqrt2-4|\approx0.243$, and $\frac32$ with fewer teeth only by $0.172$. It is $\frac75$ less $\frac32$: $4=7-3$ and $3=5-2$. 2. Then the errors could cancel each other, and a mixture could be better than both. The proof needs the two bells that ring in turn. 3. $\frac{22}7\approx3.14286$, so the error is about $0.0013$. The test asks for less than $\frac1{2\cdot49}\approx0.0102$, and this is fulfilled.
:::

## History notes

**355 and 113 in the fifth century.** The Chinese mathematician and astronomer Zu Chongzhi, who lived from $429$ to $501$, gave two fractions for $\pi$: $22$ to $7$ as the approximate value, and $355$ to $113$ as the precise one. He also knew that $\pi$ lies between $3.1415926$ and $3.1415927$. His book is lost, so nobody can say for sure how he found the second fraction. According to one suggestion, he mixed: from $\frac31$ and $\frac{22}7$ one gets $\frac{3+16\cdot22}{1+16\cdot7}=\frac{355}{113}$. This would be a mixture in which the errors do cancel, because here both parts are added.

*Source: J. J. O'Connor and E. F. Robertson, "Zu Chongzhi", MacTutor History of Mathematics Archive.*

**The calendar in the kitchen.** Julius Caesar gave the calendar one leap day in four years. This is $0.0078$ of a day too much for each year, and by the sixteenth century the beginning of spring had moved from March $23$ to March $11$. In $1582$ Pope Gregory XIII ordered $97$ leap days in $400$ years: the years $1700$, $1800$ and $1900$ are no leap years, but $1600$ and $2000$ are. The mean year has $365.2425$ days, and only after about $3300$ years will the calendar be one day wrong. That is Caesar's wheel with four teeth, and three pins are pulled out by hand every four hundred years.

*Source: United States Naval Observatory, Astronomical Applications Department, "Leap Years".*
