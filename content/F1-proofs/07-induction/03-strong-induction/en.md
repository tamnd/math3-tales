---
title: Stamps of Four and Five
---

::: sofar
**The story so far.** By Saturday night each lamp on the long staircase has to burn, or the snow plough gets stuck and the seventh gate stays shut. Each lamp lights the next one with a brass hand, and since yesterday the landing with its 64 squares has a floor and a light. But now the stairs run between houses. Here the lamps have no hands, and a man in slippers has told Oliver when he lights his: when there is a letter.
:::

"Why only when there's a letter?" asked Oliver.

"What else would I need a light for?" said the man in slippers. "I know where my chair is. But a letter has to be read."

It was the same at the next house, and at the one after that. The houses stood in a row beside the stairs, a door and a lamp, a door and a lamp, all the way up. Behind each door sat somebody with a box of matches and waited for the post.

"Then we'll write to them," said Alice. "All of them."

The post office was the hut below door one. Behind the counter sat the postmistress and knitted, and beside her a pair of skis leaned at the wall.

"A letter to door one costs one," she said. "To door two it costs two. To door fifty it costs fifty, for that's how far I have to carry it. I read the stamps, I go up that many doors, and there I push it in."

"And if somebody sticks on too much?" asked Oliver.

"Then it goes too far. I don't read the address. I read the stamps."

She pulled out a drawer. In it lay blue stamps with a herring, and red stamps with a goose. "The herring is four," she said. "The goose is five."

Oliver looked into the drawer. He looked under the drawer. "And the one?" he asked.

"There used to be a one, with a snail. Then everybody bought snails. A letter came to door forty, and it had forty snails on it, front and back, and the edges, and nobody could see who it was for. They've been abolished."

## Letters to the lower doors

The letter itself was short. *Please light your lamp now, and on Saturday evening again. Leave it burning until the plough has passed. Yours, Ixvern, keeper of the lamps.* Alice and the professor copied it and folded it, and Oliver had the stamps.

"Door one," he said. "That won't go. Two won't, and three won't. Four is a herring! Five is a goose!" He licked. "Six won't. Seven won't. Eight is two herrings, nine is one of each, ten is two geese. Eleven..." He laid herrings and geese beside one another for some time. "If there's a herring on it, seven are left. If there's a goose on it, six are left. And we've had those. It won't go."

"One, two, three, six, seven and eleven," said the postmistress. She put down her knitting, opened the window, took a deep breath, and shouted "Door ONE!" up the stairs. "Door TWO!" In the drawers the coins jumped. "They light the lamp to see who's shouting," she explained. "But eleven is the last one that hears me."

"And above that?" asked Alice.

"Above that they need a letter."

"Twelve is three herrings," said Oliver. "So that goes." He was already reaching for the next envelope when his hand stopped in the air. He looked at the three herrings. "And one more herring?" he said. "Then it goes to sixteen. And one more, to twenty. And one more..."

He jumped up so quickly that the stamps flew.

"It's a hand!" he shouted. "The herring is a hand! If a letter goes to a door, then with one more herring it goes four doors further. Four! It reaches four doors up! And it doesn't matter which door! And the match is door twelve. I haven't forgotten it!" He turned round to the professor. "It's true for all doors from twelve on. Isn't it?"

The professor was busy with an envelope. He had been licking glue since breakfast, and he could not get his lips apart. He only lifted one finger and pointed at the skis.

"He means that I should start," said the postmistress.

## A comb

She carried them up in the afternoon, twelve, sixteen, twenty, and so on, each letter with one more herring than the one before. When it got dark they all went out in front of the hut and looked up.

You can see it before they do. One match at door twelve, and a hand that reaches four doors. What do the stairs look like tonight? And with how many matches would Oliver have had to begin?

![Figure 1. Tuesday evening. Oliver's letters have come, and each has one more herring than the one before.](figs/1-comb.svg)

At the bottom it was bright, there the shouting had helped. But from door twelve on it looked like a comb that somebody has sat on. A light, three dark doors. A light, three dark doors. Up to the top.

"They all light the fourth one," said Alice.

"But I had the match," said Oliver. "And I had the hand." He was close to tears, or perhaps it was the wind. "What else is there?"

"What does door thirteen need?" asked Alice.

"A letter to door nine, and a herring. And we have nine, that was one of each. No, wait." He counted on his fingers. "Yes! Nine and four. A goose and two herrings. That goes!"

"And fourteen?"

"Ten, and a herring. That goes, too."

"And fifteen?"

"Eleven, and a herring." He stopped. "Eleven doesn't go. So fifteen..."

"Three geese," said the postmistress. She did not look up from her knitting. "I don't need eleven for that."

Alice had taken a pencil and drawn four doors on the back of an envelope, side by side. "Your hand jumps over three doors," she said. "And they can't light themselves. Each of them needs its own match. Twelve, thirteen, fourteen, fifteen. That's four matches, because the hand reaches four doors."

"And sixteen?"

"Sixteen has twelve."

"And seventeen has thirteen," said Oliver, "and eighteen has fourteen, and nineteen has fifteen, and twenty has sixteen, and that one's done already." He was walking up and down in the snow. "And then there's always one four doors further down that's done already! Always!"

![Figure 2. Four doors have to be done by hand. Each door above them finds a finished one four doors further down.](figs/2-four.svg)

"With the lamps one only had to ask the neighbour," said Alice. "The one just below."

"The neighbour's no use here," said Oliver. "I haven't got a snail."

"No. But when I get to a door, *all* the doors below it are done, from twelve on. Not only the neighbour. So why should I only ask the neighbour? I can ask whichever one can help me."

The postmistress let her needles sink. "I've always done it like that," she said. She pulled a thick book from under the counter. In it stood each door, and beside it the stamps. "Somebody comes and wants to write to eighty-seven. Do I start to count? I turn back four doors, there stands eighty-three, I copy that and I stick on a herring."

"And if eighty-three isn't in it yet?" asked Oliver.

"Then I turn back four more. At some time or other I'm at the front."

"And there?"

She opened the book at the first page. It had four lines, and they were written in red ink.

They stuck stamps until midnight. The professor had to be given warm water before he could say good night.

## The mathematical secret

Let $P(n)$ be the sentence "a letter to door $n$ can be paid with stamps of $4$ and $5$". For whole numbers $a$ and $b$ from $0$ on, that is $n=4a+5b$. We claim that $P(n)$ is true for each $n\ge 12$.

**The matches.** $12=4+4+4$, $13=4+4+5$, $14=4+5+5$ and $15=5+5+5$.

**The hand.** Let $n\ge 16$, and suppose that all the doors from $12$ up to $n-1$ are done. The door $n-4$ is one of them, for $n-4\ge 12$. So there are stamps for $n-4$, and with one more herring they are stamps for $n$.

That is a proof, and it is called **strong induction**. In general it goes like this. If $P(n)$ follows for each $n$ as soon as $P$ is true for *all* the numbers below $n$, then $P$ is true for all numbers. In 7.1 one was allowed to use only the neighbour. Now one may use everybody who is already done.

That sounds as if one had been given a present, but it is the same rule. Let $Q(n)$ be the sentence "all doors up to $n$ are done". If all the doors up to $n-1$ are done, and from this one gets door $n$, then all the doors up to $n$ are done. So $Q(n-1)$ gives $Q(n)$, and that is the old brass hand from one neighbour to the next. It only carries more.

How many matches does one need? As many as the hand jumps over, and one more. For each $n$ one has to ask: *does the door that I'm using belong to those that are done?* At $n=16$ it is door $12$, and that is right. At $n=15$ it would be door $11$, and nobody has ever sent a letter there. So $15$ needs a match of its own. Oliver had a good hand and one match, and he got every fourth door.

::: {.play #herring-goose}
![](figs/play-still.svg)

**Herring and goose.** Stick stamps on envelopes and send them. The postmistress goes as far as the stamps say. Then press the big button, and each letter that has arrived goes on with one more herring, again and again. With how few letters written by yourself do all the doors get light that can get any? On paper, write the numbers from 1 to 24 in a row and draw arcs from each door to the fourth one after it.
:::

## Try it at home: a bar of chocolate

Take a bar with 24 squares, 6 by 4. Break one piece in two along a line, and then one of the pieces, and so on, until only single squares are left. Never break two pieces at once. Before you begin, everybody says how many breaks it will take. Then two people do it in two quite different ways. Each time it is 23.

Why? One break makes two smaller bars, with $a$ and $b$ squares, and $a+b=24$. Suppose we know it for all smaller bars: they take $a-1$ and $b-1$ breaks. With the first break that makes $(a-1)+(b-1)+1=24-1$. Nobody knows beforehand how big $a$ will be, so one has to know it for *all* the smaller bars and not only for the one with 23 squares. And what is the match? A single square. It takes no break, only a mouth.

![Figure 3. One break makes two smaller bars. Whichever they are, one already knows about them.](figs/3-chocolate.svg)

## Puzzles

1. In another valley they have stamps of 3 and of 5. Which doors never get a letter? From which door on do all of them get one, and how many matches does the proof need?
2. "The neighbour is of use after all," says the postmistress. "If somebody has stamps for door $n$ and wants to go to $n+1$, I swap one stamp, or else three." What does she swap? Why is that always possible from door 12 on?
3. Each number from $2$ on is a prime number, or it can be written as a product of prime numbers, as $60=2\cdot 2\cdot 3\cdot 5$. Prove it with strong induction. Which numbers does $60$ ask for help, and why does it not ask $59$?

::: answers
**1.** Doors 1, 2, 4 and 7 get none. From 8 on it works: $8=3+5$, $9=3+3+3$, $10=5+5$. Those are three matches, for the hand with a 3 reaches three doors. **2.** She takes off a herring and puts on a goose, and that is one more. If there is no herring, there are only geese, and from door 12 on there are at least three of them. She takes off three geese and puts on four herrings, and $16=15+1$. So here ordinary induction is enough, with a single match at door 12. **3.** Let $n\ge 2$, and suppose it is true for all numbers from 2 up to $n-1$. If $n$ is a prime number, nothing is left to do. If not, then $n=a\cdot b$ with two numbers that are smaller than $n$ and not smaller than 2. Both are products of prime numbers, so $n$ is one, too. For example, $60$ asks $6$ and $10$. The neighbour $59$ is no factor of $60$ and knows nothing about it.
:::

## Where the story is not quite true

No post office carries a letter too far because too much was paid. And four matches are not always the best one can do. Puzzle 2 shows a proof with one match and a cleverer hand. The number of matches does not belong to the claim, it belongs to the proof. What stays is the question that has to be asked at each step: who is it that I am asking, and is that one done already?

## On the landing

It took them until Wednesday afternoon. Then the last letter was on its way, with so many herrings that it smelled a little. The professor had written something for the postmistress, and she had hung it above the counter, so that people would stop asking.

::: verse
| Three herrings for twelve, and three geese for fifteen.
| For thirteen and fourteen you mix them between:
| one goose and two herrings, two geese and one fish.
| Now write me a letter to which door you wish.
| Go down by four doors till you come to these four,
| and pay me one herring for each time, no more.
:::

"How many doors are there, in fact?" asked Alice.

"I was going to count them once," said the postmistress. "Then there was a parcel." She was looking out of the window. "There was a cat, too, on Sunday. It went past without a stamp."

It got dark, and up on the stairs somebody opened a door, and somebody else opened one, and then all of them did. There was a rustling, as if the whole staircase were reading. One lamp came on, and another one, and in between, and further up. There was no comb any more. It was a row of lights from the hut to the clouds. Beyond the last house, the postmistress said, the lamps had hands again.

![Figure 4. Wednesday evening. Everybody has a letter, and everybody needs a light to read it.](figs/4-row.svg)

Oliver did not say anything. He was counting herrings in his sleep, with his head on the counter.

Then the speaking tube beside the door whistled.

"The mayor has been here," said the voice of Ixvern. "The one with the bell, from the town. She's been looking up at you since six, through her telescope. She says it's very fine." He coughed. "She says there's one that's dark."

"Which one?" asked Alice.

"She didn't say. She says it isn't on her list."

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**How it happened · Sylvester's stamps**

James Joseph Sylvester was one of the great English mathematicians of the 19th century, and he liked to send puzzles to a journal, the *Educational Times*. One of them goes like this: "I have a large number of stamps to the value of 5d and 17d only. What is the largest denomination which I cannot make up with a combination of these two different values." The d stands for penny. The answer is 63, and one can find it as the postmistress does. As soon as five sums in a row can be paid, one more stamp of 5 pays all the later ones.

*Source: MacTutor History of Mathematics, James Joseph Sylvester.*
:::

::: card
**It really happened · Forty-three pieces**

When Chicken McNuggets were new in 1979, one could buy them in packs of 6, 9 and 20. Two mathematicians, Scott Chapman and Christopher O'Neill, have written an article about the question which numbers one could order. One pack of 6 is 6, and 6 and 9 are 15. But nobody could order exactly 43. From 44 to 49 it works each time, and that is six numbers in a row. So one more pack of 6 reaches all the later ones, and 43 is the largest number that nobody could have. The article calls the others "McNugget numbers".

*Source: Scott Chapman and Christopher O'Neill, Factoring in the Chicken McNugget Monoid, arXiv 1709.01606, 2017.*
:::

::: links
**Next tale:** 7.4, *The Smallest Culprit*. One step is said to be dark, among so many. Oliver wants to look at all of them.

**Look back:** 7.1, *The First Lamp and the Next*. In its first puzzle a smith makes long hands, and they need two matches. The herring is such a hand.

**A postcard from the station S3** (Multiplying and Dividing): *"Dear Oliver, we pack eggs in boxes of four and of five. A customer wants eleven. We have offered him twelve. We have offered him ten. He is still standing in the shop. Edmund & Sons, Egg Branch."*

**In the Math3 Handbook:** F1, section 7.3, theorem `thm:strong-induction`, example `ex:ind-stamps`, proposition `prop:ind-prime-product`, pitfall `pit:ind-few-base-cases`, and figure `fig:strong-induction-ladder`.
:::
