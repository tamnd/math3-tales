---
title: The Traveller Who Asked a Coin
form: 2
quote: "He says that I owe him tails. I do not remember borrowing any."
by: "Oliver's penny, after four heads"
---

There are three squares in the city, and each of them believes that it is the middle. Clock Square has the tower. Fountain Square has a marble fountain. Book Square has a row of bookstalls and is proud of having read everything. The city never sleeps, so somebody is always walking from one of them to another, and the lamps burn all night in case he should lose his way.

Very often that somebody was Arthur. He was a polite man with a long coat, and he had given up making decisions many years ago, because they tired him. A silver coin did it for him. Each time the tower struck the hour, Arthur tossed the coin. If it was heads, he stayed where he was for another hour. If it was tails, he went on to the next square: from Clock Square to Fountain Square, from Fountain Square to Book Square, and from Book Square back to Clock Square.

One morning at eight o'clock Arthur finished his tea in the café in Clock Square, tossed his coin, and forgot his hat. Oliver found it on the chair and ran out, but there was nobody to be seen.

"Where will he be at noon?" asked Oliver.

"Even he does not know that," said the waiter. "He will have to ask the coin."

So nobody could say where to take the hat. But does that mean that nobody can say anything?

## The tree that left the café

Oliver decided to write down everything that could happen. He drew eight o'clock as a dot. From the dot he drew two branches, one for heads and one for tails. From each of those he drew two more.

![Figure 1. The three squares. At each hour half of the chance stays and half goes on.](figs/01-en.svg)

After five hours the tree had $32$ tips, and the table was full. After ten hours it had $2^{10}=1024$ tips, and it had crossed the floor and gone out under the door. After twenty hours it would have had more than a million, and a lady in the street had already tied her dog to it.

![Figure 2. Oliver's tree. Each hour doubles the number of tips. The colour says in which square a tip ends.](figs/02-en.svg)

The tree was correct. It was also useless, because it kept things that nobody wanted. Many of its tips ended in the same square, and to someone who is holding a hat only the square matters.

## Thirty-two lumps of sugar

Alice pushed the tree aside and took the sugar bowl. She drew three circles on the tablecloth, one for each square, and put $32$ lumps into the circle of Clock Square. The lumps were not Arthur. They were his chance of being there, cut into $32$ equal pieces. At eight o'clock he was certainly in Clock Square, so they all lay there.

Then she let an hour go by. Half of each heap stayed, and half moved on to the next circle. She did this five times, always with all three heaps at once.

| Hours after eight | Clock Square | Fountain Square | Book Square |
|---|---:|---:|---:|
| 0 | 32 | 0 | 0 |
| 1 | 16 | 16 | 0 |
| 2 | 8 | 16 | 8 |
| 3 | 8 | 12 | 12 |
| 4 | 10 | 10 | 12 |
| 5 | 11 | 10 | 11 |

![Figure 3. The sugar after 0, 1, 2 and 5 hours. The lumps move, but there are always 32 of them.](figs/03-en.svg)

There Alice had to stop, because for the sixth hour she would have needed a knife. But Oliver's question had an answer. Noon is four hours after eight, so at noon Arthur would be in Book Square with a chance of $\tfrac{12}{32}$, and in each of the other two with a chance of $\tfrac{10}{32}$. So Book Square was the best guess.

Three numbers that are never negative and that add up to $1$ are called a **probability vector**. A vector is here a list of numbers in a fixed order, and we write it as a column. At eight o'clock, at nine and at ten the vectors were

$$\mathbf x_0=\begin{pmatrix}1\\0\\0\end{pmatrix},\qquad \mathbf x_1=\begin{pmatrix}1/2\\1/2\\0\end{pmatrix},\qquad \mathbf x_2=\begin{pmatrix}1/4\\1/2\\1/4\end{pmatrix}.$$

## The whole coin in one table

The rule never changed, so Alice wrote it down once. She made a table of numbers, a matrix, and called it $P$. Each column belongs to the square where Arthur is now, and says where the chance in that square goes in the next hour.

![Figure 4. The matrix P. Read down the first column: from Clock Square, one half stays and one half goes to Fountain Square.](figs/04-en.svg)

Each column adds up to $1$, because Arthur must be somewhere in the next hour. That is why no sugar was ever lost. A matrix with no negative numbers and with columns that add up to $1$ is called a **stochastic matrix**. It promises that nothing is lost and nothing is made.

To multiply $P$ by a vector is just what Alice did with the sugar: each heap is divided as its column says, and the parts that arrive in one circle are added. So one hour is one multiplication, and $k$ hours are $k$ of them:

$$\mathbf x_{k+1}=P\,\mathbf x_k,\qquad\text{and therefore}\qquad \mathbf x_k=P^k\mathbf x_0.$$

## A coin keeps no diary

Oliver tossed a penny to see how it was done, and four times it was heads. The next toss must surely be tails, he said, because the penny owed him one.

The professor asked him where the penny kept its notes. Oliver turned it over twice. There was a king on one side and a ship on the other, and no room for a diary.

The coin does not know what it did before, so the chance of the next step depends only on the square where Arthur is now. This is the **Markov property**, and a walk that has it is called a **Markov chain**. It is the reason why Alice could melt all the roads that led to one square into a single heap.

Not every walk is like this. Think of a shy man who never goes back to the square that he has just left. If you see him in Fountain Square, you cannot say what he will do until you know where he was an hour ago. For him three heaps are not enough. But one can make the heaps finer, one for each pair of squares, such as "from Clock Square, now in Fountain Square". Then each heap knows enough, and he is a Markov chain too.

## The man walks and the chances rest

After five hours the heaps were $11$, $10$ and $11$, and they seemed to be tired of moving. Alice tried three equal heaps, with a chance of $\tfrac13$ in each square, and let an hour go by. Nothing changed at all.

![Figure 5. The steady state. Each square keeps one sixth, sends out one sixth and gets one sixth.](figs/05-en.svg)

Yet everything had moved. Out of each heap went a half of $\tfrac13$, which is $\tfrac16$, and into each heap came $\tfrac16$ from the square before it. What goes out is equal to what comes in. A probability vector $\mathbf q$ that has this balance is called a **steady state**:

$$P\,\mathbf q=\mathbf q.$$

Readers of the last chapter will know this equation. The machine $P$ does not turn the arrow $\mathbf q$ and does not stretch it, so $\mathbf q$ is an eigenvector, and its eigenvalue is $1$.

It is easy to believe that Arthur himself comes to rest. He does not. At three in the morning he is still tossing his coin. Only our knowledge of him has stopped changing. If you find this strange, think of $900$ Arthurs with $900$ coins. In the steady state about $300$ of them stand in each square, at each hour, although they are never the same $300$.

::: {.verse}
**The Hat**

| A hat sat waiting on a chair
|     With nobody inside.
| Its owner was no longer there.
|     "Where is he?" someone cried.
|
| "He tossed at eight, he tossed at nine,
|     He tossed again at ten.
| If heads, he said the square was fine,
|     If tails, he walked again."
|
| "Then tell me where he is at three!"
|     The waiter shook his head.
| "One third of him is here for tea,
|     Two thirds are not," he said.
:::

The waiter had misunderstood the sugar. The chance comes in thirds, but Arthur always comes whole.

## Two coins from the joke shop

Does every chain settle down in this way? Oliver had a coin with two tails, which he had bought for reasons of his own, and another with two heads. Suppose that Arthur had one of these.

With two tails, Arthur goes on at each hour. At eight he is in Clock Square, at nine in Fountain Square, at ten in Book Square, at eleven in Clock Square again. All the sugar goes round in one lump and never spreads. With two heads, he stays for ever in the place where he started. The sugar never moves.

![Figure 6. The chance of Clock Square, hour by hour, with three different coins. Only the true coin comes to rest at one third.](figs/06-en.svg)

| Coin | Does $(\tfrac13,\tfrac13,\tfrac13)$ stay as it is? | Does every start go to it? | What is wrong |
|---|---|---|---|
| True coin | Yes | Yes | Nothing |
| Two tails | Yes | No | The chance goes round and never mixes |
| Two heads | Yes, and so does every other vector | No | The start is never forgotten |

So a chain can have a steady state and never arrive there. What did the true coin do that the false coins could not? Take two hours together. With a chance of $\tfrac14$ Arthur tosses two heads and stays, with a chance of $\tfrac14$ he tosses two tails and goes two squares on, and with a chance of $\tfrac12$ he goes one square on. This is the matrix $P^2$, which is $P$ done twice:

$$P^2=\begin{pmatrix}1/4&1/4&1/2\\1/2&1/4&1/4\\1/4&1/2&1/4\end{pmatrix}.$$

$P$ still had zeros, but $P^2$ has none. Each column, which means each start, gives at least $\tfrac14$ to every square. So three quarters of the chance lie in the same way wherever Arthur began. Only one last quarter, which makes a $\tfrac12$ out of a $\tfrac14$, lies in a different square for each start, and so it still remembers. Two hours later only a quarter of that quarter remembers. After twenty hours the start counts for one part in $4^{10}$, which is less than one part in a million.

The argument needs no coin, only a little chance in every place after some number of steps. **If some power of $P$ has only positive numbers, there is exactly one steady state, and every start goes to it.** Such a chain is called **regular**. The powers of the two false coins always keep some zeros.

![Figure 7. Three starts and one end. After six hours it is hard to see where Arthur began.](figs/07-en.svg)

## Where to wait on Sunday

With the true coin, then, all squares are equally good in the long run. On Saturday Oliver waited with the hat in Clock Square for as long as the cakes lasted, which was an hour. The next day there was a book market, and Arthur likes books. On Sundays, when he is in Book Square, he tosses twice and goes on only if both are tails. So he leaves with a chance of $\tfrac14$ and stays with a chance of $\tfrac34$. The third column of $P$ is now different, but after two hours there is again some chance in every square, so the chain is regular.

To find the new steady state, nobody has to wait. In it each square gets as much as it gives, and here the squares stand in a ring, so the three streams between them are equal. From Clock Square one half goes on, from Fountain Square one half, from Book Square only one quarter. A stream of the same size needs a heap in Book Square that is twice as large. The heaps are as $1:1:2$, and since they add up to $1$:

$$\mathbf q=\begin{pmatrix}1/4\\1/4\\1/2\end{pmatrix}.$$

![Figure 8. Sunday. The three streams are equal, so the slow square has the largest heap.](figs/08-en.svg)

After a few hours of walking, then, Arthur is in Book Square with a chance of nearly one half. Oliver took the hat there, sat down on a pile of atlases, and at twenty past two put it on the right head. He might have waited longer, because about the hour the matrix had said nothing.

The same equation $P\mathbf q=\mathbf q$ helps wherever something changes by chance, only its present place matters, and the chances themselves stay as they are.

| What moves | The places | What the steady state tells you |
|---|---|---|
| The weather | Sun, cloud, rain | How many days in a year are rainy |
| A machine | Works, broken | For what part of the time it works |
| Families | City, country | How many will live in each in the end |
| A letter in a text | Vowel, consonant | How often a vowel comes |

## The road so far

![Figure 9. From a coin to a good place to wait. The step to the steady state needs the condition in the box before it.](figs/09-en.svg)

On his way out Arthur raised his hat to them, now that he had it, and Alice wrote on the tablecloth:

::: {.verse}
**Three Heaps of Sugar**

| I cannot tell you where he goes,
| But only what a gambler knows:
| A half will stay, a half will stray,
| And not one crumb is thrown away.
| Forget the road, look at the square,
| The coin knows only that he's there.
| When each heap gives what each heap gains,
| The man moves on, the share remains.
| But try it with a two-tailed coin:
| The sugar runs, and will not join.
:::

She read it to the bookseller, who said that it was very good, but that nobody would ever hear of it unless somebody important recommended it. Alice wanted to know how one becomes important. "Important people recommend you," said the bookseller. If a square can pass on its share of Arthur, can people pass on their share of fame?

## The mathematical secret

> A **probability vector** is a column of numbers that are not negative and add up to $1$. A **stochastic matrix** $P$ is a square matrix whose columns are probability vectors. The number in row $i$ and column $j$ is the chance to go from place $j$ to place $i$ in one step.
>
> **Markov chain:** $\mathbf x_{k+1}=P\mathbf x_k$, so $\mathbf x_k=P^k\mathbf x_0$.
>
> **Steady state:** a probability vector $\mathbf q$ with $P\mathbf q=\mathbf q$. Every stochastic matrix has at least one.
>
> **Regular chain:** if all numbers of some power $P^m$ are positive, the steady state $\mathbf q$ is the only one, and $P^k\mathbf x_0$ goes to $\mathbf q$ for every probability vector $\mathbf x_0$.

Read $P^k$ as "do $P$, $k$ times". The small number under $\mathbf x$ counts the hours. To find $\mathbf q$ when the places do not stand in a ring, solve the system $(P-I)\mathbf q=\mathbf 0$ as in Chapter 2, and choose the solution whose numbers add up to $1$. The other eigenvalues say how fast the start is forgotten. For Arthur's coin both have size $\tfrac12$. This agrees with the sugar: after two hours the part that remembers is $\tfrac12\cdot\tfrac12=\tfrac14$. Some books write the same matrix with rows that add up to $1$, so look first at which way a book reads its table.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Probability vector | 32 lumps of sugar in three circles | Say what we know when we are not sure |
| Stochastic matrix | A column that divides one heap | Keep the rule of the walk in one table |
| Powers $P^k$ | All heaps move at once, k times | Look many steps ahead without a tree |
| Markov property | A coin without a diary | Know when one heap for each place is enough |
| Steady state | Equal streams in and out | Say what happens in the long run |
| Regular chain | Some sugar in each circle | Be sure that the start is forgotten |

## Think about it

1. Arthur gets tired and tosses twice in each square. He goes on only after two tails, so he stays with a chance of $\tfrac34$ everywhere. Where is he in the long run? What is different from before?
2. Why can the third column of $P$ not be $(\tfrac12,\ \tfrac12,\ \tfrac12)$?
3. Two hats were lost, one by Arthur with a true coin, and one by a man with a two-tailed coin. A week later, for which of the two does it still help to know where he started?

::: {.answers}
**Answers.** 1. Still one third in each square, because the three streams are again equal when the heaps are equal. But only a quarter of each heap moves in an hour, so it takes longer to forget the start. 2. The column adds up to $\tfrac32$. One Arthur in Book Square would become one and a half Arthurs in the next hour. 3. For the man with the two-tailed coin. If you know his start and count the hours, you know exactly where he is. For Arthur a week is $168$ hours, and his start no longer tells you anything that you could measure.
:::

## History notes

**Markov counts the letters of a poem.** On 23 January 1913, A. A. Markov gave a lecture at the Academy of Sciences in St. Petersburg. He had taken 20,000 letters of Pushkin's *Eugene Onegin*, had written them in squares of ten by ten, and had counted $8638$ vowels. After a vowel the next letter was again a vowel with a chance of about $0.128$. After a consonant the chance was about $0.663$. So the letters do not come like tosses of one coin: the next letter depends on the letter before it, as Arthur's next square depends on the square where he is.

*Source: A. A. Markov, "An Example of Statistical Investigation of the Text Eugene Onegin Concerning the Connection of Samples in Chains", 1913, translated by G. Custance and D. Link, Science in Context 19, 2006.*

**A birthday for a law.** In 1913 the Tsar's family celebrated $300$ years of its rule. Markov did not approve. He held a celebration of his own, for the $200$ years of the law of large numbers. That law says that the shares which we count come close to the chances when we count long enough. It is the reason why we may speak of $900$ Arthurs instead of one.

*Source: J. J. O'Connor and E. F. Robertson, "Andrei Andreyevich Markov", MacTutor History of Mathematics.*
