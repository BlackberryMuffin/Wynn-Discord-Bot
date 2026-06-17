from dataclasses import dataclass
from typing import Sequence, SupportsIndex


@dataclass
class SpecificGenericList(list):
    dtype:type = None
    '''
    def __init__(self, seq:Sequence[dtype]=()):  # known special case of list.__init__
        """
        Built-in mutable sequence.

        If no argument is given, the constructor creates a new empty list.
        The argument must be an iterable if specified.
        # (copied from class doc)
        """
        if sum([isinstance(o, self.dtype) for o in seq]) != len(seq):
            raise TypeError
        super().__init__(seq)'''

    def append(self, o:dtype):  # real signature unknown
        """ Append object to the end of the list. """
        if not isinstance(o, self.dtype):
            raise TypeError
        super().append(o)

    def extend(self, iterable:Sequence[dtype]):  # real signature unknown
        """ Extend list by appending elements from the iterable. """
        if sum([isinstance(o, self.dtype) for o in iterable]) != len(iterable):
            raise TypeError
        super().extend(iterable)

    def insert(self, index:SupportsIndex, o:dtype):  # real signature unknown
        """ Insert object before index. """
        if not isinstance(o, self.dtype):
            raise TypeError
        super().insert(index, o)

    def __add__(self, value:list[dtype]):  # real signature unknown
        """ Return self+value. """
        if sum([isinstance(o, self.dtype) for o in value]) != len(value):
            raise TypeError
        super().__add__(value)

    def __iadd__(self, value:Sequence[dtype]):  # real signature unknown
        """ Implement self+=value. """
        if sum([isinstance(o, self.dtype) for o in value]) != len(value):
            raise TypeError
        super().__iadd__(value)

    def __setitem__(self, key:SupportsIndex, value:dtype):  # real signature unknown
        """ Set self[key] to value. """
        if not isinstance(value, self.dtype):
            raise TypeError
        super().__setitem__(key, value)
