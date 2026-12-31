---
title: The Line for Things with Names
form: 2
quote: "This shirt is mine. If you can read this, you are standing too close."
by: "Sewn into a collar of the ferry crew"
---

On Friday evening four people stood in the yard, and each of them wore the shirt of somebody else.

It was the crew of the ferry: Ada, Ben, Cora and Dirk. Beside the door of the wash-house they have four hooks, and over each hook is a name. That afternoon Oliver had hung the four clean shirts there. He had learned on Wednesday that shirts are all alike, so he had not looked into the collars. The crew took the shirts from their own hooks, and now Ada's sleeves hung down to her knees, and Ben could not lift his arms.

![Figure 1. Four hooks and four shirts. On each hook is the name of a person, and on each shirt the first letter from its collar.](figs/01-en.svg)

"Not one of the four on its own hook," said Oliver. "What bad luck!"

Professor Abel asked how bad it was. There are $24$ orders in which one can hang four shirts on four hooks. In how many of them does no shirt hang on its own hook? Oliver guessed one half, $12$. Alice thought that so much must go wrong at once that there could be only one or two. The washing line can count such things. But until now nothing on it had had a name.

## Two shirts on two rods

Alice began with less. In the drying loft are a left rod and a right rod, and she had only the shirts of Ada and Ben. The order on a rod counts. In how many ways can one hang them up?

On one rod, $n$ shirts with names can hang in $n!$ orders: $1,1,2,6,\dots$ Two rods, thought Oliver, are a product of two lines, as on Monday. So peg $2$ gets $1\cdot2+1\cdot1+2\cdot1=5$. Alice drew all ways, and there were six.

![Figure 2. The six ways to hang the shirts of Ada (A) and Ben (B) on two rods.](figs/02-en.svg)

The middle is to blame. The product says that one shirt left and one shirt right is $1\cdot1$ way, and for shirts that are all alike this was true. Now one must also ask who hangs left, and there are two answers. In general, if $k$ of the $n$ shirts go left, one must first choose which ones. By Chapter 2 there are $\binom nk$ choices.

| Shirts left, right | Choices of the names | Orders left | Orders right | Ways |
|---|---:|---:|---:|---:|
| 0, 2 | 1 | 1 | 2 | 2 |
| 1, 1 | 2 | 1 | 1 | 2 |
| 2, 0 | 1 | 2 | 1 | 2 |

So if there are $a_k$ ways for $k$ named things on the left, and $b_k$ ways for $k$ named things on the right, then for $n$ things on both together there are

$$c_n=\binom n0a_0b_n+\binom n1a_1b_{n-1}+\cdots+\binom nna_nb_0.$$

## The card is divided

The old product does not have these new factors. Must the laundress now learn a new one? Look at what stands in such a factor:

$$\binom nk=\frac{n!}{k!\,(n-k)!}.$$

So there is a division by $k!$, and we divide $a_k$ by it. There is also a division by $(n-k)!$, and we divide $b_{n-k}$ by it. The $n!$ stands in each term, so we divide both sides of the equation by $n!$. Then

$$\frac{c_n}{n!}=\frac{a_0}{0!}\cdot\frac{b_n}{n!}+\frac{a_1}{1!}\cdot\frac{b_{n-1}}{(n-1)!}+\cdots+\frac{a_n}{n!}\cdot\frac{b_0}{0!},$$

and this is Monday's product, without any binomial coefficient. So the product may stay as it is. Only the cards must change: on peg $n$ one hangs the count divided by $n!$. The line

$$a_0+a_1x+a_2\frac{x^2}{2!}+a_3\frac{x^3}{3!}+\cdots$$

is called the **exponential generating function** of the numbers $a_0,a_1,a_2,\dots$ Who wants the count back takes the card from peg $n$ and multiplies it by $n!$.

For one rod the counts are $1,1,2,6,24$, and divided they are all $1$. That is the line of ones, $\frac1{1-x}$. For two rods it is $\frac1{(1-x)^2}$ with the cards $1,2,3,4,\dots$ On peg $2$ hangs a $3$, and $3\cdot2!=6$. There are the six ways.

So there are two kinds of lines, and the things decide which one is needed. If they are all alike, as the shirts of the choir and the coins of one kind are, the counts go on the line as they are. If they have names, and one must choose who belongs to which group, each count is divided by $n!$ first.

![Figure 3. One rod. Each count is divided by n!, and the line of ones appears.](figs/03-en.svg)

::: {.verse}
**Two Collars**

| Two shirts alike, one on each side:
|     It can be done one way.
| With names there's something to decide:
|     Whose shirt goes left today?
|
| So choose the names for left, and count
|     The orders, left and right.
| Or first divide each card's amount,
|     And Monday's rule is right.
:::

## The line of the basket

In a basket there is no order. $n$ named shirts can lie in one basket in one way only, all of them together. So all counts are $1$, and the cards are $1,1,\frac12,\frac16,\frac1{24},\dots$ This line comes up so often that it has its own letter:

$$E(x)=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots$$

What does $E\cdot E$ count? $n$ named shirts in a red and a blue basket. Each shirt goes into one of two baskets, so there are $2^n$ ways. The cards are $\frac{2^n}{n!}$, and that is the line $E$ with $2x$ in the place of $x$.

![Figure 4. The line of one basket, and its product with itself. On peg 3 of the product stands 1/6 + 1/2 + 1/2 + 1/6 = 4/3. The last row shows the cards times n!.](figs/04-en.svg)

If there are $a$ red and $b$ blue baskets, each shirt has $a+b$ places. So $E(ax)\cdot E(bx)=E((a+b)x)$. In particular $E\cdot E\cdot E=E(3x)$.

Alice also looked for the inverse of $E$. She gave every second card a minus, $1,-1,\frac12,-\frac16,\dots$, and called this line $E(-x)$. Then she multiplied it by $E$. On peg $1$ there was $1-1=0$, on peg $2$ there was $\frac12-1+\frac12=0$, and on peg $3$ there was $\frac16-\frac12+\frac12-\frac16=0$. On each peg $n\ge1$ the card times $n!$ is $\binom n0-\binom n1+\binom n2-\cdots$. By the binomial theorem of Chapter 2 this is $(1-1)^n$, and so it is $0$. Only the $1$ on peg $0$ is left:

$$E(x)\cdot E(-x)=1.$$

Ada wished that no basket stays empty. Then one takes the $1$ from peg $0$ of each line and multiplies $E-1$ with itself. For three baskets one opens the brackets, $(E-1)^3=E^3-3E^2+3E-1$, and this is $E(3x)-3E(2x)+3E(x)-1$. So four shirts can lie in three baskets, with none of them empty, in $3^4-3\cdot2^4+3=36$ ways.

## The hooks

Now for the four shirts and their hooks. Alice wrote down all six orders for three shirts and sorted them by the shirts that hang on their own hook.

![Figure 5. The six orders of three shirts. The shirts on their own hook are marked.](figs/05-en.svg)

Each order splits the shirts into two groups. Some hang on their own hook, and the others all hang on a wrong one. Let $W_n$ be the number of orders of $n$ shirts in which no shirt hangs on its own hook. The mathematicians call such an order a **derangement**. For no shirts we set $W_0=1$: nobody can complain.

If $k$ shirts are right, there are $\binom nk$ choices for these. They can hang in one way only, and the other $n-k$ can hang in $W_{n-k}$ ways. For three shirts that gives

$$1\cdot W_3+3\cdot W_2+3\cdot W_1+1\cdot W_0=2+3+0+1=6.$$

This is a product of two lines for things with names. The group of the right shirts is like a basket, so its line is $E$. Let $W$ be the line of the wrong ones, with the cards $\frac{W_n}{n!}$. Together they give all orders, and that is the line of ones:

$$E\cdot W=\frac1{1-x}.$$

We want $W$. So we multiply both sides by $E(-x)$, because $E(-x)\cdot E=1$:

$$W=\frac{E(-x)}{1-x}.$$

To divide by $1-x$ means to make running totals, as we know since Monday. The cards of $E(-x)$ are $1,-1,\frac12,-\frac16,\frac1{24}$. Alice added them up from the window outwards, and at the end she multiplied each by $n!$.

![Figure 6. From top to bottom: E(−x), its running totals, and the totals times n!.](figs/06-en.svg)

On peg $4$ hangs $\frac38$, and $\frac38\cdot24=9$. So in $9$ of the $24$ orders no shirt hangs on its own hook. Neither of the two guesses was right.

![Figure 7. The nine orders of four shirts in which none is on its own hook.](figs/07-en.svg)

## More and more shirts

Each total is the one before it plus the next card of $E(-x)$:

$$\frac{W_n}{n!}=\frac{W_{n-1}}{(n-1)!}+\frac{(-1)^n}{n!}.$$

Multiply this by $n!$, and remember that $n!=n\cdot(n-1)!$. Then the fractions are gone, and a short rule for the counts is left:

$$W_n=n\,W_{n-1}+(-1)^n.$$

From $9$ comes $5\cdot9-1=44$, and from $44$ comes $6\cdot44+1=265$.

| Shirts | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| All orders | 1 | 2 | 6 | 24 | 120 | 720 |
| None on its own hook | 0 | 1 | 2 | 9 | 44 | 265 |
| Share | 0 | 0.5 | 0.333 | 0.375 | 0.367 | 0.368 |

From four shirts on, the share hardly moves. For ten it is $1\,334\,961$ of $3\,628\,800$, which is $0.368$ again. You meet this number when ten friends draw lots for who gives a present to whom, each name once. In about $37$ of $100$ draws nobody gets his own name. In the other $63$ you have to put the lots back into the hat.

## The road so far

![Figure 8. From two rods to four hooks.](figs/08-en.svg)

So it was no very bad luck. The crew took the shirts off, stood in a circle, and each handed a shirt to the left. One pass was enough. Oliver held the pegs, and he wrote a poem for the collar of his own shirt:

::: {.verse}
**Four Hooks**

| Some shirts hang right, and some hang wrong:
|     Each order splits in two.
| So right times wrong, the whole line long,
|     Gives all that shirts can do.
|
| Change every second sign of E
|     And add along the line.
| Three eighths is what peg four will be:
|     Times twenty-four, that's nine.
:::

Only one thing in the last table gave Alice no peace. The share goes up and down, but less and less, as if it wanted to reach a number. On the line hang endlessly many cards, $1,-1,\frac12,-\frac16$ and so on. May one add them all?

## The mathematical secret

> **Exponential generating function** of the numbers $a_0,a_1,a_2,\dots$: the line $\displaystyle\sum_{n\ge0}a_n\frac{x^n}{n!}$.
>
> **Product:** if two such lines belong to $a_n$ and $b_n$, their product belongs to $\displaystyle c_n=\sum_{k=0}^n\binom nka_kb_{n-k}$. It counts the ways to split $n$ named things into two groups and to arrange each group.
>
> **The line $E$:** $\displaystyle E(x)=\sum_{n\ge0}\frac{x^n}{n!}$ has $E(ax)\,E(bx)=E((a+b)x)$, and so $E(x)\,E(-x)=1$.
>
> **Derangements:** the number $W_n$ of orders of $n$ things in which none is on its own place has the line $\displaystyle\sum_{n\ge0}W_n\frac{x^n}{n!}=\frac{E(-x)}{1-x}$. So $W_n=n!\left(1-\dfrac1{1!}+\dfrac1{2!}-\cdots+\dfrac{(-1)^n}{n!}\right)$.
>
> **No group empty:** the ways to put $n$ named things into $k$ named baskets, none of them empty, have the line $(E(x)-1)^k$.

Read $a_n\frac{x^n}{n!}$ as "on peg $n$ hangs $a_n$, divided by $n!$". The two groups of the product have names too: left and right, or right and wrong.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Choose the names first | Two shirts on two rods: 6, not 5 | See when the old product counts too little |
| Divide the card by $n!$ | The binomial coefficient is shared out | Keep the old product |
| $\frac1{1-x}$ | One rod: all orders | Line for things in an order |
| $E(x)$ | One basket: no order | Line for "all together, in one way" |
| $E(-x)$ | Every second card gets a minus | Divide by $E$ |
| $\frac{E(-x)}{1-x}$ | Right shirts and wrong shirts | Count the derangements |

## Think about it

1. Three shirts with names go into a red and a blue basket, and no basket stays empty. In how many ways can this be done? Find it with $(E-1)^2$.
2. In how many orders of four shirts does exactly one shirt hang on its own hook?
3. When do you use the line of Monday, and when the one of today: for paying a bill with coins, and for seating people in two rows?

::: {.answers}
**Answers.** 1. $(E-1)^2=E(2x)-2E(x)+1$. On peg $3$ the count is $2^3-2=6$. 2. Choose the right shirt in $4$ ways. The other three all hang wrong, in $W_3=2$ ways. That makes $8$. 3. Coins of one kind are all alike, so for a bill use the line of Monday. People have names, and one must choose who sits in which row, so there use the line of today.
:::

## History notes

**The game of thirteen.** In 1708 Pierre Rémond de Montmort published a book on games of chance. One of its problems comes from a card game. The dealer shuffles $52$ playing cards and turns them over one by one. With the first he says "one", with the second "two", and so on up to "thirteen". He wins if he turns over a card just as he names its value. Montmort asks what the dealer can expect to win, and he discussed the problem with Nicolas Bernoulli. In a simpler form there are only as many cards as numbers, each value once, and then it is the question of the hooks. Later Euler, Lambert and Laplace also wrote about it.

*Source: J. J. O'Connor and E. F. Robertson, "Montmort's Problème du Treize", MacTutor History of Mathematics.*
