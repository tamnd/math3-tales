---
title: In or Out, for Each Nail
form: 2
quote: "A handful is what fits into the hand. What the hand then does with it is not my business."
by: "Brennisk, about her box of nails"
---

Brennisk, the bridge master, had ten best nails. Each of them had a name, but she would not say it in front of the others. There was a long one and a bent one, one of copper, one with a square head, and one that had been in the water for a year and did not like to be asked about it. No two were alike. They lay side by side in a flat box, and under each of them Alice had written a number, from $1$ to $10$.

It was the afternoon of the Day of the Two Counts, and the form of the town hall had one more line: "Handfuls of nails: how many are possible?" Until Brennisk forgot the number of the lock, the carpenters used to take nails out of this box, one or three or six at a time, and bring them back in the evening. Somebody in the town hall wished to know how many different handfuls there could be.

"Ten times ten," said Oliver. "A hundred." He took nail $4$, put it back, and took nail $9$. That can be done in a hundred ways. But the carpenters take out one nail, or three, or six, and they do not put any of them back in between.

![Figure 1. The box with the ten nails. No two of them are alike.](figs/01-en.svg)

## What is a handful?

A handful is some of the nails, whichever you like. It does not matter which nail you took first, because in the hand they lie in a heap. All ten nails together are a handful, for a large hand. And if you take none, that is one possible handful too, the empty one. The form did not say that anybody had to be greedy.

Alice did not begin with ten nails. She began with three, and put out every handful she could think of. The empty one. Three with one nail, three with two nails, and the full one with all three. That is $1+3+3+1=8$.

![Figure 2. The eight handfuls of three nails. The first one is empty.](figs/02-en.svg)

With three nails one can still see that none is missing. With ten nails nobody sees that. Something was needed that a list by sizes does not give: a reason for the $8$.

## Ask each nail

So Alice turned the question round and asked each nail: are you in, or are you out? Under the nail she wrote $1$ for "in" and $0$ for "out". When she had asked all ten, a row of ten digits lay on the bench.

![Figure 3. The handful with the nails 2, 5, 6 and 9, and its word.](figs/03-en.svg)

Such a row, in which the order counts, is called a **word**, although one cannot say it aloud with any dignity. Each handful gives one word, and each word of ten digits $0$ and $1$ gives one handful back: take the nails that have a $1$. This is a pairing with nothing left over, as with the lamps this morning. So there are as many handfuls as words.

And words can be counted with the product rule. The first digit has $2$ choices, the second has $2$, whatever the first one was, and so on:

$$\underbrace{2\cdot2\cdot2\cdots2}_{\text{ten times}}=2^{10}=1024$$

For three nails it is $2\cdot2\cdot2=8$, and that is the reason which was missing.

There is another way to see it. Suppose you know all the handfuls of some nails, and a new nail comes into the box. Each old handful can stay as it is, or it can take the new nail along. So one new nail makes two handfuls out of each old one.

| Nails in the box | 0 | 1 | 2 | 3 | 4 | 5 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Handfuls | 1 | 2 | 4 | 8 | 16 | 32 | 1024 |

![Figure 4. Above, the four handfuls of two nails. Below, the same four, and each has taken nail 3 along.](figs/04-en.svg)

An empty box has one handful, the empty one. That is why the row begins with $1$.

## The nail that was in

Oliver did not believe in $1024$. He believed in things that lie on a bench. So he put out the handfuls one after the other, as they came to his mind, wrote each on a list, and swept it together again. He was quick, ten seconds for each. The forty-first seemed familiar to him. He looked through the list, and it was the ninth.

Then he put the nails back into the box to begin again, and there were nine. He looked below the bench and behind the chest, and emptied a bucket that had been empty before. In the end he sat down on the bench to think. He got up again at once. He had sat on it.

::: {.verse}
**The Nail That Was In**

| He counted nine and looked for ten,
|     He looked below, he looked behind.
| He sat down on the bench, and then
|     The tenth was not so hard to find.
|
| "And is it in, or is it out?"
|     "It's in!" he cried, and up he flew.
| So write a one. There is no doubt.
|     And when it's out, a nought will do.
:::

A bridge master pulls out many nails in her life. Brennisk pulled out this one too, knocked on it, and said that it had suffered no damage. Oliver did the next part standing.

"How long would it have taken me?" he asked. Alice worked it out: $1024$ handfuls at ten seconds each are $10\,240$ seconds. That is $2$ hours, $50$ minutes and $40$ seconds, if no handful comes twice. But with thirty nails there are

$$2^{30}=1\,073\,741\,824$$

handfuls, and Oliver would be busy for about $340$ years, day and night. Twenty more nails turn one afternoon into more than three lives of a hundred years.

## A list that forgets nothing

The words help with the list too. Oliver's list had gone wrong because it had no order. With words there is an order that needs no memory, the one of a counter on a machine. Such a counter goes up by one at each step. After $0199$ comes $0200$: each $9$ at the end goes back to $0$, and the digit before them goes up. Our counter has only the digits $0$ and $1$. So it is the $1$ that goes back to $0$, and the digit before goes up:

$$0001\to0010\to0011\to0100$$

![Figure 5. All words for four nails, from 0000 to 1111. Each column is a handful, and an orange box means "in".](figs/05-en.svg)

No word comes twice, because the counter only goes up. None is left out, because it goes up by one each time and cannot jump over a word on its way from $0000$ to $1111$. For four nails it shows $16$ words.

Now a wish came from the carpenters. "The long nail always goes with us," they had said, "and the bent one stays here." The long one is number $1$ and the bent one is number $2$. How many handfuls are left? One need not strike out anything. Two of the ten questions have been answered already. Only eight are still open:

$$2^8=256$$

![Figure 6. Nail 1 is in and nail 2 is out. Eight questions are open.](figs/06-en.svg)

## Three tins

At last Brennisk put three tins on the bench, a red one, a blue one and a white one. All ten nails were to go into the tins, so that they would not lie about any more. A tin may stay empty, and one tin may have them all. "In how many ways can one do that?" asked Alice.

There were a three and a ten again. Oliver said $10^3=1000$, because there are three tins and each of them looks at ten nails. Professor Abel said $3^{10}=59\,049$, because there are ten nails and each of them looks at three tins. Which is right? Test it with one nail. A single nail can go into the red, the blue or the white tin, so there are $3$ ways. The first formula says $1^3=1$ and the second says $3^1=3$. The second one is right.

![Figure 7. Ten nails and three tins. Each nail chooses one tin.](figs/07-en.svg)

The reason is again a question for each nail, now with three answers: "Which tin?" Each nail must give just one answer, and it gives it without asking the other nails. Tins cannot be asked "Which nail?", because a tin can have two nails or none. So look for the one who must answer, and then write the answers $3\cdot3\cdots3$, one factor for each nail. The $1000$ was a right answer too, but to another question. It belongs to the lock that had lain on this bench an hour ago: three wheels, each of which chooses one of ten digits.

| Who must answer | Possible answers | Number of ways |
|---|---|---:|
| 10 nails | In, out | $2^{10}=1024$ |
| 10 nails | Red, blue, white tin | $3^{10}=59\,049$ |
| 3 wheels | The digits 0 to 9 | $10^3=1000$ |

A rule that gives each nail exactly one tin is called a **function** from the nails to the tins. And a handful is a function too, from the nails to the two answers "in" and "out".

## The road so far

![Figure 8. Find out who must answer, count the answers, and multiply.](figs/08-en.svg)

Oliver wrote $1024$ into the form, still standing. On the lid of the box Alice wrote with the last of the chalk:

::: {.verse}
**One Question for Each Nail**

| Each nail is in, or it is out,
| And that is all it talks about.
| One nail, two ways. One more, and then
| The ways are doubled. So with ten:
| A thousand ways and twenty-four,
| And not one less, and not one more.
| And if there are three tins to fill,
| Then each nail chooses, as it will.
:::

There was a knock, and this time it was not the rain. Two clerks from the town hall stood at the door, and each of them held one end of the same sheet of paper. They had counted the marks in one and the same table. One of them had $11$. The other had $10$. They had not spoken to each other since the market square. Can both be right? And if not, can one find the mistake without counting everything again?

## The mathematical secret

> **Definition.** A **word** of length $k$ over a set $A$ is a row of $k$ elements of $A$. The order counts, and an element may come more than once. If $|A|=n$, there are $n^k$ words of length $k$.
>
> **Definition.** A set $S$ is a **subset** of $A$, written $S\subseteq A$, if each element of $S$ is in $A$. The empty set and $A$ itself are subsets of $A$.
>
> **Number of subsets.** A set with $n$ elements has $2^n$ subsets.
>
> **Number of functions.** A function from $A$ to $B$ gives each element of $A$ exactly one element of $B$. If $|A|=k$ and $|B|=n$, both at least $1$, there are $n^k$ functions from $A$ to $B$.

How to read the signs: $n^k$ is $n\cdot n\cdots n$ with $k$ factors, one for each element that must answer. $\subseteq$ is read "is a subset of". In everyday life a word has a meaning. Here it is only a row of signs, so $0110$ is a word, and $0110$ and $1100$ are different words. The first rule is the product rule with $k$ steps of $n$ choices each. The other two follow from it by pairing. Number the elements of $A$ from $1$ to $k$ and write their answers in this order: each function becomes one word and each word comes from one function. For subsets the answers are $0$ and $1$. We say "both at least $1$" because a product without any factor needs a rule of its own, and the rule is $n^0=1$. The empty set has the one subset $\varnothing$, and this agrees with $2^0=1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Subset | A handful, even an empty one | Choose without an order |
| Word of 0 and 1 | The digits under the nails | Turn a handful into steps |
| $2^n$ | One more nail doubles the handfuls | Count all subsets |
| Counter | The columns from 0000 to 1111 | Make a list that forgets nothing |
| $n^k$ | Each nail chooses a tin | See who must answer |

## Think about it

1. How many of the $1024$ handfuls have at least two nails?
2. In how many ways can three nails go into four tins? And four nails into three tins?
3. A code uses short and long signals, and a letter is a word of $1$ to $4$ signals. Is that enough for the $26$ letters of the English alphabet? Would $3$ signals at most be enough?

::: {.answers}
**Answers.** 1. Take away the empty handful and the ten with one nail: $1024-1-10=1013$. 2. Three nails, each with four answers: $4^3=64$. Four nails, each with three answers: $3^4=81$. 3. The words have length $1$, $2$, $3$ or $4$, and no word has two lengths, so we add: $2+4+8+16=30$. That is enough. With at most three signals there are only $2+4+8=14$ words.
:::

## History notes

**Six dots under a finger.** Louis Braille was fifteen when he showed the director of his school a new way of writing for blind people. The letters are made of raised dots. Each sign has six places, in two columns of three, and at each place there is a dot or there is none. A web page of the American Foundation for the Blind says that sixty-four combinations are possible with one or more of the dots. The number $2^6=64$ is right for all patterns. But one of them has no dot at all, so with one or more dots there are $63$.

*Source: American Foundation for the Blind, "Braille Invents His Code", online museum of Louis Braille.*
