
class FibonacciIterator:
    def __init__(self, max_count):
        self.current, self.next = 0, 1
        self.max_count = max_count
        self.count = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.max_count is not None and self.count >= self.max_count:
            raise StopIteration

        value = self.current
        self.current, self.next = self.next, self.current + self.next
        self.count += 1

        return value

fib_iterator = FibonacciIterator(10)
for i in range(10):
    print(next(fib_iterator))

print(next(fib_iterator))
