# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def partition(self, head, x):
        dummy = head
        low_array = []
        high_array = []
        while dummy is not None:
            if dummy.val <x:
                low_array.append(dummy.val)
            elif dummy.val >= x:
                high_array.append(dummy.val)
            dummy = dummy.next 
        #arrays are ready 
        new_head = ListNode(0)
        #making the new linked list
        dummy = new_head
        for i in low_array:
            dummy.next = ListNode(i)
            dummy = dummy.next 
        for i in high_array:
            dummy.next = ListNode(i)
            dummy = dummy.next
        return new_head.next 