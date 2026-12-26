# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        #making the hashmap 
        hash = {}
        dummy = head
        while dummy is not None:
            hash[dummy.val] = 1 + hash.get(dummy.val, 0)
            dummy = dummy.next 
        #removing duplicates from the hash
        # example '''counts = {k: v for k, v in counts.items() if v <= 1}'''
        hash = {k: v for k,v in hash.items() if v > 1}
        dum = ListNode(0)
        dum.next = head
        dummy = dum # we will start from Node(0)
        while dummy  and dummy.next is not None:
            if (dummy.val) and (dummy.next.val) not in hash:
                dummy = dummy.next 
            else:
                temp = dummy.next
                while temp is not None and temp.val in hash:
                    temp = temp.next
                dummy.next = temp
                dummy = temp
        return dum.next 

