---
title: Guess a Power
---

::: sofar
**The story so far.** Edmund has promised never to lay the same pattern twice, and the clerk of the town hall wants to know how many patterns there are for the path to the laundry, 32 steps. With short stones and long stones each count is the sum of the two counts before it. That is only adding. But on Sunday evening a barge brought the new stones, and half of the long ones are red.
:::

Oliver had added until bedtime. On Monday morning he brought his sheet to the shop, folded very small, and he did not show it to anybody. He put it into the stove.

"Is a long red stone really something else than a long grey one?" asked Edmund. "It's only colour."

They asked Lommisk. Monday is washing day, and her basket was so high that she had to come through the shop door on her knees. She stopped in front of two paths and looked at the ground between her feet. "This one is mine," she said. "That one has a red stone in it. I wouldn't go in there." And she went on, still on her knees.

"So it's something else," said Oliver.

Alice was standing on the last stone of a path. "It can be short," she said. "Then there's a path under it that is one step shorter. Or it's long and grey, and the rest is two steps shorter. Or it's long and *red*, and the rest is two steps shorter again." She moved her foot from one to the next. "So the one from before, and two times the one before that."

$$a_n = a_{n-1} + 2a_{n-2}$$

For a path without a step there is one pattern, the one without stones. For one step there is one. After that Oliver could say them while he walked: 1, 1, 3, 5, 11, 21, 43.

![Figure 1. All the paths of four steps, sorted by the last stone. There are 5 with a short one, 3 with a long grey one and 3 with a long red one. That makes 11.](figs/2-last.svg)

## Two long sheets

The clerk of the town hall took no risk this time. He brought two people with him who add all day because they like it, the row clerk and the column clerk. He put them at two tables, back to back. "Up to thirty-two," he said. "Then we'll compare."

It was quiet all morning. One heard only the two pens and the clock.

![Figure 2. Half past eleven. The row clerk and the column clerk have added up to 32 steps, back to back.](figs/2-clerks.svg)

At half past eleven the row clerk laid his pen down, straight. The column clerk laid hers down a moment later. Each of them had a long sheet with thirty-three numbers on it. The clerk of the town hall looked at the last line of the one sheet and then at the last line of the other.

| | 32 steps |
| --- | --- |
| the row clerk | 2,863,311,531 |
| the column clerk | 2,875,108,101 |

"One of you has made a mistake," he said.

"Yes," said the row clerk.

"Yes," said the column clerk.

They did not turn round.

"Which line is wrong?" asked Edmund.

"If one line is wrong, then all the lines after it are wrong too," said Oliver. "Each number comes out of the two in front of it. To check the last one you have to do all of them again."

"Then we'll do it again," said the row clerk, and he took a new sheet.

"And if we get a third number?" asked the clerk of the town hall. He looked at the clock. He has his bread at noon. He is not a man who doubts other people, but he has to sign, and he likes to know what. "I want one line," he said. "One that I can work out myself. I don't want to believe thirty others first."

## Nearly double

Oliver lay down on the floor of the shop with the first few numbers. He can think better when he is flat.

$$1,\ \ 1,\ \ 3,\ \ 5,\ \ 11,\ \ 21,\ \ 43,\ \ 85$$

"They're nearly doubling," he said after a while. "Twice 5 is 10, and it's 11. Twice 11 is 22, and it's 21. It's always one beside."

"Then let them double," said Edmund. "What's one stone among friends?"

"One beside, each time," said the clerk of the town hall. "I can't sign *nearly*."

Oliver wrote down the numbers that really double: 1, 2, 4, 8, 16, 32. Then he did something that he could not explain later. He asked them if they knew the rule. "4 is 2 and twice 1," he read. "8 is 4 and twice 2. 16 is 8 and twice 4." He sat up. "They *do* know it! The doubling numbers keep the rule of the stones. They keep it exactly."

"Then why are they wrong?" asked Alice.

"They're not wrong. They only start wrong. For one step they say two paths, and there's one." He lay down again. "That's a pity. They're so easy. You can say the thirty-second one without the others. It's just two times two times two, thirty-two of them."

Alice looked at the word *two* for a while.

"And why two?" she asked. "Why not three times, each time? Or some other number?"

They tried. Put some number, and then the number times itself, and see if the rule holds. With three it would be 1, 3, 9. But the rule wants 3 and twice 1, and that is 5. With one it would be 1, 1, 1. But the rule wants 3.

Stop here for a moment and look for it yourself. You take 1, then a number, then the same number times itself, and the last must be the number and two more. Two can do it. Who else can do it?

"Ten is much too large," said Edmund, who had got a taste for it.

"What's on the other side?" asked Alice.

"The other side of what?"

"Of nothing." She took the chalk. "Minus one. Times minus one, each time. Then it goes 1, minus 1, 1, minus 1." She put her finger on the numbers, one after the other. "Minus 1 and twice 1 makes 1. That's right! And 1 and twice minus 1 makes minus 1. It's right again. It's right for ever!"

"I don't stock minus stones," said Edmund.

"You don't have to lay them," said Alice. "You only have to add them."

## Two lines and one sheet

So now there were two lines that kept the rule, one that grew and one that only hopped. Neither of them began with 1 and 1.

"When I add two of my rows," the row clerk said suddenly, "the sum is a row." He still did not turn round. But he had been listening.

"And if both keep a rule like yours," said the column clerk, "then the sum keeps it too. One can add first and then use the rule, or use the rule first and then add." She was quiet for a moment. "It's the same in columns."

Oliver was already writing. He did not take each line once, because then one would begin with 2 and 1. He tried it a few times on the edge of the sheet. Then he took the doubling line twice and the hopping line once.

| steps | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| twice the doubling line | 2 | 4 | 8 | 16 | 32 | 64 | 128 |
| the hopping line | 1 | −1 | 1 | −1 | 1 | −1 | 1 |
| together | 3 | 3 | 9 | 15 | 33 | 63 | 129 |

"3 and 3," said Alice. "We need 1 and 1."

"Three times too much," said Oliver. "But three times too much in *both* places. Then it's three times too much everywhere." He divided. "1, 1, 3, 5, 11, 21, 43."

Nobody said anything. One could hear that the two clerks had put down their pens for the second time that morning.

![Figure 3. The smooth line is the doubling line with two thirds of it taken. The true counts hop over it and under it, always by a third of a path.](figs/2-hop.svg)

"It can't be anything else," said Oliver slowly. "It keeps the rule, and the first two numbers are right. And if the first two are right, the rule makes all the others. It has no choice."

He wrote it down on a clean piece of paper for the clerk of the town hall, in one line.

$$a_n = \frac{2^{n+1} + (-1)^n}{3}$$

The clerk of the town hall took it to the window. For 32 steps he needed two times itself thirty-three times. He did it in his own way: ten doublings make 1,024, so three times ten doublings are 1,024 times 1,024 times 1,024, and then there are three left. It took him a quarter of an hour, and he hummed.

$$\begin{aligned}
1{,}024 \cdot 1{,}024 \cdot 1{,}024 \cdot 8 &= 8{,}589{,}934{,}592 \\
8{,}589{,}934{,}592 + 1 &= 8{,}589{,}934{,}593 \\
8{,}589{,}934{,}593 : 3 &= 2{,}863{,}311{,}531
\end{aligned}$$

"The row clerk," he said.

The row clerk straightened his pen, although it was straight. The column clerk took her sheet and did not say a word. She did not begin at the top. She tried the line of Oliver on number 24, and hers was wrong. She tried number 12, and hers was right. Three tries later she had it. "Sixteen steps," she said. "It's 43,691. I wrote 43,961." She looked at the two numbers with something like respect. "They have the same digits. I'd have gone past them again and again."

"You could check one line without the others," said professor Abel. He had been sitting on the stairs with a cup of tea and had let them work. "That's the difference. The rule tells you how to go one step. A formula tells you where you are."

"And how did we find it?" asked Alice. "We only guessed."

"You guessed a power," said the professor. "But then you tried it, and after that it wasn't a guess."

The row clerk and the column clerk had turned their chairs round. They wrote a verse together, he the lines and she the rhymes, and the clerk of the town hall put a stamp on it.

::: verse
| Guess a power. Try it out.
| If it fits, you need not doubt.
| If another one fits too,
| any sum of both will do.
| Mix them till the start is right,
| and you'll be home before the night.

*This hangs in the office of the two clerks, over the desk where the sheets with the mistakes are kept. They are not thrown away. Somebody may need one.*
:::

## The mathematical secret

A rule like $a_n = a_{n-1} + 2a_{n-2}$ is a **linear recurrence** of order two: each number is a sum of fixed multiples of the two before it. Try $a_n = r^n$ with a number $r$ that is not zero. The rule says $r^n = r^{n-1} + 2r^{n-2}$. Divide by $r^{n-2}$, and one short equation is left, the same for each $n$:

$$r^2 = r + 2, \qquad \text{or} \qquad (r-2)(r+1) = 0.$$

So $2^n$ and $(-1)^n$ keep the rule, and no other powers do. The polynomial $x^2 - x - 2$ is the **characteristic polynomial** of the rule.

If two sequences keep the rule, then so does each mixture $b_1 2^n + b_2 (-1)^n$, because one may add the two rules. Now choose the mixture so that it begins right. For $n = 0$ and $n = 1$ it must give 1 and 1:

$$b_1 + b_2 = 1, \qquad 2b_1 - b_2 = 1.$$

This gives $b_1 = \frac{2}{3}$ and $b_2 = \frac{1}{3}$. A sequence that keeps the rule is fixed by its first two numbers, so this mixture *is* the sequence of the counts. The method works for each rule of this kind if the equation has two different roots. If the last step can look back at $k$ numbers, one needs $k$ different roots and $k$ first numbers.

::: {.play #two-lines}
![](figs/play-still.svg)

**Mix two powers.** The quarry sends stones in other colours. First find the two numbers whose powers keep the rule. Then mix the two lines, some of the one and some of the other, until the start is right. Look at what the right mixture has to do with the two numbers. *On paper: short stones have one colour and long stones have six. Which two powers keep the rule? How many paths are there with four steps?*
:::

## Puzzles

1. The quarry sends short stones in two colours and long stones in three. Then $a_n = 2a_{n-1} + 3a_{n-2}$, with $a_0 = 1$ and $a_1 = 2$. Find a formula. How many paths of six steps are there?
2. The clerk of the town hall wants to test one of the numbers in this tale, but he has no time. He looks if it is odd. Is that a good test for the numbers 1, 1, 3, 5, 11, 21? Would it have found the mistake of the column clerk?
3. A line of numbers begins with 0 and 1, and each number is the one before it *minus* the one before that. Write down the first eight numbers. Which powers keep this rule?

::: answers
**1.** $r^2 = 2r + 3$ has the roots 3 and −1, and $a_n = \frac{1}{4}(3^{n+1} + (-1)^n)$. For six steps this is $(2187 + 1) : 4 = 547$. **2.** All the numbers are odd, because each is an odd number and two times something. So an even number is certainly wrong. But 43,961 is odd, and all the numbers after it are odd as well, so the test would have found nothing. **3.** 0, 1, 1, 0, −1, −1, 0, 1. It repeats after six. No number on the line fits, because $r^2 = r - 1$ has no real root. There are two complex ones, and with them everything in this tale works as before, although the numbers in the sequence stay whole.
:::

## Where the story is not quite true

Two people who add for a whole morning do not make only one mistake. The author knows this, because the author tried.

The equation $r^2 = r + 2$ is friendly. It has two whole numbers as its roots, and a girl with a piece of chalk can find them. Most rules have less friendly ones. The stones that Edmund had on Saturday, before the red ones came, lead to $r^2 = r + 1$, and there is no whole number for that. Try it. One is too small, and two is too large.

## On the landing

Oliver did try it, on the stairs, on Monday evening. "It must be between one and two," he said.

"Between one and two there's nothing," said Edmund. "I'd know. I stock both."

He was in a very good mood. On the form of the town hall there was a number now, and it had ten digits. If he laid one path each day, they would last for more than seven million years. "The mayor should see that," he said. "Not only a number. He should see *paths*." So he had ordered a sample board for his window, with all the paths of six steps, one under the other. For samples one needs no real stones. Little ones will do, as long as a thumb, and those can have any length one likes.

"Any length?" asked Oliver.

"One, two, three, four, five or six," said Edmund. "All of them are in the cellar. You'll carry them up tomorrow, won't you? It can't be many."

Oliver looked at Edmund. It was the same voice in which he had said on Saturday that he could count it on his fingers.

"I'd like to know the number first," said Oliver.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Who was it? · Ernst Jacobsthal, who wanted to go to England**

The numbers 1, 1, 3, 5, 11, 21, 43 are called after Ernst Jacobsthal, born in Berlin in 1882. As a Jew he lost the right to teach in 1934. In 1939 he left to join his brother in England, and on the way he stopped in Trondheim to visit his friend Max Dehn. The war began, and he stayed. In 1942 he had to flee, although he was no skier. "Even if they have to creep on their bellies across the border, they have to get away," was the message from Professor Tambs Lyche, who had long been in the camp at Falstad. He came to Sweden. After the war he went back to Trondheim and became a Norwegian.

*Source: J. J. O'Connor and E. F. Robertson, "Ernst Jacobsthal", MacTutor History of Mathematics; the numbers: OEIS, A001045.*
:::

::: card
**At work today · The toy that added up its own voice**

In June 1978 a toy from Texas Instruments came into the shops that could talk. The Speak & Spell had the first speech synthesizer on a single chip. Inside was a linear recurrence: each small piece of the sound was made out of fixed multiples of the pieces just before it, and a little push. Before the toy was shown, one of its makers rang the scientists whose work he had used. John Markel asked where his royalties were. They would arrive soon, he was told. A week later came a Speak & Spell.

*Source: Robert M. Gray, "Linear Predictive Coding and the Internet Protocol", 2010, Section 20.*
:::

::: links
**Next tale:** 6.3, *When Both Guesses Are the Same*, in which Oliver goes to the cellar only when he knows how often.

**Look back:** 6.1, *The Last Stone Is One or Two*, for the foot on the last stone. And A1 8.1, *The Arrow That Would Not Turn*, for things that are only stretched and never bent.

**A postcard from the station A1** (Linear Algebra): *"Dear Oliver, we heard that two lines of yours can be added and still keep the rule. We have a word for a place like that, and a room, and in the room two chairs. Edmund & Sons, Branch for Spaces."*

**In the Math3 Handbook:** D1, Section 6.2, theorem `thm:distinct-roots-solution` and example `ex:rec-two-roots`. The rule with period six is `ex:rec-complex-roots`.
:::
