'''
Lexicographic order on all permutations of {1+offset..K+offset}.
'''

from __future__ import annotations

import math

from order import PermutationOrder
from sets import RangeSet
from vector import Vector


def _cv_from_perm(p: list[int]) -> Vector:
	'''cv[j] is the element at position j (Vector RTL storage via reversed list).'''
	return Vector(list(reversed(p)), as_is=True)


def _perm_from_cv(cv: Vector, n: int) -> list[int]:
	return [cv[j] for j in range(n)]


def _norm(p: list[int], offset: int) -> list[int]:
	'''Map domain values to 1..n for rank/unrank on normalized labels.'''
	return [v - offset for v in p]


def _denorm(q: list[int], offset: int) -> list[int]:
	return [v + offset for v in q]


def _validate_perm(p: list[int], n: int, offset: int) -> None:
	if len(p) != n:
		raise ValueError('permutation length must match domain size')
	base = 1 + offset
	if set(p) != set(range(base, base + n)):
		raise ValueError('permutation must be a rearrangement of the domain')


def _lex_rank_normalized(q: list[int]) -> int:
	'''Lehmer / factorial number system rank for permutation of 1..n.'''
	n = len(q)
	avail = sorted(q)
	rank = 0
	for i in range(n):
		idx = avail.index(q[i])
		rank += idx * math.factorial(n - 1 - i)
		avail.pop(idx)
	return rank


def _lex_unrank_normalized(rank: int, n: int) -> list[int]:
	elems = list(range(1, n + 1))
	res: list[int] = []
	r = rank
	for i in range(n):
		f = math.factorial(n - 1 - i)
		idx = r // f
		r %= f
		res.append(elems[idx])
		elems.pop(idx)
	return res


def _lex_next_perm(p: list[int]) -> list[int] | None:
	'''
	Next permutation in standard lex order (Narayana / stdnext_permutation).
	Returns None when p is the last permutation in lex order.
	'''
	n = len(p)
	if n <= 1:
		return None
	i = n - 2
	while i >= 0 and p[i] >= p[i + 1]:
		i -= 1
	if i < 0:
		return None
	j = n - 1
	while p[j] <= p[i]:
		j -= 1
	q = p[:]
	q[i], q[j] = q[j], q[i]
	q[i + 1 :] = reversed(q[i + 1 :])
	return q


class LexicalPermutationOrder(PermutationOrder):
	'''
	Stateless permutation order: lexicographically increasing sequences.
	Characteristic vector stores the permutation: cv[j] is the element at position j.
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
	def rank(cls, p: list[int], s: RangeSet) -> int:
		n = s.size
		off = s.offset
		_validate_perm(p, n, off)
		return _lex_rank_normalized(_norm(p, off))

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
		return _denorm(_lex_unrank_normalized(r, n), off)

	@classmethod
	def unrank_to_characteristic_vector(cls, r: int, s: RangeSet) -> Vector:
		return cls.to_characteristic_vector(cls.unrank(r, s), s)

	@classmethod
	def generate_all(cls, s: RangeSet) -> list[list[int]]:
		n = s.size
		off = s.offset
		if n == 0:
			return [[]]
		out: list[list[int]] = []
		p = list(range(1 + off, 1 + off + n))
		while True:
			out.append(p[:])
			nxt = _lex_next_perm(p)
			if nxt is None:
				break
			p = nxt
		return out

	@classmethod
	def generate_all_as_characteristic_vector(cls, s: RangeSet) -> list[Vector]:
		return [cls.to_characteristic_vector(p, s) for p in cls.generate_all(s)]

	@classmethod
	def successor(cls, p: list[int], s: RangeSet) -> list[int] | None:
		# Standard lexicographic next-permutation; does not call rank/unrank.
		n = s.size
		off = s.offset
		_validate_perm(p, n, off)
		if n <= 1:
			return None
		return _lex_next_perm(p)

	@classmethod
	def successor_from_characteristic_vector(cls, cv: Vector, s: RangeSet) -> Vector | None:
		n = s.size
		if len(cv) != n:
			raise ValueError('characteristic vector length must match domain size')
		p = _perm_from_cv(cv, n)
		_validate_perm(p, n, s.offset)
		nxt = _lex_next_perm(p)
		if nxt is None:
			return None
		return _cv_from_perm(nxt)
