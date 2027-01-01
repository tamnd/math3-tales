---
title: The Cloakroom after Eleven
form: 2
quote: "Please put everything back where you found it. If you no longer know where that was, you have understood this chapter."
by: "The last line on the sheet on the counter"
---

At eleven Jorlisk handed over the last coat, told the stove to go out, and went up to bed. On the counter she had left what the day had left to her: the bowl with the tickets, a pencil, some string, a plate with a button on it, and a pack of cards that nobody had fetched for two years. Under the plate lay a sheet of paper. First guess, it said, then count.

What you need for the experiments is in every home. The boxes are not on the list. You have to find them yourself. What came out for us stands after the answers to the puzzles.

## The laboratory

### First experiment: a button goes round a plate

You need a plate, a button, a sheet of paper and a pencil. Lay the plate on the paper, draw a line round it and take it away. Mark seven places on the line, about equally far apart, and number them from $0$ to $6$. The button begins on the place $0$.

Now you write a row of whole numbers from $1$ to $6$. The same number may come more than once. After each number the button walks so many places on, always in the direction of the clock. With $3$ it goes from $0$ to $3$, and with $5$ after that it goes on to $1$. The goal: **the button must never come to rest on a place on which it has stood before.** The place $0$ counts too, for there it stood at the beginning. Places that it only passes do not count.

Can you write a row of six numbers of this kind? And one of seven? Say both guesses aloud before you begin.

::: {.play #round-plate}
![Figure 1. The plate with seven places. The button stands on 0, and the row of numbers is still empty.](figs/01-en.svg)

On paper: move the button with your finger and make a cross on each place on which it has stood. If it comes to a cross, take the last number back and try another one. Write down for each failed row where the button stood twice, and which numbers lie between the two times.
:::

If a row fails, add up the numbers between the two times. What do you notice about these sums?

### Second experiment: the fifth card

This one needs a pack of $52$ cards and two people who have practised. A third person may be astonished.

Oliver stood by the door with his face to the sea. Jorlisk drew five cards from the pack, whichever she liked, and gave them to Alice. Alice looked at them, gave one back to Jorlisk, who hid it under her apron, and laid the other four in a row on the counter. Then Oliver came, looked at the row, and named the card under the apron. Nobody had said a word or made a sign. Jorlisk changed the cards, the place and in the end the apron, and he named it each time.

![Figure 2. The four cards in the order in which Alice laid them, from left to right. The fifth is hidden.](figs/02-en.svg)

The only message is the order of the four cards. Four cards can lie in $4\cdot3\cdot2\cdot1=24$ orders. But the hidden card can be any of the $48$ cards that do not lie on the counter. So $48$ cards have only $24$ messages, and the pigeonhole principle says that two different hidden cards get the same message. And yet the trick never fails. What did this reckoning forget? Think about what Alice may choose and Jorlisk may not. Then try to make an agreement of your own, before you read ours.

### Third experiment: the game of the dent

Two people, a large sheet of paper, one pencil, and a ruler for cases of doubt. You take turns, and each turn puts one dot on the paper. No three dots may lie in one line. **Whoever puts a dot after which some four of the dots are the corners of a frame without a dent has lost.** The test is the string round the nails: four dots fail as a frame if one of them lies inside the triangle of the other three.

Would you rather begin, or be second? Guess, and play five games.

Then play the long game. The rules are the same, but now a frame with *five* corners loses, and four corners do no harm. At which dot is the game over at the latest?

## Puzzles

The first three are easy. For the last two you should sit down.

1. Somebody draws cards from a pack of $52$ without looking. How many does one need to be sure of two cards of the same suit? How many for three of the same suit? And how many for three *hearts*?
2. In the cellar there are only two crates, and the rule on the wall still holds: no crate has two tags together with their sum, also if one is taken twice. In how many ways can one lay the tags $1$, $2$, $3$ and $4$ into the two crates? It does not matter which crate is called the first.
3. Take any eleven of the numbers from $1$ to $20$. Show that two of them follow one another, such as $6$ and $7$. Show also that one of them divides another.
4. On a square tablecloth of one metre by one metre lie $51$ crumbs. Jorlisk has a plate that is $30$ cm across. Show that she can put it down so that it covers at least three crumbs.
5. The tickets $1$ to $10$ lie in a ring, in any order. Show with the mean that somewhere three neighbours have together at least $17$. Then find better boxes and show that it is at least $18$.
6. Show that one of the numbers $1$, $11$, $111$, $1111$ and so on is divisible by $7$. Do it without dividing any of them.
7. Somebody marks five corners on a floor of square tiles, all of them places where four tiles meet. Show that for some two of them the point halfway between is also such a corner.
8. Call a whole number *plain* if it has no prime factors besides $2$, $3$ and $5$. So $6=2\cdot3$ and $150=2\cdot3\cdot5\cdot5$ are plain, and $14$ is not. Show that among any nine different plain numbers there are two with a square as their product. Then show that among any $25$ there are four whose product is a fourth power.
9. This is the reason that *Neighbours on the Floor* promised for the end of the chapter. The numbers $1$ to $16$ lie on four by four tiles, in any order. Show that somewhere two neighbours differ by at least $4$. Here is a beginning: take all tickets off the floor and lay them on their places again, in the order $1$, $2$, $3$ and so on. Stop at the first moment at which each column has a ticket, or each row.
10. This is the theorem of Minkowski from the history notes to *A Stain of Paint*. A mat is larger than four tiles. Its edge has no dent, so with any two points the whole line between them lies in the mat. It looks the same after half a turn round its centre, and the centre lies on a corner of tiles. Show that the mat covers a second corner. Here is a beginning: make a mat of the same shape that is half as long and half as wide.

::: {.answers}
**Answers.**

1. Five, for there are four suits. Nine: with eight there can be two of each suit, and $4\cdot2+1=9$. For three hearts $42$, because all $39$ other cards may come first. The principle promises only *some* box. For a box that one names beforehand one has to count in another way.
2. In one way only. The $2$ cannot lie with the $1$, because $1+1=2$. The $4$ cannot lie with the $2$, because $2+2=4$, so it lies with the $1$. The $3$ cannot lie with these, because $1+3=4$. That gives the crates $\{1,4\}$ and $\{2,3\}$. A tag $5$ then fits nowhere: $1+4=5$ and $2+3=5$.
3. Two that follow one another: the boxes are the ten pairs $\{1,2\}$, $\{3,4\}$ and so on up to $\{19,20\}$. Divisors: divide each number by $2$ as often as it goes, until an odd number is left. Only the ten odd numbers from $1$ to $19$ can be left, and they are the boxes. In the box $3$ lie $3$, $6$ and $12$, and of two numbers in one box the smaller always divides the larger. Ten numbers are not enough for either claim: among $1$, $3$, $5$ up to $19$ no two follow one another, and among $11$ to $20$ none divides another.
4. Cut the cloth in your mind into $25$ squares with sides of $20$ cm. Two crumbs in each would be only $50$, so one square has at least three. From corner to corner such a square measures a little more than $28$ cm, so the plate covers it when the two centres lie on one another. These boxes need $51$ crumbs. Whether fewer are enough we leave open here.
5. There are ten groups of three neighbours, and each ticket is in three of them. So their sums are together $3\cdot55=165$, and the mean is $16.5$. Better: leave out the ticket $1$. The other nine lie in a row and can be cut into three groups of three neighbours, with $54$ together. Now the mean is $18$. More cannot be promised, because in the ring $1,4,9,5,3,7,8,2,6,10$ no group has more than $18$.
6. Take the first eight of them. There are only seven remainders, so two of the eight have the same one. Their difference is divisible by $7$, and it looks like $11100$: some ones, and then zeros. So it is one of our numbers times $10\cdot10\cdots10$. The zeros bring only factors $2$ and $5$ and no $7$, so the number made of ones is itself divisible by $7$. The first is $111111=7\cdot15873$, and the boxes do not say this.
7. Number the joints in both directions. Each corner then has two whole numbers, and of each only one thing counts: is it even or odd? That gives $2\cdot2=4$ boxes. Two corners in one box have two even sums, so the halves of the sums are whole numbers, and these belong to the point halfway. Four corners can fail: take those of a single tile.
8. Count how often $2$, $3$ and $5$ occur in the number, and note only even or odd. That gives $2\cdot2\cdot2=8$ boxes. In the product of two numbers from one box each prime occurs an even number of times, as in $6\cdot150=900=30^2$. Now take $25$ numbers and put such a pair aside again and again. After eight pairs nine numbers are left, so there is a ninth pair. Each pair has a product $r^2$, and the nine numbers $r$ are plain too. So two of them, $r$ and $s$, lie in one box, and $rs=m^2$. The four numbers of these two pairs have the product $r^2s^2=m^4$. This is also right if $r=s$. Nine is the smallest number for the first claim: $1$, $2$, $3$, $5$, $6$, $10$, $15$ and $30$ lie in eight different boxes. Whether $25$ can be made smaller in the second claim we leave open here.
9. Say it is the columns; if it is the rows, let rows and columns change their parts. Let $k$ be the ticket that was laid last. Before it there was still an empty column and still an empty row. So $k$ is alone in its column. Can another column be full? It would have been full before $k$ came. But a full column has a ticket in each row, and then no row would have been empty. So no column is full, and none is empty. Each of the four columns has a tile with a ticket and a tile without one, and somewhere in it such two tiles are neighbours. Choose one such pair in each column. On the four empty tiles four different numbers will lie, all larger than $k$. The largest of them is at least $k+4$, and its neighbour is at most $k$. Figure 3 shows it on the floor from the bucket. With $n$ by $n$ tiles one gets $n$ in the same way.
10. The small mat has half the length and half the width, so a quarter of the area. That is still more than one tile. By the lemma of the stain it has two different points $p$ and $q$ that are whole tiles apart. Put both mats on the same centre and measure each point from there, first to the right and then down. In Figure 4 $p$ is $0.67$ tiles to the right and $0.38$ down, and $q$ is $0.33$ to the left and $0.62$ up. So the step from $q$ to $p$ is one tile to the right and one down. This step is called $p-q$. Now $2p$ means the point in the same direction as $p$, but twice as far from the centre. It lies in the large mat, because $p$ lies in the mat of half the size. The same holds for $2q$. Half a turn takes $2q$ to the point just as far on the other side of the centre, and this is $-2q$. The mat looks the same after half a turn, so $-2q$ lies in it too. There is no dent, so the point halfway between $2p$ and $-2q$ also lies in the mat. Halfway means half of the sum: $\frac{2p+(-2q)}{2}=p-q$. So one reaches this point from the centre by the step $p-q$, by whole tiles. The centre is a corner, and so this point is a corner too. And it is not the centre, because $p$ and $q$ are different.
:::

![Figure 3. For puzzle 9. Left, the floor from the bucket at the moment when each column has a ticket: k = 4. In each column a marked tile without a ticket lies beside a tile with one. Right, what came to lie on the marked tiles.](figs/03-en.svg)

![Figure 4. For puzzle 10. The small mat has the points p and q, one tile to the side and one tile down from one another. All points are measured from the centre, the point 0. Halfway between 2p and −2q lies a second corner.](figs/04-en.svg)

### What came out of the experiments

**The button.** Six numbers can be done, and not only with six ones. Of the $46{,}656$ rows with six numbers $720$ are good. Seven numbers can never be done.

| Row | The button stands on | Twice on | Numbers between | Their sum |
|---|---|---|---|---|
| 1, 1, 1, 1, 1, 1 | 0, 1, 2, 3, 4, 5, 6 | nowhere | none | none |
| 1, 2, 6, 4, 5, 1 | 0, 1, 3, 2, 6, 4, 5 | nowhere | none | none |
| 1, 2, 6, 4, 5, 1, 3 | 0, 1, 3, 2, 6, 4, 5, 1 | 1 | 2, 6, 4, 5, 1, 3 | 21 |
| 3, 1, 4, 1, 5 | 0, 3, 4, 1, 2, 0 | 0 | 3, 1, 4, 1, 5 | 14 |

With seven numbers the button stands eight times, because the beginning counts too. But there are only seven places. And what does it mean that it stands on one place twice? In between it has gone round the plate once or several times, exactly. So the numbers between have a sum that is divisible by $7$. The experiment allowed only $1$ to $6$. But for the button only the remainder counts: with $7$ it comes back to its place, and with $9$ it comes to rest where it would with $2$. So the same argument gives a sentence about all whole numbers: **in any row of seven whole numbers there are some that stand side by side and have a sum divisible by $7$.** A single number may be enough for it. Many rows on paper would not prove this. The proof is that eight times do not fit on seven places. In *Take Three of Them* one could pick the tickets from anywhere, and the boxes were the remainders of the tickets. Here one may take only neighbours, and the boxes are the remainders of what one has added up so far.

![Figure 5. The row 1, 2, 6, 4, 5, 1 leads the button to all seven places. Whatever comes as the seventh number, there is no free place left. Here it is a 3.](figs/05-en.svg)

**The fifth card.** The reckoning forgot that Alice chooses which card is hidden. Among five cards two have the same suit, because there are only four suits. Alice hides one of these two and lays the other at the left end. So Oliver knows the suit at once, and only $12$ values are left.

Three cards remain for the message, and they have only six orders. Here two new boxes help, the two ways round a ring. Think of the $13$ values of a suit in a ring: ace, $2$, $3$ up to $10$, jack, queen, king, and then the ace again. From one card to the other there are two ways round the ring, and together they have $13$ steps. So one of them has at most $6$. Alice lays down the card at which this short way begins and hides the one at which it ends.

![Figure 6. The ring of the hearts. From the jack to the 4 it takes six steps, and from the 4 to the jack seven.](figs/06-en.svg)

The three other cards say the number of steps. The smallest is called S, the middle one M and the largest L. The ace counts as $1$, and if two values are equal, the suit decides: clubs, diamonds, hearts, spades.

| Order | S M L | S L M | M S L | M L S | L S M | L M S |
|---|---|---|---|---|---|---|
| Steps | 1 | 2 | 3 | 4 | 5 | 6 |

In Figure 2 the jack of hearts lies on the left. Then come king, $9$ and $2$, that is L M S, six steps: queen, king, ace, $2$, $3$, $4$. Under the apron was the $4$ of hearts. Try this row yourself: $10$ of clubs, $4$ of diamonds, ace of spades, $8$ of hearts. It is M S L, three steps, and so the king of clubs.

**The game of the dent.** Be second. The first three dots are never a frame with four corners. They are a triangle, and the second player puts the fourth dot inside it. Then it is the turn of the first player, and after the fifth dot there is always a frame, wherever it is put. That is the tale of the five nails, played by two. In the long game it is over at the ninth dot at the latest, because nine nails always have a frame with five corners. We took that on trust in *Five Nails in a Board*. The ninth dot belongs to the first player again. But that does not say that the second player can always hold out so long. We have not worked it out. Perhaps you will.

![Figure 7. Left, after the answer of the second player: no frame without a dent. Right, one try for the fifth dot, and a frame that it makes.](figs/07-en.svg)

## The notebook of the chapter

| Tale | The things | The boxes | What they do not say |
|---|---|---|---|
| 5.1 Tickets | seven tickets | six hooks for the last digits | which two fit |
| 5.2 Floor | the 15 that one has to climb | at most six steps of one walk | where the quarrel is, and that 4 is the best number |
| 5.3 Stain | the area of all pieces | one tile, for the places in it | where the needle goes through |
| 5.4 Saucers | five tickets | three remainders | which saucer holds three |
| 5.5 Crates | 17 tags, and then their differences | three crates, then two, then one | that even 14 tags are too many |
| 5.6 Nails | three corners of the string | two sides of a line | how many nails one needs for five corners |

Only in the cellar did the boxes stand there from the beginning, and even there one had to use them again. In the other five tales one had to find them. Three questions helped. When are two things a good pair? What may one forget about each thing so that a good pair stays a good pair? And is there a fixed amount that has to be shared out?

On the back of the sheet stood a song. Jorlisk hums it when she locks up.

::: {.verse}
**After Eleven**

| The hooks are bare, the stove is cold,
|     The last umbrella's dry and rolled.
| The boxes that we built today
|     Take up no room when put away.
|
| Six hooks that nobody could see,
|     The crates, of which there once were three,
| Two sides of one thin pencil line:
|     They all fit in this head of mine.
:::

## The next door

In the morning the cashier of the arcade came down the stairs with her bill. She charges for each thing that is handed in. Jorlisk opened her book, in which each guest has a row and each kind of thing a column, and added up row by row: $3+2+1+4+2=12$. The cashier took the same page and added up column by column: $5+3+3+1=12$.

![Figure 8. A page of Jorlisk's book. A cross means: this guest has handed in this thing. The rows and the columns have the same sum.](figs/08-en.svg)

To Jorlisk this was nothing new, because they had counted the same crosses. The cashier did not put her pencil away. Then she turned back to the page of the evening before. Somebody else had written it, and he had made no crosses. He had only noted that seven guests had handed in three things each, and that on each of four shelves five things had lain.

"That page is wrong," said the cashier. She had not seen a single coat.

Oliver worked it out on his fingers, $7\cdot3=21$ and $4\cdot5=20$, and looked at her with respect. In this chapter they had put things into boxes and counted once. What does one learn who counts the same things again from the other side?
