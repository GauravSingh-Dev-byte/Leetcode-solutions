class Solution(object):
    def isv(self,grid,n,r,c,e):
        if c<0 or r<0 or c>=n or r>=n or grid[r][c]!=e:
            return False
        if e==(n*n)-1:
            return True
        
        a1 = self.isv(grid,n,r-2,c+1,e+1)
        a3 = self.isv(grid,n,r-1,c+2,e+1)
        a2 = self.isv(grid,n,r+1,c+2,e+1)
        a4 = self.isv(grid,n,r+2,c+1,e+1)
        a5 = self.isv(grid,n,r+2,c-1,e+1)
        a6 = self.isv(grid,n,r+1,c-2,e+1)
        a7 = self.isv(grid,n,r-1,c-2,e+1)
        a8 = self.isv(grid,n,r-2,c-1,e+1)

        return a1 or a2 or a3 or a4 or a5 or a6 or a7 or a8

        
    def checkValidGrid(self, grid):

        return self.isv(grid,len(grid[0]),0,0,0)
        """
        :type grid: List[List[int]]
        :rtype: bool
        """
        