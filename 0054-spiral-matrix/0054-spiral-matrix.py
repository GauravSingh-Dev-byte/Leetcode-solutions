class Solution(object):
    def spiralOrder(self, matrix):
        x=[]
        m=len(matrix)-1
        n=len(matrix[0])-1
        tr=0
        br=m
        lc=0
        rc=n
        while tr<= br and lc<=rc:
            for i in range(lc,rc+1):
                x.append(matrix[tr][i])
            for i in range(tr+1,br+1):
                x.append(matrix[i][rc])
            for i in range(rc-1,lc-1,-1):
                if tr==br:
                    break
                x.append(matrix[br][i])
            for i in range(br-1,tr,-1):
                if lc == rc:
                    break
                x.append(matrix[i][lc])
            tr+=1
            br-=1
            lc+=1
            rc-=1
        return x
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        