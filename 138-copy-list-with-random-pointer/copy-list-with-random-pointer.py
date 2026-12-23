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
        if not head:
            return None
        curr = head
        old_to_new = {} #generating the hashMap
        while curr:
            node = Node(x = curr.val) #just generating the nodes
            old_to_new[curr] = node
            curr = curr.next 
        #resetting curr to point to the head   
        curr = head
        while curr:
            new_node = old_to_new[curr]
            new_node.next = old_to_new[curr.next] if curr.next else None
            new_node.random = old_to_new[curr.random] if curr.random else None
            curr = curr.next
        return old_to_new[head]
