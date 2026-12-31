---
title: No Cliff out of Smooth Hills
form: 2
quote: "Fourteen parcels have come so far. I now have string for the rest of my life."
by: "Vessolm, to the postman"
---

The sheet on the gate said: *Whoever brings me models without a jump, with one day for all places, and with a cliff in the plan, gets my best scraper.* Vessolm the model maker had signed it, and Oliver read it every time he came by. He wanted the scraper. On the third evening he brought a parcel of his own.

In it was a row of models for a board of 100 centimetres. Up to the place 50 the ground lies at height 0. There a ramp begins, and on day $n$ it is $\frac{20}n$ centimetres long and leads up to a plateau at height 30. On day 1 one still walks 20 centimetres on it, on day 4 only 5, on day 20 a single one. No model has a jump. The plan has a cliff of 30 centimetres: up to 50 the height is 0, and at each place beyond it the height is 30.

![Figure 1. Oliver's ramps on days 1, 4 and 20, and the plan with its cliff.](figs/01-en.svg)

| Gap to the plan (cm) | at 50 | at 51 | at 52 | at 60 |
|---|---:|---:|---:|---:|
| Day 1 | 0 | 28.5 | 27 | 15 |
| Day 4 | 0 | 24 | 18 | 0 |
| Day 20 | 0 | 0 | 0 | 0 |

The cliff is there, and in the last row of the table are only zeros. "The ramp only has to be steep enough and the day late enough," said Oliver, and he held out his hand for the scraper.

## Fifteen centimetres up

Vessolm took the pencil from behind her ear. Any model without a jump, she said, that is at 0 here and at 30 there must be at 15 somewhere on its way (Chapter 6). What does the plan say at that place? It knows only 0 and 30. So the gap at that place is 15 centimetres, on day 20 and on day 2000. Alice found the place at once: it is the middle of the ramp, at $50+\frac{10}n$.

One day for all places would mean this: for each width that one names, also for 10 centimetres, there is one day from which on the gap is less than that width *everywhere*. We call it a **common day**, and its proper name is **uniform convergence** (Tale 14.2). Oliver's ramps do not have it, and it is not his fault. No ramp and no other model without a jump can come nearer than 15 centimetres to a cliff of 30.

![Figure 2. A strip that reaches 10 centimetres up and 10 down from the plan. A curve inside the strip would have to jump from the lower part to the upper one.](figs/02-en.svg)

So the scraper is safe from everybody with a cliff. But a plan can be torn in wilder ways. Its heights can shake faster and faster toward a place and never settle there. For this one needs a reason that does not know what the tear looks like, and it gives the theorem of this chapter:

**If models without a jump have a common day, then their plan has no jump either.** In the words of Chapter 5: if continuous functions converge uniformly, their limit is continuous.

## Three steps

Take a place $c$ on the plan and a second place $x$ close to it. We want to show that the two heights on the plan are close together, for example less than 3 centimetres apart. But about the plan itself we know nothing. We only know the models. So we go down from the plan to a model, along the model, and up again.

| Step | From | To | Why it is less than 1 cm |
|---|---|---|---|
| 1 | plan at $x$ | model at $x$ | the common day |
| 2 | model at $x$ | model at $c$ | this one model has no jump, and $x$ is close enough to $c$ |
| 3 | model at $c$ | plan at $c$ | the common day |

Together that is less than 3 centimetres. If somebody asks for 3 millimetres, each step gets one millimetre. Whatever width is named, a third of it goes to each step.

![Figure 3. From the plan at x down to the model, along the model to c, and up to the plan again.](figs/03-en.svg)

The order in which one chooses things matters here. First comes the day, and it is good for all places. With the day one model is fixed. Only then does one ask how close $x$ must be to $c$, and one asks only this one model.

What happens without a common day? Try it with the board that was scraped down to $x^n$ metres. It has a cliff at the end, $c=1$. On day 22 take $x=0.999$. Step 2 is good, from 0.978 to 1. Step 3 is good too, from 1 to 1. But step 1 goes from 0 on the plan up to 0.978 on the model. So let us wait until day 5000. Now the model is only 0.007 high at this $x$, and step 1 is good. But step 2 has to climb from 0.007 to 1. If we move $x$ closer to the end, to 0.99999, step 2 is good again, from 0.951 to 1, and step 1 is bad again. Whatever mends one step spoils the other. With a common day step 1 is good for all $x$ together, and then only step 2 is left to care for.

::: {.verse}
**Three Short Steps**

| I could not walk along the plan,
|     It might be torn right through.
| So down I went, and then began
|     On plaster, firm and true.
|
| One step went down, one step along,
|     And one went up once more.
| With all three short, what could go wrong?
|     No tear is in the floor.
:::

The theorem also saves work when one reads it backwards. The plan of the scraped board has a cliff, and its models have none. So they have no common day, and one does not need to look for a single latecomer.

## The parcel with the mole

The next parcel came without a sender. In it was the board with the molehill: on day $n$ a hill of half a metre at the place $\frac1n$, and in the plan a flat floor. "No tear in the plan," the note said, "so there must be a common day."

That is the theorem turned round, and turned round it is wrong. Each day the largest gap is half a metre. A common day gives a plan without a tear, but a plan without a tear does not give a common day.

Is there some extra promise under which it does? Two boards have failed, each with its own fault. On the board of the mole the heights do not only sink: at one place the height goes up and later down again. On the scraped board they only sink, but there the plan has a jump. If a board has *neither* fault, and if it has both its ends, there is a common day. This is **Dini's theorem**. Models and plan have no jump, the board is closed, with both ends, and at each place the height only sinks from day to day, or at each place it only rises.

Here is the reason, for a width of 1 centimetre and heights that only sink. Suppose that there is no common day. Then on every day there is a latecomer, a place where the gap is still 1 centimetre or more. Mark all of them on the board. Now we need one thing from Chapter 3. Cut the board into halves. In one half lie the latecomers of infinitely many days. Cut this half again, and go on. The pieces shrink to one place $c$, and as near to $c$ as one likes there are latecomers of later and later days.

But $c$ itself is ready some day, say on day 40. The model of day 40 has no jump and the plan has none, so in a small piece around $c$ the gap is less than 1 centimetre too. The heights only sink toward the plan, so this gap never gets larger again. From day 40 on nobody in this piece is late. But in just this piece there should be latecomers of later days. That is a contradiction. So there is a common day.

![Figure 4. Around c the gap of day 40 is less than the width, and it only shrinks. The latecomers have no place to crowd.](figs/04-en.svg)

## A square root without a root key

The last parcel was thin. It held a rule for the calculator of a school that has keys only for plus, minus, times and half. It should give $\sqrt x$ for all $x$ from 0 to 1. Begin with $p=0$, and every day replace

$$p\quad\text{by}\quad p+\tfrac12\,(x-p^2).$$

| Day | $x=0.04$ | $x=0.25$ | $x=1$ | largest gap on the board |
|---:|---:|---:|---:|---:|
| 1 | 0.020 | 0.125 | 0.500 | 0.500 |
| 2 | 0.040 | 0.242 | 0.875 | 0.259 |
| 4 | 0.077 | 0.406 | 1.000 | 0.134 |
| 8 | 0.136 | 0.493 | 1.000 | 0.068 |
| 16 | 0.187 | 0.500 | 1.000 | 0.034 |

The true roots are 0.2, 0.5 and 1. If $p$ is below the root, then $x-p^2$ is above 0, and $p$ rises. Does it ever rise too far? Since $x-p^2=(\sqrt x-p)(\sqrt x+p)$, the new gap to the root is the old one times a number:

$$\sqrt x-p_{\text{new}}=(\sqrt x-p)\Big(1-\tfrac12(\sqrt x+p)\Big).$$

Both $\sqrt x$ and $p$ are at most 1, so the bracket is between 0 and 1. The gap stays at least 0 and does not grow. So at each $x$ the numbers rise and stay below the root, and they have a limit. At the limit nothing is added any more, so $x-p^2=0$ there, and the limit is $\sqrt x$. Each day's model is a polynomial in $x$, without a jump, and the root has none either. Dini's theorem says that there is a common day. The table says that it comes slowly: after 16 days the gap is still 0.034 at one place. But for each accuracy the school can fix the number of steps before it knows which number will be typed.

![Figure 5. The models of the square root on days 1, 2, 4 and 16. They rise at each place and stay below the root.](figs/05-en.svg)

## The road so far

![Figure 6. From a common day one gets to a plan without a tear. The way back is open only with Dini's extra promises.](figs/06-en.svg)

Vessolm took the sheet off the gate and kept her scraper. Behind it the postman had left one more parcel, small and heavy, with a lump of clay and a sentence: *Weigh me every day, and then weigh the plan.* If the plan gets its unbroken surface from the models, does it get their weight too?

## The mathematical secret

> **Theorem (the limit is continuous).** If each $f_n$ is continuous on $D$ and $f_n\to f$ uniformly on $D$, then $f$ is continuous on $D$.
>
> **Proof in one line.** $|f(x)-f(c)|\le|f(x)-f_N(x)|+|f_N(x)-f_N(c)|+|f_N(c)-f(c)|$. Given $\varepsilon>0$, choose $N$ so that the first and the last term are below $\frac{\varepsilon}3$ for all $x$. Then choose $\delta>0$ so that the middle term is below $\frac{\varepsilon}3$ for all $x$ in $D$ with $|x-c|<\delta$.
>
> **Read backwards.** If all $f_n$ are continuous and $f$ is not, the convergence is not uniform.
>
> **Dini's theorem.** Let $f_n$ and $f$ be continuous on a closed interval $[a,b]$, and let $f_n\to f$ pointwise. If at each $x$ the numbers $f_n(x)$ never increase with $n$, or at each $x$ they never decrease, the convergence is uniform.

The first line of the proof is the walk in three steps, and $\varepsilon$ is the width that somebody names. The sign $\delta$ (delta) says how close $x$ must be to $c$. It may depend on $N$, because $N$ was chosen first. In Dini's theorem each condition is needed. The functions $x^n$ sink on $[0,1]$, but their limit has a jump. On $[0,1)$ the limit is continuous, but the end is missing. The mole on $[0,1]$ has everything except the sinking. And if the models may jump, let $f_n$ be 1 for $0<x<\frac1n$ and 0 at all other places. At each place this sinks to 0, but the largest gap is 1 on every day.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A cliff cannot come in | At height 15 the plan is 15 away | See the theorem on one ramp |
| Three steps | Down to the model, along it, up again | Prove something about a limit that one knows only through its models |
| First the day, then the distance | The model is fixed before $x$ comes close | Find the place in a proof where "uniform" is used |
| Read backwards | A torn plan of smooth models | Know at once that there is no common day |
| The converse is false | The parcel with the mole | Do not turn a theorem round without a reason |
| Dini | Latecomers have no place to crowd | Get a common day for free when all models only sink or only rise |

## Think about it

1. A model without a jump stands at height 0 at one end and at 8 centimetres at the other. The plan has only the heights 0 and 8. How small can the largest gap be?
2. On $[0,1]$ the scraped models $x^n$ have no common day. Can you see it from the plan alone, without a table?
3. Oliver has models with jumps on every day, and they have a common day. Must the plan have a jump?

::: {.answers}
**Answers.** 1. Not less than 4 centimetres, because the model is at height 4 somewhere, and there the plan is 4 away. And 4 can be reached: put a short ramp so that its middle lies exactly at the cliff. 2. Yes. The plan is 0 before the end and 1 at the end, so it has a jump, while each $x^n$ has none. With a common day this would be impossible. 3. No. Take on day $n$ a flat board with one step of height $\frac1n$. The largest gap is at most $\frac1n$, and the plan is flat. With a common day the plan keeps the property of having no jump, but it may lose the jumps.
:::

## History notes

**Exactly the right promise.** For a series the models are the sums of the first terms, and the plan is the whole sum. A common day is enough for a continuous sum, but it is more than one needs, as the mole shows. The Italian mathematician Cesare Arzelà asked for a promise that is neither too much nor too little. In 1883 he found one and called it "stepwise uniform convergence": a series of continuous functions has a continuous sum exactly when it converges in this weaker way. Ulisse Dini, whose name the theorem about sinking models bears, came from Pisa, went to Paris in 1865 with a scholarship, and published his book on the foundations of functions of a real variable in 1878.

*Source: "Cesare Arzelà" and "Ulisse Dini", MacTutor History of Mathematics Archive.*
