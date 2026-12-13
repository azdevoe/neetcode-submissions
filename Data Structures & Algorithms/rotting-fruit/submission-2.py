class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row,col=len(grid),len(grid[0])
        pre = [[float("inf")]* col for _ in range(row)]
        visited=set()
        queue=deque([])
        freshOranges=0
        fin=0
        for rowo in range(len(grid)):
            for colo in range(len(grid[0])):
                if grid[rowo][colo] == 2:
                    pre[rowo][colo] = 0
                    visited.add((rowo,colo))
                    queue.append((rowo,colo,0))
                if grid[rowo][colo] ==1:
                    freshOranges+=1
        if freshOranges == 0: return 0
        while queue:
            ro,co,dist=queue.popleft()
            neighbour=[(ro-1,co),(ro+1,co),(ro,co-1),(ro,co+1)]
            for r,c in neighbour:
                if self.tinyHelper(grid,r,c,visited):
                    queue.append((r,c,dist+1))
                    pre[r][c] = dist+1
                    visited.add((r,c))
                    fin=dist+1
                    freshOranges-=1
        return -1 if freshOranges>0 else fin

    def tinyHelper(self,grid,row,col,visited):
        if row<0 or row>=len(grid) or col<0 or col>=len(grid[0]):
            return False
        if (row,col) in visited:
            return False
        if grid[row][col] != 1:
            return False
        return True