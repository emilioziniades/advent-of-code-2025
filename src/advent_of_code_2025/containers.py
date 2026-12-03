from collections import OrderedDict
from collections.abc import Sequence


# pop, popleft, append and appendleft are all O(1)
class OrderedSet[T]:
    ordered_dict: OrderedDict[T, None]

    def __init__(self, items: Sequence[T]):
        self.ordered_dict = OrderedDict.fromkeys(items)

    def pop(self) -> T:
        return self.ordered_dict.popitem(last=True)[0]

    def popleft(self) -> T:
        return self.ordered_dict.popitem(last=False)[0]

    def append(self, x: T):
        if x not in self.ordered_dict:
            self.ordered_dict[x] = None

    def appendleft(self, x: T):
        if x not in self.ordered_dict:
            self.ordered_dict[x] = None
            self.ordered_dict.move_to_end(x, last=False)

    def is_empty(self) -> bool:
        return not self.ordered_dict
