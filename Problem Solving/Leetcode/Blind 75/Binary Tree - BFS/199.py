from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:

        if not root: return []

        res = []
        q = deque()
        q.append(root)
        
        while q:

            levelSize = len(q)

            for i in range(levelSize):

                node = q.popleft()

                if i == 0:
                    res.append(node.val)

                if node and node.right:
                    q.append(node.right)

                if node and node.left:
                    q.append(node.left)

        return res



        