class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited =set()
        final=0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col]==1:
                    if grid[row][col] not in visited:
                        final=max(final,self.dfs(grid,row,col,visited))
        return final
    def dfs(self,grid,row,col,visited):
        stack=[(row,col)]
        count=0
        while stack:
            ro,co=stack.pop()
            if (ro,co) in visited:continue
            count+=1
            visited.add((ro,co))
            neighbour=[(ro-1,co),(ro+1,co),(ro,co-1),(ro,co+1)]
            for (r,c) in neighbour:
                if self.tinyHelper(grid,r,c,visited):
                    stack.append((r,c))
        return count
    def tinyHelper(self,grid,row,col,visited):
        if not(row>=0 and row<len(grid) and col>=0 and col<len(grid[0])):
            return False
        if grid[row][col]==0:
            return False
        if (row,col) in visited:
            return False
        return True