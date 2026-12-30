---
title: Three Evenings at the Kitchen Table
form: 2
quote: "First they put a road on me, then three bowls, then the cat. I was bought for breakfast."
by: "The kitchen table"
---

Professor Abel's kitchen table is a metre and sixty long. With one stone to each centimetre the road went as far as stone 160, and house 163 had to stand on a chair.

"How much of the road is missing now?" asked Alice.

"As much as before," said the professor, and he moved the butter. They had Tullakarr's lantern, her measuring cup and her roll of paper, and they took one of them for each evening. This page tells you what they did, so that you can do it too.

## The laboratory

### First experiment: less oil for the lantern

You need a strip of paper, a pen and two buttons. Draw a stone at each centimetre, and put a small house at each prime: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157. The last one is 163, on the chair.

A button is somebody who walks with the lantern. At stone $n$ it gets oil for $n$ steps, and at each house it may be filled again. Alice always went to the farthest house in the light: from 2 to 3, 5, 7, 13, 23, 43 and 83, and with the eighth move she was on the chair. Oliver sometimes stopped earlier, because he liked the look of 11.

![Figure 1. The road on the kitchen table, and Alice's eight moves. House 163 stands on the chair.](figs/01-en.svg)

Can it pay to stop early? Perhaps one gets a better place to go on from. Push both buttons along, one move each, and watch them. Whoever is farther out also has light farther out. So any house that Oliver can reach with his next move, Alice can reach too, or she is already there or beyond it. He may draw level with her, but he never gets ahead. To take the farthest house each time is the best that anybody can do.

Now give the lantern less oil. Let it burn only for half of the way so far, or for a quarter, or for a tenth. Parts of a step do not count. At house 113 a tenth is oil for eleven steps. The light goes out at stone 124, where Oliver once nailed up his sign, and the next lamp is at 127.

*Find for each amount of oil the last house at which the light goes out too early. Then start at the house after it, and get past stone 1,000 with as few fillings as you can.*

::: {.play #last-light}
![Figure 2. House 113 with oil for a tenth of the way so far. The light ends at stone 124, and house 127 stands in the dark.](figs/02-en.svg)

On paper: divide the number of the house by 2, by 4 or by 10, round down, and go that many steps. With half the oil house 7 has light for 3 steps, up to stone 10, and the next house is 11. With a quarter, house 23 has light for 5 steps, up to 28, and the next house is 29. For the first question the strip on the table is long enough.
:::

Guess first, and then look here:

| Oil for this part of the way so far | The light goes out too early at house | Start at | Fillings until past 1,000 |
|---|---|---:|---:|
| the whole | none | 2 | 11 |
| a half | 3, 7 | 11 | 14 |
| a quarter | 2, 3, 5, 7, 13, 23 | 29 | 19 |
| a tenth | fourteen houses, the last one is 113 | 127 | 25 |

With a tenth of the oil one needs little more than twice as many fillings. The dark places all lie near the beginning of the road, where a tenth of the way is only a few steps.

A program looked for more such places up to stone 1,000,000 and found none. That is a search and no proof. From tale 10.8 we know that for each of these amounts the dark places come to an end somewhere, because the quotient of neighbouring houses goes to 1. That theorem does not tell us where it is. Only for the whole amount do we have a full proof that no place is dark, and this is the one with the wall and the bricks.

### Second experiment: three bowls

You need three bowls, water, and a kitchen balance that shows grams. One cup is 200 grams of water. In the first bowl all stones from 2 on pour, and stone $m$ gives $\frac1m$ of a cup. In the second only the houses pour, and in the third only the squares. Each bowl gets ten gifts.

| Gift | All stones | Houses | Squares |
|---:|---|---|---|
| 1 | stone 2: 100 g | house 2: 100 g | stone 4: 50 g |
| 2 | stone 3: 67 g | house 3: 67 g | stone 9: 22 g |
| 3 | stone 4: 50 g | house 5: 40 g | stone 16: 12.5 g |
| 4 | stone 5: 40 g | house 7: 29 g | stone 25: 8 g |
| 5 | stone 6: 33 g | house 11: 18 g | stone 36: 6 g |
| 6 to 10 | stones 7 to 11: 114 g | houses 13 to 29: 53 g | stones 49 to 121: 13 g |
| Together | 2.02 cups | 1.53 cups | 0.56 cups |

(Oliver's second bowl had only 1.4 cups. Euclid had been thirsty.)

![Figure 3. The three bowls after ten gifts each. The lines stand at one cup and at two.](figs/03-en.svg)

Now look at the three bowls, and say which of them would overflow if one went on for ever. You cannot see it. The three levels are just three levels. We only know it because of tale 10.6: the first has no upper end, the second has none either, and the third never gets one full cup. A program that adds up a million squares comes to 0.645 cups.

Go on with the second bowl for a while. From house 401 on each gift is less than half a gram, and a balance that shows whole grams shows 0. House after house pours, and the balance says each time that nothing has come. Whoever trusts it writes down that the bowl has stopped at a little more than two cups. This is the most honest mistake of the evening. The balance was right about each gift, and wrong about all of them together.

### Third experiment: the primes as paper strips

You need paper, scissors and a ruler with millimetres. Cut one strip for each house up to 30. The strip of house $p$ is $\log p$ centimetres long. These are the weights from the first tale, and now one can hold them in the hand.

| House | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Strip in cm | 0.7 | 1.1 | 1.6 | 1.9 | 2.4 | 2.6 | 2.8 | 2.9 | 3.1 | 3.4 |

Lay the ten strips end to end beside the road. They reach to 22.6 centimetres, and the road up to stone 30 has 30. Now add a second strip of house 2 for the stone 4, a third for 8 and a fourth for 16, two more strips of house 3 for 9 and 27, and one more of house 5 for 25. That makes 28.5 centimetres.

![Figure 4. Above, the ten houses up to stone 30. Below, the powers have been put in too, in orange. The ruler is the road.](figs/04-en.svg)

Alice and Oliver did it for the whole table. The 37 houses up to stone 160 gave a row of 141.7 centimetres. With the 13 powers it was 156.7. So the houses, each with its own weight, are nearly as long as the road itself. The lid from tale 10.4 says that the row of the houses can never be longer than $\log4$ times the road, and that would be about 222 centimetres here.

Then Oliver found a game. If one lays strips end to end, their numbers are multiplied, because a sum of logarithms is the logarithm of the product. The strips of 2 and 5 together are 2.3 centimetres long, and this is the price of a zero. So he made a row of strips of 2 only and a row of strips of 3 only, and wanted them to be equally long. If one could cut without a fault, eight twos and five threes would differ by half a millimetre. Nineteen twos and twelve threes would differ by less than a seventh of a millimetre, and that is thinner than his pencil line.

![Figure 5. Eight twos above five threes, and nineteen twos above twelve threes. The second pair looks equal, and is not.](figs/05-en.svg)

"Equal," said Oliver, and put down the scissors.

"Then $2^{19}$ would be $3^{12}$," said Alice. But the first number is even and the second is odd. They are 524,288 and 531,441. It is the same with any two rows that do not hold the same strips: they are never equally long, since each number can be taken apart into primes in only one way. The ruler cannot see this. (People who tune pianos can hear it. Twelve pure fifths, one on top of the other, are not quite seven octaves, and the small gap that is left is the one between these two rows.)

## Puzzles

1. The mason wants a gate with at least 100 zeros at the end of its number $n!$. What is the smallest stone $n$ for it? And why can he never have a gate with exactly five zeros?
2. Tullakarr chooses 20 lamps from 40. Which of the houses 17, 19, 23, 29, 31 and 37 are in the number of ways? How many twos are in it? Do not work the number out.
3. Is the number $\binom{1000}{500}$ divisible by 5? Is it divisible by 7? In base 5 the number 500 is written $4000$, and in base 7 it is $1313$.
4. Somebody has multiplied all primes up to 1,000 and shows you a result with 700 digits. How do you know, without multiplying, that there is a mistake?
5. Can $1\cdot2\cdot3\cdots n$ be a square number for some $n\ge2$? The lantern knows the answer.
6. Twenty guests have the numbers 1 to 20. Seat them in ten pairs, so that the sum of each pair is a prime. Does it work for each even number of guests?
7. The number 10,001 is $10^4+1$. Which are the only primes below 100 that could divide it? How many divisions do you need to take it apart?
8. In a fourth bowl only the houses of the chain 2, 3, 5, 7, 13, 23, 43 and so on pour, where each is the farthest house in the light of the one before. Does this bowl overflow in the end?
9. Are there about as many houses between $x$ and $2x$ as there are up to $x$? Say what you mean by "about".

::: {.answers}
**Answers.**

1. One needs 100 fives. Up to stone 400 there are $80+16+3=99$ of them, and stone 405 brings the next one: $81+16+3=100$. So $n=405$. Up to 24 there are four fives, and the stone 25 brings two at once, so the number jumps from four zeros to six.
2. The houses between 20 and 40 are in it, each once: 23, 29, 31 and 37. The houses 17 and 19 lie between $\frac23\cdot20$ and 20, so they are not. In base 2 the number 20 is $10100$. If one adds it to itself, two columns carry, so there are two twos. (The number is 137,846,528,820.)
3. In base 5 one adds $4000+4000$. There is one carry, so 5 divides the number, exactly once. In base 7 one adds $1313+1313=2626$ without any carry, so 7 does not divide it.
4. The product is less than $4^{1000}$, and this number has 603 digits. (The true product has 416.)
5. No. Let $m$ be the half of $n$, rounded down. There is a prime $p$ with $m<p\le2m$, so it is among the factors. Its double is at least $2m+2$, and this is more than $n$. So $p$ is in the product exactly once. In a square each prime comes an even number of times.
6. Take the prime 23, a little beyond 20. The pairs are $3+20$, $4+19$ and so on up to $11+12$. The guests 1 and 2 are left, and $1+2=3$. It works for each even number $2n$: by the theorem of the lantern there is a prime $q$ between $2n$ and $4n$. It is odd. Seat $2n$ with $q-2n$, the next one down with the next one up, until they meet. A smaller even number of guests is left, with the numbers from 1 on, and one begins again.
7. If $p$ divides $10^4+1$, then the dancer with the number 10 is at $-1$ after four steps and at home after eight. So $p-1$ is a multiple of 8, and only 17, 41, 73, 89 and 97 are possible. The third division works: $10{,}001=73\cdot137$.
8. No. Two moves of the chain always lead past the double, for otherwise the first move would not have gone to the farthest house. So each gift is less than half of the gift two places before it. The gifts of 2, 5, 13 and so on make less than $\frac12+\frac14+\frac18+\dots=1$, and those of 3, 7, 23 and so on make less than $\frac23$. The bowl stays below $\frac53$ of a cup. (A program gets about 1.34.)
9. Yes, if "about" is the sign $\sim$. By the prime number theorem $\pi(2x)/\pi(x)$ goes to 2, so the quotient of the two halves goes to 1. But it is a little below 1 for a long time. Up to 500,000 there are 41,538 houses, and from there to a million there are 36,960.
:::

## The notebook of the chapter

On the third evening, when the strips had been put away in an envelope, Alice wrote the whole road on one page.

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| Houses with a light | How many houses up to stone $x$? | $\pi(x)$, $\theta(x)$, $\psi(x)$ | One house for about $\log x$ stones | One gap says nothing |
| The gate | How often is $p$ in $n!$? | $\lfloor\frac np\rfloor+\lfloor\frac n{p^2}\rfloor+\cdots$ | One carry, one factor $p$ | 25 brings two fives |
| The middle | Which number has the houses in it? | $\binom{2n}n$ | All between $n$ and $2n$, none between $\frac23n$ and $n$ | For the gap one needs $n\ge3$ |
| The form | Not too many, not too few? | A lid $4^n$, and porters with at most $2n$ | Two fences around $x/\log x$ | Fences give no limit |
| The lantern | Is there always a next house? | $n<p\le2n$ | Without it, the wall would lack bricks | It does not say where |
| The bowl | Does it overflow? | $\sum\frac1p>\log\log x-1$ | It has no upper end | Nobody will see it |
| The left side | Does one side run out? | $4N-1$, $a^2+1$, $\Phi_n(a)$ | Primes that leave 1, without end | Dirichlet's theorem was taken on trust |
| The dinner | What does "about" mean? | $f\sim g$ | $\pi(x)\sim x/\log x$ | The difference may still grow |

::: {.verse}
**Three Evenings**

| We laid a road on kitchen wood,
|     With stones as small as peas.
| The lamp burnt on from where it stood
|     And found a house with ease.
|
| The bowl took in a smaller drop
|     Each time we came to pour.
| The balance said it had to stop.
|     The bowl said: "Just one more."
|
| The strips of all the houses lay
|     As long as road, or near.
| The cat lay down on them to say
|     That counting ended here.
|
| So roll the paper, dry the cup,
|     And put the lantern out.
| The road goes on when we are up
|     In bed, without a doubt.
:::

## The next door

On the fourth day they took the lantern back. Tullakarr was not at home. On her door there was a card, and on the card there was a number with a hundred digits. Under it she had written: "Is there a house at this stone? I should like to know before I carry the ladder there."

![Figure 6. The card on the door.](figs/06-en.svg)

Oliver began at once. The number was odd. It could not be divided by 3 either, nor by 5, nor by 7. Alice worked out how long he would need. To be sure, one has to try all primes up to the square root, and the square root has fifty digits. A machine that tries a thousand million primes in a second would need more than $10^{31}$ years.

"One could ask a dancer," she said. If there is a house at stone $p$, each dancer whose number $p$ does not divide is at home after $p-1$ steps. So if just one of them is not at home, there is no house, and one knows it without a single divisor. But if they all come home, has one then seen a house, or only good dancers? How does one know that a number with a hundred digits is prime, if nobody can try all the divisors?
