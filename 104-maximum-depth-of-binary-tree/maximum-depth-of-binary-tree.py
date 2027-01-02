class Solution:
    def maxDepth(self, root):
        # 1. Empty spot: no levels here
        if root is None:
            return 0

        # 2. Ask each side how deep it is
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        # 3. Keep the deeper side
        deeper = max(left_depth, right_depth)

        # 4. Add 1 for this node
        return deeper + 1