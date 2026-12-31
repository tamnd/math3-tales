---
title: Three Evenings at the Kitchen Table
form: 2
quote: "First they put a road on me, then three bowls, then the cat. I was bought for breakfast."
by: "The kitchen table"
---

Professor Abel's kitchen table is a metre and sixty long. With one stone to each centimetre the road went as far as stone 160, and house 163 had to stand on a chair.

"How much of the road is missing now?" asked Alice.

"As much as before," said the professor, and he moved the butter. They had Tullakarr's lantern, her measuring cup and her roll of paper, one for each evening. You can do the same at your own table.

## The laboratory

### First experiment: less oil for the lantern

You need a strip of paper, a pen and two buttons. Draw a stone at each centimetre, and put a small house at each prime: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157. The last one is 163, on the chair.

A button is somebody who walks with the lantern. At stone $n$ it gets oil for $n$ steps, and at each house it may be filled again. Alice always went to the farthest house in the light: from 2 to 3, 5, 7, 13, 23, 43 and 83, and with the eighth move she was on the chair. Oliver sometimes stopped earlier, for example at 11.

![Figure 1. The road on the kitchen table, and Alice's eight moves. House 163 stands on the chair.](figs/01-en.svg)

Can it pay to stop early? Push both buttons along, one move each. Whoever is farther out also has light farther out. So any house that Oliver can reach with his next move, Alice can reach too, or she is already there or beyond it. He may draw level with her, but he never gets ahead. To take the farthest house each time is the best that anybody can do.

Now give the lantern less oil. Let it burn only for half of the way so far, or for a quarter, or for a tenth. Parts of a step do not count. At house 113 a tenth is oil for eleven steps. The light goes out at stone 124, and the next lamp is at 127.

*Find for each amount of oil the last house at which the light goes out before the next house. Then start at house 127, each time with another amount, and get past stone 1,000 with as few fillings as you can.*

::: {.play #last-light}
![Figure 2. House 113 with oil for a tenth of the way so far. The light ends at stone 124, and house 127 stands in the dark.](figs/02-en.svg)

On paper: divide the number of the house by 2, by 4 or by 10, round down, and go that many steps. With half the oil house 7 has light for 3 steps, up to stone 10, and the next house is 11. The strip shows you these places up to stone 160. Whether there are more of them farther out, it cannot tell you.
:::

Guess first, and then look here. The houses in the second column were found by a program that went up to stone 1,000,000.

| Oil for this part of the way so far | Houses from which the light does not reach the next one | Fillings from house 127 until past 1,000 |
|---|---|---:|
| the whole | none | 4 |
| a half | 3, 7 | 6 |
| a quarter | 2, 3, 5, 7, 13, 23 | 10 |
| a tenth | fourteen houses, the last one is 113 | 25 |

With a tenth of the oil one needs about six times as many fillings. The dark places all lie near the beginning of the road, where a tenth of the way is only a few steps.

The program made a search, and a search is no proof. From tale 10.8 we know that for each of these amounts the dark places come to an end somewhere, because the quotient of neighbouring houses goes to 1. We did not learn there at which stone this happens. For the whole amount we have a full proof that no place is dark, the one with the wall and the bricks in tale 10.5.

### Second experiment: three bowls

You need three bowls, a small cup, water, and a kitchen balance that shows whole grams. For us one full cup is 200 grams of water. Each gift is weighed alone in the small cup, and then it goes into the bowl. In the first bowl all stones from 2 on pour, and stone $m$ gives $\frac1m$ of a cup. In the second only the houses pour, and in the third only the squares. Each bowl gets ten gifts.

| Gift | All stones | Houses | Squares |
|---:|---|---|---|
| 1 | stone 2: 100 g | house 2: 100 g | stone 4: 50 g |
| 2 | stone 3: 67 g | house 3: 67 g | stone 9: 22 g |
| 3 | stone 4: 50 g | house 5: 40 g | stone 16: 12.5 g |
| 4 | stone 5: 40 g | house 7: 29 g | stone 25: 8 g |
| 5 | stone 6: 33 g | house 11: 18 g | stone 36: 6 g |
| 6 to 10 | stones 7 to 11: 114 g | houses 13 to 29: 53 g | stones 49 to 121: 13 g |
| Together | 2.02 cups | 1.53 cups | 0.56 cups |

(Oliver's second bowl had only 1.4 cups. Euclid the cat had been thirsty.)

![Figure 3. The three bowls after ten gifts each. The lines stand at one cup and at two.](figs/03-en.svg)

Now look at the three bowls, and say which of them would overflow if one went on for ever. You cannot see it. We know it from tale 10.6: the first has no upper end, the second has none either, and the third never gets one full cup.

Go on with the second bowl for a while. From house 401 on each gift is less than half a gram, and the balance shows 0 for the small cup. House after house pours, and the balance says each time that nothing has come. Whoever adds up its numbers finds that the bowl has stopped at a little more than two cups. But the bowl has no upper end.

### Third experiment: the primes as paper strips

You need paper, scissors and a ruler with millimetres. Cut one strip for each house up to 30. The strip of house $p$ is $\log p$ centimetres long; on most calculators the key for this logarithm is called ln. These are the weights from the first tale.

| House | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Strip in cm | 0.7 | 1.1 | 1.6 | 1.9 | 2.4 | 2.6 | 2.8 | 2.9 | 3.1 | 3.4 |

Lay the ten strips end to end beside the road. They reach to 22.6 centimetres, and the road up to stone 30 has 30. Now add a second strip of house 2 for the stone 4, a third for 8 and a fourth for 16, two more strips of house 3 for 9 and 27, and one more of house 5 for 25. That makes 28.5 centimetres.

![Figure 4. Above, the ten houses up to stone 30. Below, the powers have been put in too, in orange. The ruler is the road.](figs/04-en.svg)

Alice and Oliver did it for the whole table. The 37 houses up to stone 160 gave a row of 141.7 centimetres. With the 13 powers it was 156.7. So the strips of the houses together are nearly as long as the road itself.

Then Oliver found a game. If one lays strips end to end, their numbers are multiplied, because a sum of logarithms is the logarithm of the product. He made a row of strips of 2 only and a row of strips of 3 only, and wanted them to be equally long. If one could cut without a fault, eight twos and five threes would differ by half a millimetre. Nineteen twos and twelve threes would differ by less than a seventh of a millimetre, and that is thinner than his pencil line.

![Figure 5. Eight twos above five threes, and nineteen twos above twelve threes. The second pair looks equal, and is not.](figs/05-en.svg)

"Equal," said Oliver, and put down the scissors.

"Then $2^{19}$ would be $3^{12}$," said Alice. But the first number is even and the second is odd. They are 524,288 and 531,441. It is the same with any two rows that do not hold the same strips: they are never equally long, since each number can be taken apart into primes in only one way. The ruler cannot see this.

## Puzzles

The first two are easy, and the last three are harder.

1. The mason wants a gate with at least 100 zeros at the end of its number $n!$. What is the smallest stone $n$ for it? And why can he never have a gate with exactly five zeros?
2. Tullakarr chooses 20 lamps from 40. Which of the houses 17, 19, 23, 29, 31 and 37 are in the number of ways? How many twos are in it? Do not work the number out.
3. Can $1\cdot2\cdot3\cdots n$ be a square number for some $n\ge2$? The lantern knows the answer.
4. Twenty guests have the numbers 1 to 20. Seat them in ten pairs, so that the sum of each pair is a prime. Does it work for each even number of guests?
5. The number 10,001 is $10^4+1$. Which are the only primes below 100 that could divide it? How many divisions do you need to take it apart?

::: {.answers}
**Answers.**

1. One needs 100 fives. Up to stone 400 there are $80+16+3=99$ of them, and stone 405 brings the next one: $81+16+3=100$. So $n=405$. Up to 24 there are four fives, and the stone 25 brings two at once, so the number jumps from four zeros to six.
2. The houses between 20 and 40 are in it, each once: 23, 29, 31 and 37. The houses 17 and 19 lie between $\frac23\cdot20$ and 20, so they are not. In base 2 the number 20 is $10100$. If one adds it to itself, two columns carry, and by tale 10.2 there are two twos. (The number is 137,846,528,820.)
3. No. Take $1\cdot2\cdots10$. The prime 7 is in it, and the next multiple of 7 is 14, which is too large. So there is one single 7, and in a square each prime comes an even number of times. For each $n$ there is such a prime: let $m$ be the half of $n$, rounded down. By the theorem of the lantern there is a prime $p$ with $m<p\le2m$. Its double is at least $2m+2$, and this is more than $n$. So $p$ is in the product exactly once.
4. Take the prime 23, a little beyond 20. The pairs are $3+20$, $4+19$ and so on up to $11+12$. The guests 1 and 2 are left, and $1+2=3$. With 24 guests the next prime is 29. It gives the pairs $5+24$, $6+23$ and so on up to $14+15$. The guests 1 to 4 are left, and with the prime 5 they sit as $1+4$ and $2+3$. It works in the same way for each even number of guests. The lantern finds a prime $q$ beyond the largest guest and before its double. The largest guest sits with the one who makes the sum $q$, the next one down with the next one up, until they meet. If anybody is left, it is a smaller even number of guests, with the numbers from 1 on, and one begins again.
5. If $p$ divides $10^4+1$, then $10^4$ leaves $p-1$, and $10^8=10^4\cdot10^4$ leaves 1. So the dancer with the number 10 is back at mark 1 after eight steps, but not after four, and her round has exactly 8 steps. By tale 10.7, $p-1$ is a multiple of 8, and only 17, 41, 73, 89 and 97 are possible. The third division works: $10{,}001=73\cdot137$.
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
| The bowl | Does it overflow? | $\sum\frac1p>\log\log x-1$ | It has no upper end | It grows too slowly to be seen |
| The left side | Does one side run out? | $4N-1$, $a^2+1$, $\Phi_n(a)$ | No end of primes that leave 1 when divided by $n$ | Dirichlet's theorem was taken on trust |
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
| The strips, laid end to end, came near
|     The length the road had run.
| The cat lay down and made it clear
|     That counting now was done.
|
| So roll the paper, dry the cup,
|     And put the lantern out.
| The road goes on, and won't give up
|     When no one is about.
:::

## The next door

On the fourth day they took the lantern back. Tullakarr was not at home. On her door there was a card, and on the card there was a number with a hundred digits. Under it she had written: "Is there a house at this stone? I should like to know before I carry the ladder there."

![Figure 6. The card on the door.](figs/06-en.svg)

Oliver began at once with 2, 3, 5 and 7. None of them divided the number. Alice worked out how long he would need. To be sure, one has to try all primes up to the square root, and the square root has fifty digits. A machine that tries a thousand million primes in a second would need more than $10^{31}$ years.

"One could ask a dancer," she said. If there is a house at stone $p$, each dancer whose number $p$ does not divide is back at mark 1 after $p-1$ steps. So if just one of them is not there, there is no house, and one knows it without a single divisor. But if they all come back, has one then seen a house, or only good dancers? How does one know that a number with a hundred digits is prime, if nobody can try all the divisors?
