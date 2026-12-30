---
title: A Penny for the Goat
form: 2
quote: "Please put everything back in its place. If you have forgotten the place, put it where it looks as if it had always been."
by: "Notice in the kitchen of the ferry house"
---

When a ferry arrives for the first time in its life, somebody has to pay for the rope. The bill came the next morning, on two sheets of paper, one from each of the two sheds. Each sheet asked for $144$ pennies. The rope makers are married, and they agree on one thing only: both must be paid the same.

Fenoth, the ferrywoman, pushed the breakfast aside and emptied her cash box on the kitchen table. By evening Alice and Oliver had used the pennies, the bill and the passenger book for things that were not on the bill. You can do them too. You need some pennies, two sheets of paper, and somebody who likes to read numbers aloud.

## The laboratory

### First experiment: two equal squares

Each rope maker wanted the money laid out as a square, so that one could see at a glance that nothing was missing. The two squares had to be equal, for the sake of peace at home. For $144$ pennies this is easy: $12$ rows with $12$ in each. But Fenoth keeps her own pennies in one large square, and she wanted to bring that to the table. So she looked for a large square that can be laid out again as two equal small ones, without a penny too many and without a penny too few. Behind the house lives a goat with a contract. Whatever is left over belongs to him.

Take pennies, buttons or dry beans. Lay a square of $3$ rows with $3$ in each, and make two equal squares of it. They can have $2$ rows of $2$ each. That needs $8$, and one penny is left over. Now guess: is there a large square with which it comes out even? Try them up to $7$ rows of $7$ before you read on.

| Rows in the large square | Its pennies | Rows in each small square | Pennies in both | What happens |
|---:|---:|---:|---:|---|
| 3 | 9 | 2 | 8 | 1 left over |
| 7 | 49 | 5 | 50 | 1 missing |
| 17 | 289 | 12 | 288 | 1 left over |
| 41 | 1681 | 29 | 1682 | 1 missing |
| 99 | 9801 | 70 | 9800 | 1 left over |

![Figure 1. Nine pennies make two squares of four, and one penny is left over. Two squares of twenty-five need one penny more than forty-nine.](figs/01-en.svg)

It never comes out even. If it did, the rows of the large square, divided by the rows of a small one, would be a fraction whose square is $2$. There is no such fraction, and this was the whole trouble with the first landing. So the best you can hope for is to miss by one penny, and the table does it in each line.

Each line comes from the line above it. Add the two old numbers of rows, and you have the new small square: $3+2=5$. Add the small number once more, and you have the new large one: $5+2=7$. Why the miss is always one penny, and why the penny is in turn left over and missing, is a puzzle on this page.

The bill was for $144$ and $144$, which is $288$ together, so Fenoth took the third line. She laid $17$ rows of $17$ on the table, paid both sheds, and carried the last penny out to the goat. He turned it over with his lip, to see whether there was grass on the back.

### Second experiment: the river in a sheet of paper

The bill was written on ordinary paper of the size A4, which is $210$ millimetres wide and $297$ long. Take two such sheets. Fold the first one so that the short side at the top comes to lie exactly along the long side on the right. The crease starts at the corner between these two sides and runs slantwise to the long side on the left. It is the diagonal of a square whose side is the short side of the sheet. So this sheet has a river in it, $210$ millimetres wide, and the crease is the ferry rope.

Now lay the crease along the long side of the second sheet. How well will it fit?

![Figure 2. The blue short side is folded over onto the blue part of the long side. The crease is the diagonal of a square, and as far as anybody can see it is as long as the long side of the second sheet.](figs/02-en.svg)

You will hardly find a gap. If the short side counts as one length, then the long side is almost as long as the way from the start of the rope to the gate, and there is a reason for it. Cut a sheet in half across its long side. You get a smaller sheet of the same shape. If the short side of the large sheet is $1$ and its long side is $x$, then the half sheet has the sides $\frac x2$ and $1$. The same shape means that the long side is the same number of times the short one:

$$\frac x1=\frac1{x/2},\quad\text{so}\quad x^2=2.$$

Whoever wants to halve paper again and again, and always get the same shape, needs a side that ends at the gate. But a paper maker has a ruler with millimetres, and that is a rope with fractions. He has to stop at the nearest mark. Shorten $297/210$ and you get $99/70$. This is the last line of the penny table, so the sheet is too long, as the $9801$ pennies were too many. The crease should have about $296.98$ millimetres, and the sheet has $297$. The difference is less than a fiftieth of a millimetre, and no fold is as exact as that. The paper maker does what the cat did on the first day at the landing: he takes the last little bit in his stride.

(If your paper has another size, cut two sheets of $21$ by $29.7$ centimetres.)

### Third experiment: the passenger who is not in the book

At each place between $0$ and $1$ on the ferry rope there is one passenger, and in the passenger book each line holds one place. Alice says that she can always name somebody who is not in the book. She takes the whole piece from $0$ to $1$ as her box. For each line that is read to her she cuts the box into three equal parts and keeps the leftmost part in which the place of this line does not lie. If the place is outside the box anyway, she keeps the left part. After the last line she names the passenger in the middle of her box.

This time you are the one who writes the book. On line $1$ stands $0.2$. This place lies in the left third, so Alice keeps the middle one, and at its middle she finds the passenger at $0.5$.

::: {.play #unlisted-passenger}
![Figure 3. The book has one line, and the coloured third is Alice's new box. She names the passenger in the middle of it.](figs/03-en.svg)

**Can you add three more lines so that she still names 0.5?** Say first what you will try. Then put the passenger whom she names into the book and let her have it read again. How often must you do this until nobody is missing?

On paper it is a game for two. You are Alice, and a friend writes the book.

1. Draw a line of $81$ millimetres. It is your first box, and the whole millimetres on it are the places.
2. The friend names a place. The first one has to be $20$.
3. You cut your box into three equal parts. Keep the leftmost part in which the place does not lie, not even at an end. This part is your new box.
4. Do steps 2 and 3 four times in all. Your boxes are then $27$, $9$, $3$ and $1$ millimetre long.
5. The friend wins if the middle of your last box is at $40.5$. If it is anywhere else, you win.
:::

Here is what happens. Read it when you have tried.

| The book, line by line | What Alice keeps | Her last box | She names |
|---|---|---|---:|
| 0.2, 0.5, 0.35, 0.39 | middle, left, middle, left | 0.370 to 0.383 | 0.377 |
| the 0.377, then these four | left, five times | 0 to 0.004 | 0.002 |
| the 0.002, then these five | middle, middle, then left | 0.444 to 0.446 | 0.445 |
| 0.2, 0.4, 0.45, 0.49 | middle, four times | 0.494 to 0.506 | 0.5 |
| the 0.5, then these four | left, five times | 0 to 0.004 | 0.002 |

On the first page you read out $0.5$ itself, and she runs away from it. To hold her there you must read a place in the left third of her box each time, so that she keeps the middle one. Line $2$ has to be from $0.34$ to $0.44$, line $3$ from $0.45$ to $0.48$, and line $4$ can only be $0.49$. On the line of $81$ millimetres these are $27$ to $35$, $36$ to $38$, and $39$. With hundredths there is no fifth line that holds her.

And it does not help to put her passenger into the book. He gets line $1$, the book is read again, the boxes become others, and at the end there stands somebody else. The game has only a few lines. A book with endless lines has no last box, so Alice cannot take the middle of it. There she needs the twelfth rule of the rope, the completeness axiom: closed boxes, each inside the one before, always have a place in common.

## Puzzles

1. The ferry goes from mark $1$ to mark $4$ and stops once on the way, wherever the passenger likes. For which stops is the whole way as short as without a stop? For which stops is it exactly $5$ lengths long?
2. A set of socks hangs on the rope, and its supremum is $s$. The wind takes some of the socks, but not all. Can the supremum of the rest lie before $s$? At $s$? Beyond $s$?
3. Find a fraction between $\sqrt2$ and $1.42$. Then find a number between them that is not a fraction.
4. Which is larger, $\sqrt2+\sqrt3$ or $\sqrt{10}$? Do it without a calculator.
5. A large square has $a$ rows, each of the two small ones has $b$, and one penny is left over. Show that in the next line of the penny table one penny is missing.
6. In the third experiment, with places in hundredths, Alice never keeps the right third. Why not? What would have to stand on line $1$ to make her do it?
7. Ribbons are laid along the rope. Each covers a piece of some length, and no two overlap. Can there be so many of them that they do not fit in a book with endless lines?
8. In the left shed a place is the heap of all fractions before it. Take the heaps of $2$, $1\frac12$, $1\frac13$, $1\frac14$ and so on, and keep only the fractions that lie in all of them. Is this again a heap that the left shed accepts?
9. Two parcels contain closed boxes, one inside the other without an end, and in both parcels the lengths go to $0$. Box $1$ of the one has a place in common with box $1$ of the other, box $2$ with box $2$, and so on. Is the same place in both parcels?

::: {.answers}
**Answers.**

1. For all stops from $1$ to $4$ the way is $3$ lengths, as without a stop. A stop outside costs twice its distance from the nearer end. For $5$ lengths this distance is $1$, so the stop is at $0$ or at $5$.
2. Before $s$: from $1,2,3$ the wind takes the $3$. At $s$: from $\frac12,\frac23,\frac34$ and so on it takes the first one, and the supremum is still $1$. Beyond $s$ is impossible, because no sock had passed $s$ before the wind came.
3. For example $\frac{17}{12}$. It is about $1.4167$, and its square is $\frac{289}{144}$, a little more than $2$. The number $\sqrt2+\frac1{1000}$ is about $1.4152$. If it were a fraction, one could subtract $\frac1{1000}$, and $\sqrt2$ would be a fraction, too.
4. Compare the squares. They are $5+2\sqrt6$ and $10$, so the question is whether $2\sqrt6$ is less than $5$. The squares of these are $24$ and $25$. So $\sqrt{10}$ is larger.
5. The next line has $a+2b$ and $a+b$ rows. Now $(a+2b)^2-2(a+b)^2=a^2+4ab+4b^2-2a^2-4ab-2b^2=2b^2-a^2$. So the difference keeps its size and changes its sign. If it was $1$, it is now $-1$, and one penny is missing. In the line after that it is $1$ again.
6. She keeps the right third only if the place lies in both of the others, and that is where they meet. On line $1$ this is $\frac13$. Later her box begins at a place such as $\frac k9$ and has the length $\frac19$. Its left and its middle third meet at $\frac k9+\frac1{27}=\frac{3k+1}{27}$. The top $3k+1$ cannot be divided by $3$, so nothing can be shortened, and the $27$ stays below. With $3$, $27$, $81$ and so on in place of $9$ it is the same. But a fraction with $100$ below it never gets a bottom that $3$ divides, shortened or not.
7. No. Each ribbon covers a fraction inside its piece, and two ribbons never cover the same one there. All fractions of the whole rope fit in one book: first those whose top and bottom add up to $1$, then to $2$, then to $3$ and so on, each with a plus and with a minus. For each sum there are only a few, so each fraction gets a line. Go through this book line by line, and enter each ribbon when the first fraction inside it comes up. Each ribbon gets a line.
8. No. A fraction up to $1$ lies in all the heaps, and $1$ itself does, too. A fraction beyond $1$ is not in the heap of $1+\frac1n$ when $n$ is large enough. So exactly the fractions $q\le1$ are left, and this heap has a last one. The left shed accepts it when you sweep out the $1$. Then it is the heap of $1$.
9. Yes. Suppose that the places were different, with the distance $d$ between them. From some number on, all boxes of both parcels are shorter than $\frac d2$. Take two boxes with such a number and a place that they have in common. From there it is less than $\frac d2$ to each of the two places, so by way of it one gets from one to the other in less than $d$. But a stop never makes a way shorter.
:::

## The notebook of the chapter

After supper Alice ruled a page in her notebook. She wanted the whole chapter on it.

| The question | What the chapter answers | What to watch out for |
|---|---|---|
| Is there a mark at the landing? | No fraction has the square $2$. | Fractions come nearer than any distance you name, and still none is there. |
| What may one do with marks? | Eleven rules say it. From them it follows that $\lvert x-z\rvert\le\lvert x-y\rvert+\lvert y-z\rvert$: no stop makes the way shorter. | The fractions obey all eleven, so these rules do not see the hole. |
| How does one name a place without a name? | By a crowd: $\sup A$ is the first place that nobody in $A$ passes. The twelfth rule says that it exists if $A$ is not empty and has an upper bound. | It need not belong to $A$. |
| Do equal steps pass each place? | Yes. So $\frac1n$ gets below each number above $0$, and between any two places there is a fraction. | Steps that shrink may never arrive. |
| Is there a square root of $2$? | Yes. The first place that is not too small is not too large either. | The proof gives no digits. Halving gives them. |
| Is something in all the boxes? | Yes, if they are closed and each lies inside the one before. If the lengths go to $0$, it is one place. | Without the ends they can be empty. |
| Do all places fit in a list? | The fractions do. The places between $0$ and $1$ do not. | First comes the whole list, and then the one who is missing. |
| What is such a number made of? | Of heaps of fractions, or of rows of fractions. All ropes that obey the twelve rules are one rope. | Do not take the yarn for the number. |

The first two lines of the page do without the twelfth rule. In each of the others it does some of the work.

Fenoth had written this down in her own way, with a needle. The coat that she wears on the ferry has eleven pockets. In the night she had sewn on a twelfth.

![Figure 4. The coat of the ferrywoman, with eleven full pockets and a new one.](figs/04-en.svg)

::: {.verse}
**The Twelfth Pocket**

| Her coat had pockets, ten and one:
| A peg, a ball of string,
| A sock, a stamp, a currant bun,
| A bolt without a ring,
|
| A bill for ferry pence, all paid,
| A snail, a crust, a key,
| And, safe at last, the thing mislaid
| By Oliver: a pea.
|
| But something fell out every time
| She turned, or ran, or sat.
| It had no name. It had no rhyme.
| She blamed it on the cat.
|
| She sewed a twelfth one late last night.
| She reached inside: it's there,
| A single place, exactly right,
| And thinner than a hair.
:::

## The next door

In the evening the rope was paid for, and the goat slept on his penny. Alice and Oliver sat on the landing and watched somebody in a small boat light a row of lamps that led across the water. The first lamp stood halfway to the other bank. The second stood in the middle of what was left, the third in the middle of what was left after that, and so it went on.

"Where is the last one?" asked Oliver. There was none. Yet there was no doubt about where they were all going.

"They come nearer and nearer to the bank," he said, and it sounded as if everything had been said. Alice looked past the bank, to the church on the hill behind it. Each lamp stood nearer to the church than the one before, too. But no lamp would ever come near the church.

![Figure 5. Each lamp is nearer to the bank than the one before. Each is also nearer to the church.](figs/05-en.svg)

So "nearer and nearer" is not enough. There must be something that is true of the bank and false of the church, and one must be able to say it without waiting for a last lamp. What does it mean to come nearer and nearer without a last step, and to *this* place and no other?
