---
title: Whose Coats Hang There?
form: 2
quote: "If you see a gentleman who sings and plays the trumpet at the same time, please ask him to breathe."
by: "A note on the counter, in Oliver's handwriting"
---

"Orchestra: hooks 1, 3, 4. Chorus: hooks 4, 5." These two notes lay on the counter of the opera cloakroom on Tuesday evening, and Oliver read them with growing excitement. They were written by Loxenn, the old attendant, who wasted no ink.

The notes were for the end of the evening. Six coats hung on the short rail by the door, three from the orchestra and three from the chorus. After the last song they had to be carried out on two trolleys, one for the musicians and one for the singers, and the notes said which hooks to visit.

Oliver looked at the first note and then at the second. Hook 4 was on both. So somebody, he told Alice, was in the orchestra and in the chorus at once. There was a person in this house who could play and sing in the same opera, and perhaps in the same moment, and he, Oliver, was going to find him.

Does a hook on both lists mean a coat on both lists?

## The man who sang and played

The stove stood below hooks 3 and 4. Oliver sat down behind it, looked up at hook 4 and waited. The clock struck nine, and the interval began. Then two gentlemen came down the stairs together, a thin one with a trumpet under his arm and a stout one who was humming. Each of them reached up to hook 4, each of them took a handkerchief out of a coat of his own, and they went up again.

![Figure 1. The short rail on Tuesday evening. Six coats hang on six hooks, but two hooks carry two coats each, and two carry none.](figs/01-en.svg)

::: {.verse}
**The Singing Trumpeter**

| He waited for a man who sang
| and blew a trumpet too.
| Nine times the clock above him rang,
| and no such man came through.
|
| Then down the staircase, side by side,
| two cheerful fellows came.
| Their coats were two, one slim, one wide.
| The hook was just the same.
:::

A thin musician and a stout tenor had shared a hook, and that was the whole secret. Loxenn's notes were perfectly right. Oliver's sentence about them was wrong. To see where it went wrong, one has to draw the arrows.

## Where did these coats go?

In section 5.1 a list that gives each coat exactly one hook was called a function. Call this one $h$, like "hook". So $h(\text{trumpet})=4$, and here "trumpet" means the coat of the man with the trumpet.

![Figure 2. The function h. The three upper coats belong to the orchestra and the three lower ones to the chorus. The two groups meet only on the right side.](figs/02-en.svg)

Loxenn had not asked about one coat. He had taken a whole set of coats and collected all their hooks. This set of hooks is called the **image** of the set of coats, and one writes it with the same letter: $h(\text{orchestra})=\{1,3,4\}$ and $h(\text{chorus})=\{4,5\}$. Three coats of the chorus give only two hooks, for the soprano and the alto share hook 5, and a set names nothing twice.

Now one can see the mistake. No coat belongs to both groups, so the set "orchestra and chorus" is empty, and its image is empty too. But the two images have hook 4 in common. When different coats go to the same hook, their arrows meet, and from the hook alone nobody can tell that they came from different sides.

One direction is still certain. If a flute player also sang in the chorus, his coat would belong to both groups, and its hook would stand on both notes. So the image of "both" always lies inside the common part of the two images. It can be smaller, and on this evening it was: no hook at all, against hook 4.

With "or" there is no trouble. All six coats together use the hooks 1, 3, 4 and 5. These are exactly the numbers that stand on the first note or on the second.

## Which coats came here?

Alice asked the other question. She put a finger on a hook and asked which coats had come there. This is a different kind of question, and Loxenn had a good use for it. Hooks 3 and 4 are above the stove, so the coats there are warm. Hooks 4 and 5 are under a water pipe that drips, so the coats there are wet. Which coats are warm **and** wet?

![Figure 3. The warm hooks 3 and 4, the wet hooks 4 and 5, and the coats that hang on them.](figs/03-en.svg)

For a set of hooks, the set of all coats that hang on them is called the **preimage**. It is written with a small $-1$, so the coats on the warm hooks are $h^{-1}(\{3,4\})$. One reads it as "the coats that go to 3 or 4".

| Hooks | Coats that hang there |
|---|---|
| warm: 3, 4 | harp, trumpet, tenor |
| wet: 4, 5 | trumpet, tenor, soprano, alto |
| warm and wet: 4 | trumpet, tenor |
| warm or wet: 3, 4, 5 | harp, trumpet, tenor, soprano, alto |
| not warm: 1, 2, 5, 6 | drum, soprano, alto |

Oliver, who was careful now, took the first two lines and looked for the coats that stand in both of them. He found the trumpet and the tenor, and the third line says the same. The fourth line is the first two put together. The fifth line has exactly the coats that are missing in the first. This time nothing went wrong, and he wanted to know why it could not go wrong.

The reason is the promise of section 5.1. Each coat has exactly one hook. If a coat is warm, its hook is a warm one. If it is wet, its hook is a wet one. But the coat has only one hook, so this one hook is both warm and wet. Two different coats can meet on one hook, but one coat cannot be on two hooks.

For "or" and "not" one asks the one hook in the same way. The coat of the soprano hangs on hook 5. This hook is wet, so it is a hook that is warm or wet, and the coat belongs into the fourth line. The coat of the drum hangs on hook 1. This hook is not warm, and the coat has no other one, so the coat belongs into the line "not warm".

## There and back

"Then I can load the trolley in this way," said Oliver. "I ask the orchestra for its hooks, and then I take all the coats from these hooks."

They tried it on paper, and it was good that they did. The orchestra has the hooks 1, 3 and 4. From these hooks come the coats of the drum, the harp, the trumpet and the tenor. The tenor would have been carried off with the musicians, or at least his coat would have been.

![Figure 4. There and back from both sides. Above, a coat that shares a hook brings a stranger home. Below, an empty hook is lost.](figs/04-en.svg)

| The way | Start | There | Back again | What happened |
|---|---|---|---|---|
| Begin with coats | trumpet | hook 4 | trumpet, tenor | a stranger came along, because hook 4 is shared |
| Begin with hooks | hooks 5, 6 | soprano, alto | hook 5 | hook 6 is gone, because nothing hangs on it |

If one starts with coats, one gets all of them back and perhaps more. If one starts with hooks, one gets nothing new and perhaps fewer. The first comes from a shared hook, and the second from an empty one.

So the little $-1$ promises less than it seems to. It does not say that there is a function that leads from a hook to its coat. For hook 4 there are two coats, and for hook 6 there is none. The preimage has a modest trick against this: it takes a set of hooks and it gives a set of coats. If nothing hangs there, its answer is the empty set, which is an honest answer.

## The same thing on a curve

Numbers share hooks as well. Take the rule $n\mapsto n^2$ on the whole numbers, negative ones too. Then $-1$ and $1$ both go to 1. The set $\{-1\}$ and the set $\{1\}$ have no number in common, but their images are equal. This is the trumpet and the tenor once more.

| Question about squares | Answer | Why |
|---|---|---|
| Which numbers go to 4? | $-2$ and $2$ | both have the square 4 |
| Which numbers go to $-1$? | none | no square is negative |
| Where does the stretch from $-1$ to $2$ go? | to the stretch from 0 to 4 | the lowest place lies between the ends |

The last line is for all real numbers of the stretch, and it is a trap. The ends $-1$ and $2$ have the squares 1 and 4, so Oliver first said "from 1 to 4". But on the way from $-1$ to $2$ one walks through 0, and there the square is 0.

![Figure 5. The image of the stretch from −1 to 2 under squaring. The curve goes down to 0 before it climbs to 4.](figs/05-en.svg)

Whoever searches in a computer asks for a preimage. Each photograph has one day on which it was taken, and "all photographs from May" is the preimage of the days of May. One can say "from May, and not from a Sunday", and the machine may treat the two conditions one by one and compare the results at the end. It gets the right photographs, because the preimage keeps "and", "or" and "not".

## The road so far

![Figure 6. Two questions, and what each of them keeps.](figs/06-en.svg)

::: {.verse}
**Two Questions**

| Ask coats for hooks, and you may find
| one hook upon two lists,
| although no coat belongs to both
| and no such man exists.
|
| Ask hooks for coats, and you can trust
| the "and", the "or", the "not",
| because one hook is all the hooks
| that any coat has got.
:::

Oliver wrote the names of the coats beside the hooks on Loxenn's notes, and the trolleys were loaded without a mistake. Then a late guest came down the stairs, out of breath, and held out a small ticket with a number. From the ticket one had to find the coat, and from the coat the hook. That is one rule after another rule. Can one make a single rule of the two?

## The mathematical secret

Four signs save many words. $S\subseteq A$ means "all elements of $S$ are in $A$", $T\cap U$ is the set of what is in both, $T\cup U$ the set of what is in at least one of them, and $B\setminus T$ is what is in $B$ but not in $T$. The set $S'$, read "S prime", is a second set beside $S$.

> **Image.** Let $f:A\to B$ be a function and $S\subseteq A$. The image of $S$ is the set $f(S)$ of all values $f(a)$ with $a\in S$. It is a subset of $B$.
>
> **Preimage.** For $T\subseteq B$ the preimage of $T$ is the set $f^{-1}(T)$ of all $a\in A$ with $f(a)\in T$. It is a subset of $A$, and it can be empty. It exists for each function.
>
> **The preimage keeps everything.** For all $T,U\subseteq B$:
>
> $$\begin{gathered}f^{-1}(T\cap U)=f^{-1}(T)\cap f^{-1}(U)\\ f^{-1}(T\cup U)=f^{-1}(T)\cup f^{-1}(U)\\ f^{-1}(B\setminus T)=A\setminus f^{-1}(T)\end{gathered}$$
>
> Proof of the first line: $a$ is in the left side if and only if $f(a)$ is in $T$ and in $U$, and this says that $a$ is in the right side. For the other two lines put "or" and "not" in place of "and".
>
> **The image keeps "or".** For all $S,S'\subseteq A$ we have $f(S\cup S')=f(S)\cup f(S')$, but only $f(S\cap S')\subseteq f(S)\cap f(S')$. The two sides of the second statement are equal for all $S$ and $S'$ if and only if no two elements of $A$ share a value.
>
> **There and back.** Always $S\subseteq f^{-1}(f(S))$ and $f(f^{-1}(T))\subseteq T$.

The "if and only if" about the image has a short reason. If $a$ and $a'$ share a value, take $S=\{a\}$ and $S'=\{a'\}$: nothing is in both sets, but the value is in both images. If nobody shares, a hook on both lists has only one coat, and this coat must stand on both lists.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Image $f(S)$ | The hooks on Loxenn's note | To see where a whole group goes |
| Preimage $f^{-1}(T)$ | All coats on the warm hooks | To find everything with a given answer |
| Preimage keeps "and" | One coat has one hook | To treat conditions one by one |
| Image can lose "and" | The trumpet and the tenor on hook 4 | A warning: a common hook is no common coat |
| There and back | A stranger on the trolley, an empty hook forgotten | To see what sharing and gaps do |

## Think about it

1. A function sends each word to its number of letters. The words are cat, hat, coat, hook and umbrella. What is the image of the set {cat, hat, coat}? What are the preimages of $\{4\}$ and of $\{5\}$?
2. In a school each pupil has one birthday month. The chess club and the choir both have somebody who was born in May. Must a pupil be in both?
3. Why can the preimage of $\{4\}$ and the preimage of $\{5\}$ never have an element in common, whatever the function is?

::: {.answers}
**Answers.** 1. The image is $\{3,4\}$, since cat and hat both go to 3. The preimage of $\{4\}$ is {coat, hook}. The preimage of $\{5\}$ is empty. 2. No. The month May is on both lists, but it can come from two different pupils. It is hook 4 again. 3. An element of both would have the value 4 and the value 5. A function gives it only one value. In signs, $f^{-1}(\{4\})\cap f^{-1}(\{5\})=f^{-1}(\{4\}\cap\{5\})$, and this is the preimage of the empty set, which is empty.
:::

## History notes

**Three answers and one person.** In the year 2000 Latanya Sweeney asked how many people in the United States hide behind the same three answers: postal code, date of birth and gender. She used the census of 1990. For 216 of 248 million people, that is 87 percent, the three answers were likely to describe one person only. She also bought the list of voters of Cambridge in Massachusetts for twenty dollars, and it had names beside the same three answers. So a list without names can still give a name away. In the words of this tale: the preimage of three answers is often a single person.

*Source: L. Sweeney, "Simple Demographics Often Identify People Uniquely", Carnegie Mellon University, Data Privacy Working Paper 3, 2000.*

**Dedekind's word.** In 1888 Richard Dedekind published a book about what numbers are. In it he spoke about a "mapping" of a set, in German *Abbildung*, which is also the word for a picture in a book. A thing has a picture, and a set of things has a picture too. José Ferreirós points out that Dedekind already had the image, the identity map, the composition of maps, and the maps in which different things have different images. Only the arrow was still missing. When we say "image" for the hooks of the orchestra, we use his picture.

*Source: J. Miller, "Earliest Uses of Function Symbols", MacTutor History of Mathematics, with a remark by J. Ferreirós.*
