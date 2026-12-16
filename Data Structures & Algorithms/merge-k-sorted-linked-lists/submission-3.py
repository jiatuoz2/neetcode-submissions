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
            merged = None

            while left != None or right != None:
                temp = None
                if (left and right and left.val <= right.val) or (not right):
                    temp = left
                    left = left.next
                elif (left and right and left.val > right.val) or (not left):
                    temp = right
                    right = right.next
                
                if merged == None:
                    pointer = merged = temp
                else:
                    pointer.next = temp
                    pointer = temp
                
                if not right or not left:
                    pointer.next = left or right
                    break
            
            return merged

        while len(lists) > 1:
            k = len(lists)
            for i in range(k - 1, 0, -2):
                right = lists[i]
                left = lists[i - 1]
                lists[i - 1] = mergeList(left, right)

                lists.pop(i)
            
        return lists[0]
            
    