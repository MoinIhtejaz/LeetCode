"""
# Definition for a Node.
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution(object):
    def copyRandomList(self, head):
        #generating the nodes and the next pointers for the copy linked list
        dum = Node(0)
        dummy = dum 
        l1 = head
        while l1 is not None:
            dummy.next = Node(l1.val)
            dummy = dummy.next 
            l1 = l1.next 
        
        #the hashmap for the random node lookup
        l1 = head
        dummy = dum.next 
        original_to_copy = {}
        while (l1 is not None) and (dummy is not None):
            original_to_copy[l1] = dummy
            l1 = l1.next 
            dummy = dummy.next 
        
        #setting the random pointers for the copy nodes
        l1 = head
        while l1 is not None:
            if l1.random is None:
                copy = original_to_copy[l1]
                copy.random = None
            else:
                copy = original_to_copy[l1]
                random = original_to_copy[l1.random]
                copy.random = random
            l1 = l1.next

        return dum.next #ommiting the 0 Node