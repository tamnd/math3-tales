---
title: The House at the End of the Road
form: 2
quote: "Do come to tea. Our house is easy to miss, and so far everybody has managed it."
by: "An invitation, after eleven years in a hat"
---

The invitation said four o'clock, and it also said that the house was easy to miss. Baire the traveller had carried it in his hat for eleven years. He was a long, dusty man who had walked through more countries than he could spell, and he kept a notebook in which he wrote down every arrival. On the cover stood the word *Arrivals*. The pages were in excellent condition, because nothing had ever been written on them.

He showed the invitation to Alice and Oliver at a crossroads.

"Go through the gate of the Kingdom of Fractions," it said. "In the first field you will find a square meadow, one kilometre on each side. Our house stands on the high road, just as far from the gate as one corner of the meadow is from the opposite corner. Tea will be ready."

This looked like a matter of an hour. So the two children took their coats, and all three went through the gate, past a board with the only law of the kingdom: *Each house has a fraction for its address. It says how many kilometres the house is from the gate, along the high road.* There were houses at $\frac12$, at $\frac75$ and at $\frac{355}{113}$, and between any two of them there was another one, since halfway between two fractions stands a fraction. The houses had to be extremely thin.

## Closer and closer to nothing

The diagonal of the meadow is a little longer than $1.4$ kilometres, so they walked to $1.4$ and asked at the door. No, they were told, a little farther on. At $1.41$ they were told the same, and at $1.414$, and at $1.4142$. Baire walked and counted, and his steps became so small that Oliver thought at first that he had stopped.

![Figure 1. The walk of the traveller. Each strip is a part of the strip above it, ten times as large. The dashed line is the place where the house should be.](figs/01-en.svg)

| From this stop on | all stops are nearer to each other than |
|---|---:|
| 1 | 1 km |
| 1.4 | 100 m |
| 1.41 | 10 m |
| 1.414 | 1 m |
| 1.4142 | 10 cm |
| 1.41421 | 1 cm |

Everything in the walk said that somebody was about to arrive. And yet there was no house. By Pythagoras, the address would have to be a number whose square is $1^2+1^2=2$. Suppose that it is a fraction $\frac pq$. Then $p^2=2q^2$. Now count how often the factor $2$ is hidden in each side. In a square it is hidden an even number of times, because each factor of $p$ stands twice in $p\cdot p$. So the left side has an even number of them, and the right side has one more than an even number. The two sides cannot be equal, and so no fraction has the square $2$.

Baire was a polite man. He knocked at doors on both sides and asked how wide the gap was in which his house was missing. Nobody could show him a gap. However near he stood, there were houses to the left that were nearer and houses to the right that were nearer, and not a pin would go in between. While he knocked, Alice wrote a few lines on the back of the invitation:

::: {.verse}
**The Guest Who Was Nearly There**

| He came within a metre's reach,
|     And then within a hair.
| The houses stood on either side,
|     But his was never there.
|
| He knocked upon a left-hand door,
|     He knocked upon a right.
| "You're near," they said, "as near can be,
|     But not for tea tonight."
|
| "How wide," he asked, "is then the gap
|     Between you and next door?"
| "There's no next door," the left one said.
|     "There's always room for more."
:::

## A promise that one can test on the way

What was so good about this walk? Oliver said that each step was shorter than the one before, and that such a walk has to settle down. To prove it he went for a walk of his own. His first step was $1$ kilometre, the second $\frac12$, the third $\frac13$, the fourth $\frac14$ and so on. He expected to come to rest somewhere near $3$. After $31$ steps he went past $4$, looking puzzled, and he was still going.

![Figure 2. Oliver's walk. Each step is shorter than the last one, and still the walk goes past every post in the end.](figs/02-en.svg)

The table explains it. From his stop $n$ to his stop $2n$ he takes $n$ more steps, and the shortest of them is $\frac1{2n}$. Together they make at least $\frac12$ a kilometre, wherever he begins.

| Oliver after step | 1 | 2 | 4 | 8 | 16 |
|---|---:|---:|---:|---:|---:|
| is at | 1 | 1.5 | 2.08 | 2.72 | 3.38 |

So it is not enough to look at one step and the next. All the later stops must agree with each other. Choose a distance, as small as you like: a metre, a hair. If from some stop on *all* stops lie nearer to each other than this distance, and if this works for each distance that anybody can choose, the walk is called a **Cauchy sequence**. Baire's walk is one, and Oliver's walk is not. For short we say that a Cauchy walk has been *promised* a house.

The good thing about this test is that it never mentions the house. It only compares the stops with each other, so one can use it without any idea where the walk leads. A land is called **complete** if each Cauchy walk in it arrives at a point of the land. The Kingdom of Fractions is not complete.

One can repair this. The post office of the kingdom refused the traveller's letter, because an address needs one number above the line and one below. Outside the kingdom the post is more generous. There, every Cauchy walk of fractions is given a house, and the walk itself is the address: $1.41421\ldots$ Another walk comes from the other side, by way of $1.5$, $1.42$ and $1.415$. The two walks come together, so they share one house. The land with all these new houses is the line of the real numbers $\mathbb R$, and in it every Cauchy walk arrives, also the walks from one new house to another. This is called the **completion** of the fractions.

With one fixed ruler a land is complete or it is not. But does this belong to the land itself, as the wood belongs to a table? The next road gives the answer.

## The road between two hedges

Behind the kingdom there was a road that ran from one hedge to another, a kilometre long. All real numbers between $0$ and $1$ lived there, without any gap. Only the hedges themselves did not belong to the road, and one writes $(0,1)$ for it. (In our pictures an open end is dashed, and an end that belongs to the set is solid.) Baire stood in the middle and walked towards the left hedge, each time half of the way that was left: $\frac12,\frac14,\frac18,\frac1{16}$ and so on. These stops agree with each other as well as anybody could wish. The house to which they lead would be at $0$, and there stands the hedge.

Then something else fell out of his hat. It was a small parcel from Nagata, the ruler maker of Chapter 10, with two rulers to try. He had never read the instructions.

The first was called the climbing ruler. Along the road stand lamp poles, one at each place $x$, with the height

$$f(x)=\frac1{x(1-x)}.$$

In the middle a pole is $4$ kilometres high, and that is the shortest one. Towards the hedges, $x$ or $1-x$ comes close to $0$, and the poles grow without a limit. The climbing ruler measures from lamp to lamp. The distance of two places is the way along the ground, and to this one adds the difference in height of their poles.

![Figure 3. The lamp poles between the hedges. On the ground the stops crowd together at the hedge. The lamps move apart.](figs/03-en.svg)

| Baire goes from | along the ground (km) | with the climbing ruler (km) |
|---|---:|---:|
| 1/2 to 1/4 | 0.25 | 1.58 |
| 1/4 to 1/8 | 0.125 | 3.93 |
| 1/8 to 1/16 | 0.0625 | 7.99 |
| 1/16 to 1/32 | 0.03125 | 16.00 |

With this ruler, the steps of the walk become longer and longer. It is no Cauchy walk at all, so nobody had promised him a house. The ruler does not fill a gap. It takes back a promise.

But could the new ruler have spoiled something else? Perhaps some walk that used to arrive does not arrive any more. This cannot happen. If the stops come near to a place $x$ of the road along the ground, the heights of their poles come near to the height of the pole at $x$, because $f$ has no jump. So the climbing distance shrinks to $0$ too. And the climbing distance is never smaller than the way along the ground, so this works in the other direction as well. Both rulers agree about each arrival on the road. A set is closed if no walk inside it arrives at a place outside, and it is open if the rest of the road is closed. So whoever knows all arrivals knows the open sets: they are the same for both rulers, and to a topologist the road is the same road as before.

Now we can see that the road is complete with the new ruler. Take a Cauchy walk of the climbing ruler. On the ground it is a Cauchy walk too, so it arrives somewhere on the real line, on the road or at a hedge. From some stop on all its poles have nearly the same height, and before this stop there are only finitely many poles. So there is a height $M$ that none of them passes. A pole of height at most $M$ stands at least $\frac1M$ away from both hedges. So the walk arrives on the road.

![Figure 4. If no pole of the walk is higher than M = 10, the walk stays in the middle part and keeps away from both hedges.](figs/04-en.svg)

## The endless road that became short

Oliver had been unwrapping the second ruler. It was a telescope on a stand, with a dial. Put it one kilometre beside a road that is endless in both directions, and turn it to a house. Straight across the road the dial says $0^\circ$, to the right the angles go up towards $90^\circ$, and to the left down towards $-90^\circ$. The distance of two houses is the angle through which one has to turn the telescope from one to the other.

![Figure 5. The right half of the dial. The posts 1, 2, 3 and so on are equally far apart on the road. On the dial they crowd together below 90°.](figs/05-en.svg)

He walked along the road from post $1$ to post $2$, to post $3$ and on, while Alice read the dial. The angles were $45^\circ$, $63.4^\circ$, $71.6^\circ$, $76.0^\circ$ and $78.7^\circ$. Post $100$ stood at $89.4^\circ$. No house has the angle $90^\circ$, because in that direction the telescope looks along the road and never meets it. So from post $100$ on, all posts lie within $0.6$ degrees of each other. A walk that marches off for ever, in steps of a full kilometre, had become a Cauchy walk, and it arrives nowhere.

Again the ruler has the same open sets, since near each house a small turn of the telescope is a small step on the road. And with this ruler the real line, which had just been completed with so much care, is not complete.

| The land | Ruler | A walk to test it | Complete? |
|---|---|---|---|
| Endless road $\mathbb R$ | along the ground | each Cauchy walk arrives | yes |
| Endless road $\mathbb R$ | angles | $1,2,3,\ldots$ is Cauchy | no |
| Road $(0,1)$ | along the ground | $\frac12,\frac14,\frac18,\ldots$ is Cauchy | no |
| Road $(0,1)$ | climbing | the same walk is not Cauchy | yes |

There was one more thing to see on the dial. Write $0$ and $1$ at its two ends instead of $-90^\circ$ and $90^\circ$, and it is the road $(0,1)$ itself. Each place on the dial points to one house, each house has its place, and if a walk arrives on the one road, its partner arrives on the other. So the short road and the endless road have the same shape. They are homeomorphic, as the cup and the ring were in Chapter 2. If completeness were a matter of shape, both would have it or neither.

![Figure 6. The whole dial, marked from 0 to 1, is the short road. Each place on it points to one house of the endless road, so the two have the same shape.](figs/06-en.svg)

## What is left for the shape

Alice thought that it was a pity for topology. A word that depends on the ruler is not a word for a land without rulers. Professor Abel had been sitting on the gate with his newspaper for some time. He asked her to think of a lock. One key fits and another does not, but that there is a key at all, is that not a property of the lock?

It is, even if most keys do not fit. Here the land is the lock, and the rulers are the keys. So we call a land **completely metrizable** if there is *at least one* ruler that agrees with its open sets and makes it complete. The shape alone decides this. If one of two homeomorphic lands has such a ruler, the other can borrow it, house by house. The road $(0,1)$ passes, although its ordinary ruler fails.

Baire looked back at the gate of the kingdom. The fractions with their ordinary ruler are not complete. But perhaps nobody had tried the right one. Somewhere there could be a ruler, tall or bent or full of angles, that makes no false promises: a walk of fractions with no house at its end would not be a Cauchy walk for it. If it existed, he could cross out eleven years of bad luck. Oliver was willing to begin the search at once.

## The road so far

![Figure 7. First the walk, then the land, then the ruler. Only the last box belongs to the shape.](figs/07-en.svg)

On the way back they passed the road between the hedges, and Baire patted a lamp pole.

::: {.verse}
**What the Ruler Said**

| My steps grew short beside the hedge.
| There was no house upon the edge.
| I took a ruler, new and long.
| "Short steps?" it said. "You have it wrong.
| They grow and grow. When did you see
| A promise of a house and tea?"
| The hedge had not been moved an inch.
| The road was never seen to flinch.
| So ask, when someone says "complete",
| Which ruler lies beside his feet.
:::

The lamp poles are a trick for a road with two ends. But what if a land has very many holes, one at each fraction, so that there is a hedge wherever one looks? Would one ruler have enough poles for all of them? That is the question at the door of the next house.

## The mathematical secret

> Let $(X,d)$ be a metric space.
>
> **Cauchy sequence:** a sequence $(x_n)$ such that for each $\varepsilon>0$ there is an $N$ with $d(x_m,x_n)<\varepsilon$ for all $m,n\ge N$.
>
> **Complete:** each Cauchy sequence of $(X,d)$ converges to a point of $X$.
>
> **Two rulers for $(0,1)$:** $|x-y|$ is not complete, and $\rho(x,y)=|x-y|+|f(x)-f(y)|$ with $f(x)=\dfrac1{x(1-x)}$ is complete. Both give the usual topology.
>
> **Two rulers for $\mathbb R$:** $|x-y|$ is complete, and $|\arctan x-\arctan y|$ is not. Both give the usual topology.
>
> **Completely metrizable:** a topological space is completely metrizable if at least one complete metric gives its topology. Each space that is homeomorphic to it is then completely metrizable too.

How to read the signs: $d(x,y)$ is the distance of $x$ and $y$ with the ruler $d$. The letter $\varepsilon$ is the small distance that somebody chooses, and $N$ is the number of the stop from which on all stops are that near to each other. $(0,1)$ is the road without its two ends, and $[0,1]$ the road with them. The Greek letter $\rho$ (rho) is the name of the climbing ruler. $\arctan x$ is the angle of the telescope when it looks at $x$. In the handbook the angles are measured as arcs of a circle and not in degrees, which changes the unit and nothing else.

A closed part of a complete land is complete with the same ruler, because a walk in the part arrives in the land, and a closed part keeps the limits of its walks. So $[0,1]$ is complete with the ordinary ruler.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Cauchy sequence | Strips that are ten times as large each time | Test a walk before one knows its end |
| Steps that shrink | Oliver goes past post 4 | A warning: one step and the next are not enough |
| Complete | The house at the end is there | Find a point by coming near to it |
| Completion | The walk itself is the address | Make the real numbers from the fractions |
| Climbing ruler | Lamps that move apart at the hedge | Make an open road complete |
| Ruler of angles | Posts that crowd at 90° | Spoil a complete land |
| Completely metrizable | A lock for which there is a key | A question about the shape alone |

## Think about it

1. A walk goes $1,\ 0,\ 1,\ 0,\ 1,\ 0,\ldots$ on the real line. Is it a Cauchy sequence? Is there a ruler with the same open sets that makes it one?
2. On an island there are only the houses $1,2,3,\ldots$, and the distance of two different houses is always $1$ kilometre. Which walks are Cauchy? Is the island complete?
3. Somebody gives the houses $1,2,3,\ldots$ the ruler $\left|\frac1m-\frac1n\right|$. Which walk shows that they are not complete now?

::: {.answers}
**Answers.** 1. No, two neighbouring stops are always $1$ apart. No ruler helps either: the distance of the houses $0$ and $1$ is some number greater than $0$, and the walk makes a step of this length again and again. 2. If all stops are nearer to each other than $\frac12$ kilometre from some stop on, they are all the same house. So a Cauchy walk stays in one house in the end, and it arrives there. The island is complete. 3. The walk $1,2,3,\ldots$ From house $100$ on, all houses are nearer to each other than $\frac1{100}$, and no house is the limit.
:::

## History notes

**The real Baire.** Our traveller is invented, and he borrows his name from René Baire, who was born in Paris in 1874 as the son of a tailor. In an oral examination he was asked to prove that the exponential function is continuous. In the middle of the proof he saw that what he had learned at school did not really use the definition of the function. The examiners were hard on him, and he decided to think about continuity again from the beginning. In 1899 he became a doctor with a thesis on discontinuous functions. Poor health often kept him from work. The theorem of tale 11.4, which has his name, stands in that thesis.

*Source: J. J. O'Connor and E. F. Robertson, "René-Louis Baire", MacTutor History of Mathematics.*

**A word from 1914.** In his book on sets, Felix Hausdorff calls a metric space *vollständig*, which is German for complete, if each "Fundamentalfolge" converges. That is our Cauchy sequence. On the same page he makes each metric space complete: the walks themselves become the points of a new space. He says that he copies the way in which Georg Cantor and Charles Méray had made the irrational numbers out of sequences of fractions. So the generous post office has a long history, and our traveller could have had his address in the nineteenth century.

*Source: F. Hausdorff, Grundzüge der Mengenlehre, Leipzig, 1914, page 315.*
