---
title: The Lots Do Not Go Back
form: 2
quote: "I walked at the back and saw nothing but the coat in front of me. It was a lovely procession."
by: "The bearer of the seventh handle"
---

Once a year the crown goes for a walk. It rides through the town on a small litter with seven handles, three on each side and one at the back. Seven people carry it, and they are drawn from the great urn with its 500 lots. This time the clerk of the urn puts nothing back. She stirs, draws one lot after the other into the same hand until she has seven, and lays them on the table in a row. The first lot gets the first handle, and so on to the seventh. Nobody can be drawn twice, because nobody can walk in two places.

Before the draw, each street may hang its lantern or its flag on one of the handles. If the bearer of that handle comes from the street, everybody there gets free soup afterwards.

Lantern Street has ten lots in the urn, and it had two advisers.

"Take the first handle," said Oliver. "Now all our ten lots are still inside. Who knows how many are left when she comes to the seventh?"

"Take the seventh," said Alice. "By then six lots are gone, and they are most likely strangers. There will be fewer people in our way."

Both of them were sure, and they bet the washing-up on it. The street hung up two lanterns to keep the peace, one at the front and one at the back. The clerk looked at the lanterns, and since it was still before lunch, she fetched the teacup.

![Figure 1. The litter from above. Lantern Street has hung a lantern on handle 1 and another on handle 7.](figs/01-en.svg)

## A cup with eight lots

There are eight lots in the cup this time. Three of them have a lantern, and five belong to strangers. We draw two, and nothing goes back. How many lanterns do we get?

If we only want to know the number, the order in the hand does not matter. Each pair of two different lots is a possible handful. For the first lot there are 8 choices and for the second 7, which makes 56 rows, and each handful has been counted in both of its orders. So there are 28 handfuls. The cup has been stirred and nobody looks, and so we give the same weight to all 28. That is the model.

Now count. For a handful with one lantern we choose one of 3 lanterns and one of 5 strangers, and that can be done in 15 ways.

| Lanterns in the hand | Choose the lanterns | Choose the strangers | Handfuls |
|---:|---:|---:|---:|
| 0 | 1 | 10 | 10 |
| 1 | 3 | 5 | 15 |
| 2 | 3 | 1 | 3 |
| **Sum** | | | **28** |

![Figure 2. The 28 handfuls of two lots. Each square is one handful, and its colour tells the number of lanterns.](figs/02-en.svg)

It goes the same way in every urn. Let there be $N$ lots, $K$ of them with a lantern, and let the hand take $n$. If $X$ is the number of lanterns in the hand, then

$$\mathbb{P}(X=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}$$

This is the **hypergeometric distribution** $\operatorname{Hyp}(N,K,n)$. The name is longer than the idea. In a geometric law each line is the line before it multiplied by one fixed number. Here there is a multiplier too, but it changes from line to line.

For the seven bearers we put in 500, 10 and 7:

| Bearers from Lantern Street | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Chance | 0.8674 | 0.1254 | 0.0070 | 0.0002 |

In about 867 of 1000 such processions, the street would only stand at the edge and wave.

## The first or the seventh?

For the bet the order does matter, so let us go back to the 56 rows of the cup. All of them have the same weight.

| | Second lot has a lantern | Second lot is a stranger | Sum |
|---|---:|---:|---:|
| First lot has a lantern | $3\cdot2=6$ | $3\cdot5=15$ | 21 |
| First lot is a stranger | $5\cdot3=15$ | $5\cdot4=20$ | 35 |
| **Sum** | **21** | **35** | **56** |

The first lot has a lantern in 21 rows, and so has the second. Both times the chance is $\frac{21}{56}=\frac38$. Oliver's worry can be seen in the table: after a lantern, only 2 lanterns are left for 7 places. So can Alice's hope: after a stranger, there are 3 for 7 places. The good case and the bad case balance exactly.

![Figure 3. The 56 rows. Orange on the left means a lantern as the first lot, and orange on the right a lantern as the second. The empty squares would need the same lot twice.](figs/03-en.svg)

We can see this without counting. Take all possible rows of seven lots and let the first and the seventh lot change places in each of them. Each row turns into a row, and no row is lost. So there are just as many rows with a lantern at the end as at the front. With the great urn, each handle has the chance $\frac{10}{500}=\frac1{50}$, the first as well as the last.

That holds as long as nobody has looked. If the first lot is already on the table and shows a lantern, then the second handle has only $\frac9{499}$ left. The places are equal, but they are not independent.

::: {.verse}
**The Seventh Handle**

| The first in the row said: the full urn for me!
|     The last said: the strangers have gone.
| They argued as long as a quarrel can be
|     And neither had anything won.
|
| For lay the lots forwards or lay the lots back,
|     The rows are the very same rows,
| And nobody knows, for the urn is pitch-black,
|     Which end gets the lantern that glows.
:::

## The mean does not mind

How many bearers does Lantern Street send on average? Each handle brings one of them with the chance $\frac1{50}$, so its mean is $\frac1{50}$, and seven handles make $\frac7{50}=0.14$. But the handles are not independent. May we add all the same? We may. The mean of a sum is the sum of the means, whether the parts agree with each other or not. The cup can be used as a test: two places with $\frac38$ each give $\frac34$, and the first table says that 28 handfuls hold $15\cdot1+3\cdot2=21$ lanterns, which is $\frac34$ for each handful.

So the mean is $n\frac KN$, exactly the same as if every lot went back. Does it make no difference at all, then? We compare the two ways in the cup.

| Lanterns in two draws | 0 | 1 | 2 | Mean | Variance |
|---|---:|---:|---:|---:|---:|
| Each lot goes back | 0.391 | 0.469 | 0.141 | 0.75 | 0.469 |
| The lots stay outside | 0.357 | 0.536 | 0.107 | 0.75 | 0.402 |

If the lots stay outside, the middle gets more and both ends get less. A lantern in the hand is missing in the cup, and that makes another one less likely. A stranger in the hand makes a lantern more likely. The draws correct each other, and the number stays closer to its mean.

![Figure 4. Two draws from the cup. The dark bars belong to the lots that stay outside.](figs/04-en.svg)

How much closer? This can be found with a trick and almost no calculation. Write $p=\frac KN$. One draw alone has the variance $p(1-p)$, and when lots go back, these simply add up to $np(1-p)$. When they stay outside, each pair of places gives an extra term, because the two places influence each other. We may exchange places, so this term is the same number $c$ for all pairs, however many lots are drawn. There are $n(n-1)$ pairs, if we count each in both orders:

$$\operatorname{Var}(X)=np(1-p)+n(n-1)\,c$$

What is $c$? Let the hand take the whole urn, $n=N$. Then it holds all $K$ lanterns for certain, and a number that is certain has the variance 0. So $p(1-p)+(N-1)c=0$, and this gives us $c$. We put it in and get

$$\operatorname{Var}(X)=np(1-p)\,\frac{N-n}{N-1}$$

In the cup the last factor is $\frac{8-2}{8-1}=\frac67$, and indeed $\frac67\cdot0.469\approx0.402$.

![Figure 5. The variance of the number of lanterns in the cup, for one to eight draws. With lots that stay outside it returns to 0, when the cup is empty.](figs/05-en.svg)

## A spoon of soup

For the seven bearers the factor is $\frac{493}{499}\approx0.988$, and one could easily forget it. Six lots more or less are nothing to an urn with 500, and the chances hardly move from draw to draw. The binomial law, which supposes that the lots go back, gives almost the same table:

![Figure 6. The seven bearers, once with the exact law and once with the binomial law as if each lot went back.](figs/06-en.svg)

So people often take the simpler binomial law when the hand takes only a small part of the urn. If the urn grows, while the share of lanterns and the size of the hand stay the same, the difference melts away.

Something follows from this that few people believe at once. Suppose we want to know which share of a town likes raisins in its soup, and in truth it is one half. We draw some people as we drew the bearers and ask them. The share in our sample has a standard deviation, and it can be calculated from the formula above.

| People in the town | Standard deviation, 100 asked | Standard deviation, 400 asked |
|---:|---:|---:|
| 500 | 0.0448 | 0.0112 |
| 5000 | 0.0495 | 0.0240 |
| 5,000,000 | 0.0500 | 0.0250 |

From the second line to the third the town becomes a thousand times larger, and the numbers hardly change. But whoever asks 400 people instead of 100 halves the error, or does even better. It is the number of the people asked that counts, not the part of the town. Only if we ask a good part of the town, like 400 of 500, does its size help.

![Figure 7. One standard deviation to both sides of one half, for three towns and two samples.](figs/07-en.svg)

All this needs a well stirred urn. If the last street to come throws its lots on top and nobody stirs, the handful comes from the top, and no formula of this tale is worth anything.

The procession was solemn. Neither of the two lanterns had won: a retired postman held the first handle, and the seventh belonged to a very tall lady from Bridge Street. But the fourth handle, where no lantern hung, was carried by a girl from Lantern Street, and on the cushion under the crown Euclid the cat lay asleep and made all seven sweat. Alice and Oliver washed up together. Then there was soup, and the cook tasted it, one spoon from the great pot.

## The road so far

![Figure 8. The steps of this tale, from the handful to the spoon.](figs/08-en.svg)

::: {.verse}
**The Spoon**

| The cook has a pot for a family of three,
|     The cook has a pot for the town.
| She stirs, takes a spoon, and she tastes it, and she
|     Puts the very same spoon again down.
|
| She knows just as much from the pot like a lake
|     As she knows from the one like a cup,
| If she stirs it as well, for the taste she will take
|     Is as big as the spoon that comes up.
:::

On the way home the clerk was in a hurry. The people of the town write letters to their king, and the post comes each morning. Each of the 500 writes very seldom, and nobody tells the others about it. She hangs each letter on a hook of its own, and wants to know how many hooks she will need. Must she know all about the 500, or is one number enough?

## The mathematical secret

> **Hypergeometric law.** In an urn with $N$ lots, $K$ are marked. We draw $n$ lots, and none goes back. All sets of $n$ lots have the same chance. The number $X$ of marked lots drawn has the law $\operatorname{Hyp}(N,K,n)$. For $k=0,1,\dots,n$
>
> $$\mathbb{P}(X=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}$$
>
> **All places are equal.** The lot in each fixed place of the draw is marked with the chance $p=\dfrac KN$.
>
> **Mean and variance.** For $N\ge2$
>
> $$\mathbb{E}[X]=np,\qquad \operatorname{Var}(X)=np(1-p)\,\frac{N-n}{N-1}$$
>
> **Large urn.** Keep $n$ and $k$ fixed, and let $N$ grow so that $\dfrac KN$ tends to $p$. Then $\mathbb{P}(X=k)$ tends to the binomial chance $\binom nk p^k(1-p)^{n-k}$.

How to read the signs: $\binom Nn$ is the number of handfuls of $n$ lots from $N$, and $\binom ab=0$ if $b$ is larger than $a$, because nobody can take five lots out of three. The statement about the large urn is taken on trust here. One writes the chance as a product of $n$ fractions, and each of them tends to $p$ or to $1-p$. The handbook does it line by line.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Hypergeometric law | One handful from the cup, nothing goes back | Count marked lots in a sample |
| All places are equal | Exchange the first lot and the seventh in each row | Not to fight for the first handle |
| The mean does not mind | Seven handles with $\frac1{50}$ each | Add means without independence |
| Factor $\frac{N-n}{N-1}$ | The whole urn in the hand leaves nothing to chance | See when draws without return are closer to the mean |
| The spoon and the pot | A small and a large pot, the same spoon | Know that the size of the sample counts |

## Think about it

1. Of 6 women and 4 men a group of 4 is drawn by lot. What is the chance that exactly 2 women are in it, and how many women are in it on average?
2. Someone draws all 500 lots of the great urn and lays them in a row. What is the chance that the very last lot belongs to Lantern Street?
3. A teacher asks 10 of the 30 children in her class, drawn by lot, about the next trip. By which factor is the variance of the number of "yes" smaller than if each child could be drawn again?

::: {.answers}
**Answers.** 1. There are $\binom{10}4=210$ groups, and $\binom62\binom42=15\cdot6=90$ of them have two women. The chance is $\frac{90}{210}=\frac37$, and the mean is $4\cdot\frac6{10}=2.4$. 2. Again $\frac{10}{500}=\frac1{50}$. All places are equal, and the last one is no exception. 3. By the factor $\frac{30-10}{30-1}=\frac{20}{29}\approx0.69$, so the variance is smaller by almost a third.
:::

## History notes

**President for a day.** Aristotle's book on the constitution of Athens describes an office that was given by lot. It lasted one night and one day, and nobody could hold it twice. Whoever held it kept the keys of the sanctuaries with the treasures and records of the state, and also the public seal. The council of Athens had five hundred members, fifty from each of ten tribes. The fifty of one tribe were on duty together for 35 or 36 days, and the president came from among them. So in each such period at least fourteen of the fifty never had the keys.

*Source: Aristotle, "The Athenian Constitution", parts 43 and 44, translated by F. G. Kenyon, The Internet Classics Archive.*

**Eight cups of tea.** In 1935 the statistician Ronald Fisher opened a chapter with a lady who says she can taste whether the milk or the tea was first in the cup. She is given eight cups in a random order, four of each kind, and she knows that there are four. There are 70 ways to choose four cups of eight. If she only guesses, the number of her right cups has the law $\operatorname{Hyp}(8,4,4)$. All four are right in one case of 70, and exactly three in 16 cases of 70. Fisher was satisfied with four right cups, but not with three.

*Source: R. A. Fisher, "The Design of Experiments", chapter II, Oliver and Boyd, Edinburgh, first edition 1935.*
