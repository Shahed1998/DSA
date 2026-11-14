class Solution:
    def equalPairs(self, grid):

        hashmap = {}
        n = len(grid[0])
        count = 0

        for row in grid:
            key = ','.join(map(str, row))
            hashmap[key] = hashmap.get(key, 0) + 1

        for c in range(n):

            col = []
            
            for r in range(n):

                col.append(grid[r][c])

            key = ','.join(map(str, col))

            count += hashmap.get(key, 0)

        return count




s = Solution()
s.equalPairs(grid = [[11,1],[1,11]])
s.equalPairs(grid = [[3,1,2,2],[1,4,4,5],[2,4,2,2],[2,4,2,2]])
s.equalPairs(grid = [[3,2,1],[1,7,6],[2,7,7]])
s.equalPairs(grid = [[13,13],[13,13]])