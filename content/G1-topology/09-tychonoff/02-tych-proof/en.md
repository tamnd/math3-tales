---
title: The Voice That Knew Two Words
form: 2
quote: "Ask me where I am, and I have nothing to say. Ask me whether I am under the bed, and I am glad to help."
by: "The voice in the speaking tube, if it had more than two words"
---

The voice in the speaking tube was perfectly polite, and it knew two words, "yes" and "no". Alice asked whether it lived in the palace. Yes. She asked whether its place behind door 3 was the bed. No. She asked where it was, then, and it said nothing at all, because that is not a question for yes or no.

Bernard put the suitcase down. If there was a resident whom nobody could find, the palace could not be packed. So they rang for the keeper of the keys.

The keeper was called Alexander. He had a rope over his shoulder, since he spent his Sundays on the mountain behind the palace, and he liked best to speak in limericks. On his belt hung three keys. Oliver looked at the three keys, then along the corridor without an end, and said that they had sent for the wrong man.

![Figure 1. A voice that answers each question with yes or no, and a keeper with three keys.](figs/01-en.svg)

::: {.verse}
**Three Keys**

| A voice in the tube in the hall
| Would answer the questions of all.
|     It said yes, it said no,
|     It was happy to go
| On like that until spring, or till fall.
|
| The keeper had three on a ring,
| And Oliver asked, "Will you bring
|     A key for each door?"
|     "Only three, and no more,
| For this district needs no other thing."
:::

## Three rules for a voice

Every question to the voice names a set of addresses, and asks whether its own address is in that set. Alexander listened for a while and wrote three rules on the wall.

1. To each question the voice says yes or no, and to the opposite question it says the opposite.
2. If two questions get a yes, then *both at once?* gets a yes too.
3. If a question gets a yes, then each wider question gets a yes. Whoever is on the lower half of a string is also on the string.

A set of answers that keeps these rules is called an **ultrafilter**. Chapter 8 has met it as a sieve that decides every question. It follows that the voice never says yes to something that fits nobody. By rule 3 it would then say yes to everything, and rule 1 does not allow that.

![Figure 2. The three rules. The orange part is what the question asks for.](figs/02-en.svg)

Each resident who tells the truth is such a voice. But is there a resident behind each voice? Here is one that has none. Take a string from which both ends have been cut off, so that the marks $0$ and $1$ are missing. *Are you below $\frac12$?* Yes. *Below $\frac1{100}$?* Yes. *Below one millionth?* Yes, and so on for each mark that you can name. Any ten of these answers fit somebody, namely a person who stands far enough down. All of them together fit nobody, because each person on the string has some mark, and there are marks below it. Nor is the voice near any mark. Take $\frac12$, for example, and round it the patch from $0.4$ to $0.6$. Whoever is below $\frac1{100}$ is not in this patch, so the voice says no to it, and round each other mark there is such a patch too. The voice speaks from the place where the end used to be.

This is the thing to look for. We say that the answers **close in** on a place $x$, or converge to $x$, if every open set with $x$ in it gets a yes. Then $x$ is called a **limit** of the voice. The voice on the cut string closes in on nothing.

## What the suitcase has to do with it

A cut string is not compact either, and this is no accident. *A world is compact exactly when each voice in it closes in on some place.* One can see why on the string behind door 1, which has both ends.

Suppose that a voice there closes in on no place. Then each place has an open patch round it to which the voice says no. The string is compact, so finitely many of these patches cover it, let us say three. The voice says *not in the first*, *not in the second*, *not in the third*. By rule 2 it says yes to all three at once. But nobody is outside all three patches, and to something that fits nobody the voice never says yes. So there is a place after all.

![Figure 3. Above: three patches cover the string, and a voice cannot say no to all three. Below: a string without its ends, and a voice that is always further to the left.](figs/03-en.svg)

The other direction is the one that Bernard needs. Suppose that a world is covered with open rugs and no finite number of them is enough. Now write a list of answers, *not on this rug*, one for each rug. Take any ten of them. The ten rugs are not enough, so somebody stands outside all ten, and for this person the ten answers are true together. By Chapter 8 such a list can be completed to a voice: one goes through all other questions, and to each one adds an answer that agrees with those already there. That this can be carried to the end is taken on trust here. The finished voice stands on no rug. A place on which it closed in would lie on some rug, and that rug would need a yes. So the voice closes in on nothing.

Therefore one need not look at rugs any more. The palace goes into the suitcase as soon as each voice in it closes in on an address.

## Behind one door

Alexander took his first key and said that he would ask about door 1 and nothing else.

He was allowed to do that. *Is your place behind door 1 between $0$ and $\frac12$?* is a question about the whole address, though it looks at one line. So the answers about door 1 alone keep the three rules, and they are a voice in room 1.

| The question at door 1 | Answer | What is left |
|---|---|---|
| between $0$ and $\frac12$? | yes | $0$ to $\frac12$ |
| between $0$ and $\frac14$? | no | $\frac14$ to $\frac12$ |
| between $\frac14$ and $\frac38$? | no | $\frac38$ to $\frac12$ |
| between $\frac38$ and $\frac7{16}$? | yes | $\frac38$ to $\frac7{16}$ |
| between $\frac38$ and $\frac{13}{32}$? | yes | $\frac38$ to $\frac{13}{32}$ |

Each question halves what is left. Five answers do not settle it, since $0.39$ would fit them as well. But the questions go on without end, and the pieces shrink to a single mark, which in this case is $\frac25$. Every open patch round $\frac25$ contains one of the pieces, and so it gets a yes by rule 3. The voice closes in on $\frac25$.

![Figure 4. Five questions behind door 1. The orange piece is what is left, and it shrinks to the mark at two fifths.](figs/04-en.svg)

Then Alice asked whether it was exactly at $\frac25$, and the voice said no. Nobody had expected that, but no rule forbids it. Give the cut string its end $0$ back, and the voice from before closes in on $0$, although it has never been there. In the same way this voice can be closer to $\frac25$ than any distance that you name, and still not be at it. What is found in this way is the place to which all answers point, and it need not be the address of the speaker.

Behind the other doors one cannot always halve. The skin of a ball has no left half that comes first. But each room is compact, and by the reason with the three patches there is a place. Alexander wrote them into the house book, one line for each door.

| Door | The room | The answers close in on |
|---:|---|---|
| 1 | a string | the mark $\frac25$ |
| 2 | the edge of a table | six o'clock |
| 3 | a chair and a bed | the chair |
| 4 | the skin of a ball | the lowest point |
| 5 | a string | the end $1$ |

## Why three keys are enough

One place out of each room is an address, and so the house book now contains one: $x=(\frac25,\text{six o'clock},\text{chair},\text{lowest point},1,\dots)$. Does the voice close in on $x$ in the palace too? Oliver did not think so. Every line had been found by itself, there were infinitely many lines, and nobody had asked a single question about all doors at once.

Nobody has to. Take any district round $x$, as the postman draws it, for example: *at door 1 between $0.35$ and $0.45$, at door 3 on the chair, at door 7 in this open patch round $x_7$, and at all other doors anywhere.* Behind door 1 the voice closes in on $\frac25$, so the first part gets a yes. Behind door 3 it closes in on the chair, so the second part gets a yes, and the third part gets one for the same reason. By rule 2 the first two parts together get a yes, and by rule 2 again all three do. The other doors want nothing. So the district gets a yes.

![Figure 5. The district asks at doors 1, 3 and 7. Three times yes is one yes for the district.](figs/05-en.svg)

Each open set round $x$ contains a district round $x$, and by rule 3 it gets a yes as well. So the voice closes in on $x$. This works for each voice, and so the palace is compact. That is the **proof of Tychonoff's theorem**. One step in it was borrowed from Chapter 8, that a list can be completed to a voice. A district may of course name a thousand doors, and then Alexander has to go back for more keys and use rule 2 many times. But he is never sent for infinitely many.

## A lamp that walks away

On Oliver's plan a district may ask at every door at once, and there the last step breaks. Go back to the palace in which each room is only a lamp. One evening somebody carries a single burning lamp along the corridor. First it is behind door 1, then behind door 2, then behind door 3, and it never comes back. Each state of the palace on the way is an address with one lamp burning.

Let a voice say yes to all that is true from some moment on. (To the questions which this leaves open, answers are added as before.) *Is door 1 dark?* Yes, the lamp has gone by. *Is door 100 dark?* Yes, later on. For each door the answer is yes. *Is every door dark?* No, since at each moment one lamp is burning. So the voice says yes at each single door, and no to all the doors together. It breaks no rule. Rule 2 speaks of two questions, and if one uses it often enough, of three or of a thousand, but never of infinitely many.

![Figure 6. A lamp goes along the corridor. Below each door it is dark from some row on, but no row is dark as a whole.](figs/06-en.svg)

| | The postman's plan | Oliver's plan |
|---|---|---|
| Behind each door the voice closes in on | "dark" | "dark" |
| The only address in question | the sleeper $0000\dots$ | the sleeper $0000\dots$ |
| Small districts round it | doors 1 to $n$ dark, the rest anything | even the sleeper alone |
| Does the voice say yes to them? | yes, for each $n$ | no |
| So the voice closes in on | the sleeper | nothing |

On Oliver's plan the voice has a limit in each room and no limit in the palace, and so this palace is not compact. Here one sees again what the word "finitely" in the postman's law is good for.

## A room full of fog

Can a voice close in on two places at once? If the two places have open patches that do not meet, it cannot, since the voice would have to say yes to both patches, and nobody is in both. A world in which any two places can be parted like that is called a Hausdorff space. If all rooms are Hausdorff, there is exactly one possible entry for each line of the house book. The palace is then Hausdorff too. Two different residents differ behind at least one door, and that one door is enough to part them.

But one room of the palace is full of fog. Two armchairs stand in it, and the fog is so thick that no open set tells them apart. The complete list of its open sets is this: nothing, and the whole room.

![Figure 7. On the left two places have patches that do not meet. On the right the only open set with a chair in it is the whole room.](figs/07-en.svg)

The foggy room is compact, as it has only two open sets. The one open set round the left chair is the whole room, and it gets a yes. With the right chair it is the same. So every voice closes in on both chairs, and Alexander may write into the book whichever he likes. For the proof it does not matter which, but something has to be written there.

So the proof uses a free hand in two places. Somebody completes a list of answers to a voice, and somebody chooses an entry wherever there are several. With one foggy room Alexander simply said "left".

## The road so far

![Figure 8. The steps of the proof.](figs/08-en.svg)

::: {.verse}
**The House Book**

| Ask only what is at door one,
|     And then what is at two.
| The answers close in on a place,
|     And any such will do.
|
| Write all these places in a row,
|     Then let a district call.
| It asks at three doors, or at ten,
|     But never asks them all.
|
| Three times a yes is one great yes,
|     And so, for all to see,
| The voice is to the written line
|     As near as near can be.
:::

Alexander shut the book, and only then did he notice the side corridor. It had no end either, and out of the crack below each of its doors came fog. Who chooses in infinitely many foggy rooms?

## The mathematical secret

> **The test.** An ultrafilter $\mathcal U$ on $X$ is the family of all sets to which a voice says yes. It converges to $x$ if each neighbourhood of $x$ is in $\mathcal U$. A space is compact exactly when each ultrafilter on it converges.
>
> **Convergence in a product.** Let $p_i:\prod_jX_j\to X_i$ be the projections: $p_i$ reads line $i$ of an address. Let $p_i(\mathcal U)$ contain the sets $A\subseteq X_i$ for which *is line $i$ in $A$?* gets a yes. In the product topology, $\mathcal U\to x$ holds exactly when $p_i(\mathcal U)\to x_i$ for each $i$.
>
> **Proof of Tychonoff's theorem.** Let $\mathcal U$ be an ultrafilter on $\prod_iX_i$. Each $p_i(\mathcal U)$ is an ultrafilter on the compact space $X_i$, so it has a limit. Choose one, $x_i$, for each $i$. Then $\mathcal U\to x=(x_i)$.
>
> **Hausdorff.** A product of Hausdorff spaces is a Hausdorff space, and in it each ultrafilter has at most one limit.

The letter $\mathcal U$ is a U in old script, for "ultrafilter". The arrow $\to$ is read "converges to". The proof uses the axiom of choice twice: for the existence of enough ultrafilters, and for the choice of the limits $x_i$. For Hausdorff rooms the second choice is not needed. With the box topology the statement on convergence is false.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ultrafilter | A voice that says yes or no to everything and keeps three rules | Test compactness without looking at covers |
| Limit | The mark on which the answers close in | Find a place, though the speaker need not stand there |
| Projection | Questions about door 1 only | Make one hard problem into one easy problem for each room |
| Proof of Tychonoff | Three keys, and three times yes | See why a basic open set may name only finitely many doors |
| Hausdorff | One entry in each line of the book, or fog | Know when a limit is unique, and when one has to choose |

## Think about it

1. A voice in room 1 closes in on $\frac25$. What does it say to *between $0.39$ and $0.41$?* And what may it say to *exactly $\frac25$?*
2. In the palace of lamps a voice says: door $n$ is burning if $n$ is even, and dark if $n$ is odd. On which address does it close in on the postman's plan? Must the voice be this resident?
3. Behind doors 1 and 2 there are foggy rooms with two armchairs each, and behind all other doors there are lamps. How many addresses can Alexander write into the book for one voice?

::: {.answers}
**Answers.** 1. Yes, because this is an open patch round $\frac25$. To *exactly $\frac25$?* it may say yes or no, because a single mark of the string is not an open set.

2. On $0101010\dots$ It need not be this resident. It may say yes for each door and no for all together, as the voice of the walking lamp did.

3. Four. There are two possible entries at each of the foggy doors, and $2\cdot2=4$. At a lamp there is no choice, because the voice says either "dark" or "burning", and the two are open sets that do not meet.
:::

## History notes

**An instrument to replace the sequences.** The voice of this tale was put into mathematics by Henri Cartan in 1937, in two short papers with the titles "Théorie des filtres" and "Filtres et ultrafiltres". He began the first by saying that sequences had done good service in topology, but that they are not fit for the study of general spaces, and that he wanted to show the instrument which should replace them. Bourbaki's book on general topology was the first to make full use of it. A sequence runs through a palace step by step. An ultrafilter answers the questions of all doors, and that is why one can ask it at a single one.

*Source: Stijn Vermeeren, "Sequences and nets in topology", arXiv:1006.4472.*

**The keeper of the keys had a namesake.** James Waddell Alexander (1888 to 1971) was an American topologist, best known for a polynomial that helps to tell knots apart. From 1933 until 1951 he belonged to the Institute for Advanced Study in Princeton, and he never drew a salary there, because he was rich and did not need one. His colleagues remembered his great fondness for limericks and his passion for mountain climbing. The keeper in this tale has his name, his rope and his limericks, and all the rest is invented. A lemma of the real Alexander comes into the next tale, on a slip of paper.

*Source: MacTutor History of Mathematics, "James Waddell Alexander".*
