'''
Steinhaus–Johnson–Trotter (plain changes) order: consecutive permutations differ by one adjacent swap.
'''

from __future__ import annotations

import math

from order import PermutationOrder
from sets import RangeSet
from vector import Vector
from mutable_range_set import MutableRangeSet


def _cv_from_perm(p: list[int]) -> Vector:
	return Vector(list(reversed(p)), as_is=True)


def _perm_from_cv(cv: Vector, n: int) -> list[int]:
	return [cv[j] for j in range(n)]


def _norm(p: list[int], offset: int) -> list[int]:
	return [v - offset for v in p]


def _denorm(q: list[int], offset: int) -> list[int]:
	return [v + offset for v in q]


def _validate_perm(p: list[int], n: int, offset: int) -> None:
	if len(p) != n:
		raise ValueError('permutation length must match domain size')
	base = 1 + offset
	if set(p) != set(range(base, base + n)):
		raise ValueError('permutation must be a rearrangement of the domain')


def _parity_even_on_values(vals: list[int]) -> bool:
	'''True iff the permutation of vals has even parity (even inversion count).'''
	inversions = 0
	for i in range(len(vals)):
		for j in range(i + 1, len(vals)):
			if vals[i] > vals[j]:
				inversions += 1
	return inversions % 2 == 0


def _johnson_next_normalized(perm: list[int]) -> list[int] | None:
	'''
	One step of Johnson's formulation of SJT on labels 1..n.
	Returns None at the last permutation in the plain-changes order.
	'''
	n = len(perm)
	if n <= 1:
		return None
	pos = [0] * (n + 1)
	for idx, v in enumerate(perm):
		pos[v] = idx
	chosen = None
	for i in range(n, 0, -1):
		xi = pos[i]
		sub = [v for v in perm if v < i]
		even = _parity_even_on_values(sub)
		yi = xi - 1 if even else xi + 1
		if yi < 0 or yi >= n:
			continue
		if perm[yi] < i:
			chosen = i
			break
	if chosen is None:
		return None
	xi = pos[chosen]
	sub = [v for v in perm if v < chosen]
	even = _parity_even_on_values(sub)
	yi = xi - 1 if even else xi + 1
	q = perm[:]
	q[xi], q[yi] = q[yi], q[xi]
	return q


class MinimalChangePermutationOrder(PermutationOrder):
	'''
	Stateless SJT (minimal change) permutation order starting at identity.
	Characteristic vector stores the permutation: cv[j] = element at position j.
	'''

	@classmethod
	def to_characteristic_vector(cls, p: list[int], s: RangeSet) -> Vector:
		n = s.size
		_validate_perm(p, n, s.offset)
		return _cv_from_perm(p)

	@classmethod
	def from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> list[int]:
		n = s.size
		if len(cv) != n:
			raise ValueError('characteristic vector length must match domain size')
		p = _perm_from_cv(cv, n)
		_validate_perm(p, n, s.offset)
		return p

	@classmethod
	def generate_all(cls, s: RangeSet) -> list[list[int]]:
		n = s.size
		off = s.offset
		if n == 0:
			return [[]]
		out: list[list[int]] = []
		p = list(range(1, n + 1))
		while True:
			out.append(_denorm(p, off))
			nxt = _johnson_next_normalized(p)
			if nxt is None:
				break
			p = nxt
		return out

	@classmethod
	def generate_all_as_characteristic_vector(cls, s: RangeSet) -> list[Vector]:
		return [cls.to_characteristic_vector(p, s) for p in cls.generate_all(s)]

	@classmethod
	def rank(cls, p: list[int], s: RangeSet) -> int:
		n = s.size
		off = s.offset
		_validate_perm(p, n, off)
		domain = MutableRangeSet(n, off)
		seq = cls.generate_all(domain)
		try:
			return seq.index(p)
		except ValueError as e:
			raise ValueError('permutation not found in SJT order') from e

	@classmethod
	def rank_from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> int:
		return cls.rank(cls.from_characteristic_vector(cv, s), s)

	@classmethod
	def unrank(cls, r: int, s: RangeSet) -> list[int]:
		n = s.size
		off = s.offset
		if n == 0:
			if r != 0:
				raise ValueError('rank out of range')
			return []
		total = math.factorial(n)
		if r < 0 or r >= total:
			raise ValueError('rank out of range')
		domain = MutableRangeSet(n, off)
		return cls.generate_all(domain)[r]

	@classmethod
	def unrank_to_characteristic_vector(cls, r: int, s: RangeSet) -> Vector:
		return cls.to_characteristic_vector(cls.unrank(r, s), s)

	@classmethod
	def successor(cls, p: list[int], s: RangeSet) -> list[int] | None:
		# Johnson SJT step on normalized labels; does not call rank/unrank.
		n = s.size
		off = s.offset
		_validate_perm(p, n, off)
		if n <= 1:
			return None
		nxt = _johnson_next_normalized(_norm(p, off))
		if nxt is None:
			return None
		return _denorm(nxt, off)

	@classmethod
	def successor_from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> Vector | None:
		n = s.size
		if len(cv) != n:
			raise ValueError('characteristic vector length must match domain size')
		p = _perm_from_cv(cv, n)
		_validate_perm(p, n, s.offset)
		off = s.offset
		nxt = _johnson_next_normalized(_norm(p, off))
		if nxt is None:
			return None
		return _cv_from_perm(_denorm(nxt, off))
