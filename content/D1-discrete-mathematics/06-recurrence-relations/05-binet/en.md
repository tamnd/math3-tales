---
title: Whole Numbers out of a Crooked One
---

::: sofar
**The story so far.** On Thursday evening the path to the laundry was ready, thirty-one stones in five colours and one old doorstep. In the night the ground gave way. Now there is a hole behind the hedge, and in it live Edmund's rabbits. The coloured stones are gone, and the red ones are gone too. The path has to be ready on Saturday at noon. It is Friday morning, and nobody has told the clerk of the town hall.
:::

Friday was the day of the count, and Edmund counted. It was the only thing on his list for that day that one could still do.

He lay on his stomach at the edge of the hole and pointed with his finger. It was easier than in other months, because this time he could see into all the rooms. Euclid sat beside him and counted too, but he did not say how far he had got. Then Edmund went to the hutch, where the 55 stood in chalk, and wrote a new number under it.

*89.*

He looked at it for a while. "Thirty-four new pairs," he said. "You told me on Sunday where they come from."

"Yes," said Oliver.

"I thought that you were being funny."

In the shop he drew back the curtain from the long shelf. There were short grey stones, and there were long grey stones, and there was nothing else. These were the ones that nobody had wanted all week. "We'll lay a new path beside the hole," he said. "A plain one. Then the number in the form will still be right, won't it?"

It would not. The number in the form was for long stones in two colours.

At nine the clerk of the town hall came with his ruler. First he went and looked at the hole, and he took off his hat to it. Then he drew a line through 2,863,311,531, slowly and quite straight. "It was a good number," he said. "I need the new one by noon. On Fridays the town hall shuts at noon."

Behind him came the row clerk and the column clerk. They had pushed their two tables together this time, side by side, and they were sharpening pens. With plain stones each count is the sum of the two counts before it. "Up to thirty-two," said the row clerk happily. "We'll be ready at eleven. And then once more, to be sure."

"Wait," said Oliver. "You don't have to add. One only has to guess!"

## Between one and two

He knew by now how it goes. One guesses that each number is the last one times $r$. Then the rule of the plain stones wants

$$r^2 = r + 1.$$

"The number times itself must be the number and one more," said Oliver. "One is too small. Two is too large. I got as far as that on Monday."

"And I told you on Monday that there's nothing between them," said Edmund. He went to the shelf to show it. On the left stood the short stones, on the right stood the long ones, and between them was a board as thick as a finger. "That's wood," he said.

Oliver tried it all the same.

| the number | times itself | and one more | |
| --- | --- | --- | --- |
| 1.6 | 2.56 | 2.6 | too small |
| 1.7 | 2.89 | 2.7 | too large |
| 1.61 | 2.5921 | 2.61 | too small |
| 1.62 | 2.6244 | 2.62 | too large |
| 1.618 | 2.617924 | 2.618 | too small |
| 1.619 | 2.621161 | 2.619 | too large |

"It's always one place further on," he said. "It must stop some time."

"It can't," said Alice. She had been looking at the middle column. "If your number has three places after the point, then times itself it has six. But the number and one more still has three. So they're never the same. It doesn't matter how many you write."

![Figure 1. Between one and two. Each time one looks closer, the number sits between two marks again.](figs/5-between.svg)

Nobody liked that, and Edmund liked it least. "A crooked number," he said. "I can't cut a stone like that. I can't even put a price on it."

"And there'll be a second one," said Alice. "On Monday there were two." This time she went to the other side of zero first, where Edmund never looks. She tried −0.6, and then −0.62, and then she stopped and laid her slip of paper beside Oliver's. "−0.618. It has *your* digits!"

"They come as a pair," said Professor Abel. He had been sitting on the stairs with his tea. "If a number fits, then one minus that number fits too. Take your crooked number twice, Oliver, and take one away. What do you get, times itself?"

It took Oliver half a page, and then everything fell away except a five.

$$(2r - 1)^2 = 4(r^2 - r) + 1 = 5$$

So $2r - 1$ is a number that gives five when you multiply it by itself. One writes $\sqrt 5$ for it, and on the other side of zero there is $-\sqrt 5$. The two crooked numbers are

$$\varphi = \frac{1 + \sqrt 5}{2} = 1.6180339\ldots \qquad \psi = \frac{1 - \sqrt 5}{2} = -0.6180339\ldots$$

They are Greek letters, *phi* and *psi*. The professor says that a number that never ends has a right to a short name.

## Edmund makes it tidy

Now one had to mix them. Oliver took the powers of $\varphi$ and subtracted the powers of $\psi$. That gives 0 at the start, then $\sqrt 5$, and after that the rule does the rest: $\sqrt 5$ once more, twice $\sqrt 5$, three times, five times, eight times. "Those are the paths," he said. "Only with a $\sqrt 5$ stuck to each of them. So divide by it! For 32 steps it's power number 33."

$$\text{paths for } n \text{ steps} = \frac{\varphi^{\,n+1} - \psi^{\,n+1}}{\sqrt 5}$$

Then he saw something else. "And the second part gets tired. It's times 0.618 each time, once above zero and once below. It's always less than a half. You can leave it out! Take only the first part and then the nearest whole number."

He tried it with one step, two steps, three, four: 1.17, 1.89, 3.07, 4.96. The nearest whole numbers are 1, 2, 3, 5.

"The nearest whole number," said Edmund. He had only been waiting for those words. He took the chalk and wrote on the board over the counter, large and tidy: *1.618*. "There. It ends. For $\sqrt 5$ we take 2.236, that's twice as much less one, and we're all friends again." With ten steps he got 89. That was right, and it was the rabbits too. So he worked out 32 steps, on eleven sheets of wrapping paper, and got 3,522,243.

It was half past ten. The clerk of the town hall had already dipped his pen.

"I've taken two places more," said Oliver from the other end of the counter. "1.61803. And I've got 3,524,304."

Think about it for a moment before you go on. With ten steps 1.618 was good enough. Why is it not good enough for thirty-two?

"It's a very little too small," said Alice. "And then you multiply by it, and it's a very little too small again. Thirty-three times. And your numbers have got large in the meantime. So a little of a large number isn't little."

Oliver tried 1.618034, which is a little too *large*. It gave him 3,524,579. Now there were three numbers on the counter, and all of them looked very sure of themselves.

"Which digits may I trust?" asked the clerk of the town hall, and he wiped his pen again.

## Two columns

"Don't write down what it is," said Alice.

They looked at her.

"$\sqrt 5$, I mean. You always write what it *is*, and it's never quite that. Write down what it *does*! It gives five if you take it times itself. That's all we know about it, and that's exact." She took a clean sheet and drew a line down the middle. "Here are the plain ones. And here are the ones with a $\sqrt 5$ on them. And we never mix them up."

"Two columns," said the column clerk. She put down her bread.

They write halves, because $\varphi$ is a half and half a $\sqrt 5$. So $\varphi$ is 1 on the left and 1 on the right. If you multiply once more by $\varphi$, then two crooked ones meet now and then, and they make a five, and the five is plain and moves to the left. The row clerk took the left side and the column clerk took the right, and it goes like this. The new plain number is half of *plain and five times crooked*. The new crooked number is half of *plain and crooked*.

| power of $\varphi$ | plain halves | crooked halves |
| --- | --- | --- |
| 1 | 1 | 1 |
| 2 | 3 | 1 |
| 3 | 4 | 2 |
| 4 | 7 | 3 |
| 5 | 11 | 5 |
| 6 | 18 | 8 |
| 7 | 29 | 13 |

![Figure 2. Friday, eleven o'clock. This time the two clerks sit side by side.](figs/5-columns.svg)

"That's the rabbits," said Edmund, and he pointed at the column on the right. "What are they doing in there?"

"And the other number, $\psi$?" asked the row clerk.

"It's the same sheet," said Alice slowly, "only with a minus before each crooked one. So if you subtract the two, then the whole plain column goes away. And the crooked one is there twice. Two halves of it, so once. And then you divide by $\sqrt 5$, and it isn't crooked any more!"

$$\frac{29 + 13\sqrt 5}{2} - \frac{29 - 13\sqrt 5}{2} = 13\sqrt 5$$

It was quiet at the double table. No crooked number had been cut off anywhere, and none was left over. They had only been there to carry the whole numbers across.

"But we're adding again," said the row clerk. He did not say it as a reproach. "Thirty-three lines. It's ten past eleven."

This time it was Oliver who jumped up. "Not all of them! You've got power number 2. Take the line times itself, and it's number 4. And that times itself is number 8!" They tried it. In the right column one only has to take plain times crooked. In the left column it is plain times itself, less two, and the second puzzle knows why.

| power of $\varphi$ | plain halves | crooked halves |
| --- | --- | --- |
| 2 | 3 | 1 |
| 4 | 7 | 3 |
| 8 | 47 | 21 |
| 16 | 2,207 | 987 |
| 32 | 4,870,847 | 2,178,309 |

After that it is only one single step to number 33, half of plain and crooked:

$$\frac{4{,}870{,}847 + 2{,}178{,}309}{2} = 3{,}524{,}578.$$

Five lines and a half. The two clerks then added up all the others as well, because they had been looking forward to it, and got the same. At four minutes to twelve the clerk of the town hall wrote 3,524,578 in his form and ran. Nobody had ever seen him run.

Edmund wiped the 1.618 off the board. With it he would have told 2,335 people that their path did not exist. Then he took a saw, and he cut a gap in the board on the shelf, between the short stones and the long ones. It is as wide as a finger, and it is empty, and a slip of paper is pinned over it.

::: verse
| One is too small. Too large is two.
| Somewhere in between the two
| lives a number, never done.
| Square it, and you add just one.

*This is Edmund's apology to the crooked number. He says that he does not stock it, but that it may stay.*
:::

## The mathematical secret

The number $\varphi$ is called the **golden ratio**. The equation $r^2 = r + 1$ has two different solutions, so the trick of Monday works, and the mixture gives **Binet's formula**. If we count as the handbook does, with $F_0 = 0$ and $F_1 = 1$, it is

$$F_n = \frac{\varphi^n - \psi^n}{\sqrt 5}.$$

The path with $n$ steps has $F_{n+1}$ patterns. The formula looks as if it could never give a whole number, but it does so each time. For $\varphi^n$ and $\psi^n$ differ only in the sign of $\sqrt 5$, and so all plain parts cancel.

Since $\psi$ lies between −1 and 0, its powers shrink. So $F_n$ is the whole number **nearest** to $\varphi^n/\sqrt 5$. For the same reason the quotient of two neighbours, $F_{n+1}/F_n$, comes closer and closer to $\varphi$.

This is exact, but only with the exact $\varphi$. Whoever cuts it off must know how many digits the answer has, and needs a few more than that. For 32 steps Edmund would have needed eight places after the point.

The jump of the two clerks has a relative without any root in it, called **fast doubling**:

$$F_{2k} = F_k\,(2F_{k+1} - F_k), \qquad F_{2k+1} = F_k^2 + F_{k+1}^2.$$

With it a computer reaches $F_{1000}$ after ten jumps.

::: {.play #enough-digits}
![](figs/play-still.svg)

**How many digits are enough?** Choose how many steps the path has, and how many places after the point Edmund may keep. Then look how far his whole number is from the true one. What is the smallest number of places for 32 steps? *On paper: take 1.6 for* $\varphi$ *and 2.2 for* $\sqrt 5$*. For how many steps is the nearest whole number still right?*
:::

## Puzzles

1. Whoever knows that $\varphi^2 = \varphi + 1$ never has to multiply. Write $\varphi^3$, $\varphi^4$ and $\varphi^5$ as a few $\varphi$ and a whole number. Which numbers do you meet?
2. In the first table of the clerks take the plain number times itself, and subtract five times the crooked number times itself. Do it for the first four lines. What do you notice? And why does this give *plain times itself, less two* for the jump from an even power?
3. Divide each count by the one before it: $\frac21$, $\frac32$, $\frac53$, $\frac85$, $\frac{13}8$. Which of these are too large for $\varphi$, and which are too small? How does it go on?

::: answers
**1.** $\varphi^3 = 2\varphi + 1$, $\varphi^4 = 3\varphi + 2$, $\varphi^5 = 5\varphi + 3$. The rabbits again, in both places. **2.** −4, 4, −4, 4. For an even power it is always 4, so five times crooked squared is plain squared less 4. Times itself, the line has half of *plain squared and five times crooked squared* on the left. That is half of *twice plain squared, less 4*. **3.** They take turns: too large, too small, too large, too small, too large. The quotient misses $\varphi$ by a power of $\psi$ divided by a count, and the powers of $\psi$ change their sign each time. $\frac{144}{89}$ is too small, but by less than 0.0001.
:::

## Where the story is not quite true

Nobody multiplies by 1.618 thirty-two times on wrapping paper in an hour without a mistake. Edmund says that he did. The number is the one that a machine gets too.

And for 32 steps the way over the root is a detour. Thirty-one additions are less work than all the talking. The jumps pay only when the path is long.

## On the landing

It was Friday afternoon, and they had a number, and they had stones. Edmund laid the first grey stone on the grass beside the hole, quite gently.

"I wouldn't, my son," said somebody.

It was Brennisk, the bridge master, in her oilskins and with the hammer in her belt. The night watch had told her in a whisper about a sound like an armchair. She did not look at the hole for long. She knelt down beside the stone and knocked on the ground with her knuckles, as one knocks at a door.

*Tock.*

It sounded like a door. And then, from below, something knocked back.

"That's what they do with their hind feet," said Oliver. "When they're worried."

Brennisk crawled a few steps on and knocked on the other side of the hole, and at the hedge, and right by the wall. It sounded the same everywhere. "There's nothing under here but front rooms," she said. "It won't hold one single stone. Not here and not there. If you want stones, you have to send the rabbits away."

Edmund looked down. The small rabbit sat in front of its door again.

"No," he said.

![Figure 3. Beside the hole. Brennisk knocks, and somebody answers.](figs/5-knock.svg)

Nobody said anything about the number in the form. It was a quarter past three, and on Saturday at noon Lommisk would stand in the lane with her basket. Brennisk had stood up. She was not looking at the ground any more. She looked at the lane, and then at the old doorstep on the other side, and she shut one eye.

"Thirty-two steps," she said. "I've built longer ones over water."

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Somebody was wrong · What the golden ratio did not do**

Many books say that the golden ratio is in the Great Pyramid, because Egyptian priests told Herodotus so. In 1992 George Markowsky looked it up. Herodotus says no such thing. The story goes back to a book by John Taylor from 1859. Others draw a golden rectangle around the Parthenon, and parts of the temple stick out of it. Whoever measures two lengths with an error of one percent gets a quotient with an error of about two, and so finds the golden ratio in many places. The name is not old either: "golden section" seems to be first in print in 1835, in a book by Martin Ohm.

*Source: George Markowsky, "Misconceptions about the Golden Ratio", The College Mathematics Journal 23 (1992).*
:::

::: card
**How it happened · The 657 sunflowers**

The seeds of a sunflower lie in spirals, some to the left and some to the right. If one counts them, one often gets 34, 55 or 89. How often? Alan Turing had thought about such patterns. For his hundredth birthday in 2012 the Museum of Science and Industry in Manchester asked everybody to grow a sunflower and count. Data on 657 flowers came together. In the most reliable part there were 768 counts of spirals, and 565 of them, 74 in 100, were numbers from Edmund's hutch. Others were not, and that is what makes the list useful. Some missed by one, and more often it was one too few than one too many.

*Source: Jonathan Swinton, Erinma Ochu and the MSI Turing's Sunflower Consortium, "Novel Fibonacci and non-Fibonacci structure in the sunflower", Royal Society Open Science 3 (2016).*
:::

::: links
**Next tale:** 6.6, *The Rule That Runs Away*, in which Brennisk brings a beam and a saw, and no guess fits any more.

**Look back:** 6.2, *Guess a Power*, where the two clerks still sat back to back. And 6.1, *The Last Stone Is One or Two*, where the numbers on the hutch were a riddle for Edmund alone.

**A postcard from the station S11** (Expressions and Equations): *"Dear Oliver, a customer brought back a number because it had no end. We gave it a letter. Now it fits into every envelope. Edmund & Sons, Branch for Letters."*

**In the Math3 Handbook:** D1, Section 6.5, the definition `def:golden-ratio` and the theorem `thm:binet`, with the propositions `prop:rec-fib-nearest`, `prop:rec-fib-ratio` and `prop:rec-doubling`. The jumps of the clerks are the algorithm `alg:fast-doubling`.
:::
