---
title: One Recipe for Each Number
form: 2
quote: "Take two twos and a three. Stir. If you get a thirteen, something fell in."
by: "From the kitchen of the post office"
---

House 12 can be reached with the stamps 2, 2 and 3. It can also be reached with the stamps 2, 2, 3 and 1. Oliver had found this out on Wednesday before breakfast. In the lowest drawer lay a sheet of stamps with a 1 on them. The printer had once made them by mistake, and nobody had ever sold one.

His aunt lives in house 12, and he wanted to send her a letter that looked like something. He stuck a one beside the three. The product was still 12. He stuck on another. When the postmistress came down with the coffee, there were sixty, on both sides, and the letter stood on the counter without being held.

::: {.verse}
**A Well-Paid Letter**

| He stuck a one beside the two,
|     A one beside the three.
| He stuck on forty, for he knew
|     That every one was free.
|
| They changed the house by not one door,
|     However many there.
| And so he stuck on twenty more
|     And left no corner bare.
|
| The letter stood up, stiff and proud,
|     But no one knows to whom,
| For underneath that yellow crowd
|     The address has no room.
:::

![Figure 1. All these letters go to house 12, but the third has no room left for the number. Only the first shows the recipe with nothing to spare.](figs/01-en.svg)

She put the letter over the steam, and it took her an hour. Then she threw the rest of the sheet into the stove. If stamps with a 1 are allowed, no house has one recipe. It has a recipe with no one, a recipe with one one, with two, with sixty. That is the reason why 1 is not called a prime. One wants to be able to say "the recipe of 12" and mean one thing.

But was it now one thing? The ones were burnt, and the question from last night was still there. Suppose one sees only the number of the house. Is it certain which primes were on the letter?

## Two ways to take 360 apart

In the washing bowl lay the stamps of a letter to house 360, and they had to be put back. Oliver and Alice each worked with a piece of paper, and they did not look at each other's.

Oliver began with $360=36\cdot10$. Then he took 36 apart into $6\cdot6$, and each 6 into $2\cdot3$, and the 10 into $2\cdot5$.

Alice began with $360=8\cdot45$. Her 8 became $2\cdot2\cdot2$, and her 45 became $5\cdot9$, and the 9 became $3\cdot3$.

| | First step | Next step | Last pieces |
|---|---|---|---|
| Oliver | 36 · 10 | 6 · 6 · 2 · 5 | 2, 3, 2, 3, 2, 5 |
| Alice | 8 · 45 | 2 · 2 · 2 · 5 · 9 | 2, 2, 2, 5, 3, 3 |

![Figure 2. Two ways down from 360. After the first step they have no number in common, and at the end they have the same six pieces.](figs/02-en.svg)

After the first step they had not one number in common. At the end both had three twos, two threes and one five.

Oliver found this natural. A plate that falls breaks into pieces, and which pieces they are does not depend on who dropped it. Does it not? At home he had seen two plates of the same set break in two different ways. So the plate proves nothing, and house 360 proves nothing for the other houses.

So he looked for a counterexample, although he believed that there was none. He wanted two letters with different primes to the same house. He got near. The stamps 19 and 29 lead to house 551, and the stamps 2, 5, 5 and 11 lead to house 550, next door. The stamps 7, 11 and 13 lead to 1001, and 17 and 59 to 1003. Often he missed by one or two. Why does one never hit?

## Two bowls

Alice set two bowls on the table. In each of them, she said, let there be the stamps of a letter, all primes, and let both letters go to the same house. We do not know the house, and we do not know the stamps. We take one stamp out of the left bowl. Say that it is a 7.

What do we know of the right bowl? The 7 goes into the product of the left bowl, since it is one of its factors. The product of the right bowl is the same number, so 7 goes into that product too. On Monday (tale 9.1) they had seen what a prime does then: it goes into one of the factors. There it was a product of two factors, and here there may be more, say $a\cdot b\cdot c$. But then 7 goes into $a$ or into $b\cdot c$, and in the second case into $b$ or into $c$. With still more factors one goes on in the same way. So 7 goes into one of the stamps on the right. But that stamp is a prime as well. Its only divisors are 1 and itself, and 7 is not 1. So that stamp is a 7.

Take both sevens away. Each product is now a seventh of what it was, and so the two are equal again. The game can go on with the next stamp.

![Figure 3. Two bowls with the same product. How many stamps lie in each, nobody knows yet. The two sevens leave together.](figs/03-en.svg)

In this way the stamps leave in pairs, until one bowl is empty. The product of an empty bowl counts as 1, for that is what is left when the last stamp has been divided out. Then the other bowl has the product 1 too. Can there be a stamp in it? No, since each stamp is at least 2. So both bowls become empty at the same time, and each stamp had its partner. The two letters had the same stamps, each of them equally often.

This sentence is called the **fundamental theorem of arithmetic**. Each number from 2 up is a product of primes, and in one way only, if one does not count the order. That there is a recipe was known from Chapter 7, and Alice's bowls showed that there is no second one.

## Even Street

The proof with the bowls did not need the plate. It needed Euclid's lemma. Suppose that there were a place where this lemma does not hold. Could a house there have two recipes? The postmistress knew such a place.

At the edge of the town lies Even Street. Its houses have only even numbers, its people know no other numbers, and they have their own printer. He prints a stamp for each even number that is not a product of two even numbers. So there is a stamp 2, a stamp 6, a stamp 10 and also a stamp 30, because $2\cdot15$, $3\cdot10$ and $5\cdot6$ all need an odd number, and there are none in Even Street. For the people there, these stamps cannot be taken apart. They are their primes.

And how does one write to house 60?

![Figure 4. In Even Street two different letters go to house 60, and none of the four stamps can be taken apart there.](figs/04-en.svg)

With 2 and 30, or with 6 and 10. All four stamps are smallest parts, and still there are two recipes. The mail to house 60 is a matter of dispute there.

Where does the game with the two bowls stop? Take the 2 out of the left bowl. It goes into the product 60 on the right, because $60=2\cdot30$, and 30 is even. But it goes neither into 6 nor into 10, since for that one would need the numbers 3 and 5. So the 2 goes into the product and into none of its factors. The bag of six on Monday did the same with $4\cdot9$. So "cannot be taken apart" is not enough. What makes the recipe certain is the other property: a prime that goes into a product goes into one of the factors.

## What one can read from the stamps

Since there is only one recipe, one can work with the stamps instead of with the number. Which numbers go into 360? If $360=d\cdot e$, then the stamps of $d$ and the stamps of $e$ together make a recipe of 360, and so they are the six stamps from the bowl.

![Figure 5. The six stamps of 360 in two heaps. Each way to share them gives two numbers whose product is 360, here 12 and 30.](figs/05-en.svg)

So one gets each divisor by choosing some of these stamps. One takes no 2, one, two or three of them. That makes 4 choices. For the 3 there are 3 choices and for the 5 there are 2.

| Stamps 3 and 5 | no 2 | one 2 | two 2s | three 2s |
|---|---:|---:|---:|---:|
| none | 1 | 2 | 4 | 8 |
| 3 | 3 | 6 | 12 | 24 |
| 3, 3 | 9 | 18 | 36 | 72 |
| 5 | 5 | 10 | 20 | 40 |
| 3, 5 | 15 | 30 | 60 | 120 |
| 3, 3, 5 | 45 | 90 | 180 | 360 |

There are $4\cdot3\cdot2=24$ divisors, none is missing, and none stands twice. Without the theorem nobody could promise the last two things.

There is a price. One has to have the stamps first. For 360 this takes a minute. For a number with many hundreds of digits it can be hopeless. With the machines that exist, nobody knows a fast way that works for all of them. One knows only that the one recipe exists. In tale 9.7 somebody will make good use of this.

## The road so far

![Figure 6. What lies on what. Two reasons meet in the theorem, one from Chapter 7 and one from the bowls.](figs/06-en.svg)

::: {.verse}
**Two Bowls**

| Two bowls lead to the same front door,
|     A seven lies in one.
| The other has one too in store,
|     And so the game's begun.
|
| Take both away. What's left agrees.
|     Take two, and two again.
| They leave in pairs, the fives, the threes,
|     Till no more stamps remain.
:::

In the evening they put the last stamps in order, and the postmistress wound up the clock over the door to the yard. It is an odd clock. It has only seven hours, and it does not measure the time. It counts parcels, and after the seventh it begins again. Everything large it forgets. Is there anything that one can still calculate with such a clock?

## The mathematical secret

> **Fundamental theorem of arithmetic.** Each natural number $n\ge2$ is a product of primes. The product is unique up to the order of the factors.

An exponent says how often a prime occurs, so $360=2^3\cdot3^2\cdot5$ stands for three twos, two threes and one five. In letters:

> With equal primes collected one writes $n=p_1^{a_1}\cdot p_2^{a_2}\cdots p_k^{a_k}$, where $p_1<p_2<\ldots<p_k$ are primes and the exponents $a_1,\ldots,a_k$ are at least $1$.

**Proof of uniqueness.** Let $p_1\cdots p_r=q_1\cdots q_s$ with primes on both sides. Then $p_1$ divides the right side, and by Euclid's lemma it divides one of the $q$. Both are primes, so $p_1$ is equal to that $q$. Divide both sides by it and go on in the same way. If one side has no factor left, it is $1$, and then the other side has none left either, because each prime is at least $2$.

**What it gives.** The number $n=p_1^{a_1}\cdots p_k^{a_k}$ has $(a_1+1)(a_2+1)\cdots(a_k+1)$ positive divisors. Take also $24=2^3\cdot3$ and $36=2^2\cdot3^2$. A common divisor has at most two twos, because 36 has no more, and at most one three, because 24 has no more. So the greatest one is $2^2\cdot3=12$. In general each prime stands in the greatest common divisor with the smaller of its two exponents. In the least common multiple it stands with the larger one, here $2^3\cdot3^2=72$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| One recipe for each number | Two ways down from 360, the same six stamps | One may say "the" primes of a number |
| Why there is no second one | Two bowls, and the stamps leave in pairs | The proof with Euclid's lemma |
| 1 is not a prime | A letter with sixty useless stamps | Otherwise 12 would have endless recipes |
| It can fail | House 60 in Even Street | "Cannot be taken apart" is not enough |
| Divisors are choices of stamps | 4 times 3 times 2 for 360 | Count and find all divisors |

## Think about it

1. Find the recipes of 84 and of 2024. How many divisors does 2024 have?
2. Which stamps do the letters to 360 and to 84 have in common? What number do these stamps make, and what is it for the two houses? Which is the smallest number that both 360 and 84 divide?
3. Suppose that $a\cdot a=2\cdot b\cdot b$ for two natural numbers $a$ and $b$ from 1 up. Count the stamps with a 2 on each side. Why can the two sides not be equal?

::: {.answers}
**Answers.** 1. $84=2\cdot2\cdot3\cdot7$ and $2024=2\cdot2\cdot2\cdot11\cdot23$. The number 2024 has $4\cdot2\cdot2=16$ divisors. 2. In common they have 2, 2 and 3, so 12, and this is the greatest common divisor. For the smallest common multiple one needs all the stamps of 360 and also the 7: $360\cdot7=2520$. 3. In $a\cdot a$ each stamp of $a$ occurs twice, so the number of twos is even. The same holds for $b\cdot b$, but on the right there is one 2 more, so the number of twos is odd. If the sides were equal, one number would have two recipes. So no fraction $a/b$ has the square 2. This is a second proof that the square root of 2 is not a fraction (the first one was in Chapter 3).
:::

## History notes

**The one that stayed in the list.** For a long time not everybody left 1 out. In his well-known textbook "A Course of Pure Mathematics" the English mathematician G. H. Hardy gave Euclid's proof of the infinitely many primes, and his list began 1, 2, 3, 5. So it stood in the first six editions, from 1908 to 1933. In the seventh, of 1938, the list begins with 2. But in another place of the book there is a decimal number that shows the primes by its digits, and its first digit still counts 1 as a prime. That example stayed the same in all ten editions.

*Source: C. K. Caldwell and Y. Xiong, "What Is the Smallest Prime?", Journal of Integer Sequences 15 (2012), Article 12.9.7.*

**A proof that lost its ground.** On 1 March 1847 Gabriel Lamé told the Academy in Paris that he had proved a famous claim, Fermat's last theorem. He took numbers apart into factors in a larger world of numbers. Joseph Liouville asked at once whether there is only one recipe in that world. On 24 May he read out a letter from Ernst Kummer. In a paper of 1844 Kummer had shown that there can be more than one, as in Even Street. He had since found a way to get the one recipe back with the help of new, "ideal" numbers.

*Source: J. J. O'Connor and E. F. Robertson, "Fermat's last theorem", MacTutor History of Mathematics Archive.*
