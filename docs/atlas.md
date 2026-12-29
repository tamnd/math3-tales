# The atlas

This page is made by a program. Do not edit it. Change `world/places.tsv` and run `uv run tools/tales.py atlas`.

Each of the 302 volumes in the roadmap of the handbook has a place in the world of the tales. A track goes from a volume to each volume that needs it. There are 598 tracks, and 238 of them cross from one land to another. No train runs on a track that is not in the roadmap.

The first sight is the first odd thing that a traveller sees at the place. It is a proposal for the writer of the volume. The writer checks it against the handbook before the first tale uses it.

| Land | Shelf | Stations | What it is |
| --- | --- | --- | --- |
| Red Roof Village | S | 24 | The village by the sea with the white lighthouse. Professor Abel lives here. |
| The Kingdom of Why | F | 25 | The land of reasons and exact words. |
| The Valley of Engines | A | 33 | The land of machines, moves and symmetries. Vectoria is the town at its gate. |
| The Long River | N | 52 | The land of nearness without an end. The river rises at N1, crosses the mountains of N2 and ends in the ocean of N7. |
| The Land without Rulers | G | 44 | The land of shape. Its capital is Topolia. |
| The Bell Hills | T | 22 | The land of whole numbers. There is a bell on each hill, and people listen for the bells that ring together. |
| The Archipelago of Bridges | D | 26 | The land of separate things: islands, guests, roads and games. |
| The Kingdom of Chance | P | 19 | The land of what we can expect from things that we cannot know. |
| The Workshop Quarter | C | 42 | The land where ideas are put to work, and where an answer has a cost. |
| The Frontier of Fog | X | 15 | The land whose maps are not finished. Each tale here gives the date of its map. |

The stations with the most departures are G5 (13), A2 (11), N11 (11), P3 (11), A10 (10), N7 (10), G1 (10), G4 (10), G14 (10), P4 (10), N5 (9), N2 (8).

## Red Roof Village

| Station | Volume | Place | Level | First sight | Tracks from | Tracks to |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | Numbers to 100 | The Landing | elementary | Boats come home and wait to be counted | the start | S2 |
| S2 | Adding and Subtracting | Two Baskets Lane | elementary | Apples move from one basket to the other, and the number of apples stays | S1 | S3 |
| S3 | Multiplying and Dividing | The Egg Market | elementary | Everything stands in rows, and a row can become a column | S2 | S4 |
| S4 | Big Numbers | The Lighthouse Stairs | elementary | Ten steps make a turn, ten turns make a floor | S3 | S5 |
| S5 | Fractions | The Cake Shop | elementary | One cake, many knives, and an argument about who got more | S4 | S6 |
| S6 | Decimals and Percent | The Penny Bridge | elementary | The toll is counted in tenths and hundredths | S5 | S7 |
| S7 | Shapes, Area and Volume | The Tile Yard | elementary | Floors, boxes and biscuits, and which shape fits back on itself | S6 | S8 |
| S8 | Patterns, Rules and Data | The Fence Painters' Street | elementary | A pattern runs along the fence, and somebody must say what comes next | S7 | S9, S10 |
| S9 | Ratio and Rate | The Syrup Mill | middle | Two parts to five, in a cup or in a barrel | S8 | S11, S13 |
| S10 | Integers and Rational Numbers | The Frost Cellar | middle | The stairs go on below zero | S8 | S11 |
| S11 | Expressions and Equations | The Shop of Closed Boxes | middle | A box on the scales has a letter on it and a number in it | S9, S10 | S12 |
| S12 | Geometry and Transformations | The Mapmaker's Attic | middle | Maps slide, turn and flip, and one pin sometimes stays put | S11 | S14 |
| S13 | Data and Chance | The Weather Porch | middle | Every morning is written down, and every evening somebody bets | S9 | S14 |
| S14 | Linear Functions | The Long Ramp | middle | It rises by the same amount at each step | S12, S13 | S15 |
| S15 | Polynomials and Quadratic Equations | The Fountain Square | high | Each jet of water draws the same family of curves | S14 | S16, S17 |
| S16 | Euclidean Geometry | The Surveyor's Garden | high | A string, two pegs, and reasons for everything | S15 | S19 |
| S17 | Functions and Graphs | The Lift House | high | You press a button and one floor answers, always the same one | S15 | S18, S19 |
| S18 | Exponentials and Logarithms | The Bread Room | high | The dough doubles, and somebody asks when it began | S17 | S20 |
| S19 | Trigonometry | The Tide Wheel | high | A wheel turns and its shadow goes up and down | S16, S17 | S23 |
| S20 | Sequences and Series | The Endless Staircase | high | The steps get smaller, and the top is nearer than you think | S18 | S21, S23 |
| S21 | Counting and Probability | The Masked Ball | high | How many ways to dress, and who meets whom | S20 | S22, S24 |
| S22 | Statistics | The Counting House of Guesses | high | A spoon of soup speaks for the pot | S21 | no track yet |
| S23 | Vectors and Complex Numbers | The Harbour Compass | high | An arrow and a turn, written as one number | S19, S20 | S24 |
| S24 | Precalculus | The Railway Station | high | All the school streets end here, and two trains wait | S21, S23 | F1, A1, G24 |

## The Kingdom of Why

| Station | Volume | Place | Level | First sight | Tracks from | Tracks to |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Proofs | The Kingdom of Why | undergraduate | A gate opens only for a reason | S24 | F2, F3, F4, A3, N1, T1, D1 |
| F2 | Logic | The Court of Exact Words | undergraduate | The judge hears what was said and not what was meant | F1 | F5, F7, F8, F9, F10, A14 |
| F3 | Set Theory | The Hotel without End | undergraduate | It is full, and there is always a room | F1 | F8, F13, G1 |
| F4 | Formal Mathematics | The Clockwork Notary | undergraduate | It signs nothing that it has not checked itself | F1, A1 | F7 |
| F5 | Computability | The Tireless Clerk | undergraduate | It follows any list of orders, and nobody can say if it will stop | F2 | F13, F15, F21, D14 |
| F6 | Category Theory | The Town of Arrows between Things | undergraduate | Nobody has a face, and all are known by their roads | A4, G1 | F10, F14, F15, A10, G13 |
| F7 | Type Theory | The Lock and Label Works | undergraduate | No pipe joins another unless the labels agree | F2, F4 | F11, F13, F24 |
| F8 | Model Theory | The Twin Kingdoms | graduate | Two lands obey the same laws and are not the same land | F2, F3, A5 | F18, F19 |
| F9 | Forcing | The Valley of Added Truths | graduate | A new thing arrives, and the old laws still hold | F2, G1 | F16, F17, G43 |
| F10 | Topos Theory | The Province of Local Truth | graduate | What is true depends on where you stand, in an orderly way | F2, F6 | F23 |
| F11 | Homotopy Type Theory | The Path Makers' Guild | graduate | To say that two things are the same is to show a path | F7, G5 | F23 |
| F12 | History of Mathematics | The Old Archive | graduate | Letters, mistakes and dates, with sources | A5, N5, G2 | F15 |
| F13 | Proof Theory | The Ladder of Proofs | graduate | How strong is a proof, and how high must it climb | F3, F5, F7 | F20, F22 |
| F14 | Monoidal Categories | The String Workshop | graduate | Diagrams of strings are pulled straight, and the sum does not change | F6, A8 | F25, A11 |
| F15 | History of Modern Mathematics | The New Archive | research | The shelves of the last two hundred years, and some are still wet | F12, F5, F6 | no track yet |
| F16 | Large Cardinals and Inner Models | The Towers That Outgrow Every List | research | Each tower sees all the smaller ones | F9 | no track yet |
| F17 | Descriptive Set Theory and Borel Combinatorics | The Library of Describable Sets | research | Every set here comes with instructions for its making | F9, D3, N16 | no track yet |
| F18 | O-Minimality and Diophantine Geometry | The Tame Coast | research | Every shape here has finitely many pieces | F8, G7, T7 | no track yet |
| F19 | Stability and Neostability | The Country of Few Kinds | research | It counts how many kinds of people a law allows | F8, D7 | no track yet |
| F20 | Reverse Mathematics | The Scales of Axioms | research | Which law did this theorem need, no more and no less | F13, G1 | no track yet |
| F21 | Algorithmic Randomness | The Coin That No One Can Predict | research | A list of heads and tails that has no pattern to sell | F5, P3 | no track yet |
| F22 | Proof Mining | The Mine under the Proofs | research | Old proofs are dug, and numbers come out | F13, N7 | no track yet |
| F23 | Univalent Foundations | The New Ground Floor | research | A house is lifted, and another foundation is put under it | F10, F11, G10 | no track yet |
| F24 | Large-Scale Formalization | The Great Copying Hall | research | The library is rewritten in a hand that a machine can check | F7, A10 | X13 |
| F25 | Tensor Categories | The Loom of Fusion | research | Two threads meet, and the ways to meet are counted | F14, A9 | X7 |

## The Valley of Engines

| Station | Volume | Place | Level | First sight | Tracks from | Tracks to |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | Linear Algebra | The Land of Arrows | undergraduate | Vectoria, where every machine moves arrows | S24 | F4, A2, A3, N2, D2, D3 |
| A2 | Advanced Linear Algebra | The Invisible Dimensions | undergraduate | Machines that no one can see whole, taken apart into blocks | A1, N1 | A4, A6, A17, N4, N7, G2, G3, G4, P2, C1, C4 |
| A3 | Groups | The Dance of Symmetries | undergraduate | Each step can be undone, and two steps make a step | F1, A1 | A4, G2, D8 |
| A4 | Rings | The Twin Mills of Plus and Times | undergraduate | Sums and products live in one house and keep its rules | A2, A3 | F6, A5, A6, A14, G5 |
| A5 | Galois Theory | The Duel at Dawn | undergraduate | Which equations can be opened, and what their hidden dancers say | A4 | F8, F12, A7, T4, D5 |
| A6 | Modules | The Arrow Workshops without Division | undergraduate | Arrows are for sale, but nobody can halve one | A2, A4 | A7, A8, A9, A10, A18 |
| A7 | Commutative Algebra | The Garden of Common Zeros | undergraduate | Each curve in the garden has a ring that remembers it | A5, A6 | A13, A16, N15, G7, G25, T2 |
| A8 | Representations of Finite Groups | The Theatre of Masks | undergraduate | A group is known by the parts that it can play | A6 | F14, A15, D6, X15 |
| A9 | Lie Algebras | The Quiet Turns | undergraduate | Turns so small that they add, almost | A6 | F25, A11, A19, A20, A28, G12, C14 |
| A10 | Homological Algebra | The Repair Yard of Broken Sequences | graduate | What fails to fit is measured and kept | A6, F6 | F24, A11, A16, A19, N15, G10, G14, G32, T6, X6 |
| A11 | Algebraic Groups | The Shapes That Multiply | graduate | A garden that is also a dance | A9, A10, G7, F14 | A12, A21, A26, A31, G23, G30 |
| A12 | Geometric Representation Theory | The Stage behind the Garden | research | The actors live on the shapes that they came from | A11, G14 | X4, X11, X12 |
| A13 | Algebraic K-Theory | The Exchange of Receipts | graduate | Things are traded for symbols until only the balance is left | A7, G10 | A33, X9 |
| A14 | Lattices and Universal Algebra | The Upstairs-Downstairs House | graduate | Any two rooms have a landing above and a landing below | A4, F2, G1 | A22 |
| A15 | Finite Group Theory | The Atoms of Symmetry | graduate | Every finite dance is built from dances that cannot be split | A8 | A24, A26 |
| A16 | Cohen-Macaulay Rings | The Level Gardens | graduate | Depth and height agree here, and it is worth a volume to say why | A7, A10 | A27 |
| A17 | Matrix Analysis | The Matrix Inequality Market | graduate | Machines are compared, and larger has to be defined first | A2, N3 | no track yet |
| A18 | Noncommutative Rings | The Street of One-Way Products | graduate | Left times right is not right times left | A6 | A29 |
| A19 | Quiver Representations | The Pipe Diagrams | graduate | Boxes, pipes, and which plumbing cannot be simplified | A9, A10 | A30 |
| A20 | Kac-Moody Algebras | The Mirrors That Never Close | graduate | Reflections go on for ever in an orderly hall | A9 | A31 |
| A21 | Representations of p-adic Groups | The Actors on the Branching Tree | graduate | The theatre of a world where near means divisible | A11, T5 | T11 |
| A22 | Constraint Satisfaction | The Rule Puzzle Hall | research | Which sets of rules can be solved fast, and what the rules share | A14, D14 | no track yet |
| A23 | Orderable Groups | The Queue That Survives Every Push | research | The whole dance stands in line, and a step does not break the order | G18, N10 | no track yet |
| A24 | Asymptotic Group Theory | The Growth Fields | research | How fast does a group fill its own map | A15, D8 | no track yet |
| A25 | Hyperbolic and Cubulated Groups | The Thin Triangle Country | research | All triangles are thin, and cubes hold up the roads | G17 | no track yet |
| A26 | Representations of Finite Groups of Lie Type | The Finite Theatres | research | The masks of matrices over a finite field, read from geometry | A11, A15, G19 | no track yet |
| A27 | The Homological Conjectures | The Wall of Old Questions | research | Questions about gardens, and some have been answered | A16, T14 | no track yet |
| A28 | Tensor Rank | The Shortest Recipe for a Block | research | In how few strokes can a block of numbers be made | A9, G7, D14 | no track yet |
| A29 | Noncommutative Projective Geometry | The Gardens That Do Not Commute | research | A curve has a ring that forgets how to swap | A18, G14 | no track yet |
| A30 | Cluster Algebras | The Swapping Seeds | research | One seed is exchanged, and the fractions cancel by themselves | A19, G7 | no track yet |
| A31 | Quantum Groups | The Bent Mirrors | research | A dance with a dial, and at one setting it is the old one | A11, A20 | no track yet |
| A32 | Derived Categories | The Land Where Only Repairs Exist | research | Two gardens differ and have the same repairs | G14 | no track yet |
| A33 | Trace Methods | The Circle of Traces | research | A receipt is followed round a circle to find out what it was for | A13, X1 | no track yet |

## The Long River

| Station | Volume | Place | Level | First sight | Tracks from | Tracks to |
| --- | --- | --- | --- | --- | --- | --- |
| N1 | Calculus | The River That Never Stops | undergraduate | How fast does it flow at one instant | F1 | A2, N2, N3, P1 |
| N2 | Multivariable Calculus | The Mountains of Change | undergraduate | At each point there is a steepest way up | N1, A1 | N4, N5, N6, G3, G4, P2, C1, C4 |
| N3 | Real Analysis | The Valley of Exact Promises | undergraduate | Name any closeness, and somebody must keep to it | N1 | A17, N4, N5, G1, P5, C4 |
| N4 | Ordinary Differential Equations | The Mill That Runs by Itself | undergraduate | The rule gives the next moment, and the whole day follows | N2, N3, A2 | N9, N10, N23, C8 |
| N5 | Complex Analysis | The Plane of Turning Numbers | undergraduate | Know a small patch, and you know the land | N2, N3 | F12, N8, N15, G6, T2, T3, T4, P9, P10 |
| N6 | Measure | The Weighing House of Clouds | undergraduate | Everything gets a size, and a few things refuse | N2, G1 | N7, G26, T8, P3 |
| N7 | Functional Analysis | The Ocean of Functions | undergraduate | Each fish is a whole curve | N6, A2 | F22, N8, N15, N16, G12, G17, P6, P8, C17, X6 |
| N8 | Fourier Analysis | The Hall of Pure Notes | undergraduate | Each sound is a sum of simple ones | N5, N7 | N9, N12, N13, N23, N24, D8, C6 |
| N9 | Partial Differential Equations | The Drum and the Heat | undergraduate | Waves, warmth and still water obey three laws | N4, N8 | N11, C15, C23 |
| N10 | Dynamical Systems | The Clock of Repetitions | undergraduate | Do it again, and ask where it goes | N4, G1 | A23, N16, N41, C20, C23, C24 |
| N11 | Elliptic Equations | The Still Water | graduate | The edge decides the middle | N9 | N17, N19, N20, N22, G15, G20, G21, G36, P11, C10, C18 |
| N12 | Spectral Theory | The Room of All Tones | graduate | Some machines have no arrow of their own, and still have a spectrum | N8 | N14, N47, T11, C14 |
| N13 | Harmonic Analysis | The Sieve of Waves | graduate | Sounds are split by pitch and put together again | N8 | N19, N22, N29, N32, N36, N37, T19 |
| N14 | Operator Algebras | The Algebra of Machines | graduate | Machines are studied by the company that they keep | N12 | N26, N44, N45, N49, C39 |
| N15 | Several Complex Variables | The Shores That Extend Themselves | graduate | A function given on the shell fills the inside | N5, N7, G4, A7, A10 | N50, G29 |
| N16 | Ergodic Theory | The Fair Wanderer | graduate | The time spent in a place is the share of the place | N10, N7, P3 | F17, N27, N37, N43, N45, N47, D8, X8 |
| N17 | Calculus of Variations | The Lazy Path Office | graduate | Nature applies here for the cheapest path | N11, C8 | N21, N32, N34, C41 |
| N18 | Nonlinear Dispersive and Wave Equations | The Waves That Hold Together | research | Spreading and steepening pull against each other | N22 | C40 |
| N19 | Microlocal Analysis | The Point and the Direction | graduate | A sharp corner is found by where it is and where it looks | N11, N13, G4 | N28, N40, N48, C42 |
| N20 | Geometric Measure Theory | The Soap Film Museum | graduate | Surfaces with corners are weighed all the same | N11, G4 | N33, N34, N46, N52, G44 |
| N21 | Optimal Transport | The Sand Movers | research | A hill becomes a castle at the lowest cost | N17, P3, G8 | N35, G41, C35 |
| N22 | Evolution Equations | The Evening Heat | graduate | What was rough at noon is smooth by dusk | N11, N13 | N18, N30, N31, C44 |
| N23 | Special Functions, Asymptotics and Approximation | The Street of Named Curves | graduate | Bessel, Airy and others, and what they do far away | N4, N8 | N25, N39 |
| N24 | Integral Equations | The Memory Mill | graduate | Today depends on the sum of all the days before | N8 | N25, N40 |
| N25 | Differential and Difference Equations in the Complex Domain | The Walk round a Bad Point | graduate | You come back to the same place with another answer | N23, N24, G5 | N38 |
| N26 | Abstract Harmonic Analysis | The Notes of Every Group | graduate | The hall of notes, for dances that do not commute | N14, G12 | N51 |
| N27 | Smooth Dynamical Systems | The Stretching Horseshoe | graduate | It stretches and folds, and near friends part | N16, G4 | N42, N48 |
| N28 | Index Theory | The Count That Shape Decides | graduate | The form of the land tells how many solutions there are | N19, G11 | N49 |
| N29 | Geometric Function Theory | The Almost Round Maps | graduate | Circles become ovals, and not too thin ones | N13 | N39, N41, N52 |
| N30 | Mathematical Fluid Dynamics | The Unruly River | research | Can smooth water break by itself? In three dimensions this is an open question | N22 | no track yet |
| N31 | Kinetic Theory | The Crowd of Particles | research | From collisions to a wind | N22, P3 | no track yet |
| N32 | Nonlinear Elliptic and Parabolic Regularity | The Smoothing Theorems | research | How rough can a solution be, and only there | N13, N17 | N33 |
| N33 | Free Boundary Problems | The Melting Edge | research | The ice moves its own border | N20, N32 | no track yet |
| N34 | Minimal Surfaces and Min-Max Theory | The Mountain Pass of Surfaces | research | Drag a film over a sphere, and look at the highest moment | N17, N20, G8 | no track yet |
| N35 | Mean Field Games | The Crowd That Plans | research | Each walker answers the crowd that all the walkers make | N21, P6 | no track yet |
| N36 | Restriction, Kakeya and Decoupling | The Needle Turners' Square | research | Turn a needle in as little room as you can | N13 | no track yet |
| N37 | Pointwise Convergence and Time-Frequency Analysis | The Return of the Sum | research | Do the notes give the curve back at each point | N13, N16 | no track yet |
| N38 | Painlevé Equations and Riemann-Hilbert Problems | The Equations with Tidy Poles | research | New curves that no old curve can write | N25 | no track yet |
| N39 | Rational Approximation | The Fractions That Copy Curves | research | One curve divided by another does better than a sum | N23, N29 | no track yet |
| N40 | Inverse Problems | The Room behind the Wall | research | Knock, listen, and draw what you cannot see | N19, N24 | no track yet |
| N41 | Holomorphic Dynamics | The Filigree Islands | research | One small rule, repeated, draws a coast without end | N10, N29 | no track yet |
| N42 | Smooth Ergodic Theory and Rigidity | The Rigid Flow | research | So orderly that a small likeness makes a full one | N27, G12 | no track yet |
| N43 | Ergodic Ramsey Theory | The Recurring Pattern | research | Every set that is thick enough meets itself again | N16 | no track yet |
| N44 | Classification of C*-Algebras | The Register of Quiet Algebras | research | Two machines' companies are the same if their numbers agree | N14 | no track yet |
| N45 | Von Neumann Algebras and Rigidity | The Continuous Dimension | research | Rooms whose size can be any number from 0 to 1 | N14, N16 | no track yet |
| N46 | Asymptotic Geometric Analysis | The Round Slices | research | A slice of a spiky body in many dimensions is nearly a ball | P8, N20 | no track yet |
| N47 | Random and Quasi-Periodic Schrödinger Operators | The Disordered Crystal | research | Notes that stay in one place | N12, N16 | no track yet |
| N48 | Quantum Chaos and Scattering Resonances | The Billiard Hall of Waves | research | The ball is chaotic, and the wave listens | N19, N27 | X14 |
| N49 | Noncommutative Geometry | The Space without Points | research | Only the algebra is left, and it still has a shape | N14, N28 | no track yet |
| N50 | Pluripotential Theory and Complex Monge-Ampère Equations | The Land of Many Complex Hills | research | Heights that bend up along every complex line | N15, G15 | no track yet |
| N51 | Amenability and Property (T) | The Restless and the Calm | research | Some dances have an almost still guest, and some cannot | N26 | no track yet |
| N52 | Harmonic Measure and Rectifiability | The First Shore a Drunkard Touches | research | Where a random walk lands tells how rough the shore is | N20, N29 | no track yet |

## The Land without Rulers

| Station | Volume | Place | Level | First sight | Tracks from | Tracks to |
| --- | --- | --- | --- | --- | --- | --- |
| G1 | Topology | The World That Would Not Tear | undergraduate | Topolia, where nobody measures | N3, F3 | F6, F9, F20, A14, N6, N10, G4, G5, G7, T5 |
| G2 | Classical Geometry | The Garden of Euclid and His Rivals | undergraduate | Parallels meet, or do not, by the law of the garden | A2, A3, G24 | F12, G25 |
| G3 | Curves and Surfaces | The Potter's Hills | undergraduate | An ant can find the curve of the ground without leaving it | N2, A2 | G8, G17 |
| G4 | Manifolds | The Atlas Makers | undergraduate | Each page is flat, and the book is a globe | G1, A2, N2 | N15, N19, N20, N27, G6, G8, G9, G12, C8, C25 |
| G5 | Algebraic Topology | The Counting of Holes | undergraduate | A rope is thrown round a hole and does not come home | G1, A4 | F11, N25, G6, G8, G9, G10, G12, G16, G17, G27, D10, D23, C30 |
| G6 | Riemann Surfaces | The Winding Staircases | undergraduate | The square root gets a floor of its own | N5, G4, G5 | G15, G31, T7 |
| G7 | Algebraic Varieties | The Castle of Equations | undergraduate | Shapes that are cut out by sums and products | A7, G1 | F18, A11, A28, A30, G13, G29, C32 |
| G8 | Riemannian Geometry | The Straightest Roads | graduate | Walk straight ahead in a bent land | G3, G4, G5 | N21, N34, G11, G20, G30, G44, C15 |
| G9 | Differential Topology | The Smooth Shadow Land | graduate | How maps fold, and what no small push can remove | G4, G5 | G18, G28, G29, G36 |
| G10 | Homotopy Theory | The Loops upon Loops | graduate | Spheres wrap spheres in ways that nobody would guess | G5, A10 | F23, A13, G28, G34, X1 |
| G11 | Characteristic Classes | The Twisted Ribbons | graduate | How badly does the hair on a ball have to stand up | G8 | N28, G15, G21, G28, G34, C16, X10 |
| G12 | Lie Groups | The Dances That Flow | graduate | A dance with no steps in it, only motion | G4, G5, A9, N7 | N26, N42, T11, C16, X8 |
| G13 | Schemes | The Castle with Hidden Rooms | graduate | Points inside points, and numbers as places | G7, F6 | G14, X6 |
| G14 | Cohomology of Schemes | The Tower of Local Plans | graduate | Each plan is right, and together they fail to be one | G13, A10 | A12, A29, A32, G19, G22, G23, G37, G39, T10, T22 |
| G15 | Complex Geometry | The Coloured Metal Hills | graduate | Length, angle and complex number agree | G6, G11, N11 | N50, G22, G37, X5, X11 |
| G16 | Symplectic Geometry | The Country of Areas | graduate | Nobody keeps lengths here, and everybody keeps area | G5, C8 | G36, C43, X5 |
| G17 | Geometric Group Theory | The Map of a Dance | graduate | A group is drawn as a town and seen from far away | G3, G5, N7 | A25, G18, G30, G33 |
| G18 | Low-Dimensional Topology | The Knot Harbour | graduate | Which ropes come undone, and how you prove that one does not | G9, G17 | A23, G21, G31, X7 |
| G19 | Étale Cohomology | The Lamps over Prime Towns | graduate | Holes are counted in places that have no holes to see | G14 | A26, T12, X9 |
| G20 | Geometric Flows | The Land That Irons Itself | research | Bumps cool down like heat | G8, N11 | no track yet |
| G21 | Gauge Theory | The Field Gardens | research | Solutions of an equation tell two lands apart | G11, G18, N11 | G32, X12 |
| G22 | Birational Geometry | The Pruning School | research | A shape is simplified, and there is a last shape | G14, G15 | G40 |
| G23 | Stacks and Moduli | The Map of All Shapes | research | Each point of this map is itself a shape, with its symmetries | G14, A11 | G38, X2, X5 |
| G24 | Olympiad Geometry | The Contest Meadow | high | A hard figure and one line that was missing | S24 | G2 |
| G25 | Incidence Geometry and Buildings | The Honeycomb Buildings | graduate | Points and lines only, and which meets which | G2, A7 | no track yet |
| G26 | Convex Geometry | The Quarter without Dents | graduate | The straight road between two houses stays in the quarter | N6 | G39, G42 |
| G27 | Dimension and Continua | The Wild Museum | graduate | A curve that fills a square, a continuum that cannot be split | G5 | G43 |
| G28 | Surgery Theory | The Cutters and Sewers | graduate | A handle is cut out, and another is sewn in | G9, G10, G11 | G33 |
| G29 | Singularities | The Sharp Points Quarry | graduate | A small sphere round a corner tells the story of the corner | G7, G9, N15 | no track yet |
| G30 | Lattices and Rigidity | The Unbendable Lattices | research | Know the grid, and you know the land that it sits in | G8, G17, A11, X8 | no track yet |
| G31 | Hyperbolic 3-Manifolds | The Knot's Own Hills | research | Take a knot out of space, and hyperbolic hills are left | G6, G18 | no track yet |
| G32 | Knot Homology | The Knot Census | research | A polynomial turns out to be a count of something finer | G21, A10 | no track yet |
| G33 | Diffeomorphism Groups | The Wriggling Worlds | research | All the ways to move a world without tearing it | G17, G28 | no track yet |
| G34 | Homotopy Groups of Spheres | The Table with Gaps | research | A table of numbers that is still being filled | G10, G11 | G35 |
| G35 | Equivariant Homotopy Theory | The Symmetric Spheres | research | Holes are counted while a dance goes on | G34 | no track yet |
| G36 | Floer Theory | The Flow between Loops | research | From one loop to another by the steepest way | G9, G16, N11 | no track yet |
| G37 | Hodge Theory | The Fine Grain of Holes | research | Holes come in kinds, and equations know which | G14, G15 | no track yet |
| G38 | Enumerative Geometry | The Counting of Curves | research | How many curves pass through these points | G23 | no track yet |
| G39 | Tropical Geometry | The Paper Skeletons | research | Curves become straight sticks and keep their counts | G14, G26 | no track yet |
| G40 | K-Stability | The Balanced Shapes | research | A shape has its best metric if no push makes it topple | G22 | no track yet |
| G41 | Comparison Geometry | The Triangle Inspectors | research | Fat triangles and thin ones, in lands with corners | N21 | no track yet |
| G42 | Asymptotic Convex Geometry | The Spiky Bodies | research | In many dimensions, most of an orange is peel | G26, P8 | no track yet |
| G43 | Set-Theoretic Topology | The Museum Whose Exhibits Depend on the Law | research | Whether the piece exists depends on the axioms | F9, G27 | no track yet |
| G44 | Minimal Surfaces and Scalar Curvature | The Films in Heavy Space | research | A film of soap measures the mass of a world | G8, N20 | no track yet |

## The Bell Hills

| Station | Volume | Place | Level | First sight | Tracks from | Tracks to |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | Elementary Number Theory | The Secret Life of Numbers | undergraduate | The Bell Hills, where bells meet at common multiples | F1 | T2, T3, T4 |
| T2 | Algebraic Number Theory | The Broken Factor Mine | undergraduate | Six can be split in two ways, until ideals come to help | T1, A7, N5 | T5, T8 |
| T3 | Analytic Number Theory | The Census of Primes | graduate | Nobody knows the next prime, and everybody knows about how many | T1, N5 | T7, T9, T18, T19 |
| T4 | Elliptic Curves | The Curve That Adds | undergraduate | Two points on a curve make a third | T1, A5, N5 | T10, T12, T16, C9 |
| T5 | Local Fields | The Town Where Near Means Divisible | graduate | 1, 10, 100, 1000 come closer and closer to 0 | T2, G1 | A21, T6 |
| T6 | Class Field Theory | The Office of Commuting Symmetries | graduate | The town's own books list all its orderly extensions | T5, A10 | T11, T12, T16 |
| T7 | Modular Forms | The Folded Half Plane | graduate | Patterns so symmetric that few exist, and their numbers know sums | T3, G6 | F18, T11, T12, X15 |
| T8 | Diophantine Approximation | The Near Misses | graduate | How close can a fraction come to a number that is none | T2, N6 | T21, T22, X8 |
| T9 | Sieve Methods | The Leaking Sieve | research | It lets twins through, or so we hope | T3 | no track yet |
| T10 | Abelian Varieties | The Many-Holed Curves That Add | graduate | Whole tori with points that add | T4, G14 | T13, T21 |
| T11 | Automorphic Forms | The Symphony of Primes | graduate | Each prime plays a note in one chord | T6, T7, G12, N12, A21 | T17, X3, X14 |
| T12 | Galois Representations | The Hidden Dancers of the Primes | research | A symmetry of all the numbers, seen through a small window | T4, T6, T7, G19 | T13, T14, T15, X3 |
| T13 | Rational Points | The Search for Whole Solutions | research | Every town says that it may exist, and it does not | T10, T12 | no track yet |
| T14 | p-adic Hodge Theory | The Bridge between Two Kinds of Near | research | Holes are compared in the town of divisibility | T12 | A27 |
| T15 | Iwasawa Theory | The Infinite Tower of Numbers | research | Growth on each floor follows one rule | T12, T16 | no track yet |
| T16 | Arithmetic of Elliptic Curves | The Curve's Full Account | graduate | Two groups in one account, and nobody has shown that the second is always finite | T4, T6 | T15, T20 |
| T17 | Automorphic L-Functions | The Chord Machine | research | Two chords go in, and a function comes out | T11 | no track yet |
| T18 | The Riemann Zeta Function | The Line of Zeros | research | All the zeros that were computed lie on one line, and a proof is wanted | T3, P9 | no track yet |
| T19 | The Circle Method | The Ring Road of Waves | research | Count the sums on a circle, near the simple fractions | T3, N13 | no track yet |
| T20 | Arithmetic Statistics | The Average Curve | research | One curve is a mystery, and a million have an average | T16, P1 | no track yet |
| T21 | Heights and Unlikely Intersections | The Coincidences That Should Not Happen | research | When they happen too often, there is a reason | T8, T10 | no track yet |
| T22 | Transcendence and Periods | The Numbers That No Equation Holds | research | Pi and its relations, and what a relation would mean | T8, G14 | no track yet |

## The Archipelago of Bridges

| Station | Volume | Place | Level | First sight | Tracks from | Tracks to |
| --- | --- | --- | --- | --- | --- | --- |
| D1 | Discrete Mathematics | The City of Bridges | undergraduate | Can you cross each bridge once | F1 | D2, D3, D11, P1 |
| D2 | Combinatorics | The Arrangers' Guild | undergraduate | Count it in two ways | D1, A1 | D5, D6, D13 |
| D3 | Graph Theory | The Web of Roads | undergraduate | Dots, lines, and guests who quarrel | D1, A1 | F17, D4, D13, P14, C5, C7 |
| D4 | Probabilistic Method | The Coin Tosser's Proof | undergraduate | Toss coins, and a thing that nobody has seen must exist | D3, P3 | D7, D9, D14, D15 |
| D5 | Coding Theory | The Noisy Telegraph | undergraduate | The word arrives broken and is read right | D2, A5 | D16, D19, P19, C38 |
| D6 | Algebraic Combinatorics | The Counting Theatre | graduate | Tables of boxes speak for the masks | D2, A8 | no track yet |
| D7 | Extremal Combinatorics | The Party That Is Too Big | graduate | Enough guests, and three know each other or three do not | D4 | F19, D8, D10, D17, D18, D19, D23, X13 |
| D8 | Additive Combinatorics | The Sum of Two Crowds | graduate | If the sums are few, the crowd has a structure | D7, N8, N16, A3, P5 | A24, D21 |
| D9 | Boolean Functions | The Voting House | graduate | How much does one vote matter | D4 | D24, D25 |
| D10 | Structural Graph Theory | The Roads Seen from Above | research | Forbid one small map, and all the others take a shape | D7, G5 | no track yet |
| D11 | Olympiad Combinatorics | The Contest Arcade | undergraduate | A game, a board, and one thing that never changes | D1 | no track yet |
| D12 | Algorithms | The Sorting Yard | undergraduate | Not if it can be done, but in how many steps | P1 | D14, D15, C7 |
| D13 | Posets, Lattices and Matroids | The Ranks and the Wardrobe | graduate | Who is before whom, and what independent means | D2, D3 | D20, X11 |
| D14 | Computational Complexity | The Locksmiths' Dispute | graduate | A lock that is easy to check and, it seems, hard to open | F5, D4, D12 | A22, A28, D16, D24, D26, C38 |
| D15 | Randomized Algorithms | The Lucky Workshops | graduate | A coin makes the work short | D4, D12, P4 | D20, D26 |
| D16 | Pseudorandomness | The Counterfeit Coins | graduate | A coin that is not random and that nobody can tell | D5, D14 | D22, D25 |
| D17 | Ramsey Theory | The Unavoidable Pattern | research | Paint as you like, and a pattern of one colour appears | D7 | no track yet |
| D18 | Random Graphs | The Night the Roads Joined Up | research | When there is about one road for two towns, a giant group of towns appears | D7, P4 | no track yet |
| D19 | Designs and Decompositions | The Schedule for Everybody | research | Each pair meets exactly once | D5, D7 | no track yet |
| D20 | Linear Extensions and Order Dimension | The Queues That Agree with the Boss | research | How many queues respect all the orders | D13, D15 | no track yet |
| D21 | Higher-Order Fourier Analysis | The Curved Notes | research | Patterns that the pure notes cannot hear | D8 | no track yet |
| D22 | Spectral Graph Theory and Expanders | The Well-Mixed Map | research | Few roads, and no neighbourhood is cut off | D16 | no track yet |
| D23 | Incidence Geometry and the Polynomial Method | The Points on Low Curves | research | A curve through all the points tells how many there can be | D7, G5 | no track yet |
| D24 | Circuit and Proof Complexity | The Proof That Must Be Long | research | To show that no short way exists is the hard part | D9, D14 | no track yet |
| D25 | Probabilistically Checkable Proofs | The Judge Who Reads Three Letters | research | A proof is checked at three places | D9, D16 | no track yet |
| D26 | Fine-Grained Complexity | The Last Second | research | Can the cube be shaved, or does everything stand on it | D14, D15 | no track yet |

## The Kingdom of Chance

| Station | Volume | Place | Level | First sight | Tracks from | Tracks to |
| --- | --- | --- | --- | --- | --- | --- |
| P1 | Probability | The Kingdom of Chance | undergraduate | The gong sounds, and the tiger is probably not there | N1, D1 | T20, D12, P2, P3, P5, C6, C9 |
| P2 | Statistics | The Weights and Doubts Office | undergraduate | How sure is a sample | P1, N2, A2 | P7, C5 |
| P3 | Probability Theory | The Weighing House of Chance | undergraduate | Chance is a measure, and the average keeps its word | P1, N6 | F21, N16, N21, N31, D4, P4, P8, C19, C21, C30, C31 |
| P4 | Stochastic Processes | The Random Walkers' Street | undergraduate | It forgets how it came here | P3 | D15, D18, P6, P10, P13, P14, P17, C13, C23, C24 |
| P5 | Information Theory | The Price of a Surprise | graduate | News has a size, and it is measured in questions | P1, N3 | D8, P19 |
| P6 | Stochastic Calculus | The Trembling Path | graduate | It has no speed at any moment, and it has a calculus | P4, N7 | N35, P11, P12, C22, C36 |
| P7 | Mathematical Statistics | The Judges' School | graduate | What is the best guess, and best for whom | P2, P8 | P15, P16, P17, P18 |
| P8 | High-Dimensional Probability | The High Halls | graduate | In many rooms at once, chance becomes nearly certain | P3, N7 | N46, G42, P7, P9, C12, C26 |
| P9 | Random Matrices | The Machine of Random Numbers | research | Fill a table by chance, and its tones keep their distance | P8, N5 | T18, P13 |
| P10 | Percolation and Lattice Models | The Coffee Filter | research | Open each hole by chance, and at one value the water runs through | P4, N5 | P12 |
| P11 | Stochastic PDE | The Trembling Sheet | research | Noise at each point, and what it means to multiply it | P6, N11 | no track yet |
| P12 | Schramm-Loewner Evolution and Liouville Quantum Gravity | The Random Coast | research | A curve is grown by one trembling number | P6, P10 | no track yet |
| P13 | Interacting Particles and KPZ Universality | The Traffic of Particles | research | One lane, no passing, and trembles that grow like the cube root of time | P4, P9 | no track yet |
| P14 | Mixing Times | The Seven Shuffles | research | When is a pack of cards mixed | P4, D3 | no track yet |
| P15 | High-Dimensional Statistics | The Needle in Many Haystacks | research | More questions than answers, and few that matter | P7 | no track yet |
| P16 | Causal Inference | The Two Roads Not Taken | research | What would have been, if | P7 | no track yet |
| P17 | Bayesian Nonparametrics | The Restaurant with Endless Tables | research | New guests join a full table, or start one | P4, P7 | no track yet |
| P18 | Distribution-Free Inference | The Honest Interval | research | It promises coverage and asks little of the data | P7 | no track yet |
| P19 | Modern Coding Theory | The Edge of the Channel | research | As fast as the noise permits, and no faster | P5, D5 | no track yet |

## The Workshop Quarter

| Station | Volume | Place | Level | First sight | Tracks from | Tracks to |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | Numerical Analysis | The Workshop of Small Errors | undergraduate | Every number is cut off somewhere | N2, A2 | C3, C13 |
| C3 | Numerical Linear Algebra | The Great Matrix Forge | undergraduate | A million rows before supper | C1 | C5, C6, C10, C26 |
| C4 | Optimization | The Valley Finders | undergraduate | Where is the lowest point, and how do you know | N2, N3, A2 | C5, C6, C7, C17, C21, C22, C24 |
| C5 | Data Analysis | The Herbarium | undergraduate | A thousand flowers and four measurements | P2, C3, C4, D3 | C12, C30 |
| C6 | Signal Processing | The Echo Room | undergraduate | Listen at equal moments, and nothing is lost, if the notes are low | N8, C3, P1, C4 | no track yet |
| C7 | Combinatorial Optimization | The Travelling Merchant | graduate | The best round trip, and nearly the best in time | C4, D3, D12 | C32, C33, C34 |
| C8 | Classical Mechanics | The Clockwork Sky | undergraduate | One function of place and speed, and everything moves by it | N4, G4 | N17, G16, C14, C18 |
| C9 | Cryptography | The Whispering Gallery | undergraduate | Everybody hears, and only one understands | T4, P1 | no track yet |
| C10 | Numerical PDE | The Net over the Lake | graduate | The water is cut into triangles | N11, C3 | C25, C27, C28 |
| C12 | Mathematics of Machine Learning | The Pupil Machine | graduate | It learns the examples, and we ask about the next one | P8, C5 | C28, C29, C37, X13 |
| C13 | Monte Carlo Methods | The Dart Throwers | graduate | Throw enough darts, and you know an area | P4, C1 | C27 |
| C14 | Quantum Mechanics | The House of Allowed Notes | graduate | An atom sings only certain notes | N12, A9, C8 | C19, C38 |
| C15 | General Relativity | The Bent Clockwork | graduate | Straight ahead, in a time that is bent | G8, N9 | C40 |
| C16 | Quantum Field Theory | The Sum over All Paths | research | It works, and the mathematics is still being built | C19, G11, G12 | X7, X15 |
| C17 | Convex Analysis | The Dual Market | graduate | Each price problem has a twin | C4, N7 | C31, C32 |
| C18 | Continuum Mechanics and Fields | The Bending Beams | graduate | Steel as a smooth thing, and what its insides feel | N11, C8 | C20, C41, C42 |
| C19 | Statistical Mechanics | The Hot and the Cold Crowd | graduate | Many small rules, and suddenly ice | P3, C14 | C16, C39 |
| C20 | Mathematics of the Earth and the Sky | The Weather Tower | graduate | The sky, the sea, and how far ahead one can see | C18, N10 | C43, C44 |
| C21 | Game Theory | The Players' Hall | graduate | What I do depends on what you do | C4, P3 | C34 |
| C22 | Mathematical Finance | The Fair Price Exchange | graduate | A price such that nobody can win for nothing | P6, C4 | C35 |
| C23 | Mathematical Biology | The Spots of the Leopard | graduate | Two things that spread make a pattern | N9, N10, P4 | C36 |
| C24 | Control Theory | The Broom Balancers | graduate | Look, correct, look again | N10, C4, P4 | C37 |
| C25 | Finite Element Exterior Calculus | The Tidy Mesh | research | A net that keeps the holes right | C10, G4 | no track yet |
| C26 | Randomized Numerical Linear Algebra | The Sketching Forge | research | A random shadow of a table is good enough | C3, P8 | no track yet |
| C27 | Uncertainty Quantification | The Doubtful Bridge | research | The input is unsure, so how unsure is the bridge | C10, C13 | no track yet |
| C28 | Scientific Machine Learning | The Pupil in the Laboratory | research | A machine learns a law of nature, and is tested | C10, C12 | no track yet |
| C29 | Theory of Deep Learning | The Deep Machine | research | It has more dials than data, and it works, and why | C12 | no track yet |
| C30 | Topological Data Analysis | The Shape of a Cloud of Points | research | Holes that last are holes | G5, C5, P3 | no track yet |
| C31 | First-Order Methods | The Downhill Clerks | research | Only the slope is known, and it must be enough | C17, P3 | no track yet |
| C32 | Semidefinite Programming and Sums of Squares | The Certificate Office | research | A sum of squares cannot be negative | C17, C7, G7 | no track yet |
| C33 | Integer Programming | The Whole Number Market | research | Half a ship cannot be ordered | C7 | no track yet |
| C34 | Mechanism Design | The Honest Auction | research | Rules under which the truth pays | C21, C7 | no track yet |
| C35 | Model Uncertainty and Rough Volatility | The Rough Exchange | research | The price trembles more than the model | C22, N21 | no track yet |
| C36 | Mathematics of Evolution | The Family Trees | research | From the leaves of today back to the root | C23, P6 | no track yet |
| C37 | Reinforcement Learning | The Dog and the Biscuit | research | Which of the last hundred steps earned the biscuit | C24, C12 | no track yet |
| C38 | Quantum Computation | The Machine of Many Notes at Once | research | It computes with waves and must cancel the wrong answers | C14, D5, D14 | no track yet |
| C39 | Quantum Many-Body Systems | The Frozen Choir | research | More singers than anybody can count, and one lowest note | C19, N14 | no track yet |
| C40 | Black Hole Stability | The Ringing Black Hole | research | Push it, and does it calm down | C15, N18 | no track yet |
| C41 | Mathematics of Materials | The Crystal Wardrobe | research | A metal that remembers its shape | C18, N17 | no track yet |
| C42 | Electromagnetic Waves and Photonics | The Light Pipes | research | A crystal in which one colour cannot live | C18, N19 | no track yet |
| C43 | Celestial Mechanics | The Planet Office | research | Three bodies, and no formula for all time | C20, G16 | no track yet |
| C44 | Geophysical Fluid Dynamics | The Turning Sea | research | Thin water on a ball that turns | C20, N22 | no track yet |

## The Frontier of Fog

| Station | Volume | Place | Level | First sight | Tracks from | Tracks to |
| --- | --- | --- | --- | --- | --- | --- |
| X1 | Higher Categories | The Stairs That Never End | research | Paths, paths between paths, and so on | G10 | A33, X2, X7, X10 |
| X2 | Derived Algebraic Geometry | The Castle with Memory | research | When walls meet badly, the castle remembers how | X1, G23 | X4 |
| X3 | The Langlands Program | The Great Dictionary | research | Two languages, and most pages are still blank | T11, T12 | X4 |
| X4 | Geometric Langlands | The Dictionary over Curves | research | The same dictionary, written in shapes | X2, X3, A12 | no track yet |
| X5 | Mirror Symmetry | The Two Looking-Glasses | research | Counting here is measuring there | G15, G16, G23 | no track yet |
| X6 | Condensed Mathematics | The Solid and the Liquid | research | A new way to be close, made from dust | A10, N7, G13 | no track yet |
| X7 | Topological Field Theory | The Time Machine of Shapes | research | A shape goes in, a number comes out, and cutting is allowed | X1, G18, C16, F25 | X12 |
| X8 | Homogeneous Dynamics | The Arrow That Fills the Land | research | A flow in a folded land, and where its path may lie | N16, G12, T8 | G30, X14 |
| X9 | Motives | The Common Ancestor | research | Many ways to count holes, and one family face | G19, A13 | no track yet |
| X10 | Chromatic Homotopy Theory | The Colours of Spheres | research | The table with gaps, seen through one filter at a time | X1, G11 | no track yet |
| X11 | Combinatorial Hodge Theory | The Garden without Ground | research | There is no shape, and its laws hold all the same | D13, G15, A12 | no track yet |
| X12 | Quantum Topology | The Knotted Clock | research | Knots, roots of one, and a guess about volume | X7, A12, G21 | no track yet |
| X13 | Mathematics and Machine Learning | The Second Reader | research | A machine proposes, and somebody must check | F24, C12, D7 | no track yet |
| X14 | Arithmetic Quantum Chaos | The Drum of Whole Numbers | research | A drum made by arithmetic, and how evenly it sounds | N48, T11, X8 | no track yet |
| X15 | Vertex Algebras and Moonshine | The Monster's Music | research | 196,884 is 196,883 and one | T7, A8, C16 | no track yet |
