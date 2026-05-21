'''
Binary-reflected Gray code (minimal change) order on the powerset.
Consecutive subsets differ by exactly one element flip.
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
	'''Pack membership bits into an integer (bit j has weight 2^j).'''
	r = 0
	for j, b in enumerate(bits):
		if b:
			r |= 1 << j
	return r


def _subset_from_bits(bits: list[int], k: int, offset: int) -> MutableRangeSet:
	out = MutableRangeSet(k, offset)
	for j in range(k):
		if bits[j]:
			out.add(1 + offset + j)
	return out


def _cv_from_bits(bits: list[int]) -> Vector:
	return Vector(list(reversed(bits)), as_is=True)


def _bits_from_cv(cv: Vector, k: int) -> list[int]:
	return [cv[j] for j in range(k)]


def _bin_to_gray(i: int) -> int:
	'''Standard binary-to-Gray mapping: g = i XOR (i >> 1).'''
	return i ^ (i >> 1)


def _gray_to_bin(g: int) -> int:
	'''Inverse Gray-to-binary (iterative XOR-down).'''
	x = g
	y = g >> 1
	while y:
		x ^= y
		y >>= 1
	return x


class MinimalChangePowersetOrder(PowersetOrder):
	'''
	Stateless powerset order via binary reflected Gray code.
	Subset at index i has membership bits equal to the k-bit integer (i XOR (i >> 1)).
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
		'''Index i such that Gray(i) equals the subset's membership bitmask.'''
		k = s.size
		mask = (1 << k) - 1 if k else 0
		bits = _bits_from_subset(s, k)
		m = _membership_int(bits) & mask
		return _gray_to_bin(m) & mask

	@classmethod
	def rank_from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> int:
		k = s.size
		if len(cv) != k:
			raise ValueError('characteristic vector length must match domain size')
		mask = (1 << k) - 1 if k else 0
		bits = _bits_from_cv(cv, k)
		m = _membership_int(bits) & mask
		return _gray_to_bin(m) & mask

	@classmethod
	def unrank(cls, r: int, s: RangeSet) -> RangeSet:
		k = s.size
		offset = s.offset
		mask = (1 << k) - 1 if k else 0
		r &= mask
		m = _bin_to_gray(r) & mask
		bits = [1 if (m >> j) & 1 else 0 for j in range(k)]
		return _subset_from_bits(bits, k, offset)

	@classmethod
	def unrank_to_characteristic_vector(cls, r: int, s: RangeSet) -> Vector:
		sub = cls.unrank(r, s)
		return cls.to_characteristic_vector(sub)

	@classmethod
	def generate_all(cls, s: RangeSet) -> list[RangeSet]:
		k = s.size
		offset = s.offset
		domain = MutableRangeSet(k, offset)
		return [cls.unrank(r, domain) for r in range(1 << k)]

	@classmethod
	def generate_all_as_characteristic_vector(cls, s: RangeSet) -> list[Vector]:
		k = s.size
		offset = s.offset
		domain = MutableRangeSet(k, offset)
		return [cls.unrank_to_characteristic_vector(r, domain) for r in range(1 << k)]

	@classmethod
	def successor(cls, s: RangeSet) -> RangeSet | None:
		# Advance Gray index by one without calling rank/unrank.
		k = s.size
		offset = s.offset
		if k == 0:
			return None
		mask = (1 << k) - 1
		bits = _bits_from_subset(s, k)
		m = _membership_int(bits) & mask
		i = _gray_to_bin(m) & mask
		if i == mask:
			return None
		nm = _bin_to_gray(i + 1) & mask
		nbits = [1 if (nm >> j) & 1 else 0 for j in range(k)]
		return _subset_from_bits(nbits, k, offset)

	@classmethod
	def successor_from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> Vector | None:
		k = s.size
		if k == 0:
			return None
		if len(cv) != k:
			raise ValueError('characteristic vector length must match domain size')
		mask = (1 << k) - 1
		bits = _bits_from_cv(cv, k)
		m = _membership_int(bits) & mask
		i = _gray_to_bin(m) & mask
		if i == mask:
			return None
		nm = _bin_to_gray(i + 1) & mask
		nbits = [1 if (nm >> j) & 1 else 0 for j in range(k)]
		return _cv_from_bits(nbits)
