---
title: Good Enough before the Boat Leaves
form: 2
quote: "I left at six. Nobody had told me that the sum was not finished."
by: "The six o'clock boat"
---

At half past five the sack was on the boat, the boat was out in the harbour, and the night sorter was on the quay without the sack.

There were a thousand letters in it. On land nobody had looked at them, and the way to the boat had been wet. Each damaged letter would need a new envelope before it reached the next port. New envelopes come in boxes of a hundred, and a rowing boat stood ready to take the boxes across. But how many boxes? The boat would leave at six o'clock.

The boat had a lamp, and the night sorter had one too, for the door of the sorting room opens on the quay. So it was possible to ask. The crew had gone through the sack and written down the faults of every letter, and so they could soon signal back a number. There was only one difficulty, and it was the signal book of the harbour. It has a sign for "How many letters have all of the following faults?", and it has no sign for "at least one".

![Figure 1. The boat can answer, but it understands only one kind of question.](figs/01-en.svg)

There are five faults: wet, torn, paw prints, no stamp and smudged ink. That makes $5$ questions about one fault, $10$ about two at a time, $10$ about three, $5$ about four and $1$ about all five, together $31$ questions. Each question and its answer took one minute. Whoever begins at half past five and asks $31$ questions is finished at one minute past six.

## A sum that stops too soon

The rule of 5.2 counted the sound letters. The damaged ones are all the others, so for them the signs are the other way round. We write $S_1$ for the answers about one fault, added up, $S_2$ for those about two faults, and so on. Then the number of damaged letters is

$$S_1-S_2+S_3-S_4+S_5$$

If the sum is broken off early, what remains is a **partial sum**. The night sorter went to the lamp and Oliver kept the list. By five minutes to six they had asked $25$ questions, and then the rowing boat had to go.

| Time | Asked | Added up | Sum so far |
|---|---|---:|---:|
| 5:35 | one fault | $S_1=608$ | 608 |
| 5:45 | two faults | $S_2=307$ | 301 |
| 5:55 | three faults | $S_3=113$ | 414 |

![Figure 2. Three sums in twenty-five minutes. Two steps are missing.](figs/02-en.svg)

Oliver thought that a sum without its end was worth as much as a bridge without its end. What do you think? Is there anything to be learned from $608$, $301$ and $414$? And how many boxes would you send?

::: {.verse}
**Questions by Lamp**

| "How many wet?" The lamp goes blink.
|     The boat blinks back a number.
| A seagull wakes, and stops to think,
|     And settles back to slumber.
|
| "How many wet, and torn as well?"
|     The water's growing colder.
| Blink, blink. There goes the harbour bell,
|     And we are one sum older.
:::

## What happens to one letter

Alice had not been idle for those twenty-five minutes. She did what had helped in 5.2, and asked one letter how often it had been counted.

Take a letter with three faults. It stands on three lists with one fault, so after the first step it has been counted $3$ times. It stands on three lists with two faults, and after the second step it is $3-3=0$ times. After the third step it is $3-3+1=1$ time, and there it stays. Once is right, for it is one damaged letter.

She did this for each number of faults:

| Faults of the letter | After step 1 | Step 2 | Step 3 | Steps 4 and 5 |
|---:|---:|---:|---:|---|
| 1 | 1 | 1 | 1 | 1, 1 |
| 2 | 2 | 1 | 1 | 1, 1 |
| 3 | 3 | 0 | 1 | 1, 1 |
| 4 | 4 | −2 | 2 | 1, 1 |
| 5 | 5 | −5 | 5 | 0, 1 |

Read down the columns. After step 1 no letter is counted less than once. After step 2 none is counted more than once. After step 3 none is counted less than once. In one step the errors of all the letters go in the same direction, and none can cancel another. If all of them are counted at least once, then the sum is at least as great as the number of damaged letters. If all of them are counted at most once, it is at most as great.

So the first partial sum is too great or just right, the second too small or just right, and so on in turn. But this table ends at five faults. Is it always so?

## The row above

Look at the letter with four faults. The table says that it is counted $4$, $-2$, $2$ and $1$ times after the first four steps. It should be counted once. So first it is $3$ too many, then $3$ too few, then $1$ too many, and then it is right. Where do these numbers $3$, $3$, $1$, $0$ come from?

The letter stands on $4$, $6$, $4$ and $1$ lists. We put a $1$ in front, for the one time that it should be counted, and get the row $1$, $4$, $6$, $4$, $1$ of Pascal's triangle. Now we can write down after each step how much is still missing:

$$\begin{aligned}1&=1\\1-4&=-3\\1-4+6&=3\\1-4+6-4&=-1\\1-4+6-4+1&=0\end{aligned}$$

The $-3$ means three too many, and the $3$ means three too few. Without their signs the numbers are $1$, $3$, $3$, $1$ and at the end $0$. That is the row above in the triangle.

Figure 3 shows why. In the triangle each number is the sum of the two above it: $4=1+3$, $6=3+3$. So $1-4$ is $1-(1+3)$, and only $-3$ remains. Then comes $6=3+3$. The first $3$ cancels the $-3$, and the second $3$ remains. In each step the old remainder is cancelled, and the next number of the row above is left standing, with the sign of the step.

![Figure 3. Each number is split into the two above it. Everything cancels but the last piece.](figs/03-en.svg)

In the same way a letter with $m$ faults is counted too often after steps $1$, $3$, $5$ and too seldom after steps $2$, $4$, unless it is already right. After step $t$ the error is the number $\binom{m-1}{t}$ from the row above. For our letter with $m=4$ and $t=2$ this is $\binom32=3$. The number is $0$ when $m$ is not greater than $t$, so a letter with few faults is soon counted right.

These statements about unfinished sums are called the **Bonferroni inequalities**.

## The boots on the chalk line

What do the three sums say now? At most $608$ letters are damaged. At least $301$ are. At most $414$ are. Alice drew a chalk line on the floor, and the night sorter put one boot on $301$ and the other on $414$. The truth had to be between them. Euclid came, looked at the place, and lay down in it.

![Figure 4. The boxes stand at the hundreds. Whatever the truth is, it lies between the boots.](figs/04-en.svg)

For the number of boxes that is enough. Three boxes are too few, since at least $301$ envelopes are needed. Five boxes are certainly enough, since no more than $414$ are. Four would have been a gamble. At five minutes to six the rowing boat went off with five boxes.

The night sorter went on asking all the same, because he wanted to know the end. At six he had the answers about four faults, $S_4=27$, and the fourth sum was $414-27=387$. Then the big boat blew its whistle and left. The last answer, $S_5=3$, came at one minute past six from a lamp that was already moving away. So

$$414-27+3=390$$

There were $390$ damaged letters. Four boxes would have been enough, but at five minutes to six nobody could know that. The boat had $110$ envelopes too many, and to this day the crew write a great many letters.

![Figure 5. All five sums. They lie above the true number and below it in turn.](figs/05-en.svg)

## When nearer is not promised

In our sack each sum came nearer to the truth than the one before. The rule does not promise this. It only tells us whether a sum may be too great or too small.

Suppose that ten letters had come through a hailstorm and each of them had all five faults. Then $S_1=50$, $S_2=100$, $S_3=100$, $S_4=50$ and $S_5=10$, and the sums are $50$, $-50$, $50$, $0$, $10$. At most fifty of ten letters are damaged, says the first. At least minus fifty, says the second. Both are true, and nobody can do anything with them. An unfinished sum is worth something when few letters have many faults. In our sack only $15$ of the thousand letters had more than three, and so the third sum was wrong by only $24$.

![Figure 6. Ten letters with five faults each. The true number is 10, and the second sum is further away from it than the first.](figs/06-en.svg)

The ten envelopes of 5.3 were a case of the good kind. There we counted the ways without a fault, so the lists with one fault have a minus there, and the share was $1-1+\frac12-\frac16+\cdots$. The rule is the same: after a plus the sum is too great or right, after a minus too small or right. If we stop after $\frac12$ and after $-\frac16$, we see that the share lies from $\frac13$ to $\frac12$, for every number of letters from three on. Two parts more, and it lies from $0.3667$ to $0.3750$, from five letters on.

The very first sum is used most often, because it needs no pairs. After five minutes the night sorter knew already that seven boxes would do, for $608$ is less than $700$. With chances it is the same. Two alarm bells each ring by mistake on one night in ten. Then there is a false alarm on at most two nights in ten, and on fewer if both sometimes ring in the same night. This is called the **union bound**, or Boole's inequality.

## The road so far

![Figure 7. From the signal book to the boots on the chalk line.](figs/07-en.svg)

The night sorter rubbed the chalk line away with his sleeve and said, more to himself than to anybody:

::: {.verse}
**Too Many, Too Few**

| Add the lists, and you're too high.
| Take the pairs, and now you lie
| Far too low. Then threes come in:
| High again, but wearing thin.
| When the boat puts out to sea,
| Where then must the answer be?
| In between the last two. So
| Five full boxes had to go.
:::

Then he made tea, put paper and pencils on the long table, and invited everybody to try all this for themselves. For one question had been left lying since the evening with the lamp. The number for ten letters could be made out of the number for nine, in a single line. Is there always such a step from one number to the next? But first there is some leftover paper to be used up.

## The mathematical secret

> There are some things and some faults. For a group of faults, count the things that have all the faults of the group. $S_j$ is the sum of these counts over all groups of $j$ faults.
>
> **Bonferroni inequalities:** let $D$ be the number of things with at least one fault. Then $D\le S_1$, and $D\ge S_1-S_2$, and $D\le S_1-S_2+S_3$, and so on in turn. After a plus the partial sum is at least $D$, after a minus it is at most $D$.
>
> **The reason:** a thing with $m\ge1$ faults is counted, after $t$ steps, too often or too seldom by exactly $\binom{m-1}{t}$. All the errors of one step have the same sign.
>
> **The union bound:** the chance that at least one of several events happens is at most the sum of their chances. This is $D\le S_1$, divided by the number of all cases.

How to read the signs: $D\le S_1$ means that $D$ is at most $S_1$, and $D\ge S_1-S_2$ means that $D$ is at least $S_1-S_2$. $\binom{m-1}{t}$ is the number of choices of $t$ things out of $m-1$, and it is $0$ if $t$ is greater than $m-1$. An event is something that may happen or not, and its chance is a share of equally likely cases.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Partial sum | The sum at five minutes to six | Stop, and still know something |
| Too many, too few | Two boots on a chalk line | Shut the truth in between two numbers |
| The row above | Each number is split into two | Know the error of each letter |
| Not always nearer | Ten letters from the hailstorm | Do not trust a sum only because it is long |
| The union bound | $608$, before the second question | A quick answer that is never too small |

## Think about it

1. A hundred letters have the sums $S_1=45$ and $S_2=8$, and nothing more was asked. What do you know about the number of damaged letters? And about the sound ones?
2. No letter in a sack has more than two faults. After which step can one stop, and why?
3. Twenty-three people are in a room. There are $253$ pairs, and for each pair the chance of having the same birthday is $\frac1{365}$, if all days are equally likely. What does the union bound say about the chance that some pair has the same birthday?

::: {.answers}
**Answers.** 1. At most $45$ and at least $45-8=37$ letters are damaged. So at least $55$ and at most $63$ are sound. 2. After step 2. A letter with one or two faults is counted exactly once from then on, and $S_3$ and all later sums are $0$. 3. The chance is at most $\frac{253}{365}$, which is about $0.69$. This is true but not sharp. The exact chance is about $0.51$, and the volume P1 calculates it. The bound says nothing about how much smaller the chance is.
:::

## History notes

**A pianist finds an error.** Carlo Emilio Bonferroni studied the piano and conducting at the conservatory of Turin, until his father had him enrol in mathematics. While still a student he found an error about tossing coins in a book by the famous Émile Borel. He wrote to Borel and got no answer, but in the second edition the error was gone. In 1935 and 1936 he published the inequalities that carry his name. The first of them, our union bound, had already been noted by George Boole.

*Source: J. J. O'Connor and E. F. Robertson, "Carlo Emilio Bonferroni", MacTutor.*

**The salmon that was asked its opinion.** In 2009 four scientists put a salmon into a brain scanner and showed it photographs of people. The salmon was dead at the time. All the same, $16$ of $8064$ small points in the picture lit up as if it were thinking. Each point had been asked separately, and at each one there was a small chance of a false alarm. When the scientists allowed for the number of questions, not one point was left. A small chance for each question can be a great chance for all of them together, and the sum of the chances says how great at most.

*Source: C. M. Bennett, A. A. Baird, M. B. Miller and G. L. Wolford, "Neural correlates of interspecies perspective taking in the post-mortem Atlantic Salmon", poster, 2009.*
