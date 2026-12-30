---
title: Things That Vanish at the Gate
form: 2
quote: "Found: one black dot. The owner says that it is an umbrella, and that it was much taller this morning."
by: "Lost-property book of Edmund's shop"
---

Oliver wanted his umbrella back. He had stood it upright in front of the gate that makes things flat, he had pushed it through, and on the other side there was a black dot on the white floor.

Edmund said that in thirty years nothing had been lost in his shop. Oliver said that this was true, and that he had seen Nothing being lost there with his own eyes. Edmund offered to sell him the dot at half price.

So Oliver borrowed Edmund's own umbrella, laid it down on the floor before the gate, and pushed again. This one came out unharmed, as long as before and with its handle on. It was the same gate. What does it swallow, and what does it let through?

## A gate that asks two questions

The hall is a room and not a sheet of paper, so an arrow in it needs three numbers: steps to the right, steps forward, and steps up. The flattening gate, which is our $T$ in this tale, writes down the first two and does not ask for the third.

$$T(x,y,z)=(x,y)$$

An arrow always starts at the nail. An umbrella two steps long that lies on the floor with one end at the nail is the arrow $(2,0,0)$. It comes out as $(2,0)$, and nothing is missing. An umbrella that stands upright on the nail is the arrow $(0,0,2)$. All it has is height, and the gate does not ask for height. It comes out as $(0,0)$.

![Figure 1. Two umbrellas of the same length. Lying down it comes through whole, and standing up it leaves only a dot.](figs/01-en.svg)

Alice made a list of all that comes out as the zero vector: a candle on the nail, a flagpole on the nail, a rope that hangs from it down a well, and an umbrella of any length, as long as it stands there exactly upright. The list is the whole upright line through the nail, all arrows $(0,0,z)$. This is the **kernel** of the gate, and it is written $\ker T$. The kernel is everything that goes in and comes out as zero.

Then she turned to the other side and asked what can come out at all. Here it is the whole floor, because the thing that lies at $(x,y)$ comes out at $(x,y)$. All that can come out is called the **image**, $\operatorname{im}T$.

Oliver had supposed that the kernel was a heap behind the gate, and he went to look for his umbrella there. But the kernel is on the side where things go in. It is made of whole umbrellas that have not been pushed yet. Only the image is on the far side.

| | Kernel | Image |
|---|---|---|
| Which side? | Before the gate | After the gate |
| What is in it? | Each arrow that comes out as $\mathbf 0$ | Each arrow that comes out |
| For this gate | The upright line, $(0,0,z)$ | The whole floor, $(x,y)$ |

![Figure 2. The kernel is a line in the room before the gate. The image is the floor behind it.](figs/02-en.svg)

Neither of them is just any heap. If two arrows come out as zero, their sum comes out as $\mathbf 0+\mathbf 0=\mathbf 0$, and if you stretch one of them, you get a stretched zero, which is zero. So you can add and stretch inside the kernel and never leave it. It is a subspace: a line, a plane or a larger flat space through the nail, or the nail alone. The image is one as well. The sum of two things that came out also comes out, if you push the sum. Both reasons use the two rules of tale 6.1, and for a gate that breaks them they fail.

## The cat on the shelf

Three steps to the right of the nail and one step forward stood a tall shelf. Euclid, the black cat of the shop, was asleep on it, five steps up. Below him, on the floor, a mouse was busy with a crumb, and it had good reason to be quiet. A lamp stood on the board between them. None of the three stood on the nail. For a thing that is somewhere else, one takes the arrow from the nail to its place. So the cat is at $(3,1,5)$ and the mouse is at $(3,1,0)$. Oliver pushed the shelf through the gate with everything in it. Cat, lamp and mouse arrived on the same spot, $(3,1)$.

![Figure 3. The cat, the lamp and the mouse have different heights. Behind the gate all three are at (3, 1).](figs/03-en.svg)

::: {.verse}
**The Cat and the Mouse**

| The cat was asleep on the uppermost shelf,
| The mouse on the floor had a crumb to himself.
| The gate took them both without turning a hair
| And set them both down on one spot of one square.
|
| It wrote how far right, and it wrote how far on,
| And the height off the floor was quite suddenly gone.
| So down came the cat to the mouse and the crumb,
| And neither could tell from what height it had come.
:::

How does the cat's place differ from the mouse's? Subtract $(3,1,0)$ from $(3,1,5)$, and you get $(0,0,5)$, an upright arrow. It belongs to the kernel. This is so whenever two things come out alike. If $T(\mathbf u)=T(\mathbf v)$, then $T(\mathbf u-\mathbf v)=T(\mathbf u)-T(\mathbf v)=\mathbf 0$, so their difference vanishes at the gate. And if the difference vanishes, they come out alike.

So the kernel tells you what a gate cannot see. To find everything that lands on the spot $(3,1)$, take one thing that lands there, the mouse for example, and add each arrow of the kernel to it. You get the whole upright line through the mouse.

## Edmund weighs two apples

Edmund had scales with a single pan. He put two apples on it, and the pointer stood at $300$ grams. He weighed them twice, and it stood at $300$ grams again. Now he wanted to know how heavy each of them was.

The scales are a gate too, and we call it $S$. Two numbers go in and one comes out, $S(x,y)=x+y$, and it keeps both rules. Oliver said that $300$ grams for two apples makes $150$ for each, and he was already writing it down. But the pointer says no such thing:

| First apple | Second apple | Pointer | Difference from $(150,150)$ |
|---:|---:|---:|---|
| $150$ | $150$ | $300$ | $(0,0)$ |
| $100$ | $200$ | $300$ | $(-50,50)$ |
| $180$ | $120$ | $300$ | $(30,-30)$ |
| $250$ | $50$ | $300$ | $(100,-100)$ |

Look at the last column. Whatever one apple gains, the other one loses. These changes are the arrows $(t,-t)$, and they are the kernel of the scales, because $t-t=0$. (No apple weighs minus thirty grams. A change may.) So all the answers to $x+y=300$ are one answer plus the kernel:

$$(150,150)+t\,(1,-1)$$

![Figure 4. All pairs with the same reading lie on one street. The streets are parallel to the kernel, and the kernel is the street with the number 0.](figs/04-en.svg)

In the picture each reading has its own street. The scales can tell the streets apart, but not two houses in the same street. Weighing a third time does not help. A second question does. If Edmund takes the first apple away and the pointer goes down to $120$, he knows the second apple, and so he knows both. The two readings together, $(x+y,\ y)$, are a gate whose kernel is only $(0,0)$, for if $y=0$ and $x+y=0$, then $x=0$.

## When nothing is confused, and when nothing is missed

A gate is called **injective** if different things always come out different. For most maps you would have to compare all pairs. For a linear map you need to look at one place only: it is injective exactly when its kernel is $\{\mathbf 0\}$. The reason has two halves. First, let the kernel be $\{\mathbf 0\}$. Two things that come out alike differ by an arrow of the kernel, and the only such arrow is $\mathbf 0$, so they were the same thing. Second, let there be another arrow in the kernel, such as the upright umbrella. It comes out as $\mathbf 0$, and the nail does too. So two different things come out alike, and the gate is not injective.

Note that the kernel is never empty. The nail itself always comes out as the nail. A kernel with nothing but $\mathbf 0$ in it is the smallest there is.

A gate is called **surjective** if everything in the target space can come out, which means that the image is the whole target. The two words are about two sides, so one can hold without the other:

| Gate | Kernel | Injective? | Image | Surjective? |
|---|---|---|---|---|
| Flattening, $(x,y,z)\mapsto(x,y)$ | Upright line | No | Whole floor | Yes |
| Scales, $(x,y)\mapsto x+y$ | Line of $(1,-1)$ | No | All numbers | Yes |
| Drawing laid on the floor, $(x,y)\mapsto(x,y,0)$ | Only $\mathbf 0$ | Yes | The floor, not the room | No |
| Stretching, $(x,y)\mapsto(2x,y)$ | Only $\mathbf 0$ | Yes | Whole plane | Yes |

Only the last gate can be undone for each arrow on its far side. If a gate is not injective, you cannot know what went in. If it is not surjective, there are places on the far side where nothing arrives, and for them there is nothing to give back.

## What a slope forgets

You have met a kernel at school. The gate that takes a curve and gives back its slope at each place is linear. The curves $y=x^2$ and $y=x^2+3$ have the same slope everywhere, $2x$. They are the same hill, once on the ground and once on a table three steps high. The slope does not ask how high the hill stands.

![Figure 5. The same hill twice. At each place both curves have the same slope, and their difference is the constant 3.](figs/05-en.svg)

Two curves with the same slope everywhere differ by something whose slope is zero everywhere, and that is a flat line, a constant. The constants are the kernel. This is why you must write $+C$ when you go back from a slope to a curve: one answer plus the kernel, as with the apples.

An X-ray picture is made by such a gate. Its grey spot says how much the rays met on the whole way through the body, and not how deep it lay. The doctors have the same trouble as Edmund, and they have the same cure: they ask again from another side.

## The road so far

![Figure 6. The whole tale. What differs by an arrow of the kernel comes out at one place, and all these places together are the image.](figs/06-en.svg)

And the umbrella? Nobody can get it back from the dot. A candle makes the same dot, and so does a flagpole. The gate asked two questions, and an upright umbrella is the answer to the third. Oliver paid half price for the dot after all, and Alice wrote on the receipt:

::: {.verse}
**Two Questions for a Gate**

| Two questions ask of every gate.
| The first: what does it confiscate?
| That is the kernel. It is found
| Before the gate, on starting ground.
| The second: what can ever show
| On the far side, where arrows go?
| That is the image, small or wide.
| You find it on the other side.
| And if two things come out the same,
| Their difference bears the kernel's name.
:::

Edmund had been counting on his fingers. Three directions went in at this gate, two came out, and one had vanished. That made three again, and he liked it. For the scales, two went in, one came out, and one had vanished. He fetched a thick account book. Does the sum come out right for every gate?

## The mathematical secret

> **Kernel and image.** For a linear map $T:V\to W$,
>
> $$\ker T=\{\mathbf v\in V: T(\mathbf v)=\mathbf 0\},\qquad \operatorname{im}T=\{T(\mathbf v):\mathbf v\in V\}.$$
>
> The kernel is a subspace of $V$, and the image is a subspace of $W$.
>
> **Injective.** $T$ is injective exactly when $\ker T=\{\mathbf 0\}$. **Surjective.** $T$ is surjective exactly when $\operatorname{im}T=W$.
>
> **All solutions.** If $T(\mathbf x_0)=\mathbf b$, then the solutions of $T(\mathbf x)=\mathbf b$ are exactly the vectors $\mathbf x_0+\mathbf k$ with $\mathbf k\in\ker T$. If $\mathbf b$ is not in the image, there is no solution.

The sign $\in$ means "is in". The curly brackets hold a collection. Read the first one as "all $\mathbf v$ in $V$ for which $T(\mathbf v)$ is zero", with the colon as "for which", and the second one as "all that $T$ makes out of the $\mathbf v$ in $V$".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Kernel | Everything that stands exactly upright | See what a gate cannot see |
| Image | The floor on which all things land | Know which results are possible |
| Same result | Cat and mouse, one above the other | The difference is in the kernel |
| All solutions | One street, parallel to the kernel | One answer gives all of them |
| Injective | Only the nail comes out at the nail | Know what went in |
| Surjective | No spot on the far side stays bare | Know that each equation has an answer |

## Think about it

1. Someone tells you that the only thing which lands on the spot $(5,5)$ behind a linear gate is the arrow $(1,2)$. What do you know about all the other spots?
2. The gate $N(x,y)=(y,0)$ is linear. What is its kernel, and what is its image? What happens if you push an arrow through it twice?
3. Why is there no linear gate whose kernel is the line $y=1$?

::: {.answers}
**Answers.** 1. The things that land on one spot are one of them plus the whole kernel. If there is only one, the kernel is $\{\mathbf 0\}$. So the gate is injective, and no spot gets more than one arrow. Some spots may get none. 2. The kernel is all $(x,0)$, and the image is all $(y,0)$, so it is the same line, once before the gate and once after it. The first push brings each arrow onto this line, and the second push brings the line to zero. 3. The line $y=1$ does not go through $(0,0)$, and a linear gate always sends zero to zero. The line is not a subspace either: $(0,1)+(0,1)=(0,2)$ is not on it.
:::

## History notes

**Asking from many sides.** On an X-ray picture, says the press release for the Nobel Prize in Medicine of 1979, "the dimension of depth is lost", and all the details in the path of the rays lie on top of each other. The prize went to Allan Cormack and Godfrey Hounsfield for computer-assisted tomography. In their method the rays sweep through a thin slice of the body in many directions. A computer then rebuilds the slice, by solving a large number of equations with as many unknowns. One direction alone has a large kernel. The more directions are asked, the smaller the kernel of all of them together becomes.

*Source: "The Nobel Prize in Physiology or Medicine 1979", press release, 11 October 1979, NobelPrize.org.*

**Two kernels in one language.** Kernel is an old word for the seed inside a nut. In 1903 Ivar Fredholm used the French word for it, *noyau*, for something else: a function that stands under the integral sign in a certain kind of equation. David Hilbert wrote *Kern* in German a year later. The kernel of this tale seems to have no connection with theirs. Lev Pontrjagin used it in 1931 in algebra, and a later English translation of his book says that it is the set of all elements "which go into the identity". The identity is the element that changes nothing. When arrows are added, that is $\mathbf 0$.

*Source: Jeff Miller and others, "Earliest Known Uses of Some of the Words of Mathematics (K)", MacTutor History of Mathematics Archive.*
