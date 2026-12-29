---
title: The Arrows That Need No Imaginary Numbers
---

::: riddle
| What I do to you, you do to me,
| and neither of us does more.
| Where in the two of us, then, must there be
| two roads as square as a door?

*Chapter 12. The Bowl and the Egg*
:::

::: sofar
**The story so far.** The whole village has seen the new light in the sky, a finger's breadth from the place that Alice and Oliver had named. The clearest notes of all came from Frederick the potter. He had lent them for a week and he had not said a word about them. On Saturday night he said one sentence, and now he wants something for his notes: two pairs of hands, until the kiln is lit.
:::

Four cups had jumped off a board in the night, and nobody had pushed them.

"It's always four or five," said the girl with the broom. "Always at night, and never when anybody is looking. Good morning. Mind your feet."

She was sixteen, her name was Umber, and there was a stripe of blue across her nose. She mixed the colours in Frederick's workshop. She also did the talking.

"He says one thing a day," she explained, while the pieces went into a bucket. "It isn't sad, so don't look like that. He has always done it. He thinks about it over breakfast, and then it's a good one. I do the rest."

Frederick stood behind his wheel, large and grey, with clay up to the elbows. He nodded to them. It was a kind nod.

The workshop was the last house before the clay pit. At the back was the kiln, which was as big as a coach and had an iron door. On the door somebody had written with chalk: *One big dish. Forty bowls. Egg cups. Saturday, at dawn.*

"That's when he lights it," said Umber. "What isn't ready on Friday night stays out in the cold. So we need every cup. And every night the boards take some of them away from us."

The boards hung on long ropes from a beam, in one line, and both were full of cups that had to dry. So that they would not knock against the walls or against each other, Frederick had put in three springs: one between the left wall and the first board, one between the two boards, and one between the second board and the right wall. The springs were all alike.

"And why do they fall?" asked Oliver.

It became quiet. Umber stopped sweeping. Frederick wiped his hands, and he took his time over it.

"Touch one," he said, "and look at the other."

"That was it for today," said Umber.

![Figure 1. Frederick's workshop on Monday morning. Two boards hang on ropes, and three springs in a row hold them: wall, board, board, wall.](figs/1-workshop.svg)

## Oliver writes an *i* on the wall

Oliver touched one. He pulled the first board a hand to the side and let it go.

It swung back. But the second board, which nobody had touched, began to move too. Then the first one slowed down in the middle of its way, as if it had thought of something. The second one ran after it, and turned back too early. They came close, went apart, came close again, and no swing was like the one before.

Oliver watched this for a whole minute, and he became more and more cheerful.

"I know this," he said. "It never does the same thing twice. That's a machine that has no road. It's the weathervane all over again!"

In the week of the storm, the arrow on the professor's roof had gone round for five days. There had been no road in the whole machine, until Oliver found one that no shoe could walk on. Its number was $i$, the number whose square is minus one, and he was still proud of it.

"There's an $i$ in these boards," he said. "I bet my pudding on it. For the whole week."

"What pudding?" asked Umber, with interest.

He took the chalk and wrote a large $i$ on the wall beside the door, so that it would be ready.

## Two pages in a notebook

Alice had not looked at the swinging. She had looked at the second board.

"We don't know the machine yet," she said. "We only know that it wobbles. How hard do you have to pull, to hold the boards where you want them?"

There was a spring scale on a nail, for weighing clay. It counted in marks. Alice pushed the first board one finger to the right, and Oliver held the second one exactly where it was. Then they read off how hard each of them had to pull.

"Two marks to the right," said Alice. "I have two springs against me, the one at the wall and the one in the middle."

"One mark to the *left*," said Oliver. "Mine wants to run after yours."

She wrote it down: one finger on the first board costs $(2,-1)$.

"Now the other one," said Oliver. "It'll be something else. That board is newer, and it has twice as many cups on it."

They changed places. The second board went one finger to the right, and the first one had to stay at home. Alice read her scale, and then she read it again.

$$\begin{pmatrix}1\\0\end{pmatrix}\mapsto\begin{pmatrix}2\\-1\end{pmatrix}\qquad\begin{pmatrix}0\\1\end{pmatrix}\mapsto\begin{pmatrix}-1\\2\end{pmatrix}\qquad K=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$$

![Figure 2. Two pages from Alice's notebook. When the first board moves by one finger, the second pulls with one mark. When the second moves, the first pulls with one mark as well.](figs/2-two-pages.svg)

"The same," she said. "What mine did to yours, yours does to mine."

"By chance," said Oliver.

"No." She put her finger on the spring in the middle and pressed it a little. She could feel it with both hands at once, on the right and on the left. "It's *one* spring. It pulls at both ends. It can't pull harder at one end than at the other, because it doesn't know which end is which."

Oliver opened his mouth. Then he looked at his $i$, and he remembered four other numbers, on the wind table under the roof. There too, each rod had passed something on to the other. But one of them had passed on a one and got back a *minus* one.

## An *i* with nothing to do

They looked for the numbers in the way they always did. A road is an arrow that the machine only makes longer or shorter, and the number $\lambda$ says how much.

$$\det(K-\lambda I)=(2-\lambda)^2-1=0\qquad(2-\lambda)^2=1$$

"Something times itself is one," read Alice. "In the week of the storm it was *minus* one."

So $2-\lambda$ was 1 or $-1$, and the numbers were 1 and 3. There was nothing imaginary about them. You could have counted them on one hand.

"With *these* springs," said Oliver, who was thinking of his pudding. "Other springs, other numbers. I only have to find the right ones."

He sat down on an upturned bucket and invented workshops. He took thick springs for the left wall and thin ones for the right wall. He took a middle spring from a railway carriage. In all of them he left the two corners equal, because he believed Alice about the spring that does not know its ends. So each workshop had only three numbers that he could choose, and he gave them names:

$$\begin{pmatrix}a&b\\b&c\end{pmatrix}\qquad\lambda=\frac{a+c\pm\sqrt{(a-c)^2+4b^2}}{2}$$

"It all depends on what's under the root," he muttered. "It only has to go under zero once. Then I have my $i$."

With 3, 0 and 7, he got 16 under the root. With 1, 5 and 1, he got 100. With 6, 2 and 1, it was 41.

He could go on until Saturday. Can he win? You have the four numbers here, and a lock that keeps the corners equal. Try it before you read on.

::: {.play #lost-roads}
![](figs/play-still.svg)

**The machine without roads.** Do the three jobs, and use the button if you think that a job cannot be done. On paper: write four numbers in a square. Under the root stands (difference on the diagonal) × (difference on the diagonal) + 4 × (corner) × (other corner). If it is below zero, no arrow keeps its road.
:::

"It's two squares," said Alice, who had read over his shoulder. "Look at what you've written. Something times itself, and four times something times itself. And there's a plus between them. How should that ever go under zero?"

Oliver looked at it for a long time.

"With the weathervane it went under zero," he said.

"There the corners were one and *minus* one. If you multiply those, you get something negative. But if the corners are equal, they make a square."

Oliver got up, went to the wall and stood in front of his $i$. It was a good one, with a round dot. He left it there, and drew a chair under it so that it could sit down.

"I like custard," said Umber.

## The cross

They still had to find the roads. The number 1 needed an arrow that comes out as it goes in, and that was $(1,1)$. The number 3 belonged to $(1,-1)$.

"What does it *look* like, though?" asked Umber. So they showed her. Alice took one board and Oliver took the other. First they pushed both boards one finger to the right, together. It was easy: one mark each. The middle spring slept, because it was neither pulled nor pressed. Then they pulled the boards against each other, one finger to the right and one finger to the left. Now it was three marks each, and the middle spring groaned.

"Together, and against each other," said Umber. "Like me and my sister. We can't do anything else either."

Alice put it on a map. What the first board did went to the east, and what the second board did went to the north. *Together* became a line that climbed to the right. *Against* became a line that fell to the right. It looked like the cross that a teacher makes beside a wrong sum.

She took a square tile from the shelf and laid it on the cross. The corner fitted as if somebody had cut it for the place.

"The rubber sheet had that too," she said slowly. "In the week of the storm. Its two roads were as square as this. I thought it was luck."

"And it had equal corners," said the professor, who had come in for a jug and was standing in the door. "Two and one, one and two. Shall I tell you why?"

"No!" said both of them.

## What my pull earns on your way

It was Ivo's cart that helped them. In the first week, on the north hill, they had learned what a pull is worth when you do not walk the way that you pull. You multiply the two arrows place by place and you add. If the pull and the way are square to each other, it is worth nothing at all.

Alice wrote down any two places for the boards. If they stand at $(3,1)$, it costs a pull of $(5,-1)$ to hold them there. If they stand at $(1,2)$, it costs $(0,3)$. She gave the first page to Oliver and kept the second.

"Your pull on my way," she said, "and then your way with my pull."

$$\begin{pmatrix}5\\-1\end{pmatrix}\cdot\begin{pmatrix}1\\2\end{pmatrix}=5-2=3\qquad\begin{pmatrix}3\\1\end{pmatrix}\cdot\begin{pmatrix}0\\3\end{pmatrix}=0+3=3$$

They tried two other places, and then two more. It was always the same number on both sides. That was the spring again, which does not know its ends.

"Then take the two roads," said Oliver. He had begun to walk up and down. "On the first road, the pull is the same as the way. Just once. On the second road, the pull is *three* times the way. So when I multiply the two roads, I get a number, and I don't know which one. If I count it from your side, I have it once. If I count it from my side, I have it three times. And it has to be the *same*."

He stopped.

"Which number stays the same," he asked, "whether you take it once or three times?"

Umber was the first to say it. "Nothing," she said.

"*Nothing!*" shouted Oliver. "It's nothing! So they're square to each other! They *have* to be! It isn't luck, and it isn't the springs. It works as soon as the two numbers are different!"

The cups rattled softly on the boards. Euclid had come with the professor, and he now lay between the first board and the second. He opened one eye.

The professor put down his jug and wrote on the wall, just under the chair with the $i$:

> *If each does to the other what the other does to it, the machine has true roads, and they cross like the edges of a door.*

## The mathematical secret

A matrix is **symmetric** if it stays the same when you mirror it in its diagonal: $A^{\mathsf T}=A$. The number in row 1, column 2 is then the number in row 2, column 1, and so on for all pairs. If all the entries are real numbers, two things are always true, for two boards or for two thousand:

1. All the eigenvalues are real numbers.
2. Eigenvectors that belong to *different* eigenvalues are perpendicular.

Everything comes from Alice's rule. A symmetric matrix can move from one side of a dot product to the other:

$$(A\mathbf x)\cdot\mathbf y=\mathbf x\cdot(A\mathbf y)$$

The second fact is what Oliver shouted. If $A\mathbf x=\lambda\mathbf x$ and $A\mathbf y=\mu\mathbf y$, then

$$\lambda\,(\mathbf x\cdot\mathbf y)=(A\mathbf x)\cdot\mathbf y=\mathbf x\cdot(A\mathbf y)=\mu\,(\mathbf x\cdot\mathbf y)$$

If $\lambda$ and $\mu$ are different, then only $\mathbf x\cdot\mathbf y=0$ is possible.

For the first fact, we let the imaginary numbers in, to see if one of them can stay. Let $\lambda=a+bi$ be an eigenvalue with an arrow $\mathbf x$, which may have complex entries. We write a bar over a number when we turn $i$ into $-i$. The machine has only real entries, so $\bar\lambda=a-bi$ is an eigenvalue too, with the arrow $\bar{\mathbf x}$. Now use the rule for $\bar{\mathbf x}$ and $\mathbf x$, and count the same thing from both sides:

$$\bar\lambda\,(\bar{\mathbf x}\cdot\mathbf x)=\lambda\,(\bar{\mathbf x}\cdot\mathbf x)\qquad\bar{\mathbf x}\cdot\mathbf x=|x_1|^2+\dots+|x_n|^2>0$$

This time the number in the brackets is not nothing. So $\bar\lambda$ and $\lambda$ must be the same, and that means $b=0$. The imaginary part has nothing to do here, and it goes and sits on its chair.

![Figure 3. What three machines make of twenty-four arrows as even as the spokes of a wheel. The weathervane sends the east to the north, and it keeps no road. The middle machine keeps two, and they cross at 45 degrees. The boards have equal corners, and their roads cross at a right angle.](figs/3-three-machines.svg)

Do not read the sentence backwards. The machine in the middle of Figure 3, $\begin{pmatrix}2&1\\0&1\end{pmatrix}$, has the real numbers 2 and 1, and still it is not symmetric. Equal corners are enough for real roads, but some machines have real roads without them. Such roads can cross at any angle.

## Puzzles

1. Find the numbers and the roads of $\begin{pmatrix}1&3\\3&1\end{pmatrix}$. One of the numbers is below zero. What does the machine do with the arrows on that road?
2. The machine $\begin{pmatrix}5&2\\2&2\end{pmatrix}$ keeps the road of $(2,1)$. Say where the other road goes, before you do any sum with the machine.
3. Three boards hang in a row. For their machine, which is symmetric, $(1,2,2)$ belongs to the number 5 and $(2,a,-1)$ belongs to the number 2. Which number is $a$?
4. Oliver writes $\begin{pmatrix}1&4\\1&1\end{pmatrix}$ on the wall and says: "The corners are not equal. So it has an $i$." Is he right?

::: answers
**1.** $(1-\lambda)^2=9$, so the numbers are 4 and $-2$. The road of 4 is $(1,1)$, and the road of $-2$ is $(1,-1)$. An arrow on this road comes out twice as long, and it points the other way. **2.** It must be square to $(2,1)$, so it goes along $(1,-2)$. The machine turns $(2,1)$ into $(12,6)$ and $(1,-2)$ into $(1,-2)$, so the numbers are 6 and 1. **3.** The two arrows are square to each other, so $2+2a-2=0$ and $a=0$. **4.** No. Under the root stands $0+4\cdot4\cdot1=16$, and the numbers are 3 and $-1$. Unequal corners *can* bring an $i$, but only if their product is below zero.
:::

## Where the story is not quite true

A real spring gives you exactly twice the pull for twice the way only as long as you do not pull too far, and no two springs are quite alike. The boards on their ropes would also be drawn back a little by their own weight, as every pendulum is. This makes the two numbers a bit larger, and it leaves the corners equal. The scale would have shown a little friction too. What is true without any "nearly" is the reason of Alice: a spring pulls with the same strength at both of its ends.

## On the landing

In the evening they sat on Frederick's landing, where the clay boat ties up. Umber had brought a bowl of custard, and she had eaten Oliver's.

"I'd like to write something on that spring," said Alice. "It hangs there in the middle all day, and nobody ever thanks it." She tore a strip off her notebook, and this is what she tied to it before they went home:

::: verse
| When I step out, you feel a tug
| as strong as mine from you.
| There's just one spring between us both,
| and it can't count to two.
:::

"That's all very well," said Umber. "But why do they *fall*?"

They looked at one another. They had found two numbers, two roads and a right angle, and nobody had thought of the cups for hours.

In the workshop, Frederick had lit his lamp. He sat down at the wheel, as he did every evening, because he liked to throw his cups when the day was over and the clay was cool. They heard the wheel start. They heard his foot, calm and steady.

A little later they heard something else.

*Clink.*

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**How it happened · Would the planets stay?**

Each planet pulls at every other, and so their paths change slowly, over thousands of years. Lagrange and Laplace turned these changes into an equation. If one of its roots was imaginary, a path could change more and more, without a limit. Lagrange had calculated the roots for four planets, and they were real. But the masses were not well known, and with other masses, he wrote in 1784, "perhaps equal or imaginary roots might occur". He asked for a general proof. In 1829, Cauchy published one, in a memoir "on the equation that determines the secular inequalities of the planets". The planets are hardly in it except in the title. Today we read it as the first general proof that the eigenvalues of a symmetric matrix are real.

*Source: F. Brechenmacher, "Algebraic generality vs arithmetic generality", arXiv 0712.2566, with Lagrange in the translation of T. Hawkins.*
:::

::: card
**In their own words · The finger and the stone**

Isaac Newton wrote in Latin, and this is the third of his laws of motion in the English of Andrew Motte: "To every action there is always opposed an equal reaction: or the mutual actions of two bodies upon each other are always equal, and directed to contrary parts." Then he explains it with things from the road: "If you press a stone with your finger, the finger is also pressed by the stone. If a horse draws a stone tied to a rope, the horse (if I may so say) will be equally drawn back towards the stone". That is why Alice reads the same number on both scales. The spring between the boards is the rope, and it is never quite clear who is the horse.

*Source: I. Newton, "Principia", Law III, translated by A. Motte, edition of 1846.*
:::

::: links
**Next tale:** 12.2, *The Concert of the Perpendicular Directions*. A stick, a tray of wet clay, and a scribble that has a frame.

**Look back:** 8.6, *The Arrow in the Imaginary World*, where the $i$ had a lot to do, and 1.4, *The Man Who Pulled for Nothing*, where a pull is worth nothing if the way is square to it.

**A postcard from the station C32** (The Certificate Office): *"Dear Alice, two squares with a plus between them cannot go under zero. We give out stamps for such sums all day, some of them with a thousand squares. Edmund & Sons, Stamp Branch."*

**In the Math3 Handbook:** A1, section 12.1, theorem `thm:symmetric-real-eigenvalues`.
:::
