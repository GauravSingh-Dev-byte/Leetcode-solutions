class Solution(object):
    def rowAndMaximumOnes(self, mat):
        m=0
        l=0
        for i in range(len(mat)):
            c=sum(mat[i])
            if c>m:
                m=c
                l=i
        return [l,m]
        

        """
        :type mat: List[List[int]]
        :rtype: List[int]
        """
        