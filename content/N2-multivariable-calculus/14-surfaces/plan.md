# Plan: Tents for Three Hundred

N2, Chapter 14, sections 14.1 to 14.6 and the workshop. This page is for writers. The place is a meadow where a feast for three hundred guests is to be held on Saturday evening. The guest is Nell the sailmaker. She trusts a thing when she can put her finger on it, so each formula of the chapter begins with a patch of cloth and a pole.

The question of the chapter: how does one measure a bent skin, and how much goes through it, if nobody can lay it flat? The answer: give each spot two numbers, replace the cloth near the spot by a small flat board, and let one pole, square to the board, carry the size, the lean and the side. Then add up.

Each tale has its day. Monday is 14.1, Saturday is 14.6, and on Sunday the workshop tidies up.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 14.1 Parametrized surfaces | A rule $\mathbf r(u,v)$ gives a place in space for two numbers | A place in space always needs three | Oliver holds the patch and has lost the tent |
| 14.1 | If one number is held still, the other draws a thread. The two arrows $\mathbf r_u$, $\mathbf r_v$ lie along the threads | One thread says how the cloth runs | The two threads through the patch at $(2,2)$ |
| 14.1 | If the two arrows do not lie on one line, there is a board (a regular point). If they do, the recipe fails, and one must look in another way | Each rule with two numbers is a surface | The bad spot at the top of the ball tent belongs to the names, the tip of the hat belongs to the hat |
| 14.1 | Ball, tyre and hat need two turns, or a turn and a length | Each surface is a height over the ground | The ball tent, the tyre, the hat |
| 14.2 Normal vectors | $\mathbf r_u\times\mathbf r_v$ is square to both threads, and its length is the area of the board | The pole stands straight up | The pole on the wet cloth |
| 14.2 | For a height $f$ the pole is $(-f_x,-f_y,1)$ | | The poles of the big tent are $(u,v,1)$ |
| 14.2 | The gradient of a condition gives the same line, and only the length differs | Two ways must give the same arrow | The hedgehog with its quills |
| 14.3 Surface area | The area is the sum of the lengths of the poles | The shadow on the ground is enough | The cloth merchant wants to sell 28.27 square metres, and 64.1 are needed |
| 14.3 | Ball $4\pi a^2$, and a slice depends on its height only | The slice at the middle needs the most cloth | Two slices of the ball tent |
| 14.3 | Small triangles with their corners on the surface can give a wrong area | To touch everywhere is enough | The paper lantern of Oliver, which gets larger and larger |
| 14.4 Surface integrals | Weight times area, added up: $\iint f\,dS$ | The average over the ground is the average over the cloth | The wet sail, which is wetter above |
| 14.4 | Balance point of a skin, and of a solid | They are at the same height | The lamp shade and the pudding of the cook |
| 14.5 Orientation and flux | Only the part of the wind along the pole goes through | Wind times area | The net in the wind |
| 14.5 | The side is a choice, and it gives the sign | In and out are in the nature of the cloth | The labels OUT |
| 14.5 | For a closed skin: out minus in | The bent shape makes it larger | Wind through the whole tent, rain on the roof |
| 14.5 | A band with a half twist has no side to choose | Each cloth has two sides | The sash of Professor Abel |
| 14.6 Change of parameters | The pole of the new book is the old one times $ad-bc$ | Other numbers, another tent | Two tailors at breakfast |
| 14.6 | In the area the size of the determinant drops out, in the flux its sign stays | The sign can be forgotten | Oliver sews 150 labels inside |
| 14.6 | At the bad spots one cuts out a small piece and lets it shrink | One bad spot spoils the area | The top of the ball tent and the edge of the half ball |

## The scenes and the endings

| Tale | Day | Way in | Odd event |
| --- | --- | --- | --- |
| 14.1 | Monday | Oliver sews a patch onto nothing at all | He loses a tent while he holds on to a part of it |
| 14.2 | Tuesday | The Friends of the Hedgehog order a tent | The hedgehog looks like a hairbrush |
| 14.3 | Wednesday | Nell complains about a bill that is too small | A lantern needs more paper, the finer one folds it |
| 14.4 | Thursday | The cook accuses Oliver of soup | The cook hangs a lamp that stays where one turns it |
| 14.5 | Friday | Three hundred labels with the word OUT | A sash on which the label comes back on the other side |
| 14.6 | Saturday | A second tailor at breakfast | Two books for one tent, and both are right |
| Workshop | Sunday | The board of lost things | Half of the wind at an angle that few people guess |

Each tale ends with the question of the next one. The workshop ends at the net on a hoop: what does the edge of the net know about the water that goes through it? That is the door to Chapter 15.

## What the tales share

- The unit is one metre. The first number is east, the second north, the third up.
- The big tent is $\mathbf r(u,v)=(u,v,4.5-\frac12(u^2+v^2))$ over the disc of radius 3. The patch is at $(2,2)$, at the height 0.5, and its pole is $(2,2,1)$ with the length 3.
- The ball tent has the radius 2. On each ball $\varphi$ is the tilt from straight up and $\theta$ the turn from east, and $\varphi$ is the first number. Then the pole points outward. In puzzle 4 of the workshop it is turned over on purpose.
- The wind is $(2,0,0)$, the same in 14.5 and in the workshop.
- Right hand rule: $\mathbf r_u\times\mathbf r_v$, in this order. If the order changes, the sign changes.
- Colours: the thread along which $u$ grows is orange (it has a fixed $v$), the one along which $v$ grows is blue, the pole is green. The helpers `space.py` and `round.py` in this folder draw boards, poles and shaded balls for all the tales.
- What is taken on trust, and the tales say so: the right hand rule (14.2), that the sums with the boards settle down, and that triangles whose poles approach the poles of the surface give the right area (14.3, 14.4), that the middle of a triangle lies two thirds of the way from a corner, and that a skin balances at its average height, which is a law of physics (14.4), that a smooth closed skin has an inside and an outside (14.5), and that two regular books of one surface are joined by a change of numbers (14.6).
