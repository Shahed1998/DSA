class Solution:
    def pathSum(self, root, targetSum: int) -> int:

        self.hashmap = {}
        self.hashKey = 0

        self.res = 0

        def helper(root, targetSum):

            if not root:
                return  

            self.hashKey += root.val

            self.hashmap[self.hashKey] = self.hashmap.get(self.hashKey, 0) + 1 

            self.res += 1 if (self.hashKey-targetSum) in self.hashmap else 0

            helper(root.left, targetSum)
            helper(root.right, targetSum)

            self.hashmap.pop(self.hashKey, None)

            self.hashKey -= root.val

            return 
            

        helper(root, targetSum)

        print(self.hashmap, self.res)

        # self.pathSum(root, ta)

        return self.res