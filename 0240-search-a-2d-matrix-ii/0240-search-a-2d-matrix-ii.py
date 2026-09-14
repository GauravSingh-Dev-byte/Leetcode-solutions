class Solution(object):
    def searchMatrix(self, matrix, target):
        m=len(matrix)-1
        n=len(matrix[0])-1
        r=0
        c=n
        while (r<=m and c>=0):
            if matrix[r][c]==target:
                return True
            elif target>matrix[r][c]:
                r+=1
            else:
                c-=1
        return False
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        