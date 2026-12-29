# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        length = 0
        counter = 0
        current = head

        while current is not None: 
            length += 1
            current = current.next 
        current = dummy 

        while length - n != counter and current is not None: 
            counter += 1
            current = current.next
        current.next = current.next.next

        return dummy.next


        