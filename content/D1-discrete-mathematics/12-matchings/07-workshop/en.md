---
title: The Morning after the Feast
form: 2
quote: "The broom had no partner at all, and it was the only one dancing."
by: "The clerk, on the morning after"
---

On Sunday the hall was quiet, and there were crumbs in it. The aunts had left on the first coach. The board with the ribbons still stood against the wall, and beside it lay a pack of cards, some slips of paper and a tray from the kitchen. The clerk had put up a notice: *Whoever sweeps may also play.*

## The laboratory

### First experiment: pairs against guards

Here are three drawings. In the first two the letters are people and the numbers are jobs. In the third there are only people, five in a ring. A line says who could go with whom. You want as many pairs as possible, and no dot may be in two pairs. And you want as few guards as possible, but each line must have a guard at one of its ends at least.

::: {.play #pairs-guards}
![Figure 1. The three drawings.](figs/01-en.svg)

**In which drawings can you find as many pairs as guards?** Guess first, and then try it out.

On paper it goes like this. Copy a drawing. If you choose a line as a pair, lay a match on it. Put a bean on each dot where a guard sits. Go on until you cannot take away a bean or add a match, and then ask yourself whether it might still be better.
:::

If you have as many pairs as guards, you are done, and nobody needs to check your work. If the two numbers are different, there are two possible reasons. Perhaps you have not looked long enough. Or perhaps they can never meet. The answers stand at the end of the puzzles.

### Second experiment: thirteen heaps

Take a pack of $52$ cards, shuffle it and deal thirteen heaps of four. Now take *one* card from each heap, so that you hold each value once. The thirteen values are the ace, the numbers from $2$ to $10$, the jack, the queen and the king. The suits do not matter. Before you begin, say how often you think it will work: seldom, one time in two, or always?

![Figure 2. Three of the thirteen heaps. In the middle one there are two sevens.](figs/02-en.svg)

It always works, and no luck is needed. The heaps are the people, and the values are the jobs. Take any group of heaps, say five. In these lie $5\cdot4=20$ cards. Each value is on only four cards of the pack, so among twenty cards there are at least five values. In the same way $h$ heaps always contain at least $h$ values. No group of heaps is short, and Hall's theorem does the rest.

If you are stuck, you need not begin again. Look for a chain as in the night of the miller: heap A gives back its seven and takes a king, heap B gives back its king, and so on, until somebody gets a value that was free.

And when you have your thirteen cards, put them aside. Now there are thirteen heaps of three, and each value is there three times. The same argument works again, and then once more. At the end the whole pack lies in four rows, and each row has all thirteen values.

### Third experiment: spoons and cups

You need four spoons, four cups and eight slips of paper. The spoons are called A, B, C and D, and the cups have the numbers $1$ to $4$. Write the wishes on the slips, the best one first.

| Spoon | Its wishes | Cup | Its wishes |
| --- | --- | --- | --- |
| A | 4, 2, 1, 3 | 1 | B, D, C, A |
| B | 2, 1, 3, 4 | 2 | A, D, B, C |
| C | 2, 1, 3, 4 | 3 | B, A, D, C |
| D | 1, 4, 2, 3 | 4 | C, D, A, B |

First the spoons knock. Each spoon that lies on the table goes into the cup that it likes best among those that have not yet sent it away. If there are two spoons in a cup, the cup keeps the one that it likes better, and the other one goes back to the table. Write down where all of them end up. Then clear the table and do it again, but now the cups ask, and you put a cup beside the spoon that it likes best.

At the end count the places. A first wish counts $1$, a second wish $2$, and so on. Add the four numbers of the spoons, and then the four numbers of the cups. Which sum will be smaller if the spoons knock? Write down your guess before you read on.

If the spoons knock, one gets A4, B2, C3 and D1. The spoons A to D have the sum $1+1+3+1=6$, and the cups $1$ to $4$ have $2+3+4+3=12$. If the cups knock, one gets A2, B1, C4 and D3, and now the spoons have $12$ and the cups have $6$. Six questions are enough each time. Now write other wishes and play again. The side that knocks never loses by it, and the fifth tale gives the reason.

![Figure 3. Who knocks? The sums of the wishes, both ways.](figs/03-en.svg)

## Puzzles

The first ones are easy. For the last two sit down on the bench.

1. A chessboard has $64$ squares. Somebody has sawn off two opposite corners. Can one cover the other $62$ squares with $31$ dominoes, if each domino covers two squares side by side? Which guards show the answer?
2. In a table of four rows and four columns the ones stand here: in row 1 in column 2, in row 2 in all columns, in row 3 in columns 2 and 4, and in row 4 in column 4. How many ones can you choose if no two of them may be in the same row or column? Prove that there are no more.
3. Twelve people offer to help with nine jobs. Each person knows exactly three of the jobs, and each job is known by exactly four people. Show that all nine jobs can be done at the same time.
4. Oliver takes pairs as he finds them, until no other pair can be added, and he has ten. How many pairs can the best plan have at most? How many can it have at least?
5. All singers have the same order of wishes. The players may wish what they like. How many stable plans are there? How many questions are asked if there are five singers and they knock?
6. In a company of friends there is no ring at all, not even of three. Show that there is at most one way to put all of them into boats for two.
7. The ten musicians of Figure 5 in the last tale have been on the lake, each one with the person opposite. Now they want to go again, and nobody wants the same partner. Does everybody find a boat?

::: {.answers}
**Answers.**

1. No. Opposite corners have the same colour, say black. Then $32$ white squares and $30$ black squares remain. Each domino covers one black square, so a guard on each black square is enough to watch all possible dominoes. With $30$ guards there are at most $30$ dominoes.
2. Three, for example row 1 with column 2, row 2 with column 1, and row 4 with column 4. Row 2, column 2 and column 4 contain all ones. These are three guards for three pairs, so there are no more.
3. Now the jobs look for people. At a group of $j$ jobs there are $4j$ ends of lines. Each person takes up at most three of them, so there are at least $4j/3$ people at these jobs, and that is at least $j$. No group of jobs is short, and by Hall's theorem each job gets a person of its own.
4. At most twenty, because each pair of the best plan uses one of the twenty hands that Oliver has taken. At least ten, because his own plan is one of the possible ones.
5. One. The player whom all singers like best gets the singer that he likes best, for otherwise these two would run away. Strike out both and look at the next player in the same way. Five singers ask $5+4+3+2+1=15$ questions, because after each round exactly one player more has somebody.
6. If somebody has no friend at all, there is no way. Otherwise somebody has exactly one friend: walk from friend to friend without turning back, and because there is no ring, the walk must end somewhere. The person at the end has no choice and takes the only friend into the boat. The two row away, and in the company that is left there is no ring either. So one never has a choice.
7. No. Without the five lines of the first trip two rings of five remain, one outside and one inside. Five is odd, so in each ring one person stays on the shore. At most four boats go out.

**The first experiment.** In the first drawing four pairs and four guards are possible, for example the pairs A2, B1, C4 and D3 with the guards B, D, 2 and 4. The people A, C and E know only the jobs 2 and 4, so one of them must be left over. In the second drawing five pairs and five guards are possible: A2, B1, C4, D5 and E3, with a guard on each letter. In the ring one can get two pairs, but one needs three guards. The numbers never meet, because the ring has five people, and five is odd.
:::

## The notebook of the chapter

| Tale | The question | What one writes down | Which proof it gives | Take care |
| --- | --- | --- | --- | --- |
| 1 | How many pairs are possible? | Pairs, and guards for all lines | Equal numbers prove that both are the best | "Nothing can be added" is not yet the most |
| 2 | Does each person get a job? | A group with too few jobs | One line for the clerk, and by Hall there is no other obstacle | It has to be true for *all* groups |
| 3 | How many are left over? | The worst group and its shortage | As many guards as pairs | This needs two sides |
| 4 | How does one get one pair more? | A chain between two free ends | By Berge, no chain means no larger matching | Lanterns can miss a chain if there are odd rings |
| 5 | Will the plan last? | The lists of wishes | Those who knock go down, the others go up | It is not the same for both sides |
| 6 | What if there are no two sides? | The walkers and the odd groups | One line again, and by Tutte the only obstacle | Half of this was taken on trust |

::: {.verse}
**What the clerk wrote**

| If each has found a hand to hold,
|     Write down who goes with whom.
| If not, then write the reason why:
|     One line is all the room.
|
| One line about a group of three
|     With two jobs and no more,
| Or one about a man who walks,
|     And three odd groups ashore.
|
| All week we looked for reasons here,
|     In ribbons, beds and songs.
| Now each is written on one line
|     And filed where it belongs.
:::

## The next door

In the afternoon the clerk took the ribbons down from the board and rolled them up by length. In eleven years he had never used the second stamp, and now it had come out three times in one week. He was thinking of asking for a third stamp, with the words ASK ALICE.

Then somebody pushed a ladder through the door. Behind the ladder came the painters, with eleven pots. The hall was to be painted, swept and varnished. The staircase and the reading room were to be painted too, and the books had to be carried out. But where one paints, one cannot sweep at the same time, and where one sweeps, one cannot varnish. The clerk took a new sheet, wrote each piece of work on it as a dot, and joined two dots if they must not happen at the same time.

![Figure 4. A new sheet. Each line joins two jobs that get in each other's way.](figs/04-en.svg)

"Dots and lines again," said Oliver, "but where are the two sides?"

There were none. The three jobs in the hall even made a ring of three, and Monday's board could never have had one. And the lines had another meaning now: two jobs with a line between them had to be done at different times.

The painters took a brush and gave each time a colour, blue for the morning and yellow for the afternoon. Jobs of the same colour are done together, and two jobs with a line between them need different colours. How many colours does that take?
