# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        frontPointer = head
        head = head
        
        #getting the length 
        length = 0
        dummy = head
        while dummy is not None:
            length += 1
            dummy = dummy.next 

        if k != 0 and length != 0:
            k = k % length

        for i in range(k):
            if (frontPointer is not None) and (frontPointer.next is not None):
                while (frontPointer.next.next is not None):
                    frontPointer = frontPointer.next 
                #stops at 4
                temp = frontPointer.next 
                frontPointer.next = None
                temp.next = head
                head = temp
                frontPointer = temp
                

            
        
        return frontPointer