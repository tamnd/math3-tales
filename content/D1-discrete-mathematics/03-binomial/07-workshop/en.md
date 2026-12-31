---
title: The Keeper's Kitchen Table
form: 2
quote: "Whoever says that he has counted it twice has usually counted it once, twice as slowly."
by: "The log book of the harbour stair"
---

In January the waves wash over the stair, and its keeper stays in her kitchen. The table there has a drawer that sticks. In it Alice and Oliver found a pack of cards, a purse with old coins, a bag of beans and the log book of the last forty years.

"I use these things to check my numbers," said the keeper.

So they stayed until the evening and tried out what they had learned on the stair. You can do it too. The log book has one rule for this, and it stands on the first page: first write your guess down, and only then begin. The answers to the experiments and the puzzles stand after the puzzles.

## The laboratory

### First experiment: a winner who never looks back

You need ten playing cards, six red and four black. Each card is a slip from the bucket: red says yes and black says no. Shuffle them well and turn them over one after the other. Was red ahead after every single card? Write down yes or no, shuffle again, and do this twenty times. How many times out of twenty will the answer be yes? Write your guess down first.

Then comes the harder question. With six to four, red wins by two cards, and still it is rarely ahead all the time. *How many yes slips out of $100$ must there be, so that yes is ahead after every slip in half of all readings?* Would sixty be enough, or seventy? Write one number down. If you read this page on a screen, you can set your number below and have the bucket read a hundred times. If you read it on paper, follow the note under the picture.

::: {.play #cat-votes}
![Figure 1. One reading of 60 yes and 40 no. The line shows by how much yes is ahead after each slip, and the ring marks the first tie. Right after it, yes is behind for three slips.](figs/01-en.svg)

On paper: take only eight cards, more red than black, and look for the number of red cards with which red is always ahead in half of all readings. The tale "Always Ahead" has the formula. It needs only the difference and the sum of the votes, so the answer for eight cards also gives the answer for a hundred slips.
:::

A count of a hundred readings is never quite exact. If the true share is one half, the hundred will often show $45$ or $55$. It helps to read the same bucket more often and to count all the readings together. After a thousand readings one is mostly between $47$ and $53$ out of each hundred.

### Second experiment: thirty-two beans on step 5

You need five coins that look different, $32$ beans and a sheet of paper. Draw the six stones of step $5$ side by side, and write the places $0$ to $5$ under them. Now throw the five coins. Each coin is one hop, and heads means to the right. So the number of heads is the place at which the way ends. Lay a bean there, and throw again until all the beans are gone. It takes about a quarter of an hour.

![Figure 2. Five coins make a way down. Here heads came three times, so the bean goes to place 3.](figs/02-en.svg)

There are $32$ ways down to step $5$, and they are equally likely. Ten of them end at place $2$, so on average ten of the $32$ beans lie there. In the same way the averages for the six stones are $1$, $5$, $10$, $10$, $5$ and $1$. On a single evening it will come out a little differently. Some ways get two or three beans, and others get none.

Write down two guesses before the first throw. How many beans will lie on the two middle stones together? And if you spent a thousand evenings like this, on how many of them would the beans lie exactly as $1$, $5$, $10$, $10$, $5$, $1$?

### Third experiment: steps that are empty inside

On step $7$ every number between the two ends is divisible by $7$. On step $4$ this fails, because the $6$ in the middle is not divisible by $4$. We call a step **empty inside** if all numbers between its two ends are divisible by the number of the step. *Which of the steps from $2$ to $30$ are empty inside?* First guess only how many of these $29$ steps it will be.

You need not calculate with large numbers for this. Add as on the stair, but of each sum keep only the remainder on division by the number of the step. For step $6$ you never write anything larger than a $5$.

::: {.play #painted-stair}
![Figure 3. The steps 0 to 5 with the remainders on division by 6. A coloured stone leaves a remainder. A white stone shows 0, so its number is divisible by 6. Step 6 is still covered.](figs/03-en.svg)

On paper: take the remainders of step $5$, which are $1$, $5$, $4$, $4$, $5$, $1$. Add neighbours and subtract $6$ if the sum is $6$ or more. Is step $6$ empty inside? Then do the same for step $8$ and step $9$, each time from the top and with its own number.
:::

## Puzzles

1. Step $7$ says $1$, $7$, $21$, $35$, $35$, $21$, $7$, $1$. Write down step $8$. How can you check it with a single sum?
2. The pyramid of cannonballs gets ten layers, the lowest with $55$ balls. How many balls are there in all?
3. Four rowers live on the Upper Bank and five on the Lower Bank. How many crews of three have at least one person from the Upper Bank? Oliver first takes one of the four and then two of the eight who are left, and says $4\cdot28=112$. But from nine people one can make only $84$ crews. Where is the mistake, and what is the right number?
4. Put $x=3$ into the line for $(1+x)^5$. What is the sum, and what does it count for five rowers? Ten coins fall in just as many ways. Can you match the two?
5. Alice and Oliver each throw five coins. What is the chance that both get the same number of heads? Hint: Oliver turns all his coins over after the throw.
6. A vote ends with five yes and three no. In how many of the $\binom83=56$ readings is yes always ahead? In how many is it never behind?
7. Six stones lie around the $10$ on step $5$. Multiply every second one of them: $4\cdot10\cdot15$, and then the three others: $6\cdot20\cdot5$. Try it around another stone that is not on the edge. Why does it always work?
8. How many stones on step $20$ are odd, and at which places are they? And is the stone on step $1000$ at place $488$ odd or even?
9. The number on step $15$ at place $3$ is $\frac{15\cdot14\cdot13}{3\cdot2\cdot1}$. How can you see without calculating that it is not divisible by $15$? What does this say about the third experiment?

![Figure 4. The six stones around the 10. The three blue ones and the three orange ones have the same product.](figs/04-en.svg)

::: {.answers}
**Answers.**

*First experiment.* With six to four, red is always ahead in $\frac15$ of all orders. That is four out of twenty on average. In twenty readings by a computer it happened to be four. For one half the difference must be half of the sum. With eight cards that is a difference of $4$, so six red and two black. With a hundred slips it is $75$ yes and $25$ no. A winner needs three votes for each vote against him to be ahead all the time in just half of the readings. With $55$ to $45$ he manages it only in one reading out of ten on average.

*Second experiment.* On average there are $20$ beans on the two middle stones. When a computer threw the coins for this page, the stones got $1$, $7$, $8$, $9$, $4$ and $3$ beans, and that is $17$ in the middle. Exactly $1$, $5$, $10$, $10$, $5$, $1$ is likelier than any other result, but on average it comes less than once in a thousand evenings. To find this, choose which bean goes to place $0$, which five of the other $31$ go to place $1$, and so on, just like crews. Multiply by the number of ways for each bean, and divide by all $32^{32}$ possible evenings. A computer did this and found about $0.0009$.

*Third experiment.* Ten steps are empty inside: $2$, $3$, $5$, $7$, $11$, $13$, $17$, $19$, $23$ and $29$. These are exactly the prime numbers up to $30$. Step $6$ has the remainders $1$, $0$, $3$, $2$, $3$, $0$, $1$, so three stones between its ends are not divisible by $6$. On step $8$ there are three as well, and on step $9$ two. The stair finds the prime numbers by adding only, and puzzle 9 shows why no other step is empty.

*The puzzles.*

1. Step $8$ says $1$, $8$, $28$, $56$, $70$, $56$, $28$, $8$, $1$. The sum must be $2^8=256$, and it is.
2. The layers $1$, $3$, $6$ up to $55$ lie on the line of place $2$, from step $2$ to step $11$. The hockey stick ends on step $12$ at place $3$, and $\binom{12}3=\frac{12\cdot11\cdot10}6=220$.
3. A crew with two people from the Upper Bank was counted twice, because each of the two can be the one who was taken first. A crew with three was counted three times. It is easier to take away the crews without anybody from the Upper Bank: $\binom93-\binom53=84-10=74$.
4. The sum is $4^5=1024$. Each rower now has four answers: he stays on the quay, or he goes and takes one of three benches. Two coins also have four results. So give each rower two coins, and each result of the ten coins says for each rower what he does.
5. After the turning, Oliver has as many tails as he had heads before, and so as many heads as he had tails. If both had the same number of heads, there are now exactly five heads among the ten coins, and this holds backwards as well. All $1024$ results stay equally likely. So the chance is $\frac{252}{1024}$, about one quarter. This is the old question about half heads again.
6. Yes is always ahead in $\frac{5-3}{5+3}=\frac14$ of the readings, and these are $14$. Yes is never behind in $\frac{5-3+1}{5+1}=\frac12$ of them, and these are $28$.
7. Both products are $600$. The table after these answers shows the six stones, each written with the formula $\frac{n!}{k!\,(n-k)!}$. Compare its two columns. Above the lines both have $4!$, $5!$ and $6!$. Below the lines both have $1!$, $2!$, $3!$ and once more $2!$, $3!$, $4!$, only in another order. So the products are equal. Around any other inner stone the same thing happens with other numbers.
8. We have $20=16+4$, so there are four odd stones, at the places $0$, $4$, $16$ and $20$. And $1000=512+256+128+64+32+8$, while $488=256+128+64+32+8$. All parts of $488$ are parts of $1000$, so the stone is odd.
9. The $15$ has one factor $3$, and $14$ and $13$ have none. Below there is a $3$ too, and it cancels the only one. So the number is not divisible by $3$, and then not by $15$ either. In fact it is $5\cdot7\cdot13=455$.

   This works for each step $n$ that is no prime number. Take a prime $p$ that divides $n$, and look at place $p$. Above stand $p$ numbers in a row, from $n$ down, and only $n$ is divisible by $p$. The $p$ below takes one factor $p$ away. So $\binom np$ has one factor $p$ less than $n$, and $n$ does not divide it.

*The table for puzzle 7.*

| Step | Blue stone | Orange stone |
|---|---|---|
| $4$ | $4=\frac{4!}{1!\,3!}$ | $6=\frac{4!}{2!\,2!}$ |
| $5$ | $10=\frac{5!}{3!\,2!}$ | $5=\frac{5!}{1!\,4!}$ |
| $6$ | $15=\frac{6!}{2!\,4!}$ | $20=\frac{6!}{3!\,3!}$ |
:::

## The notebook of the chapter

The last pages of the log book were empty. The keeper let Alice write on one of them what the whole stair can do.

| Tale | The question | What one writes down | The reason in one sentence | Take care |
|---|---|---|---|---|
| The number on each stone | What does the number count? | $\binom nk=\binom{n-1}{k-1}+\binom{n-1}k$ | The last hop, or the last rower, has two possibilities | Two equal numbers give no reason yet, but a matching does |
| The hockey stick | Why does a line add up to a stone? | $\binom kk+\dots+\binom nk=\binom{n+1}{k+1}$ | One list of crews, sorted by the highest number | Each crew must stand in exactly one column |
| A whole step at once | What does a step add up to? | $(1+x)^n$ with $x=1,-1,2$ | Each rower takes $1$ or $x$ from his bracket | With $-1$ the top step is an exception |
| The largest stone | How likely is exactly half? | $p_n^2<\frac1{2n+1}$ | Two products fit into each other | The likeliest case can be rare |
| Always ahead | How often does the winner always lead? | $\frac{a-b}{a+b}$ | Folding the part before the first tie pairs the other orders | All orders must be equally likely |
| The stair in winter light | Which stones are odd? | $10=8+2$, so $2\cdot2$ odd stones | Below a step that is all white the stair begins twice | Empty inside are only the steps of primes |

In the fourth row $p_n$ is the chance of exactly $n$ heads in $2n$ tosses. In the fifth, $a$ is the number of votes for the winner and $b$ the number against.

Under the table she wrote what the six tales have in common. If you want to know a number, look for a second thing that has the same number and is easier to count. Then show that nobody is left over.

::: {.verse}
**The Log Book**

| Forty years in lines and dots,
| Coins and crews and inky blots:
| When a heap was hard to count,
| Others had the same amount.
|
| Count the crews that put to sea,
| Count the ways from stone to quay.
| Pair them off, and when you're done,
| Both are known by counting one.
|
| Fold the paper, keep the end,
| Turn the coins thrown by your friend.
| Many numbers in this book
| Only took a second look.
:::

The keeper read it, took the pen and added the date. Then she pushed the drawer back in, and it stuck.

## The next door

It had got dark. Something knocked at the kitchen window, but low down, where no hand would knock. On the sill sat a wet pigeon with a letter on its leg.

"That one belongs across the square," said the keeper. She tapped on the glass, and the pigeon flew off with its letter. On the other side of the square stands the pigeon house, with nine holes in three rows. One pigeon after the other was coming home. Alice counted them as they went in, and the wet one was the tenth and last. But it was too dark to see which hole each of them had taken.

![Figure 5. The pigeon house at night, with nine holes. The tenth pigeon is on its way.](figs/05-en.svg)

"Nine holes," said Oliver after a while. "Then somebody is not alone tonight."

Nobody had seen it, and nobody could say in which hole. He was sure all the same. What can one be sure of without knowing where it is?
