# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        temp = head
        #getting the length of the linked list O(n)
        length = 0
        while temp is not None:
            length += 1
            temp = temp.next 
        if length == 1:
            #linked list has only one Node
            return None

        traverse = (length -n -1)
        temp = head
        # we have to handle an edge case when traverse becomes negative
        if traverse <0:
            return temp.next
        for i in range(traverse):
            temp = temp.next 
        curr = temp
        point = temp.next.next
        remove = temp.next 
        curr.next = point
        remove.next = None
        return head