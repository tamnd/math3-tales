---
title: The Detective Who Liked to Eliminate
form: 2
quote: "The ginger says to ask the pepper. The pepper says to ask the ginger. I have arrested the chair."
by: "Oliver, in his detective's notebook"
---

On the day Oliver became a detective, he arrested a sack of ginger. He tied a string round its neck, sat it on a chair and turned the lamp on it, for he had read somewhere that this was how one learned the truth. The ginger said nothing. Oliver wrote in his notebook that this was suspicious.

The trouble had begun with the second slip in the shop of Mr Edmund. It spoke of three kinds of goods, and the weight of one sack was unknown for each of them. There were three weighings.

| Note | On the scales | Weight |
|---|---|---:|
| 1 | 1 ginger, 1 pepper, 1 coffee | 12 kg |
| 2 | 2 ginger, 1 pepper, 1 coffee | 17 kg |
| 3 | 1 ginger, 2 pepper, 3 coffee | 23 kg |

"Three witnesses," said Oliver, "and every one of them saw the suspects only in company."

He was right about that. No note tells us the weight of one sack alone. How can we get a single sack out of its company, without a drawing and without luck?

![Figure 1. The three notes. G is ginger, P is pepper, and C is coffee.](figs/01-en.svg)

## Round and round

Let $x$, $y$ and $z$ be the kilograms of one sack of ginger, pepper and coffee. Oliver asked the ginger first. Take pepper and coffee away from $12$, said note 1, and the ginger is left: $x=12-y-z$. So he had to know the pepper. He looked at note 1 again, and it told him $y=12-x-z$. He put this into his line for the ginger, and when all had been added and taken away, there stood

$$x=x.$$

The ginger weighs as much as the ginger. He had put note 1 into note 1, and that is only the same sentence turned round. Something new can come only from comparing two *different* notes.

::: {.verse}
**The Ginger Under the Lamp**

| "What do you weigh?" he asked the sack.
|     It gave no sign, it made no sound.
| He wrote: *It will not answer back.*
|     And walked around it, round and round.
|
| "The pepper knows!" The pepper said:
|     "I weigh what ginger leaves for me."
| The ginger shook its knotted head:
|     "Go, ask the pepper. Ask all three."
|
| So round it went from ten to two,
|     From sack to sack, from chair to chair,
| Till all he knew was what he knew
|     Before he put the ginger there.
:::

## The same company goes away

Alice laid note 1 below note 2. She crossed out one pepper on both, then one coffee on both, and then one ginger on both. Nothing was left of note 1. On note 2 one single sack of ginger was still standing there.

![Figure 2. Note 2 without note 1. What is on both notes is crossed out, and only one sack of ginger is left over.](figs/02-en.svg)

The last ginger had the pepper and the coffee for company. The same company is on note 1, and it weighs the same there, although nobody knows how much. If we take note 1 away from note 2, on the left side and on the right side, the company goes away and one ginger is left: $17-12=5$ kilograms.

This is allowed because a true equation says that its two sides are equal. If we take equal amounts away from equal amounts, equal amounts are left. To make an unknown disappear in this way is called **elimination**.

But here we were lucky. Ginger was the only difference between the two notes. If Alice takes note 1 away from note 3, the ginger goes, but one pepper and two coffees stay, and they weigh $23-12=11$ kilograms together. No sack is alone. Luck will not help us with a hundred notes, so we need a plan that works each time.

## The table with a line in it

The plan needs a clean sheet. Alice left out the words and the letters, and she kept each unknown in its own column. Behind a line she put what the scales had shown. This table is called the **augmented matrix**, which only means "the matrix with one more column".

![Figure 3. The augmented matrix of the three notes. Each row is a note, and the last column is the weight on the scales.](figs/03-en.svg)

The last column must take part in everything that we do. Whoever takes three sacks from the left pan and forgets the right pan has a false note.

Now the plan. Row 1 has the task of removing $x$ from all the rows below it. In row 2 stands a $2$ in front of $x$, and in row 1 stands a $1$. So we take away row 1 two times. Such a number, here the $2$, is called the **multiplier**. In row 3 stands a $1$, so there we take away row 1 one time.

| | ginger | pepper | coffee | weight |
|---|---:|---:|---:|---:|
| Row 2 | 2 | 1 | 1 | 17 |
| 2 times row 1 | 2 | 2 | 2 | 24 |
| New row 2 | 0 | −1 | −1 | −7 |

A sack of minus one pepper cannot be bought in any shop, not even in this one. But the new note is still a true sentence. We took away one pepper and one coffee more than there were, and together they weigh $7$ kilograms. That is all it says.

Row 1 is finished, and nobody touches it again. Row 2 now does the same work for $y$. Below its $-1$ stands a $1$, so we add row 2 to row 3, and the $y$ disappears there too.

![Figure 4. Three steps to the triangle. The blue number is the one that removes the numbers below it.](figs/04-en.svg)

The number that does the removing in its column is called the **pivot**, after the pin on which a pair of scales turns. The pivots here are $1$, $-1$ and $1$. The multiplier is always the number that we want to remove, divided by the pivot. In the last step this was $1$ divided by $-1$, that is $-1$. To take a row away minus one times is to add it, and so we did.

A fraction does no harm. If $2x+4y=10$ stands above $3x+5y=14$, the multiplier is $3$ divided by $2$. One and a half times the upper row is $3x+6y=15$. We take it away from the lower row, and $-y=-1$ is left.

## Down the stairs and up again

What remains has the shape of a staircase, with only zeros below the steps. The other numbers fill a triangle, so it is called the triangular form, or the triangle for short. Read the last row: $0x+0y+1z=4$. The coffee stands alone at last. It weighs $4$ kilograms.

Now we go up. The second row says $-y-z=-7$. We know $z$, so $-y=-3$, and the pepper weighs $3$ kilograms. The first row says $x+y+z=12$, so the ginger weighs $12-3-4=5$ kilograms. This way back is called **back substitution**. At each step only one unknown is still missing, because the rows below have already given us all the others.

![Figure 5. Back substitution, from the bottom to the top. Each answer is put into the row above.](figs/05-en.svg)

Oliver was not satisfied. In his opinion, a case without a confession was not closed. So they asked the witnesses one last time, and they asked the *first* notes, not the changed ones:

$$5+3+4=12,\qquad 2\cdot5+3+4=17,\qquad 5+2\cdot3+3\cdot4=23.$$

This check costs almost nothing, and it finds a mistake in the calculation. It does not find a mistake of the scales. If Mr Edmund wrote $23$ where the scales showed $24$, all our work fits perfectly with a wrong note.

## Two at the same moment

Oliver untied the ginger, which was now cleared of all suspicion, and offered to make the method faster. Two people can subtract at the same moment! Alice took note 1 away from note 2, and he took note 2 away from note 1. Both worked from the old notes, and both finished in the time that one of them would have needed. They laid their results on the counter.

![Figure 6. Two subtractions at the same moment. The two new notes say the same thing, and one witness is lost.](figs/06-en.svg)

Alice had: one ginger weighs $5$. Oliver had: minus one ginger weighs minus $5$. The pepper and the coffee had disappeared from both notes. The professor looked over their shoulders and asked them how heavy the pepper was.

They searched for a long time. Two witnesses had copied from each other, and what the notes had said about the sum of pepper and coffee was gone for good. Now a pepper of $9$ kilograms and a coffee of $0$ would fit the note of Alice, the note of Oliver and note 3, although it does not fit the old note 1. So we do one step at a time, and each step uses the rows as they are *now*. The row that we subtract stays in the table unchanged. It keeps what it knew.

## A zero in the wrong place

The next slip looked just like this one, but its second weighing had $1$ ginger, $1$ pepper and $2$ coffees, and $16$ kilograms. Alice removed the ginger from rows 2 and 3, and then she stopped. Row 2 should now remove the pepper from row 3, and it had no pepper at all. There was a $0$ in the place of the pivot.

A zero cannot remove anything. We may take it away once or a thousand times, and the number below stays as it was. But row 3 has a pepper. The order of the notes on the counter means nothing, so Alice let the two rows change places. After this **row swap**, the triangle was ready.

![Figure 7. A zero in the place of the pivot. The two lower rows change places.](figs/07-en.svg)

What if there is no row below with a number other than zero in this column? Then no swap helps, and we do not get a single answer. What happens in that case is a tale of its own, and it is told in 2.4.

| Trouble | What to do | Why |
|---|---|---|
| The pivot is not $1$ | Divide by the pivot to get the multiplier | Then the two numbers cancel exactly |
| A $0$ in the place of the pivot | Swap with a row below | A zero removes nothing |
| Only zeros below, too | Stop, and read 2.4 | There is no single answer |
| Two steps change each other's rows | Do them one after the other | Else one note is lost |

This plan does not ask how many sacks there are. With five kinds of goods the staircase has five steps, and with a hundred kinds it has a hundred. So it can be left to a machine. An engineer who wants to know the forces in the beams of a bridge writes equations for the joints, and a computer builds the staircase.

![Figure 8. The staircase for five unknowns. The dots are any numbers, the blue cells are pivots, and below them are only zeros.](figs/08-en.svg)

## The road so far

![Figure 9. The road from the notes to the checked answer.](figs/09-en.svg)

The ginger went back to its shelf.

::: {.verse}
**The Rule of the Stairs**

| From both the pans take equal weight:
| The note stays true, the beam stays straight.
| The top note clears the first sack out,
| The next one turns the next about,
| And so you go from stair to stair
| Till one last sack is sitting there.
| Then up you climb, and, one by one,
| You name the rest, and you are done.
| But ask the *first* notes, old and plain,
| If what you found fits them again.
:::

Mr Edmund had watched everything, and he had become pale. The notes on the counter were no longer his notes. There were zeros in them, and sacks of less than nothing, and two of the three weighings had never stood on his scales. The answer had come out of the changed notes. How can we be sure that the change of the notes has not changed the answer?

## The mathematical secret

> **Augmented matrix:** the table $[A\mid\mathbf b]$, that is, $A$ with the right side $\mathbf b$ as one more column.
>
> **One step of elimination:** if the pivot $p$ stands in row $j$ and the number $q$ stands below it in row $i$, replace
>
> $$\text{row }i\;\longrightarrow\;\text{row }i-\frac qp\cdot\text{row }j.$$
>
> This makes a $0$ in the place of $q$. If a $0$ stands in the place of the pivot, first swap with a row below that has a number other than $0$ in this column.
>
> **Triangular form:** if a system with $n$ equations and $n$ unknowns gets $n$ pivots in this way, back substitution from the last row to the first gives exactly one solution.

The arrow means "becomes". In our notes, the first step had $p=1$ and $q=2$ with $j=1$ and $i=2$: row 2 became row 2 minus two times row 1. The line in $[A\mid\mathbf b]$ is only a fence, so that we do not take the weights for sacks.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Elimination | The same company goes from both notes | Remove an unknown whose value we do not know |
| Augmented matrix | The table with a fence before the weights | Work without letters, and never forget the right side |
| Pivot and multiplier | One row clears the column below it | Know which row to take away, and how many times |
| Back substitution | Down the stairs, then up again | Find all unknowns, one after the other |
| Row swap | Two notes change places on the counter | Get rid of a zero in the place of the pivot |
| Check | Ask the first witnesses | Find mistakes of the calculation |

## Think about it

1. Solve $x+y=7$, $3x+y=15$ with one step of elimination and back substitution. What is the multiplier?
2. Oliver takes 2 times note 1 away from note 2, but he forgets the last column. What does his new note say about the pepper and the coffee, and how do you see that it is false?
3. In the triangle of Figure 4, Mr Edmund changes the $12$ in the first row to $13$. Which weights change?

::: {.answers}
**Answers.** 1. The multiplier is $3$. The second row becomes $0x-2y=-6$, so $y=3$ and $x=4$. 2. It says $-y-z=17$, so pepper and coffee would weigh minus $17$ kilograms together. The last column shows that he forgot: two times $12$ was never taken away. 3. Only the ginger, which becomes $6$. In back substitution the first row is used last, so the coffee and the pepper are already known.
:::

## History notes

**Rods on a counting board.** The method of this tale is in the eighth of the *Nine Chapters on the Mathematical Art*, a Chinese book that is about two thousand years old. The unknowns there are not sacks but sheaves of good, middle and poor grain. The numbers were laid with small counting rods on a table with squares, and each column was one equation. Then a multiple of one column was taken away from another, until a triangle was left. It is our staircase, turned on its side.

*Source: J. F. Grcar, "How Ordinary Elimination Became Gaussian Elimination", Historia Mathematica 38, 2011.*

**A bee and a wrong name.** Around 1670, Isaac Newton noted that the textbooks of algebra had left this rule out: "Though this bee omitted by all that have writ introductions to this Art, yet I judge it very propper & necessary to make an introduction compleate." (The "bee" is the word "be".) Today the method is called Gaussian elimination. Gauss himself called it the common elimination, for it was old when he was young. His name came to it only after the Second World War, by a misunderstanding.

*Source: J. F. Grcar, "How Ordinary Elimination Became Gaussian Elimination", Historia Mathematica 38, 2011.*
