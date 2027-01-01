---
title: Chance from a Rule
form: 2
quote: "Since we have the machine, no guest quarrels with another about the chairs. They all quarrel with the machine."
by: "Bodmur, keeper of the hotel"
---

One of the eight chairs at the breakfast table wobbled, and Oliver had now sat on it four mornings in a row. He began to take it personally.

The hotel belonged to Bodmur, a sad and friendly man with more rooms than he could count. In the hall, between the umbrellas and a stuffed pheasant, stood a small brass machine with a crank and a dial. Each guest who came down to breakfast turned the crank once and took the chair whose number the dial showed. The chairs had the numbers $0$ to $7$, and the wobbly one was number $5$. In this way nobody could blame anybody. It was chance, Bodmur said, and everybody knows that one cannot argue with chance.

![Figure 1. The breakfast table. The arrows show in which order the machine fills the chairs. Chair 5 wobbles.](figs/01-en.svg)

Alice had written down the chairs of the four mornings, and she put the list beside the marmalade. On each morning it was the same row: $1,6,7,4,5,2,3,0$. Oliver always came down as the fifth. So where was the chance?

## Under the lid

In the evening, after the gong, when all doors of the town are shut and one has time for such things, Professor Abel took a screwdriver out of his waistcoat and opened the machine. There was no luck in it. There was a wheel that multiplied by five, a peg that added one, and a wheel with eight teeth that dropped every full eight and kept what was left over. The number on the dial was all that the machine knew. When somebody turned the crank, it made the next number out of this one.

![Figure 2. One turn of the crank. The 6 on the dial becomes 31, three full eights drop out, and 7 is left.](figs/02-en.svg)

| On the dial | Times 5, plus 1 | Full eights that drop out | Left over |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 1 | 6 | 0 | 6 |
| 6 | 31 | 3 | 7 |
| 7 | 36 | 4 | 4 |
| 4 | 21 | 2 | 5 |

At breakfast nobody had seen through this. The row $1,6,7,4,5,2,3,0$ does have a trace of order, for odd and even numbers take turns in it, but who looks at a list of chairs in that way? And the eighth guest leaves the dial on $0$, so on the next morning everything begins again from $0$. The machine had nothing against Oliver.

The number that the machine keeps is called its **state**. The number with which one starts it is the **seed**, or the start. A rule that makes a long row out of a start, a row that looks like chance, is called a **pseudorandom number generator**. *Pseudo* is Greek and means that something only pretends.

## No longer than the wheel

Oliver wished for a machine that never repeats itself. Bodmur had a drawer with other wheels and pegs, and they tried them, always with eight teeth and always from $0$.

| Rule | What the dial shows, from 0 on | How many numbers go round |
|---|---|---:|
| times 5, plus 1 | 0, 1, 6, 7, 4, 5, 2, 3, 0, ... | 8 |
| times 5, plus 2 | 0, 2, 4, 6, 0, 2, ... | 4 |
| times 3, plus 1 | 0, 1, 4, 5, 0, 1, ... | 4 |
| times 4, plus 1 | 0, 1, 5, 5, 5, 5, ... | 1 |

With the last rule the machine walks two steps and then stays on the wobbly chair for good. This cannot be avoided altogether. The dial has only eight numbers. Look at nine states, one after the other. Two of them must be the same number, because nine things do not fit into eight boxes with one in each. And after the same number the same rule does the same thing. So from the second visit on, the row repeats what came after the first. The length of the part that goes round is called the **period**, and it is at most the number of states.

![Figure 3. Four rules on eight numbers. Each arrow is one turn of the crank. Each way ends in a ring.](figs/03-en.svg)

This holds for every machine that has only finitely many states and moves by a fixed rule, however clever the rule is. Nobody can get rid of the ring. One can only make it so long that no evening reaches its end.

::: {.verse}
**The Machine with Eight Numbers**

| It multiplied, it added one,
|     It threw the eights away,
| And what was left when that was done
|     Was who sat where that day.
|
| It has eight numbers and no more,
|     So somewhere down the line
| It shows a number shown before,
|     At latest number nine.
|
| From there it takes the road it took,
|     The same from stop to stop.
| It passes for chance with all who look
|     At nothing but the top.
:::

## A number between 0 and 1

So the professor put in a larger wheel. It had $2\,147\,483\,647$ teeth, which nobody counted, and the new rule was: times $16\,807$, plus nothing, and drop the full turns of the wheel. With this wheel one never starts on $0$, because $0$ would stay $0$ for ever. From every other start the machine visits all the other states, $2\,147\,483\,646$ of them, before it comes back. We do not prove this here. A computer has checked it, and the last page says more about this wheel. With one turn in each second the ring lasts for $68$ years.

A guest needs no chair with the number $492\,536\,328$. For that reason one divides the state by the number of teeth, and the result always lies between $0$ and $1$. The professor chose the start $2100$, because the gong strikes at nine in the evening, at 21:00.

| Turn | State | State divided by 2 147 483 647 |
|---:|---:|---:|
| 1 | 35 294 700 | 0.0164 |
| 2 | 492 536 328 | 0.2294 |
| 3 | 1 656 089 158 | 0.7712 |

The first line can be checked with a pencil: $2100\cdot16\,807=35\,294\,700$, and that is less than one turn of the wheel. From now on such a number is called a **fair number**. It should fall into each piece of the line from $0$ to $1$ with a chance as large as the piece is long. A fair number below one half comes with the chance $\frac12$, and one between $0.2$ and $0.3$ with the chance $0.1$. If Bodmur wants a chair, he multiplies by eight and takes the whole part. The number $0.2294$ gives $1.835$, and that is chair $1$.

## The stripes

But is a long ring enough? Alice did not believe it, and she asked for two medium wheels with $1021$ teeth. The first multiplies by $10$, the second by $65$. Both visit all $1020$ numbers from $1$ to $1020$ before they come back.

Over the whole ring, neither machine likes one part of the line better than another. That is as much as one can ask of single numbers.

Then she looked at two neighbours in the row. She let each number say how far to go to the right, and the number after it how far to go up, and she made a dot. After $1020$ turns the first machine had drawn ten stripes.

![Figure 4. Each dot is a number and its successor. On the left the rule times 10, on the right the rule times 65.](figs/04-en.svg)

One can see why. The numbers of the first machine begin like this:

| State | 37 | 370 | 637 | 244 |
|---|---:|---:|---:|---:|
| Divided by 1021 | 0.03624 | 0.36239 | 0.62390 | 0.23898 |

To multiply by ten means to move the decimal point, and to drop full turns means to throw away the digit in front of it. So each number tells the next one nearly all its digits. If you see $0.03624$, then you know that $0.3624$ comes next. For chance numbers this must not happen: the second number of a pair should not care about the first. In the picture the next number is ten times this number, minus $0$, or minus $1$, up to minus $9$. As long as the same whole number is taken away, each small step to the right goes with a step up that is ten times as large, and such dots lie on one straight line. So there are ten lines.

The second machine makes lines too, $65$ of them. They are very steep, $65$ steps up for each step to the right, and they lie so near to each other that the eye does not find them. The slanted rows that one does see on the right of Figure 4 are other rows: their dots belong to many different lines. The large machine has $16\,807$ such lines, and no pencil is thin enough to draw them apart. A good rule still has a pattern. It is only too fine for the question that we ask.

## The same evening twice

Oliver saw that the small machine for the chairs could be started on another number than $0$. He tried them all, and with the start $5$ the wobbly chair went to the eighth guest. He called this start the fairest of all. The professor asked whether he would have called it so if he usually came down as the eighth.

If the start decides everything, then whoever tries many starts and keeps the one that pleases him has not asked chance any more. So a rule was painted on the wall above the pheasant: *First the start is written down, then the crank is turned.* The start of the evening was to be $2100$.

![Figure 5. The first eight numbers from the start 2100, once more from 2100, and from the start 2101. Where two dots would cover each other, one stands higher; the height means nothing.](figs/05-en.svg)

With this rule the thing that had annoyed Oliver becomes useful. From the same start comes the same row, number for number. If somebody finds a mistake in the sums, one can play the evening again and see whether the mistake is gone. And if Bodmur wishes to compare two ways to serve the tea, he can give both of them the same luck. But one evening stays one evening, also when it is played twice. Whoever wants to know what usually happens needs more turns, or other starts, and he reports all of them.

What have we now? We have a machine without any chance in it. Somebody who knows the rule and the state can say each coming number, so it is no good for locks and secrets. For our games we make an assumption, and we say it aloud: we calculate as if its numbers were fair and as if no number told anything about the others. The stripes have shown how such an assumption can be wrong. How to test it is the subject of the last evening in this chapter.

## The road so far

![Figure 6. From the wobbly chair to a fair number.](figs/06-en.svg)

Bodmur no longer cared about chairs. He had looked at $0.2294$ for a long time, and it had made him think of tea. In his house the tea comes whenever it comes. Many guests wait for a short time, and a few wait very long. Now he wanted to rehearse such an evening before the guests arrive. But the machine likes all numbers equally well, and a waiting time does not. How can one make a waiting time for tea out of $0.2294$?

## The mathematical secret

A machine has a finite set of states. A fixed rule $f$ takes the state $x$ to the next state $f(x)$, and an output rule makes the number $u$ out of the state.

> **The machines of this tale:** with whole numbers $a$ (times), $c$ (plus) and $m$ (the teeth of the wheel)
>
> $$x_{k+1}=(a\,x_k+c)\bmod m,\qquad u_k=\frac{x_k}{m}.$$
>
> **Every one repeats:** a machine with $N$ states has, from each start, a run-in and then a ring, and together they have at most $N$ states.
>
> **The same start gives the same row.** One start is one sample. It is written down before the result is known.
>
> **An assumption, not a theorem:** we calculate as if $u_1,u_2,\dots$ were independent and uniform on the interval from $0$ to $1$.

Read $x_k$ as "the state after $k$ turns", and $\bmod\,m$ as "keep what is left over when all full $m$ are taken away". *Uniform* means that each piece of the interval has a chance as large as its length, and *independent* means that no number tells anything about the others. The number $u$ can never be $1$, since a remainder is always smaller than $m$. A rule with $c>0$ can give the number $0$, and a formula that takes the logarithm of $u$ must then skip this number. One should also use far fewer numbers than the period, because after it the same ones come again.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| State and rule | The dial and the crank | To make a row of numbers without any chance |
| Period | Nine states on eight numbers | To know that every machine repeats |
| Fair number | The state divided by the teeth | To make every other kind of chance from it |
| Pairs | Ten stripes | To find what a single number does not show |
| Start | 2100 on the wall | To repeat a calculation, and not to choose a result |

## Think about it

1. A wheel has eight teeth, and the rule is times $3$, plus $5$. Write down the row from the start $0$. How long is the period?
2. A machine keeps numbers from $0$ to $99$. It squares its number, and keeps the last two digits of the result. What happens from the start $4$, and what from the start $10$?
3. Oliver calculates a result with the start $1$, does not like it, and takes the starts $2,3,4,\dots$ until he likes it. All of them are good starts. What is wrong?

::: {.answers}
**Answers.** 1. The row is $0,5,4,1,0,\dots$, so the period is $4$. 2. From $4$ come $16$, $56$ ($256$), $36$ ($3136$), $96$ ($1296$), $16$, and so on: one number of run-in and then a ring of four. From $10$ comes $00$, and there it stays. 3. The result that he shows is the one that he was looking for, and it says more about his wish than about the question. He should choose the start before he sees anything, or show all the results.
:::

## History notes

**A state of sin.** In 1951 a talk by John von Neumann about random digits was printed, in the words of George Forsythe. It says that anyone who considers arithmetical methods of producing random digits is, of course, in a state of sin. Von Neumann used such methods all the same. In a calculation one must be able to repeat something that was done before, he said, and new random numbers would make this impossible. He called the methods cooking recipes, which should be judged by their results. As a recipe he suggested to square a number with many digits and to take the middle ones.

*Source: John von Neumann, Various Techniques Used in Connection with Random Digits, National Bureau of Standards, Applied Mathematics Series 12, 1951, pages 36 to 38, mcnp.lanl.gov.*

**The wheel of the professor.** Stephen Park and Keith Miller looked at more than 50 textbooks on computer science that contained a program for random numbers, and they reported in 1988 that most of these programs were not satisfactory. As a least standard they proposed the rule with $16\,807$ and $2\,147\,483\,647$. The large wheel had been suggested by Derrick Lehmer, and the multiplier in 1969 by Lewis, Goodman and Miller. They also gave a test for the builder: with the start $1$ the state after $10\,000$ turns must be $1\,043\,618\,065$. Our large machine passes it.

*Source: Stephen K. Park and Keith W. Miller, Random Number Generators: Good Ones Are Hard to Find, Communications of the ACM 31 (10), 1988, pages 1192 to 1201.*
