class Solution(object):
    def runningSum(self, nums):
        x=[nums[0]]
        for n in nums[1:]:
            x.append(x[-1]+n)
        return x
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        