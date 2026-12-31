---
title: The Tree of Questions
form: 2
quote: "Yes, my light is on. It is on because you have telephoned."
by: "The mayor of Arn, at a quarter past four in the morning"
---

Oliver telephoned the islands in the order of the alphabet, because at a quarter past four in the morning it was the only order that he knew by heart. He had the night watch in the light works on Fyr. Gor had reported that it was dark, and somewhere in the net a fuse must have blown. So he asked Arn if its light was on. Then he asked Bor. By half past four he had four mayors out of bed, each of them with a light, and he knew nothing.

Dallisk came in with a lantern and did not go to the telephone. She went to the wall, where a short list had been hanging since the day of the net.

| Island | Arn | Bor | Cal | Dun | Eld | Gor |
|---|---|---|---|---|---|---|
| Its light comes from | Bor | Eld | Fyr | Eld | Fyr | Fyr |

"Gor has its light from Fyr," she said, "and on Fyr it is bright." So the fault lay between the two, and there is only one cable between them.

## A net that hangs from one island

Let us see why such a list can exist. The net of cables is a tree: it hangs together, and it has no ring. Now choose one island. Here it is Fyr, because the light is made there. Take hold of Fyr, lift it, and let all the others hang below.

![Figure 1. The same net twice. Left as it lies in the sea, right as it hangs from Fyr.](figs/01-en.svg)

The chosen dot is called the **root**, and the net is now a **rooted tree**. Unlike in a garden, the root is at the top. In a tree there is exactly one way between two islands (tale 11.1). So from each island exactly one way leads up to Fyr, and the first island on this way is its **parent**. The islands that hang directly below an island are its **children**. The number of cables up to the root is the **depth**. Cal, Eld and Gor have depth $1$, Bor and Dun have depth $2$, and Arn has depth $3$. Fyr has depth $0$, and it has no parent, for it makes its light itself.

The list on the wall is the list of parents. It has six columns, one for each cable, so one can draw the whole net from it again. Computers store a tree in this way. The folders on a disk are an example, since each folder lies in one other folder, except the first.

Which island is at the top is our choice. If the wheel stood on Arn, the same six cables would hang in another way, Bor would have its light from Arn, and Cal and Gor would have depth $4$.

![Figure 2. The same net, hung from Arn.](figs/02-en.svg)

And what if the cable between Eld and Fyr fails? Then Eld is dark, and so is everything that hangs below it: Bor, Dun and Arn. If one cable has failed and Arn is dark, one therefore asks upwards. Bor is dark, Eld is dark, Fyr is bright. The fault lies between the last dark island and the first bright one, and that took no more calls than the depth of Arn.

![Figure 3. The cable from E to F fails. The dark islands are the ones that hang below it.](figs/03-en.svg)

::: {.verse}
**The List on the Wall**

| Who lights up Arn? The light of Bor.
|     And Bor? The light of Eld.
| And Eld has Fyr, and Fyr needs none:
|     By Fyr the net is held.
:::

## Yes to the left, no to the right

The new fuse had to come by the first boat. Until then there was nothing to do, so Dallisk said that she had one of the seven islands in her mind, and that she would answer questions, truly, but only with yes or no. How many questions does one need to be sure?

Oliver asked as he had telephoned. Is it Arn? Is it Bor? If he is unlucky, he hears *no* six times, and only then he knows that it is Gor. Alice asked something else: does the name come before Eld in the alphabet? After a *yes* four islands are left, after a *no* there are three. Then she cuts the rest again.

![Figure 4. Two plans for the seven islands. Yes goes down to the left and no to the right. "A?" means: is it A? "< E" means: does the name come before E?](figs/04-en.svg)

Such a plan is a rooted tree. The first question is the root, and the islands stand at the **ends**, where nothing hangs below any more. Each dot has at most two children, and it matters which of them is on the left and which is on the right, for *yes* is a different answer from *no*. A tree of this kind is called a **binary tree**.

We must not mix up two numbers. One is the number of questions that stand on the plan. The other is the number of questions that Dallisk really hears, because in one game one goes only one way from the root down to an end. Let us call each question on this way a **turn**.

Both plans have the same number of questions, six. That is no accident. In the beginning all seven islands lie in one heap, and each question in the plan cuts one heap into two. At the end there are seven heaps with one island each. From one heap to seven it takes six cuts, in whatever order one makes them. So a plan always has one end more than it has questions. For the same reason a knockout tournament with eight players has seven games: each game sends one player home, and seven have to go.

What differs is the longest way. Oliver may need six turns, and Alice never needs more than three.

## Twenty questions

"Then I shall take a whole number from one to a million," said Dallisk, "and I say that you can find it in twenty turns." Oliver put his breakfast on the table and bet that this was impossible. A million, he thought, was a little much for twenty questions, however clever they were. Make a guess before you read on. Who wins the breakfast?

First we count how many ends a plan can have if no way in it is longer than a given number of turns. Without a turn there is one end. With one more turn each end becomes at most two, so the number of ends at most doubles.

| Turns | 0 | 1 | 2 | 3 | 10 | 19 | 20 |
|---|--:|--:|--:|--:|--:|--:|--:|
| Ends at most | 1 | 2 | 4 | 8 | 1024 | 524 288 | 1 048 576 |

After $d$ turns there are at most $2^d$ ends. If two numbers came to the same end, all answers would have been the same for both, and one could not tell which was meant. So each number needs an end of its own, and nineteen turns are too few for a million numbers, however cleverly one asks.

![Figure 5. Each turn at most doubles the number of ends. After four turns there are at most sixteen.](figs/05-en.svg)

Twenty turns do offer enough ends. But is there also a plan that uses them well? One has to halve. *Is it larger than 500 000?* Whatever the answer is, 500 000 numbers are left. If the heap is odd, cut it as evenly as possible, and expect to be left with the larger half. Then the heap shrinks like this:

$$\begin{gathered}1\,000\,000,\ 500\,000,\ 250\,000,\ 125\,000,\ 62\,500,\\ 31\,250,\ 15\,625,\ 7813,\ 3907,\ 1954,\ 977,\\ 489,\ 245,\ 123,\ 62,\ 31,\ 16,\ 8,\ 4,\ 2,\ 1.\end{gathered}$$

After the first number there are twenty more, so after twenty turns one number is left. This way of searching is called **binary search**. It works for other numbers too: a heap of at most $2^d$ things becomes a heap of at most $2^{d-1}$ by halving, and so on down to $1$. Hence $d$ turns are enough for $N$ things exactly when $2^d$ is at least $N$.

Alice asked whether the number was larger than 500 000. No, said Dallisk. Larger than 250 000? No. She said no twenty times, in the same calm voice, and after the twentieth it was certain that her number was 1. So the breakfast belonged to Dallisk. Oliver turned pale. *Is it 1?* would have been his first question.

He would have found the number at once, and still his plan would have been a bad one. After "is it 1?" the answer *no* leaves 999 999 numbers, and that is the answer for all numbers but one. A plan must be good for every number that Dallisk can have in her mind, and for this a question is best if both answers leave about the same.

::: {.verse}
**A Good Question**

| "Is it the one?" You may be right,
|     But mostly you hear *no*.
| Ask, "Is it in the upper half?"
|     And half of them can go.
:::

## Three ropes

The same count of ends says something about putting things in order. Dallisk took three ropes from her bag. They looked the same, but no two had the same weight. On her pair of scales she could compare two of them, and the scales said only which one was lighter. How many comparisons does it take to put the three in order from light to heavy? Oliver said two: the first with the second, and the second with the third.

Sometimes that works. If P is lighter than Q, and Q is lighter than R, all is clear. But if P is lighter than Q and R is lighter than Q too, one does not know how P and R stand to each other. That was bound to happen. There are $3\cdot 2\cdot 1=6$ possible orders, and two comparisons have at most four ends. Three comparisons have up to eight ends, which is enough room, and Figure 6 shows a plan that does it.

![Figure 6. A plan for three ropes P, Q and R. The sign < means lighter. At the ends stand the six orders, from light to heavy.](figs/06-en.svg)

For $n$ ropes there are $n!=n\cdots 2\cdot 1$ orders. A plan that sorts them with at most $d$ comparisons must have an end for each order, so $2^d$ must be at least $n!$. But enough ends alone do not make a plan. For four ropes there are $24$ orders. Four comparisons have at most $16$ ends, too few, and five have up to $32$. Do five really do it? Yes: put two of the ropes in order, then the other two. That takes two comparisons. Now lay the two pairs together, and always take away the lighter of the two ropes in front. That takes at most three more.

## How many plans are there?

Could one also find a good plan for the seven islands by looking at all plans? Let us allow only questions of Alice's kind, "does the name come before ...?". Then the islands stand at the ends in the order of the alphabet, and a plan is known as soon as one knows where its questions stand. With one question there is one plan. With two there are two, because the second question can come after *yes* or after *no*. With three there are five.

![Figure 7. The five plans with three questions. Yes goes to the left and no to the right. Only the questions are drawn, not the ends.](figs/07-en.svg)

To count without drawing, look at the root. It takes one question. The others are divided between left and right. Each side is a smaller plan, or it is empty, and this counts as one way. For four questions, three are left to be divided:

| Left | Right | Plans |
|---:|---:|---|
| 0 | 3 | $1\cdot 5=5$ |
| 1 | 2 | $1\cdot 2=2$ |
| 2 | 1 | $2\cdot 1=2$ |
| 3 | 0 | $5\cdot 1=5$ |

That is $5+2+2+5=14$ plans. From $1,1,2,5,14$ one gets $42$ in the same way, and then $132$. So for our seven islands, with six questions, one would have to look at $132$ plans, and halving saves us the trouble. These numbers are called the **Catalan numbers**. The formula in the box below gives them at once. Its proof belongs to Chapter 7.

## The road so far

![Figure 8. The way of this tale.](figs/08-en.svg)

At seven the boat brought the fuse, Gor was bright, and Oliver got his breakfast back, because Dallisk said that she never eats before eight. Then he looked at the list on the wall once more. It holds one net. He had seen that one can hang it from each of its seven islands. But how many different nets are there on seven islands, if a cable may go anywhere?

## The mathematical secret

> A **rooted tree** is a tree with one chosen vertex $r$, the **root**. The **parent** of a vertex $v\neq r$ is the vertex after $v$ on the path from $v$ to $r$, and $v$ is a **child** of its parent. The **depth** of $v$ is the number of edges on this path.
>
> A **binary tree** is either empty, or it is a root with a left subtree and a right subtree, and both are binary trees. (The empty tree is allowed only here, because it makes the counting easier. In the sense of tale 11.1 it is no tree.)
>
> At depth $d$ a binary tree has at most $2^d$ vertices.
>
> A binary tree in which each vertex has $0$ or $2$ children has one end (a vertex without children) more than it has vertices with children.
>
> A plan of yes or no questions that finds each of $N$ things in at most $d$ turns exists exactly when $2^d\ge N$. A method that sorts $n$ things by comparing two at a time, with at most $d$ comparisons, needs $2^d\ge n!$.
>
> Let $b_n$ be the number of binary trees with $n$ vertices. Then $b_0=1$, and for $n\ge 1$
>
> $$b_n=b_0b_{n-1}+b_1b_{n-2}+\dots+b_{n-1}b_0=\frac{1}{n+1}\binom{2n}{n}.$$

Read $b_kb_{n-1-k}$ as "$k$ vertices on the left, the others on the right". The sign $\binom{2n}{n}$ is the number of ways to choose $n$ things out of $2n$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Root, parent, child | A net held up at Fyr | Who depends on whom |
| List of parents | The list on the wall | Store a whole tree in one row |
| Binary tree | Yes to the left, no to the right | A plan of questions |
| One end more than questions on the plan | Heaps that are cut in two | Counts games in a tournament |
| At most $2^d$ ends after $d$ turns | An end for each of a million numbers | Shows that no plan is better |
| Halving | Dallisk says no twenty times | Finds one thing among very many |
| Catalan numbers | Split at the root | Counts the plans |

## Think about it

1. Alice needed three turns for seven islands. Would three also be enough for eight, and for nine?
2. What goes wrong with the count if Dallisk may also answer "I do not know"? And what becomes better?
3. Why does the list on the wall need no column for Fyr, and what would go wrong if every one of the seven islands had its light from another one?

::: {.answers}
**Answers.**

1. For eight yes, since $2^3=8$ gives each island an end of its own, and halving goes 8, 4, 2, 1. For nine no, because nine islands do not fit on eight ends.
2. Then each question has three answers, so after $d$ turns there are up to $3^d$ ends, more than before. But the plan is of use only if the third answer really says something about the number. An answer that may come at any time, without a reason, tells nothing.
3. Fyr makes its light, so it has it from nobody. If each of the seven had its light from another one, you could go upwards for ever. With only seven islands you would come back to one where you have been. So either there would be a ring, or two islands would each name the other, and no light would ever come in from outside.
:::

## History notes

**Triangles in a letter.** On 4 September 1751 Leonhard Euler wrote to his friend Christian Goldbach about a puzzle. In how many ways can one cut a polygon into triangles by diagonals that do not cross? He gave the numbers up to 1430. They are the numbers of our plans. In the late 1750s he set the problem to Johann Segner, who published a rule in 1758 that gets each number from the ones before it, as we did at the root. Segner made a mistake in his sums at 742 900, so all his later numbers were wrong too, and Euler corrected them. The name comes from Eugène Catalan, who wrote about them in the 19th century.

*Source: Igor Pak, "History of Catalan Numbers", arxiv.org/abs/1408.5711, opened on 31 December 2026.*
