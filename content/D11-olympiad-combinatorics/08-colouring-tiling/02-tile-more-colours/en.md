---
title: Where Does the Small Tile Go?
form: 2
quote: "It may squeak wherever it likes, as long as it squeaks in time."
by: "The dance teacher, about a tile"
---

A waltz counts to three, and the dance teacher is of the opinion that a floor should do the same. This is why the boards of his large floor are three squares long. But the floor has eight rows of eight squares, which makes sixty-four, and sixty-four boards, chairs or dancers cannot be put into groups of three without one being left over. So when the floor was laid, many years ago, one square stayed open, and somebody closed it with a small brass tile.

The tile squeaks. It squeaks whenever somebody steps on it, and as it lay in the middle of things, somebody always did.

Now the large floor had been taken up for waxing. The teacher, who had both feet on the ground again, walked up and down in front of the pile of boards and made plans. This time the tile would go into the corner behind the double bass, where nobody ever dances.

## Twenty-one boards and a squeak

The rules are the ones of the small floor by the piano, which Alice and Oliver had covered with boards of two squares as well as they could. Only the boards have grown. Each of them now covers three squares in one line, along a row or along a column. No board may lie on another one, stick out or be sawn through. There are $21$ boards and the one tile, which fills a single square. The sum is right: $21\cdot3+1=64$.

![Figure 1. The bare floor with eight rows and eight columns. A board of three may lie along a row or along a column.](figs/01-en.svg)

Where can the small tile lie? Perhaps everywhere, perhaps only in some places. Draw the floor on squared paper, cut twenty-one strips of three squares, use a coin as the tile, and see where your coin ends up.

Oliver did not want to think about the tile before the end. He laid boards as they came. After half an hour all twenty-one were down, and one square was open. He put the tile into it.

![Figure 2. A complete floor. The tile lies in the sixth row and the third column.](figs/02-en.svg)

It was a bad place, in the way of every couple. But now they knew that the floor could be covered, and it seemed a small matter to do it once more with the tile in the corner. So Oliver put the tile into the corner first and laid the boards round it.

Twenty boards went in without trouble. Three squares were open, and one board was left, which covers three squares. They even lay side by side. But they lay round a corner, and the board was straight.

![Figure 3. The tile is in the corner behind the double bass. Twenty boards lie, and the three open squares form a hook.](figs/03-en.svg)

::: {.verse}
**The Corner**

| We laid it where no dancers go,
|     The corner by the wall,
| And twenty boards lay row by row,
|     And that was nearly all.
|
| One board was left, three squares lay bare,
|     And they bent like a knee.
| The board was straight. It covered there
|     Two squares, but never three.
:::

They moved the tile one square along the wall. They tried it near the middle. The plans went up beside the plans of the small floor. To save space, they wrote a square as a pair of numbers, first its row and then its column. So $(7, 8)$ is the square in row $7$ and column $8$.

| Place of the tile | Boards laid | Squares still open |
|---|---:|---|
| row 6, column 3 | 21 | none |
| row 1, column 1 | 20 | (7, 8), (8, 7), (8, 8) |
| row 1, column 2 | 20 | (1, 3), (6, 6), (7, 1) |
| row 4, column 5 | 20 | (1, 4), (4, 6), (6, 6) |

One place had worked, and three had not. But a try that fails says nothing about the next try, and there were sixty more places. What was needed was a reason.

## A question with two answers

On the small floor the reason had been black and white. A board of two squares always covers one black and one white square. So Alice painted the plan of the large floor like a chessboard and looked at a board of three. It covers two black squares and one white one, or two white ones and one black one, and which of the two depends on where it lies.

A colouring is a question that one asks the floor. "How much black, how much white?" is a fair question, but these boards have two answers to it. If the tile lies on white, $32$ black and $31$ white squares are left, and eleven boards of the one kind and ten of the other give exactly that: $11\cdot2+10=32$ and $11+10\cdot2=31$. If the tile lies on black, it is the other way round. So black and white allow every place, even the corner.

One has to ask something that each board answers in the same way, wherever it lies.

## The floor counts to three

The teacher was already asking it. He was walking over his boards to hear whether they lay firmly, and as he walked he counted a waltz. He began in the upper left corner with "one". The next square was "two", the one after it "three", and then he began again. He did the same along the columns. Each word is a colour here, and the pictures write it as 1, 2 or 3.

Each step to the right or down makes the sum of row and column larger by $1$, and it moves the count on by one word. So the word of a square depends only on this sum: $2$ is "one", $3$ is "two", $4$ is "three", $5$ is "one" again. By whatever way he comes to a square, it has the same word.

And now look at a board. Its three squares lie behind each other in one line. So it covers a "one", a "two" and a "three", each of them once. It does so at every place, along a row and along a column. This is the question with a single answer.

![Figure 4. The floor counts to three. Each board covers a 1, a 2 and a 3, whether it lies along a row or along a column.](figs/04-en.svg)

It remains to count how often each word stands on the floor. Squares with the same sum lie on a slanting line, and these lines have $1$, $2$, $3$ and so on up to $8$ squares, and then fewer again down to $1$.

| Word | Sum of row and column | Number of squares |
|---|---|---:|
| one | 2, 5, 8, 11, 14 | $1+4+7+6+3=21$ |
| two | 3, 6, 9, 12, 15 | $2+5+8+5+2=22$ |
| three | 4, 7, 10, 13, 16 | $3+6+7+4+1=21$ |

Twenty-one boards take $21$ squares of each word. What is left for the tile is a "two".

So much for the corner. The corner is a "one". If the tile lies on it, only $20$ "ones" are left, and since each board needs one of them, no more than $20$ boards can be laid, by Oliver or by anybody. With his hook of three open squares he had done the best that can be done.

## The same count from the other side

But the square beside the corner is a "two", and there the boards had not fitted either. There are $22$ squares with a "two", and the count only says that the tile is on one of them. It does not say that each of them will do.

Alice had been watching from the other end of the first row. From there the floor looks just as it does from the left, only the other way round. Suppose that the teacher had begun his waltz in the upper right corner, and had counted to the left and down. Then each board would again cover a "one", a "two" and a "three", there would again be $22$ squares with a "two", and the tile would again have to lie on one of these.

So there are two paintings of the same floor, and the tile has to obey both. Alice did not paint twice. She took a plan and drew a stroke like this, `/`, into each square that is a "two" from the left. On a second plan she drew a stroke the other way, `\`, into each square that is a "two" from the right.

![Figure 5. On the left the 22 squares that are a "two" if one counts from the upper left corner. On the right the 22 squares that are a "two" if one counts from the upper right corner.](figs/05-en.svg)

Then she laid one plan on the other and held them against the light of the glass roof.

![Figure 6. Both plans on top of each other. Where two strokes meet, they make a cross, and there are four crosses.](figs/06-en.svg)

Most of the strokes stand alone. Only four squares have both, and they lie where the rows $3$ and $6$ meet the columns $3$ and $6$. Sixty squares are out of the question, and nobody had to lay a board for it.

One can also find the four without a drawing. A square in row $r$ and column $c$ is a "two" from the left if $r+c$ is one of the numbers $3,6,9,12,15$, so if it can be divided by $3$. From the right the columns have the numbers $9-c$, and so $r+9-c$ must be divisible by $3$, which means that $r-c$ is. Add the two numbers: $(r+c)+(r-c)=2r$. So $2r$ can be divided by $3$, and then $r$ can too. That leaves the rows $3$ and $6$, and since $r+c$ is divisible by $3$, the column is also $3$ or $6$.

Is the tile really able to lie at all four? For row $6$ and column $3$ we have seen a floor. For the other three places nobody has to lay a new one. Turn the whole floor, with its boards and its tile, by a quarter, and again, and once more.

![Figure 7. The floor of Figure 2 and its three turns. The tile comes to all four crosses.](figs/07-en.svg)

So the answer is complete. These four places are possible, because here are the floors, and all others are impossible, because of the two counts.

## As many colours as a board is long

Behind the hall there is a balcony, six by six squares without any posts, and the teacher wanted boards of four squares for it. The area is right, $36=9\cdot4$. On a chessboard there are $18$ black and $18$ white squares, and each board of four covers two and two. So two colours forbid nothing.

But a board of four should be asked to count to four. Then it covers each word once, and the floor should have each word nine times. It has them $9$, $10$, $9$ and $8$ times. Nine boards cannot lie there.

![Figure 8. The balcony counts to four. Two strips can be filled with boards. The corner of two by two squares has no 4, but it has two squares with a 2.](figs/08-en.svg)

The picture shows where the trouble sits. A strip of four rows can be filled with boards, and so can a strip of four columns below it. Such strips hold each word equally often. What remains is a corner of two by two squares, and its words are $1,2,2,3$.

The same happens with longer boards. Take boards of six squares and a floor of eight rows and nine columns. The area is right, $72=12\cdot6$. Cut off six rows and then six columns. A corner of two rows and three columns remains. Its first row has the words $1,2,3$, and its second row has $2,3,4$. Look at the "three" at the end of the first row. In the second row it stands one square further to the left. So the corner has two "threes", and a fair share of its six squares for six words would be one. The strips hold each word equally often, and so the whole floor has a "three" too many: $13$ of them for twelve boards.

Now take any floor of $a$ rows and $b$ columns and boards of any length $k$. If $k$ divides $a$ or $b$, the boards fit, one behind the other in straight lines. If $k$ divides neither, cut off strips until a corner with $r$ rows and $s$ columns remains, both smaller than $k$. Turn the floor so that $r$ is not larger than $s$. The word at the end of the first row of the corner stands in each of its $r$ rows, each time one square further to the left.

How often may it stand there? The corner has $r\cdot s$ squares for $k$ words, so a fair share is $\dfrac{rs}{k}$. This is less than $r$, because $s$ is less than $k$. So the corner has too many of this word. The strips are fair to all words, so they cannot make up for it. The whole floor has too many of it, and the boards do not fit.

## The road so far

![Figure 9. From one covered floor to the four places, and to boards of any length.](figs/09-en.svg)

The tile went into the third row and the third column, which is as near to the double bass as a tile may be. It was still in everybody's way. But the teacher noticed that from whichever of the two upper corners he began to count, it lay on a "two". Since then the waltz in the eighth hall goes one, squeak, three, and people come from other halls to hear it.

::: {.verse}
**One, Two, Three**

| Each board takes one, each board takes two,
|     Each board takes three as well.
| One "two" is left when they are through,
|     And there the tile must dwell.
|
| Count from the left, count from the right,
|     And mark what both allow.
| Four crosses have come into sight,
|     And boards lie round them now.
:::

For the balcony he crossed out the boards of four and wrote to the joiner that he needed other pieces, nine of them, also with four squares each. He did not say which shape. What does one ask a piece of wood that is not straight?

## The mathematical secret

> **Counting to $k$.** Give the square in row $r$ and column $c$ one of $k$ colours, in turn: each step to the right or down goes to the next colour, and after the last one comes the first. Then two squares have the same colour exactly when their sums $r+c$ leave the same remainder after division by $k$.
>
> A board of $k$ squares in one line covers **each of the $k$ colours once**, at every place.
>
> **Boards of one length.** A floor of $a$ rows and $b$ columns can be covered with boards of $k$ squares if and only if $k$ divides $a$ or $k$ divides $b$.
>
> **The small tile.** If $21$ boards of three squares and one tile cover the floor of eight by eight, the tile lies in row $3$ or $6$ and in column $3$ or $6$. Each of these four places is possible.

One writes $r+c\equiv0\pmod 3$ for "the sum $r+c$ leaves the remainder $0$ after division by $3$". With this sign the two counts say $r+c\equiv0$ and $r-c\equiv0\pmod3$. The second count came from the first one without any new work, because a mirror turns the floor into itself. This is worth trying whenever a colouring leaves too many places: turn it or mirror it, and keep only what both allow.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ask what each piece answers alike | A board of three says one, two, three | Choosing the colours, as many as the board is long |
| Two answers decide nothing | $32$ and $31$ for every place of the tile | Knowing when to look for other colours |
| One place is left over | $21$, $22$, $21$ | Finding where the odd piece must lie |
| Use the mirror | Strokes `/` and `\` that make four crosses | Getting a second condition for nothing |
| Allowed is not yet possible | The "two" beside the corner | Remembering to show a real floor |

## Think about it

1. A floor has seven rows and seven columns. It is covered with sixteen boards of three squares and one small tile. Count to three from the upper left corner. Which word has one square more than the others? Can the tile lie in the corner?
2. Can a floor of ten by ten squares be covered with $25$ boards of four squares? Do black and white forbid it?
3. Somebody offers fifteen tiles of two by eight squares for a floor of twelve by twenty. The area is right, $15\cdot16=12\cdot20$, and he says that the tiles may be turned. Why can you send him away? Think of each tile as sawn into two long boards.

::: {.answers}
**Answers.** 1. The word "one", with $17$ squares against $16$ and $16$. The corner is a "one", from the left and from the right, so nothing forbids it. And it works: cover the rest of the first row with two boards, and then fill the six other rows with standing boards, three squares high. 2. No. Neither side can be divided by $4$, and the words have $25$, $26$, $25$ and $24$ squares. Black and white do not forbid it, because the floor has $50$ of each and a board covers two and two. 3. A tile of two by eight is the same as two boards of eight squares side by side. If the tiles covered the floor, so would boards of eight. But $8$ divides neither $12$ nor $20$.
:::

## History notes

**Three colours in 1954.** The question about the $21$ boards and the single square was solved by Solomon Golomb in a paper of 1954 in the *American Mathematical Monthly*. He painted the chessboard in three colours, found $22$ squares of one of them, and then used the mirror images and the turns of the board to get from $22$ places to four. In 1989 Joe Roberts gave another solution, in which the colours are replaced by powers of a number whose third power is $1$. The two solutions find the same four squares.

*Source: Alexander Bogomolny, "Straight Tromino on a Chessboard", [cut-the-knot.org](https://www.cut-the-knot.org/Curriculum/Combinatorics/TroMonomino.shtml).*

**Bricks in a box.** In 1969 the Dutch mathematician Nicolaas de Bruijn published a short paper with the title "Filling boxes with bricks". He asked which boxes can be packed full with bricks that are all alike, if all sides are whole numbers. He showed that if the box can be packed, then each side of the brick divides at least one side of the box. This does not work backwards. A flat brick of $2$ by $3$ does not even lie on a floor of $1$ by $6$, although $2$ and $3$ both divide $6$. For a brick that is $k$ long and $1$ wide it does work backwards, and this is our rule for boards on a floor.

*Source: Federico Ardila and Richard P. Stanley, "Tilings", 2005, [arXiv math/0501170](https://arxiv.org/abs/math/0501170), the list of references with its comments.*
