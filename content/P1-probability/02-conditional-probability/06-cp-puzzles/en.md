---
title: Three Doors and One Host
form: 2
quote: "I was opened, there was nothing behind me, and since then two people are not on speaking terms."
by: "Door number 3, heard as a witness"
---

The doorman and the postwoman had both won breakfasts, both had counted, and since then they walked past each other without a greeting. On Thursday they sat in court, and between them stood the matter: three doors, which the hotel had lent for the morning.

Behind one of the doors there is a free breakfast every morning. Behind the two others there is an empty table. The guest points at a door, but it stays shut for the moment. The host opens one of the two others, and there stands an empty table. Then he asks: "Do you want to change?"

Suppose that you have pointed at door $1$, and door $3$ stands open and shows nothing. Do you keep door $1$, or do you change to door $2$?

![Figure 1. What the guest sees. He has pointed at door 1, and door 3 is open and empty.](figs/01-en.svg)

The postwoman said that it makes no difference. Two doors are left, so each has one half. She had tried it on many mornings, and with changing she had won about every second time. The doorman said that one must change, for that wins two times of three. He too had tried it on many mornings. The judge felt as the postwoman did. But since the lost hammer he knows that two cases need not have the same weight.

## Three hundred mornings with Bodmur

The hotel belongs to a sad and friendly man named Bodmur. On the doorman's mornings Bodmur himself had been the host. So let us first write down what Bodmur does. This list is the **model**.

- The breakfast is put behind a door by lot, and each door has the chance $\frac13$.
- Bodmur knows where it is.
- He always opens a door, never the one of the guest, and never the one with the breakfast.
- If both others are empty, he throws a good coin.

Now we take $300$ mornings on which the guest points at door $1$, and share them out as these chances say.

| Breakfast behind | Mornings | Bodmur opens door 2 | Bodmur opens door 3 |
|---|---:|---:|---:|
| door 1 | 100 | 50 | 50 |
| door 2 | 100 | 0 | 100 |
| door 3 | 100 | 100 | 0 |

Look at the line in the middle. If the breakfast is behind door $2$, Bodmur may not open door $1$, because the guest is standing there, and he may not open door $2$. He has no choice. If it is behind door $1$, he does have a choice, and only on half of the mornings does he take door $3$.

We see door $3$ open. So only the last column is left, $150$ mornings. On $50$ of them the breakfast is behind door $1$, and on $100$ behind door $2$:

$$\mathbb P(\text{behind door }2\mid\text{Bodmur opens door }3)=\frac{100}{150}=\frac23.$$

![Figure 2. Bodmur's 300 mornings. Orange: he opens door 3. There are 100 orange mornings with the breakfast behind door 2, and only 50 with door 1.](figs/02-en.svg)

It can be said without a table as well. The first finger points at the right door on one morning of three. Bodmur can always open an empty door, so the fact that he does it says nothing for or against the finger. Changing wins exactly when the finger was wrong, and that is on two mornings of three.

::: {.verse}
**My Door and the Others**

| I pointed, and my door stayed shut.
|     He was not free to say:
| "This one is wrong." So of my door
|     I learnt no more that day.
|
| But of the two I did not take
|     He opened one for show.
| The other one he left alone,
|     And he was one to know.
:::

## The new waiter

So the postwoman is wrong? Alice asked her only one thing: "Who was the host on your mornings?"

It had been the new waiter. Bodmur was away, and nobody had told the waiter where the breakfast was. He did as he had seen it done. He threw a coin and opened door $2$ or door $3$. Now and then the breakfast itself stood behind it, with steam rising from the egg. Then he said "Oh", shut the door, and that morning did not count.

This is another model, and it needs another table.

| Breakfast behind | Mornings | Waiter opens door 2 | Waiter opens door 3 |
|---|---:|---:|---:|
| door 1 | 100 | 50 | 50 |
| door 2 | 100 | 50, breakfast is seen | 50 |
| door 3 | 100 | 50 | 50, breakfast is seen |

Again door $3$ stands open, and there is nothing behind it. In the last column the $50$ mornings with the egg are crossed out. Left are $50$ with the breakfast behind door $1$ and $50$ with door $2$. Now it really is one half.

![Figure 3. The waiter's 300 mornings. The mornings on which the egg is seen are crossed out. What is left is 50 against 50.](figs/03-en.svg)

Both had counted honestly. The guest sees the very same thing with both hosts. But the waiter could have opened the door with the breakfast. If the breakfast is behind door $1$, this never happens to him. If it is behind another door, it happens on half of the mornings. So an empty table speaks for door $1$, and its chance rises from $\frac13$ to $\frac12$. With Bodmur an empty table was certain in any case. It says nothing about door $1$, and the chance stays at $\frac13$.

One can also think of a mean host. He opens an empty door only if the finger was right, to tempt the guest away. If it was wrong, he says so at once and hands him the dish towel. With him changing never wins.

| Host | What he knows and does | Chance that changing wins |
|---|---|---:|
| Bodmur | knows it, always opens an empty door | 2/3 |
| New waiter | knows nothing, opens by coin | 1/2 |
| Mean host | knows it, opens only if you are right | 0 |

![Figure 4. The guest sees the same thing each time. The chance that changing wins depends on the host.](figs/04-en.svg)

So the question "Should one change?" has no answer as long as nobody says what the host knows and what he always does. When this had been written down, there was nothing left to quarrel about. The two greeted each other again, though at first only with the hat.

## A boy in the family

The second matter was a nightshirt. A family with two children was to arrive at the hotel, and the hotel lends nightshirts. One for a boy hung ready. Did a second one for a boy have to be ironed? In other words, with what chance is the other child a boy too?

Here too the model comes first. We write the older child first and take the four orders as equally likely. That is nearly true. We leave twins aside. Of $400$ families then $100$ have two boys, $100$ first a boy and then a girl, $100$ first a girl and then a boy, and $100$ two girls.

The hotel knew that there was a boy. But how did it know?

| How the hotel learnt it | Families that are left | Of these two boys | Chance |
|---|---:|---:|---:|
| On the form stood "Is at least one a boy?", and the answer was yes | 300 | 100 | 1/3 |
| On the form stood "Is the older one a boy?", and the answer was yes | 200 | 100 | 1/2 |
| One of the two, chosen by lot, came to the desk, and it was a boy | 200 | 100 | 1/2 |

The third line needs a closer look. From a family with two boys a boy always comes to the desk, that is $100$ times. From a mixed family he comes only every second time, so from the $200$ mixed families $100$ times. Together that is $200$.

![Figure 5. The 400 families, three times. The coloured parts are left after the news, dark for two boys and light for a boy and a girl. In the third square only half of the mixed families are left.](figs/05-en.svg)

"There is a boy" sounds the same in the first and in the third line. But in the first line somebody has looked at both children, and in the third only one was seen. **How one learns a fact is a part of the model.**

::: {.verse}
**Before You Count**

| Who told you this? And did he look
|     At both of them, or one?
| And would he have reported too
|     A daughter, not a son?
|
| Ask that before you take the chalk
|     And cross the cases out.
| One picture fits so many tales.
|     Which one is this about?
:::

## A shoe in the pantry

The third matter was more serious. One night, while the gate of the town was shut, somebody had eaten the plum cake in the hotel's pantry and left the print of a big shoe in the flour. The pattern of the sole is rare. Of $1000$ people only one has it. The tailor happened to be the first whose shoes were compared with the print, and they fitted. Nobody looked at any other shoes.

"An innocent man has such a shoe with the chance $\frac1{1000}$," said the accuser. "So the tailor is innocent with the chance $\frac1{1000}$." It sounds as if he had said the same thing twice. But he has read a chance backwards, like the poster of the Yellow Company that hangs in the court room.

So we count. The town has $5001$ adults. One of them ate the cake, and his shoe fits. There are $5000$ innocent people, and of $1000$ of them one has such a shoe. That makes about $5$. So the shoe fits about six people, and only one of them was in the pantry. The tailor is one of these six, and so far nothing sets him apart from the others. His chance of being the one is about $\frac16$. The rule of Bayes says the same, if each adult was equally suspect before:

$$\mathbb P(\text{guilty}\mid\text{shoe fits})=\frac{1}{1+5000\cdot\frac1{1000}}=\frac16.$$

![Figure 6. Left, the 5000 innocent adults, one small dot for each. The larger orange dots are the innocent people whose shoe fits. Right, all whom the shoe fits, and in black the one who was in the pantry.](figs/06-en.svg)

The tailor is innocent with the chance $\frac56$, and not with $\frac1{1000}$. That does not make the shoe worthless. It has raised the suspicion from $\frac1{5001}$ to $\frac16$. If one knew besides that only ten people had the key to the pantry and the tailor was one of them, then $9$ innocent people would be left, and the same formula would give $\frac1{1+0.009}\approx0.991$. So a court needs both numbers: how rare the shoe is, and how many people are suspect.

## The road so far

![Figure 7. Three quarrels, and each time the same question comes first.](figs/07-en.svg)

The tailor was allowed to go home. The judge began to say that one should now look for the five others. Then he looked under the table at his own shoes, for quite a long time, and declared the court closed for the summer.

The clerk locked the cellar, turned round the card on the door and put out the lamp. But fog comes in summer too, and witnesses see cabs in it, and hosts open doors. Who does the sums as long as the judge is on holiday?

## The mathematical secret

> **First the model:** write down all outcomes, give each its weight, and say by which rule one has learnt what one knows. Only then cross out and divide.
>
> **Three doors:** the host knows the place, always opens another door without the prize, and throws a good coin if he has a choice. Then changing wins with the chance $\frac23$. If he opens by coin without knowing, and the door is empty by luck, it is $\frac12$.
>
> **The accuser's mistake:** $\mathbb P(\text{fits}\mid\text{innocent})$ is not $\mathbb P(\text{innocent}\mid\text{fits})$. If there are $N$ innocent people, each fits with the chance $q$, and all were equally suspect before, then
>
> $$\mathbb P(\text{guilty}\mid\text{fits})=\frac1{1+Nq}.$$

Read $Nq$ as "so many innocent people fit on average". Two people with different answers should first compare their models and only then their sums.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The host is part of the model | Bodmur and the new waiter | To settle the quarrel about the doors |
| Same picture, other answer | An empty table behind door 3 | To ask what else could have happened |
| How one has learnt it | The form and the child at the desk | To cross out the right cases |
| Do not read a chance backwards | Six shoes that fit | To weigh evidence |

## Think about it

1. In Bodmur's game there are now four doors. The guest points at one, and Bodmur, who knows the place, always opens two empty ones among the others. With what chance does changing win?
2. A family has two children. The hotel asks: "Is at least one of them a girl?" The answer is yes. With what chance are both girls?
3. In the same town of $5001$ adults one innocent person in $100$ has the shoe. All were equally suspect. With what chance is somebody guilty whose shoe fits?

::: {.answers}
**Answers.** 1. The finger is right with the chance $\frac14$, and Bodmur can always do his part, so that stays as it is. One shut door is left besides, and changing wins with $\frac34$. 2. As with the boys, $300$ of $400$ families are left, and $100$ of them have two girls. That is $\frac13$. 3. About $50$ innocent people fit, and one guilty person. The formula gives $\frac1{1+50}=\frac1{51}$.
:::

## History notes

**The host writes a letter himself.** In 1975 the statistician Steve Selvin put the puzzle with the three boxes to the readers of a journal. He named it after Monty Hall, the host of a television show. Several readers wrote that his answer was wrong. Selvin replied that everything rested on this: the host knows which box holds the keys, and he chooses at random if he can open either of two. Monty Hall wrote to him as well. There was a big hole in the argument, he said: once the first box is seen to be empty, "the contestant cannot exchange his box".

*Source: S. Selvin, "On the Monty Hall Problem", The American Statistician 29, August 1975, excerpt on montyhallproblem.com.*

**What pigeons do.** Two researchers let pigeons play. There were three keys to peck instead of doors, and grain instead of a breakfast. The pigeons came close to the best way of playing over the many rounds, also when the experimenters changed the chances. People who played the same game for a long time did not manage it.

*Source: W. T. Herbranson and J. Schroeder, "Are birds smarter than mathematicians?", Journal of Comparative Psychology 124, 2010, abstract.*
