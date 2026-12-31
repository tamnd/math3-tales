---
title: The Word That Skips a Step
form: 2
quote: "It is so easy that I have forgotten why."
by: "Author unknown, in chalk"
---

In the gatehouse stood a pair of scales for the post, and that afternoon the keeper used it to weigh a word. He wrote *easy* on a slip of paper, put the slip into the left pan, and put an empty slip of the same size into the right pan. Then he waited, because he was a fair man. The beam stayed level. He took the word off again and noted in his book that it weighed nothing.

![Figure 1. The word on the left, an empty slip on the right. The beam does not move.](figs/01-en.svg)

It was the word from line 6 of the gate. In the morning Alice and Oliver had found that the whole proof hangs on this line. If $a^2$ is even, says the line, then $a$ is even, and this is easy.

What would the word have to do, if it wanted to be useful? If the step really is easy, the reader sees it alone and needs no word. If it is not, the word does not help, and the reader now believes that everybody else can see it. So the keeper dropped the slip into the stove, and they looked for the reason.

## Backwards, on scrap paper

You do not find a reason in the order in which you will write it down. You start wherever you can get a grip. That happens on scrap paper, which nobody will ever see, and there you may cross out, draw counters and walk backwards.

Oliver began at the front, with an even $a^2$, and got nowhere. He knew that the square was even and had no way to get inside it. So Alice began at the back. She wanted an even $a$. What if $a$ were odd? She took $5$, since it is odd and small enough to lay on the table.

First they had to say what the words mean. An **even** number of counters can be put into pairs, and nothing is left. With an **odd** number, one counter is left over. So an even number is $2k$ and an odd number is $2k+1$, where $k$ is the number of pairs. For $5$ there are $2$ pairs and one more.

Then Alice laid out the square of $5$, five rows of five, and moved the last row and the last column a little away.

![Figure 2. Five times five counters. Three of the four parts consist of pairs, and one counter is left.](figs/02-en.svg)

Now there are four parts: $16+4+4+1=25$. The large part has rows of $4$, and each row is made of pairs. The two strips have $4$ counters each, and they are made of pairs as well. The one in the corner has no partner. So $25$ is odd, and the picture shows why. The counter that is left over in $5$ meets itself in the corner.

Nothing here depends on the number $5$. An odd number has $k$ pairs and one more, whatever $k$ is, and its square falls into the same four parts:

$$\begin{gathered}(2k+1)^2=4k^2+2k+2k+1\\=2(2k^2+2k)+1.\end{gathered}$$

This is two times a whole number, and one more. With $k=2$ it says $2\cdot12+1=25$. So each odd number has an odd square, for all odd numbers at once.

And what does this say about $a$? Its square is even. If $a$ were odd, its square would be odd, and no number is both. So $a$ is not odd. When all pairs are made, one counter is left or none, so a number that is not odd is even. That is the missing reason. It walks round the step and comes in from behind: instead of "if the square is even, the number is even" one proves "if the number is not even, the square is not even". Chapter 3 calls this the **contrapositive**, and the two sentences say the same thing.

It also tells us what the number $4$ of tale 12.1 lacked. A number that is not divisible by $4$ may leave $2$ over, as $6=4+2$ does. In the corner of its square there are then $2\cdot2=4$ counters, and they make one more group of four. So $36$ can be divided by $4$, and $6$ cannot.

## Forwards, for somebody who is not here

Oliver now knew the reason so well that he needed only one line for it: *a = 2k + 1, square = 4k² + 4k + 1, odd.* He was proud of it. The keeper put on his spectacles.

The keeper reads what stands on the paper, and he does not guess what you meant. When a letter is introduced to him, he gets up and bows, as one does with guests. When a letter comes in without a word, he stays in his chair and looks at it until somebody blushes.

| Oliver wrote | The keeper asked | Oliver wrote then |
|---|---|---|
| a = 2k + 1 | Who is $a$, and who is $k$? | Let $a$ be an odd number. Then there is a whole number $k$ with $a=2k+1$ |
| square = 4k² + 4k + 1 | The square of what? | So $a^2=4k^2+4k+1$ |
| odd | What is odd, and why? | This is $2(2k^2+2k)+1$, two times a whole number and one more. So $a^2$ is odd |

One line had become five sentences, and the keeper bowed twice. The second letter needs its bow as much as the first. Nobody can say what $2k+1$ is before he knows what $k$ is, and with $k=\frac12$ the number $2k+1$ would be $2$, which is not odd at all.

::: {.verse}
**Letters Are Guests**

| When k came walking through the door
|     And did not say its kind,
| The keeper said, "I cannot bow
|     To something in your mind."
|
| "Let k be whole," said Alice then,
|     And k came in and sat,
| And then came n: "Two k, plus one."
|     And each took off its hat.
|
| A letter is a guest to greet
|     Before it takes a place,
| And two of them that share a name
|     Will share a single face.
:::

The last two lines are about an accident. Later on his page Oliver came to the place where both $a$ and $b$ are even. He knew what even means, so he wrote $a=2k$, and then he wrote $b=2k$. The keeper bowed to the first $k$. When the second one came he half rose, stopped, and asked if they had not met before.

![Figure 3. One letter for two numbers. If a and b are both 2k, they are the same number.](figs/03-en.svg)

If $k$ is one number, then $a$ and $b$ are both $2k$, so $\frac ab$ is $1$. Oliver had started with a fraction whose square is $2$, and now it had the square $1$. No step was wrong in his head, where there were two different numbers with the same nickname. On the paper there was one. One letter stands for one thing as long as the proof lasts, and a second thing needs a second letter.

## The small words have jobs

They looked at the small words too. In a letter to your aunt you may choose them for the sound. In a proof each of them has a job, and the reader relies on it.

| Word | Its job | The reader may ask |
|---|---|---|
| let | Brings in a letter. It may be any thing of its kind | What kind of thing? |
| suppose | Opens a borrowed world | Where does it close? |
| so, then | Says that this follows from what stands above | From which line? |
| because, by | Names the reason | Where was this proved? |
| there is | Says that a thing exists, and gives it a letter | Who says that there is one? |
| it is enough to show | Changes the goal | Why does the new goal give the old one? |
| this contradicts | Closes the borrowed world | Which line does it contradict? |

*Easy* is not in the table.

![Figure 4. Scrap paper and fair copy. The search starts at the goal. The proof starts at what is given.](figs/04-en.svg)

## How much is enough?

Alice, who had seen what a missing step can do, decided to leave out nothing. Her page had $41$ lines. Line 17 said that $2\cdot2=4$ and gave the reason. Line 23 said that line 22 was line 21 with the brackets removed. Each line was right, and the keeper checked them one by one, and at the end he could not say what had been proved. The plan was somewhere in there.

So there is a fault on each side. If a page says too little, the reader has to do the writer's work. If it says too much, the reader loses the road. The measure is the reader: somebody who knows what we know, who is willing to work, and who cannot see into our heads. **Each step should be one that this reader can check in a few seconds.** Then $2\cdot2=4$ needs no line, and "$a^2$ is even, so $a$ is even" needs more than a line.

A step that needs a small proof of its own gets a place of its own. It is written first, with its own claim, and later one only names it. Such a small claim is called a **lemma**. This one is used twice, for $a$ and for $b$, so it is written with a third letter, $n$, which can stand for each of them.

![Figure 5. Three pages of the same proof: too little, too much, and the reason in a place of its own.](figs/05-en.svg)

This is the fair copy, as it lay on the keeper's table at five o'clock.

> **Lemma.** Let $n$ be a whole number. If $n^2$ is even, then $n$ is even.
>
> *Proof.* We show that an odd number has an odd square. Suppose that $n$ is odd. Then there is a whole number $k$ with $n=2k+1$. So $n^2=4k^2+4k+1=2(2k^2+2k)+1$, and this is odd. Therefore, if $n^2$ is even, $n$ is not odd, so it is even.
>
> **Claim.** No fraction has the square $2$.
>
> *Proof.* Suppose, for a contradiction, that some fraction has the square $2$. If it has a minus sign, we drop the sign, because the square stays the same. Write this fraction in lowest terms as $\frac ab$, with whole numbers $a$ and $b$, where $b$ is not $0$. Then $a^2=2b^2$. So $a^2$ is even, and by the lemma $a$ is even. So there is a whole number $c$ with $a=2c$. We put this in and get $4c^2=2b^2$, so $b^2=2c^2$. So $b^2$ is even, and by the lemma $b$ is even. Now $2$ divides both $a$ and $b$. This contradicts that $\frac ab$ is in lowest terms. So no fraction has the square $2$.

## The road so far

![Figure 6. What lies on what. The lemma stands where the box was empty, and it carries two steps.](figs/06-en.svg)

The keeper went down the page with his pencil, and the hand did not stop. He bowed twice in the lemma and three times in the claim. Then he folded the page and gave it back to them. He did not take it to the gate.

Oliver wanted to know what was wrong with it. Perhaps nothing, said the keeper. But the two people who had written it had also read it, and a writer who reads his own page sees what he meant. Behind the gatehouse there was a ditch, and over the ditch a footbridge that had never met them. Can one see the faults of one's own page? That is the next story.

## The mathematical secret

> **Two pages.** On scrap paper one works in any order, often from the goal backwards. The proof is then written forwards, for a reader who knows the earlier results and cannot ask.
>
> **Rules for the fair copy.**
>
> 1. Say what kind of thing each letter is before you use it. One letter stands for one thing.
> 2. Say when you suppose something, and say where the supposition ends.
> 3. Give each step a reason that the reader can check in a few seconds.
> 4. Make a lemma of a step that needs its own proof, and put it before the place where you use it.
> 5. End with the claim, in the words of the claim.
>
> **Lemma.** For each $n\in\mathbb N$: if $n^2$ is even, then $n$ is even. Its proof shows the contrapositive: if $n=2k+1$, then $n^2=2(2k^2+2k)+1$.

How to read the signs: $\mathbb N$ is the set of the whole numbers $0,1,2,3$ and so on, and $n\in\mathbb N$ says that $n$ is one of them. A small letter such as $k$ has a meaning only from the place where it is introduced to the end of that proof.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Scrap paper and fair copy | One arrow up and one arrow down | Find first, write afterwards |
| Introduce each letter | The keeper gets up and bows | The reader knows what is spoken of |
| One letter, one thing | Two guests with one face | Two numbers do not become equal by accident |
| The right level | A page of 41 lines without a plan | The reader checks each step and sees the road |
| Lemma | A small page beside the big one | Give a reason once and use it often |
| Odd times odd is odd | One counter in the corner | The missing reason of line 6 |

## Think about it

1. Write this chain as full sentences and introduce each letter: "n even → n = 2k → n² = 4k² → even".
2. Oliver proves that the sum of two odd numbers is even: "The numbers are $2k+1$ and $2k+1$. Their sum is $4k+2=2(2k+1)$, so it is even." Try $3$ and $5$. What did he prove, and how do you repair it?
3. In the fair copy, which sentence opens the borrowed world, and which one closes it?

::: {.answers}
**Answers.** 1. For example: "Let $n$ be an even number. Then there is a whole number $k$ with $n=2k$. So $n^2=4k^2=2\cdot2k^2$. This is two times a whole number, so $n^2$ is even." 2. The sum $3+5$ is $8$, and $8$ is not of the form $4k+2$. With one letter for both, he proved only that an odd number plus itself is even. Take two letters: $2k+1$ and $2m+1$, with whole numbers $k$ and $m$. The sum is $2k+2m+2=2(k+m+1)$, so it is even. 3. "Suppose, for a contradiction, that some fraction has the square $2$" opens it. "This contradicts that $\frac ab$ is in lowest terms" closes it.
:::

## History notes

**It plainly appears.** Nathaniel Bowditch, an American who had been a sailor, translated the first four volumes of the great work of Laplace on the motions of the sky. Laplace often left out steps. Bowditch said: "I never came across one of Laplace's 'Thus it plainly appears' without feeling sure that I have hours of hard work before me to fill up the chasm and find out and show how it plainly appears." One of his aims was to supply the steps that were missing in the original. With his notes the work became about twice as long. The four volumes came out between 1829 and 1839, and he paid for the printing, which cost 12,000 dollars.

*Source: J. J. O'Connor and E. F. Robertson, MacTutor History of Mathematics, "Nathaniel Bowditch", biography and page of quotations.*
