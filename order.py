'''
This module contains two interfaces for powerset ordering and
permutation ordering.
'''

from abc import ABC, abstractmethod
from typing import final
from sets import RangeSet
from vector import Vector

class PowersetOrder(ABC):
    '''
    This interface represents a set of functions associated
    with a particular order in which to generate the powerset
    of a set {1..K}, or more generally, for a set {1 + offset..K + offset}.
    '''

    @final
    def __init__(self) -> None:
        # This enforces that not instance can be constructed
        # Since subclasses will be unable to override this method
        pass

    @classmethod
    @abstractmethod
    def generate_all(cls, s: RangeSet) -> list[RangeSet]:
        '''
        Generate all subsets of a set {1 + offset..K + offset} in a particular order.
        Note: argument `s` defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def generate_all_as_characteristic_vector(cls, s: RangeSet) -> list[Vector]:
        '''
        Generate all subsets, as characteristic vectors, of a set {1 + offset..K + offset}
        in a particular order.
        Note: argument `s` defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def rank(cls, s: RangeSet) -> int:
        '''
        Returns the rank, or index, of a subset of {1 + offset..K + offset} in
        a particular order.
        Note: argument `s` also defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def rank_from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> int:
        '''
        Returns the rank, or index, of a subset of {1 + offset..K + offset} in
        a particular order, where the subset is represented as a characteristic vector.
        Note: argument `s` does not define the subset but the domain {1 + offset..K + offset}
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def unrank(cls, r: int, s: RangeSet) -> RangeSet:
        '''
        Returns the subset of {1 + offset..K + offset} for a rank, or index, in
        a particular order.
        Note: argument `s` defines the domain {1 + offset..K + offset}
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def unrank_to_characteristic_vector(cls, r: int, s: RangeSet) -> Vector:
        '''
        Returns the subset, represented as a characteristic vector,  of {1 + offset..K + offset}
        for a rank, or index, in a particular order.
        Note: argument `s` defines the domain {1 + offset..K + offset}
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def successor(cls, s: RangeSet) -> RangeSet | None:
        '''
        Returns the successor subset for a particular order, if the provided
        subset is the last element in the order, then `None` is returned as
        successor.
        Note: argument `s` also defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def successor_from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> Vector | None:
        '''
        Returns the successor subset, as a characteristic vector, for a particular
        order, if the provided subset is the last element in the order, then `None`
        is returned as successor.
        Note: argument `s` defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError

    @classmethod
    @abstractmethod
    def to_characteristic_vector(cls, s: RangeSet) -> Vector:
        '''
        Returns the characteristic vector representation of a subset, this
        characteristic vector representation will depend on the order.
        Note: argument `s` also defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> RangeSet:
        '''
        Returns the subset represented by a characteristic vector representation,
        the characteristic vector representation will depend on the order.
        Note: argument `s` defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError
    

class PermutationOrder(ABC):
    '''
    This interface represents a set of functions associated
    with a particular order in which to generate all permutations
    of a set {1..K}, or more generally, for a set {1 + offset..K + offset}.
    '''

    @final
    def __init__(self) -> None:
        # This enforces that not instance can be constructed
        # Since subclasses will be unable to override this method
        pass

    @classmethod
    @abstractmethod
    def generate_all(cls, s: RangeSet) -> list[list[int]]:
        '''
        Generate all permutations of a set {1 + offset..K + offset} in a particular order.
        Note: argument `s` defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def generate_all_as_characteristic_vector(cls, s: RangeSet) -> list[Vector]:
        '''
        Generate all permutations, as characteristic vectors, of a set {1 + offset..K + offset}
        in a particular order.
        Note: argument `s` defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def rank(cls, p: list[int], s: RangeSet) -> int:
        '''
        Returns the rank, or index, of a permutation of {1 + offset..K + offset} in
        a particular order.
        Note: argument `s` defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def rank_from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> int:
        '''
        Returns the rank, or index, of a permutation of {1 + offset..K + offset} in
        a particular order, where the permutation is represented as a characteristic vector.
        Note: argument `s` defines the domain {1 + offset..K + offset}
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def unrank(cls, r: int, s: RangeSet) -> list[int]:
        '''
        Returns the permutation of {1 + offset..K + offset} for a rank,
        or index, in a particular order.
        Note: argument `s` defines the domain {1 + offset..K + offset}
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def unrank_to_characteristic_vector(cls, r: int, s: RangeSet) -> Vector:
        '''
        Returns the permutation, represented as a characteristic vector,
        of {1 + offset..K + offset} for a rank, or index, in a particular order.
        Note: argument `s` defines the domain {1 + offset..K + offset}
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def successor(cls, p: list[int], s: RangeSet) -> list[int] | None:
        '''
        Returns the successor permutation for a particular order, if the provided
        permutation is the last element in the order, then `None` is returned as
        successor.
        Note: argument `s` defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def successor_from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> Vector | None:
        '''
        Returns the successor permutation, as a characteristic vector, for a particular
        order, if the provided permutation is the last element in the order, then `None`
        is returned as successor.
        Note: argument `s` defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError

    @classmethod
    @abstractmethod
    def to_characteristic_vector(cls, p: list[int], s: RangeSet) -> Vector:
        '''
        Returns the characteristic vector representation of a permutation,
        this characteristic vector representation will depend on the order.
        Note: argument `s` defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError
    
    @classmethod
    @abstractmethod
    def from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> list[int]:
        '''
        Returns the permutation represented by a characteristic vector
        representation, the characteristic vector representation will
        depend on the order.
        Note: argument `s` defines the domain {1 + offset..K + offset}.
        '''
        raise NotImplementedError