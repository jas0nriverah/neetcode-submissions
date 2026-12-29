class Node: 
    def __init__(self,val):
        self.val = val 
        self.next = None
class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None

    
    def get(self, index: int) -> int:
        current = self.head 
        counter = 0
        while current is not None and counter != index:
            current = current.next
            counter += 1
        if current is None: 
            return -1
        return current.val
        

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
        current = self.head 
        count = 0

        if current is None: 
            return False
        if index == 0: 
            current = current.next
            if current is None:
                self.head = self.tail = None
                return True
            self.head = current
            return True
            

        while count != index - 1 and current is not None: 
            current = current.next
            count += 1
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
