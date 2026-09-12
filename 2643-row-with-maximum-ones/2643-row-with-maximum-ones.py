class Solution(object):
    def rowAndMaximumOnes(self, mat):
        m=0
        l=0
        for i in range(0,len(mat)):
            c=0
            for j in range(0,len(mat[0])):
                if mat[i][j]==1:
                    c+=1
            if c>m:
                l=i
                m=c
        return [l,m]
        

        """
        :type mat: List[List[int]]
        :rtype: List[int]
        """
        