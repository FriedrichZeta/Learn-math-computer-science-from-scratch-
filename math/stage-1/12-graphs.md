# Chapter 12. Graphs

[← Chapter 11](11-functions-and-cardinality.md) · [All chapters](README.md) · [Chapter 13 →](13-state-machines-and-invariants.md)

> [!NOTE]
> A graph is a set of dots and lines that records relationships: who is friends with whom, or which cities are joined by a road.
>
> In this chapter you will learn the formal language of graphs, the handshake lemma, trees, Euler circuits, bipartite graphs, and graph coloring. You will also store a graph in Python and run BFS to find shortest paths.
>
> **Prerequisites:** sets (Chapter 3); direct proof, contrapositive, proof by cases, and contradiction (Chapters 4 to 6); induction (Chapter 7); relations and equivalence relations (Chapter 10); functions and the pigeonhole principle (Chapter 11).

**Jump to:** [Concepts](#core-concepts) · [Examples](#worked-examples) · [Common mistakes](#common-mistakes) · [Recall check](#recall-check) · [Exercises](#exercises) · [Further reading](#further-reading)

<details>
<summary>Everything in this chapter</summary>

- [Why this matters](#why-this-matters)
- [Core concepts](#core-concepts)
  - [Graphs, vertices, edges, degrees](#graphs-vertices-edges-degrees)
  - [The handshake lemma](#the-handshake-lemma)
  - [Special graphs](#special-graphs)
  - [Walks, paths, cycles, connectedness](#walks-paths-cycles-connectedness)
  - [Trees](#trees)
  - [Euler circuits and the bridges of Königsberg](#euler-circuits-and-the-bridges-of-königsberg)
  - [Bipartite graphs and odd cycles](#bipartite-graphs-and-odd-cycles)
  - [Graph coloring](#graph-coloring)
  - [Directed graphs](#directed-graphs)
  - [Storing a graph in a computer](#storing-a-graph-in-a-computer)
  - [BFS and shortest paths](#bfs-and-shortest-paths)
- [Worked examples](#worked-examples)
  - [Example 1: Degrees, paths, and cycles](#example-1-degrees-paths-and-cycles)
  - [Example 2: The number of vertices of odd degree](#example-2-the-number-of-vertices-of-odd-degree)
  - [Example 3: BFS by hand](#example-3-bfs-by-hand)
  - [Example 4: A bipartite graph contains no odd cycle](#example-4-a-bipartite-graph-contains-no-odd-cycle)
- [Partially worked examples](#partially-worked-examples)
  - [Example A](#example-a)
  - [Example B](#example-b)
- [Common mistakes](#common-mistakes)
- [Recall check](#recall-check)
- [Exercises](#exercises)
  - [Easy](#easy)
  - [Medium](#medium)
  - [Challenging](#challenging)
  - [Mixed review](#mixed-review)
- [Further reading](#further-reading)

</details>

## Why this matters

The map in a ride-hailing app, the friendships on social media, and the links between web pages are all graphs.

The practical questions about them are graph questions too: what is the shortest route from home to the office, how many friendship steps separate two people, or how can exams be scheduled so that no student has a clash.

In programming, a graph is usually stored as a `dict` of neighbor lists, and BFS is required material in any data structures course.

In machine learning, a neural network is computed as a directed computation graph: each vertex is one operation, and backpropagation follows the edges in the opposite direction.

There are also models called *graph neural networks* that learn directly from graph-shaped data, such as molecules. This chapter covers only the foundations.

## Core concepts

### Graphs, vertices, edges, degrees

Picture five people, called a, b, c, d, e. Person a is friends with b and c, b is friends with c, and c is friends with d.

Person e has no friends yet. Draw each person as a dot and each friendship as a line. Friendship goes both ways, so the lines have no direction.

> **Definition (graph).** A **graph** G = (V, E) consists of a nonempty finite set V, whose elements are called **vertices** (singular: **vertex**), and a set E, whose elements are subsets of V with exactly two elements, called **edges**.
>
> The edge {u, v} is usually written uv. The vertices u and v are called the **endpoints** of that edge, and they are said to be **adjacent**, or **neighbors**.

Because an edge is a set of two different elements, a graph under this definition has no edge from a vertex to itself (a **loop**, which you met in Chapter 10), and it never has two edges for the same pair of vertices.

Such a graph is called a **simple graph**. In this chapter the word "graph" means a simple graph, unless stated otherwise.

> **Definition (degree).** The **degree** of a vertex v, written deg(v), is the number of edges that have v as an endpoint. In a simple graph, this equals the number of neighbors of v.

In the friendship example, V = {a, b, c, d, e} and E = {ab, ac, bc, cd}.

The degrees are deg(a) = 2, deg(b) = 2, deg(c) = 3, deg(d) = 1, and deg(e) = 0. Their sum is 8, exactly twice the number of edges. This is no coincidence.

### The handshake lemma

> **Theorem.** For every graph G = (V, E),

```math
\sum_{v \in V} \deg(v) = 2\,|E|.
```

This theorem is called the **handshake lemma**: if every guest at a party writes down how many hands they shook, the sum of all these numbers is twice the number of handshakes, because each handshake is written down by two people.

**Proof.** Count the pairs (v, e) with v ∈ V, e ∈ E, and v an endpoint of e, in two ways. Counting by vertex, each vertex v appears in exactly deg(v) pairs, so the number of pairs is the sum of all deg(v).

Counting by edge, each edge has exactly two endpoints, so each edge appears in exactly 2 pairs, and the number of pairs is 2|E|. Both ways count the same set, so the results are equal. ■

This technique is called **double counting**. The lemma has an important consequence, proved in Example 2: the number of vertices of odd degree is always even.

### Special graphs

![Figure 12.1](images/ch12-special-graphs.png)

*Figure 12.1. Some special graphs: the complete graph K₄, the cycle C₅, the complete bipartite graph K₂,₃, and a tree with 7 vertices.*

- **Complete graph** Kₙ: n vertices, and every two vertices are adjacent. Each vertex has degree n - 1, so by the handshake lemma n(n - 1) = 2|E|, and Kₙ has n(n - 1)/2 edges. For example, K₄ has 6 edges.
- **Path graph** Pₙ: vertices v₁, v₂, ..., vₙ with edges v₁v₂, v₂v₃, ..., vₙ₋₁vₙ. It has n - 1 edges.
- **Cycle graph** Cₙ with n ≥ 3: the graph Pₙ plus the edge vₙv₁. It has n edges, and every vertex has degree 2.
- **Bipartite graph**: V can be split into two disjoint parts L and R so that every edge has one endpoint in L and one endpoint in R. An example has student vertices and course vertices, where an edge means "is taking".
- **Complete bipartite graph** Kₘ,ₙ: |L| = m, |R| = n, and every vertex in L is adjacent to every vertex in R. It has mn edges.

### Walks, paths, cycles, connectedness

In the friendship example, the sequence a, b, c, a, c, d follows edges but visits a and c twice. The sequence a, b, c, d repeats no vertex. The sequence a, b, c, a returns to its start and forms a triangle.

> **Definition (walk, path, cycle).** A **walk** from u to v is a sequence of vertices v₀, v₁, ..., vₖ with v₀ = u, vₖ = v, and vᵢ₋₁vᵢ ∈ E for every i = 1, 2, ..., k.
>
> The number k, the number of edges traversed, is called the **length** of the walk; a walk of length 0 contains only v₀.
>
> A walk whose vertices are all different is called a **path**. A walk with k ≥ 3, v₀ = vₖ, and v₀, ..., vₖ₋₁ all different is called a **cycle**.

If there is a walk from u to v, then there is also a path from u to v. Take a shortest walk from u to v.

If some vertex appeared twice, say vᵢ = vⱼ with i < j, we could delete vᵢ₊₁, ..., vⱼ and get a shorter walk. That is impossible, so a shortest walk repeats no vertex.

> **Definition (connected, component).** Vertices u and v are **connected** if there is a walk from u to v. A graph G is **connected** if every two of its vertices are connected.

The relation "u is connected to v" is an equivalence relation on V (Chapter 10). It is reflexive (a walk of length 0), symmetric (reverse the walk), and transitive (join two walks).

Each of its equivalence classes, together with the edges between its members, is called a **connected component**, or just a **component**.

In the friendship example, the components are {a, b, c, d} and {e}. Because equivalence classes form a partition, every vertex lies in exactly one component.

### Trees

> **Definition (tree).** A graph that is connected and contains no cycle is called a **tree**. A vertex of degree 1 in a tree is called a **leaf**.

The folder structure on a computer and a *decision tree* in machine learning both have the shape of a tree. The tree in Figure 12.1 has 7 vertices and 6 edges.

> **Lemma.** Every tree with at least 2 vertices has a leaf.

**Proof.** Let T be a tree with n ≥ 2 vertices. Since T is connected and has two different vertices, T has at least one edge.

Every path in T contains at most n vertices, so there is a longest path v₀, v₁, ..., vₖ, and k ≥ 1. The vertex vₖ is adjacent to vₖ₋₁.

Suppose, for contradiction, that vₖ has another neighbor w. If w is not on the path, then v₀, ..., vₖ, w is a longer path, contradicting the choice of the path.

If w = vᵢ with i ≤ k - 2, then vᵢ, vᵢ₊₁, ..., vₖ, vᵢ is a cycle of length k - i + 1 ≥ 3, contradicting the fact that T has no cycles. Hence deg(vₖ) = 1, and vₖ is a leaf. ■

> **Theorem.** Every tree with n vertices has exactly n - 1 edges.

**Proof.** We use induction on n. Base case n = 1: a graph with one vertex has no edges, and 1 - 1 = 0.

Inductive step: let n ≥ 1 and suppose that every tree with n vertices has n - 1 edges. Take a tree T with n + 1 vertices.

By the lemma, T has a leaf v; let uv be the only edge at v. Delete v and the edge uv, and call the result T'.

The graph T' contains no cycle, because every cycle in T' is also a cycle in T. The graph T' is connected: for vertices x and y of T', there is a path from x to y in T, and this path does not pass through v.

The reason is that every vertex in the middle of a path has two different neighbors on the path, while v has only one neighbor, and v is neither x nor y.

So T' is a tree with n vertices, which by the inductive hypothesis has n - 1 edges. Therefore T has (n - 1) + 1 = n edges. ■

A **spanning tree** of a graph G is a tree that contains all the vertices of G and uses only edges of G. Every connected graph has a spanning tree.

As long as there is still a cycle, remove one edge of that cycle; the graph stays connected, because the two endpoints of the removed edge are still joined through the rest of the cycle.

The number of edges keeps going down, so the process stops, and the result is connected with no cycles.

### Euler circuits and the bridges of Königsberg

The city of Königsberg (now Kaliningrad) was divided by a river into four land areas joined by seven bridges. Could you cross every bridge exactly once and return to your starting point? In 1736 Euler answered no, and that answer is regarded as the beginning of graph theory.

![Figure 12.2](images/ch12-konigsberg.png)

*Figure 12.2. Left: a simplified map of Königsberg with four land areas and seven bridges. Right: its multigraph, with the degree of each vertex.*

The land areas become vertices and the bridges become edges. Because there are two bridges between the island A and the bank B, we need a **multigraph**, which may have several edges for the same pair of vertices.

The degree is counted as the number of edge ends at the vertex, and the handshake lemma still holds. In Figure 12.2, deg(A) = 5 and deg(B) = deg(C) = deg(D) = 3.

> **Definition (Euler circuit).** An **Euler circuit** is a closed walk, that is, a walk that starts and ends at the same vertex, that uses every edge exactly once.

> **Theorem (Euler).** A connected graph or multigraph (with no edges from a vertex to itself) has an Euler circuit if and only if every vertex has even degree.

**Proof of (⇒).** Suppose there is an Euler circuit, and consider a vertex v. Each time the circuit passes through v in the middle of the trip, it enters by one edge and leaves by another, so it uses two edges at v.

If the circuit starts at v, the first edge (leaving v) and the last edge (entering v) also form a pair. Since every edge is used exactly once, the edges at v are split into pairs, so deg(v) is even. ■

The converse is also true, but its proof is longer (see MCS). In Königsberg all four degrees are odd, so there is no Euler circuit.

Compare this with a **Hamiltonian circuit**, a cycle that visits every vertex exactly once. No simple condition is known for it; the problem belongs to the class of NP-complete problems, and nobody knows a fast algorithm for it.

### Bipartite graphs and odd cycles

The cycle C₄ is bipartite: label its vertices L, R, L, R in turn. In C₃ or C₅ this fails, because the last label clashes with the first.

> **Theorem.** A graph G is bipartite if and only if G contains no cycle of odd length.

The direction (⇒) is proved in Example 4. We do not prove the direction (⇐); the idea is to choose a vertex s in each component, then put the vertices whose shortest path from s has even length into L and those whose shortest path has odd length into R.

### Graph coloring

A college is scheduling exams for Calculus (C), Logic (L), Programming (P), Statistics (S), and Databases (D). Two exams may not be held at the same hour if some student takes both; the pairs that clash are CL, CP, LP, LS, PS, and SD.

Make the courses vertices and the clashes edges. A valid schedule means that two adjacent vertices get different hours.

> **Definition (coloring, chromatic number).** A **coloring** of a graph G = (V, E) with k colors is a function c : V → {1, 2, ..., k} such that c(u) ≠ c(v) for every edge uv.
>
> The **chromatic number** χ(G) is the smallest k such that G can be colored with k colors.

For the exam schedule, c(C) = 1, c(L) = 2, c(P) = 3, c(S) = 1, c(D) = 2 is a coloring with 3 colors.

Two colors are not enough, because C, L, P are all adjacent to each other and need three different colors. So χ = 3: three exam hours are enough.

Some other facts: χ(Kₙ) = n; a graph with at least one edge has χ = 2 exactly when it is bipartite; and χ(Cₙ) = 3 for odd n (Exercise 11). Computing χ for an arbitrary graph is a hard problem.

### Directed graphs

One-way relationships, such as "A follows B" on social media, need a directed graph, which you already met in Chapter 10 as a way to represent a relation: its edges are ordered pairs (u, v), drawn as arrows from u to v.

So a directed graph on V is nothing other than a relation on V. The **in-degree** deg⁻(v) is the number of arrows that end at v, and the **out-degree** deg⁺(v) is the number of arrows that start at v.

Every arrow has exactly one tail and one head, so the sum of all in-degrees and the sum of all out-degrees both equal |E|. The computation graph of a neural network is a directed graph with no directed cycles.

### Storing a graph in a computer

The **adjacency matrix** of a graph with vertices v₁, ..., vₙ is an n × n table whose entry in row i and column j is 1 if vᵢvⱼ ∈ E and 0 otherwise. For the friendship example:

| | a | b | c | d | e |
|---|---|---|---|---|---|
| a | 0 | 1 | 1 | 0 | 0 |
| b | 1 | 0 | 1 | 0 | 0 |
| c | 1 | 1 | 0 | 1 | 0 |
| d | 0 | 0 | 1 | 0 | 0 |
| e | 0 | 0 | 0 | 0 | 0 |

The matrix of an undirected graph is symmetric, its diagonal is 0, and the sum of row v equals deg(v).

An **adjacency list** records only the neighbors of each vertex, so it needs space proportional to n + |E|, not n². For large graphs with few edges, such as social networks, this saves a great deal of space.

In Python, an adjacency list fits naturally in a `dict`. Here is the graph G₇ used in Example 3 and Figure 12.3.

```python
graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "E"],
    "D": ["B", "F"],
    "E": ["B", "C", "F"],
    "F": ["D", "E", "G"],
    "G": ["F"],
}
degree = {v: len(graph[v]) for v in graph}
print(degree)                  # {'A': 2, 'B': 3, 'C': 2, 'D': 2, 'E': 3, 'F': 3, 'G': 1}
print(sum(degree.values()))    # 16, which is 2 × 8 edges
```

### BFS and shortest paths

The **distance** from s to v is the length of a shortest path from s to v. In an unweighted graph, distances are computed with **BFS** (*breadth-first search*).

BFS explores the graph layer by layer: layer 0 contains s, layer 1 contains the neighbors of s, layer 2 contains the new vertices adjacent to layer 1, and so on.

The vertices in layer k are at distance exactly k from s; the proof is in algorithms textbooks and we do not cover it here. To keep things in order, BFS uses a **queue**: first in, first out.

1. Give s distance 0 and put s in the queue.
2. While the queue is not empty, take the vertex u at the front.
3. For each neighbor v of u that has no distance yet, set distance(v) = distance(u) + 1 and put v at the back of the queue.

```python
from collections import deque
def bfs(graph, start):
    distance = {start: 0}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in distance:
                distance[v] = distance[u] + 1
                queue.append(v)
    return distance
print(bfs(graph, "A"))   # {'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2, 'F': 3, 'G': 4}
```

![Figure 12.3](images/ch12-bfs.png)

*Figure 12.3. The result of BFS from A on the graph G₇, arranged by layer; the thick edges form the BFS tree.*

If each new vertex also records its parent, that is, the vertex u that discovered it, the parent-to-child edges form a spanning tree of the component of s, called the BFS tree.

You get a shortest path to v by following parents backward from v until you reach s. For weighted graphs, such as a road map whose road segments have different lengths, we use Dijkstra's algorithm.

## Worked examples

### Example 1: Degrees, paths, and cycles

The graph G has V = {1, 2, 3, 4, 5, 6} and E = {12, 13, 23, 24, 35, 45, 56}. Find the degree of each vertex, check the handshake lemma, find the distance from 1 to 6, and decide whether G is bipartite.

1. List the neighbors: 1 is adjacent to 2, 3; 2 to 1, 3, 4; 3 to 1, 2, 5; 4 to 2, 5; 5 to 3, 4, 6; 6 to 5. So the degrees are 2, 3, 3, 2, 3, 1.
2. The sum of the degrees is 2 + 3 + 3 + 2 + 3 + 1 = 14 = 2 × 7, which matches |E| = 7. The vertices of odd degree are 2, 3, 5, 6: four vertices, an even number.
3. The path 1, 3, 5, 6 has length 3. Nothing is shorter: the only neighbor of 6 is 5, and 5 is not adjacent to 1, so there is no path of length 1 or 2. The distance from 1 to 6 is 3.
4. The vertices 1, 2, 3 are all adjacent to each other, so 1, 2, 3, 1 is a cycle of length 3. This odd cycle means that G is not bipartite (Example 4).

### Example 2: The number of vertices of odd degree

> **Proposition.** In every graph, the number of vertices of odd degree is even.

**Proof.** Let G = (V, E). Let U be the set of vertices of odd degree and W the set of vertices of even degree, so V is the disjoint union of U and W. By the handshake lemma,

```math
\sum_{u \in U} \deg(u) + \sum_{w \in W} \deg(w) = 2|E|.
```

The second sum on the left side is a sum of even numbers, so it is even. Hence the first sum, which is 2|E| minus an even number, is also even.

Let |U| = k. Each u ∈ U has odd degree, so deg(u) = 2mᵤ + 1 for some integer mᵤ, and the first sum equals 2(the sum of all mᵤ) + k.

Since this sum is even, k = (that sum) - 2(the sum of all mᵤ) is the difference of two even numbers, so k is even. ■

An application: at a party of 7 people, can everyone shake hands with exactly 3 other people? Make the people vertices and the handshakes edges. That graph has 7 vertices of degree 3, which is odd. Since 7 is odd, the proposition shows that no such graph exists.

**Self-explanation.**

(a) Why must the sum of the degrees of the vertices in W be even?  
(b) In the last step, why is k equal to the difference of two even numbers?  
(c) In the party problem, why is the graph a simple graph, so that the proposition may be used?

<details>
<summary>Answer: the self-explanation question</summary>

(a) Every degree in W is even, and a sum of even numbers is always even because 2 can be factored out.

(b) From 2(the sum of all mᵤ) + k = the first sum, we get k = the first sum - 2(the sum of all mᵤ), and both of those terms are even.

(c) Each pair of people shakes hands at most once, and nobody shakes their own hand.

</details>

### Example 3: BFS by hand

Run BFS from A on the graph G₇ (the code above), checking neighbors in the order of the lists.

| Step | Taken | New neighbors (distance) | Queue afterward |
|---|---|---|---|
| start | none | A (0) | A |
| 1 | A | B (1), C (1) | B, C |
| 2 | B | D (2), E (2) | C, D, E |
| 3 | C | none (A and E already done) | D, E |
| 4 | D | F (3) | E, F |
| 5 | E | none | F |
| 6 | F | G (4) | G |
| 7 | G | none | empty |

The layers are {A}, {B, C}, {D, E}, {F}, {G}, which matches the output of the code and Figure 12.3.

The parents are: B and C from A, D and E from B, F from D, G from F. Following parents backward from G gives the shortest path A, B, D, F, G of length 4.

The path A, C, E, F, G also has length 4; a shortest path does not have to be unique.

### Example 4: A bipartite graph contains no odd cycle

> **Proposition.** If G is bipartite, then every cycle in G has even length.

Scratch work: each edge of the cycle switches sides, and getting back to the starting side takes an even number of switches.

**Proof.** Let V be split into parts L and R so that every edge has one endpoint in L and one endpoint in R. Take a cycle v₀, v₁, ..., vₖ in G, with vₖ = v₀.

Without loss of generality, v₀ ∈ L; if not, swap the names L and R. We prove by induction that for every i = 0, 1, ..., k, the vertex vᵢ is in L if i is even and in R if i is odd.

For i = 0 this is true. Suppose the statement is true for some i < k.

Since vᵢvᵢ₊₁ is an edge, vᵢ₊₁ is in the opposite part from vᵢ; the parity of i + 1 is also opposite to the parity of i, so the statement is true for i + 1. In particular vₖ = v₀ ∈ L, so k is even. ■

It follows that C₃, C₅, and every Cₙ with n odd are not bipartite. Neither is Kₙ for n ≥ 3, because it contains a triangle.

**Self-explanation.**

(a) Why may we assume that v₀ ∈ L?  
(b) Which part of the definition of a bipartite graph is used in the inductive step?  
(c) Why does the conclusion "k is even" follow from vₖ ∈ L?

<details>
<summary>Answer: the self-explanation question</summary>

(a) The roles of L and R in the definition of bipartite are symmetric, so if v₀ ∈ R we just swap their names.

(b) The condition that every edge has one endpoint in L and one in R; that is what puts vᵢ₊₁ in the opposite part from vᵢ.

(c) If k were odd, the statement proved by induction would give vₖ ∈ R, but vₖ = v₀ ∈ L, and L and R are disjoint.

</details>

## Partially worked examples

Fill in each `___`, then open the answer below the example.

### Example A

> **Proposition.** The complete graph Kₙ has n(n - 1)/2 edges.

**Proof.** Each vertex of Kₙ is adjacent to all the other vertices, so the degree of each vertex is \_\_\_. There are n vertices, so the sum of all the degrees is \_\_\_. By the handshake lemma, this sum equals \_\_\_. So |E| = \_\_\_. ■

For n = 10, the graph K₁₀ has \_\_\_ edges.

<details>
<summary>Answer: the blanks in Example A</summary>

In order: n - 1; n(n - 1); 2|E|; n(n - 1)/2; 45. For n = 10, 10 × 9/2 = 45.

</details>

### Example B

Run BFS from 1 on the graph with adjacency list 1: [2, 3], 2: [1, 4], 3: [1, 4, 5], 4: [2, 3, 6], 5: [3, 6], 6: [4, 5].

| Step | Taken | New neighbors (distance) | Queue afterward |
|---|---|---|---|
| start | none | 1 (0) | 1 |
| 1 | 1 | 2 (1), 3 (1) | 2, 3 |
| 2 | 2 | \_\_\_ | 3, 4 |
| 3 | 3 | 5 (2) | \_\_\_ |
| 4 | \_\_\_ | 6 (3) | 5, 6 |
| 5 | 5 | none | 6 |
| 6 | 6 | none | empty |

The distance from 1 to 6 is \_\_\_, and according to the parents, one shortest path is \_\_\_. In step 3, vertex 4 is not put in the queue again because \_\_\_.

<details>
<summary>Answer: the blanks in Example B</summary>

In order: 4 (2); 4, 5; 4; 3; 1, 2, 4, 6; 4 already has a distance, because it was discovered from 2 in step 2. The parent of 6 is 4, the parent of 4 is 2, and the parent of 2 is 1.

</details>

## Common mistakes

**Forgetting the factor 2 in the handshake lemma.**

❌ **Wrong:** "the degrees are 3, 3, 2, 2, so the graph has 10 edges." The sum of the degrees counts every edge twice. Correct version: 10 = 2|E|, so |E| = 5.

**Thinking that every walk is a path.**

In the friendship example, a, b, c, a, c, d is a walk, but it is not a path because a and c appear twice. Correct version: a path may not repeat a vertex, while a walk may.

**Forgetting the word "connected" in Euler's theorem.**

Wrong "proof": "Two separate triangles have all degrees 2, so they have an Euler circuit." There is no walk from one triangle to the other, so no circuit uses all six edges. Correct version: the theorem holds only for connected graphs.

**An induction "proof" that builds upward.**

Wrong "proof" that a tree with n + 1 vertices has n edges: "Take a tree with n vertices, which has n - 1 edges. Attach a new leaf with one edge. The result is a tree with n + 1 vertices and n edges."

The error: this only covers trees built in that way, and it has not been proved that every tree with n + 1 vertices can be obtained like that. Correct version: start from an arbitrary tree with n + 1 vertices, then delete a leaf.

**Thinking that a graph containing a cycle is not bipartite.**

C₄ and C₆ contain cycles, but they are bipartite. Correct version: only cycles of odd length are an obstacle.

**Misreading the adjacency matrix.**

❌ **Wrong:** adding up all the entries and calling the result the number of edges. In an undirected graph, the edge uv is recorded in row u, column v and in row v, column u.

Correct version: the sum of all entries is 2|E|, and the degree of v is the sum of row v.

## Recall check

Answer without looking, then check against the earlier part of this chapter.

- Define simple graph and degree, then state the handshake lemma and the idea of its proof.
- What is the difference between a walk, a path, and a cycle?
- What is a tree? How many edges does a tree with n vertices have, and which vertex is deleted in the inductive step?
- When does a connected graph have an Euler circuit?
- How are bipartite graphs related to odd cycles?
- Write down the steps of BFS and name the data structure it uses.

## Exercises

Try each problem on paper first. Then tap **Answer** under it to check your work.

### Easy

**1.** The graph G has V = {a, b, c, d, e} and E = {ab, ac, ad, bc, cd, de}. Find the degree of each vertex, check the handshake lemma, and name the vertices of odd degree.

<details>
<summary>Answer 1</summary>

deg(a) = 3, deg(b) = 2, deg(c) = 3, deg(d) = 3, deg(e) = 1; the vertices of odd degree are a, c, d, e. The neighbors of a are b, c, d; the neighbors of d are a, c, e; and so on.

The sum of the degrees is 12 = 2 × 6, which matches the 6 edges, and the number of vertices of odd degree (four) is even.

</details>

**2.** Is there a simple graph whose vertices have the following degrees? If so, give an example; if not, explain why.

(a) 3, 3, 2, 2, 1.  
(b) 2, 2, 2, 2.  
(c) 3, 3, 1, 1.

<details>
<summary>Answer 2</summary>

(a) No.

(b) Yes, for example C₄.

(c) No. For (a), the sum of the degrees is 11, which is odd, but by the handshake lemma it must be 2|E|.

For (c), the sum is 8, which is even. But in a simple graph with 4 vertices, a vertex of degree 3 is adjacent to all three other vertices.

The two vertices of degree 3 are each adjacent to all other vertices, so every other vertex has degree at least 2, contradicting the degree 1.

</details>

**3.** How many edges do K₇, K₃,₄, C₈, P₆, and a tree with 10 vertices have?

<details>
<summary>Answer 3</summary>

K₇: 21; K₃,₄: 12; C₈: 8; P₆: 5; a tree with 10 vertices: 9. The calculations are 7 × 6/2 = 21 and 3 × 4 = 12; the other three come straight from the formulas n, n - 1, and n - 1.

</details>

**4.** The adjacency matrix of a graph with vertices 1, 2, 3, 4 (rows and columns in order) is as follows.

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | 0 | 1 | 1 | 0 |
| 2 | 1 | 0 | 1 | 0 |
| 3 | 1 | 1 | 0 | 1 |
| 4 | 0 | 0 | 1 | 0 |

Write its edge set, the degree of each vertex, and its adjacency list as a Python `dict`. Is this graph bipartite?

<details>
<summary>Answer 4</summary>

E = {12, 13, 23, 34}; degrees 2, 2, 3, 1; `{1: [2, 3], 2: [1, 3], 3: [1, 2, 4], 4: [3]}`; not bipartite.

The row sums give the degrees, and the sum of the degrees is 8 = 2 × 4. The graph is not bipartite because it contains the odd cycle 1, 2, 3, 1.

</details>

### Medium

**5.** A graph is called **k-regular** if every vertex has degree k. Prove that a k-regular graph with n vertices has nk/2 edges, then prove that if k is odd, then n is even.

<details>
<summary>Answer 5</summary>

**Proof.** Let G be a k-regular graph with n vertices. The sum of all the degrees is nk, so by the handshake lemma nk = 2|E| and |E| = nk/2. Now let k be odd.

Suppose, for contradiction, that n is odd. Then nk is a product of two odd numbers, so it is odd, but nk = 2|E| is even. This contradiction shows that n is even. ■

Another correct proof: if k is odd, all n vertices have odd degree, so by Example 2, n is even.

</details>

**6.** Let u and v be the only vertices of odd degree in a graph G. Prove that there is a path from u to v.

<details>
<summary>Answer 6</summary>

**Proof.** Let H be the component of G that contains u.

If w is a vertex of H, every neighbor of w is connected to w, so it is also in H. Hence the degree of w in H equals its degree in G. Suppose, for contradiction, that v is not in H. Then u is the only vertex of H with odd degree, so H, as a graph, has exactly one vertex of odd degree.

This contradicts Example 2. So v is in H, which means there is a walk from u to v, and therefore there is a path from u to v. ■

</details>

**7.** Which of these have an Euler circuit: K₅, K₄, K₂,₄, C₆, and the graph in Exercise 1? Explain.

<details>
<summary>Answer 7</summary>

K₅, K₂,₄, and C₆ have an Euler circuit; K₄ and the graph in Exercise 1 do not. All of them are connected.

The degrees in K₅ are all 4, in K₂,₄ all 4 or 2, and in C₆ all 2. K₄ is 3-regular, and the graph in Exercise 1 has vertices of odd degree.

</details>

**8.** Run BFS from s on the graph with adjacency list s: [a, b], a: [s, c], b: [s, c, d], c: [a, b, t], d: [b, e], e: [d, t], t: [c, e].

Find the layers and the distance of each vertex from s, then one shortest path from s to t.

<details>
<summary>Answer 8</summary>

Layers {s}, {a, b}, {c, d}, {t, e}; distances s = 0, a = b = 1, c = d = 2, t = e = 3; shortest path s, a, c, t.

The order in which vertices leave the queue: s (discovers a, b), a (discovers c), b (discovers d), c (discovers t), d (discovers e), then t and e. The parent of t is c and the parent of c is a.

</details>

### Challenging

**9.** Prove that in every graph with n ≥ 2 vertices there are two vertices with the same degree.

<details>
<summary>Answer 9</summary>

**Proof.** Let G have n ≥ 2 vertices. The degree of each vertex is one of 0, 1, ..., n - 1.

A vertex of degree 0 and a vertex of degree n - 1 cannot both be present, because a vertex of degree n - 1 is adjacent to all other vertices, including the one of degree 0.

So the degrees of all the vertices lie in {0, 1, ..., n - 2} or in {1, 2, ..., n - 1}, and each of these sets has n - 1 elements.

The function "vertex to its degree" maps n vertices to a set with n - 1 elements, so by the pigeonhole principle (Chapter 11) it is not injective. This means there are two different vertices with the same degree. ■

</details>

**10.** Find the error in the following "proof", then give a counterexample to its claim. Claim: every graph with n vertices and n - 1 edges is a tree. "Proof": We use induction on n.

For n = 1, the graph has 0 edges and is a tree. Assume the claim is true for n. Take a graph G with n + 1 vertices and n edges. The graph G has a leaf v.

Delete v and its edge; what remains has n vertices and n - 1 edges, so it is a tree by the inductive hypothesis. Put v back with one edge to that tree; the result is still a tree.

<details>
<summary>Answer 10</summary>

The error is in the sentence "The graph G has a leaf v". The lemma about leaves holds only for trees, but we do not yet know that G is a tree; that is exactly what we are trying to prove.

Counterexample: the triangle C₃ plus one isolated vertex. This graph has 4 vertices and 3 edges, but it is not connected, so it is not a tree, and indeed it has no leaf.

The correct statement: a connected graph with n vertices and n - 1 edges is a tree.

</details>

**11.** Prove that for every odd number n ≥ 3, χ(Cₙ) = 3.

<details>
<summary>Answer 11</summary>

**Proof.** Let Cₙ have vertices v₁, ..., vₙ and edges vᵢvᵢ₊₁ for 1 ≤ i ≤ n - 1 together with vₙv₁.

First, χ(Cₙ) ≥ 3. Cₙ has an edge, so one color is not enough. Suppose, for contradiction, that c is a coloring with 2 colors.

Let L = c⁻¹({1}) and R = c⁻¹({2}). The two endpoints of every edge have different colors, so every edge has one endpoint in L and one in R, and hence Cₙ is bipartite. But Cₙ is itself a cycle of odd length, contradicting Example 4.

Second, χ(Cₙ) ≤ 3. Color with c(vᵢ) = 1 if i is odd and i < n, c(vᵢ) = 2 if i is even, and c(vₙ) = 3.

For 1 ≤ i ≤ n - 2, the vertices vᵢ and vᵢ₊₁ have indices less than n with different parities, so their colors are 1 and 2 in some order.

Since n is odd, n - 1 is even, so c(vₙ₋₁) = 2 ≠ 3 = c(vₙ). Finally, c(vₙ) = 3 ≠ 1 = c(v₁). So c is a coloring with 3 colors, and χ(Cₙ) = 3. ■

</details>

**12.** (Programming) Write a Python function `euler_condition(graph)` that returns `True` exactly when the graph (given as an adjacency list) is connected and all its vertices have even degree. Use the `bfs` function above. Test it on Königsberg, writing double edges as repeated neighbors.

<details>
<summary>Answer 12</summary>

The following function checks the parity of the degrees first, then uses `bfs` to test connectedness: a graph is connected exactly when BFS from one vertex gives a distance to every vertex. For Königsberg the result is `False`.

```python
def euler_condition(graph):
    if any(len(graph[v]) % 2 == 1 for v in graph):
        return False
    start = next(iter(graph))    # the first vertex
    return len(bfs(graph, start)) == len(graph)

konigsberg = {"A": ["B", "B", "C", "C", "D"], "B": ["A", "A", "D"],
              "C": ["A", "A", "D"], "D": ["A", "B", "C"]}
print(euler_condition(konigsberg))   # False
```

</details>

### Mixed review

**13.** (Chapter 11) Prove that f : ℤ → ℤ with f(n) = 5 - n is bijective and that f⁻¹ = f.

<details>
<summary>Answer 13</summary>

**Proof.** For every n ∈ ℤ, f(f(n)) = 5 - (5 - n) = n. So g = f satisfies g(f(n)) = n and f(g(n)) = n for every n ∈ ℤ, which means that f is its own inverse.

By the theorem in Chapter 11, a function that has an inverse is bijective, so f is bijective, and f⁻¹ = f. ■

</details>

**14.** (Chapter 7) Prove by induction that n! ≥ 2ⁿ⁻¹ for every n ∈ ℕ.

<details>
<summary>Answer 14</summary>

**Proof.** Base case n = 1: 1! = 1 = 2⁰.

Inductive step: let n ∈ ℕ and suppose n! ≥ 2ⁿ⁻¹. Then (n + 1)! = (n + 1) × n! ≥ (n + 1) × 2ⁿ⁻¹ ≥ 2 × 2ⁿ⁻¹ = 2ⁿ, because n + 1 ≥ 2.

So the statement is true for n + 1, and by the principle of induction it is true for every n ∈ ℕ. ■

</details>

## Further reading

- [Mathematics for Computer Science, Lehman, Leighton & Meyer (PDF, 2018 version)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf): Chapter 12 (Simple Graphs) and Sections 10.1 to 10.3 (directed graphs).
- [MIT 6.1200J, readings for each lecture](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/): lectures 11 to 14.
- Extra practice: the problems at the end of each MCS section named above.

---

[← Chapter 11](11-functions-and-cardinality.md) · [All chapters](README.md) · [Chapter 13 →](13-state-machines-and-invariants.md)
