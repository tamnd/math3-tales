---
title: The Yard after the Feast
form: 2
quote: "Before the feast I was round. Then somebody asked how many notches I could catch."
by: "The ball of thread"
---

The guests had gone, the soup was eaten, and the dancers slept with their feet up. Nobody had cleared the yard. The chalk lay there, a pack of cards, a ball of thread, two trays and a tall pile of paper plates that the cook had bought and nobody had used. The dials were still drawn on the ground. Whoever comes in through the gate may try everything, and nobody has to be able to dance.

## The laboratory

### 1. How far does dancer 2 get?

Dancer 2 begins on stone 1, doubles at each beat, throws away full rounds and stops when he is on stone 1 again. Here are five dials, with 13, 17, 19, 23 and 31 stones. All five numbers are primes, so each stone except 0 can be undone, and each of them could be visited. Will he visit them all?

::: {.play #dancer-two}
![](figs/01-en.svg)

**How many stones does dancer 2 visit?** Choose a dial, say your guess, and then let him dance.

On paper it goes like this. Write 1 and double it. If the result is as large as the dial or larger, take the dial away once. Go on until 1 comes again, and count the steps. Decide beforehand if it will be all stones except 0, just half of them, or fewer.
:::

This is what comes out. Read it after your guess.

| Stones | 13 | 17 | 19 | 23 | 31 |
|---|---:|---:|---:|---:|---:|
| Stones except 0 | 12 | 16 | 18 | 22 | 30 |
| Steps of dancer 2 | 12 | 8 | 18 | 11 | **5** |
| So many times shorter | 1 | 2 | 1 | 2 | 6 |

The largest dial has the shortest way. On 31 stones he goes 1, 2, 4, 8, 16, and twice 16 is 32, which is 1 already. The size of the dial tells only which lengths are possible, for the number of steps always divides the number in the second line. On 13 and 19 stones dancer 2 is a primitive root, on the other three he is not.

### 2. Dealing cards home

Take eight cards and lay them in a row in order: ace, 2, 3, up to 8. Now cut the row in the middle. Push the first four together and put them on the left tray as one packet, and the last four on the right tray, both face up and in the same order as before. Then lay a new row: the first card of the left packet, the first of the right one, the second of the left one, and so on, until both trays are empty. All this together is one deal. The row is now A, 5, 2, 6, 3, 7, 4, 8. Do the same with the new row, and once more. After the third time the cards are in order again.

![Figure 1. Eight cards and three deals. The ace and the 8 never move, and all the others come home together.](figs/02-en.svg)

How many deals will the full pack of 52 cards need? It has more than six times as many cards. Say a number before you read on.

| Cards | 8 | 10 | 16 | 52 | 54 | 64 |
|---|---:|---:|---:|---:|---:|---:|
| Deals until home | 3 | 6 | 4 | **8** | **52** | 6 |

Eight deals are enough. But if somebody has left the two jokers in the pack, one needs 52.

To see the reason, count the places from 0, so that the ace lies at place 0. A card from the first half at place $k$ gets $k$ cards of its own tray in front of it, and as many of the other. So it comes to place $2k$. In a pack of 52 the second half begins at place 26. The card at place 26 comes to place 1, the one at 27 to place 3, and in general the card at $k$ comes to $2k-51$. But this is doubling and throwing away 51. The cards are dancer 2 on a dial with 51 stones, where each card starts on another stone. After $s$ deals the card from place $k$ lies at place $2^s\cdot k$. As soon as $2^s$ is 1 on this dial, that is place $k$ again, for all the cards at the same time. (The first and the last card never leave their places at all.) Now $2^8=256=5\cdot51+1$, and no smaller power will do. For 54 cards the dial has 53 stones, and there dancer 2 visits all 52.

### 3. A thread on a paper plate

Cut twelve notches in the rim of a paper plate, as on a clock, and number them from 0 to 11. Fix the end of a thread in notch 0. Then choose a step, say 5, and pull the thread straight across the plate to the notch that is five further, and again and again: 5, 10, 3, 8 and so on, until it is back at 0. With step 5 one single thread catches all twelve notches, and a star appears. With step 3 it is back after four notches, and to catch the other eight one needs two more threads. For which steps is one thread enough?

![Figure 2. The same plate with the steps 5, 3 and 8. The thread begins at the orange notch.](figs/03-en.svg)

| Step | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Notches on one thread | 12 | 6 | 4 | 3 | 12 | 2 |
| Threads for all notches | 1 | 2 | 3 | 4 | 1 | 6 |

The steps 7 to 11 give the same pictures as 5 to 1, wound the other way around. So step 8 in the picture is step 4 backwards.

The last line is the greatest common divisor of the step and 12, and the jump rule says why. One thread catches as many notches as 12 divided by this common divisor. With step 3 these are $12:3=4$ notches, so one needs 3 threads for all twelve. One thread is enough for the steps 1, 5, 7 and 11.

Now take a pencil and write beside the notches 0 to 11 the stones of dancer 2 on the dial of 13: 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7. Follow the thread with step 3 once more, and read the pencil numbers: 1, 8, 12, 5. That is the way of dancer 8, who stands beside notch 3. The thread with step 5 is the way of dancer 6, who visits everybody. So the plate shows the way of each dancer on the thirteen stones, for to go five notches further is to multiply by 6.

## Puzzles

The first ones are easy. From the fifth one on it is good to have a chair and a biscuit.

1. On 17 stones dancer 2 comes home after 8 steps. On which stone is he after 100 beats?
2. On a dial with $n$ stones, three or more, dancer $n-1$ begins to dance. How many steps does he need?
3. Take 14 cards and deal them as in the second experiment. How many deals until they are home? What does the row look like after half of them?
4. On 13 stones the dancers 4 and 10 need six steps each. How many does the dancer need whose number is their product? And how many does the product of the dancers 9 and 12 need, who need three and two?
5. Use the list with the beats 0 to 11 and the stones 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7. Which stones $x$ have $x^2\equiv10\pmod{13}$? For which beats $x$ from 0 to 11 is $5^x\equiv8\pmod{13}$?
6. A dial has 23 stones. Show that dancer 5 visits all except 0, and look at only two beats for this.
7. How long are the periods of $\tfrac1{49}$ and of $\tfrac1{77}$?
8. On the dial with 24 stones every dancer who can come home at all is home after at most two steps. Why? And does it hold on 48 stones too?
9. Multiply all primitive roots modulo 13 with each other. What comes out? Show that the same comes out for each prime larger than 3.

::: {.answers}
**Answers.**

1. $100=12\cdot8+4$, so he is where he is after 4 beats: on stone 16.
2. Two. His stone is one place before 0, so $n-1$ is $-1$, and $(-1)\cdot(-1)=1$. One step is not enough, because $n-1$ is not 1.
3. The dial has 13 stones, so 12 deals. After six $2^6=64$ is 12, that is $-1$, and the card from place $k$ lies at place $13-k$. The twelve cards in the middle lie in the opposite order, and the first and the last lie where they were.
4. $4\cdot10=40$ is 1, and dancer 1 needs one step. $9\cdot12=108$ is 4, and dancer 4 needs six. The rule "multiply the steps" is sure only if the two numbers of steps have no common divisor.
5. In the list stone 10 has beat 10. If $x$ has beat $i$, then $x^2$ has beat $2i$, counted on the clock with twelve beats. So $2i$ must be 10 or $10+12=22$. Then $i$ is 5 or 11, and the stones there are 6 and 7. In the second question 5 has beat 9, so $5^x$ has beat $9x$, and 8 has beat 3. So $9x$ must leave the remainder 3 when it is divided by 12, and this is so for $x=3$, $7$ and $11$.
6. The number of steps divides 22, so it is 1, 2, 11 or 22. After 2 steps he is on $25-23=2$. After 4 he is on 4, after 8 on 16, and $11=8+2+1$, so after 11 he is on $16\cdot2\cdot5=160=6\cdot23+22$. He is home neither at 2 nor at 11, so he needs 22.
7. If dancer 10 is home on the dial of 49, then he is home on the dial of 7 too, because 7 divides 49. On the dial of 7 he is home only at the multiples of 6. So on 49 he needs a multiple of 6 that divides $\varphi(49)=42$, and that is 6 or 42. But $10^6=20408\cdot49+8$, so it is 42. For 77 he has one foot on 7 and one on 11, with six and two steps, so 6.
8. Those who can come home are not divisible by 2 or by 3. One foot is on the dial of 3, where the units are 1 and $-1$, the other on the dial of 8, where 1, 3, 5 and 7 all have the square 1. So both feet are home after two steps. On 48 stones it does not hold: $5^2=25$ is not 1.
9. $2\cdot6\cdot7\cdot11=924=71\cdot13+1$, so 1. Now let $g$ be a primitive root for a prime $p$, and let $h$ be the stone that undoes it, so $g\cdot h=1$. Dancer $h$ takes back one step of $g$ at each beat, so he visits the same stones in the opposite order. He is a primitive root too. Could $g$ and $h$ be the same? Then $g^2=1$, and $g$ would be home after two steps, but he needs $p-1$ steps, and that is more than two. So the primitive roots stand in pairs $g$, $h$, and each pair gives 1.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| When is a dancer home? | After $\operatorname{ord}_n(a)$ steps, and that divides $\varphi(n)$ | Only if $a$ is coprime to $n$ |
| How many need just $d$ steps? | $\varphi(d)$, for each divisor $d$ of $p-1$ | For a prime $p$. On 8 stones it is wrong |
| Does somebody visit all? | Yes on each prime dial, a primitive root | The proof does not say who |
| How does one test $g$? | $g^{(p-1)/q}$ is not 1 for each prime $q$ that divides $p-1$ | One must be able to factor $p-1$ |
| On which dials is there one? | On $2$, $4$, $p^k$ and $2p^k$, with $p$ odd | From 8 on the tower of 2 has none |
| How does one turn times into plus? | With the index, modulo $p-1$ | The list depends on $g$, and for large $p$ it is hard to find |
| When are all home together? | At the bell, $\lambda_C(n)$ | It can come long before $\varphi(n)$ |
| How long is a period? | $\operatorname{ord}_n(10)$ | Only without the factors 2 and 5 |
| What is all this at bottom? | A cyclic group, a clock | Units can also be several clocks |

::: {.verse}
**The Yard after the Feast**

| The cards were home in eight, no more,
| One thread caught twelve, another four,
| The dancer doubled, stone by stone,
| Until he stood on One, alone.
|
| How far they go, how long they roam,
| The dial does not say.
| It only says: they all get home
| Who can undo their way.
:::

## The next door

Early in the morning Oliver went over the thirteen stones with a soup spoon and knocked on each of them. He had no plan. But some stones sounded clear, because the ground was hollow under them, and others sounded dull. The clear ones were 1, 3, 4, 9, 10 and 12.

Whoever had built the yard had chosen just these six. Alice looked at the numbers for a while. Then she took the rest of the chalk and multiplied each stone by itself.

![Figure 3. The stones with a clear sound are blue. On the right each stone is multiplied by itself on the dial of thirteen.](figs/04-en.svg)

The products were 1, 4, 9, 3, 12, 10, and then the same ones backwards: 10, 12, 3, 9, 4, 1. The clear stones are the squares. Each of them comes twice, and the other six stones never come. With the list of dancer 2 one could have seen it before, because the squares are the stones at the even beats: whoever goes $i$ steps twice has gone $2i$.

"And in the largest yard?" asked Oliver. That one has 101 stones, and he looked at the soup spoon, which was bent already. Which numbers on the dial are squares, and can one hear it without trying them all?
