---
title: The Machine Becomes Simple
---

::: sofar
**The story so far.** The storm of Sunday night bent the machines of Red Roof Village. The children know how to ask a machine for its numbers, and how to find the roads that it does not turn. Each number has a drawer, and in the drawer lies a road, or a whole wall. On Wednesday evening Alice wrote something down and did not know what it was. Then the great winch began to scream.
:::

By Thursday evening the great winch had stopped screaming, and that was all that anyone could say for it.

It stood at the end of the first pier, and two ropes ran down from it into black water. On the other end of the ropes lay the barge *Patience* with nine thousand roof tiles. She had gone down in the storm, straight across the mouth of the harbour, and as long as she lay there, no boat could come in and no boat could go out.

"There is water enough to float her off at high tide," said Sorrel. "High tide is at midnight. Tomorrow's is a foot lower, and so on down until next week." Sorrel was the harbour master. She was a small person with a large voice, and she had not slept since Sunday. "So it is tonight, or there is no regatta."

"Then turn the winch," said Oliver.

"I don't turn it. *That* turns it." She pointed up. In the tower over the winch hung a stone as large as a cart. If you let it go, it sank down its shaft and turned the winch exactly a hundred times, and then it lay at the bottom. "There was a brake. It's in the bay. Once the stone is off, nobody stops it, and it takes four horses and a day to pull it up again."

![Figure 1. The great winch on Thursday evening. One rope holds the bow of the barge and the other holds the stern. The stone in the tower will turn both drums a hundred times.](figs/1-winch.svg)

There were two drums, one for the bow rope and one for the stern rope. On the bow drum were thirty feet, and on the stern drum ten, because the barge lay crooked in the mud. Between the drums sat two small wheels. In a healthy winch they gave each drum a little more rope at every turn, a hundredth of what it already had, so that a full drum pulled faster than an empty one. But the storm had thrown the wheels across. Now each drum got a hundredth of what was on *the other*.

"At the end," said Sorrel, "each rope must have at least fifty-four feet on its drum, or that end of her stays in the mud. And neither may have more than sixty, or the hook goes into the wheel and tears out. So before I let that stone go, I should like to know where it stops."

## A hundred lines

It was eight o'clock. Oliver sat down on a coil of rope, licked his pencil and began.

| Turn | Bow drum | Stern drum |
| --- | --- | --- |
| 0 | 30 | 10 |
| 1 | 30.1 | 10.3 |
| 2 | 30.203 | 10.601 |
| 3 | 30.30901 | 10.90303 |

It was not difficult. It was only long. In line seven the bow drum had 30.7633605212101 feet, and Oliver had to turn the notebook sideways.

"You could leave out the small ones," said the professor.

"Then it's still three minutes for each line," said Oliver. "Three hundred minutes. That's five hours, and high tide is in four." He looked at the stone. "And if it comes out wrong, I must begin again with other numbers."

"Then it is not a hundred lines," said Sorrel. "It is a hundred lines for every question."

Alice did not help. She was writing down where the red boat lay, because she did that every evening before it got dark. It was at four and a quarter squares east and one and three quarters north. Once more it had gone half as far as the day before. She closed the book, and then she opened it again, one page earlier.

*Each part does what is written on its drawer.*

She had written that yesterday without knowing what for.

## Straight and crooked

"Stop counting," she said. "What if both drums had the same?"

"They don't."

"But if. Twenty and twenty."

"Then each gets a fifth of a foot. Twenty point two and twenty point two." Oliver looked up. "They stay equal. It's a road. Its number is 1.01."

"And ten more on the bow, and ten less on the stern?"

"You can't have ten feet less than nothing on a drum."

"It isn't rope," said Alice. "It's a difference. Do the sum."

He did it. The ten lost a tenth, because the other one was minus ten. The minus ten gained a tenth. So the difference was nine point nine on both sides, one up and one down, and it had kept its road too. Its number was 0.99.

$$\begin{pmatrix}20\\20\end{pmatrix}\longmapsto1.01\begin{pmatrix}20\\20\end{pmatrix}\qquad\begin{pmatrix}10\\-10\end{pmatrix}\longmapsto0.99\begin{pmatrix}10\\-10\end{pmatrix}$$

"Now put them together," said Alice.

$$\begin{pmatrix}30\\10\end{pmatrix}=20\begin{pmatrix}1\\1\end{pmatrix}+10\begin{pmatrix}1\\-1\end{pmatrix}$$

"Twenty straight and ten crooked," said Oliver slowly. "That's our barge."

"And the two parts do not know about each other. The winch makes the straight part larger, every turn, by one in a hundred. It makes the crooked part smaller, every turn, by one in a hundred. That's *all* it does. It never did anything else. It only looks like a muddle because we ask it about the bow and the stern."

She took the chalk. On the boards of the pier the harbour people had long ago drawn a net of squares, so many feet for the bow this way, so many feet for the stern that way. Alice drew new streets across it, along the two roads. The old net was still there, underneath, and the barge was at the same spot as before. But now it had another address. It did not live at thirty and ten any more. It lived at twenty and ten.

![Figure 2. One winch and two maps. On the left, both numbers change at each turn and each needs the other. On the right are the streets that Alice drew. Along one street everything grows and along the other everything shrinks, and neither needs to ask the other.](figs/2-maps.svg)

## Sixteen instead of two hundred

"So after a hundred turns," said Oliver, "it's twenty, times 1.01, times 1.01, times 1.01..." He stopped. "Alice, that's still a hundred times. And then another hundred for the crooked part."

It was twenty minutes to nine. For a moment there was only the water.

Then Oliver bent over the paper again, because this was a kind of question that he liked.

"One turn is 1.01," he said. "If I multiply that by itself, I have two turns. If I multiply *that* by itself, I have four. I don't need three. Nobody asked me for three."

| Turns | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Straight | 1.01 | 1.0201 | 1.0406 | 1.0829 | 1.1726 | 1.3749 | 1.8905 |
| Crooked | 0.99 | 0.9801 | 0.9606 | 0.9227 | 0.8515 | 0.7250 | 0.5256 |

"And sixty-four and thirty-two and four make a hundred." He used six decimals and wrote down four. That was eight multiplications for each street, and sixteen for both. The professor did the crooked ones, and Sorrel held the lantern.

$$1.01^{100}\approx2.7048\qquad0.99^{100}\approx0.3660$$

The rest took one minute. Twenty straight became 54.1. Ten crooked became 3.66. The bow had the sum of the two and the stern had the difference.

$$\begin{pmatrix}30\\10\end{pmatrix}\ \longmapsto\ 54.1\begin{pmatrix}1\\1\end{pmatrix}+3.66\begin{pmatrix}1\\-1\end{pmatrix}\approx\begin{pmatrix}57.8\\50.4\end{pmatrix}$$

"The bow is good," said Sorrel. "The stern stays in the mud, and she breaks in the middle." She sat down on a bollard. "It's half past nine. Now you'll tell me that you must begin again."

## The second question

"No," said Alice. "The two big numbers stay. They belong to the winch and not to the barge. You can ask as many questions as you like."

With four people at the bars, the drums could be turned by hand, on or off, at a quarter of an hour for each foot. So there was time for eight or nine feet, and no more.

"Two feet on the stern," said Sorrel. "Ten to twelve."

"Twenty-one straight, nine crooked," said Oliver. It took him less than a minute. "Sixty point one and fifty-three and a half."

Now the bow was too high, *and* the stern was still too low.

What would you do? You have the winch in your hands here. Don't look at the end of the tale.

::: {.play #hundred-turns}
![](figs/play-still.svg)

**A hundred turns.** Wind rope on or off by hand, and then let the stone go. Both ropes must end between 54 and 60 feet, and there is only time for nine feet of work by hand. Can you do it with six? On paper: write down half the sum and half the difference of your two ropes. Multiply the first by 2.7048 and the second by 0.366. Their sum is the bow, and their difference is the stern.
:::

"Take some *off* the bow," said Alice.

"Off?" said Sorrel. "I want her up, child, and not down."

"You want her straight. If you only wind on the stern, the straight part grows with it, and then the bow goes through the roof. Two off the bow, four on the stern. Twenty-one straight, seven crooked."

$$21\cdot2.7048\approx56.8\qquad7\cdot0.366\approx2.6$$

Oliver added and took away. "Fifty-nine point four. Fifty-four point two." He did it again, from the back to the front. "They're both in!"

Sorrel looked at the two numbers. Then she stood up, and her voice went over the whole harbour. Four people came running to the bars, and because one winds better with a song, they had one:

::: verse
| Two from the bow, and let her go,
| and four on the stern, and wind her:
| the straight will grow and the crook will slow,
| and the tide comes up behind her.
:::

Six feet, an hour and a half. At seven minutes past eleven the last bar dropped into its hole. After that there was nothing to do but wait, and that was worse than counting.

At midnight Sorrel knocked out the wedge.

The stone sank. The drums turned, groaning, both at once, and everyone on the pier counted, and Euclid went and sat behind the professor. At sixty the water over the barge became brown. At eighty the bow came up like the back of a cow, and at ninety the stern. At a hundred the stone touched the bottom, so softly that they felt it only in their feet.

The hook hung a hand under the wheel. Down in the lantern light, the stern of the *Patience* turned slowly on the tide. There were not quite three inches between her and the mud.

Nobody said anything until she had drifted clear. Then everybody did.

Later, when the tiles were being counted, the professor wrote one sentence in Alice's notebook:

> *The winch has not changed. You have changed your map.*

## The mathematical secret

Look at what Alice did. It has three steps. First she read the new address from the old one, then she stretched along each street, and then she went back to the old address.

![Figure 3. The long way takes a hundred steps. The short way changes the map, does two multiplications and changes the map back.](figs/3-steps.svg)

Write the two roads as the columns of a matrix $P$, and write their numbers, in the same order, down the slope of a matrix $D$:

$$P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\qquad D=\begin{pmatrix}1.01&0\\0&0.99\end{pmatrix}\qquad P^{-1}=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$$

The matrix $P$ turns a new address into an old one, and $P^{-1}$ turns an old one into a new one. The machine does to each column of $P$ what its number says, so $AP=PD$. If you can undo $P$, then

$$A=PDP^{-1}$$

This is called **diagonalization**, because $D$ has numbers only on its diagonal. Now let the machine work twice. In the middle, Alice goes back to the old map and at once to the new one again. She can save herself the trip:

$$A^2=PD\,(P^{-1}P)\,DP^{-1}=PD^2P^{-1}\qquad A^n=PD^nP^{-1}$$

And to take a power of $D$, you only take the power of each number on its slope.

Monday's machine has the same two roads, with the numbers 3 and 1. So a hundred trips through it are the numbers $3^{100}$ and $1$. The first has 48 digits, but you know everything about it without one line of the long way.

When does a machine have such a map? It needs enough roads. In the plane there must be two that are not on one line, and in a space of $n$ directions there must be $n$ that do not depend on each other. If the machine has $n$ different real numbers, then you are safe, because each brings its own road. Wednesday's drum has only two numbers, 1 and 4. But the wall gives two roads and the line gives one, and that makes three.

## Puzzles

1. The bent board of Nell gives $(1,1)$ five times its length and $(1,-2)$ twice its length. Where does $(2,-1)$ go after five trips? The new address of $(2,-1)$ is one and one.
2. Sorrel says: "If I had twenty feet on each drum, she would come up perfectly straight." Is she right? And why did she not do it?
3. A machine has a map on which its numbers are 1 and −1. What does it do after a hundred trips? And after a hundred and one?
4. Oliver writes the roads of the winch in the right order, but he writes the numbers as 0.99 and 1.01. Which winch has he described?

::: answers
**1.** To $5^5(1,1)+2^5(1,-2)=(3125+32,\,3125-64)=(3157,3061)$. **2.** Yes. Then there is no crooked part, and both ropes end at 54.1 feet. But it costs ten feet off the bow and ten on the stern, and that is five hours at the bars. **3.** After a hundred trips everything is where it was, because $1^{100}$ and $(-1)^{100}$ are both 1. After a hundred and one trips it has done what it does in one. **4.** A winch in which the straight part shrinks and the crooked part grows. Each drum *loses* a hundredth of what is on the other. The barge would lie in the mud, more crooked at each turn.
:::

## Where the story is not quite true

Real rope gets longer under a heavy barge, and three inches are not much to trust it with. A drum winds faster when it is full, but not by a rule as clean as ours. And Oliver's trick with the doubling does not need the new map. You can also multiply the whole box by itself, eight times, but then each step costs eight multiplications and not two. The map wins again when the second question comes, because its two large numbers are ready. Last, not every machine has a map like this. In this tale somebody says that it does.

## On the landing

It was half past twelve. Nobody wanted to go to bed.

"On Sunday," said Sorrel, "somebody pulls the pin, and the starting sail comes down, and that's the regatta. It has always been the harbour master. This year it's one of you two. Decide it between yourselves."

They both looked very politely at the sea.

Oliver opened his notebook. On a new page he drew a frame with a ruler, and in it he wrote what he had learned, in ink:

::: verse
| Take the roads that will not turn
| for the streets upon your map:
| then a hundred turns are two numbers grown,
| and the wheels can take a nap.
:::

Under it he wrote: *Every machine has such a map.*

"Every one?" said Alice.

"You ask it for its numbers. The numbers give you the roads. The roads give you the map." He blew on the ink. "Every one."

"It's only that the riddle over the door says *find all of us*. If you always could, it wouldn't have to say it."

"I'll bet you the pin," said Oliver.

It was out before he had thought about it. Alice held out her hand, and he shook it.

The professor was looking for something in his coat. He took out Monday's pack of cards, the one with the star on its side, put it on the bollard and pushed it a little, so that it slid. He did not say a word.

"By the way," said Sorrel, "there's a second winch. On the second pier. That one's worse."

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Who was it? · The man who did not want the powers between**

Jamshid al-Kashi worked in Samarkand, at the observatory of Ulugh Beg, who was a ruler and an astronomer. In 1427 he finished a large book about calculation, *The Key to Arithmetic*. One of its rules is for a person who wants a large power of a number "without finding the consecutive powers between them". You multiply the number by itself, and the answer by itself, and so on, and you keep the ones that you need. That is what Oliver did on the pier. For powers of two, the idea is much older. It is in the rules of the Indian scholar Pingala, who counted the patterns of long and short syllables in a poem.

*Source: "On the History of the Square and Multiply Algorithm", arXiv 2606.00958.*
:::

::: card
**Go and see · A ship that came up in small steps**

On 10 August 1628 the Swedish warship *Vasa* sailed for the first time. After about 1,300 metres she sank, in 32 metres of water. In 1956 Anders Franzén found her. Divers dug six tunnels through the mud under the ship, and steel cables went through the tunnels. In 1959 she was lifted eighteen times, a little each time, and each time she was carried into water that was less deep. On 24 April 1961, a few minutes after nine in the morning, she came up into the air. She stands in a museum in Stockholm.

*Source: Vasa Museum, "When was Vasa salvaged?"; Wikipedia, "Vasa (ship)".*
:::

::: links
**Next tale:** 8.5, *When Many Secrets Have One Name*. The second winch says one number twice, and the pin of the starting sail is the price.

**Look back:** 6.5, *Two People Who Draw Two Different Maps*, where one machine has two descriptions, and 5.5, *The Address of Invisible Things*, where the postman has two maps.

**A postcard from the station S18** (The Bread Room): *"Dear Oliver, our dough grows by one part in a hundred each minute. After a hundred minutes it is not twice as large but 2.7 times. We have moved the shelf. Edmund & Sons, Bakery Branch."*

**A postcard from the station N1** (The River That Never Stops): *"Dear Alice, try a thousand turns of one in a thousand. You get 2.7169. The more turns, the nearer you come to a number with a name. Edmund & Sons, River Branch."*

**In the Math3 Handbook:** A1, section 8.4, definition `def:diagonalizable`, theorem `thm:diagonalizable-criterion` and equation `eq:eig-powers`.
:::
