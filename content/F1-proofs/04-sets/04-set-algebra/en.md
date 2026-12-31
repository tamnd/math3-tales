---
title: Neither Broken nor Blue
form: 2
quote: "I have a small chip in my rim, and a great deal of free time."
by: "A cup that was not chosen"
---

The café across the river writes short notes. This one was pinned to an empty crate, and it said: "Not (broken or blue), please."

On the table in the dining room stood twelve cups. Alice and Oliver wanted to fill the crate before lunch, and each of them started at one end of the table. After a minute they stopped and stared at each other. Alice was putting cups *away*. Oliver was putting cups *in*.

"You are doing it the wrong way round," said both of them.

They had read the same note. Will the right cups be in the crate at the end?

## Two people, one pile

There are four kinds of cup on the table. (A crack or a missing piece counts as broken here.) One is broken and blue. Two are broken and white. Four are whole and blue. Five are whole and white.

![Figure 1. The twelve cups. Four of them have a gold rim, which nobody has asked about yet.](figs/01-en.svg)

Alice begins with the bracket. First she looks for everything that is "broken or blue", and she pushes it to the wall. These are $1+2+4=7$ cups. What the note wants is the rest: $12-7=5$.

Oliver does not make a pile that he does not want. He takes one cup after the other in his hand and asks it two questions. *Are you whole? Are you not blue?* Only a cup that says yes both times goes into the crate. He also gets five cups.

They compare, cup by cup. The five are the same five.

![Figure 2. Alice takes a large pile away. Oliver asks each cup two questions. The same five cups are left.](figs/02-en.svg)

Let $A$ be the set of the broken cups and $B$ the set of the blue ones, and let the twelve cups be the universal set $U$. Alice has built the complement of a union. Oliver has built the intersection of two complements:

$$(A\cup B)^c=A^c\cap B^c$$

Look at the little sign in the middle. On the left there is an "or", on the right an "and". This is the first of **De Morgan's laws**.

## The label

Oliver was pleased, and he wrote a label for the crate, so that the errand boy could check it. "Not (broken or blue)" had a bracket in it, and Oliver does not like brackets on labels. He wrote: *not broken or not blue*. It sounded the same to him.

The errand boy was a careful person. He read the label, looked at the crate, and saw that it was far too empty. He took a broken white cup. Is it not broken, or not blue? It is not blue. In it went. He took a whole blue cup. It is not broken. In it went. When he drove off, there were eleven cups in the crate, and one was left on the table. It was the only cup that is broken *and* blue.

![Figure 3. What the label lets into the crate: eleven cups. Only the cup that is broken and also blue stays at home.](figs/03-en.svg)

::: {.verse}
**The Cup with the Crack**

| "I am not blue," a white cup said,
|     "The label speaks of me."
| They wrapped it up, they sent it out,
|     They filled it up with tea.
|
| It held the tea a little while,
|     And then it let it go.
| The guest looked up, the guest looked down,
|     His shoes were first to know.
:::

The label is not nonsense. It is the right answer to another note, namely "Not (broken and blue), please." Only one cup is both, and all the others may go. This is the second law:

$$(A\cap B)^c=A^c\cup B^c$$

| What stands on the paper | Cups that fit | In signs |
|---|---|---|
| not (broken or blue) | 5 | $(A\cup B)^c$ |
| not broken and not blue | 5 | $A^c\cap B^c$ |
| not (broken and blue) | 11 | $(A\cap B)^c$ |
| not broken or not blue | 11 | $A^c\cup B^c$ |

So both laws have the same rule. The "not" goes into the bracket and sticks to each part, and the word in the middle turns over: "or" becomes "and", and "and" becomes "or".

## Twelve cups are not a proof

The café sent the crate back, with a letter of complaint, and this time the right five cups went. Professor Abel read the note, the label and the letter, and he had one question. The laws had fitted twelve cups. Next week there will be other cups in another house. How do we know that the laws will fit those?

Alice wanted to try with more cups. Oliver said no, and he had the better idea. A new cup can have a new pattern or a new crack, but the note and the label do not ask about that. They ask only whether it is broken and whether it is blue. And for two questions there are four pairs of answers, in this house and in any other.

| The cup is | in $A\cup B$? | in $(A\cup B)^c$? | in $A^c$? | in $B^c$? | in $A^c\cap B^c$? |
|---|---|---|---|---|---|
| broken, blue | yes | no | no | no | no |
| broken, not blue | yes | no | no | yes | no |
| whole, blue | yes | no | yes | no | no |
| whole, not blue | no | yes | yes | yes | yes |

The third column and the last one are equal in all four rows. Every cup in the world belongs to one of these rows, and so the law holds for every cup. That *is* a proof. The twelve cups were only a test. And if some kind does not occur at all, nothing is lost, for then there is no cup in that row that could cause trouble.

![Figure 4. Each law in two ways, and blue is the answer. On the left the stripes show the bracket, and blue is all the rest. On the right $A^c$ and $B^c$ have stripes of their own: for "and" blue needs both, for "or" one is enough.](figs/04-en.svg)

One can write the same proof for a thing $x$ in $U$, without a table, as a chain of "exactly when":

$$
\begin{aligned}
x\in(A\cup B)^c&\iff\text{not }(x\in A\text{ or }x\in B)\\
&\iff x\notin A\text{ and }x\notin B\\
&\iff x\in A^c\cap B^c
\end{aligned}
$$

The first and the last step only say what the signs mean. The step in the middle is a law about statements, and you know it from Chapter 1. So it is with all laws of sets: behind $\cup$ stands "or", behind $\cap$ stands "and", behind the complement stands "not", and each law of these three words gives a law of sets for nothing. For example, "$P$ and $Q$" says the same as "$Q$ and $P$", and so $A\cap B=B\cap A$.

Lifts know this law too. A lift must not move if the door is open or the load is too heavy. When may it move? When the door is shut *and* the load is not too heavy. A builder who puts an "or" there gets a lift that moves with an open door, as long as few people are in it.

## Laws one gets for nothing

In the afternoon a woman came to the door who makes pictures out of broken china. She wanted broken cups that are blue or have a gold rim. Let $C$ be the set of the cups with a gold rim. One can first put "blue or gold" together and then look for the broken ones among them. One can also fetch the broken blue ones, then the broken gold ones, and pour the two together. Each time it is the same two cups.

$$A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$$

That looks like $2\cdot(3+4)=2\cdot3+2\cdot4$, and for this reason it is called a **distributive law**. But sets can do more than numbers. For them the law also holds if both signs change places:

$$A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$$

Test it with the cups. On the left are the three broken cups, and with them the one blue cup that has a gold rim: four cups. On the right there are two lists. Seven cups are broken or blue, and six are broken or have a gold rim. Which cups are in both lists? Every broken cup is. A whole cup must be blue for the first list and have a gold rim for the second. So these are the same four cups.

Now try the law with numbers: $2+3\cdot4=14$, but $(2+3)\cdot(2+4)=30$.

![Figure 5. Both distributive laws, each in two ways. The two parts of a formula have stripes of their own. For ∩ blue needs both stripes, for ∪ one is enough. The blue shape on the left is the same as on the right.](figs/05-en.svg)

Three questions give eight kinds, and three rings show all eight. So here a picture is a proof as well, if one looks at each of the eight places: it is blue on both sides or on neither. With four sets there are $16$ kinds, and four *round* rings cannot show them all. The workshop will come back to that. A table with $16$ rows still works, and so does the chain of "exactly when".

## A law that is not one

On the tray lay the three broken cups. Oliver put all five blue ones there too, and then he took all blue ones off again. "First I add $B$, then I take $B$ away," he said, "and so $A$ is there again."

On the tray lay two cups.

![Figure 6. Three broken cups, then the blue ones come, then the blue ones go. One cup went that had been there from the beginning.](figs/06-en.svg)

The broken blue cup had been there from the beginning, and it left with the other blue ones. So $(A\cup B)\setminus B=A$ is *not* a law, and one tray is enough to show it. An even smaller one is $A=B=\{1\}$: on the left nothing is left, and on the right there is the $1$. What does hold is $(A\cup B)\setminus B=A\setminus B$. The false law comes true in one case only, when no broken cup is blue, or in signs: when $A\cap B=\varnothing$.

## The road so far

![Figure 7. The laws of sets stand on three little words.](figs/07-en.svg)

::: {.verse}
**When a Not Comes In**

| A "not" came through the bracket's door,
|     And there it split in two:
| One half sat down on "broken" first,
|     The other sat on "blue".
|
| The little word that stood between
|     Was told to turn about:
| It was an "or" when it went in,
|     An "and" when it came out.
|
| And if an "and" was there at first,
|     It comes out as an "or".
| So read the word between the two
|     Before you shut the door.
:::

The woman with the broken china also took the label, because she liked the colour. Next, Quonna said, was the long shelf in the corridor. The boxes on it had the numbers $1$, $2$, $3$ and so on, and each one was smaller than the one before. Alice went ahead to look for the last box, and she was not back for supper. Is there anything that lies in *all* of these boxes?

## The mathematical secret

> Let $A$, $B$, $C$ be sets.
>
> **De Morgan's laws**, for $A,B\subseteq U$: $(A\cup B)^c=A^c\cap B^c$ and $(A\cap B)^c=A^c\cup B^c$.
>
> **Distributive laws:** $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ and $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$.
>
> **First laws:** $A\cup B=B\cup A$, $(A\cup B)\cup C=A\cup(B\cup C)$, $A\cup A=A$, and the same with $\cap$. Also $A\cup\varnothing=A$, $A\cap\varnothing=\varnothing$ and $A\cap B\subseteq A\subseteq A\cup B$.
>
> **Inclusion as an equation:** $A\subseteq B$ exactly when $A\cap B=A$.

The first laws say that order and brackets do not matter as long as all signs are the same. $A\cup A=A$ means that nothing counts twice: the broken cups together with the broken cups are still three cups. When $\cup$ and $\cap$ stand in one line, the bracket is needed.

The last law in cups: go through the broken cups and keep only the blue ones. That is $A\cap B$. If every broken cup is blue, you keep them all, and $A\cap B=A$. If one broken cup is white, you lose it, and $A\cap B$ is not $A$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $(A\cup B)^c=A^c\cap B^c$ | Two helpers, five cups | Taking a "not" into the bracket |
| $(A\cap B)^c=A^c\cup B^c$ | Eleven cups, one stays at home | What the short label really says |
| Table of the kinds | Four rows for all cups in the world | A proof with a finite number of cases |
| Chain of "exactly when" | The word turns over in the middle | A proof for sets of any size |
| $(A\cup B)\setminus B=A\setminus B$ | Three cups on the tray, then two | Beware of rules from adding |

## Think about it

1. A door has the sign "Not for (dogs or bicycles)". Say it without a bracket. Who may go in?
2. Test both De Morgan laws with $U=\{1,\ldots,8\}$, $A=\{1,2,3\}$ and $B=\{3,4\}$.
3. Is $A\setminus(B\setminus C)=(A\setminus B)\setminus C$ for all sets? Try $A=B=C=\{1\}$.

::: {.answers}
**Answers.** 1. "Not for dogs and not for bicycles". Whoever is not a dog and also not a bicycle may go in, by the first law. 2. $A\cup B=\{1,2,3,4\}$, and its complement is $\{5,6,7,8\}$. $A^c=\{4,5,6,7,8\}$ and $B^c=\{1,2,5,6,7,8\}$ have exactly $5,6,7,8$ in common. $A\cap B=\{3\}$, and its complement is $\{1,2,4,5,6,7,8\}$. This is also $A^c\cup B^c$. 3. No. On the left $B\setminus C=\varnothing$, and $A\setminus\varnothing=\{1\}$. On the right $A\setminus B=\varnothing$, and it stays empty.
:::

## History notes

**An old law with a younger name.** The two laws about "not" are older than Augustus De Morgan (1806 to 1871), whose name they have. Logicians of the Middle Ages knew them, and they are written out in the *Summa Totius Logicae* of William of Ockham, who lived from about 1287 to 1347. De Morgan found them again. In 1850 he wrote: "The contrary of an aggregate is the compound of the contraries of the aggregants". An aggregate is an "or", and a compound is an "and". C. I. Lewis wrote of "De Morgan's Theorem" in 1918.

*Source: Earliest Known Uses of Some of the Words of Mathematics (D), MacTutor, University of St Andrews.*
