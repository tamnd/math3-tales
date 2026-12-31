---
title: All Chances on One Hanger
form: 2
quote: "I have hung up everything I know. It is on the left, behind my scarf."
by: "The archivist, to a visitor who asked for the files"
---

The archive of the town had four thousand drawers and one free hook. The drawers held tables. In this town nobody says how many eggs a hen will lay. They say how sure they are of each number of eggs, and that makes a table, and a table needs a drawer. The last drawer had been filled in spring. Since then the archivist, a thin man with a key for each day of the week, had slept badly.

On Monday the town council sent one more table. It said how many umbrellas people forget in the archive in one day. The archivist looked along all four walls, and then at the hook beside the door. He took his coat off it and laid the coat over his arm.

"One hook," he said to Alice and Oliver, who had come in out of the fog. "One table. And nothing may get lost."

But a hook holds one thing, and a table is many. How does one hang a whole table on one hook?

![Figure 1. The archive on Monday morning. The cupboard on the right is locked, and we shall need it later.](figs/01-en.svg)

## Four tickets

The table was short. The archivist had counted umbrellas for ten years, and the council had turned his notes into chances. From now on these chances are our model, and we do not doubt them any more. Let $X$ be the number of umbrellas that stay behind in one day.

| Umbrellas on one day | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Chance | 0.2 | 0.4 | 0.1 | 0.3 |

Three umbrellas are more likely than two, and there is a reason for this. The three Drizzle sisters always come together, and they always forget together. In ten years there was never a day with more than three.

The archivist copied each chance onto a small paper ticket. Now he had four tickets and one hook.

![Figure 2. The table of the umbrellas as bars. Each bar is one ticket.](figs/02-en.svg)

## Oliver's short number

One hook, one thing, so Oliver looked for one number. He added the four tickets, $0.2+0.4+0.1+0.3=1$, wrote the result on a tag, and hung it up. It took him half a minute. He was so pleased that he emptied nineteen drawers and did the same with the tables for hens, trains and lost gloves. By noon there were twenty tags on one string.

The archivist walked along the string and asked which of them was the hens.

![Figure 3. Twenty tables became twenty tags. Four of them are shown here.](figs/03-en.svg)

Nobody could tell him. The chances of all possible values add up to $1$ in each table, as we saw in chapter 1. A plain sum mixes the tickets, and then it can give none of them back. We need a sum that keeps them apart.

## A peg for each number

On the archivist's arm the coat was still on its hanger, and this hanger was a special one. Its bar had small pegs, for a scarf, a hat and a bag, so that these did not slip into a heap. Alice took it and wrote numbers under the pegs, from $0$ on. The ticket for no umbrella went on peg $0$, the ticket for one umbrella on peg $1$, and so on.

How can a sum know about pegs? Each ticket gets a factor before we add, and each peg has a factor of its own. Take a letter $s$ for a number that we may choose freely. Peg $k$ gets the factor $s^k$. So peg $0$ has $s^0=1$, peg $1$ has $s$, peg $2$ has $s^2$ and peg $3$ has $s^3$:

$$G(s)=0.2+0.4\,s+0.1\,s^2+0.3\,s^3$$

Do not ask what $s$ is in the archive. It is no umbrella and no day. Its only work is to keep the tickets apart.

![Figure 4. The hanger of the umbrellas. The number of the peg is the exponent.](figs/04-en.svg)

Does it work? Alice chose $s=0.1$ and calculated:

$$0.2+0.04+0.001+0.0003=0.2413$$

Oliver read the digits aloud: two, four, one, three. These were the four tickets, in the right order. One number on one hook held the whole table.

![Figure 5. At s = 0.1 each peg writes into its own decimal place.](figs/05-en.svg)

The digits are so tidy only because each chance in this table has one digit after the point. With a chance such as $0.25$ they would run into each other. But there is a way that works for each table. Put $s=0$. Then each peg except peg $0$ has the factor $0$, and what is left is the first ticket, $0.2$. Take this ticket off, and divide the rest by $s$:

$$\frac{G(s)-0.2}{s}=0.4+0.1\,s+0.3\,s^2$$

Now every ticket has moved one peg down. Put $s=0$ on the right side, and we read $0.4$. Go on, and we read $0.1$ and $0.3$. So the function gives back every ticket. If two tables have the same function, they are the same table.

Four numbers in a row on a tag would hold the table too. But one cannot do much with a row of tickets. One can multiply functions and take their slopes. Below, a slope will give us the mean, and tomorrow we shall multiply two hangers.

The name of this function is long and exact. It is the **probability generating function** of $X$, and we write $G_X(s)$, or $G(s)$ if there is only one table in the room. There is a second way to read it. On a day with $k$ umbrellas, take the number $s^k$. Its mean is each value times its chance, all added up (chapter 4), and this is our sum. So $G_X(s)$ is the mean of $s^X$.

::: {.verse}
**Three Sisters**

| The sisters Drizzle, one, two, three,
| Came in to read, stayed on for tea,
| And stood their three umbrellas there,
| All in one stand, beside the stair.
|
| The fog went home. The sky was blue.
| The sisters Drizzle went home too.
| And three umbrellas, black and tall,
| Still drip in silence in the hall.
:::

## The right end of the curve

A function has a graph. Between $s=0$ and $s=1$ the graph of the umbrellas climbs from $0.2$ to $1$. It never goes down there, because no ticket is negative.

At $s=1$ each peg has the factor $1$, so $G(1)$ is Oliver's plain sum. He had looked at the one place where all hangers have the same height.

But they do not arrive there with the same slope. The derivative of $s^k$ is $k\,s^{k-1}$: the exponent $k$, the number of the peg, comes down and becomes a factor of the ticket. So

$$G'(s)=1\cdot0.4+2\cdot0.1\,s+3\cdot0.3\,s^2$$

At $s=1$ this is $0.4+0.2+0.9=1.5$. Compare it with the mean of chapter 4, where each value is multiplied by its chance: $0\cdot0.2+1\cdot0.4+2\cdot0.1+3\cdot0.3=1.5$. These are the same products. The slope at $1$ is the mean: one and a half umbrellas on an average day.

![Figure 6. The curve of the umbrellas. The orange line touches it at the right end, and its slope is the mean.](figs/06-en.svg)

Take the derivative once more. Now two factors come down from $s^k$, first $k$ and then $k-1$:

$$G''(1)=2\cdot1\cdot0.1+3\cdot2\cdot0.3=2$$

On a day with $k$ umbrellas the number $X(X-1)$ is $k(k-1)$, and each such number stands here with its chance. So this is the mean of $X(X-1)$, that is, the mean of $X^2$ minus the mean of $X$. So the mean of $X^2$ is $2+1.5=3.5$. The variance, which measures the spread, is the mean of the square minus the square of the mean (chapter 4): $3.5-1.5^2=1.25$.

| What we take | Where | Result | What it says |
|---|---|---:|---|
| The height | $s=0$ | 0.2 | The chance of no umbrella |
| The height | $s=1$ | 1 | All chances together |
| The slope | $s=1$ | 1.5 | The mean |
| The slope of the slope | $s=1$ | 2 | The mean of $X(X-1)$ |

## A table without an end

In the corner stood the locked cupboard. It has two dice inside its door, where nobody can see them. A pull at the handle shakes them, and a dial shows their sum. The door opens only if the sum is $7$. The archivist keeps papers in it that nobody should read while they are angry, and he finds that the handle gives people time to calm down.

How much time? Each pull opens the door with the chance $\frac16$, and no pull knows about the others. (In tale 9.2 we shall calculate this $\frac16$. Today we take it from the archivist.) To need exactly $k$ pulls, one must fail $k-1$ times and then succeed. So the ticket on peg $k$ is $\left(\frac56\right)^{k-1}\cdot\frac16$, for $k=1$, $2$, $3$ and so on without an end. This table would fill all the drawers and the street outside.

On the hanger, each term is the term before it times $\frac56 s$. Such a sum is a geometric series, and there is a short way to add it. Multiply the whole sum $G$ by the factor $\frac56 s$. Each term becomes the next one, and only the first term is missing: $\frac56 s\cdot G=G-\frac16 s$. So $G$ is the first term divided by one minus the factor. Then multiply top and bottom by $6$:

$$G(s)=\frac{\frac16 s}{1-\frac56 s}=\frac{s}{6-5s}$$

The endless table fitted on a luggage tag. And the tag still worked. At $s=1$ it is $\frac11=1$. For the slope we use the rule for a fraction: slope of the top times the bottom, minus the top times slope of the bottom, all divided by the square of the bottom. The top has the slope $1$ and the bottom $-5$, so we get $\frac{(6-5s)+5s}{(6-5s)^2}=\frac{6}{(6-5s)^2}$. At $s=1$ this is $6$. On average one needs six pulls.

![Figure 7. The curve of the cupboard for s from 0 to 1.1. It climbs to 1 with the slope 6, and then it is too high for the page. The series ends at s = 1.2.](figs/07-en.svg)

The series has a sum only while the factor $\frac56 s$ is smaller than $1$, so $s$ must stay below $1.2$. Between $0$ and $1$ such a thing cannot happen, whatever the table is. There each term is at most as large as its ticket, and all tickets together make $1$.

Each peg has a whole number, $0$, $1$, $2$ and so on. That is the price. An account that can fall to $-1$, or a time of $2.5$ minutes, finds no peg here. Tale 9.4 will build another hanger for them.

## The road so far

![Figure 8. From the table to one function, and what one can read from it.](figs/08-en.svg)

By the evening thirty hangers hung in a row on the curtain rail, and thirty drawers were empty. The archivist folded his coat into one of them. That night he slept well.

::: {.verse}
**The Hook**

| I am a hook. I held one coat.
| And now I hold what someone wrote:
| How sure is none, how sure is three,
| And all of it hangs well on me.
| At nought you read the ticket "none".
| At one the tickets add to one.
| The coat sleeps in a drawer tonight.
| I miss it, but the load is light.
:::

Alice was still looking at the cupboard. Behind its door there were two dice, and each die has a hanger. The dial shows their sum. Does the sum need a new hanger that somebody must fill ticket by ticket, or can one make it from the two?

## The mathematical secret

> Let $X$ be a random variable whose values are whole numbers $0,1,2,\dots$, and let $p_k=\mathbb P(X=k)$.
>
> **Probability generating function:** $G_X(s)=\displaystyle\sum_{k\ge0}p_k\,s^k=\mathbb E\big[s^X\big]$. The sum exists for each $s$ with $|s|\le1$.
>
> **It holds the table:** $p_0=G_X(0)$, and $p_k=\dfrac{G_X^{(k)}(0)}{k!}$. Two variables of this kind with the same function near $0$ have the same law.
>
> **At $s=1$:** $G_X(1)=1$ and $G_X'(1)=\mathbb E[X]$. If the mean of $X^2$ is finite, then
>
> $$\operatorname{Var}(X)=G_X''(1)+G_X'(1)-G_X'(1)^2.$$

How to read the signs: $|s|$ is $s$ without its sign, so $|s|\le1$ means that $s$ lies between $-1$ and $1$, both ends included. The law of $X$ is its table of values and chances. $\mathbb P$ is "the chance that" and $\mathbb E$ is "the mean of". The sign $\sum$ with $k\ge0$ says "add for $k=0$, $1$, $2$ and so on". We read $s^0$ as $1$, also at $s=0$. $G^{(k)}$ is the derivative taken $k$ times, and $k!$ is $1\cdot2\cdots k$. If the function does not exist to the right of $1$, the slope at $1$ is the limit of the slopes from the left. For some endless tables this limit is infinite, and then the mean is infinite too.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Generating function | A hanger with one peg for each number | Hold a whole table in one function |
| The letter $s$ | The factor that keeps the tickets apart | Add without mixing |
| Value at $0$ | The ticket on the first peg | Take the tickets off, one by one |
| Slope at $1$ | The orange line at the right end | Find the mean |
| Slope of the slope at $1$ | Two factors come down | Find the variance |
| Short form | An endless table on a luggage tag | Calculate with a table that has no last row |

## Think about it

1. A hanger is $\frac18(1+3s+3s^2+s^3)$. Read the table from it. Which game with coins has this table?
2. On another day the chances are $0.5$ for one umbrella and $0.5$ for two. This table has the same mean as ours. Does it have the same function?
3. Oliver writes $G(s)=\frac12(2+s-s^2)$ and says that it is a hanger, because $G(1)=1$. Is he right?

::: {.answers}
**Answers.** 1. The chances of $0$, $1$, $2$ and $3$ are $\frac18$, $\frac38$, $\frac38$ and $\frac18$. This is the number of heads when one throws three fair coins. 2. No. The function is $0.5\,s+0.5\,s^2$. At $s=0$ it is $0$, and ours is $0.2$. Both curves have the slope $1.5$ at $s=1$, but they are different curves. 3. No. Take the tickets off: they are $1$, $\frac12$ and $-\frac12$. Their sum is $1$, but no chance can be negative.
:::

## History notes

**A dedication that did not stay.** In 1812 Pierre-Simon Laplace published his large book on probability, *Théorie analytique des probabilités*. Its first part is about generating functions, *fonctions génératrices* in French. The first edition was dedicated to Napoleon the Great. After Napoleon had fallen, the later editions left the dedication out. The part on generating functions stayed. An addition from 1825, which came out when Laplace was 76 years old, goes back to them once more. He presented it to the Institute in Paris together with his son.

*Source: J. J. O'Connor and E. F. Robertson, "Pierre-Simon Laplace", MacTutor History of Mathematics, University of St Andrews.*
