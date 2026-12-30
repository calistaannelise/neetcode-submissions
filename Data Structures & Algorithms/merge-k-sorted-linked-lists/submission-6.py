# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        while len(lists) > 1:
            lists.append(self.merge(lists.pop(0), lists.pop(0)))

        return lists[0]

    def merge(self, l1, l2):
        # l1 is the start/smaller one
        if l1 is None:
            return l2
        if l2 is None:
            return l1
        if l2.val < l1.val:
            temp = l1
            l1 = l2
            l2 = temp
        
        curr = l1
        temp = l1.next
        while temp is not None and l2 is not None:
            if temp.val > l2.val:
                curr.next = l2
                curr = curr.next
                l2 = l2.next
            else:
                curr.next = temp
                curr = curr.next
                temp = temp.next
        if l2 is None:
            curr.next = temp
        if temp is None:
            curr.next = l2
        
        return l1



