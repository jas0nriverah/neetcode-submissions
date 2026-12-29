# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        fast, slow, = head.next, head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        
        
        secondList = slow.next 
        slow.next = None
        prev = None

        while secondList: 
            temp = secondList.next 
            secondList.next = prev 
            prev = secondList
            secondList = temp 
        
        while head and prev:
            temp1 = head.next
            temp2 = prev.next

            head.next = prev
            prev.next = temp1
            
            head = temp1
            prev = temp2
            