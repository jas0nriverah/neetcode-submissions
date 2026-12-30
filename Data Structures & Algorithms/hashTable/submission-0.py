class Node: 
    def __init__(self,val, key):
        self.key = key
        self.val = val
        self.next = None

class HashTable:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.set = [Node(0,0) for _ in range(capacity)]


    def insert(self, key: int, value: int) -> None:
        bucket = key % len(self.set)
        current = self.set[bucket]

        while current.next:
            if current.next.key == key:
                current.next.val = value
                return
            current = current.next
        current.next = Node(value,key)
        self.size += 1
        if self.size / self.capacity >= 0.5:
            self.resize()

    def get(self, key: int) -> int:
        current = self.set[key % len(self.set)]

        while current.next: 
            if current.next.key == key:
                return current.next.val 
            current = current.next
        return -1


    def remove(self, key: int) -> bool:
        current = self.set[key % len(self.set)]

        while current.next:
            if current.next.key == key:
                current.next = current.next.next
                self.size -= 1
                return True
            current = current.next

        return False


    def getSize(self) -> int:
        return self.size


    def getCapacity(self) -> int:
        return len(self.set)


    def resize(self) -> None:
        temp = self.set
        self.capacity *= 2
        self.set = [Node(0, 0) for _ in range(self.capacity)]
        self.size = 0

        for current in temp:
            while current.next:
                self.insert(current.next.key,current.next.val)
                current = current.next




