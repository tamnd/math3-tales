---
title: Count to Fifty
form: 2
quote: "I was at forty-nine once. It is lonely there."
by: "Somebody who lost"
---

Alice said four, and with that she had lost, but she found it out only ten minutes later. On the other side of the little table sat Talbrisk, who had just put his large hat under his chair so that it could not listen. The card between them had the rules.

*Two people count up together. They begin at 0 and take turns. In each turn one adds a whole number to the last one, at least 1 and at most 6, and says the result. Nobody may leave out a turn. Who says 50 wins. The guest begins.*

Talbrisk said eight. Alice said fourteen, and he said fifteen. So it went on, and at the end she was at forty-nine, from where there was only one thing left to say, and it was his turn to say it. "Fifty!" he shouted, and by the third time the people at the door had turned round.

![Figure 1. The table, two chairs, and the numbers from 0 to 50. In the first turn Alice may say 1, 2, 3, 4, 5 or 6.](figs/01-en.svg)

Find somebody at home and play it a few times. One needs nothing for it, not even a table. Can the guest make sure of winning, or the host? And what must one say at the beginning?

## From the front

Oliver wanted to know it exactly. Alice has six things to say in her first turn. To each of them there are six answers, which makes $6\cdot6=36$ beginnings of a game. After three turns there are $216$. He drew them as a tree on the back of a poster, with a fine pencil, and after three turns the poster was full. Such a game has at least nine turns, because eight steps of six only go to forty-eight. After ten turns one would be at

$$6^{10}=60\,466\,176$$

ways. And the worst of it was that the tree did not help. At no branch could he say whether it was good or bad, because everything is open at the beginning.

![Figure 2. Oliver's tree after three turns: 6, then 36, then 216 ends. The first number that Alice says stands beside the first branches.](figs/02-en.svg)

He pinned the poster up. "The branches are right," said the note, "but I cannot see from any of them where it ends."

## From the other end

Alice read this note twice. If one cannot see the end from here, one can go and stand there.

So think of the last turns. Who says $50$ has won. When can I say it? If the other person has just said $44$, $45$, $46$, $47$, $48$ or $49$, because then at most six are missing. And when must the other person say one of these numbers, and has no other choice? If I said $43$. From $43$ one reaches $44$ to $49$ and nothing else.

![Figure 3. From 43 each step ends between 44 and 49, and from each of these numbers one can say 50.](figs/03-en.svg)

So whoever says $43$ can be sure of the $50$. Now forget the fifty for a moment. The two are playing "count to forty-three", and this is the same game with a smaller number. For the same reason one wants to say $36$ before it, and $29$ before that. Each time one goes back by seven:

$$50,\ 43,\ 36,\ 29,\ 22,\ 15,\ 8,\ 1 .$$

After the $1$ there is no more room to go back. And $1$ is a number that one can say in the first turn!

![Figure 4. The eight numbers that one wants to say, from the end to the beginning.](figs/04-en.svg)

::: {.verse}
**Down the Stairs First**

| The top is where the stair is plain,
|     So there we set our feet.
| We go down seven, and again
|     Down seven, till we meet
|
| A step so low that it is One,
|     The first that we can say.
| And where the walking down is done
|     We count the other way.
:::

Looking from the end has found the plan, and now it can be said from the front. Alice says $1$. If Talbrisk adds $a$, she adds $7-a$. This is always allowed, because for $a$ from $1$ to $6$ the number $7-a$ also lies between $1$ and $6$. Together the two have gone forward by seven, and so she says $8$, $15$, $22$, $29$, $36$, $43$ and $50$, whatever he does.

Such a plan, which has an answer to every move of the other person, is called a **winning strategy**. Here we even have it as a recipe. And the other half belongs to it too: if the guest begins with a number from $2$ to $6$, the host can say $8$, and then all these numbers belong to *him*. Only the $1$ wins.

They played again.

| Turn | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Alice says | 1 | 8 | 15 | 22 | 29 | 36 | 43 | 50 |
| Talbrisk says | 4 | 13 | 21 | 24 | 30 | 40 | 48 | |

At $30$ he looked at the ceiling for a long time. At $48$ he laughed, and when Alice had said fifty he shouted it for her, three times. In all these years he had let the guest begin, and it had been the better place each time. But hardly anybody had sat down in it properly.

## Lamps that sit side by side

Over the next window hung five small lamps in a row. Each of them can be on or off, and a card asked: *In how many of all light patterns of five lamps are there two lit ones side by side, at least at one place?*

Each lamp doubles the number of patterns, so there are $2^5=32$. Oliver went to work at once. Two lit ones side by side can be at the places one and two, or two and three, or three and four, or four and five. If the two are fixed, three lamps are free, and that makes $8$ patterns each time. So $8+8+8+8=32$.

But these are all the patterns that there are, and among them is the one with five dark lamps! He had counted some of them more than once. The pattern with five lit lamps had come to him four times. One can repair this, but it needs patience and much paper.

![Figure 5. Each bow joins two lit lamps side by side. The pattern with five lit lamps has four bows and was counted four times.](figs/05-en.svg)

Alice did with this card what she had done with the other one, and looked at it from the far side. She counted the patterns that are *not* wanted, those in which no two lit lamps are side by side. Such a quiet pattern ends in one of two ways. Either the last lamp is dark, and before it stands any quiet pattern that is shorter by one. Or the last lamp is lit. Then the lamp before it must be dark, and before these two stands any quiet pattern that is shorter by two.

So for each length one adds the two numbers before it. With one lamp both patterns are quiet, with two lamps three of the four:

| Lamps | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Quiet patterns | 2 | 3 | 5 | 8 | 13 |

![Figure 6. The thirteen quiet patterns of five lamps. In the eight on the left the last lamp is dark, in the five on the right it is lit.](figs/06-en.svg)

Thirteen are quiet, and so $32-13=19$ have two lit lamps side by side. What is left over when one takes the wanted things out of everything is called the **complement**. Sometimes it is easier to count than the thing itself, above all when the question says "at least one". Its opposite is then a simple "none".

::: {.verse}
**The Quiet Ones**

| Too many lamps were holding hands,
|     And some held two, not one.
| So count the ones where each light stands
|     With neighbours that have none.
|
| From thirty-two we took thirteen,
|     The lonely ones, away.
| In all the others can be seen
|     Two friends. Nineteen are they.
:::

## Four ways to change a card

Alice has turned two cards round, and each time the new question was easier than the old one. There are more changes of this kind, and we have met two of them without giving them a name.

| The change | What it looks like | An example |
|---|---|---|
| Begin at the end | Ask what came just before the goal | $50$, then $43$, then $36$ |
| Count the opposite | All, minus those that one does not want | $32-13=19$ |
| Say it in another language | The same thing under a name that one knows | Why can one divide $10\cdot9\cdot8\cdot7$ by $24$ without a remainder? Because the result counts something: the choices of four pegs out of ten, as in Section 1.2 |
| Add or drop a condition | See what a sentence on the card is good for | Three strings through one point are allowed: then six pegs can give $30$ parts and not $31$ |

One recognises such a card when one is at the wrong side of it. At the beginning everything is open, and at the end only little is possible. Or the wanted things overlap in many ways, and the unwanted ones are easy to describe.

It does not always work. Suppose the two count up, and who spoke last when the bell rings has won. Nobody knows when it rings. Then there is no last number, no number just before it, and no end where one could go and stand. And counting the opposite is a loss when the opposite is just as tangled.

## The road so far

![Figure 7. Twice from the other side.](figs/07-en.svg)

Behind the last window a noise could be heard, as if somebody were rolling a barrel over the planks. It was a book. It stood on its edge and was a metre thick, and behind it came the postman with the second volume. "There will be more," he said. A shelf of two metres was ready for them. But of a row of books that goes on and on one cannot even see the end. What does one do with a problem that has no other side?

## The mathematical secret

> **Change the problem:** if a question resists, turn it into another one whose answer leads back to the first.
>
> **Backwards:** two people begin at $0$ and in turn add a whole number from $1$ to $k$. Who says $N$ wins. One wants to say $N$, $N-(k+1)$, $N-2(k+1)$ and so on, and one answers a step $a$ with $k+1-a$. If one of these numbers lies between $1$ and $k$, the person who begins says it and wins. If $0$ is among them, the other person wins.
>
> **The complement:** the number of wanted things is the number of all things minus the number of unwanted things.
>
> **The lamps:** if $q(n)$ patterns of $n$ lamps have no two lit ones side by side, then $q(1)=2$, $q(2)=3$ and $q(n)=q(n-1)+q(n-2)$ for $n\ge3$. So $2^n-q(n)$ patterns have two lit ones side by side.

In the game to fifty $N=50$ and $k=6$, so the steps are $k+1=7$. Read $q(n-1)+q(n-2)$ as "last lamp dark, or last lamp lit and the one before it dark". The numbers $2,3,5,8,13$ belong to the **Fibonacci numbers**, in which each one is the sum of the two before it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Work backwards | One stands on 50 and looks down to 43 | When the end is simpler than the beginning |
| The answer $7-a$ | Two steps that always make seven | Turn the numbers into a plan that answers everything |
| The complement | Thirteen quiet patterns | When "at least one" can happen in many ways |
| Counted twice | All five lamps lit, found four times | Notice that a sum is too large |
| Another language | A fraction that counts pegs | Use something that one knows already |
| No last number | The bell that rings when it likes | Notice when the way from the end is closed |

## Think about it

1. In the first game Alice said fourteen. Suppose Talbrisk had not been careful and had said nineteen. What should she say then?
2. The two count to $49$ with the same rules. Who can make sure of winning now, and how?
3. Six lamps hang in a row. In how many patterns are two lit ones side by side?

::: {.answers}
**Answers.** 1. From $19$ one can say $20$ to $25$, and $22$ is among them. So she says $22$ and has the good numbers from then on. A mistake of the other person opens the way at any time. 2. The good numbers are now $49, 42, 35, 28, 21, 14, 7$ and $0$. The $0$ has been said already when the game begins, so the person who begins is in the worse place. The other one always answers $a$ with $7-a$. 3. There are $8+13=21$ quiet patterns among $2^6=64$, so there are $64-21=43$.
:::

## History notes

**A game from 1612.** The game of counting up is old. Claude Gaspard Bachet had it in his book of number puzzles, which first appeared in 1612. W. W. Rouse Ball tells it, as an example, with steps of up to six and with fifty as the goal, and that is the game of our tale. He names the key numbers $43$, $36$, $29$, $22$, $15$, $8$ and $1$, and says that the person who begins ought to win. So for more than four hundred years one has been able to read what to say, and the game is still played.

*Source: [W. W. Rouse Ball, Mathematical Recreations and Essays](https://www.gutenberg.org/ebooks/26839) and [MacTutor, Claude Gaspard Bachet](https://mathshistory.st-andrews.ac.uk/Biographies/Bachet/).*

**Rabbits behind a wall.** In his book "Liber abaci" of 1202 Leonardo of Pisa, whom we call Fibonacci, puts a pair of rabbits into a place with a wall around it. Each month each pair gets a new pair, and a new pair has its own young from the second month on. How many pairs are there after a year? If one adds them up month by month, there are $2$, $3$, $5$, $8$ and then $13$ pairs after five months. These are the numbers of our quiet lamps.

*Source: [MacTutor, Fibonacci](https://mathshistory.st-andrews.ac.uk/Biographies/Fibonacci/); the sums for five months are our own.*
