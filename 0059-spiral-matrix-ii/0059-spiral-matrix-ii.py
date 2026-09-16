class Solution(object):
    def generateMatrix(self,n):
        matrix = [[0] * n for _ in range(n)]
        tr,br,lc,rc=0,n-1,0,n-1
        x=1
        while tr<= br and lc<=rc:
            for i in range(lc,rc+1):
                matrix[tr][i]=x
                x+=1
            for i in range(tr+1,br+1):
                matrix[i][rc]=x
                x+=1
            for i in range(rc-1,lc-1,-1):
                if tr==br:
                    break
                matrix[br][i]=x
                x+=1
            for i in range(br-1,tr,-1):
                if lc == rc:
                    break
                matrix[i][lc]=x
                x+=1
            tr+=1
            br-=1
            lc+=1
            rc-=1
        return matrix
        
        """
        :type n: int
        :rtype: List[List[int]]
        """
        