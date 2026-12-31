---
title: Two Things That Know Nothing of Each Other
form: 2
quote: "Both were questioned. The lamp said nothing. The cat said nothing on purpose."
by: "The minutes of the court, page 4"
---

The matter of the Cat against the Hotel was called on Monday at ten. The cat did not appear. She sat on the wall under the big lamp of the hotel, as she often does in the evening, and washed an ear. The baker spoke for her. He said that this cat lights the lamp. Whenever she sits on the wall, it burns, and the hotel has never paid her a fish for it. He asked for one sprat for each evening.

The hotel answered that its lamp is lit by the hotel, when somebody thinks of it. It burns on some evenings and on others it does not. The judge looked from one side to the other and asked for a book.

There is a book. The doorman of the court can see the wall from his chair, and he had written down a hundred summer evenings, each at eight o'clock: is the cat there, is the lamp on? The baker had looked into it before the hearing, and he held it up like a trophy. "On eighteen evenings she sat there and the lamp was on," he said. "Eighteen times! Nobody can call that chance." Oliver nodded. Eighteen is a lot.

## The four fields

Alice asked what had happened on the other evenings.

| | Lamp on | Lamp off | Together |
|---|---:|---:|---:|
| Cat on the wall | 18 | 12 | 30 |
| No cat | 42 | 28 | 70 |
| Together | 60 | 40 | 100 |

One thing was finished at once. "Whenever she sits there, it burns" is not true, for on twelve evenings she sat in the dark. But the eighteen were still there, and the baker held on to them.

So let us do it properly. We open the book at any page, and each of the 100 pages has the same weight. All chances in this matter are chances of such a page. The lamp is on with the chance $\frac{60}{100}=\frac35$. Now somebody whispers that the cat is on the wall on this page. The ruler goes through seventy pages, and $30$ are left. On $18$ of them the lamp is on:

$$\frac{18}{30}=\frac35.$$

It is the same number. The news about the cat has changed nothing.

![Figure 1. The hundred pages of the book. On top the pages with the cat, below them those without her. In each part three fifths are light.](figs/01-en.svg)

It works in the other direction too. The cat sits there on $30$ pages of a hundred. Of the $60$ pages with a burning lamp she is there on $18$, and that is again $\frac3{10}$. If you hear about the lamp, you know no more about the cat than before. In such a case the two events are called **independent**.

And the eighteen evenings? They are what one gets when the two have nothing to say to each other. Thirty evenings with the cat, and three fifths of all evenings with light: three fifths of thirty are eighteen. The baker's proof was the proof of the hotel.

::: {.verse}
**The Evidence of the Lamp**

| Six nights of ten the lamp is bright
|     With Madam Cat upon the wall.
| And when she stays at home at night?
|     Six out of ten. No change at all.
|
| So let her sit, and let it burn.
|     They do not know each other's name.
| Whatever of the one you learn,
|     The other's chances stay the same.
:::

## A rule without a division

The clerk wants one line for his files, and he does not like the word "news". He can have it. The chance of both is the chance of the one times the chance of the other:

$$\mathbb P(A\cap B)=\mathbb P(A)\,\mathbb P(B),\qquad\frac{18}{100}=\frac{60}{100}\cdot\frac{30}{100}.$$

By the multiplication rule of the last tale the chance of both is $\mathbb P(B)\,\mathbb P(A\mid B)$. So the new line says that $\mathbb P(A\mid B)$ is simply $\mathbb P(A)$, as long as $\mathbb P(B)$ is not $0$. The new form is better for three reasons. It does not prefer one of the two. It needs no division. And therefore it also works for things that never happen. On no page of the book did it snow. Snow has the chance $0$, snow and lamp together have the chance $0$, and $0=\frac{60}{100}\cdot0$. So by this rule snow is independent of the lamp, and of everything else. The same is true of a thing with the chance $1$. Who hears what he knew already has learnt nothing.

At home the word means something else. An independent person earns his own bread. Two independent events only leave each other's chances alone.

One must also be careful in winter. The doorman has a winter book.

| Winter | Lamp on | Lamp off | Together |
|---|---:|---:|---:|
| Cat on the wall | 28 | 2 | 30 |
| No cat | 32 | 38 | 70 |
| Together | 60 | 40 | 100 |

Again the lamp is on for $60$ evenings, again the cat is there for $30$. But both together are there on $28$ evenings and not on $18$. In winter the news "the cat is on the wall" lifts the chance of light from $0.6$ to $\frac{28}{30}\approx0.93$. Lamp and cat have not changed, only the weights. So one cannot see in the words that two events are independent, and not from their two single chances. One must know the chance of both.

![Figure 2. Two books as squares with the side 1. The width is the cat, the height is the lamp. In summer the border is one straight line. In winter it has a step.](figs/02-en.svg)

"So in winter she does light it," said the baker. Oliver tried it out. He put the cat on the wall five times while the lamp was off, and nothing went on except the cat. It is the other way round: a burning lamp warms the wall, and in winter the cat goes where it is warm. The book had only shown that the two go together. It cannot show who pulls whom.

## Nothing in common

Oliver now believed that he had understood it. Lamp on and lamp off have nothing in common, he thought, so they are independent.

They never happen together, that is true. But that is the opposite. If you hear that the lamp is on, the chance of "off" falls from $\frac{40}{100}$ to $0$, and no news could say more. The rule sees it at once: the chance of both is $0$, but the product is $\frac{60}{100}\cdot\frac{40}{100}=\frac{24}{100}$.

| | They exclude each other | They are independent |
|---|---|---|
| Can both happen? | never | yes, if both have a chance above 0 |
| What does the one tell about the other? | that it has not happened | nothing |
| The chance of both | 0 | the product |
| Example | lamp on, lamp off | lamp on, cat on the wall |

![Figure 3. What the news does to the chance. The grey bar is before the news, the orange one after it.](figs/03-en.svg)

And what does the absent cat say? On the $70$ pages without her the lamp is on $42$ times, and $\frac{42}{70}=\frac35$. Nothing either. This is no accident of our numbers. If the pages with cat and lamp are the share $\mathbb P(A)$ of all pages with the cat, then the share $1-\mathbb P(A)$ is left there for the lamp that is off, and

$$\mathbb P(B)-\mathbb P(A)\,\mathbb P(B)=\bigl(1-\mathbb P(A)\bigr)\,\mathbb P(B).$$

So if $A$ and $B$ are independent, then "not $A$" and $B$ are independent too. If one field of the table follows the product rule, all four do.

## Three who agree in secret

After the hearing somebody had to carry the cat home, and she scratches. Alice and Oliver each threw a coin. The judge, who likes a complication, looked at three events: Alice has heads, Oliver has heads, and the two coins agree. We assume that all four cases have the same weight $\frac14$.

| Alice, Oliver | Alice has heads | Oliver has heads | They agree |
|---|:---:|:---:|:---:|
| heads, heads | yes | yes | yes |
| heads, tails | yes | no | no |
| tails, heads | no | yes | no |
| tails, tails | no | no | yes |

Each of the three has the chance $\frac12$. Take any two of them, and both together happen in one case of four, $\frac14=\frac12\cdot\frac12$. So each two are independent. If the judge hears only that Alice has heads, he knows nothing about "they agree".

But if he hears that Alice has heads and that Oliver has heads, he knows it all. Three times $\frac12$ would give $\frac18$, and all three together have the chance $\frac14$. Two pieces of news, each of them empty, were a full one together.

![Figure 4. The four cases of the two coins. Each two events meet in one field, and all three meet in the same field.](figs/04-en.svg)

That is why three or more events are called independent only if the product rule holds for each group of them that one can pick: for all pairs, for all triples, and so on. If there are endlessly many, one asks it for each finite group. If this holds, then here too one may replace any of them by its opposite, with the same reason as before.

## Three lamps on the stairs

On the stairs of the court it is dark, and the judge is not young. The builder has hung three lamps there. Each burns on an evening with the chance $0.9$. If they fail independently, one may multiply. All three burn with the chance $0.9\cdot0.9\cdot0.9=0.729$. All three are out with the chance $0.1\cdot0.1\cdot0.1=0.001$, so at least one burns with the chance $0.999$. The builder had written this on his bill: dark on one evening in a thousand.

The doorman's notes said something else. The stairs were dark on one evening in ten.

::: {.verse}
**The Builder's Sum**

| "One lamp may fail, and also two,
|     But hardly three," the builder said.
| He multiplied, as builders do,
|     And went contentedly to bed.
|
| One pipe brought gas to every flame,
|     And someone shut the tap below.
| Three lamps went out, and down he came
|     In darkness, step by step and slow.
:::

All three lamps hang on one gas pipe. When it is shut, and that is the only trouble that they ever have, all three go out together. Each lamp still burns with the chance $0.9$, so nothing was wrong with this number. But "all three are out" now has the chance $0.1$, a hundred times more than on the bill. The mistake was the word "independently", which the builder had not even written down.

![Figure 5. Left, three lamps with a pipe each. Right, three lamps with one pipe. Each single lamp is as good as before.](figs/05-en.svg)

So where does independence come from? There are two ways, and one should always say which one it is.

| | Where it stands | What it needs |
|---|---|---|
| Calculated | the book of evenings, "Alice has heads" and "they agree" | all weights, and then the product rule |
| Assumed | two coins, three lamps with a pipe each | a reason: no common pipe, no common hand |

A book of real evenings is seldom so tidy. If lamp and cat really have nothing to do with each other, there could also be $16$ or $20$ in the field, just by chance. How near such counts come to the true chances is a matter for Chapter 10.

## The road so far

![Figure 6. From a book of evenings to a question that one must ask.](figs/06-en.svg)

The judgement was short. The cat gets no wages. The hotel sent her one sprat all the same, and the clerk wrote down that it came without a cause. The builder had to lay two more pipes.

The judge read all this out with one hand and held his robe closed with the other. It had twenty-four buttons a week ago. Now it has none, and he does not like to be asked. We only heard so much: two dice were in it, and each throw knew nothing of the throw before. How long can one hold out in such a game?

## The mathematical secret

> **Two independent events:** $A$ and $B$ are independent if $\mathbb P(A\cap B)=\mathbb P(A)\,\mathbb P(B)$.
>
> **What it means:** if $\mathbb P(B)>0$, this says the same as $\mathbb P(A\mid B)=\mathbb P(A)$.
>
> **The opposite:** if $A$ and $B$ are independent, then "not $A$" and $B$ are independent too.
>
> **Many events:** a family of events is independent if for each finite group of them the chance of all together is the product of the single chances. It is not enough to test the pairs.
>
> **Take care:** two events that exclude each other and both have a chance above $0$ are never independent.

$\cap$ means that both happen. The definition is a rule for the chances. It says nothing about causes, and it cannot be read from the words alone.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Independent | 18 of 30 and 60 of 100 | News that changes nothing |
| Product rule | A square with one straight border | Test it, or calculate with it |
| Exclude each other | Lamp on, lamp off | The strongest news of all |
| Pairs are not enough | Two coins that agree | Three and more events |
| A common cause | Three lamps on one pipe | Look before you multiply |

## Think about it

1. On an evening it rains with the chance $0.4$, the band plays with the chance $0.5$, and at least one of the two happens with the chance $0.7$. Are they independent?
2. Two dice are thrown. "The first one is even" and "the sum is 7": are they independent? And with the sum 8?
3. Can an event be independent of itself?

::: {.answers}
**Answers.** 1. In $0.4+0.5$ the evenings with both are counted twice, so the chance of both is $0.4+0.5-0.7=0.2$. That is $0.4\cdot0.5$, so they are independent. 2. There are $36$ cases with equal weights. Six have the sum 7, and three of these have an even first die. The chance of both is $\frac3{36}$, and $\frac12\cdot\frac6{36}$ is the same: independent. The sum 8 has five cases, $2+6$, $3+5$, $4+4$, $5+3$ and $6+2$, and again three with an even first die. But $\frac12\cdot\frac5{36}$ is less than $\frac3{36}$: not independent. 3. Then $\mathbb P(A)=\mathbb P(A)\cdot\mathbb P(A)$ must hold. That is true only for the chances $0$ and $1$.
:::

## History notes

**Six numbers in a court.** In 1964 a woman was robbed in Los Angeles, and a couple stood before a jury. The prosecutor called an instructor of mathematics and took six facts from the witnesses, for example a car that was partly yellow and a ponytail. He gave a number to each, multiplied them all, and came to one chance in 12 million. The jury found the couple guilty. In 1968 the Supreme Court of California reversed the judgment against the man. The court found no evidence for any of the six numbers, and "an inadequate proof of the statistical independence of the six factors". It also said that even a correct number would not have answered the question of guilt. Mathematics, the judges wrote, helps in the search for truth, but it "must not cast a spell".

*Source: People v. Collins, 68 Cal.2d 319 (1968), Supreme Court of California, Stanford Law School, scocal.stanford.edu.*
