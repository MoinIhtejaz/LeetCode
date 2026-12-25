# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        # 1. check if k nodes exist
        temp = head
        cnt = 0
        while cnt < k:
            if temp is None:
                return head
            temp = temp.next
            cnt += 1

        # 2. recursively solve the rest of the list
        prevNode = self.reverseKGroup(temp, k)

        # 3. reverse the current group
        temp = head
        cnt = 0
        while cnt < k:
            nextNode = temp.next
            temp.next = prevNode
            prevNode = temp
            temp = nextNode
            cnt += 1

        return prevNode