class Solution:
    def lowestCommonAncestor(self, root, p, q):

        if not root or (root.val == p.val or root.val == q.val):
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left and right:
            return root
        elif left and not right:
            return left
        elif right and not left:
            return right

        return None