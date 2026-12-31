---
title: As Many Guards as Pairs
form: 2
quote: "If I guard you and you guard me, who is watching the soup?"
by: "The guard on the second row"
---

One can order an apron too many, but then somebody has to explain it. The clerk had to know by Wednesday noon how many aprons he needed for the washing-up. He was sure that it was fewer than seven, and he did not like the word "fewer" in an order.

Seven people were on the list, and seven jobs. Alice had pinned up the cards again.

![Figure 1. The list for the washing-up. The four people in the frame know only two jobs.](figs/01-en.svg)

The postman, the barber, the teacher and the innkeeper knew only the plates and the spoons between them. So at least two of these four would get nothing to do. That was certain, and it needed no searching: at most $7-2=5$ people can have a job. But does one really get as far as five? Something else might go wrong on the way, and then there would be only four pairs.

## How much is missing?

Oliver knew how to look at groups by now. Yesterday he had only said "short" or "not short". Today he wrote down *how many* jobs are missing, that is, the number of people in the group minus the number of jobs that they know together. The baker alone knows four jobs, which gives $1-4=-3$. That means that he has three jobs to spare. A group without people is missing nothing, so the worst group is never below $0$.

| Group | People | Jobs that they know together | Missing |
| --- | --- | --- | --- |
| the postman | 1 | 1 | 0 |
| the postman, the barber, the teacher | 3 | 2 | 1 |
| these three and the innkeeper | 4 | 2 | 2 |
| these four and the tailor | 5 | 4 | 1 |
| all seven | 7 | 7 | 0 |

He went through all $2^7-1=127$ groups, and it took him until ten o'clock. The number $2$ came up once, for the four in the frame, and nothing larger came up at all. The worst group was short by two.

Oliver was afraid that the troubles of different groups might add up. Alice thought that the worst group already tells the whole story. But this was only a feeling, and the clerk could not write feelings on an order form.

## Two jobs made of paper

"I need a job that everybody can do," said Alice.

There was no such job on the list, so she invented one. She wrote *praise the soup* on a card and pinned it to the right side. Everybody can praise soup. So she stretched a ribbon to this card from each of the seven people. Then she made a second card, *finish the pudding*, and used seven more ribbons.

What had this done to Oliver's numbers? Each group now knew two jobs more than before. No group had been short by more than two. So now *no group was short at all*, neither the four in the frame nor any other. And about lists of that kind they had known everything since Tuesday: if no group is short, everybody gets a job. There were nine jobs for seven people now, but that only means that two jobs stay on the board.

So there had to be a plan for all seven, and before long they had it on the board. The barber praised the soup, and the innkeeper finished the pudding.

![Figure 2. Two invented jobs, which everybody can do. The short dashed lines remind us of that. Now all seven people have a job.](figs/02-en.svg)

Then Alice took the two paper jobs down again. With them went the barber and the innkeeper, since each job in a plan belongs to one person only. The other five pairs stayed where they were, and these were real ones, with real plates.

Why did she not invent just one job? Because then the four in the frame would have known three jobs, and they would still have been short. And three paper jobs were not necessary. With two of them all is in order, and at most two people lose their job when the paper comes down. So the worst group does tell the whole story. If it is short by two, then two people are left over, and in the best plan no more than two.

::: {.verse}
**Paper Jobs**

| We could not find you anything,
|     So here is what we'll do:
| We'll write a job upon a card,
|     And that one is for you.
|
| You'll praise the soup, you'll praise it well,
|     And no one will ask why,
| And when we take the card away,
|     You'll praise the apple pie.
:::

## The guards sit down

"Five aprons," wrote the clerk. But he also had to write why there could not be six, and since Monday he had been fond of guards. A guard sits on a card and watches all ribbons that end there. If five guards watch all ribbons, there can be no more than five pairs, because each pair needs a guard of its own.

On Monday Alice had found the right places for the guards by looking hard. Today she did not have to look, because the worst group showed her the places. She put a guard on each person who was *not* in the frame, that is, on the tailor, the weaver and the baker. And she put a guard on each job that the people in the frame *did* know, on the plates and the spoons. That makes $3+2=5$.

Is each ribbon watched? A ribbon begins either outside the frame or inside. If it begins outside, there is a guard at its beginning. If it begins inside, it ends at a job that somebody in the frame knows, and there is a guard at its end. There is no other kind of ribbon.

![Figure 3. Five real pairs and five guards. Three guards sit on people outside the frame, and two on the jobs that the frame knows.](figs/03-en.svg)

| What we count | How we count it | Number |
| --- | --- | --- |
| pairs with the paper jobs | everybody has a job | 7 |
| real pairs | at most two of the seven were paper | 5 |
| guards on people | everybody outside the worst group | 3 |
| guards on jobs | the jobs that the worst group knows | 2 |

Both ways of counting gave $5$. For the guards one starts with seven people, takes away the four in the frame and adds their two jobs, so $7-4+2=5$. For the pairs one takes away the two paper jobs, so $7-2=5$. Both times the seven became smaller by two, and two is the number of jobs that the worst group is missing.

![Figure 4. No ribbon runs from the worst group to a job that it does not know. So guards at two places are enough.](figs/04-en.svg)

Professor Abel asked what would have happened with another list. They went through the whole day once more and put in other numbers. If no group is short at all, everybody gets a job, and one simply puts a guard on each person. Otherwise the worst group is short by some number. One invents that many paper jobs, everybody gets a job, and one takes the paper down. The worst group also gives the places for the guards, and there are exactly as many guards as pairs that are left.

On Monday the rule had been that there are at most as many pairs as guards. But nobody knew whether the two numbers can always be made equal. Now they knew. *If there are two sides, then the most pairs and the fewest guards are always the same number.* So if a plan is the best, a handful of guards is enough to prove it.

## The same thing in a table

The clerk trusted tables more than ribbons. He made one with a row for each person and a column for each job, and he wrote $1$ where the person knew the job, and $0$ where not.

What is a pair in this table? A $1$. In a plan no two pairs share a person or a job, so no two of the chosen ones stand in the same row or in the same column. And what is a guard? He watches all ones in one row, or all ones in one column. The clerk never crosses anything out, so for each guard he laid a ruler over a row or over a column.

![Figure 5. The table of the clerk. Five rulers cover all ones. The five ones in circles stand in different rows and columns.](figs/05-en.svg)

The theorem now has nothing to do with people or with jobs. In each table of zeros and ones one may look for as many ones as possible, no two of them in the same row or column. And one may look for as few rulers as possible that cover all ones. Both numbers are the same.

## Three aunts

Oliver wanted to know where they had used the two sides. In the afternoon he got an answer. Three aunts of the clerk arrived for the feast, three days early. There was one sofa for two, and each aunt would have liked to sit on it with each of the others.

Among three aunts there is only one pair, and the third stands beside the sofa. But if the guards have to watch all three friendships, one guard is not enough. The friendship between the other two would have no guard. So one needs two.

![Figure 6. Three aunts. There is at most one pair, but it takes two guards.](figs/06-en.svg)

Where does the proof stop working? Alice tried to invent something for the aunt who was left over. But an invented job needs a side on which one can pin it up, and here there was no other side. There were only aunts. The proof needs the side of the jobs, because that is where the paper cards go. Without two sides the claim can be false, as with the five children on the stairs.

## The road so far

![Figure 7. From the aprons to a theorem about tables.](figs/07-en.svg)

The clerk sent off his order. *Five aprons. Reason: three people and two jobs watch every ribbon.* Then he put on his coat, but he did not get as far as the door. More guests had arrived, with bags and boxes. The inn was full, and they were to sleep here in the hall, on camp beds. Each of them had something to say about it. One could sleep only by the wall, one only near the stove, and one never next to a trombone.

How many of them could have a bed that suited them was now a question with an answer. But to look at all groups, one needs about a million steps for twenty guests, and even then one has only the number. How does one find the plan itself, at night, while everybody is already in a nightshirt?

## The mathematical secret

Let a graph have two sides, $X$ and $Y$, and let $N(S)$ be the set of the neighbours of a group $S$ in $X$, as in the last tale.

> **Kőnig's theorem:** in a graph with two sides, the largest number of lines in a matching is equal to the smallest number of dots in a vertex cover.
>
> **The shortage:** let $d$ be the largest value of $\lvert S\rvert-\lvert N(S)\rvert$ for all groups $S$ in $X$. The empty group counts too, so $d\ge0$. The largest matching has exactly $\lvert X\rvert-d$ lines.
>
> **Why there are so many pairs:** add $d$ new dots to $Y$ and join them to everybody in $X$. By Hall's theorem everybody gets a partner. At most $d$ of the partners are new.
>
> **Why so few guards are enough:** let $S$ be a group with the largest shortage. The dots in $X$ outside $S$, together with $N(S)$, touch each line, and their number is
>
> $$\lvert X\rvert-\lvert S\rvert+\lvert N(S)\rvert=\lvert X\rvert-d.$$

For a table of zeros and ones this says: the largest number of ones, no two of them in the same row or column, is equal to the smallest number of rows and columns that contain all ones.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Shortage | Four people, two jobs, two are missing | To know how many are left over |
| Invented jobs | Praise the soup | To turn "not all" into "all", and then to subtract |
| Kőnig's theorem | Five pairs and five guards | To prove that a plan is the best |
| Places for the guards | Outside the frame, and on its jobs | To find the reason without luck |
| Ones and rulers | A table under five rulers | The same theorem for tables |
| No two sides | Three aunts and one sofa | To remember where the proof needs the sides |

## Think about it

1. A table has three rows and five columns, and there is a $1$ in each cell. How many ones can one choose, no two of them in the same row or column? How many rulers does one need?
2. Six houses stand along a street, and a fence joins each house to the next one. How many pairs of neighbours can one choose, if no house is in two pairs? How many guards does one need at the houses, so that each fence is watched? What about seven houses?
3. On a list of ten people the worst group is short by three. How many people can get a job? How many paper jobs does one need in the proof, and what goes wrong with one fewer?

::: {.answers}
**Answers.** 1. Three ones, for example on a slanting line, and three rulers, one on each row. 2. Six houses: three pairs, namely 1 and 2, 3 and 4, 5 and 6, and three guards, at the houses 2, 4 and 6. (They also watch the fences between 2 and 3 and between 4 and 5.) Seven houses: again three pairs, and the same three guards also watch the fence between 6 and 7. A street has two sides in our sense, the even house numbers and the odd ones. 3. Seven people. Three paper jobs. With only two of them the worst group is still short by one, and so there is no plan for everybody.
:::

## History notes

**The Hungarian Method.** Kőnig published the theorem about pairs and guards in 1931. In the same year Jenő Egerváry in Budapest carried it further, to tables in which each cell has a price. That is the question of a clerk who wants a job for everybody and also has to pay as little as possible. Later Harold Kuhn used Egerváry's ideas for a fast method that answers it, and he called it the Hungarian Method. Under this name one still learns it today. Kőnig did not live to see that. He came from a Jewish family, and he had helped mathematicians who were persecuted. In October 1944 a new government in Budapest turned against the Jews of the city, and he was in danger himself. He took his own life on 19 October 1944.

*Source: J. J. O'Connor and E. F. Robertson, "Jenő Egerváry" and "Dénes Kőnig", MacTutor History of Mathematics.*
