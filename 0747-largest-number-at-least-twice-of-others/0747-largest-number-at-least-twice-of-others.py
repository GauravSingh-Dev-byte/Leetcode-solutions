class Solution(object):
    def dominantIndex(self, nums):
        x=sorted(nums)
        if x[-1]>=2*(x[-2]):
            return nums.index(x[-1])
        return -1
        """
        :type nums: List[int]
        :rtype: int
        """
        