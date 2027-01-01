---
title: Never Twice at One Table
form: 2
quote: "My story is about a goose. It is a good story, and you have heard it."
by: "Member number four, at every supper"
---

Every bill in the Contest Arcade is added twice, once across and once downwards. The cashier does it herself, in a wooden office at the dry end of the pier, with one pencil for the way across and another one for the way down. No paper leaves her desk before both pencils have arrived at the same number.

The bill of this evening had four rows for four hungry people and four columns for what the kitchen had. For each thing that somebody had eaten there was one stroke.

![Figure 1. A bill made of strokes. The sums on the right belong to the people, the sums at the bottom to the dishes. Both ways lead to ten.](figs/01-en.svg)

Across, the baker had three strokes, the diver two, the aunt four and the nephew one. That makes ten. Downwards, the soup had two, the fish three, the cake two and the tea three, and that makes ten too. Oliver wanted to know how she could be so sure of it beforehand.

Each stroke stands in exactly one row and in exactly one column. So the way across counts it once, and the way down counts it once. Both sums are simply the number of strokes. This is called **double counting**: one counts the same strokes in two ways, and the two results must be equal. So if somebody describes a supper for which the way across must give one number and the way down another, there is no such supper.

## The society with ten stories

Under the bills lay a letter from the Society of One Story. It has ten members. Each of them knows exactly one story and tells it at every supper. Nobody wants to miss a story, and nobody wants to hear one twice. So the society asked for a seating plan with these rules:

- At each table sit exactly four of the ten members, and they stay together until the last of their four stories is told.
- There may be as many tables as one likes, on as many evenings as one likes.
- Each two members sit together at exactly one table of the whole plan.

Who sits where? Ten slips of paper with the numbers $1$ to $10$ are enough to try it. Take a little time for it before you read on. The cashier had taken the whole afternoon.

## Three people too late

Her best plan had five tables. Alice drew it as a star, and then it was easy to check. Each of the five straight lines is a table, and each crossing of two lines is a guest.

![Figure 2. The best plan of the afternoon. A line is a table, and the four guests on it sit together. Guest 1 sits at two tables. He and the three whom he still has to meet have another colour.](figs/02-en.svg)

Two lines cross only once. So two guests never lie together on a second line, and nobody hears a story twice. But there are not enough lines. Guest $1$ has met $2$, $3$ and $4$ at one table and $5$, $6$ and $7$ at the other. He still has to meet $8$, $9$ and $10$. These three would fill up his next table, and there the plan breaks. Guests $8$ and $9$ have met already, and so have $8$ and $10$, and also $9$ and $10$. Every guest of the star has this trouble.

The cashier had begun anew, with other tables, and each time it broke in some other corner. Nineteen plans lay in the basket, and the twentieth might still be the good one. Whoever wants to say "it cannot be done" needs a reason that fits every plan, also the plans that nobody has tried.

## A sheet for every plan

Alice put the star on a sheet of the kind that the cashier uses. There is a row for each table and a column for each guest. A stroke now says: this guest sits at this table.

![Figure 3. The star as a sheet. The strokes say who sits where. The sums across are the seats of a table, and the sums at the bottom are the tables of a guest.](figs/03-en.svg)

Here both ways give $20$. Now let us forget the star and think of a plan that the society would accept, whatever it may look like. What would its sheet say?

Each guest has nine others to meet. At each of his tables he meets three of them, always new ones. So he needs exactly three tables, and each of the ten columns has three strokes. Downwards this makes $10\cdot3=30$ strokes. But each row has four strokes, and $30$ cannot be cut into fours. There are strokes for seven tables, and two strokes are left over. So there is no such plan. This holds for every plan at once, because we have used only the wishes of the society, and no table of our own.

One can see the same thing in pairs. Ten guests make $45$ pairs: each of the ten has nine others, which gives $90$, and in this way each pair is counted from both of its ends. A table of four uses up six pairs, whoever sits there.

| Tables in the plan | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|
| Pairs that have met, if none meets twice | 30 | 36 | 42 | 48 |
| Pairs that must meet | 45 | 45 | 45 | 45 |

Seven tables are not enough, and with eight somebody must hear about the goose again.

![Figure 4. One table of four has six pairs. If no pair meets twice, seven tables use 42 of the 45 pairs, and three pairs have not met.](figs/04-en.svg)

This is a second sheet. Its rows are again the tables, but its columns are the $45$ pairs, and a stroke says: this pair sits at this table. Across there are six strokes in each row, and downwards there is one in each column. So the first thing to ask about any sheet is what a stroke means.

::: {.verse}
**The Goose**

| I have one story, and it's good,
|     It is about a goose.
| I tell it once, as people should,
|     And then it's of no use.
|
| So seat me where they have not heard
|     How she flew out to sea,
| For those who know it word for word
|     Will tell it back to me.
:::

## Seven guests round a plate

The cashier wrote to the society, and the society wrote back that three members had fallen out with the goose and would stay at home. That left seven. Tables of three were wanted now.

The sums first. Each guest has six others and meets two at each table, so he needs three tables. That makes $7\cdot3=21$ strokes. With three in each row there are seven tables. All numbers are whole. That does not give us the plan, and somebody still has to say who sits where.

Oliver took a plate and wrote the numbers $0$ to $6$ round its rim, in equal steps. Then he cut a triangle out of paper, with its corners at $0$, $1$ and $3$. This was the first table. He turned the triangle on by one place and had the second one, $1$, $2$ and $4$. After seven turns it was back at the start.

![Figure 5. The paper triangle on the plate. Each turn by one place gives the next table. The small numbers on the sides say how many steps two corners are apart, on the shorter way round.](figs/05-en.svg)

Why does each pair meet exactly once? On the shorter way round the rim, two guests are $1$, $2$ or $3$ steps apart. From $0$ to $1$ it is one step, from $1$ to $3$ two, and from $3$ to $0$ three. So the triangle has one side of each length. For each length there are seven pairs round the plate. In seven turns the side of this length lies on each of them once. Now take any pair. It has one of the three lengths, so it gets exactly one table.

![Figure 6. The sheet of the seven tables. Each row is the row above, moved on by one place. There are three strokes in each row and in each column.](figs/06-en.svg)

In the same way thirteen guests can sit at tables of four, with corners at $0$, $1$, $3$ and $9$ on a rim with thirteen places. Between these corners there are $1$, $3$, $4$, $2$, $5$ and $6$ steps, so each distance from $1$ to $6$ comes once.

## Sixteen guests, and all sums are right

The cashier was fond of her two pencils by now. When another society wrote, with sixteen members and tables of six, she counted first.

Each guest has fifteen others and meets five at a table, so he needs three tables. That makes $16\cdot3=48$ strokes, and with six in each row there are eight tables. The pairs agree as well. There are $\frac{16\cdot15}2=120$ of them, a table uses $15$, and $\frac{120}{15}=8$. Nothing is left over anywhere. She ordered eight large tablecloths.

They are still in their paper, for no such plan exists. Suppose that there is one. Look at one of its tables. Six people sit there, and ten do not. Take one of the ten and call him the latecomer. He must meet each of the six somewhere else. Can he meet two of them at one table? Then these two sit together there, and they have sat together at the first table already. That would be twice. So he meets the six at six different tables. But he has only three tables.

![Figure 7. The latecomer must meet the six people of the first table at six different tables. His column has only three strokes.](figs/07-en.svg)

| Guests, seats at a table | Tables for each guest | Strokes | Tables | Is there a plan? |
|---|---:|---:|---:|---|
| 10, four | 3 | 30 | 7.5 | no, the strokes do not fit |
| 7, three | 3 | 21 | 7 | yes, the triangle |
| 13, four | 4 | 52 | 13 | yes, four corners on a rim |
| 16, six | 3 | 48 | 8 | no, because of the latecomer |

So the sums work in one direction only. If they do not come out whole, there is no plan. If they come out whole, this one obstacle is gone, and there may be others. One says that whole numbers are **necessary** and not **sufficient**.

How does one recognize a puzzle for two pencils? There are two sorts of things in it, here guests and tables, and something that joins them, here "sits at". Then one can draw a sheet, say what a stroke is, and add it in both directions.

## The road so far

![Figure 8. From the strokes of a bill to a plan that cannot exist.](figs/08-en.svg)

The cashier pinned the nineteen plans to the wall. Beside each she wrote where it had broken, and below them all she wrote $\frac{30}4$. Then she wrote a rule for her pencils on the back of the letter.

::: {.verse}
**Two Pencils**

| Across the sheet, and write the sum,
|     Then down, and write that too.
| The pencils to one number come,
|     Whatever guests may do.
|
| If they can never be the same,
|     Then no such plan can be.
| If they agree, you still must name
|     Who sits with whom at tea.
:::

In the next heap lay no bills but the mark sheets of five judges. Nobody wanted to know whether a plan existed. The question was whether two of the judges must be of one mind, and how often. Can one add up strokes if nobody knows yet where they will stand?

## The mathematical secret

> **Double counting.** Make a table with a row for each thing of one sort and a column for each thing of another sort, and put a stroke where the two belong together. The sum of the strokes in all rows equals the sum of the strokes in all columns, because both are the number of strokes.
>
> **Plans in which all pairs meet equally often.** Let there be $n$ points and $m$ sets with $k\ge2$ points each. Let each point lie in $r$ sets, and each two points together in $\lambda$ sets. Then
>
> $$nr=mk,\qquad \lambda(n-1)=r(k-1),\qquad \lambda\binom n2=m\binom k2.$$
>
> These equations are necessary for such a plan. They are not sufficient: for $n=16$, $k=6$, $r=3$, $m=8$ and $\lambda=1$ all three hold, and there is no plan.

In the story the points are the guests and the sets are the tables, $\lambda$ is $1$, and $r$ is the number of tables of one guest. The sign $\binom n2$ is the number of pairs among $n$ things, $\frac{n(n-1)}2$. The first equation adds the strokes of the guests. The second one counts whom a single guest meets, from his own side and from the side of his tables. The third one adds the strokes of the pairs. The table with the strokes is called the **incidence matrix**, if one writes $1$ for a stroke and $0$ for an empty cell.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Count the strokes in two ways | A bill with two pencils | Get two sums that must be equal |
| Say what a stroke is | "This guest sits at this table" | Keep the two sums about the same thing |
| The sums cannot agree | 30 strokes in rows of four | Exclude all plans at once |
| The sums agree | Eight tablecloths in their paper | Know that the plan is still to be found |
| The latecomer | Six people, three tables | Find a second obstacle |
| A plan that turns | A paper triangle on a plate | Build a plan and check it with three lengths |

## Think about it

1. Nine guests want tables of three, and each two are to meet exactly once. What do the sums say? Write the guests into a square of three by three and find the tables.
2. Turn a triangle with the corners $0$, $1$ and $2$ round the plate with seven places. Do the sums notice the fault? Who meets too often, and who never?
3. Could the latecomer also spoil the plan for seven guests at tables of three?

::: {.answers}
**Answers.** 1. Each guest has eight others and needs four tables. That makes $36$ strokes and twelve tables. Three tables are the rows of the square and three are its columns. The other six are slanted: take one guest from each row, and from row to row go one column to the right, or one to the left. Whoever leaves the square on one side comes in again on the other. 2. No. There are again seven rows and seven columns with three strokes. But the sides of this triangle have the lengths $1$, $1$ and $2$. Neighbours meet twice, and guests who are three steps apart never meet. 3. No. A table has three people. The latecomer needs three different tables for them, and he has three.
:::

## History notes

**Fifteen ladies go for a walk.** In the Lady's and Gentleman's Diary of 1850 Thomas Kirkman, a vicar in Lancashire, set this problem: fifteen young ladies of a school walk out three abreast for seven days in succession, and no two shall walk abreast more than once. Cayley was the first to publish a solution, and Kirkman's own followed. He had answered an older question of the same Diary in 1846, in his first paper, and it showed that certain systems of triples exist. Steiner asked for them some years later, and today they are called Steiner systems.

*Source: J. J. O'Connor and E. F. Robertson, [Thomas Penyngton Kirkman](https://mathshistory.st-andrews.ac.uk/Biographies/Kirkman/), MacTutor History of Mathematics.*

**Thirty-six officers.** Euler asked for a square of six rows and six columns with thirty-six officers from six regiments. Each regiment sends six officers of six different ranks, and no row and no column may have a rank or a regiment twice. Here too the counts raise no objection: each rank and each regiment has one officer for each row. Gaston Tarry showed in two papers of 1900 and 1901 that there is no such square.

*Source: J. J. O'Connor and E. F. Robertson, [Gaston Tarry](https://mathshistory.st-andrews.ac.uk/Biographies/Tarry/), MacTutor History of Mathematics.*
