# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        if not head: 
            return False

        walker = runner = head
        
        while runner.next and runner.next.next:
            
            walker= walker.next
            runner = runner.next.next 
            if runner == walker:
                return True
        return False