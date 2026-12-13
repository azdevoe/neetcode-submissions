class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited=set()
        count=0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col]=='1':
                    if (row,col) not in visited:
                        self.dfs(grid,row,col,visited)
                        count+=1
        return count
    def dfs(self,grid,row,col,visited):
        stack=[(row,col)]
        while stack:
            ro,co=stack.pop()
            if (ro,co) in visited:continue
            visited.add((ro,co))
            neighbour=[(ro-1,co),(ro+1,co),(ro,co-1),(ro,co+1)]
            for r,c in neighbour:
                if (r,c) not in visited:
                    if self.tinyHelper(grid,r,c,visited):
                        stack.append((r,c))

    def tinyHelper(self,grid,row,col,visited):
        if not (row>=0 and row<len(grid) and col>=0 and col<len(grid[0])):
            return False
        if grid[row][col]=='0':
            return False
        if (row,col) in visited:
            return False
        return True