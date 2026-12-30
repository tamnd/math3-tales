---
title: The Scales That Could Change
form: 2
quote: "I have read the notes with care. Nothing in them says that I am not a sack of ginger."
by: "A whale, at Mr Edmund's counter"
---

Mr Edmund did not sleep that night, because somebody had subtracted one of his notes from another. At three in the morning he came down into the shop in his nightshirt, lit a candle, and laid the old notes on the left side of the counter and the changed ones on the right.

| | Old notes | | Changed notes |
|---|---|---|---|
| 1 | $x+y+z=12$ | 1 | $x+y+z=12$ |
| 2 | $2x+y+z=17$ | 2 | $-y-z=-7$ |
| 3 | $x+2y+3z=23$ | 3 | $z=4$ |

The day before, the children had found the weights from the notes on the right: ginger $x=5$, pepper $y=3$, coffee $z=4$. They had even asked the old notes, and the old notes had agreed. This comforted Mr Edmund until about midnight. Then he thought of something worse. What if the old notes had *two* answers, and one of them had been lost on the way? Or what if the changed notes let in an answer that the old ones would have sent home?

When the professor and the children arrived for breakfast, he was still standing there, and the candle had gone out by itself. How can one change every note and be sure that the answers stay exactly the same?

## What the scales allow

The professor did not begin with an answer. He began with a pair of scales whose beam was level, and he asked them all what one may do to such scales so that the beam stays level.

Oliver proposed to make everything three times as much, on the left and on the right. The beam stayed level. Alice took a second pair of scales, which was level too, and emptied its left pan into the left pan of the first one, and its right pan into the right. The beam sighed and stayed level, because equal weights had come to both sides. Mr Edmund, who trusted nobody, only let the two pairs of scales change places. This was allowed too.

![Figure 1. Three things that leave the beam level. The grey blocks are what was added.](figs/01-en.svg)

These are the three **row operations**: multiply a row by a number, add a multiple of another row to a row, and swap two rows. To take away a row two times is the second operation with the multiple $-2$: a minus lifts equal loads off both pans. A row may also be multiplied by $-1$, because two equal numbers stay equal when both change their sign. All the steps of the detective were of these three kinds.

So a true note stays true. Whatever fits all the old notes also fits all the new ones, and no answer was lost on the way. One of his two fears was gone, and Mr Edmund sat down on the edge of a chair.

## The way back

Could an answer have come in from outside? The professor took the changed notes and asked whether the old ones could be made out of them again. Alice tried. From note 2 she had taken away note 1 two times, so she added note 1 two times. The old note 2 lay on the counter, with all its numbers.

| Operation | Example | The way back |
|---|---|---|
| Multiply a row by $k$, where $k\ne0$ | row 2 times $3$ | row 2 times $\tfrac13$ |
| Add $k$ times another row | row 2 minus $2$ times row 1 | row 2 plus $2$ times row 1 |
| Swap two rows | row 2 and row 3 | the same swap again |

Now the same argument runs in the other direction. The way back consists of the same three operations, and they too leave true notes true. So whatever fits the changed notes also fits the old ones. Every answer of one side is an answer of the other side too, so both sides have the same answers. Two systems like these are called **equivalent**.

![Figure 2. Each step has a way back. So the old and the new notes have the same solutions.](figs/02-en.svg)

Mr Edmund ate an egg. It was his first meal since the subtraction.

## Oliver makes every note true

Oliver had listened to the first half of all this and not to the second. True notes stay true, he thought, and the shortest true note must be the best one. While the others were at breakfast, he multiplied every note by $0$. Then he read them aloud with great satisfaction: $0=0$, $0=0$ and $0=0$. Nobody has ever written notes that were so correct.

Then Mr Edmund wanted to look up the ginger in them. The notes had no objection to $5$ kilograms. They had no objection to $500$ either. A sack of ginger was allowed to be as heavy as a whale, and a sack of pepper could weigh less than nothing.

![Figure 3. Zero times a note is true, but it has no way back. Nobody can see what was in it.](figs/03-en.svg)

Nothing false had happened. But from $0=0$ no road leads back to $x+y+z=12$, for whatever we multiply zero by, zero remains. The old answer is still allowed, and with it everything else is allowed too. That is why the first operation has the condition $k\ne0$.

For the same reason the second operation says *another* row. If a row is taken away from itself, it also becomes $0=0$, and it is gone.

::: {.verse}
**The Whale in the Sack**

| Three notes lay on the counter,
|     Each with a sum to do,
| So Oliver took nought times each,
|     And every one was true.
|
| "Now may I be a feather?"
|     The ginger asked. "You may."
| "And may I be an elephant?"
|     "The notes have naught to say."
|
| A whale came in from Tuesday's sea
|     And said: "I'm ginger too."
| They looked it up. They had to nod,
|     For nought is nought. It's true.
:::

## The point that does not move

It helps to see the steps in a picture. With three unknowns this is difficult, so Alice took the slip with the tea and the cinnamon from the first morning: $x+y=10$ and $2x+y=16$. Its two lines cross at $(6,4)$.

She took away row 1 two times from row 2 and got $-y=-4$. Multiplied by $-1$, this is $y=4$, a level line. Then she took away this new row 2 from row 1 and got $x=6$, an upright line.

![Figure 4. The lines change, but their crossing stays at tea 6, cinnamon 4.](figs/04-en.svg)

In each step only one line turns, and it turns round the crossing, as a door turns round its hinge. It cannot do anything else. The crossing fits both old rows, so it fits every mixture of them, and the new line is such a mixture. At the end one line is upright and the other one is level, and the answer can be read from the axes.

## The tidy table

The last step was so pleasant that Alice wanted it for the three sacks too. After elimination the notes had the shape of a staircase. The exact name for this shape is **echelon form**: each row begins further to the right than the row above it, and rows with only zeros stand at the bottom. The first number other than zero in a row is its pivot.

Now she went on, from the bottom to the top. First she made each pivot a $1$. Then she used the pivots to remove the numbers *above* them.

![Figure 5. From the staircase to the reduced form. In the last step, row 3 and then row 2 are taken away from row 1, and its last number goes from 12 to 8 and then to 5.](figs/05-en.svg)

The result is the **reduced echelon form**: every pivot is $1$, and it is alone in its column. This table needs no back substitution any more. It says $x=5$, $y=3$, $z=4$ and nothing else.

## Two routes and one table

Oliver had to make up for the whale, so he solved the notes once more, but in his own order. He put note 3 at the top. His numbers were different from the beginning, and at the end there were even thirds in them. Alice was sure that he had made a mistake, and he was sure that she had. They compared their staircases, and not one row of hers was a row of his.

![Figure 6. Two staircases from the same notes. Below them, both routes end in the same reduced form.](figs/06-en.svg)

Nobody had made a mistake. The staircase depends on the route, because we may choose which row goes to the top. But both children worked with allowed operations, so both tables still have the same solution as the first notes. And the last table does nothing but name this solution. That is why it had to be the same for both.

The same is true for systems that have many solutions, but our reason does not reach so far, and we take it on trust here: a matrix can have many echelon forms, but it has only one reduced echelon form. This is useful for people who check each other. If two reduced forms are different, somebody has made a mistake.

## The note that knew nothing new

Under the candle lay a fourth note, which nobody had looked at: $3$ ginger, $2$ pepper and $2$ coffee, $29$ kilograms. Mr Edmund was delighted, because four notes surely know more than three. The children put it under the others and climbed down the stairs once more.

The fourth row became $0=0$. This time no one had multiplied by zero. The note itself was the reason. If you add note 1 and note 2, you get exactly $3x+2y+2z=29$. It only repeated what two others had said already, and elimination had found it out.

![Figure 7. Four notes, but only three pivots. The fourth note is the sum of the first two.](figs/07-en.svg)

The number of pivots is called the **rank**. It says how many facts are left when all repetitions are struck out. Because every route ends in the same reduced form, the rank does not depend on the route. Here it is $3$, and there are three unknowns, so nothing is left open. A fifth and a sixth note could only repeat what is known, or contradict it. If the fourth weighing had shown $30$, the last row would have been $0=1$, and at least one of the notes would have been wrong.

| What we see in the staircase | What it tells us |
|---|---|
| A row with a pivot | One more fact that the rows above do not contain |
| A row $0=0$ | One of the notes follows from the others |
| A row $0=1$ | The notes contradict each other |

So the row operations do more than find answers. They test a pile of notes before anybody believes it.

## The road so far

![Figure 8. The road from the old notes to the tidy table. Each step can also be walked backwards.](figs/08-en.svg)

::: {.verse}
**There and Back**

| A row may grow to twice its size,
|     But never shrink to nought.
| A row may lend to other rows
|     Whatever it has brought.
|
| Two rows may trade their places, too.
|     And since each step you take
| Can be walked back, no answer goes,
|     Whatever change you make.
:::

Mr Edmund went to bed at ten in the morning, with the shutters closed. He was sure of his notes now, but one thought still followed him up the stairs. The fourth note had turned into $0=0$, and it had done no harm, because three good notes were there without it. What if there had been only two notes, and one of them had said nothing new? What could one know then about the weights?

## The mathematical secret

> **Row operations:** (1) multiply a row by a number $k\ne0$; (2) add a multiple of *another* row to a row; (3) swap two rows.
>
> **Theorem.** Each row operation can be undone by a row operation. So systems that come from each other by row operations are **equivalent**: they have the same solutions.
>
> **Echelon form:** the pivot of each row stands to the right of the pivot above it, and rows of zeros stand at the bottom. **Reduced:** also, each pivot is $1$ and is the only number other than $0$ in its column. Each matrix has exactly one reduced echelon form.
>
> **Rank** $r$ of a matrix: the number of its pivots. For our notes,
>
> $$\left[\begin{array}{ccc|c}1&1&1&12\\2&1&1&17\\1&2&3&23\end{array}\right]\;\longrightarrow\;\left[\begin{array}{ccc|c}1&0&0&5\\0&1&0&3\\0&0&1&4\end{array}\right],\qquad r=3.$$

The sign $\ne$ means "is not equal to". The arrow means "becomes, after some row operations". The two tables are not equal, but they have the same solution. We count the pivots of $A$ in front of the fence.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Row operation | Two level pairs of scales stay level together | Change notes without making them false |
| The way back | Old notes on the left, new ones on the right, arrows in both directions | Be sure that no answer is lost and none is added |
| Equivalent systems | The lines turn, the crossing stays | Solve the easy system in place of the difficult one |
| Reduced echelon form | Two routes, one last table | Read the answer, and compare two calculations |
| Rank | The fourth note repeats the first two | Count how many notes say something new |

## Think about it

1. A pupil replaces row 1 by row 1 plus row 2, and then row 2 by row 2 plus the *new* row 1. Can both steps be undone? How?
2. Which of these are allowed: row 2 times $-1$, row 3 minus row 3, row 1 plus $\tfrac12$ times row 2, row 1 times $0$?
3. The three notes are $x+2y=5$, $2x+4y=10$ and $3x+6y=15$. What is the rank, and what do you learn about $x$ and $y$?

::: {.answers}
**Answers.** 1. Yes, in the opposite order. First take the row 1 of now away from row 2, then take row 2 away from row 1. 2. The first and the third. The other two make a row of zeros and have no way back. 3. The rank is $1$, because the second note is two times the first one, and the third is three times the first one. We only learn $x+2y=5$, and many pairs fit that.
:::

## History notes

**Two men called Jordan.** The method that goes on to the reduced form is called Gauss-Jordan elimination. This Jordan is not the famous mathematician Camille Jordan. He is the surveyor Wilhelm Jordan, and the method stands in the third edition of his handbook, of 1888. In the same year a man named Clasen described it too. In 1964 A. S. Householder wrote that the name of Jordan was an error, because this edition had been prepared after his death. In 1987 two others looked again. Jordan had been very much alive in 1888, and the germ of the idea was already in his second edition of 1877.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (G)", MacTutor, on Althoen and McLaughlin, 1987.*

**The bone-setter.** The word *algebra* comes from an Arabic word for putting broken pieces together again. In Spain an *algebrista* was a person who set broken bones. In the second part of *Don Quixote*, one of them looks after the unlucky Samson. Over the door of a barber one could once read "Algebrista y Sangrador", which means bone-setter and bloodletter. Our row operations also take a system apart, and the way back puts the pieces together again.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (A)", MacTutor.*
