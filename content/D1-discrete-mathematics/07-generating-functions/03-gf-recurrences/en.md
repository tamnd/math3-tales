---
title: Read It off the Line
form: 2
quote: "I have been to peg nineteen. It is damp there, and the number is wet too."
by: "From the report of an expedition that turned back early"
---

On Tuesday the paver asked for the card on peg $50$, and nobody was keen to fetch it.

He builds paths from short stones, one step long, and long stones, two steps long. On his line the card on peg $n$ says how many different paths there are with a length of $n$ steps. Two paths are the same if the same stones lie in the same order. For four steps there are five of them, so peg $4$ holds a $5$.

![Figure 1. All paths of four steps. The card on peg 4 of the paver's line is 5.](figs/01-en.svg)

A customer had now ordered a path of $50$ steps and wanted to choose from all of them. Oliver put on rubber boots, went along the line with a lamp, and came back at peg $19$. The card there said $6765$. After that, he reported, there was mostly canal.

The label of the line hung at the window all the time, dry and small: $\dfrac1{1-x-x^2}$. Can one read a card far out on the line from its label, without going there?

## A line that writes its own label

Professor Abel thought that one should not begin with the paver. On a higher line hung the numbers of the tower of discs from Chapter 6. Its card on peg $n$ says how many moves a tower of $n$ discs needs. It follows a rule: each card is twice the card before it, plus $1$.

$$0,\quad 2\cdot0+1=1,\quad 2\cdot1+1=3,\quad 2\cdot3+1=7,\quad 2\cdot7+1=15.$$

A rule that makes each number of a row from the numbers before it is called a **recurrence**. Alice called this line $T$ and hung below it $2xT$: the same cards, doubled, and one peg later. Then she took the lower line from the upper one. The rule says what is left. From peg $1$ on, each card is twice the one before plus $1$, so exactly $1$ is left there. On peg $0$ stays the $0$.

![Figure 2. The line of the tower, the doubled line one peg later, and the difference. Only ones are left, from peg 1 on.](figs/02-en.svg)

So $T-2xT=x+x^2+x^3+\cdots$. The right side is the line of ones moved by one peg, and that is $\dfrac{x}{1-x}$. On the left stands $(1-2x)\,T$. Together they give the label:

$$T=\frac{x}{(1-x)(1-2x)}.$$

This works because the rule is the same on all pegs, so one subtraction uses it everywhere at once.

## Two cards on one peg

Now Alice looked at the bottom of the label. There were two brackets, and she knew both of them from the day before. $\dfrac1{1-2x}$ is the line $1,2,4,8,\dots$, and $\dfrac1{1-x}$ is the line of ones. Could the line of the tower be a mixture of the two, $A$ times the first and $B$ times the second?

Two pegs are enough to find $A$ and $B$. On peg $0$ the mixture has $A+B$, and it must be $0$. On peg $1$ it has $2A+B$, and it must be $1$. The second is larger than the first by $A$, so $A=1$ and $B=-1$. This fits on the first two pegs, but that says nothing about the others yet. So she added the two fractions as one does at school, with a common bottom:

$$\frac1{1-2x}-\frac1{1-x}=\frac{(1-x)-(1-2x)}{(1-2x)(1-x)}=\frac{x}{(1-2x)(1-x)}.$$

It is the same label, so it is the same line, on every peg. And the card of the mixture is known for each peg:

$$T_n=2^n-1.$$

For $n=4$ this is $16-1=15$, as above. For $50$ discs it is $2^{50}-1$, and no one has to move a single disc. To write a fraction as a sum of fractions with one bracket below is called a splitting into **partial fractions**.

::: {.verse}
**Two Cards on a Peg**

| On every peg two cards were hung,
| From two old lines together strung.
| Take one from one, and nought is there.
| Take one from two, there's one to spare.
| Take one from four, and three remain,
| Take one from eight: the tower again!
| The paver scratched his chin. "And so
| One line was two, and did not show."
:::

## The brackets of the paver

The paver wanted his own line taken apart in the same way. But his label has no brackets below. It has $1-x-x^2$, and the brackets must first be found. We look for two numbers $g$ and $h$ with $(1-gx)(1-hx)=1-x-x^2$. If one multiplies out, there is $-(g+h)$ on peg $1$ and $gh$ on peg $2$. So we need

$$g+h=1,\qquad g\cdot h=-1.$$

Oliver tried whole numbers, found none, and wanted to give up. But nobody said that they must be whole. Put $h=1-g$ into the second equation: $g(1-g)=-1$, or $g^2=g+1$. This is the characteristic equation of Chapter 6. There we asked for a number $t$ whose powers $1,t,t^2,\dots$ obey the rule of the paver. It has the two solutions

$$g=\frac{1+\sqrt5}2\approx1.618,\qquad h=\frac{1-\sqrt5}2\approx-0.618.$$

Chapter 6 wrote $t^2-t-1$, and the label has $1-x-x^2$. The numbers $1,-1,-1$ are the same, in the opposite order. To get from one to the other, divide $t^2-t-1=(t-g)(t-h)$ by $t^2$ and write $x$ for $\frac1t$. Each bracket gets one $t$, and so $t-g$ becomes $1-gx$.

![Figure 3. The polynomial of Chapter 6 and the bottom of the label have the same numbers in opposite order.](figs/03-en.svg)

## Two lines without a whole number

Two pegs again give the mixture. On peg $0$ we need $A+B=1$, and on peg $1$ we need $gA+hB=1$. Put $B=1-A$ into the second: $(g-h)A=1-h$. Here $g-h=\sqrt5$ and $1-h=g$, so $A=\dfrac g{\sqrt5}\approx0.724$. Then $B=1-A=\dfrac{-h}{\sqrt5}\approx0.276$.

This fits on two pegs. For all the others Alice added the two fractions, as with the tower:

$$\frac A{1-gx}+\frac B{1-hx}=\frac{(A+B)-(Ah+Bg)x}{(1-gx)(1-hx)}.$$

Here $A+B=1$ and $Ah+Bg=\frac{gh-hg}{\sqrt5}=0$. So the top is $1$, the bottom is $1-x-x^2$, and this is the label of the paver. The card on peg $n$ of his line is $Ag^n+Bh^n$, that is

$$\frac{g^{\,n+1}-h^{\,n+1}}{\sqrt5}.$$

| Peg | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| First line, $Ag^n$ | 0.724 | 1.171 | 1.894 | 3.065 | 4.960 | 8.025 |
| Second line, $Bh^n$ | 0.276 | −0.171 | 0.106 | −0.065 | 0.040 | −0.025 |
| Together | 1 | 1 | 2 | 3 | 5 | 8 |

Neither of the two lines has a whole number on it, and yet the sum is whole on each peg, because the label is the same. The second line gets smaller from peg to peg, because $h$ is smaller than $1$ in size. It starts at $0.276$, so it is never as large as a half. So **the card on peg $n$ is the whole number nearest to $Ag^n$**.

![Figure 4. The paver's line is the sum of two lines. The first grows 1.618 times from peg to peg. The second changes its sign and fades, and it is drawn 20 times taller.](figs/04-en.svg)

For peg $10$ this gives $88.998$, so the card is $89$. For peg $50$ Oliver asked his pocket calculator, and it said $20\,365\,011\,074$. The paver sat down. At the rate of one path a second, he said, the customer would be choosing for more than six hundred years.

## The same bracket twice

The tower and the paver had two different brackets below. What if both are the same?

The paver has a sample line for this. He lays $n$ stones in a row, each of them red or blue, and he puts one gate before them, between two of them or after them. There are $2^n$ ways to choose the colours and $n+1$ places for the gate, so the cards are $(n+1)2^n$: $1,4,12,32$ and so on. Before the gate is a row of coloured stones, after the gate is another one, and the lengths add up to $n$. So the line is a product,

$$\frac1{1-2x}\cdot\frac1{1-2x}=\frac1{(1-2x)^2}.$$

![Figure 5. Two stones, red or blue, and a gate: 3 places times 4 colourings are 12 rows.](figs/05-en.svg)

Oliver mixed as before: $A$ times $\frac1{1-2x}$ and $B$ times $\frac1{1-2x}$. But this is only $(A+B)$ times one line. With $1$ on peg $0$ it has $2$ on peg $1$, and not $4$. A double bracket needs a second line, $\frac1{(1-2x)^2}$ itself. Its cards come from $1+2x+3x^2+\cdots=\frac1{(1-x)^2}$ if one puts $2x$ in the place of $x$. More is not needed: $\frac A{1-cx}+\frac B{(1-cx)^2}$ has the top $(A+B)-Acx$, and with $c\ne0$ this can be any top that ends at peg $1$. So **a bracket $1-cx$ that comes twice brings the cards $c^n$ and $(n+1)c^n$ into the mixture**.

## A rule with a tail

The laundress hangs rows of shirts in the loft, white, blue or yellow, and she wants at least one yellow shirt in each row. Let $a_n$ be the number of such rows with $n+1$ shirts. If the last shirt is yellow, the other $n$ are free, which gives $3^n$ rows. If it is white or blue, the yellow one must be among the others, which gives $2a_{n-1}$ rows:

$$a_n=2a_{n-1}+3^n,\qquad a_0=1.$$

The cards are $1$, $2\cdot1+3=5$, $2\cdot5+9=19$, $2\cdot19+27=65$. Alice took away the doubled line, and the tail $1,3,9,27,\dots$ was left, with the label $\frac1{1-3x}$. So the line of these rows has the label $\frac1{(1-2x)(1-3x)}$, and the tail has only brought one more bracket. The mixture is $3\cdot3^n-2\cdot2^n=3^{n+1}-2^{n+1}$. One can check it without any line: of all $3^{n+1}$ rows take away the $2^{n+1}$ rows without yellow.

![Figure 6. The nine rows of two shirts. Four have no yellow shirt, and five have at least one.](figs/06-en.svg)

The work was the same each time.

| Step | What one does | For the tower |
|---|---|---|
| 1 | Take away moved copies, as the rule says | $T-2xT=x+x^2+\cdots$ |
| 2 | Write the label | $\dfrac{x}{(1-x)(1-2x)}$ |
| 3 | Split it by its brackets | $\dfrac1{1-2x}-\dfrac1{1-x}$ |
| 4 | Read the card on peg $n$ | $2^n-1$ |

It works if each card is made from a fixed number of cards before it, always with the same factors, and if a tail has such a label too. It does not work for the rule $a_n=n\cdot a_{n-1}$ with the cards $1,1,2,6,24$. There the factor is a new one on each peg, so no moved copy of the line takes everything away at once.

## The road so far

![Figure 7. From a rule to a card far out on the line.](figs/07-en.svg)

The customer took the straight path of fifty short stones, because it was the first one that he was shown. Alice left a note for the next expedition:

::: {.verse}
**How to Read Peg Fifty**

| Take off the twins, and you will see
|     How little has to stay.
| Write that above. Below must be
|     What took the rest away.
|
| Then split the bottom, part by part,
|     And find an old friend there.
| Each friend knows all its cards by heart,
|     At fifty or elsewhere.
:::

In all these rules each card was made from one or two cards just before it. But in the loft the laundress was putting shirts into shirts, to save space, and there the rule for a card asked for all the cards before it, multiplied in pairs. Can a line like that have a label too?

## The mathematical secret

> **Linear recurrence:** $a_n=c_1a_{n-1}+c_2a_{n-2}+\cdots+c_ka_{n-k}$ for all $n\ge k$, with fixed numbers $c_1,\dots,c_k$.
>
> **Its generating function is a fraction:** $\displaystyle\sum_{n\ge0}a_nx^n=\frac{P(x)}{1-c_1x-c_2x^2-\cdots-c_kx^k}$, where $P$ ends before peg $k$. For $k=2$ it is $P=p_0+p_1x$. The first $k$ numbers $a_0,\dots,a_{k-1}$ decide what $P$ is. The other way round, each such fraction gives a sequence with this recurrence.
>
> **Partial fractions:** if the bottom is $(1-r_1x)\cdots(1-r_kx)$ with different numbers $r_1,\dots,r_k$, then $a_n=A_1r_1^n+\cdots+A_kr_k^n$. If a bracket $1-rx$ comes twice, its part is $(A+Bn)\,r^n$. If it comes $m$ times, the bracket before $r^n$ goes up to $n^{m-1}$.
>
> **Fibonacci numbers:** $\dfrac1{1-x-x^2}$ has the coefficients $\dfrac{g^{n+1}-h^{n+1}}{\sqrt5}$ with $g=\dfrac{1+\sqrt5}2$ and $h=\dfrac{1-\sqrt5}2$.

Read the big sign $\sum_{n\ge0}$ as "the cards of all pegs from $0$ on, tied together". The bottom of the fraction is the characteristic polynomial of Chapter 6, written backwards, and the $r_i$ are its roots. That such a bottom always splits into brackets, if one allows complex numbers, is a theorem of algebra that we take on trust here. An extra term such as $1$ or $3^n$ in the recurrence brings its own bracket into the bottom. $g$ is the golden ratio.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| From rule to label | The line minus its doubled twin | Turn endless rules into one fraction |
| Partial fractions | Two cards on each peg | Read a card far out |
| Two pegs are enough | $A+B$ and $2A+B$ | Find the parts of the mixture |
| Bottom and characteristic polynomial | The same numbers, read backwards | Join Chapter 6 with this line |
| Double bracket | A gate in a row of coloured stones | Explain the factor $n+1$ |
| Extra term | At least one yellow shirt | Solve rules with a tail |

## Think about it

1. A line begins with $2$ and $5$, and then each card is $5$ times the card before minus $6$ times the one before that. Show that its label is $\dfrac{2-5x}{(1-2x)(1-3x)}$, and find the card on peg $n$.
2. Why does the line $\dfrac{1}{1-x-x^2}$ need no rubber boots, although $g$ has endlessly many decimals?
3. Oliver finds the cards $1,2,4,8,16$ on five pegs and says that the line must be $\dfrac1{1-2x}$. Is he right?

::: {.answers}
**Answers.** 1. Multiply the line by $1-5x+6x^2=(1-2x)(1-3x)$. On peg $0$ there is $2$, on peg $1$ there is $5-5\cdot2=-5$, and by the rule there is $0$ on all later pegs. For the mixture $A+B=2$ and $2A+3B=5$, so $A=B=1$. The card is $2^n+3^n$: $2,5,13,35$. 2. The card is the whole number nearest to $Ag^n$. Enough decimals of $g$ show which one it is, and for peg $50$ a calculator with some fifteen digits is good enough. 3. Not from five cards. Many lines begin in this way and go on differently. He needs a rule that holds on all pegs, or a label.
:::

## History notes

**A formula with the wrong name.** The formula for the Fibonacci numbers with $\sqrt5$ is known as the formula of Binet. Jacques Binet published it in 1843. The MacTutor archive says in his life that he was not the first to find it, since Abraham de Moivre had discovered it much earlier, in 1718. The same page tells that Binet is better known for his work on matrices, and for the rule for multiplying them. A matrix can also carry the paver from one number to the next.

*Source: J. J. O'Connor and E. F. Robertson, "Jacques Philippe Marie Binet", MacTutor History of Mathematics.*
