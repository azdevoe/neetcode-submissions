# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        first=list1
        second=list2
        dummy=ListNode(-1)
        final=dummy
        while first is not None and second is not None:
            if first.val<=second.val:

                final.next=first
                first=first.next
                final=final.next
            else:
                final.next=second
                second=second.next
                final=final.next
        if first:
            if final is None:
                final=first
            else:final.next=first
        if second:
            if final is None:
                final=second
            else:final.next=second
        return dummy.next