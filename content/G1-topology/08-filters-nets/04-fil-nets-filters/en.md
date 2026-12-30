---
title: Two Shelves for One Journey
form: 2
quote: "We have received your ten years, Mr Moore. They went into an envelope, and there was room left."
by: "The secretary of the club, acknowledging a parcel"
---

A journey weighs four kilos if Mr Moore has written it down, and eleven grams if Victor has. In the library of the club there is a shelf for each kind. On the left stand the journals, on the right lie the heaps of sheets, tied with string.

For the secretary of the club this was one shelf too many. Whoever wants to know whether a member has arrived must look on the left and on the right, and she was afraid that one day the left would say yes and the right no. A member who has arrived has to give back the key, and half a key cannot be given back.

So Oliver was told to write each journal over into a heap, and Alice each heap into a journal. Then each journey would stand on both shelves. Will it still be the same journey, if one translates it there and back again?

## From the journal to the sieve

Mr Moore once walked round an old well in a spiral. On the evening of day $n$ he camped $\frac1n$ mile from the well. Oliver took a sheet for the first page and marked on it all places noted from page $1$ on. On the next sheet he marked all places from page $2$ on, and so he went through the book. Such a sheet is a **tail** of the journal.

![Figure 1. Moore's camps round the well. The shaded areas hold the tails from page 1, page 3 and page 6. A tail is only the camps, and the shading shows how far they reach. The dashed ring has the radius 1/5 mile, and the whole tail from page 6 lies in it.](figs/01-en.svg)

The tails are a filter base. None of them is empty, because on each page there is a note. And two tails, from page $\alpha$ and from page $\beta$, have a common later page, whose tail lies in both. So Victor's sieve may keep everything that contains a tail, and this whole heap goes on the right shelf. When does it keep a set $A$? Exactly when the journal is in $A$ from some page on.

Now hear them both. "From some page on, all notes are in each neighbourhood of $p$" says the journal. "The sieve keeps each neighbourhood of $p$" says the sieve. It is one sentence in two languages. In the ring with the radius $\frac15$ mile Moore camps from page $6$ on, and so the ring is kept. The left shelf and the right one always name the same limits.

## Ten years, one sheet

Now came a journal of which Mr Moore was fond. For ten years he had gone to and fro between hut $0$ and hut $1$, and each evening he had noted the hut. He meant to go on like this for ever, and in this tale we let him. There are two more journals of this kind, by other members.

| Journal | Hut on each evening | Each tail | The sieve keeps |
|---|---|---|---|
| Moore | $0,1,0,1,0,1,\ldots$ | $\{0,1\}$ | only $\{0,1\}$ |
| his cousin | $1,0,1,0,1,0,\ldots$ | $\{0,1\}$ | only $\{0,1\}$ |
| a lazy member | $0,0,1,1,0,0,1,1,\ldots$ | $\{0,1\}$ | only $\{0,1\}$ |

(In this little world there are no places but the two huts.) Three journals, one heap, and in the heap there is one sheet. The order is lost, and so is the question how often he slept where. Moore turned the sheet over, but the back was empty.

![Figure 2. Three journals. From each page on, both huts still come, so all three give the same single sheet.](figs/02-en.svg)

::: {.verse}
**Ten Years**

| Ten years he walked from door to door,
|     From hut to hut and back.
| He wrote ten books, and then one more,
|     And filled a travel sack.
|
| We turned the sack, and out there fell
|     One sheet, and that was all:
| "He's here or there, and who can tell?"
|     Moore leaned against the wall.
:::

What was lost does no harm to the limits. No journal of the three has one, if the two huts lie apart, and all three have the same two cluster points. A point $p$ is a cluster point of a journal if in each neighbourhood of $p$ there is a note after each page. In other words, each neighbourhood meets each tail. Then it also meets each kept sheet, because in each kept sheet there lies a tail. So $p$ is a cluster point of the sieve. (That $p$ is in the closure of each kept sheet says the same.)

## From the sieve to the journal

Alice had the harder work, for nobody had told her what a page number should be. She tried a small heap first. On three stones $a,b,c$ the sieve keeps $\{a,b\}$ and $\{a,b,c\}$. It says: it is $a$ or $b$.

"One page for each sheet," Oliver advised, "and on it any point of the sheet." The smaller sheet should come later. So for $\{a,b,c\}$ she noted $c$, for $\{a,b\}$ she noted $a$, and then the book was finished. She translated it back at once, to be safe. From the last page on there is only $a$ in the book. So the sieve would have to keep $\{a\}$, and it had never done that. The journal claimed more than the heap. Whoever notes one point from a sheet has chosen, and the choice cannot be taken back afterwards.

![Figure 3. One note for each sheet. On the way back a sieve comes out that also keeps {a} and {a, c}. It knows more than the first one.](figs/03-en.svg)

So no point of a sheet may be left out. Alice wrote as many pages for each sheet as there are points on it. A page number is now a pair $(x,A)$: a kept sheet $A$ and a point $x$ on it. The note on this page is $x$. A page $(y,B)$ is **later** than $(x,A)$ if the sheet $B$ lies in the sheet $A$.

| Page number | Note | From this page on, the notes are |
|---|---|---|
| $(a,\{a,b,c\})$ | $a$ | $a,b,c$ |
| $(b,\{a,b,c\})$ | $b$ | $a,b,c$ |
| $(c,\{a,b,c\})$ | $c$ | $a,b,c$ |
| $(a,\{a,b\})$ | $a$ | $a,b$ |
| $(b,\{a,b\})$ | $b$ | $a,b$ |

The last two pages are each later than the other. That looks odd in a book, but none of the three rules for "later" forbids it.

![Figure 4. The five pages. Within a box each page is later than each other one. The pages of the lower box are later than all pages of the upper box.](figs/04-en.svg)

Do two pages $(x,A)$ and $(y,B)$ always have a common later one? Take the overlap $A\cap B$. The sieve keeps it, so it is not empty, and there is a point $z$ on it. The page $(z,A\cap B)$ is later than both. The rule of the overlap and the rule against the empty sheet have both been needed here, and Alice had thought they were there only to annoy Oliver.

## There and back

Now for the test. Take any page $(x,A)$. Which notes come from there on? Later pages have sheets that lie in $A$, so only points of $A$ come. And each point $y$ of $A$ does come, for the page $(y,A)$ is there, and it is later, since $A$ lies in $A$. So the tail from the page $(x,A)$ is exactly $A$. The tails of the new journal are exactly the kept sheets. From the sieve to the journal and back again one gets the same sieve, sheet for sheet.

In the other direction it is not so. Mr Moore brought his ten years to the right shelf, and Alice wrote the one sheet back into a journal. A sheet with two huts on it gives two pages, $(0,\{0,1\})$ and $(1,\{0,1\})$. The secretary was delighted with the slim volume. Moore asked for a chair, so as not to fall down.

![Figure 5. Above, from the sieve to the journal and back: the same sieve. Below, from the journal to the sieve and back: another journal, with the same limits and the same cluster points.](figs/05-en.svg)

And yet the two pages say just as much about arriving as the ten years. For each question of the kind "is he there in the end, for good?" they give the same answer.

::: {.verse}
**Two Shelves**

| The left-hand shelf remembers when:
|     A clock on every page.
| The right-hand shelf forgets again
|     The order and the age.
|
| But ask them both, "Where does it lead?"
|     And both will say the same.
| For where he goes is all you need,
|     And not the day he came.
:::

## Fewer pages, more sheets

Suppose that Moore copies only the pages with even numbers from the journal $1,0,1,0,\ldots$ of his cousin. He finds $0,0,0,\ldots$ Half of the pages is gone. Oliver was sure that half of the heap must be gone too.

| Journal | Pages | The sieve keeps |
|---|---|---|
| of the cousin | all | $\{0,1\}$ |
| copied | only the even ones | $\{0\}$ and $\{0,1\}$ |

The heap has grown. With fewer pages less can happen, so more is certain. In general, what a journal does from some page on, each subnet does too, from one of its pages on. So the sieve of a subnet is finer than the sieve of the journal. It also works the other way. If somebody hands you a finer sieve, take a sheet $A$ from it, copy the pages $\alpha$ whose note lies on $A$, and give them the numbers $(\alpha,A)$. However far you turn, there are such pages, because the finer sieve keeps the tails too, and so $A$ overlaps each tail. All these copies together are a subnet, and its sieve is exactly the finer one. So a subnet goes to $p$ exactly when a finer filter does.

![Figure 6. The cousin's journal and the copy of its even pages, each with its sieve. The shorter journal has the larger sieve.](figs/06-en.svg)

## Which shelf for which work

The secretary now wanted to burn one of the shelves. But each of them can do something that the other does badly.

One can calculate with journals. If two journals have the same page numbers, with notes $x_\alpha\to p$ and $y_\alpha\to q$ that are real numbers, one adds them page by page and gets $x_\alpha+y_\alpha\to p+q$. For a proof about sequences one often has only to write $\alpha$ instead of $n$. The bag of bills was a journal by birth.

With sieves one need not choose. For the red card Moore had to pick a white card for each neighbourhood, and Victor took them all. And one can overlook the sieves on a space $X$. Each of them is a set of subsets of $X$, so all of them lie together on one shelf, and one can ask which one contains which. For the journals no shelf is long enough, because anything that has a "later" may serve as page numbers. So if you ever look for a heap to which no further sheet can be added, look on the right.

Alice hung a dictionary on the door.

| Journal (net) | Sieve (filter) |
|---|---|
| from some page on in $A$ | $A$ is kept |
| in $A$ again after each page | $A$ meets each kept sheet |
| converges to $p$ | keeps each neighbourhood of $p$ |
| cluster point | in the closure of each kept sheet |
| subnet | finer filter |
| notes put through the machine $f$ | image of the filter |

## The road so far

![Figure 7. From the left shelf to the right one and back.](figs/07-en.svg)

In the evening Oliver sat between the shelves and made copies of copies. He took the even pages, then every second page of these, then again every second. With the journal of the cousin it was over after the first copy, for only the hut $0$ was left. But with the journal $1,2,3,4,\ldots$ the heap on the right grew with each copy. He wanted to know whether this comes to an end. What does a sieve look like to which nothing more can be added?

## The mathematical secret

> **From net to filter.** For a net $(x_\alpha)$ let $T_\alpha=\{x_\beta:\beta\succeq\alpha\}$. The sets that contain some $T_\alpha$ form the filter of tails $\mathcal F$, and $A\in\mathcal F$ exactly when the net is in $A$ from some index on.
>
> **From filter to net.** For a filter $\mathcal F$ take the pairs $(x,A)$ with $x\in A\in\mathcal F$, with $(x,A)\preceq(y,B)$ if $B\subseteq A$, and the net that sends $(x,A)$ to $x$. Its filter of tails is $\mathcal F$ again.
>
> **The same limits.** A net and its filter of tails have the same limits and the same cluster points. So do a filter and its net.
>
> **Subnets.** The filter of tails of a subnet contains the filter of tails of the net. Each filter that contains the filter of tails of a net is the filter of tails of a subnet.

Read $T_\alpha$ as "all notes from page $\alpha$ on". The sign $\in$ means "is an element of", so $x\in A\in\mathcal F$ says that $x$ lies on the sheet $A$ and that $A$ is kept. As before, $\alpha\preceq\beta$ and $\beta\succeq\alpha$ both say that $\beta$ is later than $\alpha$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Tail | A sheet with all notes from one page on | Come from the left shelf to the right one |
| Page number $(x,A)$ | As many pages for each sheet as it has points | Come from the right shelf to the left one |
| There and back | Ten years become two pages | Know what is lost: order and number, but no limit |
| Subnet and finer filter | Fewer pages, more certainty | Go over to a cluster point in both languages |
| Two languages | The dictionary on the door | Use for each proof the one that makes it short |

## Think about it

1. A journal notes $a,b,c,a,a,a,\ldots$, from page $4$ on only $a$. Which sieve on the three stones belongs to it?
2. A sieve keeps only the sheet $\{a,b,c\}$. How many pages has its journal, and which page is later than which?
3. A sieve on the three stones is built on $\{b,c\}$. Oliver notes only one point for each sheet. Which sieves can come out on the way back?

::: {.answers}
**Answers.** 1. The tail from page $4$ on is $\{a\}$. So all sets with $a$ in them are kept: $\{a\},\{a,b\},\{a,c\},\{a,b,c\}$. The first three pages leave no trace. 2. Three pages, $(a,X)$, $(b,X)$ and $(c,X)$ with $X=\{a,b,c\}$. Each is later than each other one, because $X$ lies in $X$. 3. For $\{b,c\}$ he notes either $b$ or $c$. This page is the last, so the sieve built on $\{b\}$ comes out or the one built on $\{c\}$. What he notes for $\{a,b,c\}$ makes no difference. The right one never comes out.
:::

## History notes

**The book from the wrong university.** The left shelf owes its name to J. L. Kelley. The University of California demanded that everybody on its staff swear never to have been a member of the Communist Party. Kelley had never been one, but he refused to swear, and in 1950 he was dismissed. He found a place for two years at Tulane University, and there he completed his book "General Topology", which came out in 1955. Generations of students learnt from it to travel with nets. In October 1952 the highest court of California ruled that the university had no right to demand an oath of its own, for that was a matter for the state, and in 1953 Kelley was back in Berkeley. For the word "filter" his book points, on page 83, to Henri Cartan in France.

*Source: J. J. O'Connor and E. F. Robertson, "John Leroy Kelley", MacTutor History of Mathematics Archive; J. S. Caragozian, "The University of California's Loyalty Oath Fight", California Supreme Court Historical Society; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (F)".*
