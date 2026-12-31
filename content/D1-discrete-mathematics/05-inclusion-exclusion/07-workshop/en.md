---
title: The Long Table
form: 2
quote: "I hold everything together, and nobody has ever asked me what it is."
by: "A paper clip"
---

The night sorter throws no paper away. Under the long table stood four boxes with the backs of old forms, used envelopes, and labels that Oliver had written and then shortened. The boat was gone, the kettle was on, and there was no more post that evening.

Professor Abel had come in to ask whether there was anything for him, and he stayed. Alice fetched the biscuit tin with the paper clips. Euclid had to get out of it first. This page tells you what they did at the table until midnight, so that you can do it too.

## The laboratory

### First experiment: eighteen paper clips

You need twelve old envelopes and six paper clips in each of three colours. A blue clip means "wet", an orange one "torn" and a purple one "paw prints". So the blue clips together are the list of the wet envelopes. An envelope can have several clips, but no two of the same colour.

There are two rules:

1. Use all eighteen clips. So each list has six envelopes.
2. For every two colours, exactly three envelopes have both. An envelope with all three colours counts here too.

This is what a head office would know: six wet, six torn, six with paw prints, and three on each pair of lists. *How many envelopes are damaged, that is, have at least one clip?* Oliver said that this can be calculated, so there can be only one answer. Alice put the clips on and got one number. Then the professor put them on, by the same rules, and got another.

So the question is a different one. *What is the smallest number of damaged envelopes, and what is the greatest?* And before you begin, guess this: if more envelopes have all three colours, are there then fewer damaged ones, or more?

::: {.play #paper-clips}
![Figure 1. The start: six envelopes with all three clips. Each list has six envelopes, but every two lists share six and not yet three.](figs/01-en.svg)

On paper: move the clips one at a time, and keep a small table with six numbers, three for the lists and three for the pairs of colours. When each list has 6 and each pair has 3, count the envelopes with a clip. Then look for another way. The sum of 5.1 tells you why there is more than one: all its numbers are known but the last.
:::

### Second experiment: cards in the dark

You need five cups in a row, numbered from $1$ to $5$, and five cards with the same numbers. The cups are the envelopes, the cards are the letters. Shuffle the cards with your eyes closed and put one in each cup. Then look how many are right. Write a stroke in a table and begin again.

The five cards can lie in $5!=120$ ways, and all are equally likely. So Alice first counted how often each result occurs among these $120$. For $k$ right cards she chose the $k$ cards and left the others all wrong, as in 5.3. Below that stands one evening of $120$ rounds. The cards for it were mixed by a computer, and your evening will have other numbers.

| Right cards | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Among the 120 ways | 44 | 45 | 20 | 10 | 0 | 1 |
| One evening of 120 rounds | 46 | 43 | 21 | 10 | 0 | 0 |

![Figure 2. Five cards, 120 rounds. The orange outlines and numbers are the count of all ways, the blue bars and numbers are the evening.](figs/02-en.svg)

The one way with all five right did not turn up, and that is no fault. One in $120$ does not mean once in every $120$ rounds. But the $0$ under the four is of another kind. You can play for a hundred years and never put a stroke there. Do you still know why?

Then the night sorter offered a bet. *You win if not one card is right. You may choose the number of cards yourself, from one to ten. How many do you take?* Oliver took ten, because with ten there is so much that can go wrong. Make your own choice first.

::: {.play #dark-cups}
![Figure 3. One round with five cards. The third card is right, so this round is lost.](figs/03-en.svg)

On paper: for one, two and three cards, write down all the ways and count those in which nothing is right. For more cards take the sum of 5.3, $1-1+\frac12-\frac16+\frac1{24}-\cdots$, up to the part for your number of cards. Watch which parts take away and which give back.
:::

### Third experiment: a sieve on squared paper

You need squared paper and a dark pencil. Draw four rows of thirty squares. They are the numbers from $1$ to $120$, row after row, so that the second row begins with $31$. Now black out all multiples of $2$, then those of $3$, then those of $5$. A square that is black already stays black.

Guess first: how many of the $120$ squares stay white? And will they lie about at random?

There are $32$, eight in each row, and they stand below each other like windows. This is so because $30$ is a multiple of $2$, of $3$ and of $5$. If you add $30$ to a number, it keeps each of these divisors, and it gets no new one of them. The eight columns are the numbers up to $30$ that are coprime with $30$, so $\varphi(30)=8$. Now hold the paper up to a mirror. The first row looks the same from the right as from the left, if you leave out its last square. For if a number greater than $1$ divides both $k$ and $30$, then it divides $30-k$ too.

![Figure 4. Above: white squares after 2, 3 and 5. Below: the multiples of 7 are struck out too, in orange.](figs/04-en.svg)

Now the $7$. It does not fit into rows of thirty, and it hits five white squares in five different columns: $7$, $49$, $77$, $91$ and $119$. That leaves $27$. The sum of 5.2 says the same without any pencil:

| Multiples of | How many up to 120 | Together |
|---|---|---:|
| one of 2, 3, 5, 7 | $60+40+24+17$ | 141 |
| two of them | $20+12+8+8+5+3$ | 56 |
| three of them | $4+2+1+1$ | 8 |
| all four | $210$ is too great | 0 |

$$120-141+56-8+0=27$$

And what are these $27$? One of them is the number $1$. Each of the others is a **prime**, which only $1$ and the number itself divide. For suppose that one of them is a product of two smaller numbers. Both of these are greater than $1$, and neither can be a multiple of $2$, $3$, $5$ or $7$. But all the numbers from $2$ to $10$ are multiples of one of these four. So both factors are at least $11$, and the product is at least $121$. The paper stops one square before that.

So there are $26$ primes on white squares, and $2$, $3$, $5$ and $7$ themselves have been blacked out. Together that makes $30$ primes up to $120$. The sum tells us how many there are. Which numbers they are, only the paper shows.

## Puzzles

1. Thirty children go to a school. $18$ have a bicycle, $15$ have a cat, and $10$ have both. How many have neither? How many have exactly one of the two?
2. A report says: "Of $100$ letters $70$ are wet and $60$ are torn, and $20$ are both." The head office sends it back without looking at a single letter. Why? What is the smallest number of letters that must be both?
3. How many numbers from $1$ to $1000$ are divisible neither by $4$ nor by $6$? Oliver gets $625$. Where did he go wrong?
4. Six letters are put into their six envelopes in the dark. What is more likely, that no letter is right, or that exactly one is?
5. Four letters with the numbers $1$ to $4$ are laid in a row. The night sorter gets nervous when a letter comes directly after the one before it, as in $3$, $1$, $2$, $4$, where $2$ comes directly after $1$. How many rows leave him calm? (There are three possible faults. If "$2$ directly after $1$" is there, glue the two together.)
6. A wheel has three equal fields: blue, orange and green. You turn it four times. What is the chance that you see all three colours?
7. Oliver writes labels "$k$ of $n$" for $n$ letters, and exactly half of them cannot be shortened. Which numbers $n$ are possible?
8. In a sack the lists for single faults add up to $S_1=90$, those for two faults to $S_2=14$, those for three to $S_3=3$. Then the lamp goes out. New envelopes come in packets of ten. How many packets do you order?
9. (Hard.) In the storm of 5.2 the lists added up to $S_1=276$, $S_2=184$, $S_3=60$, $S_4=8$. Alice says that $S_1-2S_2+3S_3-4S_4$ is the number of letters with **exactly one** fault. Calculate it, and find out why she is right. How often does this sum count a letter with two faults? With three? With four?

::: {.answers}
**Answers.**

1. At least one of the two have $18+15-10=23$ children, so $7$ have neither. Only a bicycle have $8$, only a cat $5$, so $13$ have exactly one.
2. $70+60-20=110$ letters would be damaged, and there are only $100$. At least $70+60-100=30$ must be both.
3. $1000-250-166+83=667$. "By $4$ and by $6$" means "by $12$", and there are $83$ multiples of $12$. Oliver took $24=4\cdot6$ and gave back only $41$.
4. No letter right: $D_6=265$ of $720$ ways. Exactly one right: choose it in $6$ ways, and the other five are all wrong in $44$ ways, which makes $264$. So "none" is ahead, by a single way.
5. $11$. There are $24$ rows. With one fault, two letters are glued, and three pieces have $3!=6$ orders, so the three faults take away $18$. With two faults there are two pieces left and $2$ orders, for each of $3$ pairs of faults, so $6$ come back. With all three there is one row. $24-18+6-1=11$.
6. There are $3^4=81$ ways. The number of ways with all colours is $81-3\cdot16+3\cdot1=36$. The chance is $\frac{36}{81}=\frac49$.
7. The powers of two: $2$, $4$, $8$ and so on. Half of $n$ is a whole number, so $n$ is even, and the prime $2$ already takes one half. Any other prime that divides $n$ would take something from the rest. So there is none.
8. Eight. At most $90-14+3=79$ letters are damaged, and at least $90-14=76$. For each of these numbers one needs eight packets.
9. $276-368+180-32=56$, as in the table of 5.2. A letter with one fault is counted once. With two: $2-2\cdot1=0$. With three: $3-2\cdot3+3\cdot1=0$. With four: $4-2\cdot6+3\cdot4-4\cdot1=0$. A letter without a fault is on no list.

*The eighteen clips.* The smallest number is $9$, and the greatest is $12$. If $k$ envelopes have all three colours, then $18-9+k=9+k$ envelopes are damaged, and $k$ can be $0$, $1$, $2$ or $3$. With $k=0$ there are three blue and orange, three blue and purple, three orange and purple. With $k=3$ three envelopes have all colours, and nine have one clip each. So more envelopes with all three colours mean **more** damaged ones. The pairs are used up sooner, and the other clips must lie alone.

*The bet.* Two cards. Then you win in one round of two. With one card you can never win, and with three you win in one of three. The best after two is four cards with $0.375$. For five the chance is about $0.367$, and for six and for ten about $0.368$. Look at the sum: after $1-1=0$ the part $\frac12$ is given back, and with two cards the sum ends there. With more cards $\frac16$ is taken away next, and what comes after that never gives it all back. And why is there never a stroke under the four? If four cards are right, there is only one cup left for the fifth, and it is its own.
:::

## The notebook of the chapter

By eleven o'clock the tea was cold. Alice wrote the whole chapter on the back of one form, "Loss of a Mail Bag, Part B".

| Tale | The question | What counts as a fault | What one writes down | Take care |
|---|---|---|---|---|
| Wet or torn | How many are on a list? | Wet, torn, paw prints | $\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$ | Find what "both" means |
| Take away, give back | How many have no fault? | Any number of faults | $N-S_1+S_2-S_3+\cdots$ | "At least these faults", and not "only these" |
| Not one is right | How likely is it that all are wrong? | A letter that is right | $D_n=n!\left(1-1+\frac12-\cdots\right)$ | Near $\frac1e$, and never there |
| Nobody goes without | How many ways leave nobody out? | A tray without a letter | $3^7-3\cdot2^7+3$ | One each and then the rest counts too often |
| Sharing nothing | How many labels stay long? | A prime that divides both | $n\left(1-\frac1p\right)\left(1-\frac1q\right)\cdots$ | Primes only, each of them once |
| The boat | What is an unfinished sum worth? | Any | $S_1-S_2\le D\le S_1$ | Longer is not always nearer |

In the last row $D$ is the number of damaged letters. Under the table Alice wrote what the six tales have in common. We count how many things have at least certain faults, because for that a look at the lists is enough. Then the changing signs give us the number of things that have none.

::: {.verse}
**The Long Table**

| The tea is cold, the clips are in,
|     The cards lie in a heap.
| The cat has found the biscuit tin
|     And there has gone to sleep.
|
| Add all the lists. Some names come twice,
|     So take the pairs away.
| Give back the threes, to be precise,
|     And one of each will stay.
|
| When what is right is hard to find,
|     Then count what has gone wrong,
| And keep the changing signs in mind,
|     Plus, minus, all along.
:::

At midnight the night sorter remembered that there was something for the professor after all. On the shelf lay an eighth letter without an address, and nobody else had asked for one. The professor read it under the lamp. It was four pages long and all about libraries, and he said that he had seldom agreed so completely with anybody. He went home to answer it.

## The next door

Next morning the street in front of the sorting room was gone. The storm had loosened the stones, so the Paving Branch had taken them all up, and a man was standing in the sand. He had two heaps beside him, short stones and long ones. A long stone is as long as two short ones.

From the kerb to the door there was room for ten short stones. Of course one could also lay five long ones, or mix them. Oliver asked in how many ways the path could be laid. The man did not begin to count. He said that he would first have to know it for nine and for eight.

![Figure 5. The path to the door, and the two heaps of stones.](figs/05-en.svg)

Alice thought of the evening without a lamp. The number for ten letters had come from the number for nine. Can one always climb like that, from the small numbers to the great ones? And if so, does one have to touch every step?
