class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        row,col=len(grid),len(grid[0])
        queue=deque([])
        inf=2147483647
        pre=[[-1]*col for _ in range(row)]
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col]==0:
                    queue.append((row,col,0))

        while queue:
            ro,co,dist=queue.popleft()
            neigbour=[(ro-1,co),(ro+1,co),(ro,co-1),(ro,co+1)]
            for r,c in neigbour:
                if self.tinyHelper(grid,r,c) and grid[r][c]==inf:
                    queue.append((r,c,dist+1))
                    grid[r][c] = dist+1
    def tinyHelper(self,grid,row,col,):
        if row<0 or row>=len(grid) or col<0 or col>=len(grid[0]):
            return False
        if grid[row][col] == -1:
            return False
        return True