# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        prev = None
        curr = head

        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        
        if n == 1:
            prev = prev.next
        else:
            node, count = prev, 1
            while count < n - 1:              # Walk to the (n - 1)-th node
                node = node.next
                count += 1
            node.next = node.next.next
        
        new = None
        while prev:
            tmp1 = prev.next
            prev.next = new
            new = prev
            prev = tmp1
        
        return new
        
        



