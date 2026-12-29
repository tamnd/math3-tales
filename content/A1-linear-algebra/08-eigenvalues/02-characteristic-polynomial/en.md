---
title: The Equation That Finds the Special Arrows
---

::: sofar
**The story so far.** On Monday, the morning after the storm, a rubber sheet turned almost every arrow that was drawn on it. Two roads did not turn, and Alice found the second one only because the cat had stepped on it. So Oliver owes a week of washing-up, and Alice has a question: how do you find those roads without a cat?
:::

On Tuesday somebody knocked so hard that the cat got up.

It was Nell the sailmaker. She had a pencil behind each ear, and she did not sit down. The storm had torn eleven sails. The regatta was on Sunday. And a branch had come through the roof of her loft and landed on the pattern board.

The pattern board filled half of the floor. At one end was a small table with a pointer. You drew a little sail on paper, you moved the pointer along it, and at the other end a piece of chalk on long wooden arms drew the same sail on the floor, big enough to cut.

"Four times as big, and nothing turned," said Nell. "That was last week. Now look."

They looked. On the paper was a neat little sail. On the floor was something that leaned over, like a person who tries to hear what they are saying in the next room.

![Figure 1. The bent pattern board. The small sail on the table is what Nell draws. The large one on the floor is what she gets.](figs/1-loft.svg)

"Can nobody bend it back?" asked Alice.

"The smith can. After nine other people. After Sunday." Nell took one of the pencils from behind her ear and put it back. "I can work with a crooked board. A sail hangs on two long seams, and the rest may lie as it likes. But I lay the cloth by the paper. If the board turns a seam, then the seam runs across the thread, and the wind will find out. So give me two lines that this board does not turn. And tell me how much longer they get, because I must buy the thread today. Edmund closes at five."

Everybody looked at Alice, and Alice looked at Euclid.

Euclid walked once around the board, found a folded sail with the sun on it, and lay down.

"We don't need a cat," said Oliver. "We need patience."

This surprised them all.

## A hundred and eighty lines

First he measured the board. A line one foot to the east came out as $(4,2)$. A line one foot to the north came out as $(1,3)$. After that he tried directions, one for each degree. Half a circle is enough, because each road has two ends. Alice kept the list.

By eleven o'clock Oliver was white up to the elbows, and he had a line. It was the one at 45 degrees. It went in as $(1,1)$ and came out as $(5,5)$, five times as long and not turned at all.

"One," said Nell. "I need two."

By one o'clock he had tried all hundred and eighty. None of the others had kept its direction. Oliver took the chalk and wrote on the wall, between two orders for flags: *This board has only one road.* This time he wrote it himself.

"I have tried every direction there is," he said.

"Every *whole* direction," said Alice. She held the list up to the window. "Look at this one. At 64 degrees below east, your line turned a little to the right. At 63 degrees it turned a little to the left. What does it do in between?"

![Figure 2. How far the board turns each line, for the directions from 68 to 59 degrees below east. The dots go from one side to the other, and no dot is on the line in the middle.](figs/2-between.svg)

Oliver tried 63 and a half. The line turned by one tenth of a degree.

"There you are," he told Nell. "Nearly."

"Nearly," said Nell, "is how sails tear."

So he could try tenths of a degree. After that he could try hundredths. There were more directions between those two dots than there was chalk in the town, and it was already past one.

## Oliver takes something away

They had soup in the loft, and Oliver washed the plates, because a week is a week wherever you eat.

"What annoys me is the stretching," he said into the sink. "Each line comes out four or five times as long. I have to walk to the other end of the loft to see if it has turned. If somebody took the stretch away, I could see the turn from here."

"How much would you take away?" asked the professor.

"For my good line? Five times the line itself. So $(5,5)$, take away five times $(1,1)$." He stopped, with a plate in his hand. "Then there is nothing left."

"A short line?" asked Alice.

"No line. It's gone."

Alice put down her spoon. She had seen arrows vanish before. It was in the hall of gates, and there was only one kind of gate that could do it.

"Only a gate that squashes the whole field flat can make an arrow vanish," she said. "If the field still has room in it, then every arrow is still there. And to know if a gate is flat you don't try arrows. You only need its four numbers."

She wrote the board on the back of an order, and took five times the line away from it. A line to the east loses five steps east. A line to the north loses five steps north. So only two of the four numbers change:

$$\begin{pmatrix}4-5&1\\2&3-5\end{pmatrix}=\begin{pmatrix}-1&1\\2&-2\end{pmatrix}$$

Then she worked out how big a square of one foot becomes: $(-1)(-2)-1\cdot2=0$. It was as flat as a plate.

"Very nice," said Nell from the door. "But you knew about the five."

It was quiet. The water ran. Then Oliver turned round so fast that the plate went with him.

"Take away something *else*!" he said. "Take away three. If there is a line anywhere that gets three times as long and does not turn, it will vanish, and the square will be flat. If the square is not flat, there is no such line. Not at 63 degrees, not at 63 and a half, not anywhere. I don't have to try the directions. I have to try the *numbers*!"

## One square instead of all the lines

Oliver called out the numbers, and Alice drew what was left of the square.

| Oliver takes away | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Size of the square | 10 | 4 | 0 | −2 | −2 | 0 | 4 |

A minus sign means that the square has been turned over, like a pancake. That is not flat. But at two, it was.

![Figure 3. The same square, after Oliver has taken away 0, 1, 2, 3, 4 and 5 times the line. Twice it has no room left in it.](figs/3-squares.svg)

"Two!" said Oliver. "There is a line in this loft that gets exactly twice as long and does not turn."

"Where?" asked Nell.

The children looked at each other.

"We don't know where," said Alice. "We only know that it is there, and how much it grows. It is like finding somebody's shoe size."

"And is there a third one? At two and a half? At a hundred?"

For that, Alice needed one more line on the back of the order. She did not take away a number. She took away a letter, and let it be any number that it liked:

$$(4-\lambda)(3-\lambda)-2=\lambda^2-7\lambda+10=(\lambda-2)(\lambda-5)$$

"Two things multiplied give nothing only if one of them is nothing," she said. "So it is two, or it is five. There is no third one, not even between the numbers that we tried."

Oliver went to the wall, crossed out *only one*, and wrote *two*.

"I tried a hundred and eighty directions and missed one," he said. "I tried seven numbers, and now I know that I have missed nothing."

But Nell had stopped listening at the word five. Five times as long and twice as long: that was enough to buy thread. She reached Edmund's shop at four minutes to five, and he weighed the thread twice.

Now you may take something away.

::: {.play #take-away}
![](figs/play-still.svg)

**The sail loft.** Move the slider to take a number away from the board. Find every number that squashes the square flat. Then try the other machines: one of them never goes flat. On paper or on an e-reader, use the table and draw the square for 6.
:::

That evening the professor wrote one sentence in Oliver's notebook:

> *Do not ask the arrows, because there are too many of them. Ask the machine for its numbers.*

## The mathematical secret

An arrow $\mathbf v$ keeps its road and becomes $\lambda$ times as long if $A\mathbf v=\lambda\mathbf v$. Let $I$ be the machine that changes nothing. Then we can bring everything to one side:

$$(A-\lambda I)\,\mathbf v=\mathbf 0$$

So the new machine $A-\lambda I$ makes an arrow vanish that was not zero. A square machine can do this only if its determinant is zero. This is the whole secret:

$$\lambda\text{ is an eigenvalue of }A\iff\det(A-\lambda I)=0$$

The direction of the arrow has gone out of the question. Only one unknown number is left. For any machine with four numbers, the equation is

$$\det\begin{pmatrix}a-\lambda&b\\c&d-\lambda\end{pmatrix}=\lambda^2-(a+d)\lambda+(ad-bc)=0$$

The left side is called the **characteristic polynomial** of $A$. Books often write it as $\det(\lambda I-A)$. For some sizes of machine this changes the sign, but it never changes the answers. A machine with $n$ rows gives an equation of degree $n$, so it has at most $n$ eigenvalues.

## Two numbers that were there all the time

Alice looked at the equation $\lambda^2-7\lambda+10=0$ for longer than she needed to.

"Seven is four and three," she said. "Those are the two numbers on the slope of the board, from the top left to the bottom right. And ten is how much the board makes a field grow."

"And two and five make seven," said Oliver. "And two times five is ten."

It is always so. The sum $a+d$ is called the **trace** of the machine. For two rows, the two eigenvalues add up to the trace and multiply to the determinant:

$$\lambda_1+\lambda_2=a+d\qquad\lambda_1\lambda_2=ad-bc$$

"Then Monday's rubber sheet," said Oliver, "has two and two on the slope, which is four. And it makes a field three times as big. Two numbers that make four, and three when you multiply them." He counted on his fingers, but only for show. "One and three. That took me two seconds. On Monday we needed a cat."

## Puzzles

1. A machine has the numbers $\begin{pmatrix}3&1\\0&8\end{pmatrix}$. Which numbers can you take away so that the square goes flat?
2. The trace of a machine is $5$ and its determinant is $6$. What are its two eigenvalues?
3. Do the same with the sliding cards from tale 8.1, $\begin{pmatrix}1&1\\0&1\end{pmatrix}$. How many numbers do you find?
4. For people with sharp eyes: in Figure 3, the flat square for the number 5 lies along a line. Read the direction of that line from the picture, and send it through the board.

::: answers
**1.** $3$ and $8$, because $(3-\lambda)(8-\lambda)-1\cdot0$ is zero only for these two. A zero in the corner lets you read the answer from the slope. **2.** $2$ and $3$. **3.** Only the number $1$, but the equation $(1-\lambda)^2=0$ says it twice. The cards had only one road. Tale 8.5 is about this. **4.** One step back and two steps up: the arrow $(-1,2)$. The board makes it $(-2,4)$, twice as long and not turned. You have found the second road one tale before Oliver. The second card below says why it had to be there.
:::

## Where the story is not quite true

A real drawing board with bent arms would not only lean. It would also make straight lines a little curved, and then four numbers are not enough to describe it. And the children were lucky that 2 and 5 are whole numbers. Most machines have eigenvalues such as $4.302\ldots$, and nobody finds those by calling out numbers. For two rows there is a formula from school. For five rows or more there is no formula with roots that always works. The real Abel proved the reason for that. Computers do not solve this equation for large machines. They do something that looks more like the game that Oliver played on Monday, and tale 8.8 tells how.

## On the landing

Nell did not trust anything that she could not tie a knot in. So Alice wrote the rule on the label of the spool, in words that a sailmaker could use.

::: verse
| Take a stretch from the board, and then look at the square.
| Is it flat as a plate? Then a line is out there.
| Is there room in it still for a mouse or a cat?
| Then no line in the world has a stretch such as that.
:::

"Out *there*," said Nell. She pulled the thread to see if it was strong. "That's my trouble. I have thread for a seam, and I have no seam. I cut at eight tomorrow morning. Bring me the line, not its shoe size."

From the landing they could see the boats that the storm had taken. On Monday evening, just because it looked odd, Alice had marked on the old chart of the bay where the red one lay: six squares east of the middle and none to the north. Now she looked again. It was at five squares east and one north.

"The wind has pushed it," said Oliver.

There was no wind. But above them, on the professor's roof, the weathervane went round and round.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Where the word comes from · The equation of the centuries**

In old books, the equation of this tale is called the *secular equation*. The word comes from the Latin for an age or a century. Laplace and Lagrange had asked what the solar system does in the long run, and an equation of this kind belongs to that question. In 1829 Cauchy put the slow changes of the planets into the title of a paper about it. Later Sylvester put the planets into a title too, and that title said even less about what was in the paper. The planets have left the equation, but the word is still used by people who write programs for computers.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter E, MacTutor.*
:::

::: card
**Who was it? · The lawyer who did not finish the proof**

Arthur Cayley worked as a lawyer in London for 14 years, to earn the money for his mathematics. In those years he published about 250 papers. In 1858 he wrote that you can put a machine into its own equation, and nothing is left. For Nell's board this says: take away 5, then take away 2, and every arrow vanishes. He proved it for two rows and said that he had checked it for three. For the rest, he wrote that he had "not thought it necessary to undertake the labour of a formal proof". Frobenius proved it for all sizes, and he gave the honour to Cayley.

*Source: MacTutor, "Arthur Cayley" and "Matrices and determinants".*
:::

::: links
**Next tale:** 8.3, *A Family of Arrows That Stay*. The two numbers get their roads.

**Look back:** 7.1, *The Field That Became a Parallelogram*, where four numbers tell how big a field becomes, and 6.2, *The Things That Vanish at the Gate*.

**A postcard from the station S15** (Polynomials and Quadratic Equations): *"Dear Oliver, two numbers that make seven, and ten when you multiply them? In our square we let the fountain draw the curve, and we look where it meets the ground. Edmund & Sons, Fountain Branch."*

**A postcard from the station N4** (Ordinary Differential Equations): *"Dear Alice, the rule of our mill is $y''=7y'-10y$. We tried growing things, and got your equation. Only two kinds of growth fit: $e^{2t}$ and $e^{5t}$, and mixtures of them. Edmund & Sons, Mill Branch."*

**In the Math3 Handbook:** A1, section 8.2, definitions `def:characteristic-polynomial` and `def:trace`, and theorem `thm:eigenvalue-root`.
:::
