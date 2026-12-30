---
title: Where Is the Boat Going?
form: 2
quote: "I was going the right way. It was the river that was wrong."
by: "Oliver, wet to the knees"
---

By the time the Long River reaches Red Roof Village it has come so far that it sees no reason to hurry over the last mile. It goes past a white lighthouse and an old wooden landing, and then it becomes the sea.

On the landing sat Professor Abel, who went fishing every morning and had never been known to trouble a fish. That summer he had two guests. Oliver was quick, generous and sure of himself, and he usually had the answer before anybody had finished the question. Alice was smaller and slower, and she drew things until she understood them. On the map in the professor's study, the country round the village was called the Land of Arrows. The two of them had searched it on their first day and had found eleven chickens and no arrows at all.

"You have walked through them all morning," said the professor. "The wind is one, and the river is another."

Oliver was no longer listening. On the far bank, exactly opposite the landing, he had seen a large oak tree, and he wished to stand under it. The river is 100 metres wide there, and he could row 2 metres in each second. So the crossing would take 50 seconds. Alice held the watch. He pointed the boat straight at the oak, rowed for exactly 50 seconds, and stepped out into a bed of reeds, 50 metres away from the tree.

![Figure 1. The path that Oliver planned, and the path that the boat took. The river flows to the east, which is to the right. The bow points to the far bank all the way.](figs/01-en.svg)

There was a heron in the reeds. It stood on one leg and looked at Oliver as if he were late for an appointment, and as if it had not much wanted the appointment in the first place. Oliver apologized to it and lost a shoe. Alice, who had seen all this from the landing, made a poem of it before he was back:

::: {.verse}
**An Appointment in the Reeds**

| The oak tree stood across the stream,
|     As plain as plain could be.
| Said Oliver, "I'll point the boat
|     And row it to the tree."
|
| He pointed it as straight as string,
|     He rowed it straight and strong,
| And all the while, without a word,
|     The river came along.
|
| A heron met him in the reeds
|     And looked him up and down.
| "The oak," it said, "is over there.
|     You're halfway out of town."
|
| "I counted every stroke!" he cried.
|     "I know," replied the bird.
| "You counted what the oars had done.
|     The river went unheard."
:::

The sum was right, and the watch agreed with it: 100 divided by 2 is 50. The boat had obeyed the oars. So where does a boat go when nobody has made a mistake in the sum?

## Two motions at the same time

"Oliver's sum is not wrong," said Professor Abel. "It has only forgotten that the river is going somewhere too." He broke off a twig and dropped it into the water. The twig did not row. All the same, after one second it was 1 metre further to the east, because the water went that way and took along whatever lay on it, twig, leaf or Oliver.

So the boat had made two motions at once. The oars moved it to the north, and the river moved it to the east. The river runs across Oliver's way and neither pushes him towards the far bank nor holds him back from it. This is why the time was right. The river had changed only the place.

| After | East, by the river | North, by the oars |
|---:|---:|---:|
| 10 seconds | 10 m | 20 m |
| 20 seconds | 20 m | 40 m |
| 30 seconds | 30 m | 60 m |
| 40 seconds | 40 m | 80 m |
| 50 seconds | 50 m | 100 m |

![Figure 2. The boat every ten seconds. Each step is the same as the step before, so the five places lie on one straight line.](figs/02-en.svg)

## Two numbers in one bracket

Alice needed only one second of the crossing, because all the other seconds were copies of it: 1 metre to the east and 2 metres to the north. She drew it as an arrow. The professor wrote it as a list:

$$\mathbf v=(1,\ 2)$$

This is a **vector**. The numbers $1$ and $2$ are its **entries**. The letter is bold so that nobody takes it for a single number. By hand, people write $\vec v$ with a small arrow on top.

![Figure 3. One second of the boat, as an arrow and as a list.](figs/03-en.svg)

The arrow and the list say the same thing, but only after people have agreed on two points. The first is the directions and their order. Here they are east and then north, and they are called the **axes**. The second is the unit. Here it is metres in each second. The list may lie in a row, as in the text, or stand in a column, as in Figure 3. After that, each arrow gives one list, and each list gives one arrow. We look at the arrow, and we calculate with the list.

Oliver supposed that two numbers were two numbers, whichever of them went in front. He wrote $(2,1)$, and Alice drew it.

![Figure 4. Three different vectors. The order of the entries and the sign both matter.](figs/04-en.svg)

| Vector | What happens in one second | Time to cross 100 m | Where it lands |
|---|---|---:|---|
| $(1,2)$ | 1 m east, 2 m north | 50 s | 50 m east of the oak |
| $(2,1)$ | 2 m east, 1 m north | 100 s | 200 m east of the oak |
| $(-1,2)$ | 1 m west, 2 m north | 50 s | 50 m west of the oak |

The second boat is slow across the river and fast along it, and it very nearly goes to sea. In the third one the minus sign means the opposite direction: west instead of east. For this the river would have to run back, as it does near the sea when the tide comes in. So two vectors are **equal** only if their first entries are equal and their second entries are equal too.

## An arrow has no address

In the middle of the river the boat did just what it had done at the landing: 1 metre to the east and 2 to the north. The arrow was the same, although it began at another place. A vector says how far and in which direction, and it does not say from where. So you may slide an arrow over the paper as you like. If you do not turn it and do not stretch it, it is still the same vector.

![Figure 5. One vector, drawn at three places. All three arrows are the list (1, 2).](figs/05-en.svg)

A **point** is something else. A point is a place, and a vector is a move from one place to another. To give numbers to places, we must also agree on where to begin. Here we begin at the landing. It is the point $(0,0)$, which is called the **origin**. The oak is then the point $(0,100)$, and nobody can slide it. The unit has changed too: the boat's arrow counted metres in each second, and the numbers of a place are plain metres. Points and vectors are both written with two numbers, so one must say which of them is meant.

How do we find the move from one point to another? In the river there is a red buoy at the point $(20,30)$ and a post at the point $(60,50)$. From $20$ to $60$ there are $40$ metres to the east, and from $30$ to $50$ there are $20$ metres to the north. We take the numbers of the end, the **tip** of the arrow, and subtract the numbers of the start, its **tail**:

$$(60-20,\ 50-30)=(40,\ 20)$$

![Figure 6. From the buoy to the post: the tip minus the tail.](figs/06-en.svg)

Do the same from the oak at $(0,100)$ to the reeds at $(50,100)$, and the move is $(50,0)$. It has $50$ metres of east and no north at all. This was the part of Oliver's sum that had been missing, and it was the work of the river alone.

## How fast was he going?

Two metres from the oars and one metre from the river, thought Oliver, make three metres in each second. He liked this number because it was larger than the old one. But the two metres and the one metre do not point the same way. They are the short sides of a triangle with a right angle, and the arrow is the long side. For such a triangle there is the rule of Pythagoras: the square of the long side is the sum of the squares of the two short sides. So

$$\|\mathbf v\|=\sqrt{1^2+2^2}=\sqrt5\approx2.24$$

![Figure 7. The length of the arrow is the long side of a triangle with a right angle.](figs/07-en.svg)

The double bars mean the **length** of the vector, and the sign $\approx$ means "is about". The boat moved at about $2.24$ metres in each second. In $50$ seconds this makes $111.8$ metres, which is the length of the straight path in Figure 1.

A single number such as $2.24$ is called a **scalar**. The warmth of the water is a scalar, for warmth does not point anywhere. The motion of the boat needs a vector.

Just then a gull flew up from the landing. In each second it went 1 metre to the east, 2 metres to the north and 2 metres up, so it stayed exactly above the boat. It needs a list with three entries, $(1,2,2)$. For its length we use Pythagoras twice. The first triangle lies on the water and gives $\sqrt5$. The second one stands on that long side and is 2 metres high:

$$\sqrt{(\sqrt5)^2+2^2}=\sqrt{1^2+2^2+2^2}=\sqrt9=3$$

![Figure 8. The boat moves on the water, and the gull climbs above it. The gull is the one that moves 3 metres in each second.](figs/08-en.svg)

So somebody on the river did move at 3 metres in each second, but it was the gull. All lists of two numbers together are called $\mathbb R^2$, and all lists of three numbers are $\mathbb R^3$. We could also give the boat a third entry and write $(1,2,0)$, because it does not climb. This list is in $\mathbb R^3$, and $(1,2)$ is in $\mathbb R^2$. They are two different lists, and before we compare the boat with the gull we must choose lists of the same size.

## Where people need this

People who search for something that drifts at sea need two arrows, one for the water and one for the wind. And wherever a thing has a size and a direction, there is a list for it:

| The thing | The first entry | The second entry |
|---|---|---|
| The wind | Speed to the east | Speed to the north |
| A walk in a town | Blocks to the east | Blocks to the north |
| A push against a cupboard | Strength to the right | Strength to the back |

So where was the boat going? In each second it adds $(1,2)$. After 10 seconds it is at the point $(10,20)$ and after 50 seconds at $(50,100)$. Whatever number $t$ we choose, after $t$ seconds it is at $(t,2t)$. The landing and the oak have the same first number, $0$. If Oliver wants to come to the oak, the first entry of his boat must be $0$. He must point the boat a little to the west, so that in each second the oars bring back the 1 metre that the river takes away. He will need more than 50 seconds, because the oars then have two things to do.

"If I had known about vectors before," said Oliver, "I should still have two shoes."

"That is one use of mathematics," said the professor. "It saves a person from some of the reeds in life."

## The road so far

![Figure 9. From a wet shoe to a vector.](figs/09-en.svg)

In the evening the shoe stood by the fire, and Alice wrote on the first page of a new notebook:

::: {.verse}
**Rules for Boats and Birds**

| Put east in front and north behind,
| And keep this order well in mind.
| Put down a minus, and you say:
| As far, but go the other way.
| An arrow has no home, no door:
| Slide it, and it is as before.
| From here to there? Take here from there,
| And first from first, to keep it fair.
| For length, take both and square each one,
| And add the squares. When that is done,
| You take the root. And there you are:
| You know which way. You know how far.
:::

She had not finished the last line when somebody shouted in the village square. Two giants were pulling at the same statue. Each of them pulled with a strength of 1,000, and they could not agree on what 1,000 and 1,000 make. It ought to be 2,000. But what is the sum of two arrows?

## The mathematical secret

> A **vector** in $\mathbb R^2$ is a list $\mathbf v=(v_1,v_2)$ of two real numbers in a fixed order. A vector in $\mathbb R^3$ is a list $\mathbf v=(v_1,v_2,v_3)$ of three. The numbers are its **entries**.
>
> **Equality:** $\mathbf v=\mathbf w$ if $v_1=w_1$ and $v_2=w_2$, and in $\mathbb R^3$ also $v_3=w_3$, and not otherwise.
>
> **The move from one point to another:** if $P=(p_1,p_2)$ and $Q=(q_1,q_2)$, then $\overrightarrow{PQ}=(q_1-p_1,\ q_2-p_2)$.
>
> **Length:** $\|\mathbf v\|=\sqrt{v_1^2+v_2^2}$ in $\mathbb R^2$, and $\|\mathbf v\|=\sqrt{v_1^2+v_2^2+v_3^2}$ in $\mathbb R^3$.

The sign $\mathbb R$ stands for the real numbers, which are all the numbers on the number line. The small $2$ in $\mathbb R^2$ says how many of them are in a list. The small number in $v_1$ is only a place: $v_1$ is the first entry, and $v_2$ is the second. The sign $\overrightarrow{PQ}$ is the arrow that starts at $P$ and ends at $Q$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Vector | One second of the boat: 1 east, 2 north | Say a size and a direction together |
| Entries in order | The three boats of Figure 4 | Turn an arrow into numbers and back |
| Equal vectors | The same arrow at three places on the river | Slide an arrow to where it is useful |
| Tip minus tail | The arrow from the buoy to the post | Find the move between two places |
| Length | The long side of the triangle with sides 1 and 2 | Find how far or how fast |
| $\mathbb R^2$ and $\mathbb R^3$ | The boat on the water, the gull above it | Know how many numbers a list must have |

## Think about it

1. Suppose that Oliver rows twice as fast, at 4 metres in each second, and points the boat straight at the oak again. Does he reach the oak?
2. Alice and Oliver stand at the two ends of the landing, and both make the move $(3,1)$. Do they come to the same point? Do they make the same move?
3. A friend of the professor puts north first and east second, and he writes $(2,1)$ for our boat. Is he wrong?

::: {.answers}
**Answers.** 1. No, but he lands nearer to it. The crossing takes 25 seconds, and in this time the river carries him 25 metres to the east. As long as the first entry is not $0$, he misses the tree. 2. They come to two different points, because they started at two different points. The move is the same vector, because the two first entries are equal and so are the two second entries. 3. No. He has made another agreement about the axes, and his list is right for it. He must tell us this, or we will draw a boat that lands 200 metres from the oak.
:::

## History notes

**The carrier.** The word "vector" comes from the Latin verb for "to carry", like the word "vehicle". In 1704 the *Lexicon Technicum* of John Harris explained it as a line in astronomy. It was the line by which a planet "seems to be carried round its Center". William Rowan Hamilton gave the word its new life in mathematics. Both "vector" and "scalar" are in the paper on quaternions that he gave to the Royal Irish Academy in November 1844. So the name fits the river well: each second, the arrow $(1,2)$ carried Oliver from one point to the next.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (V)", MacTutor, University of St Andrews.*

**The ducks that did not row.** On 10 January 1992, a container with 28,800 plastic turtles, ducks, beavers and frogs fell into the middle of the Pacific Ocean. In August and September of that year hundreds of them came ashore near Sitka in Alaska, after 2,200 miles, or about 3,500 kilometres. Curtis Ebbesmeyer collected the reports of the people who found them on beaches. A computer model of the ocean currents agreed with these places. The toys had no oars. They went where the water and the wind took them, and those are two arrows that somebody has to add.

*Source: C. C. Ebbesmeyer, "Beachcombing Science from Bath Toys", Beachcombers' Alert.*
