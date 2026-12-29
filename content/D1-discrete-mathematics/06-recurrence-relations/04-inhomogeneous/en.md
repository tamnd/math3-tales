---
title: One Extra Stone Each Day
---

::: sofar
**The story so far.** The sample board hangs in the window, and the form of the town hall has a number in it. Only one thing is still missing, and that is the path itself, 32 steps long, from the lane to the back door of the laundry. It must be ready on Saturday at noon. Each evening Edmund goes through the hedge with one stone, and he says that it is slow but that nobody will ever mix it up with another. Alice has seen seven stones under a sack. She has promised not to say a word.
:::

Alice did not say a word for a whole day. On Wednesday evening it was Edmund who could not stand it any longer.

"Come with me, both of you," he said. "But not through the front. And don't step on the sacks."

Behind the hedge lay the yard of the laundry, long and empty and smelling of soap. Lommisk had gone home at six, to the wrong house or to the right one. Edmund lit his lamp and drew the sacks away, one after the other.

There were fifteen stones. All of them were short, and they lay one behind the other in the grass like a sentence. Grey, red, grey, yellow, grey, red, grey. Then came one blue one, and then the same again.

"I began on Sunday, with one grey stone," said Edmund. "On Monday I put a new one beside it, a red one, and then I laid Sunday once more on the other side. On Tuesday a yellow one, and then Monday once more. It's the same from both ends! If she comes from the lane, it's her path. And if she goes to the lane, it's still her path."

![Figure 1. The path on the first four days. Each day yesterday's path comes again, and between the two lies one new stone.](figs/4-days.svg)

"That's lovely," said Alice.

"Yes," said Edmund. He did not look happy. "But it's slow. Four days, and fifteen stones. It should be over there at the door on Saturday, and it isn't even half way. And one can't lay half a day of it, or it isn't the same from both ends any more. So I wanted to ask." He coughed. "Does it come out? Exactly at the door?"

## Always odd

Oliver paced it out. From the lane to the wall of the house it was thirty-two steps.

"Each day it's twice as much and one more," he said. "Twice 1 and one is 3. Twice 3 and one is 7. Then 15. Tomorrow it's 31." He stopped. "And on Friday 63. That goes through the kitchen."

"And 32?" asked Edmund.

"Never. Twice something is even, and with one more it's odd. It's always odd." Oliver looked at the wall. "One step is missing. If you put another stone there, it isn't the same from both ends any more."

Nobody spoke for a while. In the hedge there was a rustle. That was the rabbits, and nobody thought about it.

"First I want a proper line," said Oliver. "Perhaps we've got something wrong." He sat down on the upturned wheelbarrow. There was a trick for this, he had used it on Monday and he had repaired it on Tuesday. He guessed a power. The number times itself had to be twice the number, and one more. But what fitted once did not fit the next time, whatever he took.

"It's the one," he said crossly. "Everything else grows out of the stones that are lying there. The one doesn't grow out of anything. You just bring it along in your pocket!"

"It's a very good stone," said Edmund.

So Oliver left the one out. Without the one it was pure doubling, and that he could do in his sleep. He began right, with 1 on Sunday, and he got 1, 2, 4, 8. Then he put Edmund's one back in, now to one side and now to the other, in case it had been a minus. It gave him two rows, and he was quite proud of the second.

| day | Sun | Mon | Tue | Wed | Thu |
| --- | --- | --- | --- | --- | --- |
| doubling | 1 | 2 | 4 | 8 | 16 |
| and one more | 2 | 3 | 5 | 9 | 17 |
| and one less | 0 | 1 | 3 | 7 | 15 |

"One less!" he said. "1, 3, 7, 15. There they are!"

"Then there was nothing here on Sunday," said Alice, "and today there are seven. You're a day late with everything."

Oliver looked at the fifteen stones, and then at his row. It was the right row, but it was standing in the wrong place.

"But I made sure that it begins right," he said.

"You did that first," said Alice. "And then you changed it."

## The doorstep

It was late, and the grass was getting wet. Alice walked over the path to the end and on over the grass, as Lommisk would do it on Saturday, and because her feet were cold, she sat down on the doorstep of the laundry.

It was an old doorstep. It was grey, and one step deep, and it had a hollow in the middle from all the feet. It had been there before Edmund, before the laundry and perhaps before the house. She looked from there along the yard.

"Oliver," she said, "did you count this one?"

Think about it for a moment before you go on. There are 1, 3, 7, 15 stones. What happens to these numbers if on each day somebody counts the doorstep too?

"Two," said Oliver. "Four. Eight. Sixteen." He had got up from the wheelbarrow. "Thirty-two! It *does* come out! The last step is there already!"

"It isn't one of mine," said Edmund.

"That's just it," said Alice. "Yours are always one short. If I sit here, then I'm the one that's missing. Then it's only doubling, all the time, and nothing extra. When you double the path and me, there would be two of me." She slid along the step a little, to make room for herself. "But two doorsteps are one too many. So you take one of them away and put it in the middle of the path, and give it a colour. There's your extra stone!"

$$x_n + 1 = 2\,(x_{n-1} + 1)$$

Edmund had to sit down beside her for this. He counted it on his fingers for the first evening, then for the second. "I thought that I'd brought them," he said.

Now Oliver knew too what he had done wrong. The doubling line does not count the stones. It counts the stones *and* the step. So on Sunday it must not begin with 1 but with 2, and only at the very end one takes the step away.

$$x_n = 2^n - 1$$

"Sunday is day one. Two less one," he said. "Thursday is day five. Thirty-two less one."

"So the path is ready tomorrow evening," said Alice. "That's a day and a half too early."

"Too early!" said Edmund. He got up at once and wiped his eyes with his sleeve. "Nobody has ever said that to me."

## The tower in the window

On Thursday it rained a little, and there were no customers. Beside the sample board in the window stands a toy from the Branch for Towers, three pegs on a piece of wood, and on the first peg five discs, each one smaller than the one below it. The whole tower should go over to the third peg. One may move only one disc at a time, and never put a larger one on a smaller one. The people who wait in the shop always try it, and most of them say after a time that they have to go.

Oliver tried it with three discs. Alice was reading the colours of the path from a slip of paper, because she wanted to know them by heart by evening. She gave each colour the number of its day. "One, two, one," she read. "Three. One, two, one."

Oliver stopped with a disc in his hand.

"Read that again," he said.

He put them all back and began from the beginning. The smallest disc. The second. The smallest. The big one. The smallest, the second, the smallest. He had not looked at her paper.

![Figure 2. Three discs and seven moves. Under each picture stands the disc that has just moved. It is the path of Tuesday.](figs/4-tower.svg)

"The big one can only move when all the others are standing on the middle peg," he said. "So I have to move the small tower. Then the big one, once. And then the small tower once more, on top of it. Yesterday, one, and yesterday again!"

"Then it's thirty-one moves for five," said Alice.

"And one less than the doubling. Every time." He looked into the stock book, because he wanted to know how large these towers get. The Branch for Towers is building one with 64 discs at the moment. One move a second, stood there, and beside it in pencil: *nearly done?* Oliver worked it out on wrapping paper.

$$2^{64} - 1 = 18{,}446{,}744{,}073{,}709{,}551{,}615$$

That is more than five hundred thousand million years. He wrote *No* beside it, and the date.

From behind the shop they heard Edmund. He was sorting stones for the evening, and he was singing.

::: verse
| Grey, and red, and grey.
| One in yellow, and what then?
| Grey, and red, and grey.
| One in blue, and now again:
| grey, and red, and grey.
| One in yellow, and what then?
| Grey, and red, and grey.

*This is Edmund's song for Wednesday. Each day he sings yesterday's song two times, with one new stone in between. The song for Thursday is as long as the path.*
:::

## Thursday evening

They laid sixteen stones that evening, more than on all the other days together. Oliver handed them on, Alice called the colours, and Edmund knocked them down with the rubber hammer. The new one in the middle was green. Behind it came everything once more, grey, red, grey, yellow, and when Oliver took the last grey stone from the barrow, there was exactly one step of grass left before the doorstep.

It fitted.

![Figure 3. Thursday evening. Thirty-one stones and one old doorstep.](figs/4-step.svg)

Edmund had taken all the red long stones round to the yard as well, because he was going to begin with the next paths on Monday. They stood by the hedge, in a fine, heavy stack.

Then Edmund took off his shoes. He went to the lane, turned round, looked down at the ground in front of his feet and walked. Thirty-one stones, and at the end the old hollow step. He walked back. He did not say anything, and he did it once more.

"Nobody has got one like that," he said in the end.

"It's a bit soft here," said Alice. She was standing on the green stone. It rocked a little, first to the lane and then to the door.

"That's the rain," said Edmund.

Euclid was sitting beside the path with his ears forward. He was not looking at the stones. He was looking at the grass between them, as one looks at a door behind which people are talking.

## The mathematical secret

The rule $x_n = 2x_{n-1} + 1$ is not like the rules of the last tales. It has an **extra term** that does not come from the sequence, and such a rule is called **inhomogeneous**. What is left without the extra term, $h_n = 2h_{n-1}$, is its homogeneous part.

The help is this. Take any two sequences that keep the full rule, and subtract. The extra terms cancel, and the difference keeps the homogeneous rule. So one needs only *one* solution $u_n$ of the full rule, no matter how it begins. All the others are

$$x_n = u_n + h_n.$$

For Edmund's rule one looks for the simplest solution, a number that does not move at all: $c = 2c + 1$ gives $c = -1$. ("I don't stock minus stones," said Edmund, for the second time that week. But the step was exactly that: the stone that the path always lacks.) So $x_n = b \cdot 2^n - 1$, and only now one looks at the beginning. From $x_1 = 1$ comes $b = 1$.

What does one try if the extra term is something else? Something of the same kind. For $a_n = 3a_{n-1} + 2^n$ one tries $c \cdot 2^n$ and finds $c = -2$. With $a_0 = 0$ this gives

$$a_n = 2 \cdot 3^n - 2^{n+1}.$$

Only when the extra term keeps the homogeneous rule already is this not enough. Then one multiplies by $n$. It is the same $n$ as in the last tale.

::: {.play #tower-path}
![](figs/play-still.svg)

**The tower that lays a path.** Move the whole tower to the third peg, one disc at a time, and never a larger one on a smaller one. For each move a stone in the colour of the disc falls on the path. How short can the path be, and does it look the same from both ends? *On paper: take a large, a middle and a small coin and three plates. Write down which coin you move.*
:::

## Puzzles

1. In a rule each number is three times the last, less 4. With which first number does nothing ever move? And what is the formula if the line begins with 3?
2. In the yard of the laundry five washing lines are stretched straight across, so that each of them crosses all the others and never three meet in one point. Into how many pieces do they cut the yard? Why does it not help here to look for a number that does not move?
3. In the Branch for Towers a new rule has come. A disc may only go to the peg next to it, so never at once from the first to the third. How many moves does one need for three discs?

::: answers
**1.** With 2, for three times 2 less 4 is 2. The line that begins with 3 is 3, 5, 11, 29, 83, always one power of three more than that: $a_n = 3^n + 2$, if one counts from $n = 0$. **2.** 16. The line number $n$ crosses $n - 1$ others and so cuts through $n$ pieces: 1, 2, 4, 7, 11, 16. A number that does not move would have to be itself and $n$ more. Without the extra term every constant number keeps the rule already, so one takes $n$ times something, and gets $1 + \frac{n(n+1)}{2}$. **3.** 26. The small tower goes all the way, the big disc takes one step, the small tower goes back, the big disc takes its second step, and the small tower goes all the way again. So $b_n = 3b_{n-1} + 2$, that is 2, 8, 26, always $3^n - 1$.
:::

## Where the story is not quite true

The professor would like it to be noted that a good paver does not lay stones on grass. He digs first, fills in gravel and sand, and only then come the stones. Edmund knows this. He says that he wanted it to be a surprise, and gravel is loud.

And the formula has no idea when to stop. On Friday it would have laid 63 stones, through the kitchen and out at the front.

## On the landing

In the night no bell strikes in the City of Bridges, so nobody can say when it was. The night watch was just at the hedge. He heard a sound like somebody sitting down in a very old armchair. He held up his lamp, but there was nobody, and he wished the hedge a good night.

On Friday morning Edmund came with his coffee. He wanted to look at the path once more before anybody else was awake.

There was no path.

There was a hole, 31 steps long, with grass hanging in over the edges. The stones had gone down, the grey, the red, the yellow, the two blue ones and the green one. The red stack by the hedge had gone down too. Far below, between the roots, one could see passages and small rooms, rather well made, and a great many of them. *Where will you put them?* Oliver had asked on Sunday. Now they had put themselves. A small rabbit was sitting in front of its door, looking up. It was one of the new ones.

The children found him an hour later. He was still standing there, and the coffee was cold. Nobody asked whether one could get the stones out again. One only had to look at the edge, how it went on crumbling a little.

![Figure 4. Friday morning.](figs/4-hole.svg)

Nothing was left of all that he had laid. Only the old doorstep was still in its place, with the hollow in the middle, one step long, and in front of it the ground stopped.

"I mended the fence," said Edmund.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**At work today · The backup that plays with discs**

Whoever looks after a large computer saves its files each night, but not all of them each time. So the command *dump*, from the family of Unix systems, knows levels. Level 0 saves everything. A higher level saves only what has changed since the last dump of a lower level. In what order should one take the levels? The manual of FreeBSD recommends, for the daily dumps, "a modified Tower of Hanoi algorithm", with the sequence 3 2 5 4 7 6 9 8 9 9. Each week there is a dump of level 1, and then the row begins again with 3. If the disk breaks, only a few tapes are then needed.

*Source: FreeBSD System Manager's Manual, page dump(8).*
:::

::: card
**How it happened · Twelve times in half**

Fold a strip of paper in half again and again, always the same way, and open it. It has 1, 3, 7, 15 creases, for each time there are twice as many and one more. People used to say that nobody can fold paper in half more than eight times. In December 2001 the high school student Britney Gallivan worked out a formula that says how much length each fold uses up. Then she knew how long the strip has to be. In January 2002 she folded first gold foil and then paper in half twelve times. By the count of the tale such a strip has 4,095 creases.

*Source: Eric W. Weisstein, "Folding", MathWorld.*
:::

::: links
**Next tale:** 6.5, *Whole Numbers out of a Crooked One*, in which only the plain stones are left, and the number in the form is wrong again.

**Look back:** 6.3, *When Both Guesses Are the Same*, for the $n$ that one needs when a guess is already taken. And 6.1, *The Last Stone Is One or Two*, where Oliver asked Edmund a question about rabbits and got no answer.

**A postcard from the station D12** (Algorithms): *"Dear Oliver, our machine solves a task by first solving the same task, only smaller. Then it does one thing itself. Then it solves the smaller task again. It says that it is very busy. Edmund & Sons, Branch for Errands."*

**In the Math3 Handbook:** D1, Section 6.4, the theorem `thm:inhomogeneous-solution` and the proposition `prop:rec-particular`, with the examples `ex:rec-hanoi-again`, `ex:rec-lines-again` and `ex:rec-exponential-term`. Oliver's row in the wrong place is the pitfall `pit:rec-constants-first`.
:::
