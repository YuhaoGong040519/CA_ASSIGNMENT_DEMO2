'''
The 01-Knapsack problem is defined as:
Given a set of K objects, each with a particular value and weight,
and a knapsack with a weight capacity W, return a set of objects `M` to
store in the knapsack such that the sum of their weights do not exceed W
and there is no other set of objects `N` not exceeding W in weight such that
the sum of values for `N` is greater than the sum of values of `M`.
'''

#TODO: complete with any necessary imports you need
from vector import Vector

def knapsack(v: Vector, w: Vector, W: int) -> Vector:
    '''
    Given a set of values and weights, whose size must be equal,
    and their indexes represents object to take, return a vector s
    such that s[i] represents `object i was taken if (s[i] is 1)
    or object i was left if (s[i] is 0)`, `s <dot> w <= W` and there
    is not other vector p such that `p <dot> w <= W` and
    `(s <dot> v) < (p <dot> v)`.
    '''
    #TODO: implement this function using an ordering, you need
    #to decide whether a powerset or a permutation order is used
    # Note: the ordering will only get you the successor[s] of a
    # candidate solution, so your implementation of this function
    # is not restricted to only a Brute-Force approach.
    raise NotImplementedError