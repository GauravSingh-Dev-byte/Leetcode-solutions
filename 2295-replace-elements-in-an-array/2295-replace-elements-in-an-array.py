class Solution(object):
    def arrayChange(self, nums, operations):
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for x,y in operations:
            i=d[x]
            nums[i]=y
            del d[x]
            d[y]=i
        return nums
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        