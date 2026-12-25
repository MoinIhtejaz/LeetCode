# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        # 1. collect the numbers to be reversed
        reverse = []
        dummy = head
        i = 1
        while dummy is not None:
            if i >= left and i <= right:
                reverse.append(dummy.val)
            dummy = dummy.next
            i = i + 1

        # 2. reverse them
        reverse = reverse[::-1]

        # 3. build a completely new linked list
        new_dum = ListNode(0)
        new_dummy = new_dum
        dummy = head
        i = 1
        pointer = 0
        while dummy is not None:
            if i >= left and i <= right:
                new_dummy.next = ListNode(reverse[pointer])
                pointer = pointer + 1
            else:
                new_dummy.next = ListNode(dummy.val)
            new_dummy = new_dummy.next
            dummy = dummy.next
            i = i + 1

        return new_dum.next