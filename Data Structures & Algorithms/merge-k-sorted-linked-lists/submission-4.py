# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None

        def mergeList(left: Optional[ListNode], right: Optional[ListNode]):
            dummy = tail = ListNode()         # fake head, so there's no "first node" case
            while left and right:             # inside the loop, both are guaranteed non-None
                if left.val <= right.val:     # so this one comparison is the only check
                    tail.next = left
                    left = left.next
                else:
                    tail.next = right
                    right = right.next
                tail = tail.next
            tail.next = left or right         # at most one is non-None now, so attach it
            return dummy.next

        while len(lists) > 1:
            k = len(lists)
            for i in range(k - 1, 0, -2):
                right = lists[i]
                left = lists[i - 1]
                lists[i - 1] = mergeList(left, right)

                lists.pop(i)
            
        return lists[0]
            
    