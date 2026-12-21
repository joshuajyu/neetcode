class DynamicArray:
    cap: int
    size: int
    arr: list
    
    def __init__(self, capacity: int):
        self.cap = capacity
        self.size = 0
        self.arr = [None for _ in range(capacity)]

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if self.cap == self.size:
            self.resize()
        self.arr[self.size] = n
        self.size += 1

    def popback(self) -> int:
        tmp = self.arr[self.size - 1]
        self.size -= 1
        return tmp

    def resize(self) -> None:
        self.arr = self.arr + [None for _ in range(self.cap)]
        self.cap *= 2

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.cap
