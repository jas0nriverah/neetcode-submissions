class Node: 
    def __init__(self,val): 
        self.val = val 
        self.next = None
        self.prev = None
class Deque:
    def __init__(self):
        self.head = None 
        self.tail = None

    def isEmpty(self) -> bool:
        return self.head is None

    def append(self, value: int) -> None:
        node = Node(value)
        if self.head is None: 
            self.head = self.tail = node
        else: 
            self.tail.next = node 
            node.prev = self.tail
            self.tail = node
        

    def appendleft(self, value: int) -> None:
        node = Node(value)
        if self.head is None: 
            self.head = self.tail = node
        else: 
            self.head.prev = node 
            node.next = self.head
            self.head = node
        

    def pop(self) -> int:
        if self.head is None: 
            return -1 

        value = self.tail.val
        if self.head is self.tail: 
            self.head = self.tail = None
        else: 
            self.tail = self.tail.prev
            self.tail.next = None
        return value

        

    def popleft(self) -> int:
        if self.head is None: 
            return -1 

        value = self.head.val

        if self.head is self.tail: 
            self.head = self.tail = None
        else: 
            self.head = self.head.next
            self.head.prev = None
        
        return value
