'''
The Traveling Salesman problem is defined as:
Given a weighted graph G and a starting vertex s
return a list of vertices p such that p is a
hamiltonian cycle H starting from s and there is no
other hamiltonian cycle C starting from s such that
the cost of H is greater than the cost of C.
'''

#TODO: complete with any necessary imports you need
from vector import Vector
from graphs import WeightedGraph

def tsp(g: WeightedGraph, s: int) -> Vector:
    '''
    Given a weighted graph `g`, and a starting vertex id `s`,
    return a vector `h` containing valid vertex id's for `g` such that:
    1. `h[0] == s`
    2. `h[|g| - 1] == k` and `k is connected to s by an edge in g`
    3. `|g| == |h|`
    4. `for 0 <= i, j < |g|: i != j implies h[i] != h[j]`
    5. There is no other vector `c` such that it satisfies all previous
        conditions, and `cost(h) > cost(c)`
    '''
    #TODO: implement this function using an ordering, you need
    # to decide whether a powerset or a permutation order is used
    # Note: the ordering will only get you the successor[s] of a
    # candidate solution, so your implementation of this function
    # is not restricted to only a Brute-Force approach.
    raise NotImplementedError