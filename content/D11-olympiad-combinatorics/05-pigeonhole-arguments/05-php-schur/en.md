---
title: Tags for Three Crates
form: 2
quote: "I asked for my two gloves. I was given a stuffed pike. It is a good pike, but it does not keep the hands warm."
by: "A lady, in the book of complaints of the cellar"
---

Whoever loses something in the Contest Arcade loses it into the cellar. The cellar is a low room between the floorboards and the sea, and there Jorlisk keeps what nobody has fetched. This evening a broom came down the ladder first, then a bunch of keys, and then Jorlisk herself, backwards, with seventeen things in her apron. Each thing had a tag with a number from $1$ to $17$, and for all of them together there were three crates.

On the wall stood a rule, painted there after the matter with the pike. Whoever misses two things calls two numbers down the ladder, and below somebody adds them up by mistake and sends up a third thing. This must not be possible inside one crate. So:

*No crate may hold two tags together with their sum. This is also true for a number that is taken twice.*

A crate with $3$, $5$ and $8$ is forbidden because of $3+5=8$. A crate with $4$ and $8$ is forbidden too, because of $4+4=8$.

![Figure 1. Seventeen tags, three crates and the rule on the wall. The two small crates below show what is forbidden.](figs/01-en.svg)

Oliver was to put the tags into the crates while Jorlisk swept. Try it before him. Write the numbers $1$ to $17$ on scraps of paper and lay them in three heaps. How many can you lay before one is left that fits nowhere?

## Two tags in the hand

Oliver took the tags in their order and put each into the first crate that would have it. The $1$ went into the first crate. The $2$ could not join it, because $1+1=2$, so it went into the second. The $3$ could go back to the first. The $4$ was barred from the first by $1+3$ and from the second by $2+2$, so it opened the third.

After a while he saw that the odd numbers all go into the first crate. Two odd numbers have an even sum, and no even number lies there. At the $7$ he was whistling. Then came the $8$.

| Crate | Tags | Why not 8 | Why not 16 |
|---|---|---|---|
| first | 1, 3, 5, 7, 9, 11, 13, 15, 17 | 1 + 7 | 1 + 15 |
| second | 2, 6, 10, 14 | 2 + 6 | 6 + 10 |
| third | 4, 12 | 4 + 4 | 4 + 12 |

Fifteen tags lay in the crates, and with two he stood there.

![Figure 2. Oliver's first evening. The tags 8 and 16 fit into no crate.](figs/02-en.svg)

Two tags left over prove nothing. He might have begun badly. He could put the $3$ elsewhere, or the $5$, and then everything that follows would change. Each of the $17$ tags has three crates to choose from. That makes $3^{17}=129{,}140{,}163$ ways. With one way in each second, day and night, one is busy for four years.

The next evening he moved tags about until the stove upstairs had gone out. Then he called that he had done it. All seventeen lay in the crates.

![Figure 3. Oliver's second evening. All seventeen tags lie in the crates, and he has checked them twice.](figs/03-en.svg)

"There is a mistake in it," said Jorlisk, and went on sweeping. She had not even looked at them. Can you find it?

## The fullest crate

Alice did not look for the mistake. She asked whether there has to be one, in any filling whatever.

If each crate held at most five tags, there would be at most fifteen in all. But there are seventeen. So the fullest crate holds at least six. So much the pigeonhole principle says. With Oliver's tags the first and the second crate both hold six, and Alice took the first: $2$, $7$, $8$, $11$, $12$, $17$.

What does one know about tags that share a crate? The rule speaks of sums, but it can be read from the other side. The tags $2$ and $7$ lie in the first crate. Then the $5$ cannot lie there, because $2+5=7$. So each **difference** of two tags from one crate is barred from this crate.

Alice took the smallest tag, the $2$, away from each of the other five.

| From the first crate | Difference | It cannot lie in the first crate, because | In Oliver's filling it lies |
|---|---|---|---|
| 7 − 2 | 5 | 2 + 5 = 7 | in the second |
| 8 − 2 | 6 | 2 + 6 = 8 | in the second |
| 11 − 2 | 9 | 2 + 9 = 11 | in the third |
| 12 − 2 | 10 | 2 + 10 = 12 | in the third |
| 17 − 2 | 15 | 2 + 15 = 17 | in the second |

The five differences are all different, and they are themselves numbers from $1$ to $17$. So each of them is a tag and lies somewhere, and only two crates are left for them.

![Figure 4. The fullest crate. From the smallest tag to each other tag leads a step, and the tags with the lengths of these steps must lie in the other two crates.](figs/04-en.svg)

Now there are five things and two boxes. It is the same problem as before, only smaller. Two crates with at most two each would hold four, so one of the two gets at least three. In ours it is the second crate, with $5$, $6$ and $15$.

## Once more, with two crates

Alice did the same again. She took the smallest of the three away from the other two: $6-5=1$ and $15-5=10$. Since $5$, $6$ and $15$ lie in the second crate, neither $1$ nor $10$ may lie there.

"Then into the first with them," said Oliver, who had the tags in his hand already. Alice sent him back, and not because of the sweeping. Look at where the $10$ comes from:

$$15-5=(17-2)-(7-2)=17-7.$$

Both differences were measured from the $2$, and the $2$ drops out. What remains is a difference of two tags of the first crate, and those are barred there. It is the same with the $1$, which is $6-5=(8-2)-(7-2)=8-7$. The second round therefore cannot send anything back to the first crate.

![Figure 5. The tag 10 comes from the second crate as 15 − 5. But it is also the distance from 7 to 17, and these two lie in the first crate.](figs/05-en.svg)

So $1$ and $10$ have only the third crate, and there they lie. One last time Alice took the smaller from the larger: $10-1=9$. Where may the $9$ lie?

Not in the third crate, because $1+9=10$. Not in the second, for $9=15-6$, and both of these lie in the second. Not in the first, for $9=17-8$, and both of these lie in the first. But $9$ is a tag like all others and has to lie somewhere. In Oliver's filling it lies in the third crate, next to the $1$ and the $10$. That was the mistake.

![Figure 6. The three rounds: six tags, then three, then two, then one. In each of the upper three rows the two coloured tags are 9 apart, so the 9 is barred from all three crates.](figs/06-en.svg)

With another filling the numbers are others, and perhaps the crates change their places. But at least six, then at least three, then two, then one: this always comes, and the last tag never has a crate. It can also happen that a tag is just the double of the smallest one. Then the difference is the smallest itself, and it is barred all the same. That is why the rule also names a number that is taken twice.

::: {.verse}
**The Nine Looks for a Room**

| The Nine knocked at the first. "My dear,
|     I've Eight and Seventeen in here."
| The second said, "No room for you.
|     I've Six, and I have Fifteen too."
|
| The third said, "One and Ten are mine."
|     So on the stairs sat down the Nine.
| "Three doors," it sighed, "and every door
|     Has done its sums. I need one more."
:::

## One crate more, one crate less

How many tags did Alice need? With one crate two tags are too many already: $1$ and $2$, because $1+1=2$. With two crates one of them must hold three, so that two differences remain for the other. For that $2\cdot2+1=5$ tags are enough. With three crates one of them must hold six, so that five differences remain for the other two.

But the five differences need not be $1$, $2$, $3$, $4$, $5$. Why are any five as good? Look at what the second and the third round used. The five numbers were different. Subtracting them from one another gave tags again. And each such result was also a difference of two tags in the closed crate, so nothing could go back there. All this holds for any five differences from one crate. So three crates need only one crate with $5+1=6$ tags, and $3\cdot5+1=16$ tags are enough. Jorlisk had seventeen, one more than this argument asks for. The next step is the same: four crates need one crate with $16+1=17$ tags, and $4\cdot16+1=65$ tags are enough.

| Crates | Enough by Alice's way | The last number that one can really reach |
|---|---|---|
| 1 | 2 | 1 |
| 2 | 5 | 4, in the crates {1, 4} and {2, 3} |
| 3 | 16 | 13 |
| 4 | 65 | 44 (on trust) |

The last column is another question, and the boxes do not answer it. With thirteen tags it can be done, as the picture shows. With fourteen it can no longer be done. For this we have no short reason here; one goes through all ways of filling and never gets past $13$. Between $13$ and $16$ there is a gap that Alice's way does not see.

![Figure 7. Thirteen tags without a mistake. Under each crate stands why the 14 does not fit in.](figs/07-en.svg)

When **the boxes leave behind a smaller problem of the same kind**, one may use them again. One only has to take care that nothing slips back into a box that is already closed.

## The road so far

![Figure 8. From Oliver's two tags to the tag without a crate.](figs/08-en.svg)

Oliver carried thirteen tags to their crates and came back with $14$, $15$, $16$ and $17$. Jorlisk pulled a fourth crate out from under the stairs. In this one they could all lie together, for even $14$ taken twice makes $28$. He asked why she had not said that there was a fourth. "You never asked for it," she said. "You asked whether it goes into three."

In the morning a carpenter was to come and hang a picture upstairs. There would be no crates there and no rule on the wall. What does one put into which box if there is only a board with a few nails?

## The mathematical secret

> **Three crates.** If one puts the numbers $1$ to $17$ into three crates, then one crate holds numbers $x$, $y$ and $x+y$. Here $x=y$ is allowed.
>
> **First round.** Some crate holds at least six numbers. The five differences from its smallest number do not lie in it, so they lie in the other two crates.
>
> **Second round.** One of these holds at least three of the differences. The two differences from the smallest of them do not lie there, and not in the first crate either, because $(a-s)-(b-s)=a-b$.
>
> **Third round.** So both lie in the last crate. Their difference lies in none of the three, and that cannot be.
>
> **In general.** For $k$ crates let $N_1=2$ and $N_k=k\cdot N_{k-1}+1$. Then $N_k$ tags are enough: $2$, $5$, $16$, $65$ and so on. For with so many tags one crate holds at least $N_{k-1}+1$. That gives $N_{k-1}$ differences for the other $k-1$ crates, and the rounds for $k-1$ crates work with any $N_{k-1}$ differences.

How to read the signs: $x$ and $y$ are numbers on tags. The letter $s$ is the smallest number in the fullest crate, and $a$ and $b$ are two others from it. The small $k$ in $N_k$ says for how many crates the number $N_k$ is meant.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum read as difference | 2 and 7 bar the 5 | Learn something from two tags in one crate |
| Subtract the smallest | Five steps from the 2 | Turn six tags into five new ones |
| Boxes used again | First three crates, then two, then one | Make the same problem smaller |
| The smallest drops out | 15 − 5 is also 17 − 7 | Nothing comes back into a closed crate |
| Enough is not exact | 16 by the argument, 14 by going through all ways | Do not claim more than the boxes say |

## Think about it

1. Why does one subtract the smallest tag and not the largest one or any other?
2. What if the rule forbade only sums of two different tags, so that $4$ and $8$ may lie in one crate? Where would Alice's argument get stuck?
3. What if one has only two crates and the tags $1$ to $5$? Follow Alice's rounds with any filling you like.

::: {.answers}
**Answers.** 1. The smallest is the only one that one can take away from all the others and always get a tag, that is, a number from $1$ on. With the largest one could also do it the other way round and subtract all others from it. That works too: $17-2$, $17-7$ and so on. With one from the middle two differences can have the same size, such as $7-2=5$ and $12-7=5$, and then there are fewer than five new tags. 2. If a tag is double the smallest one, the difference is the smallest itself, as with $2$ and $4$. Then no forbidden sum of two different tags arises, and the difference may lie in the same crate. So the first round can lose a difference. The second round can even lose two, one because of the second crate and one because of the first. Then seventeen tags are too few for the argument. In fact, with this weaker rule one can lay the tags $1$ to $17$ into three crates, and a program that goes through all ways gets as far as $23$. 3. For instance $1$, $4$, $5$ and $2$, $3$. The first crate has three, and the differences from $1$ are $3$ and $4$. The $4$ lies in the first crate, and there is the mistake at once: $1+4=5$. If both differences lie in the second crate, their difference fits nowhere.
:::

## History notes

**Six countries.** At the mathematical olympiad of 1978 the sixth problem was about a society with members from six countries. Its list has $1978$ names, numbered from $1$ to $1978$. One has to show that there is a member whose number is the sum of the numbers of two members from his own country, or twice the number of one of them. The countries are crates, and the six rounds go just like ours. By the rule in the secret box $1957$ names would have been enough for six countries. The problem probably has $1978$ names only because it was set in 1978.

*Source: [20th International Mathematical Olympiad, 1978](https://www.imo-official.org/assets/documents/problems/1978/1978_eng.pdf), problem 6.*

**Two petabytes for five crates.** Issai Schur published the theorem about the sums at the beginning of the twentieth century. It says that for each number of crates there is a last number that one can reach. These last numbers are called **Schur numbers**, and they are hard to find. For four crates it is $44$; a paper of 1965 has the computation. For five crates Marijn Heule found in 2017 that the last number is $160$. The computing time of all processors together was more than fourteen years, and the written proof fills over two petabytes. Alice's way gives $326$ for five crates, and it fits on a tag.

*Source: M. Heule, [Schur Number Five](https://arxiv.org/abs/1711.08076), 2017, where the older results are named too.*
