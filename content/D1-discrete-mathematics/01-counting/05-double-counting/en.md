---
title: Count the Rows, Count the Columns
form: 2
quote: "I do not sleep at work. I only let some columns go past with my eyes shut."
by: "The tall clerk of the town hall"
---

Two clerks can hold the same sheet of paper for a long time if neither of them trusts the other to let go. These two had held theirs all the way from the market square. One was broad and one was tall. The broad one had the left edge, the tall one had the top edge, and between them, a little stretched, was the table of the tool baskets.

It was late in the afternoon of the Day of the Two Counts. The four baskets belonged to Brennisk, the bridge master. She had packed them herself and knew each of them by its weight. The table had a row for each basket and a column for each tool. A mark means that this tool lies in this basket. The town hall wants the number of marks. "Eleven," said the broad clerk. "Ten," said the tall one. That was all they had said since noon.

![Figure 1. The table of the baskets. Each mark says that a tool lies in a basket.](figs/01-en.svg)

"Good evening," said Professor Abel. "And which of you is right?"

## Down or across

Each of them, it turned out, had been trained in his own school. The broad clerk counted along the rows and wrote a number at the end of each row. Then he added his four numbers. The tall clerk counted down the columns, wrote a number below each column, and added his five. Both had done it like this for twenty years.

"Then perhaps both of you are right," said Oliver. "Rows are one thing and columns are another."

Alice shook her head. She put her finger on one mark, the pliers in basket $3$. This mark lies in a row, and only in that one. So the four rows are four groups with nothing in common, and together they hold all the marks. By the sum rule, the numbers of the rows add up to the number of marks. Then she put her finger on the same mark again. It also lies in a column, and only in that one. So by the same rule, the numbers of the columns add up to the number of marks. It is the same heap of marks both times.

So the two sums have to be equal, whatever table it is. To count the same things in two ways, and to know that the two numbers agree, is called **double counting**:

$$\text{sum of the rows}=\text{number of marks}=\text{sum of the columns}$$

The name is a little unlucky. If one thing is counted twice in the same count, that is a mistake. Here nobody makes this mistake. There are two whole counts, and each of them counts each mark once.

![Figure 2. The same marks, counted along the rows and down the columns. Both sums are 11.](figs/02-en.svg)

Eleven and ten are not equal. So at least one of the clerks had made a mistake, and Alice knew this without having counted a single mark herself.

## The clerk in column two

She asked them to do it once more, aloud. The broad clerk read out three, two, four, two, and had $11$. The tall clerk read out four, and his pencil went on to the second column, the one with the saws. There it stopped. They waited. His pencil slid slowly down the paper and off the edge, and then they heard him snore. He stood quite upright. It was his hour, said the broad clerk. He had one every day after lunch and another one before supper, and nobody at the town hall had liked to mention it.

After a while he opened his eyes. One, he said briskly, and went on with the third column.

::: {.verse}
**The Clerk in Column Two**

| The broad clerk counted row by row,
|     And wrote eleven, clean and neat.
| The tall clerk counted, grave and slow,
|     And fell asleep upon his feet.
|
| He woke, and where a saw had been,
|     He saw no saw, and wrote down "ten".
| The same eleven marks were seen
|     But one had not been counted then.
:::

| Who counts | His numbers | Sum |
|---|---|---:|
| The broad clerk, by rows | 3, 2, 4, 2 | 11 |
| The tall clerk, by columns | 4, 1, 3, 1, 1 | 10 |
| The tall clerk, awake | 4, 2, 3, 1, 1 | 11 |

There are two saws, one in basket $1$ and one in basket $3$, and he had slept through one of them. Now they both had $11$. They let go of the paper at the same moment, and it fell on the floor.

"So if the two numbers are equal, they are right," said Oliver. That would be nice. But suppose the broad clerk had missed a file in basket $1$ while the tall one missed his saw. Then there would be two mistakes, and both of them would have $10$.

![Figure 3. Two mistakes that hide each other. The broad clerk misses a file, the tall clerk misses a saw, and both have 10.](figs/03-en.svg)

If the numbers differ, that is a proof: there is a mistake somewhere. If they agree, it is only a good sign.

## The table that nobody has

So far, double counting was a good way to catch a clerk. Now it did something that no clerk can do.

Brennisk had ten workers for the repairs of the winter. She wanted to send them out in teams of four, a new team for each repair, so that the same four never go out together twice. And to be fair, each worker should be in exactly six teams. How many teams would that be? The baker wanted to know how many times to send bread.

Oliver took paper and began to make teams. He made some very nice ones. At the ninth team the first worker had had enough, the fourth had hardly begun, and Oliver tore the paper up.

Alice drew a table, too, but she left it empty. It has a row for each worker and a column for each team, and there will be a mark where a worker is in a team. She does not know where one single mark will stand. And yet she knows how many there will be. Each of the ten rows will have $6$ marks, so there are $10\cdot6=60$. Each column will have $4$ marks, because a team has four workers. The columns must add up to the same $60$:

$$4\cdot(\text{number of teams})=60$$

So there are $15$ teams.

![Figure 4. A table without marks. The rows add up to 60, so the columns do so too, and there must be 15 of them.](figs/04-en.svg)

Nobody had made a plan, and still the number of teams was fixed. Alice looked at it for a time without saying anything. Then she asked what happens if each worker is in five teams. The rows give $10\cdot5=50$ marks. Columns with $4$ marks each would have to make $50$, and $50$ cannot be divided by $4$. So there is no such plan. One need not try, neither today nor in a hundred years, and Oliver was told that he could stop looking for the pieces of his paper.

| Teams for each worker | Marks in the rows | Teams of four |
|---:|---:|---|
| 2 | 20 | 5 |
| 3 | 30 | impossible |
| 4 | 40 | 10 |
| 5 | 50 | impossible |
| 6 | 60 | 15 |

Careful: the table proves that a plan for $3$ or $5$ is impossible. That a division works does not yet prove that a plan exists. For that, one must show one. Here is a plan for $6$. Its first ten columns alone are a plan for $4$, and its last five columns are a plan for $2$.

![Figure 5. A plan with 15 teams. A blue box is a mark. Each row has 6 of them and each column has 4. The thick line stands after team 10.](figs/05-en.svg)

## All the nails in all the handfuls

If that was how it worked, there was something else, said the broad clerk, who had begun to enjoy himself. He turned to the page with the nails. It said $1024$ handfuls, and under that the town hall asked how many nails there are in all these handfuls together. The empty handful has none and the full one has ten. Must one now look into all of them?

Alice drew the small case with three nails and its $8$ handfuls. The rows are nails, the columns are handfuls. Down the columns, one has to add $0+1+1+1+2+2+2+3$. Along the rows it is easier. In how many handfuls is nail $1$? It is in, and the other two may answer as they like, so there are $2\cdot2=4$. For the nails $2$ and $3$ it is the same. That makes $3\cdot4=12$, and the columns give $12$ as well.

![Figure 6. Three nails and their eight handfuls. Each row has 4 marks, and the columns have from 0 to 3.](figs/06-en.svg)

With ten nails, each nail is in $2^9=512$ handfuls, because nine other nails are free to answer. So all the handfuls together have

$$10\cdot512=5120$$

nails. Shared out over $1024$ handfuls, that is $5$ for each: on average, a handful holds half of the box. There are $1024$ columns, and their sums go from $0$ to $10$. There are only ten rows, and all of them have the same sum. So in this table it is much easier to add up the rows.

## The road so far

![Figure 7. Make a table, count it both ways, and use the easier way to find out about the other.](figs/07-en.svg)

The clerks wrote $11$ into their form with one pencil. Alice wrote on the back of the sheet, across it, so that both could read it if they turned their heads:

::: {.verse}
**Down or Across**

| The marks stay put, and they don't mind
|     If rows or columns are your way.
| Two sums that differ? Look behind:
|     Somebody slept, the numbers say.
|
| And if you cannot count one side,
|     The other may be quickly done.
| Then take that sum and just divide.
|     It won't come out? Then there is none.
:::

It was getting dark, and Brennisk lit two of the seven lamps. There would be supper for everybody who had counted today. Nine people were coming, and as they came in they shook hands, some with this one and some with that one. "I have shaken hands with three people," said Alice later to Oliver. So had Oliver. Then all nine said the same: three. And the broad clerk put down his spoon, because something about those nine threes could not be right. What was it?

## The mathematical secret

> **Double counting.** Let $A$ and $B$ be finite sets, and let some of the pairs in $A\times B$ be marked. For $a$ in $A$ let $r(a)$ be the number of marked pairs that begin with $a$, so the number of marks in row $a$. For $b$ in $B$ let $c(b)$ be the number of marked pairs that end with $b$, so the number of marks in column $b$. Then the sum of all numbers $r(a)$ and the sum of all numbers $c(b)$ are equal. Both are the number of marked pairs.
>
> **Equal rows and equal columns.** If each $a$ has the same number $r$ of marked pairs and each $b$ has the same number $c$, then $|A|\cdot r=|B|\cdot c$.
>
> **All subsets together.** The sizes of all subsets of a set with $n$ elements, $n\ge1$, add up to $n\cdot2^{n-1}$.

How to read the signs: $r(a)$ is read "r of a". In the table of the clerks, $A$ is the set of the baskets and $B$ is the set of the tools, and $r(a)=2$ if $a$ is basket $2$. The proof is the sum rule, used twice. Each marked pair has exactly one first element, so the rows are disjoint and hold all marked pairs. It has exactly one second element, so the same is true for the columns. For the last rule, mark the pair of an element and a subset if the element lies in the subset. Each element lies in $2^{n-1}$ subsets, because the other $n-1$ elements answer freely.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Double counting | One sheet of paper, two clerks | Know that two sums are equal |
| Two sums that differ | The clerk who slept in column two | Prove that there is a mistake |
| Two sums that agree | A file and a saw, both missed | Remember that this proves less |
| $\lvert A\rvert\cdot r=\lvert B\rvert\cdot c$ | The table without marks | Find a number without a plan |
| No whole number | 50 marks for teams of four | Prove that something is impossible |

## Think about it

1. Write a table with the numbers $1$ to $6$ in the rows and also in the columns. Put a mark if the number of the row can be divided by the number of the column. How many marks are there? Which way is easier?
2. Each of $30$ children is in exactly two clubs, and each club has $12$ children. How many clubs are there? Can each child be in three such clubs?
3. A box has four nails. How many nails are there in all its handfuls together, and how many on average?

::: {.answers}
**Answers.** 1. By columns: $6$ numbers can be divided by $1$, $3$ by $2$, $2$ by $3$, and one each by $4$, $5$ and $6$. That is $6+3+2+1+1+1=14$. By rows it is $1+2+2+3+2+4=14$, and for this one must find the divisors of each number. 2. There are $30\cdot2=60$ marks, so there are $60/12=5$ clubs. With three clubs for each child there would be $90$ marks, and $90$ cannot be divided by $12$. So it is impossible. 3. Each nail is in $2^3=8$ handfuls, so there are $4\cdot8=32$ nails in $16$ handfuls. On average that is $2$.
:::

## History notes

**The merchant's two sums.** In a book printed in Venice in 1494, Luca Pacioli described how merchants keep their accounts. Each piece of business is written down twice in the ledger, once as a debit and once as a credit. At the end one adds up all debits on the left and all credits on the right. If one of the two sums is bigger, he writes, this shows a mistake, and you will have to look for it "with the industry and the intelligence God gave you". If they are equal, he concludes that the ledger was "very well kept". That goes a little too far, because two mistakes of the same size, one on each side, also leave the two sums equal.

*Source: "Ancient Double-Entry Bookkeeping", Pacioli's text of 1494 translated by J. B. Geijsbeek, 1914, Chapter 34.*
