---
title: Three Coats and Four Hats
form: 2
quote: "I have never been late because of the rain. I have only ever been late because of the wardrobe."
by: "Brennisk, bridge master"
---

Three coats hung in the bridge office, and no two of them had ever agreed about anything. The red one had a hood. The green one had pockets, and in the pockets it had a smell. The grey one was so long that it had to be told about stairs. On the shelf above them stood four hats: a tall black top hat, a straw hat, a cap, and a soft rain hat.

It was noon on the Day of the Two Counts. The lamps and the ropes were done, the soup was on the other side of the yard, and between the soup and the hungry people it rained. "Seven ways to dress," said Oliver again. "Three and four."

"Show me," said Alice.

## One coat after the other

Oliver put on the green coat and all four hats, one after the other, and looked at himself in the window. That made four ways, and the red and the grey coat had not even been touched. He took a fifth look and had the feeling that seven would not be enough.

![Figure 1. Three coats and four hats. That makes seven things, but how many ways are there to dress?](figs/01-en.svg)

Here one must say what is counted. A way to dress is not a coat, and it is not a hat. It is a pair: one coat together with one hat. Alice wrote the pairs down so that none could hide. She gave each coat a row and each hat a column, and each pair got a box of its own.

![Figure 2. Each box is one coat with one hat. Three rows of four boxes make 12.](figs/02-en.svg)

There are three rows, and each row has four boxes. No box lies in two rows, because nobody in this picture wears two coats. So the sum rule of this morning does the work, $4+4+4$, and that is $3\cdot4$. If $C$ is the set of the coats and $H$ the set of the hats, the set of all pairs is written $C\times H$. It is read "C times H", because one multiplies to count the pairs:

$$|C\times H|=|C|\cdot|H|=3\cdot4=12$$

This is the **product rule**. It is the sum rule once more, for groups of the same size. Oliver's $7$ was a correct answer too, but to another question. It is the number of things that hang there, and it would have been very useful if somebody had asked how much there was to carry to the wash.

## Two pairs of boots

Beside the door stood two pairs of boots, a short pair and a long pair. Each of the $12$ ways to dress can go on with the short boots or with the long ones, so each of them becomes two:

$$3\cdot4\cdot2=12\cdot2=24$$

For three steps a rectangle is not enough, but one can draw a tree. First it divides by the coats, then each branch divides by the hats, then each twig by the boots. Each way to dress is one walk from the root to a tip.

![Figure 3. First the coat, then the hat, then the boots. The tree has 24 tips, and each tip is one way to dress.](figs/03-en.svg)

## The hat and the hood

Oliver had waited long enough for his soup. He took the red coat, because it was the reddest, and the top hat, because it was the tallest. Then he pulled the hood over the hat, as one does in the rain. The hood came halfway. It sat on the hat like a tea cosy on a chimney. Oliver, who could no longer see much, walked into the doorway, and there he stayed. The hat had met the top of the door frame. The hood held the hat, the coat held the hood, and Oliver was in the coat.

Behind him three people looked at the rain past his elbows. Brennisk was the master of the town's seven bridges, and she had met things that were stuck before. She knocked on the door frame, listened, and knocked on the hat. Then she went away and came back with a saw, and asked which of the two was needed more.

::: {.verse}
**The Hat and the Hood**

| The hat was tall, the hood was red,
|     And each of them was warm and dry.
| But both at once upon one head
|     Were for that door a hand too high.
|
| The door held fast, the hat sat tight,
|     The rain blew in, the soup grew cold.
| Twelve ways to dress? Not quite, not quite:
|     Eleven, if the truth is told.
:::

They got him out backwards, and nothing had to be sawn. But the red coat and the top hat do not go together. So Alice crossed out that box and counted the rows again.

| Coat | Hats that go with it | Ways |
|---|---|---:|
| Red, with the hood | Straw hat, cap, rain hat | 3 |
| Green | All four | 4 |
| Grey | All four | 4 |
| **Together** | | **11** |

![Figure 4. One box is crossed out. The rows have 3, 4 and 4 boxes, so one must add them.](figs/04-en.svg)

The product rule needs rows of the same length. Now they are not of the same length, and the number of coats times the number of hats is no longer the answer. The sum rule still works: $3+4+4=11$.

Now suppose that Alice and Oliver both need a coat, and there are three coats. Alice chooses first and has $3$ choices. Then Oliver has $2$, and which two they are depends on Alice. If she takes the red one, he has green and grey. If she takes the grey one, he has red and green. The coats are different each time, but it is always two of them. So there are $3\cdot2=6$ ways to share out the coats. So the choices may change, but the *number* of choices must stay the same, whatever was chosen before.

There is a second thing to ask. Suppose that two of the three coats go to the wash. Again one takes a first coat and then a second one, and $3\cdot2=6$. But "red, then grey" and "grey, then red" put the same two coats into the tub. So the product counts each pair twice, and there are only $3$ pairs. The product rule needs this too: different choices must give different results.

## The lock on the chest

After the soup, which had to be warmed up, Brennisk put a small iron chest on the bench. It had a lock with three wheels, and each wheel had the ten digits from $0$ to $9$. "Inside are my best nails," she said. "I set the number myself, and then I forgot it. It is a proper number with three digits, so it does not begin with $0$. And no digit comes twice. I would never do that to a digit."

How many numbers would they have to try? Oliver was careful now and went from wheel to wheel. The first digit can be anything but $0$, so it has $9$ choices. The second digit may be $0$, but it may not be the same as the first. That takes one from ten and leaves $9$. The third may not be the same as the first two, which are different from each other, so $8$ are left. Whatever was chosen before, the numbers are always $9$, $9$ and $8$:

$$9\cdot9\cdot8=648$$

![Figure 5. The three wheels, from left to right. Each wheel is drawn flat, with all its ten digits. Those that are crossed out are forbidden, here for a number that begins with 27.](figs/05-en.svg)

Professor Abel had got $720$, from $10\cdot9\cdot8$, and he wanted to know where his number went wrong. A table showed it.

| What is counted | First wheel | Second | Third | Together |
|---|---:|---:|---:|---:|
| All settings of the wheels | 10 | 10 | 10 | 1000 |
| No digit twice | 10 | 9 | 8 | 720 |
| No digit twice, and it begins with 0 | 1 | 9 | 8 | 72 |
| No digit twice, and it does not begin with 0 | 9 | 9 | 8 | 648 |

The professor had forgotten the $0$, and had also counted settings like $027$. There are $72$ of them, and $648+72=720$.

## The wrong end of the lock

Oliver was proud, and he wanted to do it once more, from the other end. The last wheel has $10$ choices. The middle one has $9$. And the first one? He tried it. If the lock ends in $27$, the first digit may not be $0$, $2$ or $7$, and $7$ choices are left. If it ends in $07$, only $0$ and $7$ are forbidden, and $8$ are left.

![Figure 6. From the right it does not work. The number of choices for the first wheel is 7 or 8, and that depends on the digits behind it.](figs/06-en.svg)

It is the red coat again: the rows do not have the same length, so one must add. There are $10\cdot9=90$ endings. In $18$ of them there is a $0$, in the last place or in the middle, and each of these has $8$ first digits. The other $72$ have $7$ each:

$$18\cdot8+72\cdot7=144+504=648$$

It is the same number, but it was more work. So begin with the wheel that has a special wish. After that, the others are easy to please.

And how many three-digit numbers have some digit at least twice, such as $277$, $707$ or $555$? One could look for them in many small cases. But each number from $100$ to $999$ either has three different digits or it has not. There are $999-100+1=900$ of them, and the ones that we want are the rest, as it was with the dry pulleys:

$$900-648=252$$

![Figure 7. All 900 numbers with three digits. Those with a repeated digit are what is left.](figs/07-en.svg)

## The road so far

![Figure 8. Say what a way is, go step by step, and look if the number of choices stays the same.](figs/08-en.svg)

At five seconds for each number, $648$ numbers take $3240$ seconds, or $54$ minutes. Alice sat down at the lock and began with $102$, which is the smallest number with three different digits. Beside her, Oliver wrote on the lid with chalk:

::: {.verse}
**Before You Multiply**

| Ask every coat upon its peg
|     How many hats will go with that.
| If all of them reply the same,
|     Then multiply them, coat by hat.
|
| But if one row has fewer hats,
|     Then add the rows up, one by one.
| And ask the wheel that takes no nought
|     Before the other two are done.
:::

She had come to $120$ when Brennisk knocked on the chest, only to see if it was sound. The hinges fell off at the back. Under the lid lay a flat box with ten nails in it, and no two of them were alike. "Take a handful," said Brennisk. "Take as many as you like. Take none, if you are proud." How many different handfuls are there in a box of ten nails? A hundred, perhaps?

## The mathematical secret

> **Definition.** The **product** $A\times B$ of two sets is the set of all pairs with a first element from $A$ and a second element from $B$.
>
> **Product rule for sets.** If $A$ and $B$ are finite, then $|A\times B|=|A|\cdot|B|$.
>
> **Product rule for steps.** Something is made in $k$ steps. The first step has $n_1$ choices, the second has $n_2$, and so on up to $n_k$. The number of choices in each step is the same whatever was chosen before, and different choices give different results. Then there are $n_1\cdot n_2\cdots n_k$ results.

How to read the signs: $\times$ between two sets is read "times", and it makes pairs. The small number in $n_2$ says to which step it belongs. The rule comes from the sum rule. The results that begin with one fixed first choice are one group. No result lies in two groups, all groups have the same size, and there are $n_1$ of them. Then the same is done inside each group. The last condition is the one that failed at the wash.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Pair | One box with a coat and a hat | Say what is counted |
| Product rule | Three rows of four boxes | Count things that are made in steps |
| Same number each time | The red coat has only three hats | Know when to add instead |
| Order of the questions | The first wheel does not take 0 | Begin with the special wish |
| Rest | Numbers with a repeated digit | Avoid many small cases |

## Think about it

1. A cook offers $9$ soups. Each comes in a small or a large bowl, with one of $3$ kinds of bread. How many different orders are there? And how many if the large bowl comes without bread?
2. Two of the four hats go to the wash. How many ways are there to choose them, and why is it not $4\cdot3$?
3. How many even numbers with three different digits are there? Such a number ends in $0$, $2$, $4$, $6$ or $8$. Which wheel has the special wish now?

::: {.answers}
**Answers.** 1. There are $9\cdot2\cdot3=54$. If the large bowl comes without bread, the small one still gives $9\cdot3=27$ and the large one gives $9$, so there are $27+9=36$. The number of choices for the bread is not the same any more, so we add. 2. There are $6$. The product $4\cdot3=12$ counts "cap, then straw hat" and also "straw hat, then cap", and so with every two hats. The wash does not care which one came first, so take half of $12$. 3. Both the last and the first wheel have a wish, so take two cases. If the number ends in $0$, there are $9\cdot8=72$. If it ends in $2$, $4$, $6$ or $8$, take the last digit first ($4$ choices), then the first digit, which is neither $0$ nor that one ($8$ choices), then the middle one ($8$ choices). That is $4\cdot8\cdot8=256$, and together $328$.
:::

## History notes

**A book that nobody can finish.** In 1961 the French writer Raymond Queneau published "Cent mille milliards de poèmes", which means "A Hundred Thousand Billion Poems". It holds only ten sonnets, and a sonnet has $14$ lines. But each line can be replaced by the line in the same place of any of the nine others. So for each of the $14$ lines there are $10$ choices, whatever was chosen before, and the product is $10^{14}$, which is the number in the title. A reader who reads one poem in a minute, day and night, on every day of the year, would still need $190\,258\,751$ years.

*Source: Warren Motte, book review in H-France Review, volume 23, 2023, number 5.*
