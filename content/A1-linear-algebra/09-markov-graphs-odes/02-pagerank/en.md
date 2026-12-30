---
title: Who Is the Most Famous Person in the City?
form: 2
quote: "We voted for honesty, for character and for a warm bun. The bun was excellent."
by: "A cousin of the Baker"
---

The newspaper asked its readers who was the most famous person in the city, and by nine o'clock in the evening three people had already won. The Baker had won because everybody eats bread. The Captain of the ferry had won because everybody wants to reach the other bank. The Astronomer had won some years before, he said, but nobody had noticed.

Eleanor, who edits the newspaper, put the ballot box on her desk. She had once been a pianist, and she had stopped because she heard every wrong note. Now she heard one in the numbers. There were only seventeen papers in the box, and on thirteen of them stood the name of the Baker.

| Name on the paper | How many times | Written by |
|---|---:|---|
| Baker | 13 | The Astronomer and twelve cousins of the Baker |
| Doctor | 2 | The Astronomer and the Baker |
| Astronomer | 1 | The Captain |
| Captain | 1 | The Doctor |

The cousins had each been given a warm bun. Nobody in the city had ever heard of them, and nobody had written down one of their names. (The Astronomer had not been able to decide, and had written two names on two papers.)

If every vote counts the same, fame costs one bun. Eleanor wanted a better way to count. When Alice came in with a poem, she found her walking up and down.

## A circle that closes

Alice said what the bookseller had told her: important is a person whom important people name. Oliver laughed. It was like a dictionary that says "cat: see kitten" and "kitten: see cat". To know whether the Doctor is important, you must first know whether the Baker is important, and for that you must know about the Astronomer, and then about the Captain, and he was named by the Doctor.

The cousins had gone home when the buns were finished, so Alice began with the four others. She drew an arrow from each person to everybody whom he or she had named.

![Figure 1. Four people and their votes. An arrow goes from the person who names to the person who is named.](figs/01-en.svg)

Then she made the rule exact. Each person has a certain weight. Each person divides this weight equally among the people whom he or she names. And the weight of a person is the sum of the parts that arrive.

Suppose that the Baker has the weight $1$. It came from the Astronomer, who gave the Baker only a half, so the Astronomer has $2$. All of that came from the Captain, so the Captain has $2$, and in the same way the Doctor has $2$. Now go round to the end of the circle: the Doctor gets a half of the Astronomer's $2$ and the whole $1$ of the Baker. That makes $2$, just as we had said.

![Figure 2. The weights 2, 1, 2, 2 agree with themselves. What arrives at each person is what that person hands on.](figs/02-en.svg)

The circle closes. A dictionary with circles says nothing, but here each arrow carries a number. Once the Baker had his $1$, every other weight followed from it, so only one set of proportions fits all the arrows. Divided by their sum, the weights are $\tfrac27,\tfrac17,\tfrac27,\tfrac27$.

Look at the Baker and the Captain. Without the cousins, each of them has just one vote. Yet the Captain weighs twice as much, because he was the Doctor's only choice, and the Baker was one of the Astronomer's two. A vote counts for more if it comes from a person with weight, and if that person does not give away many.

## Oliver goes from door to door

Is there a way to find these weights without any cleverness? Oliver had none to spare that day, so he was the right person to try. He went to a door and asked: "Whom should I visit?" If the person had written two names, he took one of them at random. Then he went to that door and asked again.

He did not know it, but he was now Arthur of the last tale, who goes from square to square and asks his coin. The four doors are the places. The table of his chances is a matrix whose columns add up to $1$, as Arthur's $P$ was, and we call it $M$. The column of each person says where Oliver goes from there.

![Figure 3. The matrix M. The Astronomer named two people, so each of them gets a half.](figs/03-en.svg)

If Oliver goes on for long enough, his share of visits at each door settles, and the list $\mathbf r$ of these shares is a steady state:

$$M\,\mathbf r=\mathbf r.$$

This is the same sentence as Alice's: the weight of a person is the sum of the parts that arrive. So the steady state of the walk is the list of weights, and in $700$ visits Oliver rings at the Astronomer, the Captain and the Doctor about $200$ times each, and at the Baker about $100$ times. A door is important if a visitor without any plan is often in front of it.

This method is called **PageRank**. It was made for the World Wide Web, where the people are pages and the votes are links. The visitor who follows links at random is called the **random surfer**.

## Nine cups of tea

It went well until he left those four streets. At the bottom of his paper the Doctor had added a second name in pencil, a Miss Fay Plum. The newspaper had not counted it, but Oliver went to see her.

::: {.verse}
**The Misses Plum**

| "And who is worth a visit, ma'am?"
|     "My sister May," said Fay.
| He had some tea, some bread and jam,
|     And went along to May.
|
| "And who is worth a visit, ma'am?"
|     "My sister Fay," said May.
| He had more tea, more bread and jam,
|     And so went back to Fay.
|
| From Fay to May, from May to Fay,
|     Nine cups, and each one strong,
| And no one else across the way
|     Was famous all day long.
:::

When they found him, he had a jar of jam under each arm. The two sisters named only each other, so there was a way in and no way out. In the long run Oliver's visits are all theirs, and the rest of the city has the weight $0$.

This was not the only door of that kind. The Clock Mender had written nothing at all, because he never recommends anybody. A visitor who asks him gets no answer and stands on the step until it is dark. In the sum this is a column of zeros, and the weight that arrives there falls out of the city.

| Fault | In the city | What happens in the sum |
|---|---|---|
| A person who names nobody | The Clock Mender | Weight is lost in each round, and all of it goes unless a closed group keeps some |
| A closed group | Fay and May | The group collects all of the weight |
| A cycle | Fay and May, seen alone | The weight jumps to and fro and never settles |

The last fault is the coin with two tails from the last tale. If Oliver starts with Fay, then his first, third and fifth visits are to her, and all the visits between them are to May.

![Figure 4. Three faults. The person with the question mark is the Clock Mender.](figs/04-en.svg)

## Three black marbles

Professor Abel had an answer in a small bag. He put in $17$ white marbles and $3$ black ones. At each door Oliver must take one marble without looking, and then put it back. If it is white, he follows a name, as before. If it is black, he forgets the names, opens the list of all the people in the city, and goes to a door that he picks at random. At the Clock Mender's he does not need a marble. There he always uses the list, so in $M$ the column of zeros becomes a column in which everybody has $1/n$, where $n$ is the number of people in the city.

So with the chance $\alpha=\tfrac{17}{20}=0.85$ he follows a vote, and with the chance $0.15$ he jumps. The new table is

$$G=\alpha M+(1-\alpha)\,\frac{J}{n},$$

where $J$ is a table full of ones. The first part is the votes. The second part gives the same small number to everybody. Among the first four people this number is $0.15/4=0.0375$, and the column of the Astronomer, who named the Baker and the Doctor, becomes

$$0.85\begin{pmatrix}0\\1/2\\0\\1/2\end{pmatrix}+0.0375\begin{pmatrix}1\\1\\1\\1\end{pmatrix}=\begin{pmatrix}0.0375\\0.4625\\0.0375\\0.4625\end{pmatrix}.$$

Now there is no zero left in $G$. From each door there is some chance to reach every other door in one step. We know from Arthur what this means: there is exactly one steady state, and the walk goes to it from every start. The list has repaired the silent door, and the black marbles have broken the cycle and opened the closed group.

![Figure 5. The city with the sisters. Without black marbles they take everything. With them, the others are on the map again.](figs/05-en.svg)

The sisters still get $34$ and $32$ per cent, because every white marble keeps Oliver with them. An open trap is still a trap.

## Round and round

For four people one can find the steady state with a pencil. The Web has millions of pages, and nobody wants to solve a million equations. But nobody has to. Give everybody the same weight at first, and multiply by $G$ again and again, as Alice did with the sugar.

| Round | Astronomer | Baker | Captain | Doctor |
|---:|---:|---:|---:|---:|
| 0 | 25.0 | 25.0 | 25.0 | 25.0 |
| 1 | 25.0 | 14.4 | 25.0 | 35.6 |
| 2 | 25.0 | 14.4 | 34.0 | 26.6 |
| 5 | 26.2 | 14.9 | 29.1 | 29.9 |
| 10 | 28.1 | 15.4 | 28.1 | 28.3 |
| 20 | 27.7 | 15.5 | 28.2 | 28.7 |
| 40 | 27.7 | 15.5 | 28.1 | 28.7 |

The numbers are per cent. This is called the **power method**. A round is cheap, because one only has to go once along the arrows and then add the same small number to everybody.

How many rounds are enough? Take the differences between the numbers of a round and the final ones, and call their sum, without signs, the error. In each round $15$ per cent of the weight is laid in the same way for every start, so at most $85$ per cent of the error remains. That is $\alpha$. More black marbles would be faster, but then Oliver listens less to the votes.

![Figure 6. More white marbles hear the votes better, but the start is forgotten more slowly. These are only the first 40 rounds.](figs/06-en.svg)

| $\alpha$ | What the ranks say | Rounds until less than a millionth of the start remains |
|---:|---|---:|
| 0 | Everybody has the same | 1 |
| 0.5 | The votes, rather weakly | 20 |
| 0.85 | The usual choice | 86 |
| 0.99 | Almost only the votes | 1375 |

## The front page

By midnight Eleanor could go back to her first question. The Doctor rubbed out his note in pencil, the Misses Plum were left to their tea, and she did the sum with the twelve cousins and the first four, sixteen people in all. The Baker had thirteen of the seventeen votes. He came last of the four.

![Figure 7. The poll counted in two ways. Nobody names the cousins, so their votes weigh almost nothing.](figs/07-en.svg)

The cousins do help him a little, from $15.5$ to $19.2$ per cent, because the marbles sometimes send Oliver to a cousin. But the Baker had named the Doctor, so he hands on nearly all of this help. With twelve cousins, or a hundred, the Doctor stays before him.

The Baker looked at the sum for some time, and then asked what would happen if he named a cousin instead. The answer is that he and this cousin would be a pair like the Misses Plum, and he would win. So the method can still be cheated by a closed group, and those who use it must look for such groups. It also says only who is recommended. A page can be first and wrong.

## The road so far

![Figure 8. From a pile of votes to a list. The jump is the step that makes the answer certain.](figs/08-en.svg)

The paper came out at five in the morning. The Doctor was on the front page and did not like it. At the bottom there was a small poem:

::: {.verse}
**The Recipe for Fame**

| Give each of them an equal share,
| Then let them pass it on with care.
| Each cuts the share in equal parts,
| One for each name, and so it starts.
| If one is silent, share it wide.
| If two keep all the fame inside,
| Take marbles from a bag: on white
| Obey the names, on black take flight.
| Go round again, and round, until
| The numbers in the list stand still.
:::

The printer had wanted to put Alice's drawing beside it, but he had only straight lines in his box, and no arrowheads. So the picture showed who was connected with whom, and not in which direction. A young engineer who bought the paper thought that it was a map of bridges, and was delighted with it. What can one learn from a map that has only places and lines?

## The mathematical secret

> **Link matrix $M$:** if person $j$ names $d_j$ people, column $j$ has $1/d_j$ in the row of each of them and $0$ elsewhere. If $d_j=0$, the whole column is $1/n$.
>
> **Damped matrix:** $G=\alpha M+(1-\alpha)J/n$ with $0<\alpha<1$, where $J$ is the $n\times n$ matrix of ones.
>
> **PageRank:** the only probability vector $\mathbf r$ with $G\mathbf r=\mathbf r$, that is, $\mathbf r=\alpha M\mathbf r+\dfrac{1-\alpha}{n}\mathbf 1$.
>
> **Power method:** $\mathbf r_{k+1}=\alpha M\mathbf r_k+\dfrac{1-\alpha}{n}\mathbf 1$. The sum of all errors after $k$ rounds is at most $\alpha^k$ times the sum of the errors at the start.

The sign $\mathbf 1$ is a column of ones, so the last term gives everybody the same amount. The short formula is right because each row of $J\mathbf r$ is the sum of all the numbers in $\mathbf r$, which is $1$, so $J\mathbf r=\mathbf 1$. In the language of the last chapter, $\mathbf r$ is an eigenvector of $G$ with the eigenvalue $1$, and all the other eigenvalues have a size of at most $\alpha$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Weight of a vote | A half from the Astronomer, a whole from the Doctor | Count who votes as well as how many |
| PageRank as a steady state | The circle with 2, 1, 2, 2 | Make sense of a definition in a circle |
| Random surfer | Oliver in front of a door | See a rank as a share of visits |
| Closed group, silent person, cycle | Two sisters and nine cups of tea | Know where a walk without jumps fails |
| Damping $\alpha$ | A bag with three black marbles | Have one answer from every start |
| Power method | A table whose rows stop changing | Rank millions of pages |

## Think about it

1. Somebody names twenty people. Is this better for each of them than to be named by a person who names only two?
2. In the city with the jump, can anybody have the rank $0$?
3. Why does it not help the Baker if each cousin writes his name a hundred times?

::: {.answers}
**Answers.** 1. That depends on the weight of the person. If both have the same weight, a name on the short list gets ten times as much. But a twentieth of a very large weight can still be more than a half of a small one. 2. No. The black marbles bring at least $(1-\alpha)/n$ to every door. 3. A cousin divides one weight among all the names on his paper. A hundred times the same name is still one weight for one person, and that weight is small, because nobody names the cousin.
:::

## History notes

**A surfer who gets bored.** In 1998 Sergey Brin and Lawrence Page described a search engine for the Web, with at least $24$ million pages in it. They explained the rank of a page with a "random surfer", who is given a page at random and keeps clicking on links, but "eventually gets bored and starts on another random page". The probability that the surfer visits a page is its PageRank. They usually set the damping factor to $0.85$. Oliver's bag with its three black marbles has the same number, and it does the work of the boredom.

*Source: S. Brin and L. Page, "The Anatomy of a Large-Scale Hypertextual Web Search Engine", 1998.*

**Children who choose children.** The circle is older than the Web. In 1949 John R. Seeley thought about a group of children in which each child chooses others. He saw that it is not enough to add up the choices, because this does not say how popular the choosers are. So the popularity of a child had to depend on the popularity of those who chose the child, in an "indefinitely repeated reflection". He wrote this as linear equations and solved them. In 1976 Gabriel Pinski and Francis Narin used the same circle for scientific journals. All of them count votes as Alice does, by the weight of the voter.

*Source: M. Franceschet, "PageRank: Standing on the Shoulders of Giants", arXiv:1002.2858.*
