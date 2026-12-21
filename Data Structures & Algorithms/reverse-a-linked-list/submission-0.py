# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        reversed_list = None
        cur = head
        while cur:
            reversed_list = ListNode(cur.val, reversed_list)
            cur = cur.next
        return reversed_list