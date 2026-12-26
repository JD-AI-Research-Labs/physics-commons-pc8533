# 4. Order, test levels and the contradiction

Assume coexistence throughout this section. We use [the coordinates of §1](scale.md), the [contact estimate of §2](joining.md) and the [arch lemma of §3](circuit.md). Take crossings from bottom to top in strips of limiting scaled height strictly between zero and $c=1/100$. Keep all paths in bounded scaled boxes. Their horizontal displacement is the signed upper endpoint coordinate minus the lower endpoint coordinate.

## Displacements agree

Consider any such sequence of strips and any two events that there is a crossing with displacement in a specified interval, with the two intervals separated by a fixed positive margin. They cannot both have probability bounded below along a subsequence. Indeed subdivide the endpoint windows into sufficiently small intervals so each event still has positive lower probability after passage to a subsequence. The endpoints then force the displacement ordering, just by the intervals. Shift the second window pair horizontally relative to the first, using a lattice multiple of $b$ from §1, so that the larger-displacement crossing starts strictly on the left but finishes strictly on the right, with fixed margins. Take the leftmost admissible larger-displacement crossing in one sample, and the other crossing in an independent sample. They must meet. By §2 this gives an arch with a positive lower bound on its span and on its probability, impossible by §3.

Consequently, if the probability of some crossing is bounded below, there is a subsequence and a constant $s$ such that with probability tending to one **every** crossing in the given bounded region has displacement $s+o(1)$. Throughout, statements of this form mean that the probability of any violation by more than any fixed tolerance tends to zero. To justify extraction, choose a crossing conditionally on existence, take a weak subsequential limit of its displacement on a compact interval and a point $s$ in the support. Any violation bounded away from $s$ would give the forbidden two events along a further subsequence. The same $s$ applies in any fixed larger box by comparison with the original event. It also applies on translating the strip by a lattice height and changing the bounded horizontal range, by the translation convention in §1.

## Translates of an extremal curve

Restrict crossing starts to one interval of length $\gamma>0$. We may take the whole horizontal width of the box for the top interval. Suppose the event has probability bounded below. Conditional on it draw the leftmost crossing $C$, and independently draw a second copy $D$ of the same conditional law. For curves in the common horizontal strip put
$$
                 J(C,D)=\{t\in\mathbb R:C\cap(D+(t,0))\ne\varnothing\}.
$$
This set is compact and contained in a fixed bounded interval. For every fixed $t>2\gamma$ the chance that $t\in J$ tends to zero. Otherwise the unconditional independent meeting event with the two crossings present would have positive lower probability along a subsequence. The second crossing starts to the right of the first with a fixed margin, so §2 gives a forbidden arch. This is precisely where the **real** translate in the contact estimate is useful. For $t<-2\gamma$ interchange the two copies. By bounded convergence
$$
                   E|J\setminus[-2\gamma,2\gamma]|\ \longrightarrow 0,          \tag{2}
$$
where bars denote length.

For any height $y$ strictly between the boundaries, take two points $(a,y),(b',y)$ of $C$ with $a<b'$. For every $v\in(a+2\gamma,b'-2\gamma)$ at least one of $a-v,b'-v$ belongs to $J$. Indeed if both translates miss, $D+(a-v,0)$ lies to the left of $C$ by the order of the starts. Hence $(v,y)$ is on the right of $D$. Using $D+(b'-v,0)$ and the other point puts $(v,y)$ on the left of $D$, impossible. Here an entire disjoint crossing is on the side determined by its start, by planar separation in the strip. Since the two intervals of shifts have opposite signs, we obtain the simultaneous bound
$$
           \sup_y\operatorname{diam}\{x:(x,y)\in C\}
                \le 4\gamma+|J\setminus[-2\gamma,2\gamma]| .                     \tag{3}
$$
The endpoints themselves have singleton sections. This calculation needs no restriction on the number of times a path can return to a level. In particular with conditional probability tending to one **all** the horizontal sections of $C$ have diameter at most $5\gamma$. The same is true of the rightmost crossing, exposing from the right and reversing the shifts.

## Deterministic positions at test levels

Fix $h=1/1000$. Use strips with height $H\to h$ an integer multiple of $d$ from §1. Choose $H/d$ divisible eventually by every fixed positive integer. This is possible by rounding $h/d$ to a multiple of a factorial growing sufficiently slowly. Put the bottom at $d/2$. Such a strip has crossings in $|x|\le 4$ with probability bounded below. Indeed choose the more likely sign for the projection from zero in §1 and translate the initial point to height near $-1/4$ if going up, or $1/4$ if going down. A margin absorbs rounding. Take the displacement limit $s$ as above. In particular $|s|\le 8$.

For every fixed integer $l\ge1$ subdivide into $l$ equal horizontal subslabs. All cuts are generic. Every full crossing contains a crossing of each subslab. Their displacements concentrate on the same number $s_l$ after common subsequence extraction, since the subslabs are translates by lattice heights. We can make all these extractions simultaneously by a diagonal subsequence. They apply also to arbitrary fixed larger bounds on $|x|$.

We claim $s_l=s/l$. Choose an arbitrarily small fixed $\gamma>0$. By a finite cover restrict the bottom starts to an interval of length at most $\gamma$ with positive lower crossing probability along a further subsequence. Then the leftmost such crossing satisfies (3) and the displacement conclusions for it and its subcrossings simultaneously with probability tending to one, under the conditioning. Concatenate the displacements of one crossing from each subslab, allowing a discrepancy of at most $5\gamma$ at each intermediate level. The lower and upper endpoints are those of the full crossing. This gives
$$
                       |s-ls_l|\le 5(l-1)\gamma .
$$
The prior limits do not change under subsequences, so the claim follows.

Now for every fixed rational $v\in[0,1]$, with probability tending to one **every point on every crossing** in the bounded box at height $d/2+vH$ satisfies
$$
                 x=x_{\rm start}+vs+o(1).                                      \tag{4}
$$
For the extremal curves with starting interval of length $\gamma$ this follows up to $5(l+1)\gamma+o(1)$ for $v=j/l$ by adding the first $j$ displacements and using (3). To pass to arbitrary crossings, suppose a positive violation of fixed size has probability bounded below. Take $\gamma$ sufficiently small compared with the violation divided by $l+1$, and restrict starts by a finite cover again. Take an independent **rightmost** crossing of this class and translate the offending path to the left by $2\gamma$. Here the class imposes only the starting interval and the box, so the rightmost path has the usual extremal property. The translated path starts to the left, yet has a point to the right of the entire section of the rightmost crossing at the specified height. It must meet that crossing. By §2 applied from the right, we get an arch with start separation at least $\gamma$ before the bounded physical corrections. This contradicts §3. For negative violations use a leftmost crossing and translate the offending path to the right. This proves (4). It also holds for crossings of the middle half of the same strip, from fraction $1/4$ to $3/4$, with slope $s/h$ in the limit. The preceding proof applies verbatim using the displacement $s_2=s/2$ and subdivisions of that half by lattice heights.

## Comparing nearby frames

Take a fixed finite cyclic list of distinct unit vertical directions going around the circle with equal angular spacing $\tau$ satisfying $0<\tau<h/1000$. Use the frames in §1 approximating these directions and apply the preceding conclusions simultaneously by subsequences. Write $e_i$ for the limiting vertical and $u_i$ for the limiting horizontal of frame $i$. Associate to this frame the unoriented line direction
$$
                        \mathbb R(h e_i+s_i u_i),                             \tag{5}
$$
with $s_i$ the limit for the full strip. We show that consecutive directions (5) are equal.

For two neighbours use coordinates $(x,y)$ and $(x',y')$ respectively. Take a sequence of full crossings in the first strip, $|x|\le4$, for which (4) holds in both frames in the limit on all rational test levels, including for the middle-half crossings in the second frame. This deterministic selection is possible. Full crossings have probability bounded below, while failure on any fixed finite list of tests with any fixed tolerance has probability tending to zero. Increase the list and decrease the tolerance by diagonal selection. Use boxes $|x|,|x'|\le 10$ for the tests. On the first path $|y-y'|<h/50$ for all large indices by the choice of $\tau$. Hence it contains a subpath crossing the middle half of the second strip. This subpath in turn contains a further subpath from $y=d/2+2H/5$ to $y=d/2+3H/5$ staying between these last levels.

Pass to limits of the starting abscissas of the full crossing and the middle-half crossing, calling them $a,a'$. For the final subpath take a Hausdorff limit $K$ along a subsequence, using compactness of the space of nonempty compact subsets of a fixed compact box. This limit is connected, spans the indicated $y$ interval, and lies strictly inside both strips under test, including strictly inside the second middle half. In limiting coordinates let
$$
               L:\ x=a+(s_i/h)y,\qquad
               L':\ x'=a'+(s_{i+1}/h)(y'-h/4).
$$

We have $K\subset L\cup L'$. Indeed around any point of $K$ off both lines choose a small closed parallelogram avoiding both, with sides on test levels of the two systems. The two directions are distinct and nonparallel, so rational fractions give such parallelograms arbitrarily small. For the approximating paths use the corresponding test levels in the moving frames. By (4) no point of the final subpath can lie on any of the four sides for all sufficiently large indices. Yet the subpath must enter the interior and also extend outside, impossible. This is why control only on countably many test levels suffices.

If $L,L'$ are not parallel, $K$ must contain a nontrivial subsegment of one away from the other. Indeed it is a connected set of positive diameter in a union of two intersecting lines, a tree. Neither line is parallel to a test level of **either** system. Its generating vector has own vertical component $h$ and length at most $8+h$, so its projection on the neighbouring vertical is positive too. Near an interior point of the subsegment take a smaller neighbourhood disjoint from the other line. In that neighbourhood the approximating subpaths cannot cross any fixed finite grid of the other system's test levels for large indices, by (4). This precludes convergence to the subsegment. To see the last step explicitly, take a small closed disc centred at the interior point missing the other line and with $K$ also outside the disc somewhere. The other vertical coordinate along the line changes by a fixed positive amount between the centre and either point of the line on the disc boundary. Choose two test levels in between the central value and those two boundary values, one on either side. The approximating path has a point near the centre and continues to the boundary in at least one of its traversal directions. Any limit of these boundary contacts lies on the first line. Thus it must cross one of the forbidden test levels inside the disc. This contradiction proves that the two line directions agree.

All directions (5) must therefore coincide. Each has absolute projection on its own vertical, after normalization to unit length, at least $h/(8+h)$. But one of the chosen verticals is within $\tau$ of a perpendicular to the common direction. This violates the lower bound. Coexistence is impossible, as asserted in the [theorem](README.md).
