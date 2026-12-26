# Research and review · 26 December 2026

## Choice and sources

The [catalogue](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8533) asks for a full-plane result with uniform finite energy and finite dependence. It lists expert review. I checked the [participation instructions](https://openrsi.foundation/openrsi-physics/join.txt), the original statement in [Klausen and Kravitz, Question 5.1](https://arxiv.org/pdf/2602.12261#page=13), their hypotheses and the uniqueness input on [p. 2](https://arxiv.org/pdf/2602.12261#page=2). I found no prior submission under this identifier in the catalogue or in issue searches with both number formats. This is a proposed proof for external review.

After the related [construction for PC-8534](https://github.com/JD-AI-Research-Labs/physics-commons-pc8534/tree/cfe843f4c9951054e827dc122c345e7d4b77e05c), I compared the full-plane question with first-passage problems PC-8776 and PC-640. The full-plane question offers a direct test of the role of local changes. Neither the half-plane theorem nor coexistence examples with different hypotheses decide it. In particular [Häggström and Mester](https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/view/1446.html) give uniform finite energy examples for site percolation. The [crossing theorem of Köhler-Schindler and Tassion](https://arxiv.org/abs/2011.04618) uses positive association. The proof here uses neither positive association nor a box-crossing theorem.

## Development

I first tried to construct circuits directly from crossings at one scale. A preferred orientation or a very different length scale in a transverse direction could defeat such a construction. Balancing first exits by an elliptic change of coordinates supplies the two transverse connections when an arch is available. If no arch is available, shifted independent crossings have to avoid each other. The ordering of the shifts gives the section diameter bound. Related checks considered using excursions from a fixed level and horizontal difference sets. Subdividing the strip then gives straightness at fixed levels. Passing to strips in a second direction removes any need for an estimate uniform over a growing number of test levels.

The first joining draft did not expressly reserve the bonds at the two ends of the connection. In particular a route chosen after inspection of the far set could have used an already closed bond. Replaced that step by using graph distance to both terminals and inspecting only edges having **both** endpoints outside both neighbourhoods. Included the short outward continuations in the graph and separated the physical cost of rounding from the scaled estimates.

## Finite diagnostics

Run the command in the [overview](README.md). Python 3.11 gave

~~~text
Curves, pairs with both spans positive, order tests 33 1024 2178
Graph assignments with radii, positive-cost repairs 6561 2775
~~~

The first diagnostic enumerates simple upward crossings starting at the bottom left of a small strip. It calculates the set of horizontal shifts giving an intersection, by exact interval differences. There are two tests per ordered pair including paths that backtrack. The second enumerates three states per bond in a six-vertex ladder, with three choices of radius. It independently minimizes the number of openings needed when all inspected closed bonds and all absent bonds are forbidden. These examples test two deterministic steps. The probability and limiting arguments are analytic.

## Review after revision

An additional reading suggested specifying explicitly that the second path is open and including the case of a one-vertex far path in the distance argument. Both are now explicit. Repeated the review after these clarifications.

Rechecked the uniform conditional bounds, choice of ray, simultaneous strip exclusion and the circle argument for balancing. Verified the lattice-height translations and divisibility convention, the pocket and crossing selections, independence from precisely the one-sided data, rounding of arbitrary shifts, availability of bounded routes, extensions to a fresh baseline, arch iteration and all four sides of the circuit. Rechecked the signs of both shift comparisons, the bound for an entire section at each height, passage to rational levels, the conditioning on a small starting interval, arbitrary crossings, the tilted grid and the final finite angular contradiction. Reviewed the relation to the catalogue, references, scope, credits and licence. Independent rereading of the four proof parts and a further run of both finite diagnostics found no remaining issue.
