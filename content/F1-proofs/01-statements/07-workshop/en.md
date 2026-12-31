---
title: The Workshop in the Luggage Van
form: 2
quote: "Nothing is lost in this van. We only do not know where it is."
by: "Notice on the door of the luggage van"
---

The night train runs, and nobody wants to sleep. At the end of it is the luggage van. Between trunks and birdcages stands a bench with paper, pencils, a coin and a heap of old tickets. Vernaxa allows everyone to use it, for a night train is long and a truth table is short.

## The laboratory

### 1. Four tickets from the next station

At the next station stands a signpost with the words that you know: *If it rains, the left road is flooded.* Nobody has checked yet if it keeps its word there. The station has sent four tickets, one for each of four days. On one side of a ticket stands the weather of the day, rain or sun, and on the other side the road, flooded or dry. Here they lie, and of each ticket you see only one side.

::: {.play #four-tickets}
![](figs/01-en.svg)

**Which tickets must you turn over to find out if the sign has kept its word on all four days?** Take no ticket too many. Say your guess aloud, choose the tickets, and turn them over after that.

On paper it goes like this. Cut four cards. Write RAIN on one, SUN on one, FLOODED on one and DRY on one. Let a friend write the backs, and let the friend cheat as much as the rules allow. Then say which cards you must see from behind.
:::

The answer stands at the end of the laboratory, after the third experiment.

### 2. A truth table from a strip of paper

Take a long strip of paper and fold it in the middle. Unfold it: 2 fields. Fold it twice: 4 fields. Fold it three times: 8 fields. Each fold doubles the fields, as each new letter doubles the rows of a truth table, because each old row is now needed twice, once with T and once with F.

Now write a row of the third chain of 1.5 into each field, that is T or F for each of $t$, $p$ and $q$. Here $t$ is "the train leaves from platform 2", $p$ is "the points are stuck" and $q$ is "the lamp burns". Then read the three premises one after the other, and cross out each field in which the premise is false.

| What is given | It crosses out | Fields that are left |
|---|---|---:|
| $t\lor p$ | the 2 fields with $t$ and $p$ both F | 6 |
| $p\Rightarrow q$ | 2 fields more, those with $p$ T and $q$ F | 4 |
| $\lnot q$ | 3 fields more, all that are left with $q$ T | 1 |

![Figure 1. The strip with its eight fields. The number under a crossed field says which premise has crossed it out.](figs/02-en.svg)

One field is left, and in it $t$ is T. A valid argument is nothing but this: the premises cross out fields, and in each field that is left the conclusion is true. Take away the last premise, and four fields are left. In one of them $t$ is F, so the end no longer follows.

### 3. A card that speaks about itself

Write a sentence on the front of a card and another one on the back. Lay a coin on each side, heads for true and tails for false. Now try all four ways to lay the coins, and count the ways in which no side contradicts its coin.

| The front says | The back says | Ways that fit |
|---|---|---:|
| "The back is true." | "The front is true." | 2 |
| "The back is false." | "The front is false." | 2 |
| "The back is true." | "The front is false." | 0 |
| "$2+2=4$." | "The front is true." | 1 |

The third card is the one that the oak box could not place, in the questions of 1.1. It has no way at all. The first card does not contradict itself, but that does not help. Both sides can be true, both can be false, and nothing in the world decides which. The second card has the same trouble: one side must be true and the other false, and nothing says which one. The last card has exactly one way. Its front speaks about numbers and has a value before anybody looks at the back, and then the back gets its value from the front.

Now back to the four tickets of the first experiment. Most people take "rain" at once, and many take "flooded" with it.

| The ticket shows | On the back can stand | Can the back break the sign? | Turn it over? |
|---|---|---|:---:|
| Rain | flooded or dry | yes, with "dry" | **yes** |
| Sun | flooded or dry | no, on a day without rain the sign has promised nothing | no |
| Flooded | rain or sun | no, with a flood the promise is kept or was not made | no |
| Dry | rain or sun | yes, with "rain" | **yes** |

A sign with "if" is broken by one sort of day only, by rain and a dry road. So one needs the tickets on which such a day can hide: "rain" and "dry". To turn "dry" means to use the contrapositive. If the sign is right, a dry road means no rain, and that must be checked too. Suppose, for example, that the four backs say this: behind "rain" stands "flooded", behind "sun" stands "dry", behind "flooded" stands "sun" and behind "dry" stands "rain". Then the sign was false on the last day, and whoever turned only "rain" and "flooded" has not noticed it.

## Puzzles

The first four are for the evening, the others for the hours after midnight. In puzzles 5 and 6 people speak about their own truth, and in 1.1 a rule did not allow that. Here we treat what they say like the cards. We do not take it as a statement with a value, we look for a case that fits. There need not be one: neither a knight nor a knave can say "I am a knave."

1. Which of these are statements, and what is the value? (a) $2^{10}>1000$. (b) "Is 91 a prime number?" (c) "91 is a prime number." (d) "Add 5 to both sides."
2. Write the opposite, without a "not" in front of a bracket. (a) "12 is divisible by 3 and by 5." (b) "If the stove is hot, the soup is ready." Is the opposite in (a) true?
3. Four of these five sentences say the same. Which one does not? (a) "If the train is late, I take the bus." (b) "I take the bus only if the train is late." (c) "The train is late only if I take the bus." (d) "If I do not take the bus, the train is not late." (e) "I take the bus, or the train is not late."
4. Valid or not? (a) "If the cat sleeps, the mice dance. The mice do not dance. So the cat does not sleep." (b) "If the lamp burns, somebody is at home. The lamp does not burn. So nobody is at home." (c) "The key is in the coat or in the bag. It is in the coat. So it is not in the bag." Use only what is said.
5. In the dining car sit knights and knaves. All that a knight says is true, and all that a knave says is false. Mr A says of himself and Miss B, "At least one of us two is a knave." What are the two?
6. Mr C, who is a knight or a knave, says, "If I am a knight, the key lies under the mat." Where is the key?
7. Do $p\Rightarrow(q\Rightarrow r)$ and $(p\land q)\Rightarrow r$ say the same? Give a proof with the laws of 1.4. And what about $(p\Rightarrow q)\Rightarrow r$?
8. How many different columns can a truth table with two letters have? Show that each of them can be built from $p$ and $q$ with "not" and "and" alone.

::: {.answers}
**Answers.**

1. (a) is a statement with the value T, for $2^{10}=1024$. (c) is a statement with the value F, for $91=7\cdot13$. A question and an order are not statements.
2. (a) 12 is not divisible by 3, or it is not divisible by 5. This is true, because 12 is not divisible by 5. (b) The stove is hot, and the soup is not ready.
3. (b). With $p$ for "the train is late" and $q$ for "I take the bus", the others all say $p\Rightarrow q$: (c) with "only if", (d) as the contrapositive and (e) as $\lnot p\lor q$. But (b) says $q\Rightarrow p$, and that is the converse.
4. (a) is valid, it is modus tollens. (b) is not valid, it denies the hypothesis: somebody can sit at home in the dark. (c) is not valid. The "or" allows both, and that a key cannot be in two places is a premise that nobody has written down. With it, the argument is valid.
5. A is a knight and B is a knave. If A were a knave, at least one of the two would be a knave, and a knave would have said something true. That cannot be. So A is a knight, his sentence is true, and the knave must be B.
6. Under the mat. If C were a knave, "I am a knight" would be false. Then his "if" would be true, and a knave does not say true things. So C is a knight, his "if" is true, and its first part is true too. By modus ponens the key lies under the mat. All this rests on the premise that C is a knight or a knave. Any other man can say the same sentence, and we learn nothing about the key.
7. Yes. Without arrows, the first formula is $\lnot p\lor(\lnot q\lor r)$. An "or" can be grouped in the other way: $(\lnot p\lor\lnot q)\lor r$. By De Morgan, $(\lnot p\lor\lnot q)\equiv\lnot(p\land q)$. That gives $\lnot(p\land q)\lor r$, and with an arrow again it is $(p\land q)\Rightarrow r$. The last formula says something else: with all three letters F it is F, and the other two are T.
8. There are 4 rows, and each can have T or F, so there are $2\cdot2\cdot2\cdot2=16$ columns. A column with a single T is an "and": the row T, F belongs to $p\land\lnot q$, and so on. A column with several T joins such parts with "or". For example, the column F, T, T, F has its T in the rows T, F and F, T, so it belongs to $(p\land\lnot q)\lor(\lnot p\land q)$. The column with no T is $p\land\lnot p$. And "or" is no new tool, because $(A\lor B)\equiv\lnot(\lnot A\land\lnot B)$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Which sentences can one reason with? | Statements: true or false, and not both | A question, an order, a hole, a word without a sharp meaning |
| What do "not", "and" and "or" do? | They look only at the values of their parts | "Or" allows both. "Not both" is not "neither" |
| When is an "if" false? | Only with $p$ true and $q$ false | It says nothing about the case in which $p$ is false |
| When do two sentences say the same? | When their columns agree in each row | The contrapositive says the same, the converse does not |
| When does a chain hold? | When no row makes all premises true and the conclusion false | Smoke does not prove platform 1 |
| When is the end true? | When the chain is valid and the premises are true | Somebody must go to the lamp and press the button |
| Who can check a proof? | A person who sees the reason, and a program that skips nothing | The program checks the claim that was typed |

::: {.verse}
**What the Toll House Said**

| A sentence that is true may pass,
|     And one that's false may, too.
| But "Is it late?" and "Mind the grass!"
|     Are neither false nor true.
|
| An "if" is broken by one day:
|     It rained, the road was dry.
| Turned round with two nots, it will say
|     The same, and you know why.
|
| To test a chain, take all the rows
|     In which the signs are right.
| And if the end is true in those,
|     The chain holds day and night.
:::

## The next door

![Figure 2. The corridor of the train. Alice has tried three doors, and the corridor goes on round the bend.](figs/03-en.svg)

Alice could not sleep and went for a walk along the corridor. Vernaxa had called out that every door was locked. Alice pressed the first handle, and the door was locked. She pressed the second and the third, and both were locked. Behind the third door the corridor went round a bend, and nobody had told her how long the train was.

She thought of the clerk, who had one letter for one sentence. *This door is locked* is a good sentence as soon as one points at a door, and then it is true or false. But Vernaxa had not pointed at a door. In one breath she had said something about all of them, also about those behind the bend. Three locked doors were three examples, and Alice knew since the morning what examples are worth.

A sentence about one door is true or false. What about a sentence about all doors at once? And if it is false, what must one bring to the guard to show it: a whole list, or just one open door?
