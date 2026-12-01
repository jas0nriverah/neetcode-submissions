class MyHashSet:

    def __init__(self):
        self.size = 10000
        self.set = [None] * self.size

    def add(self, key: int) -> None:
        i = key % self.size
        first_deleted = None
        while self.set[i] is not None:
            if self.set[i] == key:
                return
            elif self.set[i] == -1 and first_deleted is None: 
                first_deleted = i
            i = (i + 1) % self.size
        if first_deleted is not None:
            self.set[first_deleted] = key
        else:
            self.set[i] = key

    def remove(self, key: int) -> None:
        i = key % self.size
        while self.set[i] is not None:
            if self.set[i] == key:
                self.set[i] = -1
                return
            i = (i + 1) % self.size        

    def contains(self, key: int) -> bool:
        i = key % self.size
        counter = 0
        while self.set[i] is not None:
            if self.set[i] == key:
                return True
            i = (i + 1) % self.size
            counter += 1
            if counter == self.size:
                return False


        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)