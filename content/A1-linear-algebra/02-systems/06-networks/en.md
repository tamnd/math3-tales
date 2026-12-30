---
title: The City of Pipes
form: 2
quote: "I went in at A and came out at B. What happened in between is my own affair."
by: "Wooden duck number 17, when questioned"
---

The mayor had mislaid some water. He knew quite well how much came into his city, and he knew quite well how much came out at the taps. But one of the pipes ran below his bedroom, and at night it hummed. He wished to know how much water was going through under his bed, and by whose permission.

So he had sent for the water engineer. She was a woman with rubber boots and a map, and she had the look of a person who has been asked about beds before. The professor had come to see the city, and the children had come to see the boots.

![Figure 1. The engineer's map. The numbers are pails of water per minute. The pipe z runs below the mayor's bed.](figs/01-en.svg)

All the water came in at the square $A$, $100$ pails per minute. At the square $B$ the houses took $40$ pails, and at the square $C$ they took $60$. The places where water comes in or goes out are the **gates** of the city. Between the squares there were three pipes, deep under the street. How much ran through each of them, nobody had written down. The builder had been in a hurry, and he had put the street on top.

## A hundred ducks

"We shall look," said Oliver.

From the toy shop he fetched a hundred wooden ducks, and at $A$ he let them all into the pipe, in good order, one minute long. A little later forty ducks came out at $B$ and sixty at $C$. Oliver counted them two times and wrote down everything he had learned, and it was exactly what the engineer had told him before.

::: {.verse}
**The Hundred Ducks**

| A hundred ducks went underground.
|     Not one was heard to quack.
| At $B$, two score of them were found.
|     At $C$, the rest of the pack.
|
| "And by which pipe," asked Oliver,
|     "Did each of you come through?"
| The ducks were wet. They did not stir.
|     They dripped, as wet ducks do.
|
| Who enters here and who goes out
|     Is all the gates can say.
| The pipes between remain in doubt:
|     A duck won't tell the way.
:::

But the ducks had shown one thing. None was lost on the way, and none was added. What runs into a square must also run out of it, for a square is only a place where pipes meet and it cannot keep any water. This is called **conservation**, and a place where pipes meet is called a **node**.

So each square gives an equation. Nobody knows in which direction the water runs in the three pipes. We simply choose the arrows, and a minus sign will tell us if one of them points the wrong way. Let $x$ be the flow from $A$ to $B$, $y$ the flow from $A$ to $C$, and $z$ the flow from $B$ to $C$, that is, under the bed.

| Square | Runs in | Runs out | Equation |
|---|---:|---:|---|
| $A$ | $100$ | $x+y$ | $x+y=100$ |
| $B$ | $x$ | $40+z$ | $x-z=40$ |
| $C$ | $y+z$ | $60$ | $y+z=60$ |

![Figure 2. At the square B, x pails run in. Of these, 40 go to the houses, and z go on to C.](figs/02-en.svg)

## Three equations, two pieces of news

Three unknowns and three equations: Oliver already took out his pencil to write down the mayor's answer. Alice did the elimination.

$$\left[\begin{array}{ccc|c}1&1&0&100\\1&0&-1&40\\0&1&1&60\end{array}\right]\;\longrightarrow\;\left[\begin{array}{ccc|c}1&1&0&100\\0&-1&-1&-60\\0&0&0&0\end{array}\right]$$

The last row is $0=0$. One of the three equations was not news. We can see which one by adding the equations of $B$ and $C$. The $z$ goes away, because the same water leaves $B$ and arrives at $C$. What remains is $x+y=100$, and this is the equation of $A$. If you have watched two squares, you know the third one without going there.

So the rank is $2$, and $3-2=1$ unknown is free. We choose $z=t$ and get

$$x=40+t,\qquad y=60-t,\qquad z=t.$$

This is a pity for the mayor. His pipe is the very one that may be chosen.

If the numbers do not fit, elimination notices that too. Suppose that only $55$ pails were counted at $C$. Then $B$ and $C$ together give $x+y=95$, and $A$ gives $x+y=100$. The last row is $0=-5$, and there is no solution. No arrangement of the water can explain these numbers. Either five pails per minute are running away somewhere, or somebody has counted wrongly.

## Water that goes round

Alice drew three maps, one each for $t=0$, $t=25$ and $t=60$. From outside all three looked alike.

| Under the bed, $z=t$ | $x$ | $y$ | In at $A$ | Out at $B$ | Out at $C$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 40 | 60 | 100 | 40 | 60 |
| 25 | 65 | 35 | 100 | 40 | 60 |
| 60 | 100 | 0 | 100 | 40 | 60 |

![Figure 3. Three ways in which the water may run. The numbers at the gates are the same each time.](figs/03-en.svg)

What is the difference between the first map and the second one? She subtracted, pipe by pipe: $25$ more in $x$, $25$ less in $y$, $25$ more in $z$. But $25$ less from $A$ to $C$ is the same as $25$ more from $C$ to $A$. So the difference is water that runs from $A$ to $B$, from $B$ to $C$, and from $C$ back to $A$. It runs in a ring.

$$\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}40\\60\\0\end{pmatrix}+t\begin{pmatrix}1\\-1\\1\end{pmatrix}$$

The first column is one possible map. The second column is a solution of the homogeneous system, in which nothing comes in and nothing goes out. Here the walk that ends where it began has become a pipe. Water in a ring enters each square and leaves it again, so at the gates nothing is seen of it.

How many flows are free in a larger network? Suppose that it hangs together, and build it pipe by pipe. First take pipes that join all the nodes without any ring, like the branches of a tree. The first pipe joins two nodes, and each further pipe brings one new node, so with $k$ nodes this takes $k-1$ pipes. In a tree nothing is free: the node at the end of a branch has only one pipe, so its flow is known, and then the next pipe is known, and so on. Now add the other pipes. Each of them joins two nodes that are connected already. So it closes a new ring, and it brings one free flow. The number of free flows is therefore the number of pipes, minus the nodes, plus one. Here this is $3-3+1=1$.

![Figure 4. The second map minus the first map. Only a ring of 25 pails remains.](figs/04-en.svg)

## The hum in the night

If all the pipes had flaps, so that water could run only in the direction of the arrows, then no flow could be negative. From $y=60-t$ it would follow that $t$ is at most $60$, and the mayor would at least have a limit: between $0$ and $60$ pails. But the city had no flaps. There had been money for flaps or for a brass band, and the city had a brass band.

So they needed one more measurement. The mayor offered his best water meter and wanted to screw it to the gate at $C$, where it was easy to reach. The engineer shook her head. A meter at a gate would only say $60$ once more. It must sit on a pipe of the ring. Then it does not matter which one, for $t$ occurs in all three of them, and from one flow the two others follow.

![Figure 5. A meter at a gate repeats a known number. A meter on any pipe of the ring gives all the flows.](figs/05-en.svg)

They opened the street at the pipe $x$, which had the fewest flower beds above it, and waited for the night. At eleven o'clock the hum began. At the gates nothing had changed, for the houses still took $40$ and $60$ pails. But the meter showed $115$.

"It is broken," said Oliver. "Only a hundred come into the whole city."

But Alice calculated. From $x=40+t=115$ it follows that $t=75$, and then $y=60-75=-15$. In an exercise about cakes she would have crossed that out. Here a minus sign is a direction. The arrow of $y$ was drawn from $A$ to $C$, and the water ran from $C$ to $A$. Fifteen pails per minute were going round and round below the city, and for this reason more ran through the pipe $x$ than came in at the gate.

![Figure 6. The night map. The water in the pipe y runs against its arrow, and 15 pails go round.](figs/06-en.svg)

Then the engineer remembered an old pump in the pipe $z$, exactly under the bed. Somebody had once switched it on for a parade.

## The same law in a wire

Electric current obeys the law of the ducks as well. What runs into a node of wires runs out again, and so each closed ring of wires has a free flow. But a wire has a second law. The push that drives the current is called **voltage**. Follow a closed ring: what a battery gives there is used up in the lamps on the way, no more and no less. This is one more equation for each ring. If we know the battery and the lamps, nothing remains free, and we can calculate the currents without a meter.

| Network | What runs | What the node says |
|---|---|---|
| Water pipes | pails per minute | in = out |
| Streets | cars per hour | in = out, if nobody parks |
| Wires | amperes | in = out |
| Accounts | coins | in = out, if everything is written down |

## The road so far

![Figure 7. From the map to a single measurement.](figs/07-en.svg)

::: {.verse}
**The Ring**

| Whatever enters leaves again.
|     This law is good for towns,
| For water, motor cars and men,
|     For acrobats and clowns.
|
| But add a little round the ring,
|     And nobody will know.
| The gates report the selfsame thing,
|     However great the flow.
|
| One meter in the ring, no more,
|     And every pipe is known.
| A meter at the city's door
|     Repeats what you were shown.
:::

So the mayor had his answer. By day the water runs as it likes, and one look at the meter tells how. At night it was $75$ pails per minute, and the permission was his own, for he had ordered the parade. The pump was switched off, and the next morning he complained that it had been too quiet to sleep.

The engineer rolled up her map. It was only a small one, she said, for visitors. The map of the whole country hung in her office. It had a hundred thousand pipes and very nearly as many equations. Alice had taken away a row two times for three pipes. How long does one need for a hundred thousand?

## The mathematical secret

> **Conservation.** At each node of a network, the sum of the flows in equals the sum of the flows out. This gives one linear equation for each node.
>
> **Dependence.** In a connected network the equations of all the nodes together say one thing twice. With $k$ nodes the rank is $k-1$, for of the $p$ unknowns only $p-k+1$ are free. If the total inflow and the total outflow differ, there is no solution.
>
> **Free flows.** With $p$ pipes and $k$ nodes there are $p-k+1$ free unknowns, one for each pipe that closes a new ring. The general solution is
>
> $$\text{one possible flow}+\text{flows in rings}.$$
>
> A negative flow runs against the arrow. A measurement helps only if the free unknown occurs in it.

The pipes are the unknowns, and the nodes are the equations. "Connected" means that you can get from each node to each other one through the pipes. The gates do not count as pipes, because their flows are known.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Conservation at a node | As many ducks out as in | Make an equation from a map |
| One equation too many | Two squares watched, and the third one is known | Not take a repetition for news |
| $0=-5$ | 100 pails in and only 95 out | Notice a leak, or a wrong count, without digging |
| Free flow | Water that runs in a ring | Know what cannot be seen from outside |
| Negative flow | An arrow the wrong way round | Read a direction from a sign |
| A useful measurement | The meter on a pipe of the ring | Open the street in the right place |

## Think about it

1. Two streets lead into a crossing, with $80$ cars per hour together. Two streets lead out of it, and on one of them there are $35$ cars per hour. How many are on the other one?
2. In the city of this tale, the meter on the pipe $y$ shows $70$. How much runs in $x$ and in $z$, and in which direction?
3. A network has four squares and five pipes, and it is connected. How many meters do you need at least?

::: {.answers}
**Answers.** 1. $80-35=45$ cars per hour, if nobody parks in the crossing. 2. From $60-t=70$ it follows that $t=-10$. So $x=30$, and in the pipe $z$ there are $10$ pails per minute, from $C$ to $B$. 3. There are $5-4+1=2$ free flows. You need two meters, and they must not sit where the second one only repeats what the first one says.
:::

## History notes

**A student and the currents.** Gustav Robert Kirchhoff announced his two laws in 1845, while he was still a student in Königsberg. The first one says that the currents into a node are together as large as the currents out of it. The second one is about closed loops. The driving forces in a loop equal the sum of the voltages that are used up in it. With these laws, the calculation of the currents becomes the solving of algebraic equations.

*Source: J. J. O'Connor and E. F. Robertson, "Gustav Robert Kirchhoff", MacTutor.*

**Seven bridges.** Another network in the same city came into mathematics a century earlier. Königsberg had seven bridges. Can one cross each of them exactly once in a single walk? In 1736, Leonhard Euler published a paper which shows that it is impossible. In this question the distances do not matter. What matters is how many bridges meet at each place. Our equations for the squares are of the same kind: they do not ask how long a pipe is.

*Source: J. J. O'Connor and E. F. Robertson, "A history of Topology", MacTutor.*
