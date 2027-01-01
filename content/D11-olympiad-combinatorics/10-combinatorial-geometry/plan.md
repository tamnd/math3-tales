# Plan: Nails and String

D11, Chapter 10, sections 10.1 to 10.5 and the workshop. This page is for writers. The place is the old shooting gallery on the pier, where nobody shoots any more: a wall of planks with nails, string, a plan of a crooked room, and boards that lie on trestles. The guest is Hadrisk, a woman, the keeper of the wall. She measures nothing and points at everything with a piece of string. In Vietnamese she is "bà Hadrisk" and says "ta" to the children.

The question of the chapter: the place of each nail counts now, so what can one say without a ruler? The answer: left or right of a line, inside or outside of a triangle, and a count of nails. No length and no angle is ever needed.

## What stays the same

- The wall has seven nails, no three in one line: A (0, 1), B (3, 0), C (9, 1), D (7, 6), E (2, 5), F (4, 3), G (7, 3). They are data in `wall.py`, and each tale that uses them takes them from there.
- Hadrisk owns eleven balls of string and no ruler, from 10.1 to 10.5.
- In Vietnamese the place is "gian bắn súng cũ" at the fair on the pier ("cầu cảng"), Alice is "cô bé", a cut of the saw is "nhát cưa", and the cloth is "mảnh vải". A corner of a figure is "góc" in the story and "đỉnh" only in the secret.
- A wrong try is not thrown away. Hadrisk writes on a note where it broke and pins the note to the wall.
- "No three in one line" holds in 10.1, 10.2 and 10.3. It does not hold in 10.4 and 10.5, where the nails are corners of a figure or points of a grid.
- In the pictures of 10.2 an iron nail is a rusty square and a copper nail is a green circle, so the colour is never the only difference.
- Failed trials prove nothing. 10.1 says so, and no other tale of the chapter says it again.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 10.1 Convex hull | The tight string round the nails is the edge of the convex hull, and the nails that it touches are the corners | "Outside" means farthest left, farthest right, highest and lowest | Hadrisk wants to hang a cloth over seven nails. Oliver's four directions miss E |
| 10.1 | One line with all other nails on one side says yes | One must look from each direction | Alice leans her head, then a second string lies over E |
| 10.1 | One triangle of three other nails says no, for all lines at once | Many lines that fail are enough for a no | Eleven lines through G, then the triangle ACD |
| 10.1 | Each nail has exactly one of the two answers | A nail can be silent in both tests | Two strings from A cut the inside into three triangles |
| 10.1 | One walks round the hull with the question "left or right?" | One needs angles | The string is held at A and turned to B, C, D, E |
| 10.1 | It gives nothing about the nails inside | The string knows all nails | G moves by one square, and the string stays |
| 10.2 Lines between colours | The question "how many are always enough" has two halves: a way for each board, and one board that needs so many | One good board answers the question | A man with a long saw wants to know the number of cuts before he sees the board |
| 10.2 | One cut can free an iron nail only if the nail is a corner of the hull | One cut for each iron nail is enough | Two boards, and the second one has both iron nails inside |
| 10.2 | Two nails of one kind lie in a lane between two parallel cuts, because no third nail is on their line | Each nail needs two cuts of its own | Four cuts become two |
| 10.2 | The kind changes four times along the string, and a cut meets the string at most twice | Perhaps a clever cut does it alone | The walk along the string of the first board |
| 10.2 | For an odd number of iron nails the hull gives a nail, or two neighbours, that one cut takes away | Pairs are always possible | Three iron nails and four copper ones |
| 10.2 | The count of changes gives only "at least" | No change means no cut | The second board has no change at all |
| 10.3 The turning line | A line turns about one nail until it meets the next one, and then it turns about that one | A line can turn only about one point | Five nails with bells, and a long string between Alice and Oliver |
| 10.3 | A start with all nails on one side goes only round the hull | Each start rings each bell | F stays silent |
| 10.3 | The number of nails to the left is the same just before and just after a change of the nail | The count jumps, because the nails change their sides | The change from F to B, in three pictures |
| 10.3 | In each direction there is exactly one line through a nail with two nails on each side | There can be several | A string that is moved across the board without turning |
| 10.3 | So in each half turn each nail has its turn | One must follow each path to know it | Each nail finds its own direction |
| 10.4 Triangulation | A polygon with n corners falls into n − 2 triangles by n − 3 diagonals, and there is always a diagonal | A dent can make it impossible | The plan of a store room with twelve corners |
| 10.4 | The corners take three colours so that each triangle has all three, and the reason is the cut along one string | One must try all colourings | Three pots of paint |
| 10.4 | The rarest colour has at most one third of the corners, and its corners light the room | A lamp at each third corner does it | Oliver's count round the wall |
| 10.4 | The comb needs four, because no lamp sees two tips | Four is a weakness of the method | The room with four teeth |
| 10.4 | The rule gives a number that always is enough, and not the fewest for a given room | The rule finds the best places | A round room with twelve corners |
| 10.5 Lattice polygons | Area = nails inside + half of the nails on the edge − 1 | The area is the number of nails inside | Patches of cloth on a grid of nails |
| 10.5 | If two figures are joined along an edge, the rule stays right. Nails on the common edge become inside, and the two ends account for the −1 | Nails on the common edge are lost or counted twice | Two patches with a common seam, counted by hand |
| 10.5 | Rectangles, right triangles, all triangles, all polygons | One example is enough | The rule goes from figure to figure |
| 10.5 | In space no such rule exists | One more dimension needs only one more term | Four nails as a tent, with the volumes 1/6, 1/3 and 5/6 |

## The doors

- From Chapter 9: the posts could stand anywhere, and only the ropes counted. What changes when the place of each nail counts too?
- 10.1 to 10.2: how many straight cuts part two iron nails from three copper ones?
- 10.2 to 10.3: can one string that turns ring each bell again and again?
- 10.3 to 10.4: how many lamps does a room with twelve corners need?
- 10.4 to 10.5: how does one find the area of a cloth without a ruler?
- To Chapter 11: four lamps are always enough, and one room needs four. How does one find such a room, and who builds it?
