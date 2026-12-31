---
title: The Rule That Calls Itself
form: 2
quote: "Pancakes: make the batter from yesterday, but fresh. For yesterday's batter see yesterday."
by: "Kitchen notebook of the keeper's aunt"
---

Note number $8$ was a cheek. It did not know how the work was done. It only knew somebody who knew. *First do what note $7$ says. Then move the largest one. Then do again what note $7$ says.*

The work was about lampshades. In the keeper's shed stand three posts, and on the left one were eight glass shades, one on top of the other, the largest at the bottom. They belong on the right post. One can carry only one at a time, and no shade may stand on a smaller one, or the smaller one breaks. The keeper's grandfather had written nine notes about it, with the numbers $0$ to $8$. Each says how one carries that many shades from one post to another.

![Figure 1. Eight shades and three posts. All of them are to go to the post on the right.](figs/01-en.svg)

Oliver took out note $7$. *First do what note $6$ says. Then move the largest one. Then do again what note $6$ says.* He took out note $6$, and it sent him to note $5$. He began to feel that somebody was making fun of him.

But at the very bottom lay note $0$, and there stood: *Do nothing.*

A rule that is given in this way, with a start and with a way from each number to the next, is a **recursive definition**. It explains a thing by the same thing, only one size smaller. And because the sizes are whole numbers, this ends at $0$ after eight times.

## What the note knows

Is it a good rule, or only a cheeky one? Take the largest shade. It can be moved only when nothing stands on it, and only to an empty post. So the seven others must all be on the third post at that moment. To bring them there is a task for seven shades. Then the largest one moves, once. Then the seven must come back onto it, and that is again a task for seven.

![Figure 2. Note 3, in three parts. The two small shades go aside, the largest one moves, and the two come back on top.](figs/02-en.svg)

So the note says all that there is to say, and it leaves the rest to its neighbour. Whoever calls a note says from which post to which. The largest shade does not disturb the seven: it lies at the bottom, and each of them may stand on it.

How many moves does this take? Note $0$ needs none. Each further note needs twice as many as the one before, and one more for the largest shade. If $a_n$ is the number of moves for $n$ shades, then

$$a_0=0,\qquad a_{n+1}=2a_n+1.$$

| Shades $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Moves $a_n$ | $0$ | $1$ | $3$ | $7$ | $15$ | $31$ | $63$ | $127$ | $255$ |

*Add one to each number in the lower row, and you will see something that you know.*

The numbers become $1,2,4,8,16$ and so on. Each is twice the one before, and there is a reason: $a_{n+1}+1=2a_n+2=2(a_n+1)$. The first one is $1$, so $a_n+1=2^n$, and $a_n=2^n-1$. A rule that goes from number to number and a proof that goes from number to number fit each other like key and lock.

::: {.verse}
**Eight Asks Seven**

| "I do not know the work," says Eight,
|     "But Seven knows it well."
| And Seven says the same of Six,
|     And down and down they tell.
|
| At Nought there lies a little note
|     With nothing left to do.
| And from that nothing, one by one,
|     The work comes up to you.
:::

## The long list

Oliver did not want to be sent around any more. He wanted *one* list, with each move on a line of its own, and he wrote it with a pencil on the kitchen tablecloth. At line $127$ he had reached the edge of the table. All that was on the cloth was that the seven small shades stood aside. The largest had not moved yet.

He counted what was still to come: line $128$ for the largest shade, and then $127$ lines more. "The nine notes say the same thing," said the keeper, who would have liked to have his tablecloth back.

A list becomes twice as long with each shade. The notes become one note more. This is what one gains by letting a rule call itself, and it is also the reason why Oliver could not believe it at first. One looks for the work in the note, and it is not there. It is in the going down and coming up.

![Figure 3. Going down, each note calls the next smaller one. Coming up, each one gives back a number of moves.](figs/03-en.svg)

## Notes that are worth nothing

Can one write anything on such notes? Alice tried a few in which each note gives a number. *Which of these four rules would you trust? Try to find note $3$ with each of them.*

| Rule | Notes without a rule | What happens at note $3$ |
|---|---|---|
| twice the number of the note before, plus $1$ | note $0$ says $0$ | $0,1,3,7$, all is well |
| the note before, plus $2$ | none | it goes down to note $0$, and there is nothing |
| the two notes before, added | note $0$ says $0$ | note $1$ asks note $-1$, which does not exist |
| the note with twice my number, minus my number | note $0$ says $0$ | it asks $6$, then $12$, then $24$, and never comes to an end |

In the second rule there is no ground. In the third one ground note is not enough, because the rule looks two steps back, and so two are needed. It is the same as with the four matches in 7.3. The fourth looks upwards, where there is no ground.

With a good rule each note has exactly one value. Let two people follow it separately. At note $0$ they have the same number, and if they agree at some note, they agree at the next, because they do the same with the same number. So they agree everywhere. This too is induction. That all the values together really make one endless row, we shall take on trust here. Chapter 11 builds it.

Many old friends are such rules, and one had only not seen it because of the dots.

| Name | At the bottom | From $n$ to $n+1$ | The first values |
|---|---|---|---|
| the power $2^n$ | $2^0=1$ | times $2$ | $1,2,4,8,16$ |
| the sum of $1$ to $n$ | $0$ | plus $n+1$ | $0,1,3,6,10$ |
| the factorial $n!$ | $0!=1$ | times $n+1$ | $1,1,2,6,24,120$ |

$n!$, read "n factorial", is the product of all the numbers from $1$ to $n$. At the bottom of a sum stands $0$, and at the bottom of a product stands $1$. With these one can begin without changing anything.

## One step or two

The keeper climbs the stairs one step at a time or two at a time, just as he likes. In how many different ways can he reach step $4$? Oliver found five: $1+1+1+1$, $2+1+1$, $1+2+1$, $1+1+2$ and $2+2$.

For step $10$ he did not want to write them all down, and Alice asked for a note. *From where does the keeper come when he arrives at step $10$?* From step $9$ or from step $8$, there is no other place. So the number of ways to $10$ is the number of ways to $9$ plus the number of ways to $8$.

![Figure 4. The last stride. To each step there leads one stride from the step below, and one from two steps below.](figs/04-en.svg)

This rule looks two steps back, so it needs two ground notes. To step $0$ there is one way, to stay where you are, and to step $1$ there is also one. Then it goes on with $1,1,2,3,5,8,13,21,34,55,89$. Each number is the sum of the two before it. They are called the Fibonacci numbers, and there are $89$ ways to step $10$.

Oliver followed the notes to the letter. Note $10$ sent him to $9$ and to $8$. Note $9$ sent him to $8$ and to $7$. He had been at $8$ already, but the note did not ask about that, and he ran again. By the time that he was finished, he had opened $177$ notes, some of them more than thirty times.

![Figure 5. All the notes that are opened for step 5. There are 15 of them, and note 2 is opened three times.](figs/05-en.svg)

Alice had written on the wall $1$ and $1$, then always the sum of the last two. That was nine additions. The rule was the same and so was the result. A rule says *what* the number is. How one best gets there is another question. For step $30$ Oliver would have to open $2\,692\,537$ notes, and Alice would have to add $29$ times.

::: {.verse}
**The Last Two**

| To climb to ten, ask nine and eight,
|     And each of them asks two.
| They ask and ask the same old things
|     And run the whole night through.
|
| But write two numbers on the wall
|     And add them, and go on:
| Nine little sums, and you are up
|     Before the night is gone.
:::

## The road so far

![Figure 6. What lies on what. A good rule needs a ground and a way down, and then induction can use it.](figs/06-en.svg)

In the afternoon the eight shades stood on the right post. It had taken $255$ moves, a minute for each, four hours and a quarter, and not one shade was broken. The keeper looked at them happily. Then he remembered that the *left* post was the right one.

Oliver went up to the large landing to have some peace. There the mason has laid stones in the shape of a triangle, one in the first row, two in the second, three in the third. Euclid came down over them, from stone to stone, each time to the left or to the right, and every evening he took another way. How many ways are there to each stone?

## The mathematical secret

> **Recursive definition.** A row of numbers $a_0,a_1,a_2,\dots$ is fixed by a start $a_0$ and a rule that gives $a_{n+1}$ from $n$ and $a_n$. There is at most one such row. If the rule looks $r$ places back, it needs $r$ starts.
>
> **Sum and product.** For numbers $a_1,a_2,a_3,\dots$
> $$\begin{gathered}\sum_{i=1}^{0}a_i=0,\qquad \sum_{i=1}^{n+1}a_i=\Bigl(\sum_{i=1}^{n}a_i\Bigr)+a_{n+1},\\ \prod_{i=1}^{0}a_i=1,\qquad \prod_{i=1}^{n+1}a_i=\Bigl(\prod_{i=1}^{n}a_i\Bigr)\cdot a_{n+1}.\end{gathered}$$
>
> **Factorial.** $0!=1$ and $(n+1)!=(n+1)\cdot n!$.
>
> **Fibonacci numbers.** $F_0=0$, $F_1=1$ and $F_{n+2}=F_{n+1}+F_n$.

Read $\sum_{i=1}^{n}a_i$ as "the sum of the $a_i$ for $i$ from $1$ to $n$". The letter $i$ only counts, and any other letter would do. For example $\sum_{i=1}^{4}i^2=1+4+9+16=30$. The sign $\prod$ does the same for a product. The usual row of Fibonacci numbers begins one place earlier than ours, with $0$. So the number of ways up to step $n$ is $F_{n+1}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A rule that calls itself | Note $8$ sends one to note $7$ | A long work in one short sentence |
| The ground | Note $0$: do nothing | Without it the rule says nothing |
| Double and one more | Seven aside, the largest, seven back | $2^n-1$ moves |
| Look down, and far enough | The four rules on the notes | To tell a good rule from a bad one |
| The last stride | From step $9$ or from step $8$ | To find a rule by asking what came last |
| Keep the results | Two numbers on the wall | The same rule with less work |

## Think about it

1. A row begins with $a_0=2$, and $a_{n+1}=3a_n-2$. Calculate it up to $a_4$. Guess a formula and prove it.
2. Why is $0!=1$ and not $0$? Look at what would become of $1!$.
3. The keeper now also takes three steps at a time. Which rule gives the number of ways to step $n$, how many ground notes does it need, and how many ways are there to step $5$?

::: {.answers}
**Answers.** 1. $2,4,10,28,82$. They are one larger than $1,3,9,27,81$, so the guess is $a_n=3^n+1$. The start is right, $3^0+1=2$. The step: if $a_n=3^n+1$, then $3a_n-2=3^{n+1}+3-2=3^{n+1}+1$. 2. $1!$ is $1\cdot0!$. With $0!=0$ all factorials would be $0$. The product that has nothing in it must be the number with which one multiplies without a change, and this is $1$. 3. The last stride comes from one, two or three steps below, so one adds the three numbers before. This needs three ground notes, for $0$, $1$ and $2$: $1$, $1$, $2$. Then come $4$, $7$ and $13$, so there are $13$ ways to step $5$.
:::

## History notes

**The gentleman from Siam.** In 1883 a puzzle with discs on three pegs came out in Paris. Its author was given as a certain N. Claus of Siam, of the college of Li-Sou-Stian. The letters of Claus, put into another order, make Lucas, and the French mathematician Édouard Lucas was the man behind it. A story came with the puzzle: in a temple priests move $64$ golden discs by the same rules. This takes them at least $2^{64}-1$ moves. It is the same rule as for the lampshades, called sixty-four times.

*Source: "The Towers of Hanoi", MacTutor History of Mathematics Archive.*

**Rabbits behind a wall.** Leonardo of Pisa, whom we call Fibonacci, put a question into his book of calculation, the *Liber abaci*. A man puts a pair of rabbits in a place with a wall on all sides. Each pair brings another pair into the world every month, beginning with its second month. How many pairs are there after a year? In each month one has the pairs of the month before, and in addition a young pair for each pair that was there two months before. These are the two ground notes and the last stride of the keeper, only with ears.

*Source: J. J. O'Connor and E. F. Robertson, "Leonardo Pisano Fibonacci", MacTutor History of Mathematics Archive.*
