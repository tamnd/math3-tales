---
title: Raisins and Shooting Stars
form: 2
quote: "I got five raisins because I sat up straight."
by: "The sister of the child without any"
---

An angry letter deserves a careful answer. Someone had found no raisin in his piece of the crown cake, and his sister had found five. So Alice and Oliver baked the same cake once more, with 100 raisins, and this time they stirred until the spoon bent. They cut the cake into 50 equal pieces, ten by five, and armed themselves with toothpicks.

"100 raisins in 50 pieces," said Oliver, "that is two in each. If we stir really well, it comes out even."

![Figure 1. The second cake, cut into 50 pieces. Each dot is a raisin.](figs/01-en.svg)

It did not come out even. Six pieces had no raisin at all, and in one piece there were six. Had they still not stirred enough?

## Who writes to a piece of cake?

Take one piece and forget the others. A raisin is somewhere in the cake, and we assume that good stirring gives it the same chance for each piece. So it is in our piece with the chance $\frac1{50}$. We also assume that no raisin pays attention to the others. Then we have 100 independent trials with a small chance, and the mean is $100\cdot\frac1{50}=2$.

That is the post of the last tale. The piece of cake is the lot house, the raisins are the people, and each of them comes only seldom. So the number of raisins in our piece has nearly the law $\operatorname{Poisson}(2)$. A piece stays empty with the chance $e^{-2}\approx0.135$. With 50 pieces the mean number of empty ones is $50\cdot0.135\approx6.8$, and the other lines can be found in the same way. (The pieces depend on each other: a raisin that lies in one piece is missing in all the others. Here it does not matter, because we only add means.)

| Raisins in the piece | 0 | 1 | 2 | 3 | 4 | 5 or more |
|---|---:|---:|---:|---:|---:|---:|
| Pieces, mean by the law | 6.8 | 13.5 | 13.5 | 9.0 | 4.5 | 2.6 |
| Pieces, counted with toothpicks | 6 | 15 | 12 | 10 | 5 | 2 |

(This cake was thrown by a computer, in a way that can be repeated: the same program always gives the same cake.)

![Figure 2. The 50 pieces, sorted by their raisins. The dark marks show the mean by the law.](figs/02-en.svg)

So a piece without a raisin is not the fault of the cook. Even in a well stirred cake there are usually six or seven of them, give or take a few. And a cake in which each piece has exactly two? That happens with a chance of about $10^{-27}$, a number with 26 zeros after the point before anything else comes. If somebody serves you such a cake, he has put in the raisins with tweezers.

::: {.verse}
**Tweezers**

| If you stir and you stir until everything's fair,
|     Then some have got four and a few have got none.
| The raisins don't look who's already in there,
|     And they don't make up for a thing that is done.
|
| But a cake that has two in each piece, neither more
|     Nor less, though you count it and count it again,
| Was made by a man who stayed up until four
|     With a ruler, some tweezers, a lamp and a pen.
:::

## Six in an hour

In the evening they lay on the flat roof of the lot house and looked at the sky. In August the clerk of the urn counts shooting stars there. Over many years she has found a mean of six in an hour. How many come tonight between ten and eleven?

Now something is missing. With the letters we knew that there are 500 people, and with the cake that there are 100 raisins. But how many stars are there which might fall and do not? Nobody can say. We help ourselves with a knife, and cut the hour.

Take 60 slots of one minute. For a mean of six, a star has to come in each slot with the chance $\frac6{60}=\frac1{10}$. Two in the same minute do not fit into this model, and so we cut finer. With 3600 slots of one second, the chance for each is $\frac6{3600}=\frac1{600}$, and two stars in one second hardly ever happen. If we cut finer and finer, the chance in each slot becomes tiny, the number of slots grows, and the mean stays at six. We know where that leads: to $\operatorname{Poisson}(6)$. So exactly six stars have the chance $e^{-6}\cdot\frac{6^6}{6!}\approx0.161$. The mean itself comes only in about one hour of six.

![Figure 3. One hour and six stars, cut into 12, 30 and 120 slots. In the finest picture, each slot has one star at most.](figs/03-en.svg)

For this we have assumed three things. The chance is the same all through the night. What happens in one slot does not change the chances in the others. And in a very short slot there is one star at most. Points in time that come in this way are called a **Poisson process**. Its only number is the rate $\lambda$, here six in an hour. In two hours the mean is 12, in half an hour it is 3, and in $t$ hours it is $\lambda t$. So the number of stars in $t$ hours has the law $\operatorname{Poisson}(\lambda t)$.

Two pieces of time that do not overlap use different slots. So the number of stars from ten to eleven says nothing about the number from eleven to twelve. But the hour from ten to eleven and the hour from half past ten to half past eleven share thirty minutes. A star in those minutes counts for both, and so these two numbers are not independent.

## Tea for ten minutes

Alice wanted to fetch tea, and that takes ten minutes. What is the chance that she misses nothing? In one-minute slots it is $(\frac9{10})^{10}\approx0.349$. In seconds it is $(\frac{599}{600})^{600}\approx0.368$, and in the end it is $e^{-1}$, because one star is the mean for ten minutes. For $t$ hours the mean is $\lambda t$, and the chance of an empty sky is

$$\mathbb{P}(\text{no star before }t)=e^{-\lambda t}$$

| Minutes | 10 | 20 | 30 | 60 |
|---|---:|---:|---:|---:|
| Chance of an empty sky | 0.368 | 0.135 | 0.050 | 0.002 |

This is the bench from the second tale of the chapter, only with very short mornings. The wait has no memory. Whoever has stared into the dark for half an hour without success is no closer to the next star than somebody who has just climbed up the ladder.

Alice went, and heard Oliver cheer while she was still on the ladder.

What does such a night look like? Oliver had drawn one in the afternoon, from imagination, with 19 stars in four hours. The clerk put her notes of a real night beside it, which had 19 as well.

![Figure 4. Two nights of four hours with 19 shooting stars each. One was drawn from imagination, and one is from the notes of the clerk. Only the place from left to right counts. The height of a star means nothing.](figs/04-en.svg)

The upper one is the invention. Oliver had taken care that no star came too close to another, as if they were being polite. In the lower night two stars come within the same quarter of a minute, and once there is nothing for 34 minutes. Chance makes clumps and holes. To avoid them, the stars would have to know of each other. (This night and the month below were thrown by the computer too.)

## Three crowns in Bridge Street

At the end of the month there was talk on the market. Bridge Street had been king three times in 30 mornings! For a street the mean is only $0.6$. Somebody had seen a man from Bridge Street near the urn, with a parcel.

We calculate. For one street that was chosen before the month began, three crowns or more have the chance $0.0217$, and this happens in one month of 46. That is odd. But nobody had chosen Bridge Street before the month began. It was talked about because it had three crowns, and any other street would have been talked about in the same way.

There are 50 streets. The mean number of streets with three crowns or more is $50\cdot0.0217\approx1.1$ in each month. And the chance that there is at least one such street somewhere in the town is 0.72. (The streets share the same 30 crowns and are not independent. So we may not simply multiply here, and this last number needs a longer count. A computer did it, and we take it on trust.) So in about seven months of ten, some street has its three crowns.

![Figure 5. One month and 50 streets. Each square is a street with the crowns it had.](figs/05-en.svg)

So a rare thing is not rare if one looks in many places and points at the place afterwards. If the talkers want to know more about Bridge Street, they must name it first and then count next month.

## When the raisins stick together

Is there never a reason, then? There is, and we know a first sign to look for: in this law the mean and the variance are equal. In our cake the mean is 2, and the 50 numbers have the variance 1.88. That fits.

Now let Oliver forget to dry the raisins, so that they stick together in lumps of ten. Ten lumps fall into the 50 pieces. The mean is still 2, but about 41 pieces stay empty, and the few others have ten raisins or more. Now the variance. The number of lumps in a piece has the law $\operatorname{Bin}(10,\frac1{50})$, with the variance $10\cdot\frac1{50}\cdot\frac{49}{50}=0.196$. Each lump counts for ten raisins, so all distances from the mean are ten times as large and their squares 100 times. That makes 19.6.

How far may the two numbers differ by chance alone? The computer baked 20,000 well stirred cakes of 100 raisins. In about 97 of 100 cakes the variance lay between 1.2 and 2.8, and it never came near 19.6. If a variance is far above such a range, things have probably come in groups. If it is far below, somebody probably used tweezers.

![Figure 6. A cake with 100 single raisins and a cake with ten lumps of ten. Both have two raisins for each piece in the mean.](figs/06-en.svg)

This test is a sign and not a proof. A very bad fit makes us doubt one of the assumptions, although chance alone can produce one now and then. A good fit does not tell us why it is good. A cake whose raisins were thrown on top of it at the end, one by one and with closed eyes, has the same law as a cake that was stirred.

They wrote to the child: "Dear Sir, in a well stirred cake six or seven pieces of 50 have no raisin. We are sorry that one of them was yours." The clerk read it and said that this was correct, but no comfort. So they put a raisin in the envelope.

## The road so far

![Figure 7. The steps of this tale, from the cake to the 50 streets.](figs/07-en.svg)

::: {.verse}
**The Third Crown**

| Three crowns for one street! "There's a trick," they all say,
|     "For we saw such a man with a parcel, right there!"
| But with fifty streets hoping and one crown a day,
|     There is mostly some street with three crowns for its share.
|
| So name me your street before counting begins,
|     And if it gets three, you may well be impressed.
| But if you first wait to see which of them wins,
|     You have shown that one street of the fifty did best.
:::

By now the basket of the clerk was full to the brim. Everybody had heard that in the lot house they could calculate. How likely is it that I get two sixes? How long until my first fish? How many of the seven will be from our street? She had several laws by now, the letters lay all mixed up, and not one of them said which law it wanted. How can one tell?

## The mathematical secret

> **Things in places.** Throw $n$ things into $m$ places, independently and each place with the same chance. The number of things in one place has the law $\operatorname{Bin}(n,\frac1m)$. If $m$ is large, this is nearly $\operatorname{Poisson}(\frac nm)$.
>
> **Poisson process with the rate $\lambda>0$.** Cut each unit of time into $n$ slots. In each slot an event comes with the chance $\frac\lambda n$, independently of the others. Let $N(t)$ be the number of events up to the time $t>0$, and $T$ the time of the first. As $n\to\infty$,
>
> $$\mathbb{P}(N(t)=k)\to e^{-\lambda t}\,\frac{(\lambda t)^k}{k!},\qquad \mathbb{P}(T>t)\to e^{-\lambda t}$$
>
> The numbers of events in pieces of time that do not overlap are independent.
>
> **Many places.** If something happens in each of $m$ places with the chance $q$, then the mean number of places where it happens is $mq$, whether the places are independent or not.

How to read the signs: the arrow means "tends to". The first limit is the law of rare events from the last tale: up to the time $t$ there are about $nt$ slots, and $nt\cdot\frac\lambda n=\lambda t$ is the mean. The second one is its line for $k=0$. If a slot is cut by the edge of a piece of time, it does not matter, because its chance tends to 0. Chapter 6 looks at the wait $T$ by itself.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Things in places | Raisins in pieces of cake | Count without a list of names |
| Slots | An hour, cut finer and finer | Find a law when only the rate is known |
| Empty sky $e^{-\lambda t}$ | Ten minutes for the tea | The chance that nothing comes for a time |
| Clumps are normal | Two stars at once, then 34 empty minutes | Not to look for a reason in each cluster |
| Many places | 50 streets and one with three crowns | Name the place before counting |
| Mean and variance | Raisins that stick together | Discover groups, but prove no reason |

## Think about it

1. In a long text there is on average one misprint on two pages, as in the model with the slots. What is the chance that four pages in a row have none?
2. In a town with 365 streets, each street has a chance of $\frac1{1000}$ of a power cut on any day. Someone says: "A power cut in a street is so rare that it hardly ever happens in this town." What do you answer?
3. Somebody counts the crumbs under 100 chairs after a feast. The mean is 4, and the variance is 30. Can the crumbs have fallen independently and with equal chances?

::: {.answers}
**Answers.** 1. The mean for four pages is $4\cdot\frac12=2$, so the chance is $e^{-2}\approx0.135$. 2. For one street that is right, since it means about once in three years. But the mean number of cuts in the town is $365\cdot\frac1{1000}=0.365$ on each day, so more than one every three days. 3. That is very hard to believe. For independent crumbs the variance would be near 4. By chance alone it might be 3 or 5, but hardly ever 30. That points to groups: under some chairs there sat somebody who ate a roll.
:::

## History notes

**A map of south London.** In the Second World War many people in London believed that the flying bombs fell in clusters. After the war R. D. Clarke, who worked for an insurance company, published a test on one page. He took 144 square kilometres in the south of the city, cut them into 576 equal squares and counted 537 bombs. By the law of Poisson 226.74 squares should have none, 211.39 one, 98.54 two, 30.62 three and 7.14 four. The count gave 229, 211, 93, 35 and 7, and one square had five or more. Clarke wrote that this closeness lends no support to the belief in clusters.

*Source: R. D. Clarke, "An Application of the Poisson Distribution", Journal of the Institute of Actuaries 72 (1946), page 481.*
