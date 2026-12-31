---
title: The Album with a Missing Stamp
form: 2
quote: "My collection is complete. Only the album is too thin."
by: "The postmistress, before breakfast"
---

The postmistress does not say "I have many stamps". She says "I have them all", and this sentence had kept Oliver awake since Monday evening. All of the primes? How does one know such a thing?

On Tuesday she explained what the stamps are for. Once each house in the kingdom had a stamp of its own. Then the drawer broke under the weight. Since then only stamps with a prime on them are printed, and the rule is that the numbers on the stamps of a letter, multiplied together, give the number of the house. A letter to house 12 has the stamps 2, 2 and 3. A letter to house 35 has a 5 and a 7. The post office itself is house 1, and its own letters go without a stamp.

![Figure 1. The stamps on a letter multiply to the number of the house.](figs/01-en.svg)

This works for each house from 2 up, because each number from 2 up is a prime or can be taken apart into primes (Chapter 7). So with all the primes in the drawer one could write to every house. And the album holds one stamp of each kind, as a pattern for the printer.

Alice asked to see it, but the postmistress put her hand on the cover. If the children looked through it, she said, they would perhaps find a gap. She would order that stamp and stick it in. On Wednesday they would find another gap, and so on, and all this would only show that she had been careless. She wanted to know something else. Can an album be complete at all?

## A small album

So the album stayed shut, and they had to think about albums instead of looking into one. Take a thin album with the stamps 2, 3 and 5. Is there a house to which one cannot write with these three, even if one may use each of them as often as one likes?

There is house 7, but it was found by looking. Alice wanted a way to find such a house that would work for a thick album as well. She multiplied the three stamps and got 30. All three go into 30. Then she went one house further.

| Stamp | goes into 30 | remainder when it goes into 31 |
|---:|---|---:|
| 2 | 15 times | 1 |
| 3 | 10 times | 1 |
| 5 | 6 times | 1 |

It could not be otherwise. After 30 the next multiple of 2 is 32, the next multiple of 3 is 33, and the next multiple of 5 is 35. House 31 comes before all three. No stamp of the album goes into 31, and so 31 cannot be a product of such stamps, whether one uses three of them or three hundred.

![Figure 2. At 30 all three rows of steps meet. One house further, none of them has arrived.](figs/02-en.svg)

But 31 has stamps, since each number from 2 up is a product of primes. (The post office calls these primes the recipe of the number, like the list of what goes into a soup. The recipe of 12 is 2, 2, 3.) So a prime is missing in the album. Here it is 31 itself.

## Oliver sees a machine

Oliver saw more in it. Whoever multiplies all the primes he has, and adds one, gets a new prime! That would be a machine for primes, and he let it run.

| Album | Product | Plus one | Prime? |
|---|---:|---:|---|
| 2, 3 | 6 | 7 | yes |
| 2, 3, 5 | 30 | 31 | yes |
| 2, 3, 5, 7 | 210 | 211 | yes |
| 2, 3, 5, 7, 11 | 2310 | 2311 | yes |

It took him an hour, because 2311 has to be tested with all the primes up to 47. Four times yes. He wanted to order the frame for the machine.

Alice asked for one more turn of the handle. The album 2, 3, 5, 7, 11 and 13 gives 30030, and plus one makes 30031. The six stamps of the album need not be tried, for each of them leaves 1. She began with 17, then 19, then 23, and at the eleventh trial it went: $30031=59\cdot509$. The number is not prime.

![Figure 3. The house 30031 needs two stamps, 59 and 509. Neither of them is in the album with six pages.](figs/03-en.svg)

Oliver's machine was broken. But look at the two stamps. Both 59 and 509 are primes (for 509 one tries the primes up to 19, since $23\cdot23=529$ is too large, and all fail), and neither is in the album. They could not be in it, because the stamps of the album leave 1. So the letter does its work all the same: it leads to primes that the album does not have.

And the missing one need not be larger than the others. An album with only 2 and 7 gives $2\cdot7+1=15$, and this needs the stamps 3 and 5. Both lie between the 2 and the 7.

## The letter to a house without a number

Now Alice took an envelope and wrote on it, without looking at the album:

"To the house whose number is the product of all the stamps in your album, plus one."

The postmistress read it twice. Then she took the album behind the counter, where nobody could see it, sharpened a pencil and began to multiply.

At noon the front of the envelope was full. She turned it over. In the afternoon the number ran down over the edge, along the tablecloth and up her left cuff, and Oliver held the ladder when it came to the wall. She let them know only this much, that after the twenty-fifth stamp the number had 37 digits, and that this was not the end.

::: {.verse}
**The Address**

| She multiplied by twenty-three
|     And filled the envelope.
| She wrote across the cloth for tea,
|     And up the curtain rope.
|
| By eighty-nine she reached the wall,
|     And still it would not end.
| She wrote it all along the hall
|     And halfway round the bend.
|
| Then came the one. It was so small,
|     She nearly left it out.
| But that small one defeats them all
|     And puts the book in doubt.
:::

![Figure 4. The album is shut, and the letter is written all the same. The address speaks of the album without knowing it.](figs/04-en.svg)

Meanwhile Alice drank her tea. She did not need the number. Whatever stamps are in the album, each of them goes into their product. The next house is only one further, so for each of them it leaves remainder 1. (No prime is 1, so a remainder of 1 is a real remainder for each stamp.) The house has a number of at least 2, so it has a recipe of primes. None of these primes is in the album.

There is no such house, said the postmistress, not in the whole kingdom. That may be. But there is such a number, and it was the number that they had asked about.

She looked at the wall for a while. Then she asked what would happen if she found the missing stamp and stuck it in.

Then the letter could be used again. The words on the envelope would be the same, "the product of all the stamps in your album, plus one", but they would now mean another house, much farther away. And that house, too, would need a stamp that is not in the album. With the thin album one can watch it. First 31 is missing. Stick it in, and the next house is $30\cdot31+1=931=7\cdot7\cdot19$, and now 7 is missing, and 19 as well.

![Figure 5. After each new page the same letter asks for one more stamp.](figs/05-en.svg)

This can be said of each album that has a last page. Where does the last page come in? Without it the multiplying would never be finished, and there would be no product to which one could add one. So the letter proves this and no more: whoever writes down finitely many primes, few or many, has left one out. In short, there are **infinitely many** primes. This means that no finite list is complete.

Many people tell the proof in another way: suppose that the list is complete, and then a contradiction appears. That is allowed. But Alice's letter need not suppose that. Give it a list, complete or not, and it leads to a prime that is not on the list. It only does not tell at once which prime that is. For this one must take a large number apart, and in tale 9.7 we shall be glad that this is hard.

## The road so far

![Figure 6. What lies on what. The letter needs two facts, and only one of them speaks of the album.](figs/06-en.svg)

::: {.verse}
**No Last Page**

| Take every prime your book can show
| And multiply them in a row.
| Each prime goes in and comes out clean.
| Now add a one. What does it mean?
|
| That each is left with one to spare.
| Some prime goes in. It is not there.
| So stick it in, and once again
| The book is short. And then? And then?
:::

The postmistress took down the sign "Complete" from her cupboard and hung it on the pot of jam. Then she put an envelope over the steam of the kettle to save its stamps, and they fell into the washing bowl one after another. The house is known when one sees the stamps. But when one sees only the house, is it certain which stamps were on the letter?

## The mathematical secret

> **Theorem.** There are infinitely many primes. In other words: for each finite list of primes $p_1,p_2,\ldots,p_k$ there is a prime that is not on the list.
>
> **Proof.** Let $N=p_1\cdot p_2\cdots p_k+1$. Then $N\ge2$, so some prime $q$ divides $N$. If $q$ were on the list, $q$ would divide the product $N-1$ too. Then $q$ would divide the difference $N-(N-1)=1$, and no prime does that. So $q$ is not on the list.

The word "if" in this proof does not suppose that the list is complete. The prime $q$ has been found already, and one only asks where it can be.

The small numbers below, as in $p_1$ and $p_2$, only count the primes of the list: the first, the second, up to the last, which is number $k$. The dots stand for the ones between. The list may even be empty. Then the product counts as 1, and $N=2$ leads to the prime 2.

The proof uses one fact from Chapter 7, that each number from 2 up has a prime divisor. It does not use that $N$ is prime, and it could not, as $30031=59\cdot509$ shows.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Product plus one | House 31 is one step after 30, and 2, 3 and 5 are not there yet | A number into which no prime of the list goes |
| A new prime for each list | The letter to the closed album | No finite list is complete |
| The number need not be prime | 30031 needs the stamps 59 and 509 | Do not claim more than the proof gives |
| The new prime may be small | The album 2, 7 lacks 3 and 5 | "New" means only "not on the list" |
| Infinitely many | An album without a last page | A statement about each finite list, and not a number |

## Think about it

1. An album has the stamps 2, 3 and 7. To which house does Alice's letter go, and which stamp is missing? Stick it in and write again. Which stamps are missing now?
2. An album has only the stamps 3 and 5. The new house number is even. Does that harm the proof?
3. Primes can be far apart. Show without much work that 122, 123, 124 and 125 are all composite. Hint: $120=1\cdot2\cdot3\cdot4\cdot5$. Can one get a hundred such neighbours in the same way?

::: {.answers}
**Answers.** 1. $2\cdot3\cdot7+1=43$, and 43 is prime. The new album 2, 3, 7, 43 gives $1806+1=1807=13\cdot139$, so 13 and 139 are missing. 2. No. $3\cdot5+1=16$ needs the stamp 2, and 2 is not in the album. 3. All the numbers 2, 3, 4 and 5 go into 120. So 2 goes into $120+2$, 3 into $120+3$, 4 into $120+4$ and 5 into $120+5$. In the same way take the product of all numbers from 1 to 101. If one adds 2, 3, 4 and so on up to 101, one gets a hundred composite numbers in a row. After them there must come a prime some time, since the primes never end.
:::

## History notes

**More than any multitude.** The proof is in Euclid's Elements, as proposition 20 of the ninth book. Euclid does not say "infinitely many". He says: "Prime numbers are more than any assigned multitude of prime numbers." Whoever hands him a list gets a prime that is not on it. In his proof the list has three primes, called A, B and C, and he takes the smallest number that all three measure and adds a unit. Then he treats two cases with care. The new number is prime, or it is not, and then a prime measures it which is none of the three.

*Source: Euclid, "Elements", Book IX, Proposition 20, in the edition of D. E. Joyce, Clark University.*

**A very large stamp.** Nobody can finish the album, but people do look for large pages. In October 2024 the largest known prime was announced. Take 136,279,841 factors 2, multiply them, and take one away. The result has 41,024,320 digits. Luke Durant from San Jose in California found it with the graphics processors of computers, as part of a project in which volunteers search together. The proof in this tale says that a larger prime exists.

*Source: Great Internet Mersenne Prime Search, press release of 21 October 2024, mersenne.org.*
