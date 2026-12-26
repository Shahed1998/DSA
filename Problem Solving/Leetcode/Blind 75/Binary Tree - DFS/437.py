class Solution:
    def pathSum(self, root, targetSum: int) -> int:

        self.store = {0:1}

        def dfs(root, currSum, targetSum):

            if not root:
                return 0

            currSum += root.val

            res = self.store.get(currSum-targetSum, 0)

            self.store[currSum] = self.store.get(currSum, 0) + 1

            res += dfs(root.left, currSum, targetSum)

            res += dfs(root.right, currSum, targetSum)

            self.store[currSum] -= 1

            return res

        return dfs(root, 0, targetSum)