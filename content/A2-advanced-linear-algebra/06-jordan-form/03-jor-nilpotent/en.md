---
title: Down the Stair
form: 2
quote: "Set received. Four steps, as ordered. We stood in front of it and waited. Please send something that falls."
by: "The Edmund of the seaside shop, by postcard"
---

In Edmund's catalogue five sets of stairs were for sale, and under each picture stood the same sentence: "Four steps, beech, weighs four pounds, weighed twice." This is an honest description. It has only one fault, and one notices it when the first order comes in. The shop by the sea had written: "Please send the set with four steps that weighs four pounds." Edmund sent one of them. A week later he had the set back and a rather cool postcard with it.

The other Edmunds cannot see the pictures, because the printer always leaves them out to save ink. They order by the words. What must stand in the catalogue, so that a set can be ordered by what it does?

## What a stair does

One of these stairs is a machine. On each step lies a number, and at each beat every number falls down one step. The lowest one falls off the stair, and it is gone. The top step stays empty, because nothing comes after. If one reads the steps from below, a stair with four steps makes this of a push:

$$(a,b,c,d)\ \mapsto\ (b,c,d,0)$$

![Figure 1. The stair with four steps and the push (2, 5, 1, 3). At each beat every number falls down one step.](figs/01-en.svg)

After the fourth beat nothing is left, whatever lay on the stair at the start. A machine $N$ with this property is called **nilpotent**: there is a whole number $k$ such that $N^k=0$. It means that after $k$ beats *every* push has become $0$. The word is made of Latin *nil*, nothing, and *potens*, able: one of its powers is nothing.

We know such machines already. In tale 6.1 one took the stretching away, and what was left let an arrow fall onto the shelf and then into nothing. That is why this whole tale is about falling only. Once we know all about falling, tale 6.4 puts the stretching back.

## Four steps, five sets

Oliver found the postcard unfair. Four steps are four steps, he thought, and it cannot matter how the carpenter joins them. So he unpacked all five sets.

![Figure 2. The five sets of the catalogue. Each has four steps in all.](figs/02-en.svg)

There is one long stair, and there is a set of a stair with three steps and a single step. There are two stairs with two steps each. There is one stair with two steps beside two single ones, and there are four single steps. The last was the set that had gone to the sea. In a single step a number has nowhere to fall but out. After one beat all is over, and the people there had been standing in front of it for a week.

Are these all? Whoever cuts four steps into stairs begins with the longest one. If it has $4$ steps, nothing is left. If it has $3$, one single step is left. If it has $2$, two steps are left, as one stair or as two single steps. If it has $1$, all steps are single. So there are five sets. With five steps there would be seven sets. The order in which the stairs stand beside each other does not matter.

Alice laid a coin on each step and let the sets run side by side. After each beat they counted the coins.

| Set | Start | 1 beat | 2 beats | 3 beats | 4 beats |
|---|---:|---:|---:|---:|---:|
| 4 | 4 | 3 | 2 | 1 | 0 |
| 3 and 1 | 4 | 2 | 1 | 0 | 0 |
| 2 and 2 | 4 | 2 | 0 | 0 | 0 |
| 2, 1 and 1 | 4 | 1 | 0 | 0 | 0 |
| 1, 1, 1 and 1 | 4 | 0 | 0 | 0 | 0 |

No two lines are equal. So that is what must stand in the catalogue! After one beat one would still confuse the second set with the third, since both have $2$ coins left. Only the second beat separates them.

A coin stands for a number that one can choose freely. If $2$ coins are left, the outcome still holds two free numbers. In the language of A1 this is the rank of the plate: the dimension of all that can come out. So the list in the table is the list of the ranks of $I,N,N^2,N^3,N^4$, and the ranks can be counted on the plate alone, without a look at the stairs. We shall do it below with a plate of two rows, and in tale 6.5 with larger ones.

::: {.verse}
**From the Catalogue**

| Number One is long and steep:
| Four beats, and it falls asleep.
| Number Two has three and one:
| At the third beat it is done.
|
| Three has two of equal height:
| Two beats, and they're out of sight.
| Four has one like these, and two
| Single steps that drop right through.
|
| Five is flat: one beat, no more.
| On the scale all five weigh four.
| Let them fall and keep the score:
| That is what the list is for.
:::

## Counting by rows

The printer will not print stairs, but he has a full box of dots. Alice made a column of dots for each stair and turned it upside down, with the lowest step at the top, so that the columns hang like icicles. Then the steps that fall out first stand in the first row, and one can count the rows from the top, as one reads. This is the **dot diagram**. At each beat the top row disappears.

![Figure 3. The five sets as dots. Each column is a stair, and its lowest step is at the top. The rings are the row that disappears at the first beat.](figs/03-en.svg)

Now look at the rows instead of the columns. In the first row there is one dot for each stair. In the second row there is one for each stair that has at least two steps, and in the third one for each that has at least three.

| Set | Row 1 | Row 2 | Row 3 | Row 4 |
|---|---:|---:|---:|---:|
| 4 | 1 | 1 | 1 | 1 |
| 3 and 1 | 2 | 1 | 1 | 0 |
| 2 and 2 | 2 | 2 | 0 | 0 |
| 2, 1 and 1 | 3 | 1 | 0 | 0 |
| 1, 1, 1 and 1 | 4 | 0 | 0 | 0 |

And these are the losses in the table of the coins. For the set 3 and 1 there were $4,2,1,0$ coins, so the losses are $2,1,1$, and the rows are $2,1,1$ too.

From this one reads two things right away. How many stairs has the set? As many as coins fall out at the first beat, that is, as many as there are dimensions that $N$ sends to $0$. This is the dimension of the kernel. And how long is the longest stair? As long as the time until all is quiet: it is the smallest $k$ with $N^k=0$.

## A stair that does not look like one

"One sees at once whether a plate can fall," said Oliver. "It must be nearly all zeros."

If the numbers on the dials are the steps themselves, he is right. The set with two steps has the plate $\begin{pmatrix}0&1\\0&0\end{pmatrix}$, and the ones stand just above the main diagonal. But Professor Abel, who teaches Alice and Oliver and had been looking for his glasses among the stairs, wrote another plate on the wrapping paper and went on looking.

$$N=\begin{pmatrix}1&-1\\1&-1\end{pmatrix},\qquad N\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}x-y\\x-y\end{pmatrix}$$

There is not one $0$ in it. But what comes out always has two equal numbers. If one puts that in again, the difference is $0$, and all is gone. So $N^2=0$. Where are the steps? Alice pushed $(1,0)$. It became $(1,1)$, and then $(0,0)$. So the upper step is the arrow $(1,0)$ and the lower one the arrow $(1,1)$. The ranks say the same. At the start there are $2$ free numbers. After one beat only the multiples of $(1,1)$ can come out, and that is $1$ free number. After two there is none. The list $2,1,0$ belongs to one stair with two steps.

![Figure 4. Left: the two arrows on paper. Right: the same two arrows as steps. The upper step is the one that falls first, and on the paper it need not lie higher.](figs/04-en.svg)

A step is therefore a vector, and not necessarily a dial. If one starts with a vector $u$ and lets it fall until just before the end, the vectors that one meets,

$$N^{k-1}u,\ \ldots,\ N^2u,\ Nu,\ u\qquad\text{with }N^{k-1}u\neq0\text{ and }N^ku=0,$$

form a **chain**, the handbook says a Jordan chain. This is our stair with $k$ steps, written from the lowest step to the top one. The lowest step $N^{k-1}u$ is an eigenvector for the number $0$.

## Do the steps need so much room?

The carpenter had a suggestion for saving wood. Perhaps one of the steps is only a mixture of the others (the handbook says a linear combination), and one could leave it out? Take a stair with the three steps $N^2u$, $Nu$, $u$, and suppose that a mixture of them gave nothing:

$$a\,N^2u+b\,Nu+c\,u=0.$$

Alice let two beats pass. The first two terms had then fallen out, since $N^3u=0$, and only $c\,N^2u=0$ was left. The lowest step $N^2u$ is not $0$, so $c=0$. Then the top step is out of the mixture. Now one beat is enough, and in the same way it says $b=0$. And then $a=0$.

![Figure 5. A mixture on three steps. After two beats only the number c of the top step is still on the stair, and there it can be read.](figs/05-en.svg)

So nothing can be saved. The steps of a chain are linearly independent, however long it is: one always waits until only the top step is still there, and then it has to show its number. It follows that a stair with $k$ steps needs a space with at least $k$ dimensions. In a space with $n$ dimensions each nilpotent machine is silent after $n$ beats at the latest.

This is true for spaces with finite dimension. There is a stair without a top step, and one meets it in school. The derivative of a recipe (a polynomial) lets it fall by one degree at each beat:

$$t^3\ \to\ 3t^2\ \to\ 6t\ \to\ 6\ \to\ 0$$

![Figure 6. The derivative on the recipes up to degree 3. It is one stair with four steps, and the factors 3, 6, 6 only change the size of the steps.](figs/06-en.svg)

On the recipes up to degree $3$ the derivative $D$ is nilpotent, with $D^4=0$. The recipes with all degrees are another matter. There, too, each single recipe falls to $0$ some day, but a recipe of degree $100$ needs $101$ beats, and no number of beats is enough for all. So on that space $D$ is not nilpotent.

In the evening the new catalogue was ready. It had five lines of numbers and no pictures, and the printer said that it was the best thing that Edmund had ever written. The shop by the sea ordered "4, 2, 1, 0". The right set arrived, though it took the post three weeks.

## The road so far

![Figure 7. The road so far.](figs/07-en.svg)

Behind Edmund's counter stood a flat box, just come in. In it lay a plate, a bag of screws, and a leaflet in eleven languages: "Build your own stair". Oliver had already begun, from the ground, as one builds everything. Does each nilpotent machine come apart into such stairs, and with which step do you begin?

## The mathematical secret

> **Nilpotent.** A linear $N:V\to V$ is nilpotent if $N^k=0$ for some $k\geq1$. If $\dim V=n$, then $N^n=0$.
>
> **Chain.** If $N^{k-1}u\neq0$ and $N^ku=0$, the vectors $N^{k-1}u,\ldots,Nu,u$ are a chain of length $k$. They are linearly independent.
>
> **Dot diagram.** If $V$ has a basis that is made of chains, draw a column of dots for each chain. Row $k$ has as many dots as there are chains of length at least $k$, and this number is $\operatorname{rank}N^{k-1}-\operatorname{rank}N^k$.
>
> **Two numbers at once.** The number of chains is $\dim\ker N$. The length of the longest chain is the smallest $k$ with $N^k=0$.

$N^k$ means $k$ beats, and $N^0=I$ means no beat at all. $\operatorname{rank}$ is the dimension of all that can come out, $\ker N$ is all that goes to $0$ at the first beat. The rule for $N^n=0$ and the chains holds over any field.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Nilpotent | A machine that becomes silent, whatever one puts in | It is what is left in a room when the stretching is gone |
| Chain | A stair: each beat takes the vector one step down | It gives a basis in which one sees the machine at work |
| Independent steps | Wait until only the top step is there | A stair with $k$ steps needs $k$ dimensions |
| Dot diagram | Icicles that lose their top row at each beat | It turns lengths into losses, and losses can be counted |

## Think about it

1. A set has five steps, and what is left after each beat is $5,3,1,0$. Which stairs does it have?
2. The plate has the rows $0\ 2\ 1$, $0\ 0\ 3$ and $0\ 0\ 0$. Show that it is nilpotent. Is it one stair or several?
3. Can a nilpotent machine that is not the zero plate have an eigenvector for a number other than $0$?

::: {.answers}
**Answers.**

1. The losses are $2,2,1$. So there are two stairs, both have at least two steps, and one has at least three. The set is 3 and 2.
2. $(x,y,z)$ becomes $(2y+z,\ 3z,\ 0)$, then $(6z,\ 0,\ 0)$, then $(0,0,0)$. So $N^3=0$ and $N^2\neq0$. The longest stair has three steps, and that is all there is in three dimensions. It is one stair.
3. No. If $Nv=\lambda v$ with $v\neq0$, then after $k$ beats one has $\lambda^kv$. For some $k$ this must be $0$, and since $v\neq0$, it follows that $\lambda=0$.
:::

## History notes

**A word from a private print.** In 1870 the American mathematician Benjamin Peirce read a memoir on "Linear Associative Algebra" to the National Academy of Sciences in Washington. The Academy could not afford to print it, so a lady with a fine hand wrote it out on lithograph stones, twelve pages at a time, for a hundred copies. In it stands the sentence: "When an expression raised to the square or any higher power vanishes, it may be called nilpotent." The same sentence goes on to name an expression "idempotent" when such a power gives the expression itself. In 1881, after his death, his son Charles reprinted the memoir in the American Journal of Mathematics. The first four sets in Edmund's catalogue are nilpotent and not idempotent. The fifth has the zero plate, and that is both.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)" and the biography "Benjamin Peirce", MacTutor, University of St Andrews.*
