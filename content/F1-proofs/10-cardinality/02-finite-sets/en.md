---
title: Thirteen Umbrellas
form: 2
quote: "An umbrella is something that you own until it rains."
by: "Proverb of the hotel, embroidered on a cushion"
---

By breakfast Oliver had moved the umbrellas eleven times.

The stand in the hall was round, with twelve holes, and he went about it exactly as the porter had done the night before. Each umbrella went into the hole with the next number. The umbrella from hole 1 went into hole 2, the one from hole 2 into hole 3, and so on round the stand. Then he stood there with the umbrella from hole 12 in one hand and Alice's umbrella in the other, and in front of him there was one free hole.

He tried it in the other direction. He tried it with his back to the stand, in case it was shy.

"In the annex it worked at once," he said bitterly, and a drop ran down his sleeve.

Everybody in the hall was sure that it could not work here. The odd thing was that nobody could say why. Eleven failures are no reason. Last night a bill had taught them that one failed attempt does not prove that all attempts fail, and neither do eleven. Perhaps the twelfth way is the clever one.

## Trying is too slow

How many ways are there? In each of them the holes get one umbrella each, and Oliver hopes for a way after which his hand is empty. Any of the 13 umbrellas can go into the first hole, any of the other 12 into the second, and so on, until 2 are left for the last hole. So the stand can be filled in

$$13\cdot12\cdot11\cdots3\cdot2=6\,227\,020\,800$$

ways. If Oliver tried one way in each second, without any breakfast, he would be busy for 197 years. Each time one umbrella would be left in his hand. After that he would know it for 13 umbrellas and 12 holes only, and somebody would ask him about 14 umbrellas and 13 holes.

So we need a reason, and it should be one for all stands at once. First we say what kind of thing a stand is. It is a **finite** collection: you can pair its holes with the numbers from 1 to 12, or in general with the numbers from 1 to some whole number $n$. The empty collection is finite too, with $n=0$. Finite does not mean small. The number above is finite too.

Now the claim. If you put $n+1$ things into $n$ places, then two of them share a place. Two umbrellas will always stand in one hole, whatever you do.

## Closing one hole after the other

Alice did not move any umbrellas. She asked a question instead. Suppose a boaster comes into the hall and says: "I have put 13 umbrellas into 12 holes, and no two of them share." What would follow?

She looked only at hole 12, and at her own umbrella, which was number 13. There are three cases, and in each of them she can bring her umbrella into hole 12.

| Hole 12 of the boaster | What Alice does | Does anybody share now? |
|---|---|---|
| holds umbrella 13 | nothing | no |
| is empty | she moves umbrella 13 into it | no, she used an empty hole |
| holds another umbrella | she lets the two change places | no, each hole has as many as before |

Then she takes her umbrella out and closes hole 12 with a saucer.

![Figure 1. The third case, with 5 umbrellas and 4 holes to save space. The umbrellas have the letters A to E, and E is Alice's. B and E change places, then the last hole is closed. If nobody shared before, nobody shares now.](figs/01-en.svg)

What does the boaster have now? He has 12 umbrellas in 11 holes, and still no two of them share. But then Alice can do the same again with hole 11, and again with hole 10. At each step one umbrella goes and one hole goes.

| Umbrellas | 13 | 12 | 11 | ... | 3 | 2 |
|---|---:|---:|---:|---:|---:|---:|
| Holes | 12 | 11 | 10 | ... | 2 | 1 |

At the end the boaster has 2 umbrellas in 1 hole, and he says that they do not share it. Now everybody can see that he is wrong. Each step was honest, so the mistake was there at the beginning. Nobody can put 13 umbrellas into 12 holes without sharing, however long he tries.

It does not matter that there were 13. With 14 umbrellas and 13 holes, one step more leads down to the same end. And from any number $n$ of holes, a success with $n+1$ umbrellas would lead down, step by step, to a success with 2 umbrellas in 1 hole. There is no such success. This is the ladder of lamps from Chapter 7, which is called induction. Alice climbed down it.

![Figure 2. The steps go down from 13 umbrellas to 2. A success at the top would be handed down to the bottom, and at the bottom there is none.](figs/02-en.svg)

The porter closed his eyes and thought of his annex. If somebody closes one door there, how many doors are left? As many as before! In a corridor without an end the steps never reach the bottom, and so Alice's reason says nothing about it. That is as it should be, for in the annex the move does work.

::: {.verse}
**The Boaster**

| "I have thirteen umbrellas in only twelve holes,
| And nobody shares," said the man with the hat.
| So Alice took one, and a saucer went on.
| "You have twelve in eleven, then. What about that?"
|
| "It is just as I said, sir." She covered one more,
| And another, and nobody shared, so he swore,
| Till there stood two umbrellas, both wet to the bone,
| In a single last hole. And he left us alone.
:::

## Why counting works at all

Alice counted the umbrellas in the stand from the door to the wall and got 12. Oliver counted from the wall to the door and got 12 as well. But why should it be so? He took them in quite another order.

Suppose that he had got 13. Then he has paired the umbrellas with the numbers 1 to 13, and Alice has paired the same umbrellas with the numbers 1 to 12. One pairing after the other would pair 13 numbers with 12 numbers, and nobody would share. This is what the boaster said, and it cannot be. With any two different results it would be the same: the larger number would have to fit into the smaller. So all people who count the same heap correctly get the same number.

The cups of last night have their reason now, too. Suppose that 7 cups fill 7 saucers today. Could a saucer be empty tomorrow, while each cup stands alone? Then 7 cups would stand on 6 saucers without sharing. Could a cup be left over, while each saucer holds one? Then 7 saucers would have their own cup each among only 6 cups. Both times this is the boaster's claim. In a finite house, full means full.

## The thing that must happen twice

The claim has a name of its own, the **pigeonhole principle**: more things than places, so some place gets at least two. The skill is to see what the places are.

Oliver had to dress in the dark, because Euclid was asleep on the matches. In his drawer were socks in three colours, all mixed up. How many must he take out to be sure of a pair? Four are enough. The colours are the places, and there are only three. With three socks he might have one of each colour.

In a school with 367 children, two have the same birthday, because even a leap year has only 366 days.

The next example hides its places better. Write down any six whole numbers, for example 12, 27, 31, 44, 58 and 60. Two of them always differ by a multiple of 5. Why? Divide each number by 5 and look at the remainder. It is 0, 1, 2, 3 or 4, and these five remainders are the places:

| Remainder | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Numbers | 60 | 31 | 12, 27 | 58 | 44 |

Two numbers with the same remainder consist of some fives and the same rest, so in their difference the rest disappears. Here $27-12=15$. Five numbers would not always be enough, as 0, 1, 2, 3 and 4 show.

Then the porter brought muffins on a square tray whose sides were 20 centimetres long. There were five muffins. Alice said without looking that the middles of some two of them were less than 15 centimetres apart. She had cut the tray in her mind into four squares with sides of 10 centimetres. Five muffins, four squares, so two middles are in the same square. If a middle lies on a line between two squares, you may count it for either. And in such a square no two points are farther apart than its two opposite corners, which is $\sqrt{10^2+10^2}\approx14.1$ centimetres, by Pythagoras.

![Figure 3. Five muffins on the tray, and the four squares in Alice's mind. Two middles are in the same square, wherever the muffins lie.](figs/03-en.svg)

Oliver had understood it now, and he went one step too far. Thirteen umbrellas in twelve holes, he announced, so each hole has at least one, and one hole has two! Is this right? Look for the fault before you read on.

![Figure 4. Three ways to put 13 umbrellas into 12 holes. In each of them some hole has at least two. Nothing else is common to them.](figs/04-en.svg)

The fault is in the first half. All thirteen could stand in one hole, and then eleven holes are empty. The principle promises one crowded place. Which one it is, and how many things are in it, stays open, and other places may be empty.

## Finite and infinite

Take away one umbrella from a finite collection, and the rest is really smaller. For if 12 umbrellas could be paired with 11 of them, or with fewer, that would be 12 things in at most 11 places without sharing. In a finite world the whole is larger than each part that misses something, and the cake was right after all.

And the rooms 0, 1, 2, 3 and so on? Suppose that they were finite, so that they could be paired with the numbers from 1 to $n$. Then the $n+1$ rooms from 0 to $n$ would each have a partner of their own among only $n$ numbers. That is the boaster again. So the rooms are not finite, whatever $n$ you try. Such a collection is called **infinite**.

There is a trap here. If somebody walks along the corridor and counts the doors one by one, each door gets its turn. Is that not a count that works? It is true that for each door there is a day on which it is reached. But finite means something else: there is one day on which all doors have been reached. Chapter 2 warned us that "for each" and "there is" must not change places.

![Figure 5. The same move in a finite and in an infinite house. In the stand the last umbrella comes back to the start. In the corridor nobody comes back.](figs/05-en.svg)

## The road so far

![Figure 6. What rests on what. One proof, with one hole closed at a time, carries all the rest.](figs/06-en.svg)

Alice's umbrella could not be moved into the stand, and by now everybody could say why. So the porter opened it and put it on the floor to dry, and Euclid, who knows a tent when he sees one, moved in.

::: {.verse}
**A Pair in the Dark**

| Three colours of socks in a drawer in the night,
| And no one may light any candle to see.
| Take one, and then two. They need not be right.
| And three may be different, as different can be.
|
| But four, my dear feet, and the thing has been done!
| Which colour? I cannot tell you till the day.
| I know there are two of the same, and which one
| Is more than the numbers are willing to say.
:::

Just then the bell rang, and a boy handed in a telegram. The porter read it, turned it over, and read it again. ARRIVING THIS AFTERNOON STOP ALL OF US STOP BETWEEN ANY TWO OF US THERE IS ALWAYS ANOTHER STOP PLEASE PREPARE ROOMS STOP THE FRACTIONS. He looked up at the board with the keys. In which room does one put the first of such guests, and who comes next?

## The mathematical secret

> **Finite and infinite.** A collection is **finite** if it has the same size as $\{1,2,\dots,n\}$ for some natural number $n$. For $n=0$ there are no numbers in this list, and the collection is empty. Otherwise it is **infinite**.
>
> **The pigeonhole principle.** There is no one-to-one map from $n+1$ things into $n$ places. If you put more things into places than there are places, some place holds at least two things.
>
> **The count is certain.** A finite collection has the size of $\{1,\dots,n\}$ for exactly one $n$.
>
> **Full means full.** A finite collection never has the same size as a part of itself that misses something. The natural numbers do, so they are infinite.

"One-to-one" means that no two things share a place. Such a map is also called an injection. The curly brackets hold the members of a collection: $\{1,2,3\}$ is the collection of the numbers 1, 2 and 3.

The proof with letters is short. For $n=1$, two things in one place share it. For the step, let $f$ be a one-to-one map from $\{1,\dots,n+1\}$ into $\{1,\dots,n\}$, with $n\ge2$. Here $f(k)$ is the place of the thing $k$. If the thing $n+1$ is in the last place $n$, or if nothing is there, only leave out the thing $n+1$. If another thing $k$ is in the last place, move it to the place $f(n+1)$, and leave out the thing $n+1$. In both cases we get a one-to-one map from $\{1,\dots,n\}$ into $\{1,\dots,n-1\}$, and this was impossible one step earlier.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Finite | A stand with 12 holes | To say when a count comes to an end |
| Closing one hole | The boaster at the stand | A proof for all numbers at once |
| The certain count | From the door, from the wall | A reason why "how many" has one answer |
| Pigeonhole principle | Four socks, three colours | To know that something happens twice, without knowing where |
| Infinite | A corridor in which nobody comes back | Where rules from cakes and cups end |

## Think about it

1. How many cards must you draw from a pack with four suits, without looking, to be sure of two cards of the same suit?
2. In a town live 1,200 people, and nobody there has more than 1,000 coins. Must two of them have the same number of coins?
3. Show that among any 11 whole numbers, two end in the same digit.
4. There are 13 letters in 12 boxes. Must some box hold exactly two?
5. Where does the proof with the saucers fail for the corridor of the annex?

::: {.answers}
**Answers.** 1. Five. The four suits are the places, and four cards can all be of different suits. 2. Yes. The possible numbers of coins are 0 to 1,000, which makes 1,001 places for 1,200 people. 3. There are ten last digits, 0 to 9, and eleven numbers. 4. No. It is certain that some box holds at least two. All 13 letters can lie in one box, and then no box holds exactly two. 5. There is no last door with which one could begin. And if one closes any door, the doors that are left have the same size as before, so the steps never come down to 2 things in 1 place.
:::

## History notes

**Hairs and coins.** The pigeonhole principle is often named after the mathematician Dirichlet, who used it in 1834. But it is older. In 1622 the French Jesuit Jean Leurechon wrote that two people must have the same number of hairs. In 1624 a French book of puzzles gave the reason with small numbers. It took 100 men and at most 99 hairs on each head. The first 99 men may have 1, 2, 3 and so on up to 99 hairs, and then the last man must agree with one of them. The book forgot the man without any hair. With him there are 100 places, from 0 to 99 hairs, and the reason needs 101 men.

*Source: B. Rittaud, A. Heeffer, "The Pigeonhole Principle, Two Centuries before Dirichlet", The Mathematical Intelligencer.*

**Infinite, turned round.** In 1888 Richard Dedekind took what looks like a paradox and made a definition of it. For him a collection is infinite if it can be paired with a part of itself that misses something. Finite is then what is not infinite in this way.

*Source: Stanford Encyclopedia of Philosophy, "Dedekind's Contributions to the Foundations of Mathematics".*
