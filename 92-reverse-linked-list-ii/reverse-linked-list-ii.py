# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        #creting the dummy node
        dummy = ListNode(0, head)
    
        #reaching the node at the left most position
        leftPrev, cur = dummy, head
        for i in range(left - 1):
            leftPrev, cur = cur, cur.next
        prev = None #this is used to reset the pointers
        for i in range(right - left +1):
            tmpNext = cur.next #this holds the next node 
            cur.next  = prev
            prev , cur = cur, tmpNext 
        
        #the arrow coming out of the first element in the restructuring
        leftPrev.next.next = cur
        leftPrev.next = prev
        return dummy.next