---
title: Fair to Each of the Two
form: 2
quote: "I was introduced to all two hundred guests. The soup was excellent, I am told."
by: "A lieutenant, after his first ball"
---

In the coupling room of the Dark Works there is a counter, and over the counter hangs a sign that says PAIRS ONLY. Nobody has ever been sent away rudely. The clerk looks at the person who has come alone, then at the empty place beside that person, and he looks so sorry that most people go and fetch somebody.

The counter has a brass tray on the left and a brass tray on the right. Whatever is going to be coupled in the Works must first be introduced here. The clerk would not dream of screwing a bolt into a nut that it had never met. And since nobody can say beforehand which bolt will end up in which nut, every bolt in the left tray has to meet every nut in the right tray. The two touch threads for a moment, the clerk says both names, and the next pair is called.

![Figure 1. The counter in the coupling room. A pair of bags always comes together, one for each tray.](figs/01-en.svg)

Professor Abel had sent Oliver and Alice down with two bags. In the left bag were $2$ iron bolts and $3$ brass bolts. In the right bag were $6$ round nuts and $1$ square nut. As lists the bags are $(2,3)$ and $(6,1)$. Oliver counted twelve things, supposed that there would be about twelve introductions, and sat down to wait.

## Everybody meets everybody

It took the better part of an hour. There were thirty-five introductions, since each of the five bolts had to meet all seven nuts.

![Figure 2. Each dot is one introduction. A row of dots belongs to one bolt, and a column of dots belongs to one nut.](figs/02-en.svg)

There are four kinds of meeting, and one can count each kind without counting dots. Two iron bolts meet six round nuts, which makes $2\cdot6=12$ meetings between iron and round. The other three kinds are found in the same way. The clerk wrote the four numbers on squared paper, with a row for each kind of bolt and a column for each kind of nut:

$$\begin{pmatrix}2\cdot6&2\cdot1\\3\cdot6&3\cdot1\end{pmatrix}=\begin{pmatrix}12&2\\18&3\end{pmatrix}$$

Then he took down the card with the fees. Not all meetings cost the same. Iron and round are old friends, and one penny is enough. Between brass and square there is a coolness, for reasons that nobody remembers, and the clerk has to say something kind to both.

| Meeting | How many | Fee for one, in pence | Together |
|---|---:|---:|---:|
| Iron with round | 12 | 1 | 12 |
| Iron with square | 2 | 4 | 8 |
| Brass with round | 18 | 2 | 36 |
| Brass with square | 3 | 5 | 15 |
| **The bill** | **35** | | **71** |

Oliver paid $71$ pence and asked what it would cost the next time, when they had more to bring.

## Twice as many

Suppose first that only the left bag changes. With $4$ iron and $6$ brass bolts and the same nuts, each kind of meeting happens twice as often. The bill is twice $71$, which is $142$. If one iron bolt is added to the old left bag, the old meetings stay as they were, and the newcomer meets seven nuts, at a cost of $6\cdot1+1\cdot4=10$. So the bill goes from $71$ to $81$.

These are the two laws of a linear machine: twice the push gives twice the answer, and the answer to a sum is the sum of the answers. As long as the right bag stays the same, the bill is a linear machine that is fed with the left bag. As long as the left bag stays the same, it is a linear machine that is fed with the right bag. In this sense the clerk is fair to each of the two.

The next day Oliver brought twice of everything. Twice the bolts cost $142$, he had been told, so he counted $142$ pence onto the counter and wished the clerk a good morning. The clerk did not touch the money. He wrote $284$ on a slip and turned it round so that Oliver could read it.

![Figure 3. The old bill is one tile. Twice the bolts make two tiles, twice the bolts and twice the nuts make four.](figs/03-en.svg)

The slip was right. Each old meeting now takes place four times, because there are two bolts where there was one, and for each of them two nuts where there was one. First the bill doubles for the bolts, and then the doubled bill doubles again for the nuts.

If a rule takes two vectors and is linear in each of them while the other one is held still, it is called **bilinear**. We write $\beta(\mathbf v,\mathbf w)$ for the answer. In signs, the doubling of both bags reads

$$\beta(2\mathbf v,2\mathbf w)=2\,\beta(\mathbf v,2\mathbf w)=4\,\beta(\mathbf v,\mathbf w).$$

The bags may hold more than whole things. The clerk writes a minus for bolts that somebody owes him, and he has been seen to introduce half a nut. So the entries of a bag can be any real numbers. The whole story works in the same way over every field $F$, which means over any numbers that one can add, subtract, multiply and divide by the usual rules.

## One bag at a time

Two hundred and eighty-four pence is a good deal of money, and Oliver looked for a cheaper way. The bill, he argued, is a sort of machine, and a linear machine may be fed in portions. The pair of bags is the sum of two portions: the bolts with an empty bag, and an empty bag with the nuts.

$$(\mathbf v,\mathbf w)=(\mathbf v,\mathbf 0)+(\mathbf 0,\mathbf w)$$

On Monday he carried the bolts in and put an empty bag on the right tray. The clerk bowed, found nobody to introduce, and asked for $0$ pence. On Tuesday the nuts came in with an empty bag on the left. That was $0$ pence again. Oliver had saved the whole bill, and he explained the method to Alice all the way up the stairs. At the top she asked him which bolt had met which nut.

::: {.verse}
**Introductions**

| "Good evening, Bolt, and this is Nut."
|     "How do you do?" "How do?"
| And five and thirty times they bowed
|     Before the queue was through.
|
| One bolt came late, and off went he
|     To greet the nuts, all seven.
| And by the time the last had bowed
|     The clock had struck eleven.
|
| Then twice the bolts, and twice the nuts!
|     The boy looked at the door.
| "It's twice for you, and twice for them,
|     And two times two is four."
:::

So a bilinear rule and a linear rule are two different things, although the names are cousins. If the bill were linear on the whole pair, it would have to be the sum of the two empty visits, and this is $0+0$, whatever is in the bags. Only the rule that always answers $0$ is linear on pairs and bilinear too.

## The table does the hard part

This looks like bad news. All that one learns about linear machines, their kernels, their plates and their ranks, seems to be of no use for a rule that takes two vectors. But look again at how the bill was made. Entries from the left were multiplied by entries from the right only once, when the clerk filled in his table. After that he multiplied each number of the table by a fixed fee and added. If the table is $X$, then

$$L(X)=1\cdot X_{11}+4\cdot X_{12}+2\cdot X_{21}+5\cdot X_{22},$$

where $X_{12}$ is the number in row $1$ and column $2$. This is linear in the table. Twice the table costs twice as much, and if two tables are added, entry by entry, so are their bills. For the doubled bags the table is $4$ times the old one, and that is where the $284$ comes from.

![Figure 4. The way to the bill has two parts. Only the first one multiplies the two bags with each other.](figs/04-en.svg)

The table of all products of an entry of $\mathbf v$ with an entry of $\mathbf w$ is called the **outer product** of the two lists. We write it with a new sign, a cross in a ring:

$$(2,3)\otimes(6,1)=\begin{pmatrix}12&2\\18&3\end{pmatrix}$$

In the coupling room it is called the **ticket** of the pair. The office upstairs wanted to know how many minutes the work had taken, and it sent down a second card: $2$ and $1$ minutes for iron, $1$ and $3$ minutes for brass. Nobody had to be introduced again. The clerk laid the new card on the old ticket and calculated $12\cdot2+2\cdot1+18\cdot1+3\cdot3=53$ minutes.

## Any card will do

Is there a bilinear rule that needs more than a card? Take a rule $\beta$ of which you know nothing except that it is fair to each of the two. Write $\mathbf a$ and $\mathbf b$ for one iron and one brass bolt, and $\mathbf c$ and $\mathbf d$ for one round and one square nut. The bags are $2\mathbf a+3\mathbf b$ and $6\mathbf c+\mathbf d$. First take the left bag apart, then the right one:

$$\begin{gathered}\beta(2\mathbf a+3\mathbf b,\ 6\mathbf c+\mathbf d)\\=2\,\beta(\mathbf a,6\mathbf c+\mathbf d)+3\,\beta(\mathbf b,6\mathbf c+\mathbf d)\\=12\,\beta(\mathbf a,\mathbf c)+2\,\beta(\mathbf a,\mathbf d)+18\,\beta(\mathbf b,\mathbf c)+3\,\beta(\mathbf b,\mathbf d)\end{gathered}$$

The ticket has come out by itself, and nobody asked for it. What is left of the rule are its four answers for single things, and these are the four numbers on the card. The other way round, any four numbers can be printed on a card, and the rule "ticket times card, then add" is bilinear.

So one can count the rules of this kind. With $m$ kinds on the left and $n$ kinds on the right, a card has $mn$ places. If the answer is not one number but a list, as with pence and minutes, there is one card for each number in the list. Here that makes $2\cdot2\cdot2=8$ numbers that one may choose freely.

Many old acquaintances turn out to be cards for the same ticket:

| The rule | Its card | Answer for $(2,3)$ and $(6,1)$ |
|---|:---:|---|
| Dot product | $\begin{pmatrix}1&0\\0&1\end{pmatrix}$ | $12+3=15$ |
| Area with a sign, as in Chapter 10 | $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ | $2-18=-16$ |
| Product of $2+3t$ and $6+t$ | three cards | $12+20t+3t^2$ |

For the last one, the product of two polynomials, the first card picks out $12$, the second one adds $2$ and $18$, and the third one picks out $3$. The product of two matrices is bilinear too, and tale 11.7 will lay out its cards.

![Figure 5. One ticket and five cards. A white square is a fee of 0.](figs/05-en.svg)

Not every rule with two bags is of this kind. The post office charges a penny for each thing, no matter in which bag it lies. The two bags together cost $5+7=12$ pence, and with twice the bolts $10+7=17$. That is not twice as much. And if the iron bolts scratch the brass ones on the way, there are $2\cdot3=6$ scratches, and with twice the bolts $4\cdot6=24$. That is four times as many, although only one bag was doubled. A rule that lets a bag meet itself is not fair in our sense.

![Figure 6. What happens to each rule if only the left bag is doubled. A bilinear rule must land on the dashed line. Each pair of bars has its own scale.](figs/06-en.svg)

## Two tickets on one nail

In the evening the clerk adds up the tickets of the day, because one large table gives the bill of the day as well as fifty small ones. This has a consequence. One customer had brought one iron bolt and one round nut. Another had brought one brass bolt and one square nut. Their tickets add up like this:

$$\begin{pmatrix}1&0\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

No single pair of bags has this ticket. Its left bag would need iron and brass, its right bag would need round and square, and then the iron would have met the square nut as well, so that the upper right corner could not be $0$. So a sum of tickets need not be a ticket. The clerk keeps such tables with the others. All the tables together are a vector space, and there his linear cards can work. The tickets of single pairs are only some of the points in it.

## The road so far

![Figure 7. The road of this tale.](figs/07-en.svg)

Alice had a last question. A ticket shows four numbers and no names. Could two different pairs of bags have the same ticket? The clerk closed his pad. "Come tomorrow, both of you," he said, "and do not tell each other what you bring."

## The mathematical secret

> Let $V$, $W$ and $U$ be vector spaces over a field $F$.
>
> A map $\beta$ that takes $\mathbf v$ in $V$ and $\mathbf w$ in $W$ to $\beta(\mathbf v,\mathbf w)$ in $U$ is **bilinear** if it is linear in $\mathbf v$ for each fixed $\mathbf w$, and linear in $\mathbf w$ for each fixed $\mathbf v$.
>
> Let $\mathbf e_1,\dots,\mathbf e_m$ be a basis of $V$ and $\mathbf f_1,\dots,\mathbf f_n$ a basis of $W$. If $\mathbf v$ has the coordinates $v_i$ and $\mathbf w$ has the coordinates $w_j$, then
>
> $$\beta(\mathbf v,\mathbf w)=\sum_{i=1}^m\sum_{j=1}^n v_iw_j\,\beta(\mathbf e_i,\mathbf f_j).$$
>
> The $mn$ values $\beta(\mathbf e_i,\mathbf f_j)$ in $U$ can be any vectors, and they fix $\beta$. If $U$ has finite dimension, the bilinear maps form a space of dimension $mn\cdot\dim U$.
>
> The **outer product** of the two lists is the table with the entry $v_iw_j$ in row $i$ and column $j$. Each bilinear map is this table followed by one linear map.

How to read the signs: the two signs $\sum$ say that one adds over all rows $i$ and all columns $j$, so the sum has $mn$ terms. The number $v_iw_j$ is the entry of the ticket, and $\beta(\mathbf e_i,\mathbf f_j)$ is the entry of the card. The clerk wrote the two lists lying down. In many books both stand upright, and then the table is the matrix product $\mathbf v\mathbf w^{\mathsf T}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Bilinear | Only one bag changes, the bill grows in step | Recognize products of all kinds |
| Both doubled | Four tiles | Do not take bilinear for linear |
| Empty bag | A bow and a bill of 0 | See why one cannot pay in two halves |
| Outer product, ticket | The table of all meetings | Multiply once, and only once |
| Card | Fees laid on a ticket | Turn a bilinear rule into a linear one |
| Sum of tickets | Two customers on one nail | See why we need all tables |

## Think about it

1. The left bag is $(1,2)$ and the right bag is $(3,5)$. Write the ticket and the bill in pence.
2. Oliver brings three times the bolts and five times the nuts of the first day. What is the bill?
3. A rule gives the product of the first number on the left with the second number on the left. A second rule gives the product of the first number on the left with the second number on the right. Which one is bilinear, and what is its card?

::: {.answers}
**Answers.** 1. The ticket is $\begin{pmatrix}3&5\\6&10\end{pmatrix}$, and the bill is $3\cdot1+5\cdot4+6\cdot2+10\cdot5=85$ pence. 2. $3\cdot5\cdot71=1065$ pence. 3. The second one. Its card is $\begin{pmatrix}0&1\\0&0\end{pmatrix}$. For the first rule, twice the left bag gives four times the answer.
:::

## History notes

**The product that keeps everything.** In the 1880s J. Willard Gibbs, who taught at Yale, had notes printed for his students in which two vectors are written side by side and multiplied without any further rule. He called this "the most general form of product of two vectors" and gave it the name "indeterminate product". The mathematician Grassmann had looked at such a product before him and had put it aside, because it did not seem to have important uses. Gibbs wrote that he was inclined to regard it as "the most important of all", since other products can be derived from it. The clerk would agree: first the ticket, then the card.

*Source: J. W. Gibbs, "Elements of Vector Analysis", No. 114, and "Multiple Algebra", in The Scientific Papers of J. Willard Gibbs, vol. 2, 1906.*
