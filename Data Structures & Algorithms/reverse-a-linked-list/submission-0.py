# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if not head or not head.next:
            return head
        # were at 2 now
        new_head = self.reverseList(head.next) #3
        head.next.next = head # 2 -> 3 -> None becomes 2->3->2
        head.next = None # 3->2-> none

        return new_head