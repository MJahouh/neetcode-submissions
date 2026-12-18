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
            if runner.next.next == walker:
                return True
            walker= walker.next
            runner = runner.next.next 
        return False