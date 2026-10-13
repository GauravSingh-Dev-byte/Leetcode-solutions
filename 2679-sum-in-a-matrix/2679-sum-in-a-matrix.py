class Solution(object):
    def matrixSum(self, nums):
        x=0
        for row in nums:
            row.sort()
        for i in range(len(nums[0])):
            m=-1
            for j in range(len(nums)):
                m=max(nums[j][i],m)
            if m > 0:
                x+=m
        return x
        """
        :type nums: List[List[int]]
        :rtype: int
        """
        