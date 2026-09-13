class Solution(object):
    def searchMatrix(self, matrix, target):
        sr=0
        lr=len(matrix)-1
        n=len(matrix[0])-1
        s=0
        e=n
        while sr<=lr:
            mr=int((sr+lr)//2)
            if target<=matrix[mr][n] and target>=matrix[mr][0]:
                while s<=e:
                    m=int((s+e)//2)
                    if matrix[mr][m]==target:
                        return True
                    elif matrix[mr][m]<target:
                        s=m+1
                    else:
                        e=m-1
                return False
            elif target<matrix[mr][0]:
                lr=mr-1
            else:
                sr=mr+1

        return False
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        