# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSameTree(self, p, q):

        def dfs(root):
            res = []                    # new list for every dfs call

            def traverse(node):
                if node is None:
                    res.append(None)    # record the empty spot
                    return
                traverse(node.left)
                traverse(node.right)
                res.append(node.val)

            traverse(root)              # start it
            return res

        arrayP = dfs(p)
        arrayQ = dfs(q)
        return arrayP == arrayQ