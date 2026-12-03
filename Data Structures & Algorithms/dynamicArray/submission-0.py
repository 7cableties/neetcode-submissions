class DynamicArray:
    
    def __init__(self, capacity: int):
        self.size = 0 # number of allocated places
        self.capacity = capacity
        self.array = [0] * capacity 

    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i] = n

    def pushback(self, n: int) -> None:
        if self.size == self.capacity:
            self.resize()
        self.array[self.size] = n
        self.size += 1
 
    def popback(self) -> int:
        popped_num = self.array[self.size-1]
        self.size -= 1
        return popped_num
 

    def resize(self) -> None:
        # size is the pointer to the last element
        self.array = self.array + [0] * self.capacity
        self.capacity *= 2 # double existing capacity

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.capacity

