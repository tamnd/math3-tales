---
title: How Often Did You Clink?
form: 2
quote: "I came, I clinked, I was counted."
by: "Guest number seven, on the way home"
---

The Contest Arcade stands on wooden legs in the sea. It is one long wooden street with a glass roof, and it has six halls on the left and six on the right. At the far end, where the planks stop, there is a round room with a single table. A barrel organ plays, somebody is frying something, and coloured light lies on the wet floor. At high tide the sea knocks from below. Over the door hang twelve lamps in a row, and one of them is dark.

![Figure 1. The arcade from above. The land is on the left, and the sea is everywhere else.](figs/01-en.svg)

Behind the door is the ticket hall. Tickets cost nothing, and the ticket seller, who is proud of his trade, counts the change into your hand all the same. Alice, Oliver and Professor Abel took theirs and stood before a wall. From the floor to the roof it was full of cards, and on each card was a puzzle. A long thin man in a red coat was walking up and down in front of it. He held his hat with one finger, because it was made for a larger head. This was Talbrisk, the host. "Every card is free, every wrong answer is welcome, and nobody has to hurry!" he shouted. He shouts everything three times, and this book prints it once.

The ticket seller had written the card beside his window himself. Alice took it down.

*My wife and I had four couples to supper. Before the soup there was a great clinking of glasses. Nobody clinked with their own partner, and no two people clinked with each other twice. After the soup I asked each of the nine others: "How often did you clink?" I got nine different numbers. How often did my wife clink?*

Two people are needed for a clink, and it counts once for each of them.

![Figure 2. Five couples at the table. The question mark is the wife of the ticket seller.](figs/02-en.svg)

Here you can put the book away for a while. Take ten coins, lay them down in five pairs, and call one pair the ticket seller and his wife. A pencil line between two coins is a clink. Can you draw a supper with nine different numbers?

## Too little on a card

The card says that there were four couples, and that nine different numbers were given. Which nine, it does not say. In the arcade people like to help, so a small crowd stood round Alice at once and shouted advice. Nobody can know this, shouted one. Eight, shouted another, because a hostess clinks with everybody. Four, shouted a man with a bag of chips, because four is in the middle of everything.

Oliver did not shout. He would go through all the suppers that there can be, one after the other. Each of ten people can make a pair with nine others. This counts each pair twice, so there are $10\cdot9:2=45$ pairs. The five couples do not clink, and $40$ pairs are left. A pair has clinked or it has not. So each new pair doubles the number of suppers, and forty pairs give $2^{40}$, more than a thousand billion. If he looked at one supper in each second, he would be ready in about $35\,000$ years. He had drawn eleven when the man with the chips had finished his chips.

In the arcade a wrong try does not go into the basket. It is pinned to the wall, with a note that says where it broke. So Oliver's eleven suppers were hung up, and his note said: "Nothing is wrong here, except that I shall not live so long." Beside it hung the eight and the four. Under both stood the same question: "Why should she have this number?"

## Three lines before any sum

Alice had not calculated anything yet. She had asked the ticket seller for a used envelope, and on its back she wrote three lines. For each line she read the whole card again.

| | What Alice wrote |
|---|---|
| Given | Ten people in five couples. No clink inside a couple, and no pair clinks twice. Nine people were asked, and their numbers are all different |
| Asked | The number of one of the nine, the wife |
| Possible numbers | At least 0. At most 8, because you leave out yourself and your partner, and that is two of the ten |

She looked at the third line for a while. From $0$ to $8$ there are nine numbers. Nine people gave nine different numbers. So nobody can have left a number out: each number from $0$ to $8$ was said, and each of them by exactly one person.

A minute ago nobody knew any of the nine numbers. Now Alice knew them all, and nobody had added a word to the card. They had been there all the time, in the words "different" and "their own partner". The small word "others" matters too. If the ticket seller were one of those who were asked, there would be ten people for nine possible numbers, and two of them would have to agree.

What you have is called **the given**, and what you want is called **the unknown**. Between the two Alice had put a third line, *which answers are possible at all?* On this card it did the work.

## Two people who must leave together

Look at the two ends of the list. Somebody said $8$. This person clinked with everybody except their own partner, so each of these eight people has at least one clink. But somebody said $0$. Only one person can be without a clink, and that is the partner of the $8$.

![Figure 3. The person with 8 reaches everybody but one. So only the partner can have 0.](figs/03-en.svg)

::: {.verse}
**All but One**

| He clinked with all he could that night,
|     With all of them but one.
| She held her glass up to the light
|     And clinked, all told, with none.
|
| Whom did he miss? The rules say who:
|     The one he brought along.
| Were she another, he'd miss two,
|     And that makes seven. Wrong!
:::

Can one of these two be the wife? Then the other one would be her husband. But he asked the question and gave no number, and both the $8$ and the $0$ are among the numbers that he was given. So these two are guests, and a couple.

Now Alice sent them home, in her head and with all their clinks. What does that change for the others? Each of them had clinked with the $8$ exactly once, and with the $0$ never. So each other number falls by one. Those who said $1$ to $7$ now have $0$ to $6$. There are three guest couples left, nobody has clinked with their own partner, and the seven people who were asked have seven different numbers.

She laid the envelope beside the card and compared them line by line. It was the same puzzle again, with one couple less.

So she could do it again with the same reasons. Eight people are in the house now, so nobody can have more than $6$. The one who has $6$ said $7$ at the start, and the one who has $0$ said $1$. These two are a couple, and they go home. Then the next two go, and the next.

| Who goes home (first numbers) | New numbers of those who were asked and are still there | What the wife has lost so far |
|---|---|---:|
| Nobody yet | 0, 1, 2, 3, 4, 5, 6, 7, 8 | 0 |
| 8 and 0 | 0, 1, 2, 3, 4, 5, 6 | 1 |
| 7 and 1 | 0, 1, 2, 3, 4 | 2 |
| 6 and 2 | 0, 1, 2 | 3 |
| 5 and 3 | 0 | 4 |

![Figure 4. Four couples leave, one after the other. Each time everybody who stays loses one clink.](figs/04-en.svg)

In the last row the ticket seller and his wife are in the room without guests. She may not clink with him, so her number is $0$. Four times somebody took one clink of hers along. She had $4$.

"Four," said a voice behind the ticket window. The wife of the ticket seller had been sitting there all the time with her knitting, two steps from the crowd. Nobody had thought of asking her.

## Was there such a supper?

After an answer Alice always looks back once. She has shown that the wife has $4$ *if* there was such a supper. But can there be one? You can write anything on a card.

She called each person by the number. The ticket seller also loses one clink with each couple and has none at the end, so he has $4$ as well. Then she let two people clink if they are not a couple and their numbers add up to at least $9$. The $5$, for example, clinks with $6$, $7$, $8$ and with both fours, and that makes five clinks.

![Figure 5. A supper that fits the card. A dashed line goes round each couple. At each person you can count as many lines as the number says.](figs/05-en.svg)

And what if there are more guests or fewer? With one guest couple less, one couple less goes home.

| Guest couples | Possible numbers | The wife has |
|---:|---|---:|
| 1 | 0, 1, 2 | 1 |
| 2 | 0 to 4 | 2 |
| 3 | 0 to 6 | 3 |
| 4 | 0 to 8 | 4 |

It is indeed always the number in the middle, and the man with the chips was given a new bag. His note stayed on the wall. He had the right number, and he still could not say why she should have it.

## A card that is really too short

Some cards seem to say too little. With such a card, leave the sums for later. Write down which answers are possible, and look whether the words of the card fill this list up.

Sometimes they do not. Suppose there are two guest couples, and the five others say $1$, $2$, $2$, $3$ and $4$. Four is the largest possible number, so somebody clinked with everybody but their own partner. But nobody said $0$, and two people said the same. The list has a hole at the $0$. You cannot tell who the partner of the $4$ is, and so the first step cannot be made.

![Figure 6. Two suppers with the same five answers 1, 2, 2, 3, 4. A dashed line goes round each couple. On the left the wife has 1, on the right she has 3.](figs/06-en.svg)

Here the ticket seller could think as long as he likes. Both suppers give him the same five answers, and his wife has $1$ at one of them and $3$ at the other. What the card does not settle, no cleverness can settle, and the right answer is: this cannot be known from here.

## The road so far

![Figure 7. From a card that seemed too short to an answer that you can check.](figs/07-en.svg)

The ticket seller kept the envelope and wrote on the front of it:

::: {.verse}
**How the House Grew Quiet**

| When Eight and Nought had said goodbye,
|     Each guest had one clink less.
| Then Seven went, and One close by,
|     And Six, in evening dress,
|
| With Two; then Five, with Three in tow.
|     Four couples out the door,
| Each took one clink of hers to go,
|     And none was left. So: four.
:::

On this card the puzzle had become small by itself, because people went home. The next card was about a wooden hoop with pegs in it, and it had a large number in it that did not think of going anywhere. May you simply make such a number small yourself?

## The mathematical secret

> **Before the first sum:** write down what is given, what is asked (the unknown), and which answers are possible at all.
>
> **The supper:** a host and a hostess have $n$ guest couples, and $n$ is at least $1$. Nobody clinks with their own partner, and no two people clink twice. If the $2n+1$ people other than the host give $2n+1$ different numbers, then these are the numbers $0,1,\dots,2n$, and the hostess has $n$.
>
> **Why:** the people with $2n$ and with $0$ are a guest couple. Without them each other number is smaller by $1$, and the same supper with $n-1$ couples is left. After $n$ steps the hostess has $0$.

Read $2n+1$ as "two for each guest couple, and the hostess". The dots stand for all whole numbers in between. This tale also shows the four parts that a piece of work on a problem has: *understand* the card (the three lines on the envelope), *make a plan* (begin with the $8$ and the $0$), *carry it out* (four couples go home), and *look back* (was there such a supper?). If you are stuck in the third part, go back to the first and read the card again. Often there is a word in it that you have not used.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Given, asked, possible | Three lines on an envelope | See what the card contains before you calculate |
| A full list | Nine people, nine numbers | "Different" can mean "each one exactly once" |
| The two ends | 8 and 0 leave together | Begin where there is least choice |
| The same puzzle, smaller | One couple less in the house | Repeat a step instead of finding a new one |
| Looking back | The supper with 20 lines | Make sure that the thing exists, and ask what else the reason gives |
| A hole in the list | Two suppers, the same answers | Notice when a card cannot be solved |

## Think about it

1. At another supper there are three guest couples, and the host gets seven different numbers from the seven others. How often did his wife clink? Which numbers belong to couples?
2. Add up the nine numbers of the nine people. Each clink was counted by two people, so what does this sum say about the number of the ticket seller, even if you know nothing else?
3. Oliver changes the card: "I got nine numbers, and eight of them were different." Does Alice's third line still fill up?

::: {.answers}
**Answers.** 1. She has $3$. The couples are $6$ and $0$, $5$ and $1$, $4$ and $2$. 2. The sum is $36$. With the number of the ticket seller it must be twice the number of clinks, so his number is even. It is $4$, which makes $40$, and that fits the $20$ clinks in the picture. 3. No. One number occurs twice, so one number from $0$ to $8$ is missing. If it is the $0$ or the $8$, not even the first couple can be found. Or let the $5$ be missing and the $4$ come twice. Then three couples go home as before. One guest couple and the wife are left with the numbers $0$, $1$ and $1$, and she can have the $0$ or a $1$. So she clinked three times or four times, and the card does not say which.
:::

## History notes

**Four publishers to ask.** George Pólya had a draft of his book "How to Solve It" in German before he went to the United States. He had to try four publishers until he found one for the English version, and it came out in 1945 at Princeton University Press. More than a million copies were sold, and it was translated into 17 languages. In the preface Pólya remembers himself as a student in lectures. One question disturbed him again and again: "Yes, the solution seems to work, it appears to be correct; but how is it possible to invent such a solution?" The chapter that you have just begun is about the same question.

*Source: [MacTutor, George Pólya](https://mathshistory.st-andrews.ac.uk/Biographies/Polya/) and [the preface of the book](https://mathshistory.st-andrews.ac.uk/Extras/Polya_How_to_solve_it/).*

**Half an hour for questions.** At the International Mathematical Olympiad each of the two papers has three problems, and there are four and a half hours for it. In the first half hour each contestant may send a written question to the jury, and the jury decides what it answers. After that the card has to speak for itself. So at this contest too, the time for reading is at the beginning.

*Source: [International Mathematical Olympiad, General Regulations](https://www.imo-official.org/documents/RegulationsIMO.pdf), 6.8 and the article about the contest.*
