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
        while head:
            reversed_list = ListNode(head.val, reversed_list)
            head = head.next
        return reversed_list