class Solution(object):
    def isGood(self, nums):
        i=1
        x=max(nums)
        if len(nums)!=x+1:
            return False
        nums.sort()
        for y in nums:
            if y!=i:
                return False
            if i<x:
                i+=1
        return True

        """
        :type nums: List[int]
        :rtype: bool
        """
        