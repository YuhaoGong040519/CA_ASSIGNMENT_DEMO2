from abc import ABC, abstractmethod
from typing import final

class RangeSet(ABC):
	'''
	A RangeSet interface
	This interface represents sets of the form {1..K}, and more generally,
	sets of the form {1 + offset..K + offset} where `offset` is a fixed value
	used when creating a new RangeSet.
	'''
	
	def __init__(self, k:int, offset:int = 0):
		# Defines a requirement for any implementation to call
		# this initialization, it forces constructors of implementations
		# to provide these arguments.
		# Any implementation should call super().__init__() with values for
		# k and offset.
		self._size = k
		self._offset = offset

	@abstractmethod
	def add(self, v: int) -> bool:
		'''
		Adds a value to this set, returns `True` iff the value was added
		Reasons for the value not to be added to the set consists of:
		1. The value is outside the set's range {1 + offset..K + offset}.
		2. The value is already in the set.
		'''
		raise NotImplementedError

	@abstractmethod
	def remove(self, v: int) -> bool:
		'''
		Removes a value from this set, returns `True` iff the value was removed
		Reasons for the value not to be removed from the set consists of:
		1. The value is outside the set's range {1 + offset..K + offset}.
		2. The value is not in the set.
		'''
		raise NotImplementedError

	@abstractmethod
	def contains(self, v: int) -> bool:
		'''
		Returns `True` iff a value is in the set
		See also method `is_valid` to check if the value is valid
		'''
		raise NotImplementedError

	@final
	def is_valid(self, v: int) -> bool:
		'''
		Returns `True` if the value is inside the range of this set
		'''
		return 1 + self._offset <= v <= self._size + self._offset

	@final
	@property
	def size(self) -> int:
		'''
		Returns the size of this set
		Take into consideration that the last possible element
		for this set will be `size + offset`
		'''
		return self._size
	
	@final
	@property
	def offset(self) -> int:
		'''
		Returns the offset for this set
		Consider that you will need this offset to take any
		value between {1..size} to values in this set {1 + offset..size + offset}
		'''
		return self._offset

	@abstractmethod
	def is_subset(self, other: 'RangeSet') -> bool:
		'''
		Returns `True` iff `other` is a subset of this set
		'''
		raise NotImplementedError
	
	@abstractmethod
	def __eq__(self, other) -> bool:
		'''
		Returns `True` iff `other` is equal to this set
		considering size, offset, and elements
		Note: different implementations of `RangeSet` may be
		considered equals
		'''
		raise NotImplementedError
		
	@abstractmethod
	def __str__(self) -> str:
		'''
		Returns a friendly string representation of this set
		'''
		pass
		
	@abstractmethod
	def __repr__(self) -> str:
		'''
		Returns a debug string representation of this set
		'''
		pass
		
	@abstractmethod
	def __len__(self) -> int:
		'''
		Returns the length of this set, which is how many elements are contained in it.
		'''
		pass
