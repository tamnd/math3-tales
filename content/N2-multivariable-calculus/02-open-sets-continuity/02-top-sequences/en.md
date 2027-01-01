---
title: A Bell That Comes Nearer
form: 2
quote: "I asked supper when it would be here. It said that it was getting nearer all the time."
by: "Oliver, on a hungry evening"
---

The goat never told anybody where she was going, so one had to work it out from her bell. She wore it round her neck. When she walked it hung quietly in her beard. Each time she stopped to think she shook her head, and the bell rang until she walked on. One such stop counts as one ring.

On this evening she was out for a walk in the fog, and the shepherd wished to know whether he should put her hay beside her own fence post or leave it in the barn until the morning. The post stands on the fence of the round meadow, at $(60,\ 80)$: $60$ steps to the east of the middle post and $80$ steps to the north of it. "If she is coming home, she will be hungry," said the shepherd. "If she is not, the fog will eat the hay."

So Alice and Oliver went out to listen.

## Two people, one bell

Two straight paths cross at the middle post. One leads to the east, and the other to the north. Alice walked along the eastern path until she heard the bell exactly to the north of her, and counted her steps from the middle post. Oliver walked along the northern path until he heard it exactly to the east, and counted his. The goat thinks slowly, so there was time for both. So each ring of the bell gave them two numbers, and two numbers are a place. Then the goat walked on, stopped, and rang again.

| Ring | Alice: steps east | Oliver: steps north | Distance to the post of the goat |
|---:|---:|---:|---:|
| 1 | 0 | 40 | 72.1 |
| 2 | 30 | 60 | 36.1 |
| 3 | 40 | 70 | 22.4 |
| 4 | 45 | 75 | 15.8 |
| 5 | 48 | 77.5 | 12.3 |
| 6 | 50 | 78.75 | 10.1 |

The last column is Pythagoras again. At ring 4 the goat still has $15$ steps to go to the east and $5$ to the north, and $\sqrt{15^2+5^2}\approx15.8$.

![Figure 1. How one bell becomes two numbers, and the first six rings on the map. The dashed line is the fence.](figs/01-en.svg)

Alice liked a list with a rule in it. Oliver's missing steps are halved each time: $40$, $20$, $10$, $5$. Her own are $60$, $30$, $20$, $15$, $12$, $10$, and that is $60$ divided by the number of the ring. If the goat keeps to this, ring number $k$ comes from the place

$$x_k=\Bigl(60-\frac{60}k,\ 80-\frac{80}{2^k}\Bigr)$$

An endless list of places with a first, a second, a third and so on is called a **sequence**. This one never ends, and no ring in it comes from the post itself, because neither missing number ever becomes $0$. Is she coming home all the same?

"She is nearer each time," said Oliver, as if that settled it. The shepherd pointed into the fog, where a hazel bush stands at $(66,\ 88)$, on the far side of the fence. She is nearer to the bush each time too: $81.6$ steps at the first ring, $45.6$ at the second, $18.5$ at the sixth. But she will never be within $10$ steps of it. To come nearer each time is not enough. One must come as near as anybody asks.

## The game with the circles

The shepherd turned this into a game. He names a circle round the post, as small as he likes. Alice and Oliver must name a ring, and from this ring on every ring of the bell must come from inside the circle. If they can answer every circle, the bell is coming to the post.

| The shepherd names the radius | The answer | Why |
|---:|---|---|
| 20 | from ring 4 on | ring 3 is 22.4 steps away, ring 4 is 15.8 |
| 10 | from ring 7 on | ring 6 is still a little outside, at 10.1 |
| 1 | from ring 61 on | at ring 60 the east alone is missing 1 step |

![Figure 2. The circles of 20 and 10 steps round the post of the goat. From some ring on, all of them are in the circle.](figs/02-en.svg)

The shepherd had named three circles, and there are endlessly many. So Alice looked for an answer to all of them at once. At ring $k$ the east is missing $60/k$ steps, and the north is missing $80/2^k$. The north is never missing more than the east. It begins with $40$ against $60$. From ring to ring the north loses a full half, and the east loses at most a half: from $60$ to $30$, then from $30$ to $20$. So $80/2^k$ stays below $60/k$.

The goat could walk first east and then north, so she is at most $60/k+60/k=120/k$ steps from her post. If the shepherd names the radius $r$, every ring after number $120/r$ is in his circle. For the radius $10$ this rule says "after ring $12$", although ring $7$ was good enough. That does no harm, for nobody asks for the earliest answer.

So this is how one can say "she arrives" in a fog. A sequence $x_k$ has the **limit** $a$ if for each circle round $a$, however small, all its points from some number on lie in the circle. We also say that it **converges** to $a$ and write $x_k\to a$. Only finitely many rings may stay outside, and for a smaller circle they may be more.

There can be only one limit. Around two different places one can draw two circles so small that they do not touch, and the late rings cannot all be in both.

::: {.verse}
**The Shepherd's Game**

| "Ten steps!" the shepherd calls. "From when?"
|     "From seven on," they say.
| "One step!" the shepherd calls again.
|     "From sixty-one she'll stay."
|
| He draws a circle, small and thin
|     As half a crumb of bread.
| "From some bell on they still are in.
|     We take that bell instead."
|
| He names them smaller yet, and still
|     They find a bell to fit.
| The goat walks on across the hill
|     And does not care a bit.
:::

## Oliver brings the hay

After ring 10 Oliver lost his patience. His number was $79.92$ by now, so he thought that the matter was closed: the north had arrived, so the goat must have arrived. He fetched the hay, carried it to the post and put it down with a bow.

There was nobody to bow to. The goat was standing six steps to the west with an empty mouth, because Alice's number was only $54$. At ring 10 her part is still missing $60/10=6$ steps.

![Figure 3. The two numbers of the bell, ring after ring. Each number goes to its own limit, and at its own pace.](figs/03-en.svg)

He had been wrong to answer for both, but he was right about one thing: one may listen to the two numbers separately. The distance to the post is the long side of a right-angled triangle, and its short sides are the missing east and the missing north. The long side is never shorter than either of the short ones, and never longer than both together. So if the distance goes to $0$, each missing number must go to $0$. And if both missing numbers go to $0$, the distance goes to $0$ too. The two numbers of a point are called its **coordinates**. A sequence of places converges exactly when its first coordinates converge and its second coordinates converge, and these two limits are the coordinates of the limit.

![Figure 4. The goat at ring 4. The distance is at least as long as each short side and at most as long as both together.](figs/04-en.svg)

With a third person for the height, the same holds for three numbers, and it holds for any number of them. So all that Chapter 2 of the volume N1 knows about limits of single numbers can be used here, one coordinate at a time. For example, if a second goat comes to a place $b$ while the first comes to $a$, the place halfway between the two bells comes to the place halfway between $a$ and $b$.

## The evening when she could not decide

The next evening the goat wanted two things at once: the oak tree at $(0,\ 30)$ and the apple tree at $(0,\ -30)$. Alice wrote $60,\ 30,\ 20,\ 15,\ 12,\ 10$, which is $60/k$ and goes to $0$. Oliver wrote $-30,\ 30,\ -30,\ 30,\ -30,\ 30$ and had to run.

![Figure 5. The second evening. The goat goes to and fro, and she comes to two trees and to no limit.](figs/05-en.svg)

Has this sequence a limit that we have only overlooked? No, and the shepherd needs one circle to show it. From each ring to the next the goat walks at least $60$ steps. But two places in a circle of radius $10$ are less than $20$ steps apart. So wherever he draws a circle of radius $10$, two neighbouring rings are never both in it, and "all rings from some number on" is impossible. A sequence without a limit is called **divergent**. It need not run away: this one stays near the middle of the meadow all night.

And yet something does arrive. Take only the rings with even numbers: they go to the oak. The odd ones go to the apple tree. A sequence that we get by keeping endlessly many of the rings, in their old order, is a **subsequence**. If the whole sequence has a limit, every subsequence has the same limit, because the late rings of the part are late rings of the whole. So two subsequences with different limits prove at once that the whole has none.

## Always inside, and then on the fence

The shepherd noticed something about the first evening. Each ring of the bell came from inside the meadow, less than $100$ steps from the middle post. But the place to which the rings went is on the fence. If the meadow does not own its fence, the goat was in it at every ring, and the limit is not in it.

Could this happen to a **closed set**, one that owns its whole edge? Suppose that all rings come from a closed set, and that their limit lies outside. As we saw in tale 2.1, a place outside a closed set has a rope round it that touches nothing of the set. But the late rings must lie within this rope, and they come from the set. Both cannot be true. So a closed set keeps the limits of all its sequences.

It also works the other way, which makes it a test. If a set does not own some place on its edge, choose a place of the set in the circle of radius $1$ round it, another in the circle of radius $\frac12$, another in the circle of radius $\frac13$, and so on. There always is one, because that is what an edge is. Now you have a sequence in the set whose limit is not in the set. So a set is closed exactly when no sequence in it has a limit outside.

![Figure 6. Left: all rings lie in the meadow without its fence, and the limit does not. Right: if the set is closed, a limit outside would have a rope without any rings.](figs/06-en.svg)

## When nobody knows the place

One question was left, and it was the shepherd's. Suppose that you do not know of any post. You have only the rings. Can you still say that the bell is coming to some place?

Oliver proposed to compare each ring with the next. If the steps between them become as small as you like, the goat must be arriving. It sounds sensible. But let the goat go straight to the east, first $1$ step, then $\frac12$, then $\frac13$, then $\frac14$. Now $\frac13+\frac14$ is more than $\frac12$. The next four steps together are more than $\frac12$ too, since each is at least $\frac18$. The next eight are too, and so are the next sixteen. The steps become as small as you like, and the goat passes every tree on the mountain.

![Figure 7. Steps of 1, 1/2, 1/3 and so on. Bundles of 2, 4 and 8 steps are each longer than 1/2, so the way has no end.](figs/07-en.svg)

The right thing to compare is every late ring with every other late ring, and not only with its neighbour. A sequence is a **Cauchy sequence** if for each distance, however small, all rings from some number on are nearer to each other than this distance. Then it does converge, although nobody has named the place. For Alice's numbers and Oliver's numbers are Cauchy sequences too, and a Cauchy sequence of numbers has a limit, since the line of numbers has no gaps. We take this last fact from Chapter 3 of N1.

## The road so far

| The bell | Alice's numbers | Oliver's numbers | Limit |
|---|---|---|---|
| The first evening | $60-60/k$, go to 60 | $80-80/2^k$, go to 80 | the post $(60,\ 80)$ |
| The second evening | $60/k$, go to 0 | $-30,\ 30,\ -30$ and so on | none |
| Only the even rings of it | go to 0 | always 30 | the oak $(0,\ 30)$ |
| The steps 1, 1/2, 1/3 | pass every number | always 0 | none |

![Figure 8. What one asks a bell, and in which order.](figs/08-en.svg)

On the first evening, by the way, the goat got her hay. She stopped six steps from it, as the list demanded, and then she left the list and ate.

On the third evening she had no plan whatever. She wandered where she liked, here and there and back again, and her rings followed no rule at all. Alice knew only one thing about them: not one came from outside the fence. Is that enough to say that somewhere in the meadow the rings must crowd together? That is the next tale.

## The mathematical secret

> **Limit:** a sequence of points $x_k$ has the limit $a$, $x_k\to a$, if for each $\varepsilon>0$ there is a number $N$ with $\lVert x_k-a\rVert<\varepsilon$ for all $k\ge N$. There is at most one such $a$.
>
> **One number at a time:** a sequence in $\mathbb R^n$ converges to $a$ exactly when each of its $n$ coordinates converges to the same coordinate of $a$.
>
> **Subsequences:** if $x_k\to a$, then every subsequence converges to $a$.
>
> **Closed sets:** $A$ is closed exactly when the limit of every convergent sequence in $A$ lies in $A$. The closure $\overline A$ is the set of all limits of convergent sequences in $A$.
>
> **Cauchy sequences:** if for each $\varepsilon>0$ there is an $N$ with $\lVert x_k-x_m\rVert<\varepsilon$ for all $k,m\ge N$, then the sequence converges in $\mathbb R^n$.

How to read the signs: $x_k$ is point number $k$ of the sequence. The Greek letter $\varepsilon$, epsilon, is the radius that the shepherd names, and $N$ is the number of the ring in the answer. It may depend on $\varepsilon$, since he speaks first. The sign $\lVert\cdot\rVert$ is the length of Chapter 1. That chapter also has two other ways of measuring. Their circles are squares, and they give the same limits, because each square round $a$ contains a smaller disc round $a$, and each disc contains a smaller square.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Limit | The shepherd names a circle, the others name a ring | Say "it arrives" without seeing it arrive |
| One number at a time | Alice on one path, Oliver on the other | Turn a question about places into questions about numbers |
| Divergent | To and fro between two trees | Know that "no limit" does not mean "far away" |
| Subsequence | Only the even rings | Find the part that does arrive |
| Closed set and limits | The goat slips out to the fence | Test whether a set is closed |
| Cauchy sequence | All late rings are near each other | Prove a limit without knowing the place |

## Think about it

1. Another goat rings at $(1,0)$, $(0,\frac12)$, $(-\frac13,0)$, $(0,-\frac14)$, and goes on in this way round the middle post. Have her rings a limit? What is the answer to the circle of radius $\frac1{10}$?
2. The shepherd takes the middle post out of his closed meadow. Is the rest closed?
3. A sequence has two subsequences that both go to the place $a$. Must the whole sequence go to $a$?

::: {.answers}
**Answers.** 1. Yes, the middle post. Ring $k$ is $\frac1k$ steps away from it. Ring 10 is at the distance $\frac1{10}$, which is not less than $\frac1{10}$, so the answer is "from ring 11 on". 2. No. The places $(1,0)$, $(\frac12,0)$, $(\frac13,0)$ and so on all belong to the rest, and their limit, the middle post, does not. 3. Not always. Some of the rings may be in neither of the two. Of the rings of the second evening, those with the numbers $2,6,10$ and so on and those with the numbers $4,8,12$ and so on all go to the oak, and the odd ones do not. If each ring belongs to one of the two subsequences, the answer is yes.
:::

## History notes

**Who was first?** The sequences in the last part of this tale are named after Augustin-Louis Cauchy. But in 1817, four years before Cauchy, Bernard Bolzano had published a paper that contained the same idea. Few people noticed it, and his ideas became well known only after his death. The name was formed later too: in 1906 Maurice Fréchet wrote of the "conditions of Cauchy", and the English words "Cauchy sequence" are found in 1920.

*Source: J. J. O'Connor and E. F. Robertson, "Bernard Bolzano", MacTutor; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*

**A point in a swamp.** In the 1820s an astronomer, J. L. Tiarks, and a surveyor, David Thompson, had to select the most northwestern point of the Lake of the Woods, because the border between Canada and the United States goes through it. The point lay in a swamp, where no lasting mark could stand. So the stars were observed about 4,600 feet farther south, and a pile of logs 12 feet high was put up there.

*Source: E. M. Douglas, "Boundaries, Areas, Geographic Centers and Altitudes of the United States", U.S. Geological Survey Bulletin 817, 1930.*
