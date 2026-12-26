# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        temp = head
        count = 0
        while count < k :
            if temp is None:
                return head
            temp = temp.next 
            count += 1

        prevNode = self.reverseKGroup (temp,k)
        # in alll cases prevNode is the node we want to hook

        temp = head
        count = 0
        while count < k:
            nextNode = temp.next 
            temp.next = prevNode
            prevNode = temp
            temp = nextNode
            count += 1
            
        return prevNode


