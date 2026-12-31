---
title: The Ferryman's Field
form: 2
quote: "My piece is the longest, and I demand to know why it is not the largest."
by: "The youngest heir, by way of the clerk"
---

The drawer for the power minus one, that is for $\frac1x$, had no page in it, only a will. The clerk had sent for a locksmith to open it. Now he held the last wish of a ferryman in his hand. "To my three children," it said, "I leave the field between the road and the bank, in three equal parts. The eldest gets it from 1 to 2, the second from 2 to 4, and the youngest from 4 to 8."

The three came the same afternoon. They had not spoken to one another for years, so each of them told the clerk, one after the other, that this was a fraud.

Can three pieces be equal if the last is four times as long as the first?

## Short and deep, long and thin

The road runs straight away from the landing. We measure along it, in units of a hundred steps. At the place $x$ the field is $\frac1x$ of a hundred steps deep, from the road down to the bank. So at 1 it is 100 steps deep, at 2 it is 50, and at 8 it is only twelve and a half.

![Figure 1. The field between the road and the bank. Each of the three pieces is twice as long as the one before.](figs/01-en.svg)

We already know why the drawer has no page in it. The rule for the powers gives $\frac{x^{n+1}}{n+1}$ for $x^n$, and with $n=-1$ one would have to divide by 0. But a page can exist without a formula. From tale 11.2 we know: as long as $x$ is above 0, $\frac1x$ is continuous, and so the land from 1 to $x$ has exactly the slope $\frac1x$. This land *is* the page. We call it

$$\ell(x)=\int_1^x\frac{dt}t$$

Here $\frac{dt}t$ is short for $\frac1t\,dt$: the depth at the place $t$, times a small piece of the road. The name of this function is the **natural logarithm**. Perhaps you know logarithms from school. There one asks which power of a number is wanted: $2^3=8$, so 3 is the logarithm of 8 to the base 2. The function $\ell$ answers the same question for another base, a number that we shall meet further on. That it does so, we take on trust until Chapter 16. All that follows here comes from the field itself.

So the will says that $\ell(2)$, $\ell(4)-\ell(2)$ and $\ell(8)-\ell(4)$ are the same number.

| Heir | From, to | Length | Depth at the beginning | Depth at the end |
|---|---|---:|---:|---:|
| The eldest | 1 to 2 | 1 | $1$ | $\frac12$ |
| The second | 2 to 4 | 2 | $\frac12$ | $\frac14$ |
| The youngest | 4 to 8 | 4 | $\frac14$ | $\frac18$ |

The eldest had the shortest piece and felt cheated. The youngest had the thinnest and felt cheated as well. Oliver looked down the columns. "The length doubles each time, and the depth is halved," he said. "So it stays the same."

The eldest answered through the clerk: this may be so for a rectangle, but the bank is bent.

## Ten strips for each

So we cut each piece into ten strips of equal length. The first strip of the eldest goes from 1 to 1.1. The first strip of the second heir goes from 2 to 2.2, and the youngest starts with 4 to 4.4. A strip of the second heir is twice as long as the strip of the eldest with the same number. And it is half as deep there, because $\frac1{2x}$ is half of $\frac1x$.

Now we lay boards inside each strip and cloth over it, as in tale 11.3. Each board of the second heir is twice as long and half as deep as the matching board of the eldest, so it has the same area. The same holds for the cloth, and for the youngest too. All three get the same sums:

| Strips in each piece | Boards, for all three | Cloth, for all three |
|---|---:|---:|
| 10 | 0.669 | 0.719 |
| 100 | 0.691 | 0.696 |
| 1000 | 0.6929 | 0.6934 |

![Figure 2. Four boards under the piece from 1 to 2 and four under the piece from 2 to 4. Here each piece has four strips in place of ten. Boards of the same number are equal in area.](figs/02-en.svg)

This works for any number of strips. Boards and cloth close in on one number, and it is the same number for all three. So Oliver was right, although the bank is bent. Each heir gets about 0.693 of a square with sides of a hundred steps, and that is 6,930 square steps.

The last tale gives the same answer in one line. Take a clock with double speed, $t=2s$. When $s$ moves on by $ds$, then $t$ moves on by $dt=2\,ds$. So $\frac{dt}t$ becomes $\frac{2\,ds}{2s}=\frac{ds}s$, and the two twos cancel. When $s$ goes from 1 to 2, $t$ goes from 2 to 4.

::: {.verse}
**The Will**

| The eldest got the short and deep,
|     The youngest long and thin.
| We laid down boards, we spread the cloth,
|     And closed the number in.
|
| For twice as long and half as deep
|     Is neither more nor less.
| The ferryman had reckoned right,
|     The three of them confess.
:::

## Times becomes plus

There is nothing special about the 2. If we stretch the field from 1 to $b$ in length by a factor $a$, it goes from $a$ to $ab$. Its depth is divided by $a$, and the land stays the same. So we can walk to $ab$ in two parts, first to $a$ and then through the stretched field:

$$\ell(ab)=\ell(a)+\ell(b)$$

Take $6=2\cdot3$. Up to 2 there is 0.693. From 2 to 6 lies the field from 1 to 3, stretched by two, and that is 1.099. Together this is 1.792.

![Figure 3. The land from 1 to 6 in two parts. The part from 2 to 6 is the land from 1 to 3, twice as long and half as deep.](figs/03-en.svg)

| Product | Land to the first number | Land to the second number | Sum | Land to the product |
|---|---:|---:|---:|---:|
| $2\cdot3=6$ | 0.693 | 1.099 | 1.792 | 1.792 |
| $2\cdot4=8$ | 0.693 | 1.386 | 2.079 | 2.079 |
| $3\cdot4=12$ | 1.099 | 1.386 | 2.485 | 2.485 |

This is what the page is good for. If you have a long list of these numbers, you can multiply by adding: look up two numbers, add, and search the list for the sum. The search has only one answer, because the land grows with each step.

Below 1 we walk back from 1. Walking back takes off what walking forward adds, so this land counts with a minus, as in the last tale, when the clock ran back. From 1 to $\frac12$ this gives $-0.693$. The rule asks for it too: $2\cdot\frac12=1$, and from 1 to 1 there is no land. So $\ell(2)$ and $\ell(\frac12)$ must add up to 0.

## How far is it to ten?

The second heir would have liked more land. The field goes on behind 8, although it gets thinner and thinner. Alice asked how far one must go to have 10 units from 1 on, and Oliver doubted that there was so much in all.

Each doubling brings 0.693 again. After 14 doublings one has 9.70, after 15 doublings 10.40. So one gets there, but the end lies at $2^{15}=32{,}768$ hundred steps. If a step is 70 centimetres, that is about 2,300 kilometres down the road, and the field is still two millimetres deep there. For 100 units one would need 145 doublings. The land grows past every number, only very slowly.

Not every field that gets thinner does this. Under $\frac1{x^2}$ the page is $-\frac1x$, and the land from 1 to $x$ is $1-\frac1x$. This stays below 1, however far we walk. So one has to ask how fast a field gets thinner.

![Figure 4. The land from 1 to x for two fields. Under one over x it passes 1 at the place e and goes on without end. Under one over x squared it never reaches 1.](figs/04-en.svg)

## Two places in the field

Where does the ferryman's field have exactly 1 unit? At 2 there is 0.693, which is too little. At 3 there is 1.099, which is too much. The land has a slope everywhere, so it is continuous, and by the intermediate value theorem of Chapter 5 it takes the value 1 somewhere between. It takes it only once, because it always grows. This place is called $e$, and it is about 2.718. It is the base of the natural logarithm, the number that we promised above. We have met a number of this name in tale 3.2, at the lock with the interest. That it is the same number, we also take on trust until Chapter 16.

The other place is 0, at the landing. There the field has no end in the depth. From 1 back to $\frac12$ there are 0.693 units, from $\frac12$ to $\frac14$ the same again, and so on for each halving. So the land between 0 and 1 is larger than every number, and no page for $\frac1x$ can cross the 0. A will may begin at 1, or at $\frac18$, but not at 0.

![Figure 5. Toward the landing. Each piece is half as long and twice as deep as the one to its right, and each has 0.693 units.](figs/05-en.svg)

## The road so far

![Figure 6. The land from 1 to x has two properties. One gives its slope. The other turns times into plus, and from it follows that the land has no end. Both together give each size exactly one place.](figs/06-en.svg)

The eldest asked the clerk to tell the youngest that the sums were correct. The youngest asked him to say thank you. Then the second heir remarked, to nobody, that there is a pear tree at the place 4. It stands exactly on the line. Whose pears are they? All three began to speak at once, loudly and to each other, for the first time in years.

The clerk took the will back to drawer minus one and glued a label on it: "One over $x$: see the will."

Now no drawer in the row was without a page. For Saturday he had planned the spring cleaning. He pulled out all the drawers and tipped the pages onto one heap, so that he could dust the wood. Which page belongs to which flow, he would find out afterwards.

## The mathematical secret

> **The land under one over x.** For $x>0$ let $\displaystyle\ell(x)=\int_1^x\frac{dt}t$. Then $\ell$ is differentiable with $\ell'(x)=\frac1x$. For all $a,b>0$ we have $\ell(ab)=\ell(a)+\ell(b)$. The function $\ell$ always grows, and it takes each real number exactly once.

How to read the signs: $\frac{dt}t$ is short for $\frac1t\,dt$. For $x$ below 1 the integral goes backward, and $\ell(x)$ is negative. The place where $\ell$ takes the value 1 is called $e$.

Why this is true: $\frac1t$ is continuous for $t>0$, so the first part of the fundamental theorem gives the slope. The land from 1 to $ab$ is the land from 1 to $a$ and the land from $a$ to $ab$. In the second part we put $t=as$. It becomes $\int_1^b\frac{ds}s$, and this is $\ell(b)$. The slope is above 0 everywhere, so $\ell$ grows, by Chapter 8. From $\ell(ab)=\ell(a)+\ell(b)$ we get $\ell(2^n)=n\,\ell(2)$ and $\ell\bigl(\frac1{2^n}\bigr)=-n\,\ell(2)$. So $\ell$ gets above each number and below each number, and by the intermediate value theorem it leaves none out.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The page for $\frac1x$ is the land itself | An empty drawer and a will | Have an antiderivative without a formula |
| Twice as long, half as deep | Three heirs with equal parts | See equal areas without a sum |
| Times becomes plus | The walk to 6 by way of 2 | Multiply by adding |
| No end, but slow | Fifteen doublings for 10 | Ask how fast a field gets thinner |
| Size 1 at $e$ | Too little at 2, too much at 3 | Know where $e$ lives |

## Think about it

1. The land from 1 to 5 is 1.609. How large is it from 1 to 10, from 1 to 25, and from 1 to $\frac15$?
2. A fourth child turns up and gets the field from 3 to 12. Is that fair?
3. Let $x$ be larger than 1. Lay one single board and one single cloth from 1 to $x$. What do you learn about $\ell(x)$?

::: {.answers}
**Answers.** 1. $10=2\cdot5$, so $0.693+1.609=2.302$. (With more decimals it is 2.303.) $25=5\cdot5$ gives $1.609+1.609=3.218$. And for $\frac15$ we get $-1.609$. 2. No. The field from 3 to 12 is the field from 1 to 4, stretched by three. That is $\ell(4)=1.386$, as much as two of the others have together. The piece also overlaps with theirs. 3. The board is $x-1$ long and $\frac1x$ deep, the cloth is 1 deep. So $1-\frac1x\le\ell(x)\le x-1$.
:::

## History notes

**Equal quotients, equal land.** Grégoire de Saint-Vincent was a Jesuit from Bruges. His *Opus geometricum* of 1647 has more than 1250 pages. In it he showed for the curve $y=\frac1x$ that the land over $[a,b]$ is as large as the land over $[c,d]$ if $\frac ab=\frac cd$. He did not write that this has to do with logarithms. The connection was made by his pupil Alphonse Antonio de Sarasa. Many readers took up the book mainly because of an error: it also claimed to square the circle.

*Source: J. J. O'Connor and E. F. Robertson, "Gregorius Saint-Vincent", MacTutor History of Mathematics, University of St Andrews.*

**The place that nobody named.** In 1661 Christiaan Huygens studied the land under $y=\frac1x$ and its relation to the logarithm. In the same year he calculated the logarithm of $e$ to base 10, to 17 decimal places. But for him it was a constant in a calculation, and he did not say that there is a number behind it. That number is $e$, and the land from 1 to $e$ has the size 1.

*Source: J. J. O'Connor and E. F. Robertson, "The number e", MacTutor History of Mathematics, University of St Andrews.*
