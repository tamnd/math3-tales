---
title: Five Hundred and Forty Litres
form: 2
quote: "We confirm your order and ask for a little patience with the second bottle."
by: "Edmund & Sons, by return of post"
---

The order for forty-six million six hundred and fifty-six thousand bottles was already in the post when Alice asked what it was for.

It was for a spring. Oliver was going to sell its water, one litre a bottle, and he had calculated how many bottles one needs for one day. Nobody had seen the spring. It had to lie in the land behind the hut. This land belongs to the cranes, and from spring to autumn nobody may go in, neither the stream warden nor anybody else. But round its rim stand eight stones, and at each of them a stream crosses the rim. The warden had written down how much water each stream carries.

| Stone | Litres per second, out is plus | Stone | Litres per second, out is plus |
|---:|---:|---:|---:|
| 1 | $+100$ | 5 | $+150$ |
| 2 | $+80$ | 6 | $+70$ |
| 3 | $-60$ | 7 | $+60$ |
| 4 | $+90$ | 8 | $+50$ |

![Figure 1. The land of the cranes, seen from above. The numbers count litres per second. Only at stone 3 does water flow in.](figs/01-en.svg)

Together $540$ litres a second go out. A day has $86{,}400$ seconds, and $540\cdot86{,}400=46{,}656{,}000$. Up to this point nothing was wrong.

## What the rim knows

Does $540$ mean that there are springs inside with $540$ litres? The box in the pond gave just as much as arose inside it. But we had said one thing there in passing: the amount of water inside did not change. Who has looked whether that is so here?

The water that goes out may also have been there before. Suppose that somewhere in the land there lies a lake of one square kilometre, and nothing springs up anywhere. Then the lake has to give $540$ litres a second. In one day that is $46{,}656$ cubic metres, and its surface falls by about $4.7$ centimetres. Nobody at the rim would notice it. We leave out rain and damp air here. Both belong in a real account.

| Springs, litres per second | Holes that swallow water | Change of the water inside | Out at the rim |
|---:|---:|---:|---:|
| $540$ | $0$ | $0$ | $540$ |
| $0$ | $0$ | $-540$ | $540$ |
| $900$ | $360$ | $0$ | $540$ |
| $340$ | $0$ | $-200$ | $540$ |

![Figure 2. Three lands with the same rim. Blue dots are springs, the orange dot is a hole that swallows water, and the lake in the middle land is falling.](figs/02-en.svg)

All four stories fit the eight numbers, and there are many more that fit. What does hold in each of them is a balance:

$$\text{springs}-\text{change inside}=\text{out at the rim},$$

where holes count as springs with a minus. If the change is $0$, all the $540$ litres come from springs, or rather from springs minus holes. It can be one spring or a thousand, and the rim does not say where they are.

Oliver went to look for the receipt of the post office.

## From a whole land to one place

The balance was made for a whole land. It holds as well for each meadow in it and for each box of water, if one measures at its own skin. And this is much more, because there are so many boxes. What does it say if the boxes become small?

We follow a stuff, for example water. Three things must be known at each place. Let $c$ be how much of the stuff there is in one cubic metre. Let the arrow $\mathbf J$ show where it moves and how much of it passes through one square metre in one second. Let $s$ be how much of it is made in one cubic metre in one second. In a cubic metre of water there are $1000$ litres. If the water flows east with half a metre a second, $500$ litres go through each square metre in one second, and $\mathbf J=(500,0,0)$. In the box the amount changes at the rate $\iiint\frac{\partial c}{\partial t}\,dV$, where $t$ is the time. Through the skin goes the flux of $\mathbf J$, and by Gauss this is $\iiint\operatorname{div}\mathbf J\,dV$. So the balance says that for each box

$$\iiint\Bigl(\frac{\partial c}{\partial t}+\operatorname{div}\mathbf J-s\Bigr)\,dV=0.$$

A sum of $0$ may hide much. In a land with a spring and a hole it is $0$ too, if both are equally strong. But now it is $0$ for every box. Suppose that the bracket had the value $0.2$ at some place. If it is continuous, it is larger than $0.1$ in a whole small box round this place. The integral over this box would then be more than $0.1$ times its volume, and that is not $0$. In the same way it cannot be negative anywhere. So it is $0$ at every place:

$$\frac{\partial c}{\partial t}+\operatorname{div}\mathbf J=s.$$

![Figure 3. If the bracket is 0.2 at one place, it is above 0.1 in a small box round it. Then the sum over the box cannot be 0.](figs/03-en.svg)

This is called the **continuity equation**, and where nothing is made, so for $s=0$, it is a conservation law. For water one can go a step further. Water can hardly be pressed together, so $c$ is almost constant. With the velocity $\mathbf u$ the arrow is $\mathbf J=c\,\mathbf u$, and where no spring is, there remains $\operatorname{div}\mathbf u=0$.

::: {.verse}
**What the Rim Can Tell**

| Eight streams go by the stones all day,
|     The warden counts them all.
| From where they come she cannot say,
|     From springs, or lakes that fall.
|
| A crane stands somewhere in the reeds
|     And hears the water run.
| It knows, perhaps, the place that feeds
|     The streams, and tells no one.
:::

## Heat in a wall

While the bottles were on their way, it rained. The warden's stove stands at a thick wall. Outside, under the roof, Euclid lay against the same wall and waited for it to become warm. Near the stove the wall had $80$ degrees, in the middle $30$, and at the cat $10$. What will the middle do in the next minute?

Heat moves from warm to cold, and the more so the larger the difference is. Say that it is one unit for each degree. Then the middle gets $50$ units from the side of the stove and gives $20$ units to the other side. It keeps $30$, and so it becomes warmer. One can write the calculation as $10-2\cdot30+80=30$: the two neighbours minus twice the middle. At $45$ degrees it would be $0$, and the middle would stay as it is.

![Figure 4. Three places in the wall. The middle gets more than it gives.](figs/04-en.svg)

In space this is a balance as before. The heat in one cubic metre is $c=\kappa T$, where $T$ is the temperature. The number $\kappa$ says how much heat a cubic metre of this stone needs to become one degree warmer. The arrow of the heat is $\mathbf J=-k\nabla T$. It points down the hill of temperature, hence the minus, and the number $k$ says how easily the stone lets heat pass. With $s=0$ the equation becomes

$$\kappa\,\frac{\partial T}{\partial t}=k\,\operatorname{div}\nabla T=k\,\Bigl(\frac{\partial^2T}{\partial x^2}+\frac{\partial^2T}{\partial y^2}+\frac{\partial^2T}{\partial z^2}\Bigr).$$

This is the **heat equation**. The bracket is written $\Delta T$ and is called the Laplacian.

It is the calculation with the three places, for small steps. If the places lie $h$ metres apart, the temperature falls by the difference divided by $h$ for each metre, and what the middle keeps is shared out over a layer $h$ thick. So one divides by $h$ twice. Try it with $T=x^3$ at $x=2$ and with $h=0.1$. The neighbours have $1.9^3=6.859$ and $2.1^3=9.261$, the middle has $8$, and

$$\frac{6.859-2\cdot8+9.261}{0.1^2}=\frac{0.12}{0.01}=12.$$

The second derivative of $x^3$ is $6x$, and at $x=2$ this is $12$ too. That heat follows this arrow is not a theorem. It was found by measuring.

## How a heavy ball pulls

It was still raining, and Oliver was digging, for the time being on paper. Nobody may enter the land of the cranes, but nobody had said anything about the way below it. His shaft went down halfway to the middle of the Earth. How heavy would he be down there?

Let us begin with one point. The pull of one point with the mass $M$ goes straight towards it, and it has the strength $M/r^2$ if one chooses the units for it. It is like the light of the candle, only in the opposite direction. So its flux out through each skin round the point is $-4\pi M$, and $0$ if the point is outside.

A ball consists of very many points, and their pulls add up. The flux through a skin is then $-4\pi$ times the whole mass inside it. Now the ball looks the same from all sides. So the pull points to the middle, and at the distance $r$ it has the same strength $g$ everywhere. Counted outwards this is $-g$. The globe with the radius $r$ has the area $4\pi r^2$. So for a globe round the whole ball

$$-g\cdot4\pi r^2=-4\pi M,\qquad g=\frac M{r^2}.$$

From outside the ball pulls as if its whole mass sat in the middle, and we did not have to add up the pulls of all its points.

Now Oliver's shaft. Let the ball have the radius $a$, and let him sit halfway to the middle. The globe through this place has the radius $\frac a2$, and it runs right through the mass. About a point that lies on the skin itself, the last tale said nothing. So think of a thin shell taken out of the ball, just where the globe runs. Then no mass lies on the globe, and what is outside it gives $0$. The thinner the shell, the less it can add to the pull. That one may let it shrink to nothing, we take on trust.

So only the mass nearer to the middle counts. In an even ball, one that is equally heavy at all places, that is $\frac18$ of the mass. The distance is half as large, which would make the pull four times as strong. So in an even ball Oliver would feel $\frac18\cdot4=\frac12$ of the pull on the surface. The Earth is not even. It is heavier near its middle, and for it one needs other numbers.

| Distance from the middle | Mass nearer to the middle | Pull |
|---:|---:|---:|
| $\frac a2$ | $\frac18M$ | $\frac12$ |
| $a$ | $M$ | $1$ |
| $2a$ | $M$ | $\frac14$ |
| $3a$ | $M$ | $\frac19$ |

![Figure 5. The pull of an even ball. Inside it grows evenly with the distance, and outside it falls like one divided by the square. The pull on the surface is taken as 1.](figs/05-en.svg)

## The road so far

![Figure 6. From eight stones to one equation for each place.](figs/06-en.svg)

On the third day the rain stopped, and a parcel came from Edmund & Sons. It contained one bottle. Oliver filled it at stone 5, and the warden drank to the health of the cranes. What is in their land we do not know. On the slope beside the path somebody had stuck pinwheels into the grass, one of them at a place where the wind was quite strong. It did not turn. Can one see from a field where it comes from?

## The mathematical secret

> **The balance in space:** let $c$ be the amount per volume, $\mathbf J$ its flux per area and time, and $s$ what is made per volume and time. Let $c$ and $\mathbf J$ have continuous first partial derivatives, and let $s$ be continuous. The balance holds for every box exactly if at every place $$\frac{\partial c}{\partial t}+\operatorname{div}\mathbf J=s.$$
>
> **Why one may go to the places:** if $g$ is continuous and $\iiint_Qg\,dV=0$ for every box $Q$, then $g=0$ everywhere.
>
> **Heat:** with $c=\kappa T$, $\mathbf J=-k\nabla T$, $s=0$ and a $T$ with continuous second partial derivatives it becomes $\kappa\,\dfrac{\partial T}{\partial t}=k\,\Delta T$.
>
> **Pull (Gauss's law):** the flux of the pull out through a closed skin is $-4\pi$ times the mass inside it. For a ball that is equally heavy on each thin shell, only the mass nearer to the middle pulls.

The sign $\partial c/\partial t$ is the rate of change at a fixed place. For electric charges the same law holds with $+4\pi$ in place of $-4\pi$, because equal charges push each other away. Two steps we have taken on trust. One may take the rate of change under the integral sign, and for a continuous $\partial c/\partial t$ on a closed box this is allowed. And the law of the pull holds for mass that is spread out evenly, also if the skin runs through it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Springs minus change is out | The lake that falls | Not to take every outflow for a spring |
| The rim knows a sum | Four stories for eight numbers | Know what a measurement at the edge cannot say |
| Every small box | The place with $0.2$ | Come from a whole land to one place |
| Neighbours minus twice the middle | The wall behind the stove | Read the Laplacian |
| Only the mass inside counts | The globe round the ball | Find the pull without adding |

## Think about it

1. At the end of summer somebody measures again. Now $300$ litres a second go out, and the water inside grows by $50$ litres a second. How much do springs minus holes give?
2. Four places in a row in a wall have the temperatures $20$, $40$, $60$ and $80$ degrees. The two at the ends are held at $20$ and $80$. What happens to the two places in the middle? Does heat flow?
3. A ball is hollow, and its shell is equally thick everywhere. How strongly does it pull a fly that sits in the hollow?

::: {.answers}
**Answers.** 1. Springs minus change is out, so springs minus holes are $300+50=350$ litres a second. 2. For both the neighbours minus twice the middle give $0$, for example $20-80+60=0$. So the temperatures stay. Heat flows all the same, $20$ units through each place, and as much comes as goes. 3. Not at all. Each globe in the hollow has no mass inside, so $g\cdot4\pi r^2=0$. The pulls of all parts of the shell cancel each other.
:::

## History notes

**Fifteen years for a book on heat.** Joseph Fourier was prefect in Grenoble, where he had swamps drained and a road built. There he also studied how heat spreads in solid bodies. His memoir was read in Paris on 21 December 1807, and Lagrange and Laplace were not convinced. In 1811 the Institute in Paris made the question the subject of a prize. There was only one other entry. Fourier won, but the report still found something missing in the rigour. His book, the "Analytical Theory of Heat", came out in 1822.

*Source: J. J. O'Connor and E. F. Robertson, "Jean Baptiste Joseph Fourier", MacTutor History of Mathematics.*
