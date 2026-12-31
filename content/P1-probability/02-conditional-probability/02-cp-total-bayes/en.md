---
title: A Yellow Cab, Probably
form: 2
quote: "I never said that I was right. I said that I was sure."
by: "The baker, a witness, to the judge"
---

There had been forty-one tulips in the flower bed in front of the court, and since last night there were thirty-eight. Across the bed ran the track of a wheel. The judge of small matters, who counts his tulips every morning, opened a file at once. The penalty was fixed, as it is for everything in this town: the company whose cab had done it must wash the plates after the summer lunch of the court.

And there was a witness. The baker had stood at the corner in the thick fog and had seen a cab turn round in the tulips. "It was yellow," he said, "I am sure." The judge knew from experience that people who are sure must be measured. So last autumn, when there was fog every evening, he had tested the baker for a whole week at the same corner, and had compared his answers with the register. Of five yellow cabs he had called four yellow, of five blue ones he had called four blue, and so it went on. The baker is right four times of five, with either colour.

Four times of five, thought Oliver, so it was a yellow cab with the chance $\frac45$. He was already writing the bill to the Yellow Company. Perhaps you would have done the same. Its director had rolled up his sleeves.

## A hundred evenings

Alice asked how often the baker says yellow when the cab is blue. "One time in five," said the judge, "I have just told you." Yes, said Alice, but how many blue cabs are there?

There are ninety. The town has 100 cabs, 10 yellow and 90 blue, and as in the last tale we assume that each of them was equally likely to come by. Now imagine this evening a hundred times, each time with another cab. The baker stands at his corner and calls.

| The cab | How many | He says yellow | He says blue |
|---|---:|---:|---:|
| Yellow | 10 | 8 | 2 |
| Blue | 90 | 18 | 72 |
| Together | 100 | 26 | 74 |

Of the ten yellow cabs he knows four fifths, that is $8$. Of the ninety blue ones he calls one fifth yellow, and that is $18$.

![Figure 1. A hundred evenings. A cab in an orange frame is one that the baker calls yellow.](figs/01-en.svg)

We know that he said yellow. So the ruler goes through all evenings on which he said blue, and $26$ are left. On $8$ of them the cab was yellow, on $18$ it was blue. Given that the baker says yellow, the cab is yellow with the chance

$$\frac8{26}=\frac4{13}\approx0.31.$$

It was probably a blue one all the same.

![Figure 2. The 26 evenings on which he says yellow, and what drove by.](figs/02-en.svg)

## Where did the four fifths go?

Has the baker become worse? No. He is right on $8+72=80$ evenings of a hundred, exactly as the judge has measured. But the two answers are not equally good. When he says blue, he is right $72$ times of $74$. When he says yellow, he is right $8$ times of $26$. Yellow cabs are rare here, so there are few that he can call rightly, and there are many blue ones about which he can be mistaken.

Oliver had read a number backwards, like the poster in the last tale. The $\frac45$ is the chance that he says yellow, given that the cab is yellow. What the judge wants is the chance that the cab is yellow, given that he says so.

::: {.verse}
**The Call at the Corner**

| Ten yellow cabs roll through the grey,
|     And eight he calls by name.
| Then ninety blue ones come that way,
|     And some he calls the same.
|
| One time in five he gets it wrong,
|     And ninety make a crowd,
| So eighteen blue ones roll along
|     And hear his "Yellow!" loud.
:::

And the baker was not useless either. Before he spoke, the chance of yellow was $\frac1{10}$, and now it is about $0.31$. One man in the fog has made it three times as large. It is only that three times a small number is still small.

## Along the branches

The table counts cabs. One can do the same with chances. Draw a tree. First the cab comes, then the baker calls, and on each branch stands its chance. On the second branches these are chances with a condition: given yellow he says yellow with $\frac45$, given blue with $\frac15$.

![Figure 3. The tree. Multiply along a branch, and add the ends that you want.](figs/03-en.svg)

To get to the end of a branch, one multiplies. Of all evenings $\frac1{10}$ have a yellow cab, and of these he calls $\frac45$ yellow, so both together have the chance $\frac1{10}\cdot\frac45=\frac8{100}$.

This is the **multiplication rule**, and it is not new. Let $A$ be "the cab is yellow" and $B$ "he says yellow". The last tale divided what is left by the weight of the condition, and here the condition is $A$:

$$\mathbb P(B\mid A)=\frac{\mathbb P(A\cap B)}{\mathbb P(A)}.$$

Multiply both sides by $\mathbb P(A)$. The fraction disappears, and $\mathbb P(A)\,\mathbb P(B\mid A)=\mathbb P(A\cap B)$ is left.

How often does he say yellow at all? Two branches lead there, and they do not overlap, because no cab is yellow and blue. So one adds:

$$\frac1{10}\cdot\frac45+\frac9{10}\cdot\frac15=\frac8{100}+\frac{18}{100}=\frac{26}{100}.$$

This is the **rule of total probability**: divide everything into cases that do not overlap and leave nothing out, find the chance in each case, and add. There may be three cases or twenty, or an endless list such as "the first six comes at throw $1$, at throw $2$, at throw $3$" and so on.

![Figure 4. All evenings as a square with the side 1. The width is the colour, the height is what he says. In the strong colours he says yellow, 0.08 and 0.18. In the pale ones he says blue.](figs/04-en.svg)

And now the question can be turned round. The judge wants $\mathbb P(A\mid B)$, the chance of yellow, given his word. This time the condition is $B$, so one divides by $\mathbb P(B)$:

$$\mathbb P(A\mid B)=\frac{\mathbb P(A\cap B)}{\mathbb P(B)}=\frac{\mathbb P(A)\,\mathbb P(B\mid A)}{\mathbb P(B)}.$$

On the top the multiplication rule has been used, nothing else. This is the **rule of Bayes**. For the baker the top is $0.1\cdot0.8=0.08$, one end of a branch. The bottom is $0.26$, the sum of the two ends. And $\frac{0.08}{0.26}=\frac4{13}$, as in the table. Whoever wants to use the rule needs only numbers that can be found out beforehand: how many cabs are yellow, and how often the baker says yellow for each colour. The bottom is calculated from them. The $\frac1{10}$ is called the prior probability, the chance before the evidence. The $\frac4{13}$ is the posterior probability, the chance after it.

## In another town the baker is right

Whoever answers $\frac45$ has forgotten the $\frac1{10}$. But is $\frac45$ never the answer? Let the same baker stand in other towns.

| Yellow cabs of 100 | He says yellow, and it is | He says yellow, and it is blue | Chance of yellow, given his word |
|---:|---:|---:|---:|
| 1 | 0.8 | 19.8 | about 0.04 |
| 10 | 8 | 18 | about 0.31 |
| 20 | 16 | 16 | 1/2 |
| 50 | 40 | 10 | 4/5 |

In a town with as many yellow cabs as blue ones Oliver would be right.

![Figure 5. One witness in four towns. The thin bar is the chance before he speaks, the thick one the chance after.](figs/05-en.svg)

## Another witness

On Thursday the lamplighter came to the court too. He had seen nothing at all, for on the evening of the tulips he had been in bed with a cold. But he stands on his ladder in every other fog, and so the judge had measured him as well. Of ten yellow cabs he calls nine yellow, which is better than the baker. But fog and lamplight make everything a little yellow, and of ten blue cabs he calls three yellow. Suppose that some other evening he is the only witness, and he says yellow. What is his word worth? Take a pencil. The steps are the same for every witness.

| Step | Question | Yellow | Blue |
|---|---|---:|---:|
| 1 | How many are there, before anybody speaks? | 10 | 90 |
| 2 | How often does this kind make him say yellow? | 9/10 | 3/10 |
| 3 | Multiply | 9 | 27 |
| 4 | Divide by the sum, 9 + 27 = 36 | 9/36 = 1/4 | 27/36 = 3/4 |

He knows more yellow cabs than the baker, and yet his word counts for less, $\frac14$ and not $0.31$. The second number in step 2 matters as much as the first: a man who says yellow to many things does not tell us much when he says yellow.

![Figure 6. What the word "yellow" is worth from each of the two witnesses. The numbers count evenings, out of a hundred.](figs/06-en.svg)

The same four steps are done every day in places where more is at stake than tulips. A test looks for a rare illness. Of 1,000 people 20 have it, and the test finds $95$ of a hundred of these. Of the healthy ones it reports $5$ of a hundred by mistake. Then $19$ ill people get a report, and $49$ healthy ones do. Whoever gets a report is ill with the chance $\frac{19}{68}\approx0.28$. So one does not stop here, but makes a second test. The test itself is good: of the $932$ people without a report only one is ill.

![Figure 7. The same sum with 1,000 people and a test.](figs/07-en.svg)

## The road so far

![Figure 8. From a witness to a chance.](figs/08-en.svg)

The judge had the four steps written on the inside of the lid of his desk, where he sees them whenever he looks for his hammer:

::: {.verse}
**For Every Witness**

| First ask how many cabs there are
|     Of each, before he came.
| Then ask how often such a car
|     Would make him say the same.
|
| Then multiply for either kind,
|     And add. Then, last of all,
| Divide the yellow part, to find
|     How far to trust his call.
:::

The judgement was read out on Friday. After the lunch there were $26$ plates, one for each evening on which the baker would say yellow. The Blue Company washed $18$ and the Yellow Company $8$, and both complained, from which the judge concluded that he had been just. Who had really driven through the tulips nobody ever learnt.

During the washing-up the baker looked out of the window. The lamp of the hotel was on, and on the wall below it sat the cat. "Whenever the cat sits there, the lamp is on," he said, "I am sure." Has the one anything to do with the other, and how would one find out?

## The mathematical secret

> **Multiplication rule:** if $\mathbb P(A)>0$, then $\mathbb P(A\cap B)=\mathbb P(A)\,\mathbb P(B\mid A)$.
>
> **Total probability:** let $A_1,A_2,\dots$ be finitely many or countably many events that do not overlap and together contain all cases, each with a chance larger than $0$. Then $\mathbb P(B)=\mathbb P(A_1)\,\mathbb P(B\mid A_1)+\mathbb P(A_2)\,\mathbb P(B\mid A_2)+\cdots$ for each event $B$.
>
> **Rule of Bayes:** if also $\mathbb P(B)>0$, then $\mathbb P(A_i\mid B)=\dfrac{\mathbb P(A_i)\,\mathbb P(B\mid A_i)}{\mathbb P(B)}$ for each of the cases $A_i$.

Read the last rule from right to left. $\mathbb P(A_i)$ is how sure one was before, $\mathbb P(B\mid A_i)$ how well this case explains what one has seen, and $\mathbb P(B)$ is the sum over all cases from the rule before. "Countably many" means that one can number them, $1,2,3$ and so on, also without an end. The cases need a chance larger than $0$ because one cannot divide by $0$. A case with the chance $0$ adds nothing and can be left out.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Multiplication rule | A walk along one branch of the tree | The chance that two things both happen |
| Total probability | Two branches that both end in "Yellow!" | A chance that has several ways |
| Rule of Bayes | 8 plates for yellow and 18 for blue | Turn the question round |
| The chance before | The same baker in four towns | Not to forget how rare a thing is |
| Four steps | The lid of the judge's desk | Every witness, every test |

## Think about it

1. On a foggy evening in June somebody drives over the roses, and this time the postwoman is the only witness. Of ten yellow cabs she calls seven yellow, and of ten blue ones she calls one yellow. She says that the cab was yellow. What is the chance that it was? Is her word worth more than that of the lamplighter?
2. When the baker says blue, he is nearly always right. Why is that no praise for his eyes?
3. What would the baker's word be worth in a town that has no yellow cabs at all? What does the rule say, and what do you say?

::: {.answers}
**Answers.** 1. There are 10 and 90 cabs. Seven yellow and nine blue ones make her say yellow, so the chance is $\frac7{16}\approx0.44$. Her word is worth more, although she misses more yellow cabs than he does, because she rarely calls a blue one yellow. 2. Of a hundred cabs ninety are blue. Somebody who always says blue, with his eyes shut, is right nine times of ten. The baker's word raises that to $\frac{72}{74}\approx0.97$. 3. Step 1 has the number $0$, and $0$ times anything is $0$. The chance stays $0$, whatever he says. If one hears "yellow" there from many good witnesses, one should doubt that the $0$ was right. The rule never doubts it.
:::

## History notes

**A paper from a drawer.** Thomas Bayes was a minister in Tunbridge Wells in England and died in 1761. The rule that has his name was not printed while he lived. Richard Price, a friend, found an essay "among the papers of our deceased friend Mr Bayes" and sent it to the Royal Society, because in his opinion it had "great merit". It asks how one can judge the chance of an event from the number of times that it has happened and failed. It was printed in 1764.

*Source: J. J. O'Connor and E. F. Robertson, "Thomas Bayes", MacTutor.*

**The cab in the laboratory.** Psychologists have put a question about a cab to hundreds of people. There $85$ of a hundred cabs are green and $15$ blue, and a witness who is right $80$ times of a hundred says blue. The answer is $\frac{12}{12+17}\approx0.41$. In a study of 1981 students were asked to think aloud. One found that the two numbers were things "that you can't really put together". Another started from the $80$ per cent and came to "about three-quarters".

*Source: A. D. Well and others, "Probability Estimation and the Use and Neglect of Base-Rate Information", Technical Report, 1981, ERIC ED286759.*
