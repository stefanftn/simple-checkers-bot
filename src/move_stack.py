class MoveStack(object):
    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return len(self._data) == 0

    def push(self, e):
        self._data.append(e)

    def top(self):
        if self.is_empty():
            return self._data[-1]

    def pop(self):
        if not self.is_empty():
            return self._data.pop()


if __name__ == '__main__':
    s = MoveStack()
    s.push(2)
    print(s.top())
    print(len(s))

    s.pop()
    print(s.is_empty())
