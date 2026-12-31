---
title: What the Coin Does Not Know
form: 2
quote: "I am told that I came up heads five times. I must have been looking the other way."
by: "An honest coin"
---

Monday and Friday have never been introduced to each other. By the time Friday comes in at one end of the week, Monday has long gone out at the other. All the same, the grandmother of the farmer had said all her life: west wind on Monday, west wind on Friday.

It was Wednesday morning, and the note of the farmer was still on the kitchen table. The keeper took down her book of winds. It had $120$ weeks in it, and each day had an arrow for its wind.

"So we do it as yesterday," said Alice. "Monday is the news. We cross out all weeks that don't agree with it, and look at the Fridays that are left."

| | West on Friday | Other wind on Friday | All |
|---|---:|---:|---:|
| West on Monday | 10 | 30 | 40 |
| Other wind on Monday | 20 | 60 | 80 |
| **All** | **30** | **90** | **120** |

They crossed out $80$ weeks. Of the $40$ that were left, $10$ had a west wind on Friday, which is one in four. And before they crossed out anything, it was $30$ of $120$. That is one in four as well. Alice had thrown away two thirds of the book, and the answer had not moved.

## Strangers

After one west Monday out of four the grandmother had been right, and that is often enough to be remembered for. But the Monday had told her nothing. Two events are called **independent** if the news of one does not change the chance of the other. The word is about chances, and it always speaks of two events or more, never of one alone.

![Figure 1. The 120 weeks, twice. On the left the share of Fridays with west wind is the same in both columns. On the right it is not.](figs/01-en.svg)

It works in the other direction too. After a Friday with west wind, the Monday before had it in $10$ weeks of $30$, one in three, and that is what Mondays have in the whole book, $40$ of $120$. If one event is a stranger to the other, the other is a stranger to it.

There is a short way to test this. One third of the weeks have a west wind on Monday. One quarter of *those* have it on Friday, exactly as all weeks do. So the weight of both together is a third of a quarter:

$$\frac{10}{120}=\frac1{12}=\frac13\cdot\frac14$$

For independent events you may multiply the plain chances. If the weight of "both" is this product, the events are independent, and if it is anything else, they are not.

In a real book of winds the numbers hardly ever come out as exactly as here, even if the two days have nothing to do with each other. So a small difference alone proves nothing. Tale 15.5 will show how far a share may stray by chance.

And neighbours? Thursday and Friday share a night. West wind blew on $36$ Thursdays, and on $24$ of these it still blew on Friday. After a west wind on Thursday, the chance for Friday is $\frac{24}{36}=\frac23$. After another wind on Thursday it is only $\frac{6}{84}=\frac1{14}$. So Thursday does tell something about Friday.

## Two who never meet

Oliver had found an easier way to spot strangers. Sun and rain are never in the book on the same morning, he said. They never meet. So they must be independent.

Try it with the news. The word of this morning is "sun". How large is the chance now that the word is "rain"? It was $0.1$, and it has just fallen to $0$. That is a very large effect. Two mutually exclusive events know a great deal about each other, as two people do who take care never to be in one room. The product says the same: $0.4\cdot0.1$ is $0.04$, and "sun and rain together" weighs $0$.

![Figure 2. The news "sun" takes everything from rain. Two mutually exclusive events are not independent.](figs/02-en.svg)

## The sixth throw

There were cups to be washed. Oliver took a blue coin and proposed that he would wash them on heads. It fell on heads five times in a row, and he washed five times. "Now it must be tails," he said, with his sleeves up.

Must it? Take a fair coin, on which each row of six results weighs the same. There are $2^6=64$ such rows. The news is that the first five are heads. How many rows agree with that?

$$\text{HHHHHH}\quad\text{and}\quad\text{HHHHHT}$$

Two are left, and they weigh the same. One of them ends with heads and one with tails, so the chance is $\frac12$, just as at the first throw. The five heads crossed out $62$ rows, and they said nothing about the sixth throw.

![Figure 3. Six throws make 64 rows. After five heads two of them are left, one with each end.](figs/03-en.svg)

It was in the model from the beginning. Whoever gives all $64$ rows the same weight has decided that the coin remembers nothing, and there are good reasons for that, because a coin has no place to keep a memory. If it fell on heads fifty times in a row, you would do better to doubt the coin. And there are things that do remember. A bag holds five red buttons and five blue ones, and you take out five without putting any back. If all five were red, the sixth is blue, and here "now it must be blue" is right. The bag is not the same bag any more.

::: {.verse}
**The Coin**

| Five heads had fallen in a row.
|     "Now tails!" the boy declared.
| But how is any coin to know
|     How all the others fared?
|
| It has no notebook, pays no heed,
|     It has not kept the score.
| Two rows are left for us to read
|     Of all the sixty-four.
|
| One ends in heads, and one in tails,
|     And both weigh just the same.
| The coin remembers no old tales,
|     Not even its own name.
:::

## What the keeper saw under the hat

Oliver threw heads and washed the cups a sixth time. Then Alice took his blue coin, and a red one from her pocket, turned her back, and threw both on the windowsill. She put a hat over each of them. The keeper stood at the stove and could see only the hats.

"I'll tell you one thing," said Alice. "They show the same." The keeper shrugged, because this told her nothing about the red coin. Then Alice lifted the hat of the blue coin, and it was a tail. "The red one is a tail too," said the keeper, and she had not taken one step from the stove.

It is no magic. There are three facts, and Alice's pairs of coins have four cases of equal weight:

| Red coin | Blue coin | Red is heads | Blue is heads | Both the same |
|---|---|---|---|---|
| heads | heads | yes | yes | yes |
| heads | tails | yes | no | no |
| tails | heads | no | yes | no |
| tails | tails | no | no | yes |

Each fact has the chance $\frac12$. Take any two of them, and exactly one case in four has both. So the weight of "both" is $\frac14$, and this is $\frac12\cdot\frac12$. So any two of the facts are independent. Now take all three. If they were strangers all together, the weight of "all three" would be $\frac12\cdot\frac12\cdot\frac12=\frac18$. But the first case has all three, and it weighs $\frac14$.

![Figure 4. Three facts about two coins. One alone says nothing about another one, and two together give away the third.](figs/04-en.svg)

So it is not enough to test the pairs. Several events are **independent together** only if the product rule holds for each choice of two of them, and three, and more. What this is good for, spies found out long ago. Send one messenger with the red coin and another one with "the same" or "different". Whoever catches one of them learns nothing about the blue coin. Whoever has both knows it.

## Four stations and a storm

Why does one want strangers at all? Because one can calculate with them. The telegraph line from the weather house to the sea has four stations, one after the other. A message must pass all of them, so the line works only if all four stations work. In each station stands one machine, and it works on $95$ days in $100$. That is an estimate of the post office. If the machines are independent, you may multiply the chances that they work, and also the chances that they fail. So all four work with the chance

$$0.95^4\approx0.815$$

which is a poor line, made from four good machines. Now put a second machine in each station. A station is silent only if both of its machines fail, with the chance $0.05\cdot0.05=0.0025$. So it works with the chance $1-0.0025$, and the line with

$$(1-0.0025)^4=0.9975^4\approx0.990$$

![Figure 5. Four stations in a row, first with one machine each and then with two.](figs/05-en.svg)

All this was calculated for independent machines, and all eight stand under the same sky. When a storm takes down the poles, the second machine fails with the first, and the product means nothing. So multiply only if you have a reason to believe that the parts do not fail together, and say the reason aloud.

## The road so far

![Figure 6. When a new fact is no news.](figs/06-en.svg)

The keeper wrote to the farmer that his grandmother had been a careful observer of Mondays. Alice turned over the note, and on the back she wrote:

::: {.verse}
**When News Is No News**

| A fact came in, and out went rows.
| The share stayed as it was. That shows
| The two of them are strangers still:
| Then multiply them, if you will.
|
| But two that never meet are not
| Such strangers. One can tell a lot:
| When one comes in, the other's gone,
| And that is news to count upon.
|
| Three facts can be, by two and two,
| Strange to each other through and through,
| And still the third, when two are known,
| Has not one secret of its own.
:::

At five o'clock the ten councillors of the city came up the hill to complain about the umbrellas. They wore ten black hats, all from the same shop, and they hung them on the stand beside the window. They complained until it was dark. Then a gust of wind blew the window open, put out the lamp, and swept ten hats onto the floor. If each councillor picks up a hat in the dark, how many hats will go home on the right heads?

## The mathematical secret

> $A$ and $B$ are **independent** if $P(A\cap B)=P(A)\,P(B)$. If $P(B)>0$, this says the same as $P(A\mid B)=P(A)$.
>
> Events $A_1,\dots,A_n$ are **independent** (all together) if for each choice of two or more of them
>
> $$P(A_{i_1}\cap\dots\cap A_{i_k})=P(A_{i_1})\cdots P(A_{i_k})$$
>
> If this holds only for each choice of two, they are **pairwise independent**. That is a weaker condition.
>
> **Mutually exclusive is not independent:** if $A\cap B=\varnothing$ and both have a chance greater than $0$, then $P(A\cap B)=0\ne P(A)\,P(B)$.

How to read the signs: $P(A\mid B)=P(A)$ says that the news of $B$ leaves the chance of $A$ where it was. The numbers $i_1,\dots,i_k$ are the numbers of the chosen events. If you choose the third and the fifth event, then $i_1=3$ and $i_2=5$, and the rule says $P(A_3\cap A_5)=P(A_3)\,P(A_5)$. The definition uses the product, because it makes sense also for an event with the chance $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Independent events | Monday and Friday | To know which news one may forget |
| Product rule | A third of a quarter | To test two events, and to calculate with strangers |
| Mutually exclusive events | Sun and rain | A warning: they are not strangers |
| No memory | Two rows are left | Not to wait for a tail |
| In pairs, or all together | Two coins under two hats | To share a secret between two messengers |
| One common cause | A storm over four stations | To ask what could break everything at once |

## Think about it

1. A red die and a blue die are thrown. Is "the sum is $7$" independent of "the red die shows $3$"? And "the sum is $8$"?
2. The farmer throws a die four times. His brother says: "One in six, four times, that makes four in six for at least one six." What is the chance if the throws are independent?
3. Two smoke alarms hang in one kitchen, and each fails in one fire out of ten. The seller says that both together fail in one fire out of a hundred. What must be true for that? Name a reason why it may be false.

::: {.answers}
**Answers.** 1. With the sum $7$, one square of $36$ has a red $3$, and $\frac1{36}=\frac16\cdot\frac16$, so these two are independent. After the news "the sum is $8$", five squares are left and one of them has a red $3$. That is $\frac15$ and not $\frac16$, so these two are not independent. (A red $1$ has become impossible, and the others share its place.) 2. No six at all has the chance $\left(\frac56\right)^4=\frac{625}{1296}$, so at least one six has $\frac{671}{1296}$, about $0.518$. The brother counted throws with several sixes more than once. 3. The two failures must be independent. They are not if both alarms have batteries from the same old box, or if both hang where the smoke does not come.
:::

## History notes

**One chance in twelve million.** In a trial in California in the 1960s, a prosecutor wanted to show that a couple had been recognised beyond doubt. He gave a number to each feature that a witness had seen: a car that was partly yellow, one in ten; a man with a moustache, one in four; a girl with a ponytail, one in ten; and three more. Then he multiplied, and got one chance in $12$ million. In 1968 the highest court of the state set the judgment aside. There was no evidence for the single numbers, it wrote, and no proof that the features were independent. Men with beards, for example, often have a moustache as well.

*Source: Supreme Court of California, People v. Collins, 68 Cal.2d 319 (1968), text at Stanford Law School.*
