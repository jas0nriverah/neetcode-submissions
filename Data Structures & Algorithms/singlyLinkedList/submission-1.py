class Node: 
    def __init__(self,value):
        self.val = value
        self.next = None
class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
    
    def get(self, index: int) -> int:
        counter = 0 
        current = self.head

        while counter != index and current != None:
            current = current.next 
            counter += 1
        
        if current is not None: 
            return current.val
        return -1

    def insertHead(self, val: int) -> None:
        node = Node(val)

        if self.head is None: 
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head = node        

        

    def insertTail(self, val: int) -> None:
        node = Node(val)

        if self.head is None: 
            self.head = self.tail = node
        else: 
            self.tail.next = node 
            self.tail = node
        

    def remove(self, index: int) -> bool:
        if self.head is None: 
            return False 
        
        if index == 0:
            self.head = self.head.next 
            if self.head is None: 
                self.tail = None
            return True
        
        current = self.head
        counter = 0
        while counter != index - 1 and current is not None: 
            current = current.next
            counter += 1
        if current is None or current.next is None: 
            return False 
        if current.next is self.tail: 
            self.tail = current
        current.next = current.next.next
        return True        

    def getValues(self) -> List[int]:
        current = self.head
        arr = []

        while current is not None: 
            arr.append(current.val)
            current = current.next
        
        return arr