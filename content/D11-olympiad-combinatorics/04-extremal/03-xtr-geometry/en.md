---
title: Throw at the Nearest
form: 2
quote: "I have never been hit by anything that was not meant kindly."
by: "Professor Abel, in a wet hat"
---

The notice on the barrel had been written for people who like to be told everything twice. *Five take part. Each one takes one sponge and stands where he likes. At the bell, and not before the bell, all throw at the same moment. Each one throws at the person nearest to him, and at nobody else. Whoever is dry after that makes the tea.*

The sponges were as large as cushions and as soft as porridge, so nobody could miss. To be sure that each one had a single nearest person, the sailor went about with a cord and measured. If two distances between people were equal, somebody had to take a small step aside. So in the end **all distances were different**, and these are all the rules.

Five took part: Alice, Oliver, the professor, the sailor, and Euclid the cat. Euclid sat on a box with a sponge in front of him, which he would push over the edge in the right direction. The distances were counted in steps.

![Figure 1. The floor of the hall from above, with one square for each step. At whom will each of them throw?](figs/01-en.svg)

Nobody likes to make tea for five, and if all are wet, nobody has to. Can five stand in such a way that each of them is hit? If you want to try it, lay five coins on a table, measure with a strip of paper, and put a match from each coin towards its nearest coin. Then look for a coin to which no match points.

## Oliver arranges a ring

Five sponges and five people, said Oliver, so each must be hit exactly once. He thought of a ring. The cat hits Alice, Alice hits him, he hits the professor, the professor hits the sailor, and the sailor hits the cat. The first four throws of his ring were right at once.

| Who throws | At whom | Distance in steps |
|---|---|---:|
| the cat | Alice | 5.4 |
| Alice | Oliver | 4.1 |
| Oliver | the professor | 3.2 |
| the professor | the sailor | 2.0 |
| the sailor | the professor, and not the cat | 2.0 |

![Figure 2. The five throws. An arrow goes from each one to the nearest one. No arrow goes to the cat.](figs/02-en.svg)

The distances follow from the squares of the floor. From the cat to Alice it is $5$ steps to the right and $2$ steps up, and $\sqrt{5^2+2^2}=\sqrt{29}$ is about $5.4$. The last line of the table is the place where the plan broke. The sailor should have hit the cat, but the cat was twelve steps away and the professor only two.

Alice throws at Oliver although the cat throws at her. So Oliver is nearer to her than the cat is, and $4.1$ is less than $5.4$. So each throw in the chain is shorter than the one before it. In a ring of five we would come round to the first throw again, and it would have to be shorter than itself. So five throws never make one ring.

Oliver carried the cat, box and all, to the other side of the sailor, one step away from him. Now the sailor and the cat hit each other, but nobody threw at Alice. And the question was still open. Five people can be hit once each without one ring: two of them could hit each other, and the other three could go round among themselves. Oliver could not try all the ways to stand on a floor.

## The two nearest

Whom should we ask first? Alice did not follow anybody from throw to throw. She asked for the shortest of all distances. Among five people there are ten distances, so there is a shortest one, and there is only one, because all are different. Here it is the one between the professor and the sailor.

These two throw at each other, wherever the others stand. For nobody is nearer to the professor than the sailor, and nobody is nearer to the sailor than the professor. So two of the five sponges are spoken for. Now either somebody else throws at one of the two, or nobody does.

**First case: somebody else throws at one of the two.** Then at least three sponges fly at these two people. For the other three people at most two sponges are left. So one of the three stays dry. This was so in Figure 2, where Oliver threw at the professor.

**Second case: nobody else throws at the two.** Then we can send the two out of the hall, and for the other three nothing changes, because they throw at each other anyway. Among these three there is again a shortest distance. Two of them hit each other, and the third one hits one of these two. Nobody is left to throw at the third one. He is dry.

![Figure 3. The second case. P and Q keep to themselves, and the other three are a small puzzle of the same kind. T stays dry.](figs/03-en.svg)

So with five people somebody always stays dry, wherever they stand, as long as all distances are different. And the same step works for seven. In the first case the other five have at most four sponges for themselves. In the second case two go out, and five are left, for whom we know it already.

| People | Somebody else throws at the two | Nobody else throws at the two |
|---:|---|---|
| 3 | always so, and the third stays dry | cannot happen |
| 5 | 3 others, at most 2 sponges | 3 others, the same question |
| 7 | 5 others, at most 4 sponges | 5 others, the same question |
| $n$, odd | $n-2$ others, at most $n-3$ sponges | $n-2$ others, the same question |

From each odd number we go down by two, and we end at $3$. To prove a claim for a number from the smaller numbers is called **induction**. The proof says that somebody is dry. It does not say who, for that depends on where they stand.

::: {.verse}
**The Shortest Distance**

| The shortest distance has two ends,
|     And two who stand there. They
| Must hit each other, foes or friends:
|     The rest are farther away.
|
| If someone else then wet them more,
|     The sponges ran too low.
| If not, we led them to the door
|     And let the couple go.
|
| And those who stayed, an odd lot yet,
|     We asked the same. Now try
| To place them so that all get wet:
|     Somebody still is dry.
:::

## When all are wet

With six people the sentence is false. Let them stand in three pairs, each pair close together and far from the other pairs. Then the two of each pair hit each other, and all six are wet. The proof sends pair after pair out of the hall, and nobody is left over.

![Figure 4. Six people in three pairs. Everybody throws and everybody is hit.](figs/04-en.svg)

The rule about the distances is needed as well. Put three people on the corners of a triangle with three equal sides. Now each of them has two nearest people and may choose. If each one chooses the one on his right, all three are wet, although three is odd.

## Seven pegs and a cord

After the bell, the sponges were hung up to dry. On the wall beside the mast are seven pegs: three in the corners of a triangle, three in the middles of its sides, and one inside, where the lines from the corners to the opposite middles meet. The sailor wanted to stretch a cord that touches exactly two of them. But the first cords that he tried all met a third peg.

![Figure 5. The seven pegs. Six lines hold three pegs each. The three dashed lines hold exactly two.](figs/05-en.svg)

On this wall there are three such cords. But is there one for every wall with finitely many pegs, if the pegs are not all on one line? The two nearest pegs do not help. On this wall they are the inner peg and the middle of the lower side, and their line goes on to the corner at the top.

So measure from a peg to a line, for each line through two pegs or more and for each peg that is not on it. These are finitely many distances, and there is at least one, because the pegs are not all on one line. Take a shortest one, from the peg $P$ to the line $g$. Then $g$ has exactly two pegs.

Suppose that $g$ had at least three pegs. Let $F$ be the point of $g$ that is nearest to $P$. Then the line from $P$ to $F$ meets $g$ at a right angle, and $PF$ is our shortest distance. Two of the pegs on $g$ lie on the same side of $F$, or one of them lies at $F$ itself. Of these two let $C$ be the one farther from $F$, and $B$ the other one.

Now look at the slanted line through $P$ and $C$. It goes through two pegs, so its distances count as well. The peg $B$ is not on it, because this line meets $g$ only at $C$. Go from $B$ straight across to the slanted line. This makes a small triangle with a right angle, and the large triangle $PFC$ has a right angle too. Both have the same angle at $C$, so they have the same shape.

Compare the sides opposite the right angles. They are $BC$ in the small triangle and $PC$ in the large one. Now $BC$ is at most $FC$, and $FC$ is shorter than $PC$. So each side of the small triangle is shorter than the side of the large one that belongs to it. Hence $B$ is nearer to the slanted line than $P$ is to $g$. But we had taken a shortest distance. So $g$ has only two pegs.

![Figure 6. Suppose that the line g had the three pegs A, B and C. Then the short thick distance from B would be less than the distance from P to F. The peg A on the other side is not needed.](figs/06-en.svg)

With endlessly many pegs the sentence can fail. Take all crossing points of an endless sheet of squared paper. A line through two of them always meets a third: go on from the second one as far as it was from the first to the second. And there is no shortest distance. Draw lines from one crossing to the crossing one square to the right and $10$ up, then $100$ up, then $1000$ up. They pass the crossing straight above the start at less than a tenth, a hundredth, a thousandth of a square. So the proof fails at the first step.

## The road so far

![Figure 7. From the shortest distance to the dry person.](figs/07-en.svg)

You recognise such a puzzle by a finite number of points and a question about near and far. Then ask for the shortest distance. If the first distance that you try says nothing, as with the pegs, look for another one.

At the bell they had all gone back to their places in Figure 2, so it was the cat who made the tea, and this took some time. Meanwhile the sailor told them about his last ship. She had two square sails, one of $30$ hands along each side and one of $8$. When they were worn out he made hammocks of them. Each hammock takes $241$ squares of cloth, each one hand long and one hand wide, and the two sails gave exactly four hammocks. Why did nothing remain? And is it an accident that four is a square number?

## The mathematical secret

> **The dry one.** Let $n$ be an odd number, $n\ge3$. If $n$ people stand so that all distances between two of them are different, and each throws at the nearest, then somebody is not hit.
>
> **Why.** The two people with the shortest distance hit each other. If somebody else hits one of them, then
>
> $$n-2 \text{ others get at most } n-3 \text{ sponges}.$$
>
> If not, leave out the two. The same question remains for $n-2$ people, and at $3$ people it has an answer.
>
> **Two pegs on a line.** If finitely many points are not all on one line, then some line goes through exactly two of them. Take the shortest distance from one of the points to a line through others. Then this line is one of them.

How to read the signs: $n$ is the number of people and also the number of sponges. Three sponges at least go to the two nearest people in the first case, so $n-3$ are left at most. An odd number stays odd if you take away $2$, and this is why you always come to $3$ and never to $2$.

## Alice's notebook

| What I ask for | What it gives | Take care |
|---|---|---|
| The shortest of all distances between two people | These two hit each other | All distances must be different |
| What the others do to these two | More than two sponges at them, or a smaller puzzle | There must be an odd number |
| The shortest distance from a peg to a line | A line with exactly two pegs | Finitely many pegs, not all on one line |
| The two nearest pegs | Nothing for the cord | Not every extreme thing helps |

## Think about it

1. Four people stand at the corners of a long thin rectangle and then each moves a little, so that all distances are different. Who throws at whom? Is anybody dry?
2. Seven people stand with all distances different. Go from one of them to the one at whom he throws, from there to the one at whom this one throws, and so on. Why do you always end with two people who hit each other?
3. Mark the four corners of a square and its centre on paper. How many lines go through two or more of the five points? How many of them hold exactly two?

::: {.answers}
**Answers.** 1. The two at each short side hit each other, because the moves are small and the long sides stay longer. Nobody is dry. Four is an even number, so this does not contradict the proof. 2. In such a chain each throw is shorter than the one before, as long as nobody throws back. Since there are finitely many distances, the chain cannot go on getting shorter, so at some place somebody throws back. This gives a second proof for the sponges. If all seven were hit, each would be hit exactly once, and then they would all stand in pairs that hit each other. But seven people do not make pairs. 3. Six lines. The four sides hold exactly two points each. The two diagonals hold three each, two corners and the centre.
:::

## History notes

**A question that waited forty years.** In 1893 James Joseph Sylvester printed a problem in the *Educational Times*. He asked for a proof that finitely many points cannot be arranged so that the line through any two of them always goes through a third, unless they all lie on one line. In 1933 Paul Erdős came to the same guess while he was reading a book by Hilbert and Cohn-Vossen. He could not prove it, and he told Tibor Gallai about it, who soon found a proof. About ten years later L. M. Kelly noticed that the question was not new. He also gave the very short proof by distances that is told here.

*Source: J. J. O'Connor and E. F. Robertson, MacTutor History of Mathematics, "Tibor Gallai", and for Kelly's proof Eric W. Weisstein, MathWorld, "Sylvester-Gallai Theorem", both opened on 1 January 2027.*
