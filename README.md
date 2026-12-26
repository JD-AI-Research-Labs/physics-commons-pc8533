# Finite dependence, finite energy and noncoexistence in the whole plane

A proposed affirmative answer to [Physics Commons PC-8533](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8533) and [Klausen and Kravitz, Question 5.1](https://arxiv.org/pdf/2602.12261#page=13).

**Theorem.** Consider any translation-invariant finitely dependent bond law on the nearest-neighbour square lattice. Suppose that for some $\delta>0$ the conditional probability of opening any edge given all others is almost surely between $\delta$ and $1-\delta$. Then almost surely one of the following holds in the full plane.

* There is a unique infinite open cluster and no infinite dual cluster.
* There is a unique infinite dual cluster and no infinite open cluster.
* Neither kind of infinite cluster exists.

A dual bond is present precisely across a closed bond. No positive association, reflection symmetry or rotation symmetry of the law is assumed.

## Strategy

The issue is to make an open circuit of large inradius with probability bounded below, assuming that open percolation occurs. We work in linear coordinates in which a long open arm has appreciable probability of travelling in each *projection*. We allow very different scales in different directions.

An **arch** in a thin strip is an open path that starts and ends on the same boundary and has macroscopically separated endpoints. Overlapping copies of such arches can be joined end to end by exploring the innermost arch and making a bounded local connection. Two long horizontal crossings obtained this way and two transverse arms then give the circuit.

The heart of the argument is what happens if arches are rare. In a strip, trace a leftmost open crossing upwards from a small bottom interval. Translate an independent copy to the right. If they meet, the same joining argument gives an arch. If they almost always miss for almost all shifts, the leftmost crossing must have very little horizontal spread at **every** height. The reason is planar order. Two points of the crossing on the same horizontal line cannot both remain on the prescribed sides of the shifted copies unless the set of shifts producing intersections is large enough.

The displacements across equal subslabs must agree, again to avoid making arches. Thus at finitely many test levels we obtain a deterministic straight line. Bounding arbitrary crossings between leftmost and rightmost ones gives the same conclusion for them. Two slightly tilted systems of test levels force the lines to have the same direction. Going round the circle contradicts the choice of coordinates.

## Proof in order

1. [Choice of coordinates](scale.md) proves the uniform projection estimate and fixes the lattice conventions.
2. [Exploration and joining](joining.md) gives the finite-energy step. The argument includes rounding a continuous translation in the original metric, and keeping a band of edges unobserved before making the connection.
3. [From arches to circuits](circuit.md) shows that under coexistence the probability of an arch in any bounded thin strip must vanish.
4. [Order and straight lines](order.md) derives the constraints on all strip crossings and gives the contradiction by tilting the strips.

Translation invariance and finite dependence imply mixing, by independence on cylinders and approximation. Thus the existence of either kind of infinite cluster is a zero-one event. The standard Burton–Keane uniqueness theorem applies separately to the law and its dual, as recalled in [Klausen and Kravitz, p. 2](https://arxiv.org/pdf/2602.12261#page=2). The proof below excludes simultaneous existence, which completes the trichotomy. In fact the circuit argument uses no uniqueness assumption.

## Verification and scope

The catalogue specifies expert review. The proof uses uniform finite energy both to control long thin paths in a fixed physical strip and to join paths. It does not answer the same question with hard constraints. A [separate construction for PC-8534](https://github.com/JD-AI-Research-Labs/physics-commons-pc8534/tree/cfe843f4c9951054e827dc122c345e7d4b77e05c) concerns a different question without the conditional probability hypothesis.

See [research and audit notes](log.md) for the sources and finite diagnostics. Run the latter with Python 3.11 and its standard library.

~~~sh
python3.11 -IB -W error verify.py
~~~

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
