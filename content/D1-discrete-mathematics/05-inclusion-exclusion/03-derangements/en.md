---
title: Not One Is Right
---

::: sofar
**The story so far.** In the dark the night watch put a hundred and sixty letters into a hundred and sixty envelopes, one into each, and he read no name. The envelopes are shut until the *Report of a Misfortune* is complete. Two of its questions are answered. The third one says: *How great is the chance that not one letter is in its right envelope? Three places after the point.* Oliver bets a week of washing-up that at least one is right. Fendrisk, the officer of the flags, bets that none is.
:::

On Tuesday one could not get up the stairs of the pigeon post, because the town was sitting on them.

It sat in two columns. On the left, next to the wall, sat those who were on Oliver's side. On the right, next to the rail, sat those who were on Fendrisk's. The baker went up and down between them with a basket and sold rolls to both.

"One is right," said the left side. "There are a hundred and sixty letters. That's a hundred and sixty tries. If you try a thing a hundred and sixty times, it works once. That's what trying is for."

"NOT ONE!" said the right side. It was mostly Fendrisk. He stood right at the bottom by the door, because that was the farthest away from everybody. "THERE ARE A HUNDRED AND SIXTY ENVELOPES. THE LETTER WANTS ONE OF THEM. A HUNDRED AND FIFTY-NINE ARE WRONG. OVER."

![Figure 1. The stairs of the pigeon post on Tuesday. On the left are those who say that at least one is right, on the right those who say that none is.](figs/3-stairs.svg)

"And what does the office say?" asked Alice.

Postmaster Gurrisk sat on the top step in his cap, and the chick sat on it. "I'm hoping," he said, "that perhaps only one is wrong. That would be a small misfortune."

Alice thought about it. "And into whose envelope did it go?" she asked.

Gurrisk opened his mouth. If one letter lies in a wrong envelope, then it lies where another one should be. "Oh," he said. So there are none wrong, or at least two, but never one.

## Two good reasons

"Both sides are right," said Professor Abel.

This was not well received.

"Each letter is right with a chance of one in a hundred and sixty," he said. "That's little. Fendrisk says so. But there are a hundred and sixty of them. That's much. Oliver says so. The more letters there are, the more tries you have, and the worse each single one gets. Both of you are pulling at the same rope." He sat down between them. "I only want to know who pulls harder."

"With a thousand letters I'd pull harder," said Oliver.

"WITH TEN THOUSAND I WOULD," said Fendrisk.

Stop here for a moment and take a side. When more and more letters are put into envelopes in the dark, the chance that not one is right goes somewhere. Does it go down to nothing, as Oliver says? Does it go up to certainty, as Fendrisk says? Or does it stay somewhere in between?

"One doesn't know that before one has tried it," said Fendrisk, and for once he said it quite softly. So they tried it.

## Four hats and a mailbag

They could not try it with letters, because of the inspector. They did it with hats. Four people from the stairs threw their hats into a mailbag. Gurrisk shook it, held it shut in front so that one could not look in, and each of them took one hat out and put it on. If nobody had their own hat, the right side cheered. If somebody had it, the left side cheered. Then all the hats went back into the bag.

The ropemaker Dallisk looked good in the cap of the baker. The baker was not allowed to be seen in the hat of the pilot. After sixty rounds they had to stop, because somebody had sat down on the bag.

"Thirty-seven times somebody was right," said Alice, who had made the strokes. "Twenty-three times nobody."

"So I win," said Oliver.

"More often," said Alice. "But not always. Not nearly."

She did not trust hats. A bag can lie. She sat down on the landing, half way up, where there was room, and began with the smallest case that there was. With one letter there is one way, and it is right. With two letters there are two ways: both right, or both wrong. With three there are six ways, and two of them have nobody in the right place.

For four letters she needed the whole landing. There were twenty-four ways, and she wrote each one on its own slip. Oliver had enough of those. He sorted them.

![Figure 2. All the ways to put four letters into four envelopes. A green square is a letter that is right. Nine of the twenty-four ways have no green at all.](figs/3-ways.svg)

"One way with four right," he said. "Six with two right. Eight with one. None with three, we've had that." He put his hand on the last pile. "And nine with none. Nine of twenty-four."

| letters | all ways | not one right | the chance |
| --- | --- | --- | --- |
| 1 | 1 | 0 | 0 |
| 2 | 2 | 1 | 0.5 |
| 3 | 6 | 2 | 0.333 |
| 4 | 24 | 9 | 0.375 |

"First it goes up, then down, then up again," said Alice. "Like somebody who can't find the light switch."

Nobody wanted to do the slips for five letters. For a hundred and sixty letters the number of ways has 285 digits. There was not enough paper for that in the City of Bridges, nor anywhere else.

## Today it is a fault to be right

It was Alice who looked up at the wall. The fifteen nails of yesterday were still there.

"We don't have to look at all of them," she said slowly. "We did that yesterday too. We counted the letters with no fault, and for this we only needed the lists of the faults."

"Which fault?" asked Oliver. "Wet?"

"Being right." She was already looking for a pencil. "Today it's a fault to be right. The first list has all the ways in which letter 1 is right. The second has those in which letter 2 is right. And we want the ways that are on no list at all."

"And how long is such a list?"

"If letter 1 is right, then the other three can lie as they like. That's six. And it's six for each letter." She wrote it down. "Four lists with six ways each. Then the pairs. If two are right, the other two can still change places, and that makes two ways. There are six pairs. Then the threes, there are four of them with one way each. And then all four."

$$24 - 4 \cdot 6 + 6 \cdot 2 - 4 \cdot 1 + 1 = 9$$

Oliver looked at his pile of nine slips and then at the line. The line had taken Alice less time than the pile had taken him. "Do five," he said.

She did five. All the ways were 120. Five lists with 24 ways each, ten pairs with 6, ten threes with 2, five fours with 1, and one for all.

$$120 - 120 + 60 - 20 + 5 - 1 = 44$$

"Forty-four of a hundred and twenty," said Oliver. "Is that more or less than nine of twenty-four?" It is annoying to compare such things. So he did what one does then, and he divided each piece of the line by 120. He did the same for the line with four letters, by 24. He wrote them one under the other. Then he was quiet for quite a long time, and with Oliver one notices that.

$$\begin{aligned} \text{4: } & 1 - 1 + \tfrac12 - \tfrac16 + \tfrac1{24} \\ \text{5: } & 1 - 1 + \tfrac12 - \tfrac16 + \tfrac1{24} - \tfrac1{120} \end{aligned}$$

"It's the same," he said. "It's the same line. With five letters it's only one piece longer."

"Is that always so?" asked the professor.

"Always! Look, here. More lists, but each one is a smaller part of everything. That's the rope! The one side pulls more, and the other pulls just as much." He pointed with the pencil, and it left a stroke on the wall. "The pairs are always a half of all the ways. With four letters, with five, with ten thousand. The threes are always a sixth. A letter more never changes what's already there. It only puts one more crumb at the end, and the crumbs get so small that nobody can see them."

Alice did six letters to be sure: 265 ways of 720. Then she put a stroke under the table and wrote down the chances once more, and one could see how the light switch was found.

$$0, \quad 0.5, \quad 0.333, \quad 0.375, \quad 0.367, \quad 0.368$$

![Figure 3. The chance that not one letter is right, for one letter to ten letters. From six letters on, one no longer sees it move.](figs/3-chance.svg)

"So for a hundred and sixty..." said Gurrisk.

"It's the same as for ten," said Oliver. "And the same as for ten thousand. It doesn't go to nothing, and it doesn't go to certainty. It stays."

Down by the door Fendrisk had listened with his mouth open. "THEN WE HAVE BOTH LOST," he said, and he sounded rather pleased, because now there was something that he and somebody else had in common.

"Read it out," said Gurrisk. "So that they hear it on the stairs too."

Professor Abel stood up in the open door of the pigeon post. He has a good voice for stairs. "The chance is a little more than one in three," he said, "that not one letter is right."

## The door

It was quiet for a moment. Then the left side and the right side began to eat their rolls together.

Alice was looking down the stairs. On the third step from the top, behind the open door where nobody could see him, there had been somebody. It is not possible to hear him come, and so it is not possible to hear how long he has stood there. She saw only the hat. It was the tall one. It went down the stairs, close to the wall, past the bakers and the pilots and the people with rolls. People moved their feet to one side without looking up.

"Wasn't that the night watch?" she said.

On the third step lay a small bag of corn with a bow round it.

"What did he hear?" asked Oliver.

Alice said it over to herself, as one hears it through a door that is half closed. *A little more than one in three. That not one letter is right.* The first half one would perhaps not hear at all.

"But that isn't what it says!" said Oliver. "It says that nearly two times out of three at least one of them is right! It says that nobody in the world would have done it better in the dark, not with ten letters and not with..."

"You're saying it to me," said Alice. "Somebody should have said it to him."

They ran down the ninety-one steps, and that takes longer than one thinks. On the lowest step stood the lantern. It was not lit, and it had been put down carefully, with the handle to the wall, so that nobody would fall over it.

![Figure 4. The lowest step in the evening. The lantern of the night watch stands there, and he does not.](figs/3-lantern.svg)

They ran to the tower over the fish market. The window in which one can see at each hour what time it is was dark. They called up. They called once more and listened, but nobody answered, or in any case nobody did it loudly.

"He's gone," said Oliver. "He's gone away with the evening ferry. I would."

## The mathematical secret

An arrangement in which nothing is in its own place is called a **derangement**. $D_n$ is the number of derangements of $n$ things. If you choose $k$ things that are to be right, there are $\binom{n}{k}$ choices, and the rest can lie in $(n-k)!$ ways. The product is always

$$\binom{n}{k} (n-k)! = \frac{n!}{k!}.$$

This is Oliver's crumb. The principle of yesterday puts the signs in front:

$$D_n = n! \left( 1 - \frac1{1!} + \frac1{2!} - \frac1{3!} + \dots + (-1)^n \frac1{n!} \right).$$

The chance is $D_n / n!$, if all orders are equally likely. That is the sum in the brackets. It goes to $1/e = 0.36787\dots$, where $e = 2.71828\dots$ is the number of growth. The distance is never greater than $\frac{1}{(n+1)!}$, and for ten letters that is already less than one in thirty-nine million.

For the number itself there is a short way: $D_n = n \, D_{n-1} + (-1)^n$. So one gets $0, 1, 2, 9, 44, 265, 1854$, each from the one before.

::: verse
| "More letters, more chances!" says one on the stairs.
| "More ways to go wrong!" says his friend.
| And both of them pull at the number like bears,
| and it stands nearly still in the end.
|
| For ten or ten thousand that lie in the dark
| the answer is nearly the same:
| a little bit over one third is the mark
| that not one lies under its name.

*They sang it on the stairs in the afternoon, the left side and the right side in turn. In the evening nobody sang it.*
:::

::: {.play #dark-post}
![](figs/play-still.svg)

**Not one at home.** Four letters lie in four envelopes. Tap two letters, and they change places. Look for all the ways in which not one is right. There are nine of them. Then let the night watch do it: choose how many letters there are, and let him work a hundred nights. *On paper: take the ace to the ten of two suits, shuffle both, and turn them over in pairs. How often is there no pair at all in twenty rounds?*
:::

## Puzzles

1. With four letters, which is more likely: that none is right, or that exactly one is? And with five letters?
2. There are 265 ways for six letters with none right. Find the number for seven letters without a list.
3. Five people each take a coat from the hook in the dark. In how many ways do exactly two of them get their own?

::: answers
**1.** With four letters it is none, with 9 ways against 8. With five it is exactly one, with 45 ways against 44, because you choose the one that is right in 5 ways and the other four must all be wrong, and that goes in 9 ways. The two take turns being in front, always by one way. **2.** $7 \cdot 265 - 1 = 1854$. **3.** In 20 ways. There are 10 choices for the two who are right, and the other three can all be wrong in 2 ways.
:::

## Where the story is not quite true

The whole sum stands on one word: in the dark. It means that each of the ways is as likely as each other one. A storm is good at mixing, but not perfect. If letters lie next to their envelopes when they fall down, then somebody who puts in the nearest one is right more often. Alice was right not to trust the bag. The bag was right to be a bag: after sixty rounds one is close to the chance, but one is not there yet.

And a chance says nothing about this one night. A hundred and sixty letters lie in a hundred and sixty envelopes, and either one of them is right or none is. That was decided long before anybody did a sum. Only nobody knows it.

## On the landing

There were three plates. Oliver washed them, for he had lost, and nobody made a joke about it.

At six o'clock no red coat went by. At seven o'clock no blue one went by either. People stood at their windows with the card in their hand and looked at the street. It lay there and was empty. Later the lights went out, one after the other, but nobody slept well, for if you wake up in the night, you would like to see that somebody is awake.

Oliver woke up. It was dark. He looked out of the window, and he did not know if it was one o'clock or five. Outside it was so quiet as if somebody were going by.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**How it happened · A game that would take a lifetime**

In France people once played a card game with the name *Treize*, thirteen. The dealer turns over cards and counts aloud from one to thirteen. If he names a card just when it comes, he wins. If he gets to thirteen without that, he pays. Pierre Rémond de Montmort described it in a book on games of chance in 1708, and he asked how great the advantage of the dealer is. Jean Bernoulli wrote back to him on 17 March 1710 that the sum would be too long, and that "a lifetime would not suffice to complete it". Three hundred years later two mathematicians gave the sum to a computer, and it was complete.

*Source: Peter G. Doyle and Charles M. Grinstead, "Solution of Montmort's Problême du Treize", draft of 2010.*
:::

::: card
**Somebody was wrong · The letter that is never itself**

The Enigma was a machine that German soldiers used in the Second World War to make messages secret. You pressed a key, and another letter lit up. A part in the machine, the reflector, sent the current back through the wheels, and because of it a letter could never become itself. That looks like a good thing, for what is changed is hidden. But it told the other side something about each message: if they guessed a word, and one letter of it stood in its own place, the guess was wrong there. "This was a very grave mistake in the design," writes Tony Sale, who explained the machine wheel by wheel.

*Source: Tony Sale, "The components of the Enigma machine", Codes and Ciphers.*
:::

::: links
**Next tale:** 5.4, *Nobody Goes Home without a Letter*, for the baker begins at four when he sees the night watch, and there was nobody to see.

**Look back:** 1.3, *Three Coats and Four Hats*, where the night watch had seven things on a rope and twelve hours to fill.

**A postcard from the station S13** (Data and Chance): *"Dear Oliver, at our party forty guests brought forty presents, and we handed them out in the dark. Two guests got their own back and were delighted. We don't know what this means. Edmund & Sons, Branch for Presents."*

**In the Math3 Handbook:** D1, section 5.3, the definition `def:derangement`, the theorem `thm:derangement-count`, the propositions `prop:ie-derangement-step` and `prop:ie-derangement-limit` and the example `ex:ie-fixed-points`.
:::
