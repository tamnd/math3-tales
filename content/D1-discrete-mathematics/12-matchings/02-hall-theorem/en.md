---
title: Three People for Two Jobs
form: 2
quote: "I know one job. I have never been asked to know a second."
by: "The gardener"
---

On Tuesday morning three people sat on one short bench in the hall, and none of them moved to the side. The smith, the gardener and the sailor had read the clerk's line about the four guards. They thought that it was a good line about guards.

"What does it say about us?" asked the sailor.

Alice looked at the bench, and then she looked at the board. She put her hands over the baker and the fiddler, so that only these three were left. The smith could do the lamps and the flags. The gardener could do the lamps. The sailor could do the lamps and the flags. She followed each of their ribbons with a finger, and all of them ended at the same two cards.

## A reason without a helmet

Three people sat there, and together they knew two jobs. One need not try a single plan to see how that ends. If each of the three got a job of his or her own, three different jobs would be needed, and there are only two that they know. One of them stays on the bench.

![Figure 1. All ribbons of the three people on the bench end at two jobs.](figs/01-en.svg)

The clerk was delighted. This was a reason that he could write on one line, and nobody had to be paid by the hour. *Three people for two jobs.*

But how does one find such a group? Oliver had an idea that saved work. One looks at each single person, whether he knows any job at all. Then one looks at the whole list, whether all of them together know enough jobs. If both are in order, the plan will work.

| Group on Monday's list | Jobs that they know together | Is that enough? |
| --- | --- | --- |
| each person alone | at least one | yes |
| all five | lamps, soup, flags, chairs, gate | yes, five for five |
| gardener, sailor | lamps, flags | yes, two for two |
| smith, gardener, sailor | lamps, flags | no, two for three |

Each single person was in order, and so was the whole list. The trouble sat between the two, in a group of three. So one has to look at *all* groups, the small ones, the large ones and those in the middle. With five people there are $2^5-1=31$ of them, since each person is in the group or not, and nobody needs to look at the group without people.

## The sailor learns something

The sailor was not a man who stays on a bench. He went out, and one heard a crash, a second crash, and then a long scraping noise. After an hour he came back and said that he could now set out chairs.

Alice stretched a new ribbon from the sailor to the chairs. Oliver went through all 31 groups again, with his tongue between his teeth. This time no group was short of jobs. But some groups had not a single job to spare. They were exactly full.

| Group that is exactly full | People | Jobs that they know together |
| --- | --- | --- |
| gardener | 1 | lamps |
| and the smith | 2 | and flags |
| and the sailor | 3 | and chairs |
| and the baker | 4 | and soup |
| and the fiddler | 5 | and gate |

These groups almost gave the orders by themselves. The gardener gets the lamps, because she knows nothing else. Then the smith gets the flags, because the lamps are gone, the sailor gets the chairs, and the baker gets the soup. For the fiddler there is the gate. All five had a job, and there was no other way to do it.

![Figure 2. Tuesday's list in a new order. Each group from the top downwards is exactly full.](figs/02-en.svg)

The clerk reached for the stamp that said THIS IS DONE, and then he stopped. He was thinking of all the lists that would come after this one. A short group is an obstacle, and one can see it. But could there not be other obstacles, ones that nobody sees? Then he would sit there one day with a list on which no group is short, and it would not work all the same. He would have no reason to write down, and he would have to look at the list until he retired.

So the question on this Tuesday was: *if no group is short, does everybody always get a job?*

## All have one to spare

Professor Abel said that he did not know how to do this for a long list. But for a list with one person it was easy. If one person is not short, then he knows a job, and he gets it. So one may try to climb from shorter lists to longer ones, as on a staircase, step by step, in "The Kingdom of Why", the volume about proofs. Suppose that the claim is already known for all lists that are shorter than ours. On our own list no group is short. How can we make it shorter without spoiling that?

The simplest way is to send one person off to one job that he knows. Then his name is struck out, and so is the job. The others have lost something by that, but how much? Each group of them has lost at most *one* job from what it knew, because only one job was struck out.

Now suppose first that all groups are rich, by which we mean that each group knows at least one job more than it has people. Only the whole list need not be rich. Then the loss does no harm. A group that had one to spare has lost at most one, and so it is still not short. The rest is a shorter list on which no group is short. For shorter lists we know the claim already, so everybody on the rest gets a job.

![Figure 3. First case. One person and one job leave. Each other group loses at most one job.](figs/03-en.svg)

In this case one may give any person any job that he knows, and nothing can go wrong. But the list in the hall was not like that. The gardener had nothing to spare.

## One group is exactly full

The second case is the one where some smaller group is exactly full. Say that five people on a long list know exactly five jobs between them. If one is careless and gives one of these jobs to a stranger, the group is short at once. So it is served first, and only with its own five jobs. Can that be done? The five are a shorter list, and none of the groups inside it is short, because no group on the whole list is short. So it can be done. Then all five have a job, and all five jobs are gone.

![Figure 4. Second case. The full group is served first, inside its own jobs. The others get what is left.](figs/04-en.svg)

And the others? Now the clerk held his breath, because these others may well have known some of the five jobs that are gone. Could a group among them be short now? Suppose that three of them know, all together, only two of the jobs that are left. Alice let these three sit down with the five from before. Together that is $3+5=8$ people. And which jobs do they know? The five that are gone and the two that are left, so $5+2=7$. That would be a group of eight people for seven jobs, and it would have been short from the beginning. But at the beginning no group was short.

![Figure 5. If three of the others were short now, then eight people were short before.](figs/05-en.svg)

The same sum works with other numbers. A group of the others may have any size. Together with the full group it was not short, so it knew at least as many jobs as both have people. The full group accounts for its own jobs and for no more. So for the group of the others there is still at least one job for each person. The others are a shorter list on which no group is short, and so everybody there gets a job as well.

There is no third case. Either all smaller groups have one to spare, or one of them is exactly full. In both cases the list falls apart into shorter lists, and in the end each of them is one person with one job. So there is no hidden obstacle. If a list does not work, then somewhere on it sits a group that is short, and one can point at it.

::: {.verse}
**The Bench**

| If someone has to stay behind,
|     Don't say it was the weather.
| Look for a bench where people sit
|     And know too few together.
|
| It may be two, it may be ten,
|     It may be hard to spy,
| But if there is no bench like that,
|     No one is left. That's why.
:::

The clerk stamped THIS IS DONE, and gave each of the five a slip of paper. He left Monday's line as it was. On Monday it had been true.

## A list that one need not check

Thirty-one groups are not many. But for a list of twenty people there are $2^{20}-1=1\,048\,575$, and even the clerk had other things to do. Is there a kind of list on which one need not look at the groups?

On the evenings after the feast the five would help again, on five evenings. By then they had taught each other everything, and the clerk wanted to be fair. On each evening each of the five has one of the five jobs, and nobody does the same job twice. He had already written two evenings into his book, in ink, and then he had turned pale. What if the first rows were written so clumsily that one could not go on?

| | Baker | Smith | Fiddler | Gardener | Sailor |
| --- | --- | --- | --- | --- | --- |
| First evening | lamps | soup | flags | chairs | gate |
| Second evening | flags | lamps | chairs | gate | soup |

Alice made a new board for the third evening. A ribbon now meant that a person had *not yet* done a job. Each person had done two jobs, so three ribbons began there. Each job had been done by two people, one on each evening, so three ribbons ended there.

![Figure 6. The third evening. Three ribbons begin at each person, and three end at each job. The six thick ones of the baker and the smith reach four jobs.](figs/06-en.svg)

Now take any group, say one of four people. From it $4\cdot3=12$ ribbons go out. Each job can take in at most three of them. So the twelve ribbons need at least four jobs, and the group is not short. This works for a group of each size, and so the third row can be filled. After that each person and each job has two ribbons, then one, and the same sum works again. The clerk could go on in ink, whatever he had written in the first rows.

![Figure 7. The rota of the clerk. Each row can be followed by another one, until all five are full.](figs/07-en.svg)

## The road so far

![Figure 8. From the bench to a rule without exceptions.](figs/08-en.svg)

In the afternoon the clerk brought another list. After each feast there is the washing-up, and for that he had seven people and seven jobs. Oliver found the bench at once, because four of the seven knew only two jobs between them, the plates and the spoons. So not everybody would get a job. The clerk was about to stamp it, but Alice held on to his sleeve. If seven do not work, then perhaps six do, or five. The clerk needed to know the number, because he had to order the aprons. If a list fails, how far does it fail?

## The mathematical secret

Let $X$ be the set of the people, and let $S$ be any group of them. $N(S)$ is the set of all jobs that at least one person in $S$ knows.

> **Hall's theorem:** each person in $X$ can get a job of his own if and only if
>
> $$\lvert N(S)\rvert\ge\lvert S\rvert\quad\text{for each group }S\text{ in }X.$$
>
> **Why this is necessary:** the people in $S$ need $\lvert S\rvert$ different jobs, and all of them lie in $N(S)$.
>
> **Why this is enough, first case:** if each smaller group knows at least one job more than it has people, give one person any job that he knows, and strike out both.
>
> **Why this is enough, second case:** if a smaller group $S$ has $\lvert N(S)\rvert=\lvert S\rvert$, serve it first. A group $T$ of the others then still knows at least $\lvert T\rvert$ jobs outside $N(S)$.
>
> **Equal numbers of lines:** if each person knows $k$ jobs and each job is known by $k$ people, with $k\ge1$, then there is a perfect matching.

Read $\lvert S\rvert$ as "the number of elements of $S$", and $N(S)$ as "the neighbours of $S$". A table in which each row contains the same $n$ things, and in which no column contains a thing twice, is called a **Latin rectangle**. By the last rule one can always add a row, until there are $n$ rows.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Short group | Three people on a bench, two jobs | A reason on one line why it cannot work |
| Hall's theorem | No bench, so nobody stays behind | To know that a plan exists before one has it |
| One to spare | A guest may take one cake from a full plate | To give a job away without harm |
| Exactly full | The gardener and the lamps | To see who must be served first |
| Equal numbers of ribbons | Twelve ribbons need four jobs | To be sure without looking at the groups |

## Think about it

1. Ann knows jobs 1 and 2, Ben knows 2 and 3, Carl knows 1 and 3, Dora knows 1, 2 and 3, and Emil knows 3, 4 and 5. Is there a job for everybody? If not, write the reason on one line.
2. Is there a list of three people on which each pair of people knows at least three jobs together, and the plan still fails?
3. At a dance each boy knows exactly four girls, and each girl knows exactly four boys. Must there be as many boys as girls? Can all of them dance at the same time, each with someone that he or she knows?

::: {.answers}
**Answers.** 1. No. Ann, Ben, Carl and Dora are four people for the three jobs 1, 2 and 3. 2. Yes. Let one person know nothing at all, and let the other two know the same three jobs. Then each pair knows three jobs, but the single person is short. One must also look at the groups of one. 3. Yes to both. Count the acquaintances: four for each boy, and also four for each girl, so there are as many boys as girls. And by the sum with the ribbons no group is short.
:::

## History notes

**Signs of life.** The theorem is from the year 1935, and it carries the name of Philip Hall in Cambridge. A few years before, his college had been worried about him. In 1931 he was told that his post would hardly be renewed a second time, unless he showed signs of mathematical life. So far he had published one short note. The signs came, and he became one of the best known algebraists of his time. He was so shy that Olga Taussky-Todd once called him the worst recluse in Cambridge. He answered that Turing was worse. In the war he worked at Bletchley Park, on Italian and later on Japanese ciphers, and for these he learned about 1500 characters.

*Source: J. J. O'Connor and E. F. Robertson, "Philip Hall", MacTutor History of Mathematics.*
