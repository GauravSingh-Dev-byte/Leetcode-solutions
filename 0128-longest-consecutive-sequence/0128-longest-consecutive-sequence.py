class Solution(object):
    def longestConsecutive(self, nums):
        if len(nums)==0:
            return 0
        nums=list(set(nums))
        nums.sort()
        t=1
        m=1
        for i in range(1,len(nums)):
            if nums[i]-nums[i-1]==1:
                t+=1
                m=max(t,m)
            else:
                t=1
        return m
        """
        :type nums: List[int]
        :rtype: int
        """
        