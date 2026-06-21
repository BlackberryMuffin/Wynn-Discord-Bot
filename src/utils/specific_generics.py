from dataclasses import dataclass
from typing import Sequence, SupportsIndex


@dataclass
class SpecificGenericList[T](list[T]):
    dtype: type = None
    '''
    def __init__(self, seq:Sequence[dtype]=()):  # known special case of list.__init__
        """
        Built-in mutable sequence.

        If no argument is given, the constructor creates a new empty list.
        The argument must be an iterable if specified.
        # (copied from class doc)
        """
        if all([isinstance(o, self.dtype) for o in seq]):
            raise TypeError(f"expected object of type '{self.dtype}', got element of type '{type(value)}': {str(value)}")
        super().__init__(seq)'''

    def append(self, value: dtype):  # real signature unknown
        """ Append object to the end of the list. """
        if not isinstance(value, self.dtype):
            raise TypeError(f"expected object of type '{self.dtype}', got element of type '{type(value)}': {str(value)}")
        super().append(value)

    def extend(self, iterable: Sequence[dtype]):  # real signature unknown
        """ Extend list by appending elements from the iterable. """
        if not all([isinstance(o, self.dtype) for o in iterable]):
            value = [o for o in iterable if not [isinstance(o, self.dtype)]][0]
            raise TypeError(f"expected object of type '{self.dtype}', got element of type '{type(value)}': {str(value)}")
        super().extend(iterable)

    def insert(self, index: SupportsIndex, value: dtype):  # real signature unknown
        """ Insert object before index. """
        if not isinstance(value, self.dtype):
            raise TypeError(f"expected object of type '{self.dtype}', got element of type '{type(value)}': {str(value)}")
        super().insert(index, value)

    def __add__(self, iterable: list[dtype]):  # real signature unknown
        """ Return self+value. """
        if not all([isinstance(o, self.dtype) for o in iterable]):
            value = [o for o in iterable if not [isinstance(o, self.dtype)]][0]
            raise TypeError(f"expected object of type '{self.dtype}', got element of type '{type(value)}': {str(value)}")
        out = type(self)(dtype=self.dtype)
        out+=iterable
        return out

    def __iadd__(self, iterable: Sequence[dtype]):  # real signature unknown
        """ Implement self+=value. """
        if not all([isinstance(o, self.dtype) for o in iterable]):
            value = [o for o in iterable if not [isinstance(o, self.dtype)]][0]
            raise TypeError(f"expected object of type '{self.dtype}', got element of type '{type(value)}': {str(value)}")
        return super().__iadd__(iterable)

    def __setitem__(self, key: SupportsIndex, value: dtype):  # real signature unknown
        """ Set self[key] to value. """
        if not isinstance(value, self.dtype):
            raise TypeError(f"expected object of type '{self.dtype}', got element of type '{type(value)}': {str(value)}")
        return super().__setitem__(key, value)

    def to_dict(self):
        return [e.to_dict() if "to_dict" in dir(e) else e for e in self]