---
title: Nine People and an Odd Number of Hands
form: 2
quote: "People only shake my hand to find out what kind of bread there will be tomorrow."
by: "The baker, smelling of raisins"
---

The soup was on the table at last, and nobody ate it. There were nine plates and nine people. Alice and Oliver sat there, Professor Abel, the ropemaker, the baker, the night watch, and the two clerks of the town hall. The ninth was Brennisk, the bridge master, who knocks on each plank before she trusts it, and who had knocked on the soup pot too. When they came in, some of them had shaken hands and some had not. Now each had said with how many people, and everybody had said three.

The broad clerk had put down his spoon. "Nine times three," he said, "cannot be."

![Figure 1. Supper for nine. The number beside each guest is what he or she said.](figs/01-en.svg)

It looked like the most harmless answer in the world. All nine agreed, and today that had been a good sign all day. How can one see that something is wrong if one was not there?

## Hands and handshakes

Alice tried it with three guests first. Alice shakes hands with Oliver, and Oliver shakes hands with Brennisk. That is all. Let the **number of a guest** be the number of handshakes that he was in. Then Alice has the number $1$, Oliver has $2$, and Brennisk has $1$. The sum is $4$, but there were only $2$ handshakes.

She drew it as a table, the kind that she had learned this afternoon in tale 1.5. A guest is a row, a handshake is a column, and a mark says that this guest was in this handshake.

![Figure 2. Two handshakes, and their table. Each column has two marks, because each handshake has two people.](figs/02-en.svg)

The row of a guest holds as many marks as his number says. And in each column there are exactly two marks, for it takes two to shake hands. Rows and columns count the same marks, so for any party

$$\text{sum of all numbers}=2\cdot(\text{number of handshakes})$$

This is called the **handshake lemma**. A lemma is a small theorem that one keeps in a pocket, because it is needed so often. You can also think of it like this: the guests count the hands that were held out, and each handshake uses up two of them.

Now for the nine. They held out $9\cdot3=27$ hands. Two hands make a handshake, so there were $13$ handshakes, and one hand was left over. It hung in the air and nobody shook it.

![Figure 3. Twenty-seven hands. Thirteen pairs are handshakes, and one hand has no partner.](figs/03-en.svg)

"Half a handshake," said the ropemaker. "That is a wave." But nobody had waved. So at least one of the nine numbers was wrong, and the broad clerk had known it without having looked at a single hand.

## The third hand of Oliver

It is not pleasant to eat soup at a table where somebody has counted wrongly. They went through the handshakes, one after the other. Alice wrote each on a list, with both names, and crossed out one hand here and one hand there. At the end, one hand was left on the list, and it belonged to Oliver.

He was quite sure of himself. First the baker, he said, and then the night watch. The third had been a small person in the dark by the door, where the two lamps did not reach. A warm hand, very soft, no sleeve. It had not said its name, and it had held on to him a little with its fingernails.

Below the table, Euclid the cat was washing the paw in question.

::: {.verse}
**The Third Hand**

| He shook two hands as guests came in,
|     And then a third one, warm and small.
| It had no sleeve. Its palm was thin,
|     It had a claw or two, that's all.
|
| "That's three!" said Oliver with pride.
|     The soup got cold, the clerk looked grim.
| And something purred at Oliver's side,
|     Because no guest had counted him.
:::

![Figure 4. The thirteen handshakes. Eight guests have the number 3, and Oliver has 2. The dashed line leads to the cat.](figs/04-en.svg)

So Oliver has the number $2$. Or else a cat is a guest, and then there are ten guests. Both are possible, and in both cases the hands come out in pairs:

| Who is counted | Their numbers | Sum | Handshakes |
|---|---|---:|---|
| Nine people, as they said it | nine times 3 | 27 | impossible |
| Nine people, without the paw | eight times 3, one 2 | 26 | 13 |
| Nine people and Euclid | nine times 3, one 1 | 28 | 14 |

The tall clerk wished to know what the town hall says about cats. The town hall says nothing about cats.

## Who has an odd number?

Now they ate. But Alice looked at the table on her sheet, and something in the numbers bothered her. Without the paw, eight people have an odd number. With Euclid, ten have one. In her small party with the numbers $1$, $2$, $1$ there were two. The numbers $8$, $10$ and $2$ are all even. Could there be a supper at which exactly five guests have an odd number?

One might think that this depends on the evening, on who likes whom. So let us go back to the beginning of the evening, before the first handshake. Each guest has the number $0$, and $0$ is even. So the number of guests with an odd number is $0$ as well.

Then two guests shake hands. The number of each of these two grows by $1$, and nobody else's number changes. An even number becomes odd, and an odd one becomes even. There are only three cases:

| The two guests before | The two guests after | Guests with an odd number |
|---|---|---|
| both even | both odd | two more |
| both odd | both even | two fewer |
| one even, one odd | one odd, one even | as many as before |

![Figure 5. One more handshake, in the three cases. Guests with an odd number are dark.](figs/05-en.svg)

It starts at $0$, and it only ever changes by two or not at all. So it is even after the first handshake, after the second, and at the end of the evening. **The number of guests with an odd number is always even.** Five is impossible, at each supper there ever was. And nine guests who all have the number $3$ would be nine guests with an odd number.

## An even sum is not enough

The baker saw a use for this. He was having three friends for supper tomorrow, four people with himself, and he wished to arrange who shakes hands with whom. Two of them should have the number $3$ and two the number $1$. The sum is $8$, that makes $4$ handshakes, and the four odd numbers are an even crowd. Two people should not shake hands twice, he added, because that takes time. Nothing seemed to be in the way.

And still it cannot be done. In a party of four, a guest with the number $3$ has shaken hands with everybody else. If there are two such guests, then each of the other two has shaken hands with both of them. So the others have at least the number $2$, and not $1$.

![Figure 6. A and B have shaken hands with everybody. Then C and D have the number 2 already.](figs/06-en.svg)

An odd sum proves that a list of numbers is wrong. An even sum does not prove that it is right. It is the same with the two clerks: a difference is a proof, and agreement is only a good sign. If the baker lets A and B shake hands twice, by the way, it works: then A shakes once more with C, and B with D.

## Fourteen bridges

The two clerks had been whispering. Now they put a very old list on the table, the oldest in the town hall, and it was the one that nobody could explain. The old town has four parts, and long ago each part had reported how many bridges it has. The north bank reported $3$, the market island $5$, the south bank $3$, and the east island $3$. Below stood the sum, $14$.

"I have seven," said Brennisk. She had knocked on each of them.

Alice needed only a moment. A bridge is a handshake of two banks. It has two ends, and it was reported at both of them. The list counts the ends, and

$$3+5+3+3=14=2\cdot7$$

![Figure 7. The old town. Each bridge has two ends, and each part of the town has reported its own ends.](figs/07-en.svg)

And on the back of the list, in brown ink, stood the rule: "In this town everything is counted from both sides." So that was it. For bridges this is good sense. It was somebody later who had made a law of it for lamps, ropes, coats and nails, which have no other side. The clerks looked at each other. They had come here on the last day of October for twenty years.

"And we shall keep it," said the broad clerk after a while. After all, it had just found a paw.

## The road so far

![Figure 8. From the hands to the handshakes, and from there to the guests with an odd number.](figs/08-en.svg)

Alice wrote $7$ on the old list, and below it, for the people who will find it next:

::: {.verse}
**Halve the Hands**

| For every shake it takes two hands,
|     So halve the hands, and you have got
| The shakes. But if a half still stands
|     Beside the number, you have not.
|
| The guests who have an odd amount
|     Cannot be one, cannot be three.
| There's always, if you rightly count,
|     An even crowd of them to see.
:::

After the soup, nine cups stood upside down before the nine guests, waiting for the tea. "When two people shake hands," said Oliver, "both turn over their cup." He looked round the table. It was a wide table, and one could reach only the neighbour on the left and the one on the right. Which cups can one make stand up like this, and how many handshakes does it take? The workshop has nine cups ready.

## The mathematical secret

> **Handshake lemma.** In a party with the guests $1,2,\dots,n$, let $d_i$ be the number of handshakes that guest $i$ was in. Let $m$ be the number of all handshakes, each between two different guests. Then $d_1+d_2+\cdots+d_n=2m$.
>
> **Odd numbers.** The number of guests $i$ with an odd $d_i$ is even.
>
> **The other direction is false.** Numbers with an even sum need not belong to a party in which two guests shake hands at most once. An example is $3,3,1,1$.

How to read the signs: $d_i$ is read "d i" and is the number of guest $i$. The first statement is double counting with a table that has two marks in each column. The second follows from the first in one line too. The sum of all $d_i$ is even. The even ones among them have an even sum, so the odd ones have an even sum as well, and a sum of odd numbers is even only if there is an even number of them. Neither statement forbids that the same two people shake hands several times. Chapter 9 draws the guests as points and the handshakes as lines. There it is called a graph, and $d_i$ is called a degree.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Handshake lemma | Two marks in each column | Halve the sum to count handshakes |
| Odd sum | One hand left in the air | Prove that somebody is wrong |
| An even number of odd ones | One handshake changes two guests | See what no evening can bring |
| Even sum | The baker's four guests | Remember that this is only a good sign |
| Two ends | Fourteen reports, seven bridges | Count lines by counting their ends |

## Think about it

1. A football is sewn from $12$ patches with five sides and $20$ patches with six sides. Each seam joins two patches, and at each corner three patches meet. How many seams are there, and how many corners?
2. In a valley, each village is to be joined to exactly $5$ other villages by a road. Can this be done with $15$ villages? How many roads would there be with $14$?
3. Six guests come to a party, and two people shake hands at most once. Five of them have the numbers $1$, $2$, $3$, $4$ and $5$. What does the lemma say about the sixth? And can you find the number itself?

::: {.answers}
**Answers.** 1. The patches have $12\cdot5+20\cdot6=180$ sides. Each seam uses two sides, so there are $90$ seams. The patches also have $180$ corners, and three of them meet each time, so the ball has $60$ corners. 2. With $15$ villages the sum would be $75$, which is odd, so it is impossible. With $14$ villages it would be $70$, so $35$ roads. There is such a plan: put the villages in a ring, and join each one to the two nearest villages on each side and to the village opposite. 3. The sum of the five is $15$, so the sixth number is odd. The guest with $5$ has shaken hands with all others, so the guest with $1$ only with him. The guest with $4$ has shaken hands with all but the guest with $1$. So the guest with $2$ has met the guests with $5$ and $4$, and nobody else. The guest with $3$ needs a third hand besides these two, and only the sixth is left. So the sixth has met the guests with $5$, $4$ and $3$, and the number is $3$.
:::

## History notes

**Euler's sum.** The town of Königsberg had seven bridges between four pieces of land, and people asked for a walk that crosses each bridge exactly once. Leonhard Euler answered them in a paper with twenty-one numbered paragraphs, published in 1741. In paragraph 16 he looks at the numbers of bridges, written beside the pieces of land, and says that they add up to twice the number of all bridges. In paragraph 17 he concludes that the pieces of land with an odd number of bridges must be even in number. The first of these remarks is what is known today as the handshake lemma.

*Source: Teo Paoletti, "Leonard Euler's Solution to the Konigsberg Bridge Problem", Mathematical Association of America, Convergence.*
