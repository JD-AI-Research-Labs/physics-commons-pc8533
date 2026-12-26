# 1. Choosing the macroscopic coordinates

Suppose there is an infinite open cluster with positive probability. Then the origin belongs to one with probability $p>0$, by countability and translation invariance. Condition on this latter event for the choice of scales only. Choose a measurable infinite simple open path from the origin, for instance by always taking the first unused neighbour allowing infinite continuation off the prefix. Interpolate the path linearly at unit speed in the original Euclidean metric, called **physical** distance below.

## No fixed-width strip

Almost surely no infinite open path from the origin lies in a fixed-width strip in any direction, simultaneously. Here is a uniform version. For a fixed integer $a\ge1$ consider a path reaching distance $r$ in a strip through the origin of half-width $a$. Up to its first reaching that distance we can replace the axis by a member of an angular net of size $O(r)$, increasing the half-width to $a+2$. In one of the two senses it must advance at least $r/2$ along that axis for large $r$.

Use transverse cuts spaced five apart in the enlarged strip, displaced generically to miss lattice vertices. Each meets at most $C_a$ bonds, uniformly in direction, by counting lattice points in a fixed-radius neighbourhood of the cut segment. Different cut sets are disjoint. Conditional even on all edges off one set, all its bonds are closed with probability at least $\delta^{C_a}$ by successive conditioning. Thus the probability of the required crossing is at most $O(r)(1-\delta^{C_a})^{\lfloor r/10\rfloor-2}$ by the union bound. Let $r$ grow and then take the countable union in $a$. Arbitrary offsets of strips containing the origin are covered by increasing $a$.

For each fixed $a$, almost surely some finite prefix has absolute projection greater than $a$ in **every** direction, with the witnessing point depending on the direction. Indeed the strict inequalities for the points of the path give an open cover of the unit circle. Use a finite subcover.

## Balancing the exit directions

For each integer $m\ge1$ we will find an invertible linear map $T=T_m$ with operator norm at most $1/m$. View the path in coordinates $Tz$, called **scaled** coordinates. Independently choose a radius $r$ uniformly in $[1,2]$. At the first exit to radius $r$ let $u$ be the unit direction of the exit point from the origin. We can arrange
$$
                         E[uu^{\mathsf T}]=I/2.                 \tag{1}
$$
The expectation includes the path conditioned as above. The maps are deterministic.

In detail, for $z$ in the closed complex unit disc, write $z=t e^{2\mathrm i\theta}$. Take a symmetric positive map with eigenvectors in directions $\theta,\theta+\pi/2$, and respective eigenvalues
$$
          (mL)^{-1/2}(L/m)^{t/2},\qquad (mL)^{-1/2}(L/m)^{-t/2},
$$
where $L>m$. This family is continuous also at zero. The complex function
$$
                    f(z)=E[(u_1+\mathrm i u_2)^2]
$$
is continuous. For each fixed path the first reaching time as a function of radius is increasing and finite. At every continuity radius it varies continuously under perturbation of the map, by uniform convergence on compact time intervals and comparison with slightly smaller and larger radii. The exceptional radii have measure zero. Bounded convergence gives the assertion.

On $|z|=1$ the factors are $1/m,1/L$. With probability arbitrarily near one, a fixed finite prefix suffices to exceed physical projection $2m$ in every direction, by the preceding observation. On that event the second scaled coordinate in this basis at exit is bounded by the prefix length divided by $L$. Consequently for large enough $L$, uniformly on the boundary, $\operatorname{Re}(f(z)\bar z)>0$. A continuous vector field pointing strictly outwards on the boundary must vanish somewhere in the disc. Otherwise $-f/|f|$ would have a fixed point by Brouwer's theorem, which is impossible on that boundary. A zero is exactly (1).

In every unit direction $e$ we now have $\Pr(|u\cdot e|\ge1/2)\ge1/3$. Returning to the **unconditioned** law, with probability at least $p/3$ there is an open path in the scaled disc of radius two with projection span at least $1/2$ in direction $e$. We may take the path from zero. The projection property holds for each chosen direction, without requiring the same event for several directions.

## Strip coordinates

Work along $m\to\infty$ and write $\epsilon=\|T_m\|\to0$. Each physical displacement of bounded length becomes $O(\epsilon)$. A desired scaled translation can be realized to within $\epsilon$ by rounding its preimage to the nearest physical lattice vector. In particular we can put a projection crossing at a prescribed location up to this error.

We use orthogonal coordinates $(x,y)$ **after** applying $T_m$. The horizontal direction is parallel to $T_m w$ for a primitive integer vector $w$ with
$$
                  b=|T_m w|\longrightarrow0 .
$$
Any prescribed limiting direction can be used. Round the preimage of a vector of length $\sqrt\epsilon$ in that direction, then divide out the common divisor. Rotate the chosen horizontal by $\pi/2$ to define the vertical. We can work with any sequence of such frames. The lattice heights are exactly $d\mathbb Z$ where $d=|\det T_m|/b$, by primitivity. In particular $0<d\le\epsilon$ by considering the two unit steps. Any height translation in $d\mathbb Z$ can be performed by a lattice translation with arbitrary prescribed horizontal component to within $b$, by adding a multiple of $w$.

Cuts will be generic, meaning that they avoid all vertices. In particular parallel cuts at heights $(j+1/2)d$ are generic. On traversing a line segment we allow a partial first or last bond up to a cut. The entire bond must be open. A crossing of a strip is a simple path from one bounding line to the other with all intermediate points strictly inside. From a longer open path reaching both lines we obtain such a crossing by taking the last contact with the first line before the first hit of the other line and erasing loops. If side bounds are used, they only constrain the horizontal range of the path. Directions, positions and dimensions of the regions under consideration are deterministic.

All arguments about operators, lengths and regions in these coordinates allow arbitrary eccentricity of the maps. In particular small scaled distance need not imply a bounded physical distance. We control the cost of making connections in the physical metric throughout.
