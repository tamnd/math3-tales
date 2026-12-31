---
title: Not One Is Right
form: 2
quote: "Every letter is in an envelope. Whether it is the right one is a question for another department."
by: "The night sorter, when the lamp was lit again"
---

It is not difficult to put ten letters into ten envelopes in the dark. It is only difficult to put them into the right ones.

When the lamp burned again, ten envelopes lay on the table, all of them full and neatly closed. The night sorter was a tidy man, and he had glued them down as he went along. Now the regulations of the post say that a closed letter may be opened by nobody but the person whose name is on it. So there he sat, in front of ten letters of which he knew the outsides by heart and the insides not at all.

"At least one of them will be right," he told Alice and Oliver when they came. "Won't it? By accident?"

Oliver was sure of it. Each letter had its chance, and there were ten of them. With ten thousand letters he would be surer still, for among so many some must surely land where they belong.

Alice was not so sure. There are ten envelopes, so a letter has only one chance in ten to find its own. With ten thousand letters it would have one chance in ten thousand, which is next to nothing. The more letters there are, the more hopeless it is for each of them.

![Figure 1. Ten letters, ten closed envelopes, and a lamp that came back too late.](figs/01-en.svg)

Both of them sound reasonable, and they cannot both be right. Make your own guess before you go on. That not one letter is in its own envelope, is this more likely with ten letters or with ten thousand?

## Two letters, three letters, four

First we have to know what we are counting. The night sorter saw nothing at all, so no arrangement had any advantage over another. All the ways to put the letters into the envelopes are equally likely. The first letter can go into any of ten envelopes, the second into any of the nine that are left, and so on, so there are $10!=3{,}628{,}800$ ways. The question is in how many of them every letter is wrong, and what share of all the ways that is.

A way to put the letters into the envelopes is an order, or **permutation**, of the numbers $1$ to $10$. A letter in its own envelope is called a **fixed point**. A permutation without a fixed point is called a **derangement**, and the number of derangements of $n$ things is written $D_n$.

One letter is always right, so $D_1=0$. Two letters are both right or they have changed places, so $D_2=1$, and that is half of the ways. With three letters, two of the six ways have everything wrong.

![Figure 2. All ways for two letters and for three. The box is the envelope, the number in it is the letter. A letter in its own envelope is orange.](figs/02-en.svg)

For four letters Alice drew all $24$ ways. She drew them carefully, because a drawing can be counted.

![Figure 3. The 24 ways for four letters. In the nine ways with a blue frame no letter is right.](figs/03-en.svg)

| Letters | All ways | All wrong | Share |
|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 |
| 2 | 2 | 1 | 0.5 |
| 3 | 6 | 2 | 0.3333 |
| 4 | 24 | 9 | 0.3750 |

Oliver had expected that the share would go down, and Alice that it would go up. It does both in turn.

## For once, the right letter is the fault

For ten letters nobody can draw all the ways. But in 5.2 we learned to count things without any fault, and here we want the ways in which no letter is right. So for this one evening we must turn the world round: a letter in its own envelope is a fault. The night sorter asked us to say this quietly.

With four letters there are four possible faults: letter $1$ is right, letter $2$ is right, and so on. How many ways have at least the fault "letter $1$ is right"? Letter $1$ is where it belongs, and the other three may lie as they like, in $3!=6$ ways. If two chosen letters are right, the other two have $2!=2$ ways, and there are $6$ choices of two letters. With three chosen letters there is $1!=1$ way for the last one, and there are $4$ choices. For all four there is one way. So the rule gives

$$24-4\cdot6+6\cdot2-4\cdot1+1=24-24+12-4+1=9$$

and these are the nine ways of Figure 3.

Now for $n$ letters. We choose the $j$ letters that are to be right, and the other $n-j$ letters have $(n-j)!$ ways. In Chapter 2 we counted the choices of $j$ things out of $n$: there are $\dfrac{n!}{j!\,(n-j)!}$. This is the number that Chapter 3 writes as $\binom nj$. When we multiply the two numbers, $(n-j)!$ cancels, and something very simple is left:

$$S_j=\frac{n!}{j!\,(n-j)!}\cdot(n-j)!=\frac{n!}{j!}$$

Every part of the sum contains $n!$, so we can take it outside:

$$D_n=n!\left(1-\frac1{1!}+\frac1{2!}-\frac1{3!}+\cdots+(-1)^n\frac1{n!}\right)$$

There are $n!$ ways in all. So the bracket is the share of the ways in which not one letter is right.

## Where the number of letters has gone

Look at the bracket. It begins $1-1+\frac12-\frac16+\frac1{24}$, and it begins like this for four letters, for ten letters and for ten thousand. The number of letters does not change the parts. It only says where the sum stops.

![Figure 4. The share goes up and down, but each step is smaller than the one before. From seven letters on it hardly moves.](figs/04-en.svg)

And the steps shrink in a great hurry. The part for five letters is $\frac1{120}$, the part for six is only $\frac1{720}$.

The steps go up and down in turn, and each is smaller than the one before. So the share is caught between the last two places where it has been. With two letters it is $0.5$, and with three it is $0.3333$. The next step goes up, but by less than the last one went down, so it does not reach $0.5$ again. It stops at $0.3750$. Then a step goes down, but by less than the last one went up, so it does not reach $0.3333$ again. From here on every share lies between $0.3333$ and $0.3750$, then between $0.3667$ and $0.3750$, and the gap becomes narrower with every letter.

After ten letters the next step would be $\frac1{11!}$, which is one part in $39{,}916{,}800$. So the share for ten thousand letters differs from the share for ten by less than that.

| Letters | All wrong | Share |
|---:|---:|---:|
| 5 | 44 | 0.3667 |
| 6 | 265 | 0.3681 |
| 7 | 1854 | 0.3679 |
| 10 | 1,334,961 | 0.3679 |
| 10,000 | a number with more than 35,000 digits | 0.3679 |

So neither of them had guessed it. With ten thousand letters it is not less likely that all are wrong, as Oliver thought, and not more likely, as Alice thought. The share is a little more than one third both times, and it is the same to seven digits. Oliver's reason is true, for there are more letters. Alice's reason is true, for each of them has less hope. The calculation shows what the two reasons do together: the share hardly moves.

::: {.verse}
**A Letter to Somebody Else**

| I was for someone's aunt, and now
|     I've come to someone's son.
| I do not know exactly how:
|     The lamp went out at one.
|
| She has a letter, so I've heard,
|     About a broken gate,
| And he who waited for that word
|     Is asked to supper, late.
|
| All ten of us have gone astray,
|     And no one has come right.
| More than a third, the sorters say,
|     Go wrong like that by night.
:::

## The number behind it

Where is the share going, if the letters never end? If the sum in the bracket is continued for ever, its value is $\dfrac1e$, about $0.36787944$. Here $e$ is a number of its own, about $2.71828$. That the endless sum gives exactly $\frac1e$ is not shown in this tale. We only quote it from Chapter 16 of the volume N1, where the number $e$ is explained.

The share for ten letters is $0.36787946$. It is not $\frac1e$, only a close neighbour. And no number of letters will ever hit it. A share is a fraction of two whole numbers, $D_n$ divided by $n!$, and $e$ cannot be written as such a fraction. This too we quote from Chapter 16 of N1. So then $\frac1e$ cannot be one either.

![Figure 5. The digits that agree with one divided by e are coloured. From five letters to ten the agreement grows from two digits to seven, and yet it never becomes complete.](figs/05-en.svg)

The bracket hides one more thing. When we go from nine letters to ten, the parts in the bracket stay, and one more joins them at the end. Outside the bracket $9!$ becomes $10!$, and that is $10\cdot9!$. So everything we had is multiplied by $10$, and the new part adds $10!\cdot\frac1{10!}=1$. So $D_{10}=10\cdot D_9+1$, and from $D_9=133{,}496$ we get $1{,}334{,}961$ in one line. In general,

$$D_n=n\cdot D_{n-1}+(-1)^n$$

## Exactly one is wrong

"Then perhaps only one of them is wrong," said the night sorter, who was looking for something to hold on to.

That is the one thing that can never happen. If nine letters lie in their own envelopes, only one envelope is left for the tenth, and it is its own. Alice counted her $24$ drawings again, this time by the number of right letters. To have exactly $k$ right, we choose those $k$ letters, and all the others must be wrong.

| Right letters out of four | Ways | How to count them |
|---:|---:|---|
| 0 | 9 | $D_4$ |
| 1 | 8 | 4 choices, and $D_3=2$ for the rest |
| 2 | 6 | 6 choices, and $D_2=1$ for the rest |
| 3 | 0 | 4 choices, and $D_1=0$ for the rest |
| 4 | 1 | everything is right |

![Figure 6. The 24 ways by the number of right letters. There is a gap at three.](figs/06-en.svg)

Then they drank their tea by the light of the lamp. When the cups were empty, it turned out that Oliver had drunk Alice's, Alice had drunk the night sorter's, and the night sorter had drunk Oliver's. Euclid had taken the milk jug, which did not belong to him either.

The ten letters went out in the morning. In the evening somebody knocked at the door of the sorting room. In all his thirty years this had never happened. A lady stood outside with a letter about a broken gate, and behind her stood a gentleman with an invitation, and behind him eight more people, and they were looking at one another's envelopes and laughing. That made ten. The eleventh was a neighbour of the lady with the gate. She had no letter and had only come along to look at the others'. The night sorter counted twice, and then he put the kettle on.

## The road so far

![Figure 7. From the dark table to the number behind it.](figs/07-en.svg)

When all the guests had gone, the lamp was still thinking about the matter:

::: {.verse}
**The Lamp's Account**

| Take one from one, and that is nought.
| Then add a half, as you've been taught.
| A sixth goes out, and then comes in
| One twenty-fourth, already thin.
| The steps grow smaller, left and right,
| Until they vanish from our sight.
| Ten letters, or ten thousand more:
| They stop at almost the same door.
:::

The neighbour had said that she would have liked a letter very much, even a wrong one, since nobody ever wrote to her. The night sorter thought about this for a long time. There were still seven letters on the shelf whose addresses had been washed away. If they were given to people who never get any, in how many ways could it be done so that nobody goes home without one?

## The mathematical secret

> A **permutation** of $n$ things is one of their $n!$ orders. A **fixed point** is a thing in its own place. A **derangement** is a permutation without a fixed point, and $D_n$ is the number of derangements of $n$ things.
>
> **The number:** $D_n=n!\left(1-\dfrac1{1!}+\dfrac1{2!}-\cdots+(-1)^n\dfrac1{n!}\right)$.
>
> **From $n-1$ to $n$:** $D_n=n\cdot D_{n-1}+(-1)^n$.
>
> **The share:** if all $n!$ orders are equally likely, there is no fixed point with probability $\dfrac{D_n}{n!}$. This differs from $\dfrac1e\approx0.3679$ by less than $\dfrac1{(n+1)!}$, and it is never equal to $\dfrac1e$.
>
> **Exactly $k$ fixed points:** choose the $k$ things that are right, and multiply by $D_{n-k}$. Here $D_0=1$.

How to read the signs: $n!$ is $1\cdot2\cdot3\cdots n$. The factor $(-1)^n$ is $1$ when $n$ is even and $-1$ when $n$ is odd. A probability is a share of the ways, when all the ways are equally likely. We set $D_0=1$ because with no letters there is one way, to do nothing, and no letter is in its own envelope then.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Name the fault | A right letter is the fault, for one evening | Use the rule of 5.2 |
| Derangement | Nine blue frames among 24 | Count orders in which nothing is right |
| The steps shrink | A share that hardly moves after seven letters | See that ten and ten thousand agree |
| Close to $\frac1e$ | Digits that agree, and never all of them | Estimate at once |
| Never exactly one wrong | The gap at three | Find a mistake in a guess |

## Think about it

1. Five letters are put into their envelopes in the dark. In how many ways is exactly one letter right? Is this more than the number of ways in which none is right?
2. Calculate $5!/e$ on a calculator. What is the nearest whole number? Why must it be $D_5$?
3. Would the answer still be $0.3679$ if the night sorter had felt that one envelope was much thicker than the others?

::: {.answers}
**Answers.** 1. There are $5$ choices for the right letter, and $D_4=9$ ways for the other four, so $45$ ways. None is right in $D_5=5\cdot9-1=44$ ways. So exactly one is possible in one way more. 2. $5!/e$ is about $44.15$, and the nearest whole number is $44=D_5$. The share differs from $1/e$ by less than $1/6!$. Multiplied by $5!$, the difference is less than $1/6$, and that is less than a half. 3. Not with certainty. Our count says that all ways are equally likely, because he knew nothing. If he can feel which letter is long and which envelope is thick, some ways become more likely than others, and we would need another count.
:::

## History notes

**A game of thirteen.** In 1708 Pierre Rémond de Montmort printed a book about games of chance. One of them was called Treize, which is French for thirteen. A dealer turns over thirteen cards and calls "one", "two", "three" up to "thirteen", and he wins if a card is ever the one that he is calling. The full rules, with a new hand after each win, were so tangled that Jean Bernoulli wrote to Montmort in 1710 that a lifetime would not be enough to finish the calculation. In our time a computer has done it. Montmort began with simpler questions, and the first of them is the question about our ten letters.

*Source: P. G. Doyle and C. M. Grinstead, "Solution of Montmort's Problème du Treize", 2010.*

**A machine that could not say A for A.** In the Second World War, German messages were scrambled on a machine called Enigma. You pressed a key, and another sign of the alphabet lit up. Because of the way the current ran through the machine and back, the sign that lit up was never the one on the key. Tony Sale, who wrote about the machine and the people who broke its messages, called it "a very grave mistake in the design". Whatever the setting of the machine was, the alphabet that came out was a derangement of the alphabet that went in.

*Source: T. Sale, "The components of the Enigma machine", codesandciphers.org.uk.*
