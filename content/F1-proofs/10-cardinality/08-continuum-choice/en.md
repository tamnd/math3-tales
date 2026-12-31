---
title: The Question the Hotel Cannot Answer
form: 2
quote: "Lost property: one glove, one umbrella, one question. The question has been here longest."
by: "List on the door of the cupboard behind the desk"
---

In the evening the porter unlocked the cupboard with the things that guests had forgotten, and on the top shelf, between a single glove and an umbrella, lay a question.

It stood on a small card. *Is there a collection that is larger in size than the rooms and smaller than the drums?* A guest had left it behind many years ago. The porter had never thrown it away, because nobody throws away a question that may still be called for.

Alice wanted to look at it calmly, and for this the sizes had to be put in order. The empty shelves of the cupboard were just right, and she wrote a label for each.

| Shelf | What stands there | Example |
|---|---|---|
| at the bottom | the finite sizes 0, 1, 2, 3, ... | twelve umbrellas |
| above them | the size of the rooms | all whole numbers, all fractions |
| higher | the size of the drums | all numbers of the line |
| still higher | clubs of drums, leagues of these clubs, ... | see Tale 10.6 |

Is there something between the finite sizes and the rooms? No. Take any collection that is not finite. Pick one member and give it room 0. Pick another one and give it room 1, then another one for room 2, and so on. The collection never runs out, or else it would be finite. So each room gets a member, and the rooms fit into the collection. The size of the rooms is the smallest endless size.

![Figure 1. The shelves in the cupboard. Between the finite sizes and the rooms there is nothing. On the shelf between the rooms and the drums stands only a question mark.](figs/01-en.svg)

Professor Abel had listened with closed eyes, and he had an objection. We are to pick one member, then another one, and so on without end. But which rule tells us which one to pick?

## Shoes and socks

At this hour the shoes stood in the corridor to be cleaned, one pair at each door, and beside each pair lay a pair of socks for the laundry. Take one shoe from each pair! That is simple, said Oliver: always the left one. The rule is four words long, and it reaches all doors at once, even in a corridor without an end.

Now take one sock from each pair. The two socks of a pair are alike, and none of them is the left one. At the first door one can simply pick one, and at the second door also. For a thousand doors that is a long evening, but it comes to an end. For all doors of an endless corridor there would have to be a choice at each door *at once*, and nobody can say a rule for it.

![Figure 2. For the shoes there is one rule for all doors. For the socks one would need endlessly many decisions.](figs/02-en.svg)

Mathematics has a rule that helps here. It says: if you have a family of collections, and none of them is empty, then there is a choice of one member from each. It does not say how to find it. This is the **axiom of choice**. An axiom is a basic rule, one that is not proved and from which one proves the rest. In Tale 10.4 we needed it to choose a guest list for each of endlessly many houses.

It also answers the professor. We use it once, for all parts of our collection that are not empty. Then each such part has one chosen member. Room 0 gets the member that was chosen for the whole collection. Room 1 gets the one that was chosen for what is left, and so on. Now there is a rule at each step.

::: {.verse}
**Shoes and Socks**

| For the shoes by the doors there's a rule you can write:
| Take the left of each pair and leave standing the right.
| It is good for one door, it is good for them all,
| For a corridor, too, with no end to the hall.
|
| But a sock has no side and a sock has no name,
| And the two of a pair look exactly the same.
| You can choose at one door, you can choose at a score,
| But who chooses at all, when there's always one more?
:::

With this rule any two sizes can be compared, so that all sizes fit on one ladder of shelves. This we take on trust. The usual mathematics accepts the rule, and this book does it too.

## The gap

Now back to the card. The porter had tried it himself, on quiet nights, with one collection of numbers after the other.

| Collection of numbers | Its size | Why |
|---|---|---|
| the even numbers, all fractions | the rooms | Tales 10.1 and 10.3 |
| all numbers that have a name in our language | the rooms | Tale 10.5 |
| all numbers from 0 to 1 | the drums | Tale 10.7 |
| all decimals between 0 and 1 with only 4 and 5 as digits | the drums | read 4 as a rest and 5 as a strike |

![Figure 3. All attempts of the porter. Each collection falls to one of the two sides, and the middle stays empty.](figs/03-en.svg)

Each time the collection fell to the left or to the right, and never into the middle. The claim that there is nothing in the middle has a name. It is the **continuum hypothesis**. "Continuum" is an old word for the line, and a hypothesis is a claim that somebody makes before there is a proof.

Oliver was full of confidence. Either there is something in between, and somebody will find it one day. Or there is nothing, and then somebody will prove it. One only has to stay up long enough!

That sounds very reasonable. But look at the last step. If a thing is so, must there be a proof of it? A proof starts from rules. Perhaps the rules say too little.

## Two worlds with the same rules

The professor asked for three more minutes and wrote the rules of a tiny game on the back of the laundry list.

1. There is at least one guest.
2. Each guest greets at least one guest.
3. Whoever is greeted by a guest greets this guest back.

Do these rules tell us that somebody is greeted? Yes. There is a guest by rule 1, and this guest greets somebody by rule 2. That is a proof, and it is good for each hotel in which the rules hold.

Do they tell us whether some guest greets himself? The professor drew two hotels. In hotel A there is only one guest. In the morning he greets himself in the mirror, very politely, and he greets back. In hotel B there are two guests, who greet each other. In both hotels all three rules hold.

| Statement | Hotel A | Hotel B | What we know |
|---|---|---|---|
| Somebody is greeted | true | true | it follows from rules 1 and 2 |
| Somebody greets himself | true | false | it cannot be proved, and it cannot be refuted |

![Figure 4. Two hotels with the same three rules. An arrow means that somebody greets. In hotel A the question has the answer yes, and in hotel B it has the answer no.](figs/04-en.svg)

Why can it not be proved? A proof from the three rules would hold in each hotel with these rules, so also in hotel B. But there it is false. And a proof of the opposite would hold in hotel A, and there *that* is false. So no proof exists, neither for yes nor for no. We *know* this, and we know it from two pictures. One says that the question is **independent** of the rules.

In each single hotel the question has a clear answer. It is only that the rules do not say in which hotel we live. If one adds a fourth rule, "Nobody greets himself", then the question is settled. But then one plays a different game.

## What has been proved

And the card? For collections there are usual rules too, about ten of them, and nearly all of mathematics can be proved from them. The axiom of choice is one of them.

Each hotel of the professor was a small world: some guests, and a list that says who greets whom. In such a world one can check each rule. A world of collections has some things that are called collections, and it says which of them is a member of which. Here too one can check each rule. In 1938 Kurt Gödel described a world of collections in which all these rules hold and in which nothing lies between the rooms and the drums. In 1963 Paul Cohen found a way to build a world in which all these rules hold too, and in which there *is* something in between.

Such a world cannot be drawn on a laundry list. We take the two results on trust, and volume F3 comes back to them. One condition belongs to them: the usual rules must not contradict each other. From rules that contradict each other everything can be proved, yes and no at once. Nobody has ever met such a contradiction.

| Claim | Can the rules refute it? | Can the rules prove it? |
|---|---|---|
| The continuum hypothesis, from the usual rules | no (Gödel) | no (Cohen) |
| The axiom of choice, from the other usual rules | no (Gödel) | no (Cohen) |

![Figure 5. The rules of collections stand in the middle. In one world the gap is empty, in another it is not, and the rules hold in both.](figs/05-en.svg)

So Oliver can go to bed. Whoever brings a proof from the usual rules, for yes or for no, has made a mistake somewhere, or has found a contradiction in the rules. This is a theorem about the rules.

Is the story of the card over, then? Some people say that nothing more is to be asked. Others look for a new rule that is so convincing that all would accept it, and that settles the question. Up to now they have not agreed on one.

## The road so far

![Figure 6. What rests on what. Two worlds with the same rules show that the rules do not settle a question. For choice and for the gap there are such worlds.](figs/06-en.svg)

The porter took a stamp and pressed it on the card with care: *If the rules of the house do not contradict each other, they cannot answer this. Proved.* Then he put it back between the glove and the umbrella.

::: {.verse}
**The Card in the Cupboard**

| One world has a something that stands in the gap,
| And the other has nothing, not even a scrap.
| In the one and the other each rule is obeyed,
| So the rules give no answer, however they're weighed.
|
| It is not that we'd find it if only we'd stay,
| And it is not a question of taste or of play.
| There is proof that the rules by themselves can't decide,
| For they hold in two worlds that stand here side by side.
:::

Tomorrow the three travellers had to leave, and Alice wanted to take something with her: the reason that no list holds all drums. The porter scratched his ear. At the station, he said, there is a small window, and behind it sits a clerk who checks what guests take along. The form has half a page. How do you get an endless list onto half a page?

## The mathematical secret

> **The first endless size.** For each collection $A$ that is not finite we have $\mathbb N\preceq A$. The size of $\mathbb N$ is written $\aleph_0$, read "aleph zero".
>
> **Axiom of choice.** For each family of nonempty collections there is a function that picks one member from each of them.
>
> **Continuum hypothesis.** There is no collection $S$ with
> $$\mathbb N\prec S\prec\mathbb R.$$
>
> **What is known.** Suppose that the usual axioms do not contradict each other. Then the continuum hypothesis cannot be refuted from them (Gödel, 1938) and cannot be proved from them (Cohen, 1963). The same is true for the axiom of choice and the other axioms.

The usual axioms are called ZFC, after Ernst Zermelo and Abraham Fraenkel, and C stands for choice. The sign $\aleph$ is the first letter of the Hebrew alphabet. The formula $\mathbb N\prec S\prec\mathbb R$ says that $S$ is larger in size than the whole numbers and smaller in size than the collection of all numbers of the line.

A claim is **independent** of some axioms if they can neither prove nor refute it. To show this one gives two worlds. In both of them the axioms hold, and in one the claim is true, in the other it is false.

Cantor's theorem and the theorem with the two keyholes do not need the axiom of choice. In both proofs a rule says at each step what to take.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The smallest endless size | Pick a member for each room | To know where the endless shelves begin |
| Axiom of choice | Socks at endlessly many doors | To choose where no rule can be said |
| Continuum hypothesis | The empty shelf between rooms and drums | To name the claim that nothing is there |
| Independent | Two hotels with the same rules | To prove that there is no proof |
| The condition | Rules that contradict each other prove all | To say the theorem correctly |

## Think about it

1. In the game with the three rules there is exactly one guest. Can one now prove that somebody greets himself?
2. Take away rule 2. Can one still prove that somebody is greeted?
3. An endless cupboard has a drawer for each room. In each drawer lies at least one key, and the keys in a drawer have different numbers from 0, 1, 2, ... Does one need the axiom of choice to take one key from each drawer?
4. Somebody says: "The continuum hypothesis is neither true nor false, so each may believe what he likes." What has really been proved?
5. What would one have to do in order to show that a claim does *not* follow from some rules?

::: {.answers}
**Answers.** 1. Yes. By rule 2 the guest greets somebody, and nobody else is there. The new information has settled the question. 2. No. A hotel with one guest who greets nobody obeys the rules 1 and 3. 3. No. There is a rule: in each drawer, take the key with the smallest number. 4. That the usual rules can neither prove nor refute it, if they do not contradict each other. That is a statement about the rules, and it does not tell anybody what to believe. 5. Describe a world in which all the rules hold and the claim is false.
:::

## History notes

**First on the list.** Georg Cantor believed that nothing lies between the two sizes, and tried in vain to prove it. In 1900 David Hilbert put the question first on his list of open problems. Kurt Gödel published the first half of the answer in 1938, and the second half is by Paul Cohen, from 1963. Many other questions were soon shown to be independent too, and people still argue about what this means for the card in the cupboard.

*Source: Stanford Encyclopedia of Philosophy, "The Continuum Hypothesis".*

**A rule that made a storm.** In 1904 Ernst Zermelo stated the axiom of choice in order to prove that each collection can be put into an order in which each part that is not empty has a first member. Many mathematicians protested, because the rule promises a choice and does not say how it is made. In 1924 Stefan Banach and Alfred Tarski used it to prove that a solid ball can be cut into finitely many pieces from which one can put together two balls, each as large as the first. By then it had become clear that many well-known proofs had used the rule, as we did for the lowest endless shelf.

*Source: Stanford Encyclopedia of Philosophy, "The Axiom of Choice".*
