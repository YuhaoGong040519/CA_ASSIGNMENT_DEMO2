'''
Lexicographic (binary counting) order on the powerset of {1+offset..K+offset}.
'''

from __future__ import annotations

from order import PowersetOrder
from sets import RangeSet
from vector import Vector
from mutable_range_set import MutableRangeSet


def _bits_from_subset(sub: RangeSet, k: int) -> list[int]:
	'''Membership bits for j=0..k-1 mapping to element (offset+1+j).'''
	return [1 if sub.contains(1 + sub.offset + j) else 0 for j in range(k)]


def _membership_int(bits: list[int]) -> int:
	'''Pack bits into an integer; bit j is weight 2^j (element offset+1+j is LSB).'''
	r = 0
	for j, b in enumerate(bits):
		if b:
			r |= 1 << j
	return r


def _subset_from_bits(bits: list[int], k: int, offset: int) -> MutableRangeSet:
	'''Build a subset from a length-k membership bit list.'''
	out = MutableRangeSet(k, offset)
	for j in range(k):
		if bits[j]:
			out.add(1 + offset + j)
	return out


def _cv_from_bits(bits: list[int]) -> Vector:
	'''
	Characteristic vector for this order: cv[j] is 1 iff element (offset+1+j) is in the subset.
	Vector stores bits reversed internally; as_is=True preserves indexing cv[j] <-> bit j.
	'''
	return Vector(list(reversed(bits)), as_is=True)


def _bits_from_cv(cv: Vector, k: int) -> list[int]:
	return [cv[j] for j in range(k)]


class LexicalPowersetOrder(PowersetOrder):
	'''
	Stateless powerset order: subsets sorted by increasing binary rank.
	Bit j is 1 iff element (offset+1+j) is present; rank = sum_j b_j * 2^j.
	'''

	@classmethod
	def to_characteristic_vector(cls, s: RangeSet) -> Vector:
		k = s.size
		bits = _bits_from_subset(s, k)
		return _cv_from_bits(bits)

	@classmethod
	def from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> RangeSet:
		k = s.size
		offset = s.offset
		bits = _bits_from_cv(cv, k)
		return _subset_from_bits(bits, k, offset)

	@classmethod
	def rank(cls, s: RangeSet) -> int:
		k = s.size
		bits = _bits_from_subset(s, k)
		return _membership_int(bits)

	@classmethod
	def rank_from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> int:
		k = s.size
		if len(cv) != k:
			raise ValueError('characteristic vector length must match domain size')
		bits = _bits_from_cv(cv, k)
		return _membership_int(bits)

	@classmethod
	def unrank(cls, r: int, s: RangeSet) -> RangeSet:
		k = s.size
		offset = s.offset
		mask = (1 << k) - 1 if k else 0
		r &= mask
		bits = [1 if (r >> j) & 1 else 0 for j in range(k)]
		return _subset_from_bits(bits, k, offset)

	@classmethod
	def unrank_to_characteristic_vector(cls, r: int, s: RangeSet) -> Vector:
		sub = cls.unrank(r, s)
		return cls.to_characteristic_vector(sub)

	@classmethod
	def generate_all(cls, s: RangeSet) -> list[RangeSet]:
		k = s.size
		offset = s.offset
		return [cls.unrank(r, MutableRangeSet(k, offset)) for r in range(1 << k)]

	@classmethod
	def generate_all_as_characteristic_vector(cls, s: RangeSet) -> list[Vector]:
		k = s.size
		offset = s.offset
		return [
			cls.unrank_to_characteristic_vector(r, MutableRangeSet(k, offset))
			for r in range(1 << k)
		]

	@classmethod
	def successor(cls, s: RangeSet) -> RangeSet | None:
		# Next subset in binary counting order without calling rank/unrank.
		k = s.size
		offset = s.offset
		if k == 0:
			return None
		bits = _bits_from_subset(s, k)
		r = _membership_int(bits)
		if r == (1 << k) - 1:
			return None
		nr = r + 1
		nbits = [1 if (nr >> j) & 1 else 0 for j in range(k)]
		return _subset_from_bits(nbits, k, offset)

	@classmethod
	def successor_from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> Vector | None:
		k = s.size
		if k == 0:
			return None
		if len(cv) != k:
			raise ValueError('characteristic vector length must match domain size')
		bits = _bits_from_cv(cv, k)
		r = _membership_int(bits)
		if r == (1 << k) - 1:
			return None
		nr = r + 1
		nbits = [1 if (nr >> j) & 1 else 0 for j in range(k)]
		return _cv_from_bits(nbits)
