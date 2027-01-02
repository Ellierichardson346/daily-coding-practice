"""Day 7: stack implementation."""


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


if __name__ == "__main__":
    s = Stack()
    for value in [1, 2, 3]:
        s.push(value)
    assert s.peek() == 3
    assert s.pop() == 3
    assert s.size() == 2
    print("stack ok:", s.pop(), s.pop(), s.is_empty())
