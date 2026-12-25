class Solution:
    def longestZigZag(self, root: None) -> int:

        self.best = 0

        def dfs(root, goLeft, currLen):

            if not root:
                return

            self.best = max(self.best, currLen)

            if goLeft:
                dfs(root.left, False, currLen+1)
                dfs(root.right, True, 1)
            else:
                dfs(root.right, True, currLen+1)
                dfs(root.left, False, 1)

            return 

        dfs(root, True, 0)
        dfs(root, False, 0)

        return self.best
