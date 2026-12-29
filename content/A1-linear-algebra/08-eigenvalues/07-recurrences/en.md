---
title: Edmund's Rabbits
---

::: sofar
**The story so far.** The weathervane stands still, and thirty guest ships are in the harbour. The regatta starts on Sunday at noon. But from the roof the children saw that the fence of the rabbit farm was lying down, and that the grass was moving everywhere. Up the road came Edmund, who never runs. He was running, and he held a notebook over his head.
:::

"They're *out*!" cried Edmund.

The crews of the thirty ships had hardly tied their ropes when they were asked to come up the hill with their lanterns. This time nobody was too far away for Sorrel's voice. They made a ring round the farm, took one another by the hand, and walked slowly inwards. In the middle stood Edmund beside his last crates of cabbages, and he called his rabbits by their names, one after the other. It took until midnight.

![Figure 1. Friday night on the hill. Thirty crews make a fence, because the fence is lying down.](figs/1-ring.svg)

Nell mended the fence with sailcloth and a double seam. Then she held up one of the posts to the light. "This was not the storm," she said. "These are teeth. And it was pushed over from the inside."

"They were hungry," said Edmund.

On Saturday morning they counted. There were one hundred and forty-four pairs. One small rabbit was missing until somebody looked behind the barn. It was asleep against Euclid, who looked straight ahead and hoped that nobody would notice.

"And I have cabbages for seventy-seven pairs," said Edmund. "I did everything correctly! I weighed it twice!"

He laid a form on the table in the shed. It was the cabbage form of Edmund & Sons, and a cousin of his had invented it. The green boat brings cabbages once a month, and one form is good until the end of the year. It has two boxes only.

*First delivery:* 3 *crates. Each further delivery is* 1.5 *times as large as the last.*

"One crate feeds one pair for one month," said Edmund. "When I filled this in, I had three pairs. In the month before, I'd had two. Three divided by two is one and a half. What's wrong with that?"

Nobody could find anything wrong with it. But the green boat was lying at the pier with an empty form for the next year, and it sailed at noon.

## Grown and small

On the first page of his notebook, Edmund had written down how his rabbits do it. *A small pair needs one month to grow up. After that, a grown pair brings one small pair each month. My rabbits do not die. I am a good farmer.*

"Then two numbers are enough," said Oliver. "How many are grown, and how many are small. Next month, everybody who is here now is grown. And there will be as many small ones as there are grown ones today." He wrote the grown pairs on top and the small pairs below. A year ago it had all begun with one small pair.

$$F=\begin{pmatrix}1&1\\1&0\end{pmatrix}\qquad\begin{pmatrix}0\\1\end{pmatrix}\mapsto\begin{pmatrix}1\\0\end{pmatrix}\mapsto\begin{pmatrix}1\\1\end{pmatrix}\mapsto\begin{pmatrix}2\\1\end{pmatrix}\mapsto\begin{pmatrix}3\\2\end{pmatrix}\mapsto\begin{pmatrix}5\\3\end{pmatrix}$$

"It's a machine," said Alice. "Each month it turns the handle once."

If you added the grown and the small, you had the numbers in Edmund's notebook. Each of them was the sum of the two before it.

$$1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ 21,\ 34,\ 55,\ 89,\ 144$$

"So what belongs in the box?" asked Oliver, and he divided each number by the one before.

$$1,\ \ 2,\ \ 1.5,\ \ 1.667,\ \ 1.6,\ \ 1.625,\ \ 1.615,\ \ 1.619,\ \ \ldots$$

"But that's a different number each month!" groaned Edmund. "If I had filled it in one month earlier, I'd have written *two*."

"Then you'd have a thousand and twenty-four crates by now," said Oliver, who had worked it out at once. "Take the newest one. A hundred and forty-four divided by eighty-nine."

"That's what I did the last time," said Edmund. "I took the newest one."

To this there was no answer, and it was ten o'clock.

## The needle

Alice had stopped dividing. She was drawing the herds as arrows, with the grown pairs to the east and the small pairs to the north. The first herd pointed straight up. The second lay flat. The third went up again, but less, and the fourth went down again, but less.

"It swings," she said. "Like the needle of a compass, when you put it down on the table."

"And what does a needle do?" asked the professor.

"It comes to rest."

"On what?"

*Look for what does not turn.* Alice jumped up so fast that the small rabbit woke. "There's a *road* in there! A herd on that road would always have the same mixture of grown and small. It would only become larger, and always by the same number. And that's the number for the box!"

![Figure 2. The herds of the first six months. Grown pairs are counted to the east and small pairs to the north. The arrows lie now on this side of the dotted road and now on the other, and nearer each time.](figs/2-needle.svg)

By now they could do this part in their sleep. The slope adds up to 1, and the determinant is $-1$.

$$\lambda^2-\lambda-1=0\qquad\lambda=\frac{1\pm\sqrt5}{2}\qquad1.618\ldots\ \text{ and }\ -0.618\ldots$$

On the first road there are 1.618 grown pairs to each small pair, and each month the herd becomes 1.618 times as large. On the second road...

"*Minus* six tenths of a rabbit?" said Oliver. "Which end does it eat with?"

Edmund looked as if he wanted to order something for it, to be on the safe side.

"But your herd never was on the road," Oliver went on. "It began with one small pair and no grown ones at all. Why should it care about your number?"

It was a good question, and Alice needed a whole sheet of paper for it. For each month she worked out how many grown pairs there *should* be beside the small ones, which was 1.618 times as many. Then she wrote down by how much the real herd was wrong.

$$-1.618,\ \ 1,\ \ -0.618,\ \ 0.382,\ \ -0.236,\ \ 0.146,\ \ -0.090$$

She looked at the row for a long time. Then she divided each number by the one before, and each time she got the same.

"That's him," she said. "That's your minus rabbit! It isn't an animal, it's the *swinging*. The minus throws it from one side to the other, and the six tenths make it smaller. The first number makes the herd grow. The second one is only the noise at the beginning, and it dies all by itself."

She turned to Edmund. "You did nothing wrong. You were only too early. When you filled in the form, the herd was wrong by four tenths of a pair, and there were only three pairs. Today it is wrong by less than a hundredth of a pair, among a hundred and forty-four. Today you may divide."

"Can't I write 1.6?" asked Edmund. "It's shorter."

"Try it," said the professor.

There is room for three digits after the point. Fill in the form yourself, before the boat sails.

::: {.play #cabbage-form}
![](figs/play-still.svg)

**The cabbage form.** The first delivery is right: 144 crates for 144 pairs. Now choose the number for the box, and look at the next twelve months. A bar below the line means hungry rabbits, and a bar above it means rotten cabbages. On paper: write 144 and 89, and add the last two numbers again and again to get the herds. Beside them, multiply 144 again and again by your number.
:::

## Forty-six thousand

Edmund wrote 1.618 into the box in his best handwriting, and blew on the ink.

"And that's right for the whole year?"

"For every year," said Oliver. He liked large numbers, and now he had a tool for them. "You can even skip the months. If you multiply 1.618 by itself until you have it twelve times, you get 322, nearly to the hair. So in a year from now, you will have a hundred and forty-four times three hundred and twenty-two." He shut his eyes. "Forty-six thousand, three hundred and sixty-eight pairs."

It became quiet in the shed. You could hear the chewing.

"Where?" asked Edmund.

They all looked at the hill, which was not large.

"We've done it the wrong way round," said Alice. "It's like yesterday. We were looking for the right cabbages for the number. But we must make the *number* smaller."

"I don't eat them," said Edmund at once. "They have names."

"You could give some away. Each month the herd becomes 1.618 times as large. What must you multiply by, to bring it back to one?"

Oliver divided one by 1.618. He looked at the result, and then he looked at the sheet with the two roots. "0.618. It's the minus rabbit again! Only the minus is gone."

"So keep sixty-two of each hundred," said Alice, "and give away thirty-eight."

"But to *whom*?" cried Edmund.

Nobody said anything. One after the other, they turned to the window. Below them lay the harbour, and in it lay thirty ships from nine other harbours, and on seven of the ships there were children.

Each ship got two pairs, and the seven with the children got a third. That made sixty-seven pairs, and seventy-seven stayed on the hill. "For seventy-seven I have cabbages," said Edmund. He counted once more, and then he needed his handkerchief.

At five minutes to twelve he crossed out what he had written. In the first box he wrote 77, and in the second box he wrote 1.

"And what about the nine harbours?" asked Oliver, when the green boat had gone. "They'll have forty-six thousand too, one day."

"I've thought of that," said Edmund. On the table lay nine letters to nine cousins. "They sell fences."

The professor wrote his sentence on the back of the old form:

> *At the beginning, every number of a machine has its say. After a while you hear only the largest.*

## The mathematical secret

A rule that makes the next number from the last two is a **linear recurrence**. It looks like a chain, but if you put two neighbours into one arrow, it is a machine, and each step is one turn of the handle. So everything from Thursday helps. Split the first arrow into its parts on the two roads. Each part grows by its own number, and nothing else happens. If you add the parts again, you have the herd of month $n$ without the months before it:

$$F_n=\frac{\varphi^n-\psi^n}{\sqrt5}\qquad\varphi=\frac{1+\sqrt5}{2}\approx1.618\qquad\psi=\frac{1-\sqrt5}{2}\approx-0.618$$

The numbers $F_n$ are the **Fibonacci numbers**, and $\varphi$ is called the **golden ratio**. All the herds are whole numbers, and still the formula needs the root of five twice. The two roots cancel each other each time. And because the part with $\psi$ is always less than one half, you may leave it out and round: the herd of month 12 is $\varphi^{12}/\sqrt5\approx144.001$.

![Figure 3. Each herd divided by the herd of the month before, from month 2 to month 12. The red ring is the month in which Edmund filled in his form.](figs/3-quotients.svg)

The golden ratio does not appear here because rabbits know something about geometry. It appears because it is the largest eigenvalue of their machine. Other farms have other numbers. For each rule of this kind, you find them in the same way:

$$a_{k+2}=p\,a_{k+1}+q\,a_k\qquad\lambda^2=p\lambda+q\qquad a_k=c_1\lambda_1^k+c_2\lambda_2^k$$

The two numbers $c_1$ and $c_2$ come from the beginning, and $\lambda_1$ and $\lambda_2$ come from the rule. This works if $\lambda_1$ and $\lambda_2$ are different. If they are the same, then the machine is like the second winch on Thursday: it has one road only, and the formula needs one more part, $k\lambda^k$.

And what if you don't know the rule? Look again at figure 3. Someone who had never seen a rabbit, and had only the twelve numbers from the notebook, could still read off 1.618 at the end. The machine tells you its largest number by itself, if you let it run.

## Puzzles

1. A cousin of Edmund starts with one grown pair and three small pairs. Write down the size of his herd for six months. Which number belongs in his form in the end?
2. In the marsh harbour, each grown pair brings *two* small pairs each month. Start with one small pair. Find the machine and its two numbers. Which share of the herd must stay each month, so that it always has the same size?
3. There are ten steps from the shed down to the road. Oliver takes one step or two steps at a time. In how many ways can he go down? Begin with a stair of one step, and then of two.
4. On a strange farm, each number is four times the last one minus four times the one before that. It begins with 0 and 1. Find the next four numbers, and a formula for all of them.

::: answers
**1.** 4, 5, 9, 14, 23, 37. The last quotient is about 1.61, and in the end the form needs 1.618. The beginning is different, but the machine is the same. **2.** The machine is $\begin{pmatrix}1&1\\2&0\end{pmatrix}$ with $\lambda^2-\lambda-2=0$, so the numbers are 2 and $-1$. The herds are 1, 1, 3, 5, 11, 21. In the long run they double, so one half must stay. The swinging never becomes smaller here, but beside a herd that doubles, nobody hears it. **3.** His last move is one step or two steps. So the ways for ten steps are the ways for nine plus the ways for eight: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89. There are 89 ways. **4.** 4, 12, 32, 80. The equation $\lambda^2=4\lambda-4$ has the root 2 twice, and the formula is $k\cdot2^k/2$.
:::

## Where the story is not quite true

Real rabbits are not so tidy. A doe has from three to seven young ones at a time, the young ones need three or four months and not one until they are grown, and rabbits do die, even on the best farm. The rule in Edmund's notebook is eight hundred years old, and it was made for people who learn to add. A more careful rule has more numbers, for each age one, but the end of the story is the same: after a while, only the largest is heard. And please do not take rabbits to a place that has none. In Australia, a man let some out for hunting in 1859. Ten years later, people shot two million in a year, and there were no fewer rabbits than before.

## On the landing

In the evening they sat at the end of the pier. On thirty decks people were feeding rabbits, and in the bay the buoys for the race were already in the water. Oliver had written a poem, and Alice read it aloud. She counted something on her fingers, and then she counted it again.

::: verse
| One
| pair,
| then two,
| and then three.
| Five went to the hay.
| Eight were at the cabbage today.
| Thirteen have eaten the fence, and they are on their way.
:::

"It grows," she said. "One, one, two, three, five, eight, thirteen. You've counted the *syllables*!"

"The next line has twenty-one," said Oliver. "After that the notebook is too narrow."

She took out her own notebook. She had not looked at the water yet. She wrote: *four and a sixteenth squares east, one and fifteen sixteenths north.* Then she stood up, laid the chart on the railing, and looked for the red boat.

It lay exactly there.

Oliver said nothing for a while. "You wrote that down *before*," he said.

"It's like the swinging of the herd. Each evening it moves half as far as the evening before." She turned back the pages, to Monday. "So there must be a machine that does it. I've got everything that comes out of it, Oliver. I've got six days. But I have no idea what it is, or where."

Under the pier, the tide had turned. Without a sound, the water ran out of the harbour over the old stone.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Who was it? · The man with the wall**

Leonardo of Pisa was born in about 1170. His father worked for the merchants of Pisa in Bugia, which is Béjaïa in Algeria today, and there the boy learned to calculate with the Indian numerals. In 1202 he wrote a thick book about them, the *Liber abaci*. One of its problems begins: "A certain man put a pair of rabbits in a place surrounded on all sides by a wall." A wall, not a fence! He himself sometimes used the name Bigollo, which may mean a traveller or a good-for-nothing. In 1240 the city gave him a salary, and the decree calls him "the serious and learned Master Leonardo Bigollo". Today he is better known by his nickname, Fibonacci. The formula with the root of five has the name of Jacques Binet, who found it in 1843. Abraham de Moivre had found it by 1718.

*Source: MacTutor, "Leonardo Pisano Fibonacci" and "Jacques Philippe Marie Binet".*
:::

::: card
**How it happened · The poets were first**

In the old verses of India, a short syllable takes one beat and a long syllable takes two. How many lines can you make that have exactly six beats? The last syllable is short or long. So you add the number of lines with five beats and the number of lines with four. The scholar Hemachandra, who lived in Gujarat, gave this rule in about 1150, when he wrote about poetry and not about mathematics. Gopala had the numbers before 1135, and Virahanka had them some hundreds of years before that. They run 1, 2, 3, 5, 8, 13. So these numbers belonged to the poets first, and the rabbits came about fifty years after Hemachandra.

*Source: Florian Luca and Vandita Patel, "On perfect powers that are sums of two Fibonacci numbers", 2017; Subhash Kak, "The Golden Mean and the Physics of Aesthetics", 2004.*
:::

::: links
**Next tale:** 8.8, *The Arrow That Wins after a Thousand Times*. Alice has six days in a notebook, and no drawing of the machine.

**Look back:** 8.4, *The Machine Becomes Simple*, where each road gets its own number, and 8.6, *The Arrow in the Imaginary World*, where a number becomes smaller in time.

**A postcard from the station S18** (The Bread Room): *"Dear Edmund, our dough has one number only, and it doubles while we sleep. Yours has two. Be glad that the second one is small. Edmund & Sons, Sourdough Branch."*

**A postcard from the station D1** (The City of Bridges): *"Dear Oliver, we count the ways to climb a stair and to pave a path, and behind every second door we find rabbits. Are they yours? Edmund & Sons, Paving Branch."*

**In the Math3 Handbook:** A1, section 8.7, proposition `prop:eig-recurrence`, example `ex:eig-fibonacci` and corollary `cor:eig-two-term`.
:::
