class Solution(object):
    def generate(self, numRows):
        x=[]
        for i in range(numRows):
            r=[1]*(i+1)
            for j in range(1,i):
                r[j]= x[i-1][j-1]+x[i-1][j]
            x.append(r)
        return x
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        