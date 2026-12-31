---
title: How to Catch a Boaster
form: 2
quote: "This key was already bent when I found it. The sardines had gone too."
by: "Oliver, in the book of complaints"
---

On Wednesday morning there was one word too many on the shop sign of Kennax. The sign says *All my keys turn*, in gold letters, and for thirty years nobody had objected. Now somebody had written under it in pencil, small and polite: *All?*

Kennax blamed the postman. She polished the gold, but the pencil she could not rub out, because it was a fair question. A key turns, she explained, if it opens the lock for which it was cut. And all of hers did. Then Oliver came up from the cellar, where he had been sent to look for a broom, and he was carrying a bag. On the bag was written *Do not show to customers*, and inside there were $23$ keys. Not one of them turned.

He pushed the cups aside and began to lay the keys on the counter in a straight line, each one with a little label. He meant to be thorough. How many of them did he need?

## The bent one

The first key had been used by somebody to open a tin of sardines. It was bent like a question mark, it smelled, and it turned in no lock at all. With this key on the counter, the sign was false. It says that *all* keys turn, and here was one that did not. The other $22$ could have stayed in the bag.

![Figure 1. One bent key is enough against the word "all". The next 22 make the row longer, but the sentence was false before.](figs/01-en.svg)

An element that makes a sentence with "all" false is called a **counterexample**. It does not matter how many good keys there are. Kennax fetched a box of keys that turned beautifully, a hundred of them, and set it beside the sardine key. It did not help, for the sign was still false.

It is unfair, if you like. Whoever says "all" has to answer for each single one, and whoever doubts it needs only one. Yesterday Oliver was on the wrong side of this. Today he enjoyed it.

## The wrong opposite

Kennax is honest, although she has cellars. If the sign was false, then the opposite must be true, and she would paint the opposite. Oliver wrote it down for her: *None of my keys turn.*

She read it and grew red. That very morning she had opened her own shop with a key of her own. So this sentence was false as well!

Alice took three keys, hung them on a hook, and counted out what can happen. All three of them turn, or two, or one, or none.

| Keys on the hook that turn | *All turn* | *None turns* | *At least one does not turn* |
|---:|---|---|---|
| 3 | true | false | false |
| 2 | false | false | true |
| 1 | false | false | true |
| 0 | false | true | true |

The opposite of a sentence must be true whenever the sentence is false, and false whenever it is true. Go down the table with your finger. In the two middle lines "all" and "none" are false together, so neither is the opposite of the other. But the last column says the other thing each time. The opposite of *all turn* is ***at least one does not turn***.

![Figure 2. Four hooks with three keys. "None turns" fits the last hook only. "At least one does not turn" fits each hook on which "all turn" fails.](figs/02-en.svg)

In daily life this gets lost quickly. If the teacher says "not all of you have done your homework", then the whole class looks guilty. But she has only spoken of one, or perhaps of more.

## Planks in a row, planks side by side

Why must it be like this? With three keys one can write out the word "all". *All turn* means: the first turns **and** the second turns **and** the third turns. That is like a path over three planks that lie one behind the other. If a single plank breaks, nobody gets across.

*There is one that turns* means: the first turns **or** the second turns **or** the third turns. That is like three planks side by side over the same stream. Now one broken plank stops nobody, and two do not either. The way is closed only when all three are broken.

![Figure 3. "And" is a path of planks in a row, and one gap stops it. "Or" is planks side by side, and only gaps in all of them stop it.](figs/03-en.svg)

These are the two rules of De Morgan from Chapter 1, with three parts in place of two. "All" is a long "and". "There is" is a long "or". The rule does not mind the length. It even holds when the row has no end and nobody can write it out. If it is false that every plank holds, then at least one is broken. If it is false that there is a plank that holds, then each of them is broken.

::: {.verse}
**One Is Enough**

| The sign was large, the sign was proud.
| "All keys will turn," it said out loud.
| One crooked key that hung its head
| Made false the thing the sign had said.
|
| But if I say, "One key will do,"
| Then do not stop at one or two.
| To prove me wrong you must go on
| Until the last untried is gone.
:::

## The lady from door 5

While they were still looking at the hook, the lady from door $5$ came in. She had lost her key. On the shelf stood a cigar box with $15$ keys that had been found in the street, and nobody knew where they belonged. Kennax, who wanted to be right about something on that day, pointed at it. "One of those will open your door," she said.

The lady took a key out, tried it, came back and said that it was not true. Was she right? She had tried *one* key. That is enough against "all". But against *there is a key in this box that opens door 5* it is almost nothing, for the good one may still be in the box. She had to try the second, and the third. It took a minute for each key, and after $15$ minutes she had tried them all. Not one opened the door. Only now had she shown that the sentence is false.

![Figure 4. Against "one key in the box opens door 5" all 15 have to fail. After 14 failures there is still hope for the last one.](figs/04-en.svg)

So the opposite of *there is one that opens* is *for every one: it does not open*. The two kinds of sentence need different amounts of work:

| Sentence | To show that it is true | To show that it is false |
|---|---|---|
| All keys turn. | look at every key | one key that does not turn |
| There is a key that opens. | one key that opens | look at every key |

Compare the two lines: the two kinds of work have changed places. This is why somebody who finds a fault in a computer program sends in a single example. The makers had promised "it works for every input", and they cannot argue with one input for which it fails.

With an endless row, "look at every one" is again work for an arbitrary element, as on Tuesday. *There is a largest natural number.* To show that this is false, one must deal with every number that might claim to be it. Take any natural number $m$. Then $m+1$ is a natural number too, and it is larger. So $m$ is not the largest. Nothing was used about $m$, so no number at all is the largest.

## Only on Mondays

Kennax had an idea. On Mondays she is well rested. So she would write *All keys that I cut on a Monday turn.* Oliver held the sardine key under her nose. She looked at the small stamp on it, and it said *Thursday*. The key was bent, but it had nothing to do with the new sentence.

Written out, the new sentence says: *for every key, if it was cut on a Monday, then it turns.* The opposite is: *there is a key that was cut on a Monday **and** does not turn.* Three things have changed. "For every" has become "there is", "if" has become "and", and the end has got a "not". Only the condition, *cut on a Monday*, is as it was.

![Figure 5. Four kinds of keys. Only a key that was cut on a Monday and does not turn is a counterexample.](figs/05-en.svg)

With numbers it is the same. *Every prime number is odd.* Is $9$ against it? No, because $9$ is odd, and besides it is not a prime. Is $4$ against it? It is even, but it is not a prime, so nobody has said anything about it. The number $2$ is a prime **and** even, so it is the counterexample.

Oliver looked through the bag for the stamp *Monday* and found it on four keys. None of the $23$ turned, so these four did not either, and the new sentence was false before it was painted.

## The road so far

![Figure 6. The word "not" moves to the right. When it passes "for all", that becomes "there is". When it passes "there is", that becomes "for all".](figs/06-en.svg)

![Figure 7. What lies on what. Both rules for "not" stand on the meaning of "all" and "there is".](figs/07-en.svg)

Kennax had to climb the ladder a second time. She scraped off the gold, letter by letter, and thought for a long time about what she could stand by. Then she painted: *For each door in this street I have a key.* She came down, rather pleased, and went to put the kettle on. Alice read the new sign once, and then once more from the other side of the street. How many keys had she promised now?

## The mathematical secret

> **Not all.** $\lnot\,\forall x\,P(x)$ and $\exists x\,\lnot P(x)$ have the same truth value. For "all" fails exactly when $P(a)$ is false for at least one $a$ in the domain. Such an $a$ is a counterexample.
>
> **There is none.** $\lnot\,\exists x\,P(x)$ and $\forall x\,\lnot P(x)$ have the same truth value. For "there is" fails exactly when $P(a)$ is false for each $a$ in the domain.
>
> **The condition stays.** The opposite of $\forall x\,(B(x)\Rightarrow P(x))$ is $\exists x\,(B(x)\land\lnot P(x))$. The opposite of $\exists x\,(B(x)\land P(x))$ is $\forall x\,(B(x)\Rightarrow\lnot P(x))$.

The sign $\lnot$ is read "not". If it passes a quantifier, it turns it over, and it stops in front of the predicate. With numbers this looks as follows: the opposite of $\forall x\ (x^2>x)$ is $\exists x\ (x^2\le x)$, because "not larger" means "smaller or equal". The opposite of a sentence is also called its negation.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Counterexample | The key from the sardine tin | Show with one example that "all" is false |
| All and none are not opposites | The two hooks in the middle | Not accuse a whole class |
| Opposite of "all" | A path with one broken plank | Know what to look for |
| Opposite of "there is" | A box that must be emptied | Know that one failure is not enough |
| The condition stays | The stamp *Thursday* | Look for the counterexample in the right place |

## Think about it

1. Say the opposite of each sentence, without "not all" and "it is not true that": *Every cat in this street is grey.* *There is a door without a number.* *Every natural number $n$ has $n^2>0$.* Which of the third sentence and its opposite is true?
2. The domain is $\{1,2,3,4\}$. Somebody says: *there is an $x$ with $x^2=2x+1$*. How many numbers must you try to show that this is false? Do it.
3. *Every sheep in this field is white.* Somebody brings a black sheep from the field next door, and somebody else brings a white one from this field. What has each of them shown?

::: {.answers}
**Answers.** 1. *There is a cat in this street that is not grey. Every door has a number. There is a natural number $n$ with $n^2\le0$.* The last one is true, and its witness is $0$. So the third sentence is false. 2. All four. The left sides are $1,4,9,16$, and the right sides are $3,5,7,9$. In no pair are they equal. 3. The black sheep shows nothing, because it does not come from this field. The white one shows only that this one sheep is white. It is not enough for "every", and it is no counterexample either.
:::

## History notes

**The lock in the window.** In 1790 Joseph Bramah put a padlock in the window of his shop in London. A sign offered $200$ guineas to the artist "who can make an Instrument that will pick or Open this Lock". The claim behind it was one about all: nobody can do it. For sixty-one years nobody did. Then Alfred Charles Hobbs, a locksmith from America, came to the Great Exhibition in 1851. It took him $51$ hours, spread over $16$ days, and he had many small tools made for this one lock. He opened it, and he was paid the $200$ guineas.

*Source: W. B. Ashworth, "Joseph Bramah" and "Alfred Charles Hobbs", Linda Hall Library.*

**Somebody called Nobody.** In *Through the Looking-Glass* by Lewis Carroll the White King waits for his messengers. "I see nobody on the road," says Alice. The King is full of envy. He wishes that he had such eyes, "to be able to see Nobody! And at that distance too!" He hears a name where Alice has spoken about every person: for each one, she does not see him. "Nobody" is a sentence with "all" and "not", folded up into one word.

*Source: L. Carroll, "Through the Looking-Glass", Chapter VII, Wikisource.*
