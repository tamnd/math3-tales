---
title: What Is on Your Ticket?
form: 2
quote: "No coat has ever been lost here. A few have gone home with somebody else."
by: "The notice over the cloakroom counter"
---

Jorlisk can say that two coats hang on one hook before she has looked, and among the guests of the pier this counts as a bad habit. She keeps the cloakroom of the Contest Arcade, a long room under the stairs with one counter, forty hooks and a smell of wet wool. On this evening she had taken in forty-one coats. A lady leaned over the counter and asked whether her coat had a hook to itself. Jorlisk was sewing on a button and did not turn round. She said that somewhere on the wall two coats were sharing. The lady asked where. Jorlisk said that she had no idea.

Alice and Oliver knew how it was done, because they had met the same thought in an earlier volume of these tales, in a house for pigeons. If no hook had more than one coat, the forty hooks would hold at most forty coats. There were forty-one. So some hook had at least two. This is the **pigeonhole principle**: more things than boxes, and two things share a box.

It is a good trick as long as the hooks are screwed to the wall, where everybody can count them. But most puzzles come without hooks. Somebody has to put them up first, and Jorlisk had a puzzle of that kind ready.

## Any seven tickets

On the counter stands a bowl with old cloakroom tickets. Each has a whole number on it, and no two numbers are the same. Jorlisk pushed the bowl over to Oliver and offered him a bet. He could take any seven tickets. Then two of the seven would have a sum or a difference that ends in $0$.

The rules are short. One takes two of the tickets and adds their numbers, or one takes the smaller number away from the larger. The result must be $10$, $20$, $30$ or another number with a $0$ at its end. One such pair is enough for Jorlisk. Oliver may look into the bowl as long as he likes and choose the seven that are worst for her. If she loses, he goes home in any coat he wants. If he loses, he carries the umbrella that nobody has fetched for eleven years, open, until the arcade closes.

![Figure 1. Oliver's seven tickets. Is there a pair whose sum or difference ends in 0?](figs/01-en.svg)

Leave him at the counter for a moment and try it yourself. Write down seven different whole numbers, as large and as unfriendly as you like, and try to win the coat. Then look at each pair.

## Ten hooks are too many

Oliver did not choose at random. If one adds or subtracts two numbers, he said, the last digit of the result depends only on the two last digits. The rest of each number, be it as long as a train, is whole tens, and adding or taking away tens never changes a last digit. So he thought of ten hooks with the labels $0$ to $9$, and each ticket went to the hook of its last digit. Two tickets on the same hook would be bad for him: $61$ and $21$ both end in $1$, and $61-21=40$.

So he took seven tickets with seven different last digits. Each had a hook to itself, and three hooks stayed empty.

![Figure 2. Oliver's ten hooks. Seven tickets hang alone, and the hooks 0, 2 and 9 are empty.](figs/02-en.svg)

He was already looking at a green coat with brass buttons when Jorlisk laid $73$ and $207$ side by side. Their sum is $280$.

He put the seven back, took seven others and lost again, and after the third time he held the umbrella. But three lost bets are no reason why Jorlisk must always win. There are always seven tickets that nobody has tried. And Oliver's hooks could not explain his bad luck. With ten hooks, only eleven tickets are sure to put two on one hook. Jorlisk had promised it for seven. Here the thought breaks: ten boxes for seven things promise nothing.

## Who waits for whom

Alice had not looked at the numbers at all. She had asked each ticket what it was waiting for.

The ticket $61$ waits for another number that ends in $1$, because then the difference ends in $0$. It also waits for a number that ends in $9$, because then the sum ends in $0$: $61+39=100$. And a ticket that ends in $9$? It waits for another $9$, or for a $1$. So the tickets with $1$ and the tickets with $9$ wait for exactly the same company. Why should they have two hooks?

Alice took a pencil and joined the digits that can share. They are the pairs with the sum $10$: $1$ with $9$, $2$ with $8$, $3$ with $7$ and $4$ with $6$. The digit $5$ would have to share with $5$, which is itself. The digit $0$ finds a good partner only in another $0$.

![Figure 3. The ten digits in a ring. A line joins two digits with the sum 10. The digits 0 and 5 stay alone.](figs/03-en.svg)

Ten digits, and now only six hooks. Each ticket still has its place, for each digit stands on exactly one hook. And whatever two tickets meet on one hook, they are a pair for Jorlisk:

| Hook | Two tickets with the same digit | Two tickets with different digits |
|---|---|---|
| 1 or 9 | 61 − 21 = 40 | 61 + 39 = 100 |
| 2 or 8 | 52 − 12 = 40 | 52 + 18 = 70 |
| 3 or 7 | 73 − 13 = 60 | 73 + 207 = 280 |
| 4 or 6 | 84 − 24 = 60 | 134 + 156 = 290 |
| 5 | 75 − 45 = 30 | cannot happen |
| 0 | 80 − 30 = 50 | cannot happen |

Seven tickets hang on six hooks. So one hook has at least two, and these two are a good pair. This does not look at any special ticket, so it holds for each seven that one can take out of the bowl, and for those that nobody has printed yet.

![Figure 4. The same seven tickets on Alice's six hooks. Two hooks are shared, and each of them gives a pair: 73 + 207 = 280 and 134 + 156 = 290.](figs/04-en.svg)

That is the work in most puzzles of this kind. One has to build the boxes first, and then there are three things to check. Each thing has a box. There are fewer boxes than things. And any two things in one box are a pair of the kind that one is looking for. Oliver's ten hooks passed the first and the third test and failed the second.

## What six hooks do not say

From then on Oliver walked up and down under the umbrella, and people made way for him, because indoors an open umbrella needs a good deal of room. He wanted to know at least which two tickets had beaten him, before he had put them on the counter. The hooks do not tell. They say that each seven has a pair. Which pair it is and how many there are, they leave open. In Figure 4 there are two.

::: {.verse}
**Forty-One**

| A coat once said, "I hang alone,
|     I have a hook that's all my own."
| But forty hooks were on the wall,
|     And forty-one came to the hall.
|
| "Which hook is shared?" the lady cried.
|     "I cannot tell," the keeper sighed.
| "There's one at least, and that is plain.
|     To find it, go and look again."
:::

The hooks also do not say that seven is the smallest number. For this one needs a second half: six tickets with which Jorlisk loses. Six tickets can hang alone, one on each hook. So Alice took one from each: $10$, $11$, $12$, $13$, $14$ and $15$.

![Figure 5. Alice's six tickets, once at the side and once at the top. Above the diagonal stand the sums, below it the differences. None of them ends in 0.](figs/05-en.svg)

Two of these tickets have a sum from $21$ to $29$ and a difference from $1$ to $5$. None of these numbers ends in $0$, so here Jorlisk would lose. With seven she always wins, with six she may lose. Only both halves together say that seven is exact.

With more tickets the same hooks say more. Two on each of the six hooks are twelve, so thirteen tickets put at least three on one hook.

## When the things are groups

Now Jorlisk put her needle away. She had a second bet. Take ten different tickets, each with two digits, for example

$$12,\ 23,\ 31,\ 38,\ 45,\ 57,\ 64,\ 71,\ 86,\ 99.$$

Then one can always find two groups of tickets that have no ticket in common and have the same sum. Here the group of $12$ and $45$ has the same sum as $57$ alone. But must it be so with any ten?

The boxes are not hard to guess this time: they are the sums. A sum is at least $10$. It is at most $90+91+\dots+99=945$. That makes $936$ boxes, and only ten tickets. The trick is to hang up something else. Each of the ten tickets can be in a group or not, so there are $2\cdot2\cdots2=2^{10}=1024$ choices. One of them is the group with nothing in it, which we leave out. So $1023$ groups look for a place in $936$ boxes, and two different groups have the same sum. If they have tickets in common, one takes these out of both, and the two sums stay equal. Neither group is then empty: an empty group has the sum $0$, so the other one would be empty too, and the two groups would have been the same from the start.

With nine tickets there are $2^9-1=511$ groups, and the sums go from $10$ to at most $855$. These are $846$ boxes, and nobody has to share. Then the principle is silent. There may still be two such groups.

So ten is the number that these boxes can prove. It is not the smallest one. That nine tickets are already enough needs a finer argument, which we do not give here. The history notes say where it can be found.

![Figure 6. Ten tickets have more groups than possible sums. Nine tickets have fewer.](figs/06-en.svg)

| Bet | Things | Boxes | More things than boxes? |
|---|---|---|---|
| Two coats on one hook | 41 coats | 40 hooks | Yes |
| Seven tickets, Oliver | 7 tickets | 10 digits | No, it says nothing |
| Seven tickets, Alice | 7 tickets | 6 hooks | Yes |
| Ten tickets, same sum | 1023 groups | 936 sums | Yes |
| Nine tickets, same sum | 511 groups | 846 sums | No, it says nothing |

There is a sign by which one recognises such a puzzle. It promises that *two of them must* have something in common, whatever one takes, and it does not say which two. Then look for boxes, at least one fewer than there are things.

## The road so far

![Figure 7. From the sign in the puzzle to the two things in one box.](figs/07-en.svg)

Jorlisk bit off the thread and sang the rule to the button, so that it would hold.

::: {.verse}
**Three Questions for a Hook**

| What are the things? A coat, a hat,
|     Or groups of tickets. Settle that.
| What are the hooks? They must be few,
|     And two that share must please you too.
|
| Then count. If there are things to spare,
|     Two of them share a hook somewhere.
| If there are none, then nothing's shown:
|     Six tickets each may hang alone.
:::

Oliver turned round to say something, and the umbrella turned with him. It swept the bowl off the counter into the bucket in which Jorlisk washes the floor. The tickets had to dry. There is a square of sixteen tiles in front of the stove, and Oliver laid the tickets $1$ to $16$ on it, one on each tile, just as they came out of the water. Jorlisk looked at them and shook her head: $2$ lay beside $15$, and she likes neighbours who get on with each other. Can one lay the sixteen numbers so that no two neighbours are far apart?

## The mathematical secret

> **Pigeonhole principle.** If $n$ things lie in $k$ boxes and $n>k$, then some box holds at least two things. In general the fullest box holds at least $\dfrac nk$ things.
>
> **Good boxes.** Each thing has a box. There are fewer boxes than things. Any two things in one box are a pair of the kind that one is looking for.
>
> **Seven tickets.** Among any seven whole numbers there are two whose sum or difference ends in $0$. The boxes are the last digits $\{1,9\}$, $\{2,8\}$, $\{3,7\}$, $\{4,6\}$, $\{0\}$, $\{5\}$. Six numbers are not enough.
>
> **What it does not say:** which box is shared, and how many are.

How to read the signs: $n$ is the number of things and $k$ the number of boxes. Curly brackets hold the digits that share a hook. The fraction $\frac nk$ is the mean number of things in a box. If all boxes had fewer, there would be fewer than $n$ things in all. For thirteen tickets and six hooks $\frac{13}6$ is a little more than $2$, and a number of tickets is whole, so the fullest hook has at least $3$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Pigeonhole principle | 41 coats on 40 hooks | Know that two share, without looking |
| Good boxes | The digits 1 and 9 on one hook | Put together all that fits together |
| Counting groups | 1023 groups and 936 sums | The things need not be the objects on the table |
| The other half | The tickets 10, 11, 12, 13, 14, 15 | Show that one thing fewer is not enough |
| A silent principle | Seven tickets on ten hooks | Fewer things than boxes prove nothing |

## Think about it

1. Why may the digits $0$ and $5$ not share a hook? Then there would be only five hooks.
2. What if Jorlisk allowed only differences and no sums? How many tickets would she need?
3. What if she allowed only sums and no differences? How many tickets would she need then?

::: {.answers}
**Answers.** 1. A number that ends in $0$ and a number that ends in $5$ have a sum and a difference that end in $5$. So two tickets on this hook need not be a good pair, and the third test fails. 2. Eleven. Now only equal last digits help, so Oliver's ten hooks are the right ones, and ten tickets with ten different last digits show that ten are not enough. 3. No number would be enough. If all tickets end in $1$, each sum of two ends in $2$, however many tickets there are.
:::

## History notes

**Ten numbers of two digits.** The bet with the ten tickets is the first problem of the International Mathematical Olympiad of 1972. It asks for a proof that from ten different numbers of two digits one can always choose two groups without a common member whose members have the same sum. The problem names the ten numbers and the two groups, and it does not name any boxes. Whoever wanted to solve it had to see that the things to count are the groups, as Jorlisk did when she put her needle away.

*Source: [Fourteenth International Olympiad, 1972](https://www.imo-official.org/assets/documents/problems/1972/1972_eng.pdf), problem 1.*

**Nine tickets, and eight.** How many tickets of two digits does the second bet need? Eight can be too few. The tickets $40$, $60$, $71$, $77$, $80$, $82$, $83$, $84$ form $255$ groups, and no two of these have the same sum. Nine are always enough. It is known that among nine whole numbers whose groups all have different sums the largest is at least $161$, and no ticket of two digits is that large. Paul Erdős asked how small the largest number can be, and John Conway and Richard Guy found good sets in the 1960s. The list of the smallest values begins $1, 2, 4, 7, 13, 24, 44, 84, 161$. The eight tickets above are the set of Conway and Guy for $84$.

*Source: [OEIS, sequence A276661](https://oeis.org/A276661).*

**Drawers before pigeons.** The principle has not always had its pigeons. It is attributed to Dirichlet and the year 1834, and the German name is Schubfachprinzip, the principle of the drawers. French and Portuguese have drawers too. In English the word pigeonhole occurs in a paper of Raphael Robinson, who gave it in a footnote beside the German word; his talk was in 1940 and the paper was printed in 1941. In all these names there is a piece of furniture that somebody has put up. In the puzzle with the seven tickets that is exactly the part that is missing.

*Source: MacTutor, University of St Andrews, [Earliest known uses of some of the words of mathematics, P](https://mathshistory.st-andrews.ac.uk/Miller/mathword/p/).*
