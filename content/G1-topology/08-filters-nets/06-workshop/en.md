---
title: The Last Evening at the Club
form: 2
quote: "I have told you five times where it is. Now you might tell me what it is."
by: "Oliver, helping with an experiment"
---

On the last evening of the winter the secretary counted the hooks in the hall. Every hook was empty, so every member still had his key, and nobody had arrived. It had been a good winter.

In the hall stood the rucksacks. In the kitchen Victor gave back the sieve that he had borrowed, and it was blue for ever. Mr Moore was drying his journal over the stove. "Page $(40,40)$ fell into the soup," he said, "but there are later ones."

Oliver had put on an apron. Before him lay three stones, a sheet of writing paper and a pencil, and he did not want to hear one more story until he had done something with them. What he and Alice did that evening needs no more than this. You can do it too.

## The laboratory

### First experiment: name a page

You need squared paper and one person who likes to contradict. Each square is a page of a journal. The page $(m,n)$ is in row $m$, counted from below, at place $n$. A page is later than another one if neither of its two numbers is smaller, so the later pages lie above it and to the right. Three members have left their journals on the table. On each page stands only how far the writer was from his goal.

| Journal | Distance on the page $(m,n)$ | On the page $(2,3)$ |
|---|---|---|
| A, Mr Moore | $\frac1m+\frac1n$ | $\frac56$ |
| B, his cousin | the larger of $\frac1m$ and $\frac1n$ minus the smaller | $\frac16$ |
| C, a cheerful member | $\frac m{m+n}$ | $\frac25$ |

Now choose a journal and a ring round the goal, with the radius $\frac12$, $\frac15$ or $\frac1{10}$. A page is in the ring if its distance is smaller than the radius. You have to name a page from which on *all* later pages are in the ring, or say that there is none. The other person looks for a later page that lies outside. If one is found, you have lost this round. If none is found, try whether you can manage with smaller numbers.

Before you begin, look at the first page of journal B. The distance there is $0$, so the cousin was at the goal on the very first page. Would you name this page?

::: {.play #later-pages}
![Figure 1. Journal B and the ring of radius 1/5. The orange pages are in the ring. Somebody has named the page (4, 4), and the frame holds the pages later than it. The page (4, 20) is among them. Its distance is 1/5 and not less, so it lies outside.](figs/01-en.svg)

On paper: draw a map with $25$ rows of $25$ pages, and let the other person contradict you. The journal does not stop at the edge of the paper, so pages like $(9,90)$ may be named too, and then you work out the distance. For journal A it is enough to test the page itself, since all later pages are nearer. For journal B test the pages that lie far out to the right of your page and far above it. For journal C keep $n$ and let $m$ grow. There are three journals and three rings, so nine rounds.
:::

Read on when you have played. Each of these pages wins, and none with a smaller sum $m+n$ does. For journal A there are others with the same sum, for example $(5,4)$ for the ring $\frac12$ and $(9,12)$ for the ring $\frac15$.

| Journal | Ring $\frac12$ | Ring $\frac15$ | Ring $\frac1{10}$ |
|---|---|---|---|
| A | $(4,5)$ | $(10,11)$ | $(20,21)$ |
| B | $(2,2)$ | $(5,5)$ | $(10,10)$ |
| C | none | none | none |

In journal B the first page is worth nothing. The page $(1,2)$ is later, and there the distance is $\frac12$. On the whole diagonal the distance is $0$, but you may name a page only if all later ones are in the ring, and for this the smaller of its two numbers counts. If it is $5$, the distance on later pages stays below $\frac15$, wherever one goes.

In journal C the cheerful member read only along the rows. The first row is $\frac12,\frac13,\frac14,\ldots$, and it goes to $0$. So does the second row, and so does each other one. That is why he was so cheerful. But whichever page you name, one can go up from there until $m$ is larger than $n$, and then the distance is more than $\frac12$. All rows lead to the goal, and the journal does not.

![Figure 2. The three journals with the ring 1/5. Orange pages are in the ring. In A and B the frame begins at a winning page, and all of it is orange. In C there is no such frame.](figs/02-en.svg)

### Second experiment: the friend who always answers

You need a sheet of writing paper, a pencil and a friend. The sheet is $29.7$ centimetres wide and $21$ centimetres high. Do not tell your friend what this is about.

1. Draw two lines that cut the sheet into four equal quarters. Ask: in which quarter is it?
2. If your friend asks what "it" is, say that this does not matter. An answer is enough.
3. Cut the chosen quarter into four again, and ask again. Go on until you have five answers.
4. Measure the last piece.

It is $0.93$ centimetres wide and $0.66$ centimetres high, and a bean covers it. Five answers have chosen one of $1024$ pieces. Now ask your friend which point it was all the time. There was none, of course.

That is the strange thing about it. If the game went on for ever, the answers would nail down one point of the paper, although nobody had a point in mind. Oliver was the friend, and Oliver was lazy. He said "upper left", "lower right", "upper left", "lower right", always in turn. You can find his point with a ruler: $9.9$ centimetres from the left edge and $7.0$ centimetres from the upper one. That is exactly a third of the width and a third of the height. Oliver swore that he had never thought of a third.

![Figure 3. Oliver's five answers. The pieces shrink towards the point that is one third from the left and one third from the top. The piece after four answers is drawn once more, larger, below on the right.](figs/03-en.svg)

Why a third? After two answers the piece is a small copy of the sheet, four times smaller in each direction, and it begins a quarter from the left. So the way to the point is $\frac14+\frac1{16}+\frac1{64}+\cdots$ of the width. Four times this sum is $1+\frac14+\frac1{16}+\cdots$, which is $1$ more than the sum itself. So three times the sum is $1$, and the sum is $\frac13$.

A decisive sieve is a friend like this one. It has an answer to each question about sets of points, and it never contradicts itself. On this sheet its answers always lead to a point, for the sheet is compact, like the square in the last tale. Now take a pin and prick out Oliver's point. He can give the same answers as before, and each piece still has paper in it. But the place to which they lead is a hole. (Keep the pricked sheet. You need it for a puzzle.)

### Third experiment: seven sieves

You need three stones $a,b,c$ and eight slips of paper. On each slip write one of the eight sets of stones: the empty one, three with one stone, three with two stones, and the one with all three. A saucer is the sieve. Put some slips into it, and then test the rules.

1. The slip $\{a,b,c\}$ is in the saucer, and the empty slip is not.
2. For each two slips in the saucer, the slip with their common stones is in it too.
3. For each slip in the saucer, each slip with more stones, which contains it, is in it too.

There are $256$ ways to fill the saucer. Only seven of them pass. Find all seven. Three of them are decisive: of each set and what lies outside it, they keep exactly one. Oliver began with the slips that have two or three stones, because that looked generous. What does the second rule say to him?

::: {.play #seven-sieves}
![Figure 4. The eight slips. Two of them are in the sieve, and this is one of the seven. The six empty places below are waiting for the others.](figs/04-en.svg)

On paper: lay out the slips as in the picture, and make a list of what you have found. If a rule is broken, put in the slip that is missing, or take one out, and test again. When you have found four, look at the smallest slip in each of them.
:::

To Oliver the second rule says that $\{a,b\}$ and $\{b,c\}$ have only $b$ in common, and that the slip $\{b\}$ is missing. If he adds it, and $\{a\}$ and $\{c\}$ for the same reason, then $\{a\}$ and $\{b\}$ have nothing in common, and the empty slip must come in. That is the end of this sieve.

The seven sieves have seven smallest slips, and each slip but the empty one has its turn. If the smallest slip is $\{a,b,c\}$, the sieve keeps one slip. If it is a pair, the sieve keeps two, and if it is a single stone, four. The last three sieves are the decisive ones. So you need not test $256$ saucers. Choose the smallest slip, and the rest follows.

## Puzzles

1. Now there are four stones $a,b,c,d$. How many sieves are there? How many of them keep $\{a,b\}$, and how many of these are decisive?
2. Which of these collections of sets of the numbers $1,2,3,\ldots$ are filters? (a) All sets with the number $7$ in them. (b) All infinite sets. (c) All sets from which only finitely many even numbers are missing, and as many odd ones as you like.
3. Oliver wants a simpler "later". A page $(p,q)$ is to be later than $(m,n)$ if $p+q$ is at least $m+n$. Do the three rules for page numbers hold? Does journal A still lead to its goal?
4. The pages of a book have the numbers $1,2,3,\ldots$, and a page is later than another one if its number is a multiple of the other number. Which page is later than both $4$ and $6$? On even pages stands $1$, on odd pages $0$. Does this journal converge?
5. Read the entries of journal C as places on the line from $0$ to $1$. Then it has no limit. Find a way of copying its pages so that the copy goes to $\frac12$, and another one so that it goes to $\frac13$. Which cluster points has it?
6. There are two lumps of sugar on a line, at $0$ and at $1$. A sieve keeps each set that contains a ring round $0$ and also a ring round $1$. Has it a limit? Has it cluster points? Where can a decisive sieve go that keeps all these sets too?
7. Take the sheet with the pinhole. Show that it is not compact, with the help of sieves. Where did you need the glass case?
8. A free decisive sieve sits on the numbers $1,2,3,\ldots$ Give each number a sign, $-1$ for the odd ones and $+1$ for the even ones. To which sign does the sieve go? What happens if each number gets the sign of the next one instead?

![Figure 5. For puzzle 4: some pages of the book. An arrow goes from a page to a later one.](figs/05-en.svg)

::: {.answers}
**Answers.**

1. A sieve on finitely many stones is given by its smallest set, which is not empty. Four stones have $16$ sets, so there are $15$ sieves. $\{a,b\}$ is kept if the smallest set lies in it, so if it is $\{a\}$, $\{b\}$ or $\{a,b\}$. That makes three, and the first two are decisive.
2. (a) is one, even a decisive one, built on $7$. (b) is none: the even numbers and the odd numbers are both infinite, and their overlap is empty. (c) is one. If only finitely many even numbers are missing from each of two sets, the same is true of the overlap.
3. All three rules hold, and now each two pages can even be compared. But the page $(1,99)$ is later than $(20,20)$, and there the distance is more than $1$. After each page there is such a page, so the journal no longer leads to the goal. Where a journal leads depends on the word "later" and not only on the entries.
4. Page $12$ is later than both, and so is each multiple of it. From page $2$ on there are only even pages, because a multiple of $2$ is even. So the journal converges to $1$. With the usual order it would have no limit.
5. Copy the pages $(1,1),(2,2),(3,3),\ldots$, and each entry is $\frac12$. Copy $(1,2),(2,4),(3,6),\ldots$, and each entry is $\frac13$. In both copies the pointer gets beyond each page in the end. In this way one gets each fraction between $0$ and $1$. Near each number from $0$ to $1$ there are such fractions, so all numbers from $0$ to $1$ are cluster points, with both ends.
6. It has no limit, for the small ring round $0$ alone is not kept. But $0$ and $1$ are cluster points, because each ring round them meets each kept set. A decisive sieve that keeps these sets goes to $0$ or to $1$. The two small rings together are kept, and of these two parts the decisive sieve keeps exactly one. It cannot keep the one round $0$ for some radius and the one round $1$ for another, because small rings have no overlap.
7. Take all discs round the hole, without the hole. They lie one inside the other and none is empty, so they are a filter base. By the label on the glass case there is a decisive sieve that keeps them all. If it went to a point $q$ of the sheet, it would keep a small ring round $q$. But a disc round the hole that is small enough does not meet this ring, and the overlap would be empty. So this sieve goes nowhere, and the sheet is not compact.
8. It goes to $+1$ if it keeps the even numbers, and to $-1$ if it keeps the odd ones. Exactly one of the two is the case, but the words "free" and "decisive" do not tell you which. There are free sieves of both kinds. If each number gets the sign of the next one, all signs are turned round, and the limit is turned round too. An ordinary limit does not notice when one leaves out the first entry. This one does.
:::

## The notebook of the chapter

While the others were tying up their rucksacks, Alice copied the winter on one page.

| Tale | The question | What one holds in the hand | What it can do | Take care |
|---|---|---|---|---|
| The ant | Where does a trip lead that never ends? | A list with the numbers $1,2,3,\ldots$ | It finds each closure, if a list of neighbourhoods is enough | No list of white cards goes to the red card |
| Two clocks | Which page numbers are long enough? | A net, with "later" for its pages | It finds the closure in each space | Infinitely many pages may stay outside |
| The painter | What is left without the page numbers? | A filter, with three rules | One rule for all limits | A big set need not be kept |
| Two shelves | Do both reports say the same? | The tails, and pages (point, set) | It gives the same limits on both sides | The page numbers do not come back |
| The glass case | When is a sieve full? | An ultrafilter | The space is compact exactly when each one converges | The free ones cannot be shown |

Below it there was room for a few lines, and Victor lent her his blue pencil.

::: {.verse}
**The Last Evening**

| The bags are tied, the lamps are low,
|     The soup is gone, the chairs are free.
| Not one of us is there, and so
|     Each one of us may keep his key.
|
| One takes a list, one takes a book
|     Whose pages show a double face.
| One takes a sieve, and will not look
|     At when, but only at the place.
|
| And one has dusted, all the year,
|     A cushion for a thing unseen.
| Good night. The spring is nearly here,
|     The pot is scrubbed, the spoons are clean.
:::

The ant got a crumb of sugar to take along. She said thank you and set out for it.

## The next door

Early in the morning somebody knocked. It was Bernard, with snow on his hat, and he wanted his leather suitcase back. In the north, he said, the winter was not over at all, and there was something to pack.

Behind him stood a wheelbarrow full of keys, and these were only the beginning of the bunch. The keys belong to a palace. For each key there is a room, and there are infinitely many rooms. In each room there is a world of its own: in one a line with both its ends, in the next a circle, in the next a sphere.

A world fits into Bernard's suitcase if finitely many are always enough, whatever open rugs cover its floor. The professor calls such a world compact. Each room of the palace had passed this test, one by one. But now somebody had moved in who lived in all the rooms at once. "He has one place in each room," said Bernard, "and all these places together are his address." The world that he was to pack was the world of all such addresses.

![Figure 6. The palace in the snow, the wheelbarrow with the first keys, and the suitcase. The row of doors goes on to the right.](figs/06-en.svg)

Oliver fetched the suitcase from the hall. It had not grown during the winter. Alice took one key out of the wheelbarrow, and the next one hung on it, and on that one the next. Does a palace with infinitely many rooms still fit into the suitcase?
