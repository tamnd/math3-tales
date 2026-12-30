---
title: Two Giants Pull the Ropes
form: 2
quote: "I have slept through many efforts on this statue. The strongest ones were the most restful."
by: "The pigeon on the statue's hat"
---

The shouting in the square came from Boris and Magnus, the two strongest men of the village, whom everybody called the giants. Boris was dark and wore blue. Magnus was fair, wore orange, and had a moustache that he combed before anything important. They had promised to move the statue in the middle of the square to a drier place. It was a statue of somebody famous, but the rain had washed away the name, and now nobody could say how famous.

Each giant had tied a rope to the statue. Each pulled with a strength of 1,000 newtons. The newton is the unit for pushes and pulls, and with 1,000 newtons a person can hold up a load of about 100 kilograms. A card on the base said that the statue would slide if the pull was more than 1,700 newtons. Oliver read the card, added 1,000 and 1,000, and told everybody to stand back.

But the statue did not slide. Boris pulled to the east, as he had always done. Magnus pulled to the west, because he did not care to stand behind Boris. They had pulled like this since breakfast, and a pigeon was asleep on the statue's hat.

![Figure 1. Two strong pulls in opposite directions.](figs/01-en.svg)

::: {.verse}
**The Pigeon on the Hat**

| Big Boris took a rope and pulled
|     As strongly as he could.
| Big Magnus pulled the other way,
|     And there the statue stood.
|
| They pulled through breakfast, pulled through lunch,
|     Their faces both turned red.
| The pigeon on the statue's hat
|     Put one wing round its head.
|
| "I am as strong as you!" cried one.
|     The other cried, "I know!"
| And since the two were just as strong,
|     The statue did not go.
|
| So if you have a thing to move
|     And call a friend along,
| First ask him which way he will pull.
|     Then you can both be strong.
:::

"They are not lazy," said Oliver, "so where has all that strength gone?"

## East goes with east

A pull has a strength and a direction. So it is a vector: an arrow that we can also write as a list of numbers. As at the river, the first entry says how much goes to the east, and the second says how much goes to the north. Boris pulled with $(1000,0)$. Magnus pulled with $(-1000,0)$, because west is the opposite of east.

To **add** two vectors, we add the first entries, and then we add the second entries. We do so because the east in one rope can join only the east in the other rope. A pull to the east never turns into a pull to the north. For the two giants:

$$(1000,0)+(-1000,0)=(0,0)$$

This is the **zero vector**, and we write it as $\mathbf 0$. No strength had gone away. Both ropes were as tight as before, but the sum of the two pulls was zero, and a statue obeys the sum.

Smaller numbers show better what happens. Alice took $\mathbf a=(3,1)$ and $\mathbf b=(1,2)$:

$$\mathbf a+\mathbf b=(3+1,\ 1+2)=(4,\ 3)$$

She drew $\mathbf a$ first, and then she drew $\mathbf b$ from the tip of $\mathbf a$. An arrow may start anywhere, so this was allowed. The two together end at $(4,3)$. Then she tried it the other way round, with $\mathbf b$ first and $\mathbf a$ after it. She came to the same end, because $3+1$ and $1+3$ are the same number.

![Figure 2. Two ways round, and one end. The sum goes straight across.](figs/02-en.svg)

The two ways enclose a figure with four sides, in which opposite sides are parallel. It is called a **parallelogram**. A line from one corner to the opposite corner is a **diagonal**, and the sum is the diagonal from the corner where both arrows start. The boat of yesterday had done just this. The river gave $(1,0)$, the oars gave $(0,2)$, and the boat went along the diagonal $(1,2)$.

## How much are 1,000 and 1,000?

Professor Abel asked the giants to begin again, this time both to the east. The statue moved at once. The pigeon opened one eye and shut it again. Then the professor asked Magnus to walk slowly round to the north with his rope, while Boris stayed where he was, and Alice wrote down what the two arrows gave.

| Angle between the ropes | Boris | Magnus | Sum | Length of the sum | Does the statue slide? |
|---:|---|---|---|---:|---|
| 0° | $(1000,0)$ | $(1000,0)$ | $(2000,0)$ | 2,000 | yes |
| 60° | $(1000,0)$ | $(500,866)$ | $(1500,866)$ | 1,732 | yes |
| 90° | $(1000,0)$ | $(0,1000)$ | $(1000,1000)$ | 1,414 | no |
| 120° | $(1000,0)$ | $(-500,866)$ | $(500,866)$ | 1,000 | no |
| 180° | $(1000,0)$ | $(-1000,0)$ | $(0,0)$ | 0 | no |

The numbers 500 and 866 can be measured on a drawing where 1 centimetre stands for 100 newtons. At 60° the tip of Magnus's arrow lies 5 centimetres to the right and about 8.66 centimetres up. The arrow is one side of a triangle with three equal sides of 1,000, and its height falls on the middle of the base. So we have 500 to the right and $\sqrt{1000^2-500^2}\approx866$ up.

The length comes from the rule of Pythagoras, as before. At a right angle, for example, it is $\sqrt{1000^2+1000^2}\approx1414$.

![Figure 3. The same two strengths at five angles. The thick arrow is the sum.](figs/03-en.svg)

So Oliver's 2,000 was right in one case only, when both ropes point in the same direction. In all other cases the length of the sum is smaller than the sum of the lengths. Figure 2 shows why. The way along $\mathbf a$ and then along $\mathbf b$ has a corner in it. The sum goes straight to the same end, and a straight way is shorter than a way with a corner. At 120° the three arrows are equally long, and two giants are worth exactly one. Magnus thought about this for some time. Then he offered to go home.

## The same arrow, but more of it

If two pulls are the same arrow $\mathbf a=(3,1)$, their sum is $(3+3,\ 1+1)=(6,2)$. This is called $2\mathbf a$. In general, to **multiply** a vector by a number, we multiply each entry by this number. The new arrow lies on the same line as the old one. It may be longer or shorter, and it may point the other way:

$$2\mathbf a=(6,2),\qquad \tfrac12\mathbf a=(1.5,\ 0.5),\qquad -\mathbf a=(-3,-1)$$

![Figure 4. Multiples of one arrow. All of them lie on the dashed line, and some are drawn a little beside it so that we can see them. The minus sign turns the arrow round.](figs/04-en.svg)

The number in front is a **scalar**, because it changes the scale of the arrow. With $2$ the arrow becomes twice as long. With $\tfrac12$ it becomes half as long. With a negative number it also turns to the opposite direction, and with $-1$ it only turns. With $0$ nothing is left but $\mathbf 0$. It is the only vector whose length is 0, and the only one without a direction.

The professor knew the zero vector well. Every Sunday he walked ten kilometres round the village and came back to his own front door. If one adds all the moves of this walk, the sum is $\mathbf 0$. His feet did not agree, for a sum of moves tells us only where the walk ends, and not how long it was.

## The missing rope

The statue was still not in its place. The drier corner of the square was more to the north, and Alice measured the direction. The sum of the ropes, she said, must be $\mathbf w=(5,3)$, where 1 stands for 300 newtons. Boris had taken off his jacket and was already pulling with $\mathbf a=(3,1)$. What was left for Magnus?

We look for the arrow that brings us from $\mathbf a$ to $\mathbf w$. It is the **difference** $\mathbf w-\mathbf a$, and we find it entry by entry:

$$\mathbf w-\mathbf a=(5-3,\ 3-1)=(2,\ 2)$$

![Figure 5. The difference is the missing arrow. It starts at the tip of a and ends at the tip of w.](figs/05-en.svg)

This is once more the tip minus the tail. We can check it with a sum: $(3,1)+(2,2)=(5,3)$. So nobody has to guess the second rope if the goal and the first rope are known. Is it strong enough? The sum has the length $\sqrt{5^2+3^2}\approx5.83$, which is about 1,749 newtons and more than the 1,700 on the card. For this Boris needs $\sqrt{10}$ times 300, or about 949 newtons, and Magnus $\sqrt8$ times 300, or about 849. Neither of them had to pull harder than before. The statue slid to its new place, and now the pigeon opened both eyes and complained.

## The rules that nobody has to learn

Oliver was afraid that arrows would bring a new set of rules with them. They bring the old ones:

| Rule | In words |
|---|---|
| $\mathbf u+\mathbf v=\mathbf v+\mathbf u$ | The order of two arrows does not matter |
| $(\mathbf u+\mathbf v)+\mathbf w=\mathbf u+(\mathbf v+\mathbf w)$ | With three arrows, it does not matter which two we join first |
| $\mathbf u+\mathbf 0=\mathbf u$ and $\mathbf u+(-\mathbf u)=\mathbf 0$ | Nothing changes nothing, and there and back is nothing |
| $c(\mathbf u+\mathbf v)=c\mathbf u+c\mathbf v$ | Stretch the sum, or stretch the parts and then add |
| $(c+d)\mathbf u=c\mathbf u+d\mathbf u$ | Two of an arrow and three of it are five of it |
| $c(d\mathbf u)=(cd)\mathbf u$ and $1\mathbf u=\mathbf u$ | Twice three times an arrow is six times the arrow |

Take the fourth line with $c=2$ and with the arrows $(3,1)$ and $(1,2)$. The stretched sum is $2\,(4,3)=(8,6)$, and the stretched parts give $(6,2)+(2,4)=(8,6)$ as well. The reason is the same in every line. An entry is a number, and numbers have obeyed these rules since we first met them. Look at the first entries alone, and each line of the table is a rule for numbers. The same is true for the second entries.

Two things are not in the table. We cannot add a list of two numbers and a list of three, such as $(1,2)$ and $(1,2,2)$, because the last number has no partner. And there is no rule here that multiplies one arrow by another. Tale 1.4 will find something to do with two arrows, and its result is not an arrow.

People add arrows wherever two things act on a third at the same time:

| What moves | One arrow | The other arrow |
|---|---|---|
| A boat | Its oars | The river |
| An aeroplane | Its flight through the air | The wind |
| A ship in a harbour | The first tug | The second tug |

And how much are 1,000 and 1,000? For two arrows of these lengths the answer can be anything from 0 to 2,000. The angle between them decides.

## The road so far

![Figure 6. From a tight rope to the sum of two arrows.](figs/06-en.svg)

In the evening the giants sat on the empty base and shared a pie. Alice sat between them and read them what she had written:

::: {.verse}
**How to Add an Arrow**

| East goes to east and north to north,
|     For each must keep its own.
| Walk one, then two, or two, then one:
|     Both end at the same stone.
|
| To double it, just take it twice.
|     A minus turns it round.
| Go out and back the way you came:
|     You stand on your old ground.
|
| What rope is missing from the sum?
|     You need not guess, my friend:
| It starts just where the first one stops
|     And goes where you must end.
|
| Two giants may have twice the pull,
|     Or nothing. Which is true?
| The angle of the ropes decides
|     How much the two can do.
:::

On the way home she looked at the evening sky and thought about paint. An arrow can be stretched by a number, and stretched arrows can be added. Suppose that somebody has only three arrows, and may stretch and add them as much as they like. Where can they get to? The professor said that he had three lamps in a box, and that they would answer this question in the dark.

## The mathematical secret

> Let $\mathbf u=(u_1,u_2)$ and $\mathbf v=(v_1,v_2)$ be vectors in $\mathbb R^2$, and let $c$ be a real number, a **scalar**.
>
> **Sum:** $\mathbf u+\mathbf v=(u_1+v_1,\ u_2+v_2)$.
>
> **Scalar multiple:** $c\mathbf u=(cu_1,\ cu_2)$, and $\|c\mathbf u\|=|c|\,\|\mathbf u\|$.
>
> **Difference:** $\mathbf u-\mathbf v=\mathbf u+(-1)\mathbf v=(u_1-v_1,\ u_2-v_2)$.
>
> **Zero vector:** $\mathbf 0=(0,0)$.
>
> In $\mathbb R^3$ the third entries follow the same rule. For all vectors of the same size, the rules in the table above are true.

The single bars in $|c|$ mean the size of the number without its sign, so $|-2|=2$. The double bars in $\|\mathbf u\|$ mean the length of the arrow. The line with both says that $-2\mathbf u$ is twice as long as $\mathbf u$, although it points the other way. In general each entry of $c\mathbf u$ is $c$ times as large, so each square is $c^2$ times as large, and the root of $c^2$ is $|c|$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum | One arrow after the other, or the diagonal of the parallelogram | Join two pulls or two motions |
| Length of a sum | A straight way beside a way with a corner | Know that strengths do not always add |
| Scalar multiple | Longer and shorter arrows on one line | Take more, less or the opposite of an arrow |
| Zero vector | The Sunday walk that ends at home | Say that nothing is left of the sum |
| Difference | The arrow from the tip of a to the tip of w | Find what is missing |
| The rules | Each entry is a number | Calculate with arrows as with numbers |

## Think about it

1. Boris pulls with 1,000 newtons and a child pulls with 100 newtons. What are the largest and the smallest strength that they can have together?
2. Three equally strong people pull at one ring, and the angle between each two neighbours is 120°. What does the ring do?
3. Can the sum of two arrows be longer than each of the two and still be shorter than both lengths together? Look for the answer in the table of the angles.

::: {.answers}
**Answers.** 1. The largest is 1,100 newtons, when both pull in the same direction. The smallest is 900, when the child pulls against Boris. The child alone cannot make the sum zero, because a sum is zero only if one arrow is exactly the opposite of the other. 2. It stays where it is. At 120° two of the people are worth one, and this one pulls exactly against the third. 3. Yes. At 60° and at 90° the sums are 1,732 and 1,414. Both are more than 1,000 and less than 2,000.
:::

## History notes

**The boat in Newton's book.** Isaac Newton put the parallelogram near the start of his *Principia*, as the first corollary to the laws of motion. In the English translation of 1729 it says: "A body by two forces conjoined will describe the diagonal of a parallelogram, in the same time that it would describe the sides, by those forces apart." His reason is the one that we saw at the river. The second force pushes the body along the far side, and not towards it. So it does not change the time in which the body gets there. It changes only the place. That is why Oliver needed 50 seconds with the river, and would have needed 50 seconds without it.

*Source: I. Newton, The Mathematical Principles of Natural Philosophy, translation of 1729, Axioms or Laws of Motion, Corollary I.*

**A book in Dutch.** A hundred years before Newton, Simon Stevin wrote about forces that keep each other in balance. He wrote in Dutch and not in Latin, and he gave his reasons for this choice. His book *De Beghinselen der Weeghconst*, "The Principles of the Art of Weighing", was printed in 1586. It is famous for the triangle of forces. Draw the forces one after the other, the tail of each at the tip of the last. If three forces are in balance, the arrows close to a triangle, and their sum is the zero vector.

*Source: J. J. O'Connor and E. F. Robertson, "Simon Stevin", MacTutor, University of St Andrews.*
