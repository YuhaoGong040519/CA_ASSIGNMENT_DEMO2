'''
Concrete implementation of RangeSet: a mutable subset of
{1 + offset, 2 + offset, ..., K + offset}.
'''
from __future__ import annotations

from sets import RangeSet


class MutableRangeSet(RangeSet):
	'''
	Represents an arbitrary subset of the fixed universe
	{1 + offset .. K + offset}. The set starts empty; elements
	are added or removed with add() and remove().
	'''

	def __init__(self, k: int, offset: int = 0) -> None:
		# k: universe size K; offset: shifts {1..K} to {1+offset..K+offset}
		super().__init__(k, offset)
		self._elements: set[int] = set()

	def add(self, v: int) -> bool:
		'''Add v if it is in range and not already present.'''
		if not self.is_valid(v) or v in self._elements:
			return False
		self._elements.add(v)
		return True

	def remove(self, v: int) -> bool:
		'''Remove v if it is in range and currently present.'''
		if not self.is_valid(v) or v not in self._elements:
			return False
		self._elements.remove(v)
		return True

	def contains(self, v: int) -> bool:
		'''Membership test; out-of-range values are not contained.'''
		if not self.is_valid(v):
			return False
		return v in self._elements

	def is_subset(self, other: RangeSet) -> bool:
		'''
		Return True iff other is a subset of this set (other ⊆ self).
		Compares membership over the shared universe of other.
		'''
		if not isinstance(other, RangeSet):
			return NotImplemented
		lo = 1 + other.offset
		hi = other.size + other.offset
		for v in range(lo, hi + 1):
			if other.contains(v) and not self.contains(v):
				return False
		return True

	def __eq__(self, other: object) -> bool:
		'''
		Equality over universe (size, offset) and element membership.
		Different RangeSet implementations may compare equal.
		'''
		if not isinstance(other, RangeSet):
			return NotImplemented
		if self.size != other.size or self.offset != other.offset:
			return False
		lo = 1 + self.offset
		hi = self.size + self.offset
		for v in range(lo, hi + 1):
			if self.contains(v) != other.contains(v):
				return False
		return True

	def __str__(self) -> str:
		'''Human-readable set notation, e.g. {1, 3, 5}.'''
		inner = ', '.join(str(x) for x in sorted(self._elements))
		return '{' + inner + '}'

	def __repr__(self) -> str:
		'''Debug representation with constructor parameters and elements.'''
		sorted_vals = sorted(self._elements)
		return (
			f'MutableRangeSet(k={self.size}, offset={self.offset}, '
			f'elements={sorted_vals!r})'
		)

	def __len__(self) -> int:
		'''Number of elements currently in the subset.'''
		return len(self._elements)
