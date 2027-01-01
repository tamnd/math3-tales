---
title: Wipe Two, Write One
form: 2
quote: "This morning I was ten numbers. By noon I was a 1, and I have never felt so concentrated."
by: "The blackboard in the second hall"
---

Oliver had chalk in his hair, on both elbows and, for reasons that he could not explain, in his left shoe. He had been standing at a blackboard for half an hour, in the second hall of the old arcade on the pier. A girl called Alice sat beside him on a tea chest and kept the list of his wrong tries. Behind the long table sat a man who owns a great many cups, always has them upside down, and likes to be asked what is under them. That afternoon only one cup stood before him. Under it, he said, lay the key to the biscuit cupboard, and anybody who made the blackboard end with a 0 might lift the cup. So far the list had three lines, and there was no 0 in it.

Could Oliver not do it, or could nobody?

## Two away, one back

On the board stand the numbers from $1$ to $10$. In each move one wipes out two of them, whichever one likes, and writes down their difference, the larger minus the smaller. Two equal numbers give $0$. Wipe out $7$ and $4$, and you write $3$. Then there are two threes on the board, and that is allowed.

![Figure 1. The first move of a game. Two numbers go, and one comes, so the board has one number less.](figs/01-en.svg)

After nine moves one number is left. May it be $0$?

Play it before you read on. Write the numbers on ten slips of paper, and keep a few empty slips for the differences. Play three times, and each time write down only the last number. We can wait. There is tea, although there are no biscuits.

Oliver's first game was very tidy. He always took neighbours, $10$ and $9$, then $8$ and $7$, and so on. That gave five ones, then two zeros and a one, and in the end a $1$.

![Figure 2. Oliver's first game. Each box below is the difference of the two boxes above it. The last number is 1.](figs/02-en.svg)

In his second game he always took two numbers that were five apart, $10$ and $5$, then $9$ and $4$, and so on. That gave five fives, then two zeros and a five, and in the end a $5$. In the third he began with $10$ and $1$, took the $9$ that he had just written together with $2$, took the new $7$ together with $3$, and so on up to the old $9$. That ended with $7$. A lady with a parasol advised him to press harder with the chalk.

So there were three games and no $0$. What does that prove? Nothing at all. For the first move there are $45$ couples to choose from, for the second $36$, and so on down to the last. Multiplied together, this makes $2{,}571{,}912{,}000$ different games. Whoever plays one in each minute, day and night, needs about $4{,}900$ years for them. A list of failures only says what did not work so far. To say "nobody can" one needs a reason that is true for all these games at once.

## What the chalk does not touch

Alice had noticed that the numbers on the board jumped about far too much to be watched. So she looked for something duller. After each move of Oliver's first game she added up the whole board.

![Figure 3. The sum of all numbers on the board, before the first move and after each of the nine moves of the first game.](figs/03-en.svg)

The sum falls, and sometimes it stays. But read the numbers under the picture once more: $55$, $37$, $23$, $13$, $7$. Each of them is odd, and so are all the rest. Is that an accident of this one game?

Alice laid seven beans on the table, and four beans below them. This was the couple $7$ and $4$. Each bean in the short row took a partner from the long row, and the couples left the table. Three beans were left, and three is just what one writes on the board.

![Figure 4. Seven beans and four beans. The four couples go away, and the three beans without a partner are the difference.](figs/04-en.svg)

So eight beans have gone, four couples. Let $a$ be the larger number of any two, and $b$ the smaller one. Before the move the two bring $a+b$ to the sum, and after it they bring $a-b$.

$$
(a+b)-(a-b)=2b
$$

What goes away is twice the smaller number, and that is always even. Look at the three kinds of couples that there are.

| The couple | Example | Together before | Written after | What goes away |
|---|---|---:|---:|---:|
| both even | $10$ and $4$ | $14$ | $6$ | $8$ |
| both odd | $9$ and $5$ | $14$ | $4$ | $10$ |
| one even, one odd | $8$ and $3$ | $11$ | $5$ | $6$ |

Whoever takes an even number away from an odd number has an odd number left. The board begins with $1+2+\dots+10=55$. After one move the sum is odd, therefore after two moves, therefore after three, and so on to the ninth. When one number is left, it is itself the sum. So it is odd, and $0$ is even.

That was it. No one has to play for four thousand nine hundred years to know that $0$ never comes.

::: {.verse}
**The Sponge**

| I wipe a seven and a four,
|     A three is all I write.
| The board held fifty-five before,
|     And eight have taken flight.
|
| They leave by twos, the whole way through,
|     Whatever I may wipe.
| The sum may fall by eight or two,
|     But never changes type.
|
| So odd it was, and odd it stays
|     Till nine such moves are done,
| And nought is even. All my ways
|     Lead to an odd last one.
:::

## The name of the thing

A thing that no allowed move changes is called an **invariant**. Here the invariant is not the sum, for the sum goes from $55$ down to $1$. It is the answer to the question "Is the sum even or odd?"

There is a good picture for what an invariant does. Call each board that can appear in a game a state, and draw an arrow for each move. For ten numbers the map would cover the walls of the hall, so here it is for the three numbers $1$, $2$, $3$.

![Figure 5. All games with the numbers 1, 2 and 3. Beside each board stands its sum. On this map each sum is even.](figs/05-en.svg)

This map begins with the sum $6$ and never leaves the even boards. Ours begins with $55$ and never leaves the odd ones. One may think of two halls with a wall between them and no door in the wall. To prove that the goal is out of reach one needs three checks. In which hall does the game begin? Does each kind of move stay in its hall? And does the goal lie in the other hall? Here the answers are: in the odd one; yes, for a move takes away $2b$; yes, for $0$ is even. One does not have to follow a single game to its end.

## What it does not say

Oliver now drew up a list of the possible last numbers, all the odd ones, and was rather pleased. Alice asked him how he knew that the $9$ could come. He did not know it. The sum says that $0$, $2$, $4$, $6$, $8$ and $10$ cannot come. About the others it is silent. That there is no reason against a thing is not yet a way to do it.

So somebody must show a way. Keep the $10$ and the $1$. The other eight numbers make four couples of neighbours, $2$ and $3$, $4$ and $5$, $6$ and $7$, $8$ and $9$. They leave four ones, these leave two zeros, and these leave one $0$. Now $10-1=9$, and $9-0=9$.

![Figure 6. A way to 9. Eight numbers use one another up, and 10 and 1 are left for the end.](figs/06-en.svg)

The same trick works for each odd number. Keep $1$ and the number one larger than the one that you want.

| You want | You keep | The couples that become $0$ in the end |
|---:|---|---|
| $1$ | $2$ and $1$ | $3,4$ and $5,6$ and $7,8$ and $9,10$ |
| $3$ | $4$ and $1$ | $2,3$ and $5,6$ and $7,8$ and $9,10$ |
| $5$ | $6$ and $1$ | $2,3$ and $4,5$ and $7,8$ and $9,10$ |
| $7$ | $8$ and $1$ | $2,3$ and $4,5$ and $6,7$ and $9,10$ |
| $9$ | $10$ and $1$ | $2,3$ and $4,5$ and $6,7$ and $8,9$ |

A number larger than $10$ cannot come, because a difference is never larger than the larger of its two numbers. Now the answer is complete. The last number can be $1$, $3$, $5$, $7$ or $9$, and nothing else.

![Figure 7. The last numbers that one could imagine. The sum forbids the lower row, and the table shows a way to each number in the upper row.](figs/07-en.svg)

These are two separate pieces of work, and each time you read "find all", you need both.

And with the numbers from $1$ to $8$? Their sum is $36$, which is even, so the invariant has nothing against $0$. Here too one has to show a way, and Oliver's tidy game does it: $1,1,1,1$, then $0,0$, then $0$.

How does one notice that a problem wants an invariant? There are a few kinds of move, one may use them in any order, and the question is whether a certain state can *ever* come. The games are far too many to try, even if each of them is over after nine moves. Then do not follow the moves. Add something up, count something, and look for what each kind of move leaves as it was.

## The road so far

Alice pinned a note on the wall beside the other wrong tries. It had two lines: *The sum begins odd, and each move takes an even number away. So the last number is never 0.* The man with the cups read it twice, and then he lifted the cup himself. There was no key under it. "It has been in the cupboard door since this morning," he said. "I only wanted to see if anyone would bring me a reason."

![Figure 8. From three failed games to a reason, and on to the whole answer.](figs/08-en.svg)

::: {.verse}
**A Note for the Wall**

| A thousand tries that all fell flat
|     Are still a thousand tries.
| One thing that no move changes, that
|     Is where the reason lies.
|
| You had it when you left the door,
|     You have it all the way.
| The goal has not. So search no more,
|     However long you stay.
:::

While they ate the biscuits, he took six more cups from the shelf. He put all seven on the table in a row, upside down, and held up both hands. Two hands, two cups, no more and no less, and as many moves as you like. Can all seven stand upright in the end?

## The mathematical secret

> **If the starting state has a property and no allowed move can destroy it, every state that one can reach has it too. So a state without this property can never be reached.**

On the board the property is "the sum is odd". In signs, with $a\ge b$ for the two numbers that one wipes out:

$$
S_{\text{new}}=S-(a+b)+(a-b)=S-2b
$$

One reads this so: the new sum is the old sum, without the two old numbers, with the new one, and that is the old sum minus twice the smaller number. So $S_{\text{new}}$ and $S$ are both even or both odd.

The sentence in the box works in one direction only. If a state has the property, one may still be unable to reach it. For $1$, $3$, $5$, $7$ and $9$ we had to find a way for each.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Invariant | Two halls, and no door between them | It shows that a state can never be reached |
| The three checks | In which hall does it begin? Does each kind of move stay there? Is the goal in the other one? | They replace all the games together |
| Even and odd for a sum | Beans that leave in couples | For moves that change a sum by an even number |
| A way | Keep $10$ and $1$, and let the rest use itself up | It shows that a state can be reached |

## Think about it

1. The numbers from $1$ to $11$ stand on the board. Can the last number be $0$? Give a reason or a way.
2. On another board stand three numbers, $2$, $5$ and $9$. Oliver says that the sum is even, so the last number can be any even number up to $9$. Which ones come?
3. Alice changes the rule. Now one writes the *sum* of the two numbers, not the difference. What is the last number if one begins with $1$ to $10$? What is the invariant?

::: {.answers}
**Answers.**

1. Yes. The sum is $66$, so nothing forbids it, and here is a way: $3-2=1$, and this $1$ and the $1$ on the board give $0$. The eight numbers from $4$ to $11$ make four couples of neighbours, and they become $0$ as before. At last $0-0=0$.
2. Only $2$ and $6$. There are three games: $5-2=3$ and $9-3=6$; $9-2=7$ and $7-5=2$; $9-5=4$ and $4-2=2$. The sum allows $0$, $4$ and $8$ too, but no game leads there.
3. Always $55$. Now the whole sum is an invariant, not only its being odd. Each move takes away $a$ and $b$ and puts $a+b$ back.
:::

## History notes

**Who found the word?** James Joseph Sylvester did, in 1851. In a paper in the Philosophical Magazine he wrote of two expressions that one can build from the coefficients of a polynomial. He proposed "henceforth to call them" *Invariants*. His moves had nothing to do with sponges: one puts new letters in place of the old ones, and the polynomial looks quite different afterwards. But the idea is the same one as on our blackboard. Everything is rewritten, and one looks for what comes out as it went in.

*Source: Earliest Known Uses of Some of the Words of Mathematics, letter I, entry "Invariant", mathshistory.st-andrews.ac.uk.*
