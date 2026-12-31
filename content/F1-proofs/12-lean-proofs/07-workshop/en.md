---
title: The Other Side of the Gate
form: 2
quote: "Bring your own pencil. The gate is no longer an excuse."
by: "Notice on the open gate"
---

Nobody had told the keeper what one does behind a gate that is open. In all his years he had sat on one side of it. So he took what he knew, a lantern, a loaf of bread, a jar of jam and his little book, and carried it through, and sat down in the grass as if it might be somebody's.

It was the night after the second day. Behind them stood the gate with its empty back. "Before anybody writes on that," said the keeper, "we ought to practise."

![Figure 1. The other side. The gate stands open, and its back is empty.](figs/01-en.svg)

## The laboratory

### First experiment: six pages from the ditch

In the lining of the eleven lost hats the keeper had found some pages, and he had kept six of them. Each page proves its claim in a few lines. Read one from the top, and sooner or later you come to a line that does not follow from the lines above it. Your task: *find the earliest line of this kind, and then say which of the six faults it is.*

The six faults are the ones from the footbridge: the converse, examples for "all", the circle, a missing case, the swapped order of "for each" and "there is", and a division by $0$. Each of them comes once. Go slowly, and ask each line "why?". A silly last line only tells you that something above it has broken. The guilty line is the one that the lines above it do not carry.

::: {.play #broken-line}
![Figure 2. The six pages. Look in each for the earliest line that does not follow from the lines above it.](figs/02-en.svg)

On paper: cover the answers further down. Put your finger on line 1 of a page and go down line by line. At each line write the reason beside it, or leave the box empty. The first empty box is your guess. Then choose the fault. Two people can play: one of them says only "why?".
:::

The answers stand after the puzzles. One of the six pages is of another kind than the five others. Did you notice which?

### Second experiment: bread and jam for somebody who does as he is told

You need bread, jam, a blunt knife, a napkin, and two people. One of them writes on a slip how to make a slice of bread with jam. The other one does what is on the slip, exactly this, with a straight face, and adds nothing out of kindness. Whoever has to laugh washes up.

Oliver wrote four lines, and the keeper was the reader. He had learned from the clerk.

| Oliver's line | What the keeper did | What the line had left out |
|---|---|---|
| Put the jam on the bread | He put the jar on the loaf | A slice is meant, and the jar has to be open |
| Open the jar | He pulled at the lid | One turns it, and to the left |
| Take the napkin and the jam, and spread it | He spread the napkin | What is "it"? |
| Eat the slice | There was no slice | Nobody had introduced one |

![Figure 3. "Put the jam on the bread."](figs/03-en.svg)

The third line is the fault of the one letter for two things, and the last is a letter that nobody has introduced. Oliver wrote a second slip. It had eleven lines, and at the end of it stood a slice with jam. He was very proud of it, and the keeper ate it.

Try it, and count how many times you must write the slip again. Then ask yourselves when it is long enough. In a kitchen one could go on for ever: what is a lid, what is "left"? In a proof there is a floor. It is made of the definitions and the axioms, and of all that has been proved on them before. A slip is long enough when its reader can reach the floor from each line by himself. For the clerk one must write more than for a friend.

### Third experiment: the paper that wants to be the root of 2

You need a few sheets of paper of the size A4, the usual one in most printers, and a ruler. The sides are $297$ and $210$ millimetres.

1. Fold the sheet in half, so that the long side is halved. Lay the half on a whole sheet, corner on corner and long side along long side. The two sheets have the same shape. A line from this corner to the far corner of the large sheet also goes through the far corner of the small one.
2. Lay another sheet in front of you with a long side at the bottom. Take the top left corner and fold it down to the bottom edge, until the whole left side lies on this edge. Press the crease flat. It is the diagonal of a square with the side $210$. Now lay the long side of a third sheet along the crease. They are equally long, as far as an eye can tell.

![Figure 4. On the left the half on the whole: the same shape. On the right the corner is folded down, and the crease is as long as the long side.](figs/04-en.svg)

Let the long side be $a$ and the short side $b$, and begin with the crease. It is the diagonal of a square with the side $b$, so by Pythagoras its square is $b^2+b^2=2b^2$. With our numbers this is $2\cdot210^2=88200$. If the long side is as long as the crease, then $a^2=2b^2$.

The half sheet tells us the same. It has the long side $b$ and the short side $\frac a2$. If the shape is to stay the same, then long by short must stay the same:

$$\frac ab=\frac b{a/2}=\frac{2b}a$$

Take both sides times $a$ and times $b$, and again you have $a^2=2b^2$. You know this line. It is line 4 on the gate.

So the paper *wants* that $\frac ab$ has the square $2$. And its sides are printed on the packet in whole millimetres. Before you look into the table, say what the gate has to say about it.

| Sheet | $a$ | $b$ | $a^2$ | $2b^2$ | They differ by |
|---|---:|---:|---:|---:|---:|
| A3 | 420 | 297 | 176400 | 176418 | 18 |
| A4 | 297 | 210 | 88209 | 88200 | 9 |
| A5 | 210 | 148 | 44100 | 43808 | 292 |

None of them hits. A5 misses by the most, because it is one half of A4: the half of $297$ is $148.5$, and the mill leaves off the half millimetre. With $148.5$ it would miss by $4.5$. More care in the mill does not help. No sheet with whole millimetres will ever do it, nor one with whole hundredths of a millimetre, because then $\frac ab$ would be a fraction with the square $2$. We have not measured this, and no ruler could show it. We know it from ten lines of chalk, with a lemma.

## Puzzles

1. Write the page of the gate once more, for the claim that no fraction has the square $3$. Which card from the drawer do you need, and where?
2. A diagonal has the length $d$ with $d^2=2$. Show that $1+d$ is not a fraction either.
3. The wind has mixed the lines of a proof. Put them in order. (a) So $m+n=2(k+l+1)$. (b) Let $m$ and $n$ be odd numbers. (c) So $m+n$ is even. (d) There are whole numbers $k$ and $l$ with $m=2k+1$ and $n=2l+1$. What is claimed?
4. Show that $n^2+n$ is even for each whole number $n$.
5. The piece `succ` in the name of a card means "plus one", and `lt` means "less than". What does the card `succ_le_of_lt` say about whole numbers?
6. Two plates. The first says: for each whole number $n$ there is a whole number $m$ with $n<m$. The second says: there is a whole number $m$ such that $n<m$ for each whole number $n$. To which one can the clerk say "Yes"?
7. Somebody has explained to the clerk: "$d$ is a common divisor of $a$ and $b$ if $d$ divides $a$ or $d$ divides $b$." Test it with $4$ and $6$. What is wrong?
8. Begin with $\frac32$. From $\frac ab$ make the next fraction $\frac{a+2b}{a+b}$. Calculate four of them, and for each of them $a^2-2b^2$. What do you find? Can the chain ever hit a fraction with the square $2$?
9. Write down one claim that you believe, and a proof of at most five lines. Give it to somebody who may say only "why?".

::: {.answers}
**Answers.**

1. Suppose that $\frac ab$ is in lowest terms and has the square $3$. Then $a^2=3b^2$, so $3$ divides $a^2$. Since $3$ is a prime, the card `dvd_of_dvd_pow` says that $3$ divides $a$. So $a=3c$, then $9c^2=3b^2$ and $b^2=3c^2$. So $3$ divides $b^2$, and by the same card $3$ divides $b$. That goes against the lowest terms. The card is needed twice.
2. Suppose that $1+d$ is a fraction $q$. Then $d=q-1$, and a fraction minus $1$ is a fraction. So a fraction would have the square $2$, and the gate says that there is none.
3. The order is (b), (d), (a), (c). The claim is: the sum of two odd numbers is even.
4. $n^2+n=n(n+1)$. Of two neighbours one is even, so the product has the factor $2$. Or by cases: an even number has an even square, and even plus even is even. An odd number has an odd square, and odd plus odd is even.
5. From $a<b$ follows $a+1\le b$.
6. Only to the first, with $m=n+1$. The second would give an $m$ that is larger than itself, because $m$ is one of the whole numbers $n$. It is the fifth fault on the list of the footbridge.
7. By this rule $1,2,3,4,6$ are common divisors of $4$ and $6$. We mean only $1$ and $2$. The word "or" should be "and".
8. $\frac75$, $\frac{17}{12}$, $\frac{41}{29}$, $\frac{99}{70}$. For $\frac32$ we have $9-8=1$, and then the difference is $-1$, $1$, $-1$, $1$. If one multiplies out $(a+2b)^2-2(a+b)^2$, one gets $-(a^2-2b^2)$. So the size stays $1$ for ever and is never $0$, and no fraction of the chain has the square $2$. The last one is the sheet A4, since $\frac{297}{210}=\frac{99}{70}$.
9. There is no answer for this one here. If the other person has stopped asking, you are done, or the other person is tired. Find out which.

**The six pages.**

- *Four is two:* line 5, a division by $0$. It divides by $x-2$, and $x-2=0$. Line 4 says only that $4\cdot0=2\cdot0$.
- *Odd numbers:* line 4, examples for "all". The number $9$ is odd, and $9=3\cdot3$.
- *Minus three:* line 5, the converse. Line 4 goes from equal numbers to equal squares, and line 5 goes back.
- *Larger squares:* line 4, a missing case. Nobody looked at $0$ and $1$, and $0\cdot0=0$ and $1\cdot1=1$.
- *The eraser:* line 4, the swapped order. Each number $n$ has its own $m$. For $1$ it is $-1$, for $2$ it is $-2$, and no $m$ can be both. The eraser in the title would be one number that wipes out every number.
- *Odd squares:* line 2, the circle. The reason is the claim itself.

The last page is of another kind, because its claim is true. Tale 12.2 has a proof of it. A broken page does not show that its claim is false.
:::

## The notebook of the chapter

By the light of the lantern Alice put the two days on one page.

| Tale | The question | What one does | Take care |
|---|---|---|---|
| 12.1 | What stands on the gate? | Read the claim, the plan, the steps, and test it | A line can be true and still lack its reason |
| 12.2 | How does a reason stay in the line? | Find it backwards, write it forwards, introduce each letter | Where you want to write "easy", write the reason |
| 12.3 | What is wrong with my own page? | Look for the six faults, one after the other | Throw out the bad page, and keep the claim for another try |
| 12.4 | How does one say it to a machine? | Look at what one has and what one owes, line by line | A "No" speaks of one line. The claim may still be true |
| 12.5 | Has somebody shown it before? | Guess the name from the claim, or ask | Pay the conditions of the lemma |
| 12.6 | What has been shown? | Read the claim word by word, and sign | A "Yes" belongs to the words on the plate. Compare them with what you meant |

Oliver read it through and added a seventh line, about dry socks.

## The next door

It was late at night, and the jam was nearly finished. From the grass one could look back through the gate and see the road by which they had come. There was a lamp at each of its twelve gates.

![Figure 5. The road through the Kingdom of Why, with its twelve gates.](figs/05-en.svg)

| Chapter | What was asked there | What one takes along |
|---|---|---|
| 1. The Toll House of True and False | When does one sentence follow from others? | *Not*, *and*, *or*, *if*, each with a fixed meaning |
| 2. A Key for Every Door | What do "every" and "some" promise? | How to say the opposite, and why the order matters |
| 3. The Bridge of Because | What is a proof? | Five ways to build one, and one bad case that brings a claim down |
| 4. The House of Boxes | What is a set? | How to calculate with sets, and why not each description makes one |
| 5. The Cloakroom of the Opera | What does a function lose? | When one can read it backwards |
| 6. The Town That Sorted Everybody | When are two things the same? | Classes, and an order in which two things need not be comparable |
| 7. The Lamp That Lights the Next | How does one reach all whole numbers? | A first lamp, and a rule from each to the next |
| 8. The Two Jugs | Which amounts can be measured? | The longest common measure, which is the greatest common divisor |
| 9. The Lock That Everyone May Shut | What are the numbers built of? | Primes, remainders, and a lock that everyone can shut and only one can open |
| 10. The List of All Drums | Are all endless collections equally large? | A drum that is on no list |
| 11. The City Built from Nothing | What do the numbers themselves stand on? | A few rules, and what fractions still miss |
| 12. The Gate That Said No | Who checks a proof? | Each reader, line by line, and a clerk for the steps |

At the first of these gates, somebody could have asked how one can be so sure of a thing that no later day can change it. It is a large question for a toll house. After twelve gates the answer fits on a slip of paper: say what you claim, say what it stands on, down to the floor, and let anybody ask "why?" at any line. A reason of this kind does not know what day it is. More than two thousand years ago Aristotle wrote half a sentence about the diagonal of a square and about odd and even numbers. We can still check today what it says.

::: {.verse}
**The Back of the Gate**

| They asked us "why?" at every gate,
|     And "easy" would not pass.
| A reason led us through them all
|     And out upon the grass.
|
| The planks of all the road we came
|     Lie firm on those before,
| And what was proved the day we left
|     Is true for evermore.
|
| Now here's a gate without a word,
|     And chalk that's white and new.
| The front was for a stranger's proof.
|     The back is kept for you.
:::

In front of them the road went on through the grass and parted. One branch went to a country where arrows are added, one to a country of shapes, and one to the numbers that nobody has counted to the end. At the beginning of each branch there was a gate, and if the wind was right, one could hear somebody there asking "why?".

Oliver had taken the chalk out of its groove. He weighed it in his hand and looked for a long time at the black wood. Then he drew a small $1$, as high as his arm would go, with a stop after it, as the stranger had done on the other side, and put the chalk back.

![Figure 6. The back of the open gate, that night.](figs/06-en.svg)

"That line isn't mine," he said.
