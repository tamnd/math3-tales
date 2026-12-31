---
title: A Medal for Nine Tenths
form: 2
quote: "When I came, I fitted the box. Now there is a draught in it."
by: "The medal, on its second day at the weather house"
---

On Saturday afternoon a medal came up the hill, in a small box with blue velvet. *For the exact forecast* was written on it. At seven in the morning the keeper had looked out and written the word *cloud* into her book, at eight six hundred people had sat down on the bridge, and not one drop had fallen into the soup. The mayor was beside himself. One in ten, she had written to him, and see, it had stayed dry!

The keeper read his letter and went to fetch the saw.

She had never said that it would stay dry. She had given nine tenths of the weight to it, so nine tenths of the medal were hers, and she packed the last tenth into the envelope and sent it back. (After the needle had fallen on Friday it was only two thirds. She thought about that, with the saw in her hand. But the letter to the mayor was from Monday.)

![Figure 1. The medal after the saw. One tenth is on its way back to the mayor.](figs/01-en.svg)

"And if it had rained?" asked Alice. Then the forecast would have been exactly as good, and there would have been no medal. One Saturday is wet or it is dry, and neither looks like one in ten. How can anybody find out whether such a forecast is any good? The answer is in the third experiment. The first one needs a medal and three cupboards.

## The laboratory

Write down a guess before each experiment. The answers stand after the puzzles, and they will wait.

### First experiment: three cupboards

Oliver wanted to know where the medal would hang. The keeper said that he might have it for a day if he found it. In her kitchen are three cupboards with doors that look the same. She throws a die to choose one, so each cupboard has the chance $\frac13$, and she puts the medal into it.

Oliver names a cupboard, but he does not open it. Now the keeper, who knows where the medal is, opens one of the *other two*. She always opens one, and always an empty one. If both are empty, she lets a coin choose. Then she asks: would you like to stay with your cupboard, or change to the other closed one?

In the evening they play it once more, but the window is open. Oliver names a cupboard, and before the keeper can move, the wind blows open one of the other two. The wind knows nothing. It takes either of them with the chance $\frac12$. This time the cupboard was empty too.

In both games Oliver sees the same thing: his own door closed, one door open, nothing behind it.

::: {.play #three-cupboards}
![Figure 2. You have named the first cupboard, and the second is open and empty. Does it matter who opened it?](figs/02-en.svg)

**Should Oliver stay, should he change, or is it all the same?** Give one answer for the keeper and one for the wind, and then play. On paper: one of you is the keeper, with three cups turned over and a bean under one of them. Play $30$ rounds and always change, and count how often you find the bean. For the wind, let a coin choose the cup that is turned up, and do not count a round in which the bean comes to light. Then list all cases with their weights, as on the mornings in the book, and strike out those that do not agree with what you see.
:::

### Second experiment: lids in the dark

Take four jars of different sizes and their four lids. Shut your eyes, mix the lids, and put one beside each jar. Open your eyes and count the lids that are beside their own jar. That is the first way.

For the second way put the four lids into a bag. For the first jar draw a lid, write down whether it is the right one, and put it *back*. Mix, and draw for the second jar, and so on.

![Figure 3. Two ways to give a lid to each jar. In the first way each lid is used once. In the second way one lid can be drawn again and again. The black circles say which lid was drawn.](figs/03-en.svg)

In both ways each jar gets its own lid with the chance $\frac14$. But in the first way the jars depend on each other: a lid that lies here can't lie there. In the second way they are independent. Now guess, before you do it ten times with each way:

- How many right lids will you have on average, in the first way and in the second?
- How often will you have *no* right lid? In which of the ways more often?
- Can you have exactly *three* right lids?

### Third experiment: a chance that nobody knows

For a coin one may think that both sides weigh the same, because they are so alike. Take a bottle top instead. It has a hollow side and a flat one, and nobody can tell its chance by looking at it. But you can throw it. Do it $100$ times and write down the share of throws with the hollow side up.

How far can this share be from the true chance? Call the true chance $q$, and write $1$ for hollow and $0$ for flat. In the tale of Pell and Dray we did the same with rain, and with the chance $0.1$ one morning had the variance $0.09$. For one throw of the top it goes the same way. The $1$ lies $1-q$ from the mean and has the weight $q$. The $0$ lies $q$ from the mean and has the weight $1-q$.

$$(1-q)^2\cdot q+q^2\cdot(1-q)=q(1-q)$$

| Chance $q$ | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---:|---:|---:|---:|---:|
| Variance $q(1-q)$ | 0.09 | 0.21 | 0.25 | 0.21 | 0.09 |

In the table $0.25$ is the largest value, and no other $q$ gives more. For $q(1-q)=\frac14-\left(q-\frac12\right)^2$, and a square is never negative. So you do not know $q$, but you know that the variance of one throw is at most $\frac14$.

Now make $T$ independent throws. The variances add, so the sum has a variance of at most $T\cdot\frac14$. The share is the sum divided by $T$. That divides each deviation by $T$ and each square by $T^2$, and the variance of the share is at most $\frac{T}{4T^2}=\frac1{4T}$. For $100$ throws this is $\frac1{400}$.

The rest is Chebyshev's step. A share that is wrong by $0.1$ or more has a squared deviation of at least $0.1\cdot0.1=0.01$, and the mean of all squared deviations is at most $\frac1{4T}$. So

$$\text{weight}\cdot0.01\le\frac1{4T},\qquad\text{weight}\le\frac{25}{T}$$

| Throws | Wrong by 0.1 or more, at most with the chance |
|---:|---:|
| 25 | 1, so the bound says nothing |
| 100 | 1/4 |
| 400 | 1/16 |
| 10000 | 1/400 |

This holds for each top, whatever its chance is. It is a bound and no exact value, and the truth is often far below it. A hundred throws give an *estimate*, and even that can be quite wrong. No number of throws makes it a certainty. If your top shows the hollow side ten times out of ten, you still do not know that it always does: a top with the chance $0.8$ manages that too, with $0.8^{10}$, about $0.107$.

![Figure 4. Three series of 400 throws. A computer threw a top to which we had given the chance 0.6. The dashed line is what the thrower does not know.](figs/04-en.svg)

And so the forecast can be tested after all. Collect all days for which the keeper has said "one in ten", and count how many of them were wet. After one day the share is $0$ or $1$, and both are far from $0.1$. After a hundred such days, if they are independent and her number is right, the share has the standard deviation $\sqrt{0.09/100}=0.03$. Then one can begin to talk about medals.

## Puzzles

1. Oliver throws two fair coins under a hat, looks, and says truthfully: "At least one of them shows heads." What is the chance that both do? And what is it if he looks only at the left coin and says: "The left one shows heads"?
2. Three fair dice are thrown. How likely is it that they show three different numbers?
3. Two fair dice are thrown, and only the larger number counts. (If they are equal, it is that number.) Which numbers can come, with which weights, and what is the mean?
4. The keeper hangs up a second barometer. If it rains the next day, each needle falls with the chance $0.9$, and if not, with $0.2$. Among the evenings before rain the two needles are independent, and among the evenings before no rain they are independent too. This evening both have fallen. How likely is rain now? And what if the second one only copies the first?
5. Oliver would like to have more heads than tails. So he throws a fair coin and stops as soon as heads comes, or after the third throw. How many throws does he need on average? And does he have more heads than tails on average?
6. For ten jars and ten lids, mixed once, the mean of the right lids is $1$ and the variance is $1$. What do Markov and Chebyshev say about the chance of at least five right lids?
7. There are only three kinds of tea card now. Each packet has one card, and it is of each kind with the chance $\frac13$. How many packets does the full set take on average? How likely is it that three packets are enough?
8. In a village there are four clubs with three members each. Many people are in several clubs. Each person is to get a red or a blue scarf, so that in no club all three scarves have the same colour. Can that always be done? (A hint: give out the scarves by coins, and think also of the village in which everybody wears red.)

::: {.answers}
**Answers to the laboratory.**

*Three cupboards.* Say that Oliver has named cupboard 1. These are all the cases, with their weights.

| Medal in | Opened | Weight, keeper | Weight, wind | Who finds it |
|---:|---:|---:|---:|---|
| 1 | 2 | 1/6 | 1/6 | who stays |
| 1 | 3 | 1/6 | 1/6 | who stays |
| 2 | 3 | 1/3 | 1/6 | who changes |
| 3 | 2 | 1/3 | 1/6 | who changes |
| 2 | 2 | 0 | 1/6 | struck out |
| 3 | 3 | 0 | 1/6 | struck out |

With the keeper he should change. Staying finds the medal with $\frac16+\frac16=\frac13$, changing with $\frac13+\frac13=\frac23$. With the wind it is all the same. The two cases in which the medal came to light do not agree with what he sees. The other four have equal weights, and in two of them changing is right, so the chance is $\frac12$. The keeper had to avoid the medal, and so her door tells something about the third one. The door of the wind does not. With a new fact, ask also how it came to you.

*Lids in the dark.* The mean is $4\cdot\frac14=1$ in both ways, for the sum does not care whether the jars depend on each other. All the rest is different. The first way has $24$ equally likely cases, the second $4^4=256$.

| Right lids | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| First way, of 24 | 9 | 8 | 6 | 0 | 1 |
| Second way, of 256 | 81 | 108 | 54 | 12 | 1 |

No right lid: $\frac9{24}=0.375$ in the first way, $\frac{81}{256}\approx0.316$ in the second. Exactly three can't happen in the first way, because the fourth lid then has only its own jar left. In the second way it can.

*The bottle top.* Your share is your own, and nobody has an answer for it. With $100$ throws the bound says: it is wrong by $0.1$ or more with a chance of at most $\frac14$.
:::

::: {.answers}
**Answers.**

**1.** Of the four cases HH, HT, TH, TT three agree with the first sentence, and one of them has two heads: $\frac13$. Only HH and HT agree with the second sentence: $\frac12$.

**2.** The second die must miss one number, the third die two. $\frac{6\cdot5\cdot4}{6^3}=\frac{120}{216}=\frac59$.

**3.** The numbers $1$ to $6$ stand on $1,3,5,7,9,11$ of the $36$ squares. The mean is $\frac{1\cdot1+2\cdot3+3\cdot5+4\cdot7+5\cdot9+6\cdot11}{36}=\frac{161}{36}$, about $4.47$.

**4.** Before rain the needles are independent, so there both fall with the chance $0.9\cdot0.9$. Before no rain it is $0.2\cdot0.2$. The road through rain weighs $0.1\cdot0.9\cdot0.9=0.081$, the other one $0.9\cdot0.2\cdot0.2=0.036$. So the chance of rain is $\frac{0.081}{0.117}=\frac9{13}$, about $0.69$. (Among all evenings together the needles are not independent: each falls with the chance $0.27$, both with $0.117$, and $0.27\cdot0.27$ is only about $0.073$.) A copy adds nothing new, and with it the chance stays at $\frac13$.

**5.** H weighs $\frac12$, TH weighs $\frac14$, TTH and TTT weigh $\frac18$ each. The mean is $1\cdot\frac12+2\cdot\frac14+3\cdot\frac14=1.75$ throws. Heads: at most one, with the chance $\frac78$, so the mean is $\frac78$. Tails: $1\cdot\frac14+2\cdot\frac18+3\cdot\frac18=\frac78$. So on average he has as many heads as tails, and the trick does not work. In half of the cases he has one head more. TH is a draw, TTH leaves him one behind, and TTT three.

**6.** Markov: at most $\frac15$. Chebyshev: at least five means at least $4$ standard deviations from the mean, so at most $\frac1{16}$. The true chance, which we calculated by computer, is about $0.004$.

**7.** $3\left(1+\frac12+\frac13\right)=5.5$ packets. Three are enough with $\frac{3\cdot2\cdot1}{27}=\frac29$.

**8.** Yes. Give out the scarves by coins. One club has a single colour with the chance $\frac28=\frac14$, so the mean number of such clubs is $4\cdot\frac14=1$. That is not less than $1$, and yet it is enough here: if all people wear red, there are four such clubs, which is more than the mean. So another way of giving them out must lie below the mean, and that means at $0$.
:::

## The notebook of the chapter

| Idea | What it says | When to take care |
|---|---|---|
| Weights | All outcomes together weigh 1, and an event weighs what its outcomes weigh | Count only if the outcomes weigh the same |
| New fact | Strike out what does not agree, and divide by the rest | Rain after a fall is another question than a fall before rain |
| Bayes' rule | One end of the road, divided by all ends that agree | How rare is the thing itself? |
| Independent | The chance of both is the product | To test the pairs is not enough |
| Expectation | Weight times value, added up | It need not be a value that can come |
| Sum of expectations | The means add, always | Products need independence |
| Variance | Mean of the squared deviations | It adds for independent sums |
| Markov, Chebyshev | Bounds that hold for every distribution | They are bounds, and the truth can be far below |
| Pairs of birthdays | 23 guests have 253 pairs | A shared day is not the same as *my* day |
| Waiting and full sets | 1/q trials, and n(1 + 1/2 + ... + 1/n) for a full set | After a long wait the next packet is no better |
| A mean below 1 | Then a case with 0 exists | A mean above 1 says nothing. And a plan that is only proved may be easy to find |

::: {.verse}
**A Medal, Less a Tenth**

| They sent a medal up the hill
|     Because the day was dry.
| She thanked them, took a saw, and still
|     She told the mayor why:
|
| "One day is dry, or it is wet.
|     It can't be one in ten.
| A hundred days are better yet,
|     So come and ask me then.
|
| I'll count the days when I have said
|     One chance in ten for rain.
| If ten or so are wet, go ahead
|     And send the slice again."
:::

## The next door

All Sunday Oliver sat on the harbour wall with a plan of the head table on his knees and checked it. The clubs of the cook needed no check. This was the other plan, the one made by coins, and it had no pattern that could help him. The method was right: take a group of seven, look whether all pairs have the same topic, take the next. From eight in the morning until four in the afternoon, at one group per second, he did $28800$ groups. That is not quite an eighth of the $245157$. The breakfast had been over since yesterday, but he wanted to know.

| Guests | Groups of seven | At one per second |
|---:|---:|---|
| 10 | 120 | 2 minutes |
| 23 | 245157 | 68 hours |
| 40 | 18643560 | 216 days |
| 60 | 386206920 | 12 years |

(The times are rounded.) Nothing in this method is wrong, and nothing in it gets harder. There is only more and more of it.

![Figure 5. The road through the chapter.](figs/05-en.svg)

Alice came down the hill to fetch him. On the quay stood the harbour pilot with a chart under his arm. He wanted to call at each of his islands once and be home by nightfall, and he had a method for finding the shortest round: try them all. That is a correct method too. He had begun with it at noon, and behind him, one after another, the lamps were being lit.

![Figure 6. The pilot's islands, and one round of many. The sun does not wait until he has compared them all.](figs/06-en.svg)

A method is right. Does it also finish before dark?
