---
title: When Both Guesses Are the Same
---

::: sofar
**The story so far.** On Monday Oliver and Alice found a trick. If each number grows out of the numbers before it, one guesses a power, and then a second one, and mixes the two until the start is right. Now the form of the town hall has a number, and Edmund is so happy that he has ordered a sample board: all the paths of six steps, with little stones of any length. The little stones are in the cellar. Oliver is to carry them up.
:::

The board was already leaning on the wall when they came on Tuesday, and it was as high as a door. In front of it stood a pot on a small flame, and in the pot was glue.

"This is good glue," said Edmund. "It holds for ever. But once it's warm, it stays soft for one hour. After that you can walk on it." He stirred. "So before I pour it, all the stones have to be up here. All of them! If one is missing, I've got a board with a hole in it, and the mayor looks at the hole."

"How many are there?" asked Oliver.

"All that we need," said Edmund.

The stairs to the cellar have forty-one steps. Oliver had counted them, down and up. He sat down on the top one. "I'm not going before I know the number," he said.

"There can't be many," said Edmund. "A path has two or three stones in it. Say, twenty paths. Fifty stones. Sixty!"

## Each path has two children

On the counter there was a handful of the little stones for a try. They come in six lengths, and each length has its own colour. The short one is as long as the end of a thumb.

They began with a board for paths of one step. It has one path with one stone. For two steps there are two paths, one with two short stones and one with a long one, so that is three stones. For three steps there are four paths. Alice laid them under each other, and Oliver counted the stones. "Eight," he said.

"Look how they come," said Alice. She took a path of two steps and put a short stone at the end of it. Then she took the same path once more and did not put on anything. She only changed its last stone for one that was a step longer. "You can always do both. Each path has two children."

"And nobody has two mothers," said Oliver. He tried it. If the last stone is short, one takes it away. If it is longer, one makes it a step shorter. Either way there was just one path from which it could have come. "So the paths double. One, two, four, eight, sixteen, thirty-two."

"Thirty-two," said Edmund. "That's a nice full board." He stirred a little more slowly.

![Figure 1. Each path has two children. The one gets a short stone at the end, and in the other the last stone grows by one step.](figs/3-children.svg)

"And the stones?" asked Alice.

"The child with the longer stone has as many as its mother," said Oliver. "The other one has one more. So all the stones twice, and then one more for each path." He counted on the counter with his finger. "Eight twice is sixteen, and four paths. Twenty. Then forty-eight. Then a hundred and twelve."

| steps | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| paths | 1 | 2 | 4 | 8 | 16 | 32 |
| stones | 1 | 3 | 8 | 20 | 48 | 112 |

"A hundred and twelve!" said Edmund.

"I think so," said Oliver.

He did not get up from the stairs. He was thinking of the column clerk. She is the most careful person in the town, and yesterday two digits had changed places on her sheet, and all the lines under them were wrong. In the night he had dreamt of it. In the dream he had come up out of the cellar for the last time, the glue was poured, and there was one stone too few.

"I want one line that I can check," he said. "Like yesterday."

## The trick does not work

"For yesterday's trick each number must come out of the numbers before it," said Alice. "Only stones. But here you always need the paths too."

She looked at the table for some time and drew a small line under each pair of neighbours. "Twice 3 is 6, and it's 8, so there are 2 over. Twice 8 is 16, and there are 4 over. Twice 20 is 40, and there are 8 over. What's over is the paths, and they double." She looked up. "So what's over now is twice what was over before. I don't need the paths!"

She wrote it down. On the left is what is over now, and on the right is twice what was over one step before.

$$s_n - 2s_{n-1} = 2\,(s_{n-1} - 2s_{n-2})$$

"That's four times the last one, less four times the one before," said Oliver. "Four times 8 less four times 3 is 20. It's right!"

$$s_n = 4s_{n-1} - 4s_{n-2}$$

Now it was like Monday. Oliver lay down on the floor and guessed a power. The number times itself had to be four times the number, less four. "Two," he said at once. "Four is eight less four. And the other one?"

They looked for the other one. One gives 0, and it should be 1. Three gives 8, and it should be 9. Four gives 12, and it should be 16. Minus one gives minus 8. Alice tried it a little on this side of the two and a little on that side, and it was always a little too small.

"The other one is also two," said Oliver.

"Then you've got a spare one," said Edmund. "I like that."

But it was no good. Oliver mixed. He took the doubling line three times and the other doubling line five times, and that was the doubling line eight times. Whatever he took, each number was twice the one before it. The stones begin with 1 and 3. And 3 is not twice 1.

"On Monday we had two numbers to get right and two lines to do it with," said Alice. "Now we've got two numbers and one line."

The glue made a small noise. Edmund turned the flame down.

## What is missing

Oliver stayed on the floor. When one has only one tool, he thought, one can at least hold it against the thing and see where it does not fit. He wrote the stones in one row and the doubling line under it, and then he divided, each number by the one under it.

| steps | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| stones | 1 | 3 | 8 | 20 | 48 | 112 |
| doubling | 2 | 4 | 8 | 16 | 32 | 64 |
| divided | ½ | ¾ | 1 | 1¼ | 1½ | 1¾ |

Do you see it? Read the last row aloud before you go on, and say what comes next.

"A half, three quarters, one," read Oliver. "One and a quarter. One and a half." He stopped, and then he began again. "Two quarters. *Three* quarters. Four quarters, five, six, seven!" He sat up so fast that Euclid left the room. "It isn't always the same number of times. It's one quarter more each time! It *counts*!"

"What counts?" asked Edmund.

"The second line! I thought it had to be a power as well. But it's the doubling line, and somebody is counting beside it. Once 2, twice 4, three times 8, four times 16." He wrote it down and asked it the question that he had asked on Monday. Do you know the rule? "2, 8, 24, 64. Four times 8 less four times 2 is 24. Four times 24 less four times 8 is 64." He was quite pale. "It does. It was there all the time, right behind the other one."

![Figure 2. The stones divided by the doubling line. Each step adds one quarter more, so the points lie on a straight line.](figs/3-quarters.svg)

Now there were two lines again, and they were really different ones. The mixture was easy, because he could read it off his table: one quarter of the doubling line, and one quarter of the line that counts.

$$s_n = \frac{n+1}{4} \cdot 2^n$$

"Six steps," said Alice. "Seven quarters of 64. That's seven times sixteen."

"A hundred and twelve," said Oliver.

And only then did he take the basket and go.

There is room for sixteen stones in the basket, so it took seven times. That was in the formula too, if one wanted to see it. Alice stood on the stairs and counted, and because counting is dull she put it into a verse, a line for every ten steps. For the first six times Oliver ate a walnut at the top. For the seventh time Alice went herself. So one walnut was left, as on every day.

::: verse
| One times two, and two times four,
| three times eight, and many more.
| These are twins and share a name,
| but one can count. They're not the same.

*Alice said this on the stairs to the cellar, down and up, until Edmund could say it too.*
:::

Then Edmund poured the glue, and all four hands were quick. At noon the board hung in the window: thirty-two paths, a hundred and twelve stones, and not one hole. Edmund wiped his hands.

"Sixty!" he said. "Who said sixty?"

![Figure 3. The sample board. All the paths of six steps, 32 paths with 112 stones. Oliver has carried nearly every one of them.](figs/3-board.svg)

## The mathematical secret

The rule $s_n = 4s_{n-1} - 4s_{n-2}$ has the equation $r^2 = 4r - 4$, and this is $(r-2)^2 = 0$. The two roots have become one, a **double root**. Then $2^n$ keeps the rule, and so does

$$n \cdot 2^n.$$

One can check it. The rule wants $4(n-1)2^{n-1} - 4(n-2)2^{n-2}$, and this is $2^n \bigl(2(n-1) - (n-2)\bigr) = n \cdot 2^n$. So all the solutions are the mixtures $(b_1 + b_2 n)\, 2^n$. The first two numbers 1 and 3 give $b_1 = b_2 = \frac{1}{4}$, and

$$s_n = (n+1)\, 2^{n-2} \quad (n \ge 1).$$

Where does the $n$ come from? Take two roots that are only neighbours, 2 and $2 + h$. Then the mixture of the two powers

$$\frac{(2+h)^n - 2^n}{h}$$

keeps the rule for these two roots. When $h$ becomes smaller and smaller, the two powers become more and more alike. But their difference, divided by $h$, does not go away. It goes to $n \cdot 2^{n-1}$. That is the derivative of $x^n$ at $x = 2$. When two neighbours move into one house, one still has their difference.

If a root comes three times, then $r^n$, $n r^n$ and $n^2 r^n$ keep the rule, and so on.

::: {.play #two-neighbours}
![](figs/play-still.svg)

**Two neighbours.** One root is 2, and the other is a little more. You see the difference of their powers, divided by the distance. Move the second root closer. Which whole numbers will the row become when both are the same? Say it for the last column before you look. *On paper: work out 3 − 2, 9 − 4 and 27 − 8, then the same with the powers of 2.5, and divide by one half. Where do the numbers go?*
:::

## Puzzles

1. A line begins with 2 and 3, and then each number is six times the last less nine times the one before. Work out the next three numbers, and then find a formula. Which step is the special one?
2. Alice looked at the finished board from the other side of the lane, and suddenly she could see the 112 without any rule. In a path of six steps there are five places where there is a joint or there is none. How did she count?
3. In a rule each number is twice the last less the one before. The line begins with 5 and 8. What does it do, and what has this to do with a double root?

::: answers
**1.** 0, −27, −162. The equation is $(r-3)^2 = 0$, and the formula is $(2 - n)\,3^n$. After two steps it is zero, and from then on it is below zero. **2.** Each path has one stone more than it has joints. Each of the five places has a joint in half of the 32 paths, and that makes 5 · 16 = 80 joints. Together with 32 last stones this is 112. **3.** It goes on with 11, 14, 17, always 3 more: $5 + 3n$. The double root is 1, and because all powers of 1 are 1, only the counting is left.
:::

## Where the story is not quite true

The formula says that a board for paths with *no* steps has a quarter of a stone on it. Edmund does not stock quarters. The rule with 4 and 4 starts only after the first step, because the path without stones has no last stone, so it has one child and not two.

And glue that holds for ever has not been found yet. Edmund has already bought it three times.

## On the landing

On Tuesday evening Alice went round to the laundry with a sheet that had to be washed because of the glue. The lane was empty. The sack was still lying on the path there, but it had become longer. On Sunday it had covered one stone.

She lifted a corner.

There were seven stones under it now, all short, and in three colours. She read them from the lane to the door, and because she was careful, she read them back again as well. It was the same both ways.

"Not a word," said Edmund behind her. He was holding a lamp and a single stone for tomorrow, and the stone was blue. "Each day I lay the whole path once more, on the other side. And in between comes one new stone. Only one!" He looked at the long dark yard. "It goes quite slowly," he said. "But nobody will ever mix it up with another."

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**At work today · The car that stops at once**

When a car drives over a bump, its springs want to go up and down for a long time. The shock absorbers brake them. If they brake too little, the car goes on swinging. If they brake too much, it creeps back slowly. In between there is one right strength, and then the car is at rest as fast as possible without swinging at all. Engineers call it critical damping. The equation of a spring with a brake has two roots, and critical damping is the case in which both are the same. So the movement contains a power, and the same power with the time beside it.

*Source: OpenStax, "University Physics", Volume 1, Section 15.5, Damped Oscillations.*
:::

::: card
**Read on · A book with students in the margin**

*Concrete Mathematics* by Ronald Graham, Donald Knuth and Oren Patashnik begins with a chapter called "Recurrent Problems". It came out of a course at Stanford. The authors asked the first students for their frank opinions and printed them in the margins, next to the formulas, like writing on a wall. Some warn the reader of a trap, and some come from the back row. Some are positive, says the preface, some are negative, and some are zero. "Students always know better than their teachers", says the preface. And whoever is the first to find an error in the book is promised 2.56 dollars.

*Source: R. L. Graham, D. E. Knuth and O. Patashnik, "Concrete Mathematics", second edition, 1994, Preface.*
:::

::: links
**Next tale:** 6.4, *One Extra Stone Each Day*, in which something becomes ready one day too early.

**Look back:** 6.2, *Guess a Power*, for the trick that did not work here. And 1.4, *In or Out, for Each Nail*, for paths that are counted by asking yes or no at each joint.

**A postcard from the station N4** (Differential Equations): *"Dear Oliver, our doors have two numbers each, and they shut well. One door has the same number twice. That one is the best of all, and nobody hears it. Edmund & Sons, Branch for Quiet Doors."*

**In the Math3 Handbook:** D1, Section 6.3, theorem `thm:repeated-roots-solution`, with the examples `ex:rec-double-root` and `ex:rec-polynomial-solutions`.
:::
