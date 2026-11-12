class Solution(object):
    def findMin(self, nums):
        s=0
        e=len(nums)-1
        m=(s+e)//2
        while s<e:
            if nums[m]>nums[e]:
                s=m+1
            else:
                e=m
            m=(s+e)//2
        return nums[m]
        """
        :type nums: List[int]
        :rtype: int
        """
        