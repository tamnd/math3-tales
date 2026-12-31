---
title: The Post Office on Sunday
form: 2
quote: "Closed on Sundays. Primes may be left at the side door."
by: "Notice at the post office"
---

The guards had marched off after breakfast. Twenty-three bowls stood washed on the shelf, and the postmistress was asleep. On the wall behind the counter still hung the card for practice, with 3233 and 17. Somebody had left the drawer with the dials open, and beside it stood a jar with red and white beans. Euclid lay on the scales and weighed as much as two hundred letters.

Oliver had come down early because of Saturday's question. Is 2753 the only number that opens the king's lock? He wished to begin with a lock so small that one can try everything. You can try it with him.

## The laboratory

### 1. The second key

The small lock has the numbers 55 and 3. A message is a number from 0 to 54. To shut it one sets the crank to the message and turns 3 times on a clock with 55 hours. To open the card one sets the crank to the card and turns $d$ times.

A message comes back if the number after these turns is the message again. Now $55=5\cdot11$. The clock with 5 hours is home after 4 turns and the clock with 11 hours after 10, so both are home after $4\cdot10=40$. And $3\cdot27=81=2\cdot40+1$. So 27 turns open every card, just as the king's 2753 do on his lock. Does any other number of turns do the same?

::: {.play #second-key}
![Figure 1. The 55 messages, opened with one single turn. Nine come back, and forty-six do not.](figs/01-en.svg)

**Is 27 the only number of turns from 1 to 40 that brings back all 55 messages?** Say yes or no first, and then change the number of turns.

Each box is a message. Its line is the remainder by 5, and its column is the remainder by 11, as in the table with the fifteen boxes (tale 9.6). A dark box with a white number is a message that comes back.

On paper: take the message 2. Its card is 8. Multiply by 8 again and again on the clock with 55 hours, and write down the hours until the 2 appears. Count the turns. Then do it once more with the message 3, whose card is 27.
:::

Write down each key that you find. The answer comes after the third experiment.

### 2. Five beans in a row

You need five red and five white beans. Lay five of them in a row, in any colours. Take the first bean away and lay it down at the other end. Do this again and again, and write down each row, until the row from the beginning is back. How many different rows did you get? Can it be two, or three, or four? Guess, and then try it with other rows.

With five places and two colours there are $2^5=32$ rows. Two of them have a single colour, and there the move changes nothing. Each of the other 30 comes back for the first time after five moves. So these 30 fall into six groups of five. If one bends a row into a circle, each group is a single necklace that one can begin at five beans.

![Figure 2. The six necklaces of five beans with both colours. Below a row of four that comes back after two moves.](figs/02-en.svg)

| Beans in a row | Rows | With one colour | With both | How the rows with both colours fall into groups |
|---:|---:|---:|---:|---|
| 4 | 16 | 2 | 14 | three groups of 4, one of 2 |
| 5 | 32 | 2 | 30 | six groups of 5 |
| 6 | 64 | 2 | 62 | nine groups of 6, two of 3, one of 2 |
| 7 | 128 | 2 | 126 | eighteen groups of 7 |

Why are there no small groups at 5 and at 7? Suppose a row of five is back for the first time after $k$ moves. Then it is back after $2k$, $3k$ and so on too. After five moves every row is back, for each bean has gone round once. If $k$ did not go into 5, then fewer than $k$ moves would be left over, and the row would be back after those already. So $k$ goes into 5. But 5 is a prime, and $k$ is 1 or 5. A row that is back after a single move has one colour.

The same holds for each prime $p$, and so $p$ goes into $2^p-2$. With beans in $a$ colours there are $a^p$ rows, and $a$ of them have a single colour. The others fall into groups of $p$, so $p$ goes into $a^p-a$. On a clock with $p$ hours this means that $p$ turns by $a$ lead to the hour of $a$. If this hour is not 0, one may cancel one factor $a$ (tale 9.4), and then $p-1$ turns lead to 1. That is Fermat's theorem (tale 9.5) with a second proof, by beans.

### 3. The number in your friend's head

Ask a friend to think of a number from 0 to 104. He tells you only what is left when he divides it by 3, by 5 and by 7. You calculate with the line in chalk from the kitchen wall. Take 70 for each one that is left by threes, 21 for each one by fives and 15 for each one by sevens. Add, and take away 105 until less than 105 remains. How often must one take away 105 at the most? Guess before you read the table.

| He says | You add | Take away 105 | His number |
|---|---|---|---:|
| 1, 2, 3 | 70 + 42 + 45 = 157 | once | 52 |
| 0, 4, 6 | 0 + 84 + 90 = 174 | once | 69 |
| 2, 0, 5 | 140 + 0 + 75 = 215 | twice | 5 |

![Figure 3. Three numbers thought of, three sums. What sticks out behind the last full 105 is the number.](figs/03-en.svg)

More than 2, 4 and 6 cannot be left. That makes $140+84+90=314$, and after taking away twice it is 104. So twice is always enough. The reason why the trick works stands in tale 9.6. It works for each of the 105 numbers, as long as your friend divides without a mistake.

### 4. What the small lock says

Which numbers of turns have you found in the first experiment? For some of them this comes out:

| Turns for opening | Turns in all, with the 3 for shutting | Come back on the clock with 5 hours | On the clock with 11 hours | Messages that come back |
|---:|---:|---:|---:|---:|
| 1 | 3 | 3 of 5 | 3 of 11 | 9 |
| 3 | 9 | 5 of 5 | 3 of 11 | 15 |
| 7 | 21 | 5 of 5 | 11 of 11 | **55** |
| 17 | 51 | 3 of 5 | 11 of 11 | 33 |
| 27 | 81 | 5 of 5 | 11 of 11 | **55** |

There is a second key, and it is the 7. With it the card 8 runs through the hours 8, 9, 17, 26, 43, 14 and 2.

Look at the lines and the columns. With 3 turns whole columns are full. The 9 turns in all are twice 4 and one more, so on the clock with 5 hours everything is right. With 17 turns whole lines are full. The 51 turns are five times 10 and one more, so now the clock with 11 hours is right and the other is not. With 7 turns there are 21 in all. That is five times 4 and one more, and it is also twice 10 and one more. Both clocks are home together after 20 turns already.

So $d$ is a key if $3d$ is one more than a multiple of 20. These are 7, 27, 47 and so on, always 20 further. Why is there no other? Follow the message 2. On the clock with 5 hours it goes through 2, 4, 3, 1 and then through the same four hours again. So it shows 2 only when the turns in all are one more than a multiple of 4. On the clock with 11 hours it goes through 2, 4, 8, 5, 10, 9, 7, 3, 6, 1 and then begins again. There it shows 2 only when they are one more than a multiple of 10. A key must be right on both clocks. So $3d-1$ is a multiple of 4 and of 10, and therefore of 20.

And the king? His clocks are home after 60 turns and after 52. The smallest common multiple is $780=13\cdot60=15\cdot52$, a quarter of 3120. Go through 781, 1561, 2341 and so on, always 780 further. The ninth of these numbers is the first that is a multiple of 17:

$$17\cdot413=7021=9\cdot780+1.$$

The king can open each card with 413 turns in place of 2753. A machine has shut and opened all 3233 messages in this way, and all came back. There is no smaller key. On his two clocks too the message 2 is home only after the multiples of 60 and of 52, as the machine has tried.

## Puzzles

The first four need only a pencil. The last four take longer, and for them it may help to walk up and down.

1. On the clock with 11 hours the 10 is one step before the 0. Find a rule like that of the nines for division by 11, and test the number 918,082 with it.
2. What are the last two digits of $3^{100}$? Do not write out the number.
3. The product $1\cdot2\cdot3\cdots100$ ends in many zeros. How many?
4. A hundred pigeonholes with little doors are shut. The first guard turns every door, from shut to open or from open to shut. The second guard turns every second door, the third every third, and so on up to the hundredth. Which doors are open at the end?
5. Take a prime that is larger than 3, square it and take 1 away. From 5 one gets 24, from 7 one gets 48, from 11 one gets 120, from 13 one gets 168. Why is it always a multiple of 24?
6. Show that 30 goes into $n^5-n$ for every natural number $n$. Three small clocks help.
7. Make a line in chalk like 70, 21, 15 for rows of 3, 4 and 5. A troop is smaller than 60, and its last rows are 2, 3 and 4. How large is it?
8. A guard sees the card 2790 on its way to the king. He does not know the message. Even so he can make a card for the message that is twice as large. How? The lock is the one with 3233 and 17.

::: {.answers}
**Answers.**

1. Each step to the next place multiplies by 10, and 10 stands at the same hour as $-1$. So the digits, beginning at the right, count with plus and minus by turns. Here $2-8+0-8+1-9=-22$, and that is a multiple of 11. So 918,082 is one too, namely $11\cdot83462$.
2. They are 01. Look at a clock with 100 hours. $3^{10}=59049$ stands at 49, and $49^2=2401$ stands at 1. So $3^{20}$ is home, and $3^{100}$ is five times home.
3. It has 24 zeros. For each zero one needs a 2 and a 5 in the recipe. Among the numbers to 100 there are 20 multiples of 5, and four of them, 25, 50, 75 and 100, bring a second 5. Twos there are more than enough, for 50 of the numbers are even.
4. The doors 1, 4, 9, 16, 25, 36, 49, 64, 81 and 100. Door $n$ is turned once for each divisor of $n$. The divisors go in pairs, $d$ with $n/d$, so their number is even, unless one divisor is its own partner. That happens for square numbers only.
5. The prime is no multiple of 3, so on the clock with 3 hours it stands at 1 or at 2, and the squares 1 and 4 both stand at 1. It is odd, so on the clock with 8 hours it stands at 1, 3, 5 or 7, and the squares 1, 9, 25 and 49 all stand at 1. With 1 taken away, both clocks show 0. So 3 and 8 go into the number, and since they have no common divisor but 1, 24 does too.
6. On the clock with 5 hours $n^5$ stands where $n$ stands (experiment 2). On the clock with 2 hours it does too, for 0 stays 0 and 1 stays 1. On the clock with 3 hours $n^3$ stands where $n$ stands, so $n^5=n^3\cdot n^2$ stands where $n\cdot n^2=n^3$ stands, and that is $n$ again. So 2, 3 and 5 go into $n^5-n$, and because they are different primes, 30 does.
7. The line is 40, 45, 36, and take away 60. The 40 leaves 1 by threes and nothing by fours and fives, and so on. $2\cdot40+3\cdot45+4\cdot36=359$, and five times 60 less is 59. It is quicker with another thought: one guard more, and all three kinds of rows would be full. So it is $60-1$.
8. He shuts the message 2, for which he needs no key. $2^{17}=131{,}072$ gives the card 1752. Then he multiplies the two cards: $2790\cdot1752=4{,}888{,}080$ stands at 3017. Seventeen turns by 2 and seventeen turns by the message are together seventeen turns by twice the message. The king opens the card 3017 and reads 130. The little book has no sentence 130, and he will wonder.
:::

## The notebook of the chapter

| Question of the day | Answer | When to be careful |
|---|---|---|
| Which parcels will not split? | The primes, with exactly two divisors | 1 is no prime. To prove a prime one tests the primes up to the square root |
| Is the album ever full? | No. The product of the list plus 1 leaves 1 by each prime of the list | The new number itself need not be prime |
| How many recipes has a number? | From 2 up, exactly one, apart from the order | It needs Euclid's lemma, and in Even Street it is false |
| What may one calculate on a clock? | Plus, minus and times, with remainders on the way | Cancel only a factor that has no common divisor with $n$ but 1 |
| When is the hand at 1 again? | On a clock with $p$ hours after $p-1$ turns by $a$, if $p\nmid a$. In general after $\varphi(n)$, if $\gcd(a,n)=1$ | It is often home earlier. The number 341 passes the test with 2 and is not prime |
| Do the last rows fix the troop? | Yes, below the product of the row lengths | The row lengths must be coprime, two by two |
| How can all shut and only one open? | $ed$ is one more than a multiple of $\varphi(n)$ | That nobody else can open is not proved |

::: {.verse}
**Two Hands at One Door**

| One hand comes home with every four,
|     The other hand with ten.
| At twenty both stand at the door,
|     At forty once again.
|
| The king took sixty, fifty-two,
|     And multiplied the pair.
| A quarter of the turns would do,
|     For both by then are there.
|
| So is his key a bad one? No.
|     It opens every time.
| It only has more rounds to go
|     Before the clock can chime.
:::

## The next door

In the evening the postmistress came down in her slippers and opened the album. Since Tuesday she has known that it will never be full. Alice wished to put it in order and wrote a small number under each stamp. The 2 got the number 1, the 3 the number 2 and the 5 the number 3. The 53 got the number 16, as Oliver could confirm.

Then she stopped with the pencil in the air. There is no last prime, so this goes on without an end. Each prime gets a number, and each number from 1 on gets a prime. Nobody is left over on either side. So there would be as many primes as numbers.

Oliver protested. Of the first hundred numbers only 25 are primes, and further out one meets a hundred numbers in a row without any (tale 9.2). A part is smaller than the whole, he said, and everybody knows that from cake.

Professor Abel had put a postcard on the counter, and it was not in secret writing. It came from a hotel, and the night porter had written it. The hotel is full, he wrote, and they should come, for there is a room for each of them.

There is no last prime. How many are they, and is every endless heap as large as every other one?
